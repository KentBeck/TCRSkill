# LLRB map — implementation plan

Rough order for building a left-leaning red-black map with tests (TCR-friendly: small steps; later steps build on earlier ones).

## Phase A — Map semantics on a tree

1. **Empty `get`** — any key → `None` (done).
2. **`put(k, v)` + `get(k)`** — single entry: root holds `(k, v)`; other keys still `None`.
3. **Two keys** — order left/right by key; both retrievable.
4. **Duplicate key** — second `put` updates value; still one logical entry.

## Phase B — LLRB insert mechanics (Sedgewick-style)

5. **Three ascending keys** (e.g. 1, 2, 3) — first time balance must run: **rotate** / **color flip** so invariants hold.
6. **Right-leaning red** — if insert creates a red right child, **rotate left** at parent.
7. **Two reds in a row on the left** — **rotate right** at grandparent (or equivalent local fix).
8. **Two red children** — **color flip** at parent (push red up).
9. **Mixed sequences** — hand-picked orders (descending, zig-zag) plus **property tests** or invariant checks: **black-height** same on all leaves, **no right-leaning red edge**, no two reds in a row on the search path (depending on how “red” is represented).

## Phase C — Hardening

10. **Larger batches** — many `put`s vs a slow reference (e.g. a `dict` built from the same ops) or **randomized** insert-only fuzzing.
11. **Optional** — `__len__`, ordered iteration, `__contains__`.

## Phase D — Delete (optional “full” tree)

12. **Delete** — usually last and largest: delete min, delete leaf, delete with one/two children, **borrow** / **merge** / **rotate** / **flip** to restore LLRB. Often split into smaller cases first, then generalize.

## Dependency summary

**A → B → C → D:** finish Phase A (2–4), then insert balancing (5–9), then hardening (10–11), then delete (12) if desired.
