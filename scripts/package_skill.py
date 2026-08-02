#!/usr/bin/env python3
"""Build the distributable skill packages.

The archives are built deterministically: identical source files always
produce byte-identical archives, regardless of file modification times,
file ownership, or the machine doing the build. That is what allows CI to
verify that the committed packages in dist/ are current.

Usage:
    python scripts/package_skill.py            # write dist/ artifacts
    python scripts/package_skill.py --check    # verify dist/ is current (CI)
"""

from pathlib import Path
import argparse
import hashlib
import io
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "business-acquisition-due-diligence"
SKILL_DIR = ROOT / "skills" / SKILL_NAME
DIST = ROOT / "dist"

ZIP_PATH = DIST / f"{SKILL_NAME}.zip"
SKILL_PATH = DIST / f"{SKILL_NAME}.skill"

# Fixed values so the output never depends on the build environment.
FIXED_DATE_TIME = (1980, 1, 1, 0, 0, 0)  # earliest timestamp the ZIP format allows
FILE_MODE = 0o644
UNIX_CREATE_SYSTEM = 3
COMPRESS_LEVEL = 9

EXCLUDED_NAMES = {".DS_Store", "Thumbs.db"}
EXCLUDED_DIRS = {"__pycache__", ".git", ".ipynb_checkpoints"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo"}


def source_files() -> list[Path]:
    """Every packaged file, in a stable, locale-independent order."""
    files = []
    for item in SKILL_DIR.rglob("*"):
        if not item.is_file():
            continue
        rel = item.relative_to(SKILL_DIR)
        if set(rel.parts[:-1]) & EXCLUDED_DIRS:
            continue
        if rel.name in EXCLUDED_NAMES or rel.suffix in EXCLUDED_SUFFIXES:
            continue
        files.append(item)
    return sorted(files, key=lambda p: p.relative_to(SKILL_DIR).as_posix())


def build_archive() -> bytes:
    """Return the archive as bytes, built deterministically."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED, compresslevel=COMPRESS_LEVEL) as zf:
        for item in source_files():
            arcname = (Path(SKILL_NAME) / item.relative_to(SKILL_DIR)).as_posix()
            info = zipfile.ZipInfo(arcname, date_time=FIXED_DATE_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = UNIX_CREATE_SYSTEM
            info.external_attr = FILE_MODE << 16
            zf.writestr(info, item.read_bytes())
    return buffer.getvalue()


def member_hashes(data: bytes) -> dict[str, str]:
    """Map each archive member to a hash of its contents."""
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        return {
            name: hashlib.sha256(zf.read(name)).hexdigest()
            for name in sorted(zf.namelist())
        }


def write_packages(data: bytes) -> None:
    DIST.mkdir(exist_ok=True)
    ZIP_PATH.write_bytes(data)
    SKILL_PATH.write_bytes(data)
    print(f"Created {ZIP_PATH.relative_to(ROOT)}")
    print(f"Created {SKILL_PATH.relative_to(ROOT)}")


def check_packages(data: bytes) -> int:
    errors = []
    expected = member_hashes(data)

    for path in (ZIP_PATH, SKILL_PATH):
        if not path.exists():
            errors.append(f"{path.relative_to(ROOT)} is missing")
            continue
        committed = path.read_bytes()
        if committed == data:
            continue

        actual = member_hashes(committed)
        added = sorted(set(expected) - set(actual))
        removed = sorted(set(actual) - set(expected))
        changed = sorted(
            name for name in set(expected) & set(actual) if expected[name] != actual[name]
        )
        if added or removed or changed:
            detail = []
            if added:
                detail.append(f"missing from package: {', '.join(added)}")
            if removed:
                detail.append(f"no longer in the skill: {', '.join(removed)}")
            if changed:
                detail.append(f"out of date: {', '.join(changed)}")
            errors.append(f"{path.relative_to(ROOT)} - " + "; ".join(detail))
        else:
            errors.append(
                f"{path.relative_to(ROOT)} has the right contents but differs byte-for-byte; "
                "rebuild it with scripts/package_skill.py"
            )

    if errors:
        print("Generated packages are not current:")
        for error in errors:
            print(f"- {error}")
        print("\nRun `python scripts/package_skill.py` and commit the updated dist/ files.")
        return 1

    print("Generated packages are current.")
    print(f"Files packaged: {len(expected)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify the committed dist/ packages match the skill source instead of rewriting them",
    )
    args = parser.parse_args()

    if not SKILL_DIR.is_dir():
        print(f"Skill directory not found: {SKILL_DIR}")
        return 1

    data = build_archive()
    if args.check:
        return check_packages(data)
    write_packages(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
