from llrb import LLRB


def test_empty_tree_get_returns_none():
    assert LLRB().get(42) is None


def test_put_single_key_then_get_returns_value():
    t = LLRB[int, str]()
    t.put(42, "a")
    assert t.get(42) == "a"
