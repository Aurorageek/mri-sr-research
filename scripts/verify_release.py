"""Verify provenance, archived records, frozen file bytes and local Markdown links."""
from pathlib import Path
import hashlib
import json
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def provenance():
    return json.loads((ROOT / "artifacts/provenance.json").read_text(encoding="utf-8"))


def check_archive(manifest):
    record = manifest["archive"]
    archive_path = ROOT / record["path"]
    if sha(archive_path.read_bytes()) != record["sha256"]:
        raise ValueError("Run-record archive checksum mismatch")
    expected = {r["path"]: r["sha256"] for r in record["entries"]}
    with zipfile.ZipFile(archive_path) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)) or set(names) != set(expected):
            raise ValueError("Unexpected or duplicate archive members")
        for name in names:
            target = (ROOT / name).resolve()
            if not target.is_relative_to(ROOT / "empirical_study/logs"):
                raise ValueError(f"Archive path outside the logs directory: {name}")
            if target.suffix not in (".csv", ".json") or sha(archive.read(name)) != expected[name]:
                raise ValueError(f"Invalid archive member: {name}")
    return len(expected)


def main():
    manifest = provenance()
    for record in manifest["copied_files"]:
        path = ROOT / record["path"]
        if sha(path.read_bytes()) != record["sha256"]:
            raise ValueError(f"Migrated file differs: {record['path']}")
    archived = check_archive(manifest)
    cfg = ROOT / "empirical_study/configs"
    stage3 = json.loads((cfg / "stage3_frozen.json").read_bytes())
    stage4 = json.loads((cfg / "stage4_frozen.json").read_bytes())
    frozen = {
        **stage3["code_sha256"], **stage4["stage_code_sha256"],
        **{f"empirical_study/configs/{p}": h for p, h in stage4["configuration_sha256"].items()},
        **{f"empirical_study/results/{p}": h for p, h in stage4["historical_results_sha256"].items()},
        "empirical_study/results/stage4_subject_manifest.csv": stage4["manifest_sha256"],
        "empirical_study/results/stage3_acquisition.json": stage3["acquisition_manifest_sha256"],
    }
    for name, expected in frozen.items():
        if sha((ROOT / name).read_bytes()) != expected:
            raise ValueError(f"Frozen file differs: {name}")
    links = 0
    for path in ROOT.rglob("*.md"):
        if any(p in (".git", ".venv", "outputs") for p in path.relative_to(ROOT).parts):
            continue
        content = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
        for link in re.findall(r"\]\(([^)]+)\)", content):
            if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|#", link):
                continue
            target = link.split("#")[0]
            if not (path.parent / target).exists():
                raise ValueError(f"Broken Markdown link in {path.relative_to(ROOT)}: {link}")
            links += 1
    print(f"PASS: {len(manifest['copied_files'])} migrated files, {archived} archived records, "
          f"{len(frozen)} frozen files and {links} local Markdown links.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
