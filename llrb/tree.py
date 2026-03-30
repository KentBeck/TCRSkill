from __future__ import annotations

from typing import Generic, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class _Node(Generic[K, V]):
    __slots__ = ("key", "value", "left", "right")

    def __init__(self, key: K, value: V) -> None:
        self.key = key
        self.value = value
        self.left: _Node[K, V] | None = None
        self.right: _Node[K, V] | None = None


class LLRB(Generic[K, V]):
    """Left-leaning red-black map (Phase A: single-node root)."""

    def __init__(self) -> None:
        self._root: _Node[K, V] | None = None

    def get(self, key: K) -> V | None:
        n = self._root
        if n is None:
            return None
        if key == n.key:
            return n.value
        return None

    def put(self, key: K, value: V) -> None:
        if self._root is None:
            self._root = _Node(key, value)
            return
        if key == self._root.key:
            self._root.value = value
            return
        msg = "two distinct keys require Phase A3 (BST child)"
        raise NotImplementedError(msg)
