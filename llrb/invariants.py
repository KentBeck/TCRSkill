from __future__ import annotations

from typing import Any, TypeVar

from llrb.tree import _Node

K = TypeVar("K")


def check_llrb_invariants(root: _Node[K, Any] | None) -> None:
    """Raise AssertionError if the tree violates LLRB rules (post-``put`` state).

    Checks: BST order, black root, no consecutive reds, no red right child,
    and equal black-height on all paths to ``None`` leaves.
    """
    if root is None:
        return
    if root.red:
        msg = "LLRB invariant: root must be black"
        raise AssertionError(msg)
    _walk(root, parent_is_red=False, lo=None, hi=None)


def _walk(
    n: _Node[K, Any] | None,
    *,
    parent_is_red: bool,
    lo: Any,
    hi: Any,
) -> int:
    """Return black-height of subtree rooted at ``n``; validate invariants."""
    if n is None:
        return 0

    if lo is not None and not (lo < n.key):
        msg = f"BST invariant: key {n.key!r} not > lo {lo!r}"
        raise AssertionError(msg)
    if hi is not None and not (n.key < hi):
        msg = f"BST invariant: key {n.key!r} not < hi {hi!r}"
        raise AssertionError(msg)
    if n.red and parent_is_red:
        msg = "LLRB invariant: consecutive red nodes on a path"
        raise AssertionError(msg)
    if n.right is not None and n.right.red:
        msg = "LLRB invariant: red right child (links must lean left)"
        raise AssertionError(msg)

    left_bh = _walk(n.left, parent_is_red=n.red, lo=lo, hi=n.key)
    right_bh = _walk(n.right, parent_is_red=n.red, lo=n.key, hi=hi)
    if left_bh != right_bh:
        msg = f"LLRB invariant: black height mismatch at key {n.key!r}: {left_bh} vs {right_bh}"
        raise AssertionError(msg)

    return left_bh + (0 if n.red else 1)
