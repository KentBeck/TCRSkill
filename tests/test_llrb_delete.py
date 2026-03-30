"""Phase D: delete — one small test per commit (TCR)."""

from llrb import CheckingLLRB


def test_delete_single_leaf_empties_tree():
    t = CheckingLLRB[int, str]()
    t.put(1, "a")
    assert t.delete(1) is True
    assert len(t) == 0
    assert t.get(1) is None
    assert 1 not in t


def test_delete_missing_key_returns_false():
    t = CheckingLLRB[int, str]()
    assert t.delete(99) is False
    t.put(1, "a")
    assert t.delete(99) is False
    assert len(t) == 1 and t.get(1) == "a"


def test_delete_two_nodes_removes_smaller_key():
    t = CheckingLLRB[int, str]()
    t.put(1, "a")
    t.put(2, "b")
    assert t.delete(1) is True
    assert len(t) == 1
    assert t.get(1) is None and t.get(2) == "b"
    assert list(t) == [2]
