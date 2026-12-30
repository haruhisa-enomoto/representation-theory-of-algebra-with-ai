# Computation: a patched periodic complete resolution

Date: 2026-10-28 01:39:36 JST
Agent: /root
Status: verified-computationally for the exact rational module calculations;
the all-degree deductions use the displayed periodicity.

## Scope and conventions

The ring is the positively graded, two-dimensional Q-algebra

    R=Q[z,s,t,x,y]/(z²,sx,sy,tx,ty),

with every variable of degree one. Let

    L(s,t)=[0 −s −t  0]
           [0  0  0 −t]
           [0  0  0  s]
           [0  0  0  0].

Let G reverse the four coordinates and set Q=L(s,t)+G L(x,y)G.
The module is M=coker D₊, where

    D₊=z·id+Q,    D₋=z·id−Q,

are column-convention maps R(−1)^4→R^4. The native program checks the
kernel-image equalities with the required shifts, and similarly for
the dual maps. This is a full module calculation over R, not a degree
cutoff or a search over a finite family.

The construction is the explicit two-branch calibration in
[the complete-resolution patching note](../../threads/commutative-auslander-reiten/notes/2026-10-28-013936-complete-resolution-patching-and-koszul-deformations.md).
That note's theorem for arbitrary seeds, branch counts, parameter counts
and gluing isomorphisms is a separate agent proof.

## Program and local output manifest

- Native program: [koszul_resolution_patching.m2](../../experiments/commutative-auslander-reiten/koszul_resolution_patching.m2).
- Runner: [koszul_resolution_patching.py](../../experiments/commutative-auslander-reiten/koszul_resolution_patching.py).
- Backend: Macaulay2 1.26.06 over Q, with its bundled `Depth` package.
- Deterministic input; no sampling or random choices.
- Command from the repository root:

```bash
uv run python experiments/commutative-auslander-reiten/koszul_resolution_patching.py
```

Local ignored outputs:

- `data/commutative-auslander-reiten/koszul-resolution-patching.json`
- `data/commutative-auslander-reiten/koszul-resolution-patching.log`

The JSON preserves the runtime version, timestamp, matrices, invariant
values and final assertion marker. Values such as matrices retain native
Macaulay2 syntax as strings; scalar counts and booleans are structured.
The log preserves the native output. The runner rejects a nonzero process
exit or a missing final assertion marker. The complete run passed.

## Certified facts and all-degree consequences

| Object | Exact result |
|---|---|
| R | Dimension two, depth one |
| M | Homogeneous, four minimal generators, depth one |
| D₊D₋ and D₋D₊ | Both zero |
| The alternating complex | Exact in both parities |
| Its R-dual | Exact in both parities |
| Ext¹_R(M,M) | Length ten; annihilator (z,s,t,x,y) |
| Its generator degrees | −1 and nine copies of 0 |
| Ext²_R(M,M) | Length ten |

The alternating matrices and their duals repeat, so the two parity checks
certify an entire doubly infinite totally acyclic complex. Consequently
Ext_R^i(M,R)=0 for every i>0. This conclusion does not extrapolate from
vanishing in finitely many Ext degrees. The complex is minimal at the
homogeneous maximal ideal and has rank four in every degree, so M is
nonfree there.

The same complex gives Ω²M≅M(−2). Thus the two computed self-Ext groups
determine the lengths in both parities: Ext_R^i(M,M) has length ten for
every i>0. The Hilbert series of the first group is t⁻¹+9. All stated
nonzero groups remain nonzero after homogeneous localization and completion.
The example is therefore not an ARC counterexample.
