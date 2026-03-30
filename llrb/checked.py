from __future__ import annotations

from typing import Generic, TypeVar

from llrb.invariants import check_llrb_invariants
from llrb.tree import LLRB

K = TypeVar("K")
V = TypeVar("V")


class CheckingLLRB(LLRB[K, V]):
    """``LLRB`` that runs ``check_llrb_invariants`` after every ``put`` and ``delete``."""

    def put(self, key: K, value: V) -> None:
        super().put(key, value)
        check_llrb_invariants(self._root)

    def delete(self, key: K) -> bool:
        r = super().delete(key)
        check_llrb_invariants(self._root)
        return r
