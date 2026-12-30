# The rejection boundary is new arrows minus new meshes

Date: 2026-08-21T05:29:25+09:00
Agent: Codex (GPT-5)

## Scope

Retain the representation-directed primitive-idempotent deletion setup of
Claims 3--4. Thus `B=A/AeA`, `H=H_E` is the simple composition hammock,
`p=p_E` is the number of projective hammock vertices, `x=x_E` is the number
of crossing arrows, and `c=c_E` is the number of new irreducible arrows in
`B-mod`.

This note identifies the boundary defect exactly. It also corrects an
overstatement in the former live route: `m_E<=c_E` is a sufficient
Nakayama-overlap bound, but the exact boundary target is smaller unless one
also proves that all Nakayama slots are occupied.

## Crossing arrows are crossing meshes

Let `r_E` be the number of almost-split meshes of `B-mod` which are not
already meshes of `A-mod` supported entirely outside `H`.

Every entering arrow `M->Y`, with `M` outside and `Y` in `H`, belongs to the
almost-split sequence ending at `p=tau^-(M)`. Claim 4 shows that `p` is a
projective vertex of `H` other than its source. Conversely, if a mesh of
`A-mod` ends at a vertex `p` in `H` and starts outside `H`, additivity of the
composition-factor function `dim_E` and thinness at the projective hammock
boundary give exactly one crossing middle summand, with multiplicity one.
Thus entering arrows are in bijection with the `A`-meshes which start outside
and end in `H`.

Dually, leaving arrows are in bijection with the `A`-meshes which start in
`H` and end outside. The meshes internal to `H` are exactly its
nonprojective vertices, so their number is `N_E-p_E`.

Let `N` and `n` be the number of indecomposable `A`-modules and the rank of
`A`. The total number of `A`-meshes is `N-n`. Hence the number of old meshes
supported entirely in the complement is

```text
(N-n) - (N_E-p_E) - x_E.
```

There are `N-N_E` indecomposable `B`-modules and `rank(B)=n-1`, so `B-mod`
has `(N-N_E)-(n-1)` meshes. Subtraction gives

```text
r_E=x_E-(p_E-1).                                   (1)
```

In particular, Claim 3's boundary term has the exact interpretation

```text
delta_E=p_E-1+c_E-x_E=c_E-r_E.                     (2)
```

Thus the directed primitive-deletion inequality is exactly the statement
that rejection creates at least as many irreducible arrows as meshes.

## Schur-complement form

Order the indecomposables with the complement first and `H` second. Let `D`
be the Hom-dimension matrix of `A-mod`, and put `K=D^{-1}`. Write subscripts
`B,H` for the resulting blocks. Since `A` is representation-directed, its
indecomposable category is standard, and `K` is the mesh matrix.

The Hom matrix of `B-mod` is the principal block `D_BB`, whereas the Hom
matrix of the factor category

```text
A-mod/[B-mod] ~= k(H)
```

is the complementary Schur block `K_HH^(-1)`. The block inverse formula
therefore gives the new `B`-mesh matrix as

```text
K^B=(D_BB)^(-1)
   =K_BB-K_BH (K_HH)^(-1) K_HB.                    (3)
```

Old irreducible arrows between `B`-objects remain irreducible in `B-mod`,
and an old mesh whose endpoints are in `B` has all of its middle terms in
`B` by additivity of `dim_E`; hence it remains an almost-split mesh in the
Serre subcategory `B-mod`. Consequently the correction

```text
C_E=K_BB-K^B=K_BH (K_HH)^(-1) K_HB                (4)
```

has one positive mesh-matrix contribution for each new irreducible and one
negative contribution for each new mesh. In particular,

```text
sum of all entries of C_E = c_E-r_E=delta_E.        (5)
```

Equation (4) is the exact radical-layer map sought in the preceding note:
`(K_HH)^(-1)` is the Hom matrix of the finite hammock, so Iyama's eta
ladders control the middle factor of the correction.

## Nakayama-overlap comparison

Let `m_E` be Claim 4's overlap. Its set-theoretic inequality and (1) give

```text
r_E=x_E-(p_E-1)<=m_E.
```

Equality holds precisely when the entering image together with the
Nakayama-translated leaving image covers every non-source projective hammock
vertex. The existing 373 directed deletions all have this coverage. In every
one of them, the negative entries of (4) are exactly the `m_E=r_E` predicted
new translation pairs, while the positive entries are exactly the `c_E` new
arrows. This is finite diagnostic evidence, not a proof of coverage or of
`c_E>=r_E`.

The discriminating `D5_quot_0` deletion shows why the remaining statement is
global. It has five new meshes and seven new arrows, but one of the new mesh
targets receives no new arrow. In the linearly oriented `A5_o0001_r00`
deletion, three new meshes have sources `1,2,3`, whereas the three new arrows
have sources `2,3,4`. Thus neither targetwise nor sourcewise pairing is valid;
Iyama rejection moves the correction along finite ladders before it
minimalizes.

## Literature check

Drozd, *Rejection lemma and almost split sequences*, arXiv:2004.01911v1, was
added to the ignored reference workspace and checked at source lines
1091--1270. Its Section 6 gives explicit almost-split changes for rejection of
one bijective lattice over an order. It confirms the ladder-like local pattern
but does not cover primitive-idempotent deletion of a simple composition
hammock, so it does not settle (2).

## Current obstruction

The exact remaining directed statement is

```text
c_E>=r_E.                                           (6)
```

The Schur correction (4) decomposes empirically into finite rejection
ladders, each having at least as many positive arrow terms as negative mesh
terms. A proof must establish that nonnegative Euler property for the
minimalized restriction complexes. Claim 4's stronger route remains
available: prove Nakayama-slot coverage `r_E=m_E`, then prove `m_E<=c_E`.

## Canonical implications

- Record (1)--(5) as a proved claim.
- Replace `m_E<=c_E` as the alleged exact frontier by the exact inequality
  `c_E>=r_E`; retain the overlap inequality as a sufficient strengthening.
- Keep the full conjecture open.
