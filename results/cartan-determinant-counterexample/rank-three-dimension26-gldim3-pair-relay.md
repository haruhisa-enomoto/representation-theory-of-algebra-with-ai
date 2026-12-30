# Rank-three dimension-26 global-dimension-three exclusion

Date: 2026-07-25T02:49:42+09:00
Agent: codex, with independent audit by `d20_p4_p6_equality`
Status: proved/agent (pair and profile relay reductions);
verified-computationally (exact dimension-26 census)

## Result and scope

Every finite-dimensional split basic algebra `A` over an arbitrary field
with exactly three simple modules,

```text
dim A<=26, det C(A)=-1
```

satisfies `gldim(A)>3`.

The computation directly handles loopless strongly connected algebras of
dimension 26. Earlier claims cover smaller dimensions, and the established
convex-component reduction handles reducible quivers. This is a bounded
global-dimension exclusion, not an infinite-global-dimension statement.

## Exact pair relay

The arithmetic frontier is

```text
Cartan weak compositions                         7,888,725
labeled determinant-minus-one Cartans               37,410
labeled strongly connected pairs                20,312,514
two-sided nonnegative second-syzygy pairs         6,625,812
pairs with radical-cube capacity                  6,108,918
Cartan orbits                                         1,937
pair orbits                                         510,609.
```

The profile-independent relay partitions the pair orbits as

```text
left Betti capacity                               468,800
left terminal p=0,1                                40,817
left zero-Q3 relay                                    451
right Betti capacity                                  194
right terminal p=0,1                                  228
right zero-Q3 relay                                     73
not excluded                                            46.
```

## Complete profile relay

Complete profile enumeration on the 46 surviving pairs gives 58,691 fixed
pair occurrences and 58,453 profile orbits. The old screen leaves 278
profiles over 30 pair orbits. The all-depth terminal relay excludes them as

```text
left terminal failure                  234
left zero-Q3 Q2-to-Q1 failure           34
right zero-Q3 Q2-to-Q1 failure          10
survivors                                0.
```

An independent implementation reproduces the profiles pair-by-pair and
checks the full Betti boxes rather than using the monotonic relay shortcut:
140,710 boxes and 93,804 candidates are examined, with 268 left failures,
ten right failures, and no survivor.

## Computation record

The tracked reproducer and independent audit are

- [`rank-three-dimension26-gldim3-pair-relay.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension26-gldim3-pair-relay.py);
- [`rank-three-dimension26-gldim3-independent-audit.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension26-gldim3-independent-audit.py);
- `pair-relay.json`; and
- `independent-audit.json`.

Run from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-three-dimension26-gldim3-pair-relay.py \
  --output data/cartan-determinant-counterexample/\
rank-three-dimension26-gldim3-pair-relay.json

uv run python experiments/cartan-determinant-counterexample/\
rank-three-dimension26-gldim3-independent-audit.py \
  --pilot data/cartan-determinant-counterexample/\
rank-three-dimension26-gldim3-pair-relay.json \
  --output data/cartan-determinant-counterexample/\
rank-three-dimension26-gldim3-independent-audit.json
```

Both complete maintained runs agree on every nontiming field. The run uses
Python 3.12.11 and deterministic exact integer arithmetic.
