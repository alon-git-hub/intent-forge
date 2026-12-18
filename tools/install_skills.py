"""Install instruction files only. No network, credentials, subprocesses or overwrites."""

from pathlib import Path
import argparse

NAMES = "intent-forge forge-studio visual-reference game-art-direction site-art-direction model-review".split()
SRC = Path(__file__).resolve().parents[1] / "skills"


def guard(path):
    if ".." in path.parts or any(
        p.is_symlink() or getattr(p, "is_junction", lambda: False)()
        for p in [path, *path.parents]
    ):
        raise ValueError("Use a direct directory without parent traversal or links")


def install(dest, dry=False):
    pending = []
    for name in NAMES:
        src = SRC / name / "SKILL.md"
        target = dest / name / "SKILL.md"
        guard(src)
        guard(target)
        data = src.read_bytes()
        if target.exists():
            if not target.is_file() or target.read_bytes() != data:
                raise FileExistsError("Existing skill differs: " + name)
            continue
        pending.append((target, data))
    if not dry:
        for p, data in pending:
            p.parent.mkdir(exist_ok=True, parents=True)
            guard(p)
            with p.open("xb") as f:
                f.write(data)
    print(
        ("Would install" if dry else "Installed"),
        len(pending),
        "skills;",
        len(NAMES) - len(pending),
        "unchanged",
    )


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--dest", type=Path, default=Path(".agents/skills"))
    a.add_argument("--dry-run", action="store_true")
    args = a.parse_args()
    install(args.dest.absolute(), args.dry_run)
