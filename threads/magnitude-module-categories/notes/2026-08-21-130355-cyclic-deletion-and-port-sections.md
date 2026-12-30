# Cyclic deletion and the port-section reduction

Date: 2026-08-21T13:03:55+09:00
Agent: Codex (GPT-5)

## General primitive-deletion formula

Let `A` be a basic representation-finite bound path algebra over an
algebraically closed field, let `E` be a simple module with primitive
idempotent `e`, and put `B=A/AeA`.  Let `I_E` be the set of indecomposable
`A`-modules having `E` as a composition factor.  Its complement is exactly
`ind B`.

Write

- `a_E` for the number of Auslander--Reiten arrows of `A` having at least
  one endpoint in `I_E`;
- `t_E` for the number of meshes of `A` having at least one endpoint in
  `I_E`;
- `c_E` for the number of arrows of `B` which are not arrows of `A` wholly
  supported on the complement; and
- `r_E` for the number of meshes of `B` which are not meshes of `A` wholly
  supported on the complement.

Define the projected mesh-star excess

```text
R_E=|I_E|-a_E+t_E-1.
```

Then, without a directedness hypothesis,

```text
S(A)-S(B)=R_E+c_E-r_E,                 (1)
```

where `S(C)=chi(C-mod)-rank(C)`.

Indeed, let `N`, `q`, and `m=N-rank(A)` be the numbers of vertices, arrows,
and meshes of the AR quiver of `A`.  If `q_0` and `m_0` count the arrows and
meshes wholly supported on the complement, then

```text
q=q_0+a_E,                 m=m_0+t_E,
q(B)=q_0+c_E,              m(B)=m_0+r_E.
```

Since `B` has `N-|I_E|` indecomposables and rank one less than `A`, comparison
of its mesh count with that of `A` also gives

```text
t_E-r_E=|I_E|-1.                                      (2)
```

Substitution into `S=2m-q` proves (1).  The formula is therefore an exact
relative Euler count, independent of any covering or hammock-injectivity
claim.

## Correction: unfolded and projected hammocks can differ

For a representation-directed algebra, Ringel--Vossieck identify the
radical-depth hammock `H(E)` with the composition hammock supported on
`I_E`; in that setting the intrinsic hammock excess in Claim 3 agrees with
the projected count `R_E`.  This identification is not valid in a cyclic AR
quiver.  Different radical-depth vertices, projectives, arrows, and meshes
may project to the same base-AR data.

The terminal quotient of Iyama IV, Example XDE(3), gives an exact warning.
For its two projectives, the pairs

```text
(unfolded hammock excess, projected mesh-star excess)
```

are

```text
projective 5: (2,2),                 projective 7: (0,1).
```

For projective 7 the unfolded hammock has 25 vertices, 32 arrows, and 17
projectives, hence excess zero, while its projected support gives `R_E=1`.
The Schur-correction contribution is `c_E-r_E=1`, and the surplus drop is
two.  Thus the earlier candidate identity `R_E=e(H(E))` is false; only (1)
is currently proved in the cyclic case.

## Port graph

Let `Gamma` be the AR quiver of a basic representation-finite algebra of
rank `n`.  Put `m=N-n`.  Form a bipartite multigraph `P(Gamma)` with

```text
L_X  for every noninjective indecomposable X,
R_Y  for every nonprojective indecomposable Y.
```

For each AR arrow `X->Y`, join `L_X` to `R_Y` when both ports exist.  If
exactly one exists, retain the arrow as a boundary half-edge at that port.
There is no arrow with zero ports.  To see this, factor an irreducible map
through its image.  Irreducibility makes it a monomorphism or an epimorphism;
a monomorphism out of an injective or an epimorphism into a projective splits.

Let

- `C` be the number of connected components of the internal port graph;
- `h` be its total cycle rank;
- `b` be the number of boundary half-edges.

There are `2m` ports.  If `i` is the number of internal edges, then
`h=i-2m+C`, while the total AR-arrow count is `i+b`.  Consequently

```text
S(A)=2m-|Gamma_1|=C-b-h.                              (3)
```

This turns the inequality into an exact graph-theoretic target.  It is
enough to prove that the port graph is a forest and that `C>=b`.  More
generally, the exact required inequality is `C>=b+h`.

Translation sends an arrow `X->Y`, when `Y` is nonprojective, to
`tau Y->X`, and its inverse exists when `X` is noninjective.  Thus AR arrows
split into cyclic and finite-path translation orbits.  Every finite-path
orbit supplies two boundary half-edges, one at each end.  In particular,
if `u` is the number of finite-path arrow orbits, then `b=2u` and (3) becomes

```text
S(A)=C-2u-h.                                           (4)
```

The components of `P(Gamma)` are precisely the separated sectional
interfaces on which a covering/finite-section argument can act.  This
retains the nonlocal compensation which failed for individual mesh slots,
individual arrow orbits, and individual port components.

## Exact diagnostic evidence

The ignored probe

```text
.research-scratch/magnitude-module-categories/terminal-orbit-profiles.py
```

was run by

```text
uv run python .research-scratch/magnitude-module-categories/terminal-orbit-profiles.py --port-check-only
```

on the terminal Drozd--Kirichenko rejection states of the existing
75-algebra `GF(2)` QPA corpus.  All 422 port components were trees and were
injective on underlying AR vertices.  Eight components, all in
`onepoint_lollipop_P1` or `onepoint_bowtie_P1`, met a tau-orbit more than
once; hence a proof phrased as a literal tau-cut must first lift to a
universal cover.  There were no zero-port arrows.  Componentwise surplus is
not nonnegative: boundary-heavy trees of surplus `-1` are compensated by
boundary-free trees of surplus `+1`.

For terminal XDE(3), the six port components consist of two trees with two
boundary half-edges and surplus `-1`, and four boundary-free trees of surplus
`+1`; their total is `2`, as (3) requires.

The computation used the repository's source-faithful QPA Python binding at
port commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`, coefficient field
`GF(2)`, and the left-module conventions of the corpus.  AR knitting was
exhaustive for every input; no composition-length census or coverage cap was
used.  The `qpa-python` preflight smoke computation passed immediately before
this checkpoint.  This census is discriminating evidence only, not a proof
that port components are always forests.

## Present obstruction

The exact terminal target is now

```text
port components >= boundary half-edges + port cycle rank.
```

Finite-section results of Brenner and the universal-cover diagrams of
Igusa--Todorov are promising for excluding port cycles.  The second and
independent issue is the global boundary balance: a single port tree can
have two or three boundary ends and negative local surplus.  Therefore a
proof must compare all lifted sections at once, or identify a homological
quantity whose global Euler characteristic is (3).

## Canonical implications

- Record the exact cyclic primitive-deletion formula (1).
- Reject the identity between projected mesh-star and unfolded hammock
  excess outside the directed/simple-cover setting.
- Replace the vague terminal stable-reserve problem by the exact port-graph
  inequality `C>=b+h`.

