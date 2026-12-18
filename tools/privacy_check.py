"""Offline preflight for an Intent Forge checkout. Heuristics, not a guarantee.
Run python tools/privacy_check.py --history from the repository root.
Only reports finding classes and counts. No API calls or credential verification.
"""

import argparse, re, subprocess, collections, os
from pathlib import Path

RULES = {
    "private key": rb"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----",
    "service token": rb"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|sk-[\w-]{22,}|AIza[\w-]{34,}|hf_[A-Za-z0-9]{25,}|xox[baprs]-[\w-]{16,}|(?:AKIA|ASIA)[A-Z0-9]{16}|glpat-[\w-]{18,})",
    "credential URL": rb"https?://[^\s/:@]+:[^\s/@]+@",
    "literal secret": rb"""(?i)(?:api[_-]?key|secret|password|access[_-]?token|authorization)["']?\s*[:=]\s*["'](?:bearer )?[\w+/=.\-]{16,}["']""",
    "personal email": rb"(?i)[\w.+-]+@(?:gmail|yahoo|hotmail|outlook|icloud)\.com\b",
}


def hits(data):
    return [label for label, rx in RULES.items() if re.search(rx, data)]


def git(*args):
    return subprocess.check_output(
        ["git", "--no-pager", "--no-replace-objects", *args], stderr=subprocess.DEVNULL
    )


def check(history):
    flags = collections.Counter()
    count = 0
    if git("rev-parse", "--show-prefix").strip():
        raise ValueError("Run at repository root")
    for raw in git(
        "ls-files", "-z", "--cached", "--others", "--exclude-standard"
    ).split(b"\0"):
        if not raw:
            continue
        p = Path(os.fsdecode(raw))
        count += 1
        if p.name.startswith(".env") or p.suffix in {".pem", ".p12", ".key", ".pfx"}:
            flags["sensitive filename"] += 1
        if (
            any(o.is_symlink() for o in [p, *p.parents])
            or not p.is_file()
            or p.stat().st_size > 8000000
        ):
            flags["uninspected file"] += 1
            continue
        flags.update(hits(p.read_bytes()))
    if history:
        if git("rev-parse", "--is-shallow-repository").strip() != b"false":
            flags["shallow history"] += 1
        for sha in git("rev-list", "--all").splitlines():
            meta = git("show", "-s", "--format=%ae%n%ce%n%B", sha)
            flags.update(hits(meta))
            if not all(
                x.endswith(b"@users.noreply.github.com") for x in meta.splitlines()[:2]
            ):
                flags["non-noreply identity"] += 1
        for oid in git(
            "rev-list", "--objects", "--all", "--no-object-names"
        ).splitlines():
            if git("cat-file", "-t", oid).strip() != b"blob":
                continue
            if int(git("cat-file", "-s", oid)) > 8000000:
                flags["large history blob"] += 1
                continue
            flags.update(hits(git("cat-file", "blob", oid)))
    print("Working files:", count, "| Flags:", dict(flags))
    return int(bool(flags))


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--history", action="store_true")
    a.add_argument("--self-test", action="store_true")
    args = a.parse_args()
    if args.self_test:
        assert (
            hits(b"ghp_" + b"A" * 36)
            and hits(b'api_key = "' + b"B" * 32 + b'"')
            and not hits(b"${API_KEY}")
        )
        print("PASS")
    else:
        raise SystemExit(check(args.history))
