# Rank-three dimension-27 global-dimension-three exclusion

Date: 2026-07-25T03:19:57+09:00
Agent: codex, with terminal audit by `d27_terminal_audit`
Status: proved/agent (pair/profile relays and Ext-duality obstruction);
verified-computationally (exact dimension-27 census and exhaustive terminal
boxes)

## Result and scope

Every finite-dimensional split basic algebra `A` over an arbitrary field
with exactly three simple modules,

```text
dim A<=27, det C(A)=-1
```

satisfies `gldim(A)>3`.

The computation directly handles loopless strongly connected algebras of
dimension 27. Earlier claims cover smaller dimensions, and the established
convex-component reduction handles reducible quivers. This is a bounded
global-dimension exclusion, not an infinite-global-dimension statement.

## Exact pair and profile relays

The arithmetic frontier is

```text
Cartan weak compositions                       10,518,300
labeled determinant-minus-one Cartans              52,695
labeled strongly connected pairs               35,424,330
two-sided nonnegative second-syzygy pairs       11,978,334
pairs with radical-cube capacity                11,144,241
Cartan orbits                                        2,872
pair orbits                                        929,414.
```

The profile-independent relay leaves 125 pair orbits. Complete profile
enumeration on those pairs gives 37,137 profile orbits; the established
profile screen leaves 1,776, and the all-depth terminal relay reduces these
to nine profiles. All nine share

```text
C = [[1,2,2],[3,3,4],[3,4,5]],
R = [[0,2,3],[1,0,3],[2,3,0]].
```

## Terminal Ext-duality obstruction

An exhaustive independent check tests all 29,415 integer second-Betti
vectors in the nine profiles on both module sides. The radical-tail relay
leaves 88 simple-side candidates and, by itself, does not remove any of the
nine profiles.

Let `B_n^L[i,j]` be the multiplicity of the `j`th indecomposable projective
in degree `n` of the minimal resolution of the left simple `S_i`. Define
`B_n^R` analogously for the transposed opposite-algebra computation. Since
the algebra is split basic, minimality identifies these multiplicities with
Ext dimensions. Vector-space duality gives

```text
Ext_A^n(S_j,S_i) ≅ Ext_(A^op)^n(D S_i,D S_j),
```

and therefore `B_n^R=(B_n^L)^T`.

For every one of the nine profiles, all feasible left candidates force

```text
B_2^L[1,0]=4,
```

while all feasible right candidates force

```text
B_2^R[0,1]=3.
```

These entries must agree by the transpose identity. Thus none of the nine
terminal profiles can occur when `gldim<=3`.

## Computation record

The tracked reproducer, terminal audit, and outputs are

- [`rank-three-dimension27-gldim3-pair-relay.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension27-gldim3-pair-relay.py);
- [`rank-three-dimension27-gldim3-terminal-audit.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension27-gldim3-terminal-audit.py);
- `pair-relay.json`; and
- `terminal-audit.json`.

Run from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-three-dimension27-gldim3-pair-relay.py \
  --output data/cartan-determinant-counterexample/\
rank-three-dimension27-gldim3-pair-relay.json

uv run python experiments/cartan-determinant-counterexample/\
rank-three-dimension27-gldim3-terminal-audit.py \
  --pilot data/cartan-determinant-counterexample/\
rank-three-dimension27-gldim3-pair-relay.json \
  --output data/cartan-determinant-counterexample/\
rank-three-dimension27-gldim3-terminal-audit.json
```

The complete relay uses Python 3.12.11 and deterministic exact integer
arithmetic. The terminal audit checks exact key coverage, both module sides,
profile conventions and reconstruction, every finite Betti box, and the
cross-side transpose condition.
