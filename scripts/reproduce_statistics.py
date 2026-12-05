"""Recompute Stage 4 statistics from published tables, with no private MRI inputs."""
from pathlib import Path
import csv
import json
import math
import sys
import tempfile
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from empirical_study.scripts import analyze_stage4 as analysis

RESULTS = ROOT / "empirical_study/results"


def read(name):
    with (RESULTS / f"stage4_{name}.csv").open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def measurement(row):
    result = dict(row)
    for key in analysis.MEASUREMENTS:
        if result.get(key, "") != "":
            result[key] = float(result[key])
    if result["fit_time_excluded"] not in ("True", "False"):
        raise ValueError("Invalid timing exclusion flag")
    result["fit_time_excluded"] = result["fit_time_excluded"] == "True"
    return result


def compare(name, actual):
    expected = read(name)
    if len(actual) != len(expected):
        raise ValueError(f"{name}: {len(actual)} rows versus {len(expected)} recorded")
    for index, (got, want) in enumerate(zip(actual, expected), 2):
        if set(got) != set(want):
            raise ValueError(f"{name}, row {index}: columns differ")
        for key, recorded in want.items():
            value = got[key]
            if str(value) == recorded:
                continue
            try:
                same = math.isclose(float(value), float(recorded), rel_tol=1e-10, abs_tol=1e-12)
            except (ValueError, TypeError):
                same = False
            if not same:
                raise ValueError(f"{name}, row {index}, {key}: {value!r} != {recorded!r}")
    print(f"PASS: stage4_{name}.csv ({len(actual)} rows)")


def main():
    lock = json.loads((ROOT / "empirical_study/configs/stage4_frozen.json").read_bytes())
    rows = [measurement(row) for row in read("subject_metrics")]
    main_rows = {(r["subject_id"], r["cell"], r["method"]): r for r in rows}
    if len(main_rows) != 576 or len(rows) != len(main_rows):
        raise ValueError("Expected 576 unique published main-cohort measurements")
    stats, differences, methods = analysis.analysis(main_rows, lock)
    compare("paired_statistics", stats)
    compare("paired_differences", differences)
    compare("method_summary", methods)

    sources = [measurement(row) for row in read("source_sensitivity")]
    aliases = list(dict.fromkeys(row["subject_id"] for row in sources))
    if len(aliases) != 12 or len(sources) != 144:
        raise ValueError("Expected the 12-target, three-source supplement")
    extra = {}
    for row in sources:
        source = row.pop("source_under_comparison")
        if source != "A" and row["method"] in ("frozen", "adapted"):
            extra[row["subject_id"], source, row["method"]] = row
    # The historical function reads only source_targets from its local cohort
    # JSON. Reconstruct that public alias list, not the private filename map.
    # The original function and statistical rules remain unchanged.
    with tempfile.TemporaryDirectory(prefix="mri-sr-public-statistics-") as temp:
        public_aliases = Path(temp) / "public-targets.json"
        public_aliases.write_text(json.dumps({"source_targets": aliases}), encoding="utf-8")
        with patch.object(analysis, "SPLIT", public_aliases):
            source_rows, source_stats, ranges = analysis.source_sensitivity(main_rows, extra, lock)
    compare("source_sensitivity", source_rows)
    compare("source_statistics", source_stats)
    compare("source_ranges", ranges)
    print("All six public statistical tables reproduced; no published file was modified.")


if __name__ == "__main__":
    main()
