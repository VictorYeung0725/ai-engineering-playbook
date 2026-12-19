"""Install or check the pinned Sirius subset with Python 3.9+ and no dependencies."""
import argparse
import hashlib
import json
from pathlib import Path
import re

LOCK = Path(__file__).with_name("sirius-lock.json")


def check_path(root, rel):
    path = root
    for part in rel.parts:
        path = path / part
        if path.is_symlink():
            raise ValueError(f"Refusing symlink: {path}")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Existing project root")
    parser.add_argument("--source", type=Path, help="Local checkout of sirius-skills")
    parser.add_argument("--apply", action="store_true", help="Create missing files only")
    args = parser.parse_args()
    if args.apply and not args.source:
        parser.error("--apply needs --source")
    if not args.project.is_dir() or (args.source and not args.source.is_dir()):
        parser.error("Expected existing folders")
    root = args.project.resolve()
    lock = json.loads(LOCK.read_text(encoding="utf-8"))
    desired = {}
    for item in lock["files"]:
        name = item["path"]
        if not re.fullmatch(r"skills/[a-z0-9-]+/(?:(?:agents|references)/)?[A-Za-z0-9_-]+\.(?:md|yaml)", name):
            parser.error(f"Invalid path: {name}")
        rel = Path(name)
        dest = check_path(root, Path(".agents") / rel)
        src = check_path(args.source.resolve(), rel) if args.source else dest
        if not src.is_file():
            parser.error(f"Missing file: {src}")
        data = src.read_bytes()
        blob = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
        if blob != item["sha"] or len(data) != item["size"]:
            parser.error(f"Unexpected version: {src}")
        desired[dest] = data
    desired[check_path(root, Path(".agents/sirius-lock.json"))] = LOCK.read_bytes()
    missing = []
    for path, data in desired.items():
        if not path.exists():
            missing.append(path)
        elif not path.is_file() or path.read_bytes() != data:
            parser.error(f"Conflict, review manually: {path}")
    if not args.source and missing:
        parser.error(f"Missing: {missing[0]}")
    for path in missing:
        print("Create" if args.apply else "Would create", path.relative_to(root))
        if args.apply:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as stream:
                stream.write(desired[path])
    print(f"Checked {len(desired)-1} files, {len(missing)} additions planned.")


if __name__ == "__main__":
    main()
