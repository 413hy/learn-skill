#!/usr/bin/env python3
"""Build or verify the standalone ChatGPT skill ZIP from repository sources."""
import argparse
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "chat-visual-learning-tutor"
SKILL = ROOT / "skills" / NAME
DIST = ROOT / "dist" / "skill.zip"

def collect():
    required = {
        "SKILL.md", "agents/openai.yaml", "assets/icon.svg",
        "references/navigation.md", "references/scenarios.md",
        "references/source-learning.md", "references/teaching-patterns.md",
        "references/visual-methods.md",
    }
    files = {}
    for path in sorted(SKILL.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Symlink not allowed: {path}")
        if path.is_file() and not any(part.startswith(".") or part == "__pycache__" for part in path.relative_to(SKILL).parts):
            files[path.relative_to(SKILL).as_posix()] = path.read_bytes()
    missing = required - files.keys()
    if missing:
        raise ValueError(f"Missing files: {sorted(missing)}")
    entrypoints = [name for name in files if Path(name).name == "SKILL.md"]
    if entrypoints != ["SKILL.md"]:
        raise ValueError("Expected exactly one skill entrypoint")
    entry = files["SKILL.md"].decode("utf-8")
    front = re.match(r"\A---\n(.*?)\n---\n", entry, re.S)
    if not front or not re.search(r"(?m)^name: " + re.escape(NAME) + r"$", front.group(1)) or not re.search(r"(?m)^description: .+", front.group(1)):
        raise ValueError("Missing or invalid SKILL.md metadata")
    for link in re.findall(r"\]\((references/[^)#]+)\)", entry):
        if link not in files:
            raise ValueError(f"Missing linked reference: {link}")
    return {f"{NAME}/{name}": data for name, data in files.items()}

def check(files):
    with ZipFile(DIST) as archive:
        if archive.testzip() is not None:
            raise ValueError("ZIP CRC validation failed")
        if sorted(archive.namelist()) != sorted(files):
            raise ValueError("ZIP file list differs from source")
        for name, data in files.items():
            if archive.read(name) != data:
                raise ValueError(f"ZIP content differs: {name}")
    print(f"Verified {len(files)} files: {DIST}")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify existing ZIP without rewriting it")
    args = parser.parse_args()
    files = collect()
    if not args.check:
        DIST.parent.mkdir(parents=True, exist_ok=True)
        tmp = DIST.with_suffix(".tmp")
        with ZipFile(tmp, "w") as archive:
            for name, data in files.items():
                info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.compress_type = ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                archive.writestr(info, data)
        tmp.replace(DIST)
    check(files)

if __name__ == "__main__":
    main()
