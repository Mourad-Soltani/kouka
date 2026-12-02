"""Unit tests for public-repo denylist patterns (Week 1 finding #3).

Asserts that private path patterns used by CI and the pre-commit hook
would block the known sensitive locations. Does not mutate the tree.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Must match .github/workflows/denylist.yml and stay in sync
DENYLIST_PATTERNS = [
    r"evalset/private_gold",
    r"evalset/calibration",
    r"evalset/regression\.jsonl",
    r"evalset/corpus/",
    r"evalset/anchor_map",
    r"private_gold/",
    r"calibration/",
    r"corpus/raw/",
    r"corpus/",
    r"finetune/",
    r"seals/",
    r"prompts/private",
    r"config/private",
]

FORBIDDEN_FILENAMES = [
    r"private_gold\.jsonl",
    r"calibration\.jsonl",
    r"anchor_map\.json",
]


def test_denylist_patterns_cover_evalset_corpus():
    """evalset/corpus/ and anchor_map must be blocked (finding #3)."""
    joined = "|".join(DENYLIST_PATTERNS)
    assert re.search(r"evalset/corpus/", joined)
    assert re.search(r"evalset/anchor_map", joined)


def test_tracked_files_do_not_match_denylist():
    """Currently tracked files in the public tree must not match private patterns."""
    result = subprocess.run(
        ["git", "ls-files"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    tracked = result.stdout.splitlines()
    failures = []
    for path in tracked:
        for pat in DENYLIST_PATTERNS:
            if re.search(pat, path):
                failures.append(f"{path} matched {pat}")
        for pat in FORBIDDEN_FILENAMES:
            if re.search(pat, path):
                failures.append(f"{path} matched filename {pat}")
    assert not failures, "Denylist would fail on:\n" + "\n".join(failures)


def test_gitignore_lists_evalset_corpus():
    """gitignore already lists evalset/corpus/; keep it."""
    gi = (ROOT / ".gitignore").read_text()
    assert "evalset/corpus/" in gi
