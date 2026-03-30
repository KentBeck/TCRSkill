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
    """Left-leaning red-black map (Phase A: unbalanced BST until LLRB balancing)."""

    def __init__(self) -> None:
        self._root: _Node[K, V] | None = None

    def get(self, key: K) -> V | None:
        n = self._root
        while n is not None:
            if key == n.key:
                return n.value
            if key < n.key:
                n = n.left
            else:
                n = n.right
        return None

    def put(self, key: K, value: V) -> None:
        if self._root is None:
            self._root = _Node(key, value)
            return
        n = self._root
        while True:
            if key == n.key:
                n.value = value
                return
            if key < n.key:
                if n.left is None:
                    n.left = _Node(key, value)
                    return
                n = n.left
            else:
                if n.right is None:
                    n.right = _Node(key, value)
                    return
                n = n.right
