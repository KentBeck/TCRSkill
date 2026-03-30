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
