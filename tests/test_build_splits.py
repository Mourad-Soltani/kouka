"""Unit tests for split builder skeleton (Week 3 prep)."""
import json
from pathlib import Path
import tempfile
import pytest
from scripts.build_splits import stratify, QUOTAS


def test_stratify_preserves_total():
    items = [{"id": f"i{i}", "unanswerable": i < 30} for i in range(100)]
    splits = stratify(items, seed=42)
    total = sum(len(v) for v in splits.values())
    assert total == 100
    assert all(isinstance(batch, list) for batch in splits.values())


def test_quotas_keys():
    assert set(QUOTAS) == {"public_dev", "calibration", "private_gold"}
    assert QUOTAS["public_dev"]["total"] == 120
