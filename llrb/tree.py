from __future__ import annotations

from typing import Generic, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class LLRB(Generic[K, V]):
    """Left-leaning red-black map (stub: empty tree only for first TCR step)."""

    def get(self, key: K) -> V | None:
        return None
