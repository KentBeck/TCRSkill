"""Phase D: delete — one small test per commit (TCR)."""

from llrb import CheckingLLRB


def test_delete_single_leaf_empties_tree():
    t = CheckingLLRB[int, str]()
    t.put(1, "a")
    assert t.delete(1) is True
    assert len(t) == 0
    assert t.get(1) is None
    assert 1 not in t
