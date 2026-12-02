"""Unit tests for citation precision / recall against hand-scored fixtures (B2)."""
from harness.metrics.citation import citation_precision, citation_recall


def test_precision_empty():
    assert citation_precision([], ["doc#a"]) == 0.0


def test_precision_all_correct():
    cites = ["doc#a", "doc#b"]
    acceptable = ["doc#a", "doc#b", "doc#c"]
    assert citation_precision(cites, acceptable) == 1.0


def test_precision_partial():
    cites = ["doc#a", "doc#x", "doc#b"]
    acceptable = ["doc#a", "doc#b"]
    assert abs(citation_precision(cites, acceptable) - 2 / 3) < 1e-9


def test_precision_none_correct():
    assert citation_precision(["doc#x"], ["doc#a"]) == 0.0


def test_recall_nothing_required():
    assert citation_recall(["doc#a"], []) == 1.0


def test_recall_full():
    required = ["doc#a", "doc#b"]
    model = ["doc#a", "doc#b", "doc#c"]
    assert citation_recall(model, required) == 1.0


def test_recall_partial():
    required = ["doc#a", "doc#b", "doc#c"]
    model = ["doc#a", "doc#x"]
    assert abs(citation_recall(model, required) - 1 / 3) < 1e-9


def test_recall_zero():
    assert citation_recall([], ["doc#a"]) == 0.0


def test_hand_scored_fixture():
    """Hand-scored example from Week 1 scaffold items."""
    # ph-001: required=["geo-facts#capitals"], acceptable includes it
    model_cites = ["geo-facts#capitals"]
    assert citation_precision(model_cites, ["geo-facts#capitals", "geo-facts#europe"]) == 1.0
    assert citation_recall(model_cites, ["geo-facts#capitals"]) == 1.0

    # Partial miss
    model_cites2 = ["geo-facts#europe"]
    assert citation_precision(model_cites2, ["geo-facts#capitals"]) == 0.0
    assert citation_recall(model_cites2, ["geo-facts#capitals"]) == 0.0
