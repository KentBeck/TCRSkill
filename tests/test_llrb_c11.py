"""Phase C11: __len__, iteration, __contains__ — one feature per test."""

from llrb import CheckingLLRB


def test_c11_len_empty_and_after_puts():
    t = CheckingLLRB[int, str]()
    assert len(t) == 0
    t.put(2, "b")
    assert len(t) == 1
    t.put(1, "a")
    t.put(3, "c")
    assert len(t) == 3
    t.put(2, "x")
    assert len(t) == 3


def test_c11_contains():
    t = CheckingLLRB[int, str]()
    assert 1 not in t
    t.put(1, "a")
    assert 1 in t
    assert 0 not in t and 2 not in t
    t.put(2, "b")
    assert 1 in t and 2 in t


def test_c11_iter_yields_keys_in_sorted_order():
    t = CheckingLLRB[int, str]()
    assert list(t) == []
    t.put(3, "c")
    t.put(1, "a")
    t.put(2, "b")
    assert list(t) == [1, 2, 3]
