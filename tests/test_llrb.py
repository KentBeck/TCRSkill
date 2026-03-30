from llrb import LLRB


def test_empty_tree_get_returns_none():
    assert LLRB().get(42) is None
