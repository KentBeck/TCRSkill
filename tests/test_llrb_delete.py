"""Phase D: delete — one small test per commit (TCR)."""

import random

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


def test_delete_middle_key_three_nodes():
    t = CheckingLLRB[int, str]()
    for k, v in [(1, "a"), (2, "b"), (3, "c")]:
        t.put(k, v)
    assert t.delete(2) is True
    assert len(t) == 2
    assert t.get(2) is None
    assert t.get(1) == "a" and t.get(3) == "c"
    assert list(t) == [1, 3]


def test_delete_random_subset_matches_dict():
    rng = random.Random(7)
    keys = list(range(1, 41))
    rng.shuffle(keys)
    t = CheckingLLRB[int, str]()
    ref: dict[int, str] = {}
    for k in keys:
        v = f"v{k}"
        ref[k] = v
        t.put(k, v)
    to_del = keys[:20]
    rng.shuffle(to_del)
    for k in to_del:
        del ref[k]
        assert t.delete(k) is True
    for k in range(1, 41):
        assert t.get(k) == ref.get(k)
    assert len(t) == len(ref)
