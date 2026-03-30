from llrb import LLRB


def test_empty_tree_get_returns_none():
    assert LLRB().get(42) is None


def test_put_single_key_then_get_returns_value():
    t = LLRB[int, str]()
    t.put(42, "a")
    assert t.get(42) == "a"


def test_two_keys_ascending_insert():
    t = LLRB[int, str]()
    t.put(1, "a")
    t.put(2, "b")
    assert t.get(1) == "a"
    assert t.get(2) == "b"
    assert t.get(0) is None
    assert t.get(3) is None


def test_two_keys_descending_insert():
    t = LLRB[int, str]()
    t.put(2, "b")
    t.put(1, "a")
    assert t.get(1) == "a"
    assert t.get(2) == "b"


def test_put_duplicate_key_updates_value():
    t = LLRB[int, str]()
    t.put(42, "a")
    t.put(42, "c")
    assert t.get(42) == "c"
    t.put(1, "x")
    t.put(2, "y")
    t.put(1, "z")
    assert t.get(1) == "z"
    assert t.get(2) == "y"


def test_three_ascending_keys_balanced_not_chain():
    """Phase B5: 1,2,3 naive BST is a chain (depth 3); LLRB must shorten."""
    t = LLRB[int, str]()
    t.put(1, "a")
    t.put(2, "b")
    t.put(3, "c")
    assert t.get(1) == "a"
    assert t.get(2) == "b"
    assert t.get(3) == "c"
    assert t._max_depth_nodes() <= 2
