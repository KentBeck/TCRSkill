from __future__ import annotations

from collections.abc import Iterator
from typing import Generic, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class _Node(Generic[K, V]):
    __slots__ = ("key", "value", "left", "right", "red")

    def __init__(self, key: K, value: V, *, red: bool = True) -> None:
        self.key = key
        self.value = value
        self.left: _Node[K, V] | None = None
        self.right: _Node[K, V] | None = None
        self.red = red


class LLRB(Generic[K, V]):
    """Left-leaning red-black map (Sedgewick LLRB insert)."""

    def __init__(self) -> None:
        self._root: _Node[K, V] | None = None
        self._size: int = 0

    @staticmethod
    def _is_red(h: _Node[K, V] | None) -> bool:
        return False if h is None else h.red

    def _rotate_left(self, h: _Node[K, V]) -> _Node[K, V]:
        x = h.right
        assert x is not None
        h.right = x.left
        x.left = h
        x.red = h.red
        h.red = True
        return x

    def _rotate_right(self, h: _Node[K, V]) -> _Node[K, V]:
        x = h.left
        assert x is not None
        h.left = x.right
        x.right = h
        x.red = h.red
        h.red = True
        return x

    def _flip_colors(self, h: _Node[K, V]) -> None:
        h.red = not h.red
        if h.left is not None:
            h.left.red = not h.left.red
        if h.right is not None:
            h.right.red = not h.right.red

    def _insert(self, h: _Node[K, V] | None, key: K, value: V) -> tuple[_Node[K, V], bool]:
        if h is None:
            return _Node(key, value, red=True), True
        if key < h.key:
            h.left, added = self._insert(h.left, key, value)
        elif key > h.key:
            h.right, added = self._insert(h.right, key, value)
        else:
            h.value = value
            return h, False

        if self._is_red(h.right) and not self._is_red(h.left):
            h = self._rotate_left(h)
        if self._is_red(h.left) and self._is_red(h.left.left):
            h = self._rotate_right(h)
        if self._is_red(h.left) and self._is_red(h.right):
            self._flip_colors(h)

        return h, added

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
        self._root, added = self._insert(self._root, key, value)
        if self._root is not None:
            self._root.red = False
        if added:
            self._size += 1

    def _balance(self, h: _Node[K, V]) -> _Node[K, V]:
        if self._is_red(h.right) and not self._is_red(h.left):
            h = self._rotate_left(h)
        if self._is_red(h.left) and self._is_red(h.left.left):
            h = self._rotate_right(h)
        if self._is_red(h.left) and self._is_red(h.right):
            self._flip_colors(h)
        return h

    def _move_red_left(self, h: _Node[K, V]) -> _Node[K, V]:
        self._flip_colors(h)
        if h.right is not None and self._is_red(h.right.left):
            h.right = self._rotate_right(h.right)
            h = self._rotate_left(h)
            self._flip_colors(h)
        return h

    def _move_red_right(self, h: _Node[K, V]) -> _Node[K, V]:
        self._flip_colors(h)
        if h.left is not None and self._is_red(h.left.left):
            h = self._rotate_right(h)
            self._flip_colors(h)
        return h

    def _min_node(self, h: _Node[K, V]) -> _Node[K, V]:
        x = h
        while x.left is not None:
            x = x.left
        return x

    def _delete_min(self, h: _Node[K, V]) -> _Node[K, V] | None:
        if h.left is None:
            return None
        if not self._is_red(h.left) and not self._is_red(h.left.left):
            h = self._move_red_left(h)
        h.left = self._delete_min(h.left)
        return self._balance(h)

    def _delete(self, h: _Node[K, V] | None, key: K) -> _Node[K, V] | None:
        if h is None:
            return None
        if key < h.key:
            if h.left is not None and not self._is_red(h.left) and not self._is_red(h.left.left):
                h = self._move_red_left(h)
            h.left = self._delete(h.left, key)
        else:
            if self._is_red(h.left):
                h = self._rotate_right(h)
            if key == h.key and h.right is None:
                return None
            if h.right is not None and not self._is_red(h.right) and not self._is_red(h.right.left):
                h = self._move_red_right(h)
            if key == h.key:
                assert h.right is not None
                x = self._min_node(h.right)
                h.key = x.key
                h.value = x.value
                h.right = self._delete_min(h.right)
            else:
                h.right = self._delete(h.right, key)
        return self._balance(h)

    def delete(self, key: K) -> bool:
        if key not in self:
            return False
        if self._root is not None:
            if not self._is_red(self._root.left) and not self._is_red(self._root.right):
                self._root.red = True
        self._root = self._delete(self._root, key)
        if self._root is not None:
            self._root.red = False
        self._size -= 1
        return True

    def __len__(self) -> int:
        return self._size

    def __contains__(self, key: object) -> bool:
        n = self._root
        while n is not None:
            if key == n.key:
                return True
            if key < n.key:
                n = n.left
            else:
                n = n.right
        return False

    def __iter__(self) -> Iterator[K]:
        yield from self._iter_keys_inorder(self._root)

    def _iter_keys_inorder(self, n: _Node[K, V] | None) -> Iterator[K]:
        if n is None:
            return
        yield from self._iter_keys_inorder(n.left)
        yield n.key
        yield from self._iter_keys_inorder(n.right)

    def _max_depth_nodes(self) -> int:
        """Longest root-to-leaf path length in nodes (for tests)."""

        def depth(n: _Node[K, V] | None) -> int:
            if n is None:
                return 0
            return 1 + max(depth(n.left), depth(n.right))

        return depth(self._root)
