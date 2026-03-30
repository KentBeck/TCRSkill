import random

import pytest

from llrb import CheckingLLRB, LLRB, check_llrb_invariants
from llrb.tree import _Node


def test_empty_tree_get_returns_none():
    assert CheckingLLRB().get(42) is None


def test_put_single_key_then_get_returns_value():
    t = CheckingLLRB[int, str]()
    t.put(42, "a")
    assert t.get(42) == "a"


def test_two_keys_ascending_insert():
    t = CheckingLLRB[int, str]()
    t.put(1, "a")
    t.put(2, "b")
    assert t.get(1) == "a"
    assert t.get(2) == "b"
    assert t.get(0) is None
    assert t.get(3) is None


def test_two_keys_descending_insert():
    t = CheckingLLRB[int, str]()
    t.put(2, "b")
    t.put(1, "a")
    assert t.get(1) == "a"
    assert t.get(2) == "b"


def test_put_duplicate_key_updates_value():
    t = CheckingLLRB[int, str]()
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
    t = CheckingLLRB[int, str]()
    t.put(1, "a")
    t.put(2, "b")
    t.put(3, "c")
    assert t.get(1) == "a"
    assert t.get(2) == "b"
    assert t.get(3) == "c"
    assert t._max_depth_nodes() <= 2


def test_b6_right_leaning_red_fixed_by_rotate_left():
    """B6: after 1 then 2, naive BST has 1 with red right 2; rotate left makes 2 the root."""
    t = CheckingLLRB[int, str]()
    t.put(1, "a")
    t.put(2, "b")
    assert t.get(1) == "a" and t.get(2) == "b"
    root = t._root
    assert root is not None
    assert root.key == 2
    assert root.left is not None and root.left.key == 1
    assert root.right is None
    assert not root.red
    assert root.left.red


def test_b7_two_left_reds_fixed_by_rotate_right():
    """B7: insert 3,2,1 creates left-left reds; rotate_right at grandparent rebalances."""
    t = CheckingLLRB[int, str]()
    t.put(3, "c")
    t.put(2, "b")
    t.put(1, "a")
    assert t.get(1) == "a" and t.get(2) == "b" and t.get(3) == "c"
    root = t._root
    assert root is not None
    assert root.key == 2
    assert root.left is not None and root.left.key == 1
    assert root.right is not None and root.right.key == 3
    assert not root.red
    assert not root.left.red and not root.right.red


def test_b8_flip_colors_when_both_children_red(monkeypatch):
    """B8: insert 1,2,3,4 yields a parent with two red children; _flip_colors runs."""
    calls = 0
    orig = LLRB._flip_colors

    def wrap(self, h):
        nonlocal calls
        calls += 1
        return orig(self, h)

    monkeypatch.setattr(LLRB, "_flip_colors", wrap)

    t = CheckingLLRB[int, str]()
    for k, v in [(1, "a"), (2, "b"), (3, "c"), (4, "d")]:
        t.put(k, v)

    assert calls >= 1
    assert t.get(1) == "a" and t.get(2) == "b" and t.get(3) == "c" and t.get(4) == "d"


def test_check_llrb_invariants_rejects_red_right_child():
    root = _Node(1, "a", red=False)
    root.right = _Node(2, "b", red=True)
    with pytest.raises(AssertionError, match="red right"):
        check_llrb_invariants(root)


def test_b9_zigzag_insert_matches_dict():
    """B9: mixed left/right insert order; CheckingLLRB enforces invariants each put."""
    t = CheckingLLRB[int, str]()
    ref: dict[int, str] = {}
    order = [5, 2, 8, 1, 4, 7, 3, 6, 9]
    for k in order:
        v = f"v{k}"
        ref[k] = v
        t.put(k, v)
    for k, v in ref.items():
        assert t.get(k) == v
    assert t.get(0) is None and t.get(10) is None


def test_b9_random_permutation_matches_reference_dict():
    """B9: many keys in random insert order vs dict (deterministic seed)."""
    rng = random.Random(42)
    keys = list(range(1, 51))
    rng.shuffle(keys)
    t = CheckingLLRB[int, str]()
    ref: dict[int, str] = {}
    for k in keys:
        v = f"v{k}"
        ref[k] = v
        t.put(k, v)
    for k in range(1, 51):
        assert t.get(k) == ref[k]
    assert t.get(0) is None and t.get(51) is None
