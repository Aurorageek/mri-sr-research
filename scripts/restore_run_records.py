"""Restore verified historical CSV/JSON logs without replacing changed local files."""
import zipfile

from verify_release import ROOT, check_archive, provenance, sha


def main():
    manifest = provenance()
    check_archive(manifest)
    record = manifest["archive"]
    expected = {r["path"]: r["sha256"] for r in record["entries"]}
    pending = []
    # Check every destination before writing anything.
    for name, digest in expected.items():
        target = ROOT / name
        if target.exists():
            if not target.is_file() or sha(target.read_bytes()) != digest:
                raise ValueError(f"Refusing to replace changed local file: {target}")
        else:
            pending.append(name)
    with zipfile.ZipFile(ROOT / record["path"]) as archive:
        for name in pending:
            target = ROOT / name
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as stream:
                stream.write(archive.read(name))
    print(f"Restored {len(pending)} records; {len(expected) - len(pending)} already matched.")


if __name__ == "__main__":
    main()
