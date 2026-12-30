# Terminal-core transport of recurrence pairings

Date: 2026-07-30T07:34:37+09:00

Agent: codex, with an independent proof audit by an internal agent

Status: proved/agent

## Theorem

Let `A_i -> B`, for `i=0,1`, be surjective maps of finite-dimensional
`k`-algebras.  Let `M,Q` be finite right `B`-modules, inflated to
`A_i`, and assume `End_B(M)=k`.  Suppose there are exact sequences in
`mod-A_i`

```text
0 -> L_i -> N_i --q_i-> Q -> 0.
```

Applying `Hom_Ai(M,-)` gives connecting maps

```text
delta_i: Hom_B(M,Q) -> Ext^1_Ai(M,L_i).
```

Assume:

1. `ker(delta_0)=ker(delta_1)=H` as subspaces of `Hom_B(M,Q)`;
2. every map `N_i -> M` kills `L_i`.

Then the two composition pairings

```text
Hom_Ai(M,N_i) x Hom_Ai(N_i,M) -> End(M)=k
```

have the same rank.  More precisely, both have the rank of

```text
H x Hom_B(Q,M) -> k,        (u,g) |-> g u.
```

This common rank is the Krull--Schmidt multiplicity of `M` in each `N_i`.
If `N_i=Omega_Ai^(d_i)(M)` for arbitrary positive integers `d_i` and the
common rank is positive, then `pd_Ai(M)=infinity` for both algebras.  The
depths `d_0,d_1` need not agree.

## Proof

The exact sequence from `Hom_Ai(M,-)` identifies the image of

```text
Hom_Ai(M,N_i) -> Hom_Ai(M,Q)=Hom_B(M,Q)
```

with `ker(delta_i)=H`.  Thus the induced map to `H` is surjective.

Applying `Hom_Ai(-,M)` instead gives

```text
0 -> Hom_Ai(Q,M) -> Hom_Ai(N_i,M) -> Hom_Ai(L_i,M).
```

The second hypothesis makes the final displayed map zero.  Precomposition
with `q_i` is therefore an isomorphism

```text
Hom_B(Q,M)=Hom_Ai(Q,M) -> Hom_Ai(N_i,M).
```

For `f:M->N_i` and `g:Q->M`,

```text
(g q_i) f = g(q_i f).
```

Hence the composition pairing for `N_i` is the pullback of the common core
pairing along a surjection in its first variable and an isomorphism in its
second.  Neither changes rank.

Since `End(M)=k`, `M` is indecomposable.  If a composite through an
indecomposable summand not isomorphic to `M` were nonzero, it would be an
invertible scalar endomorphism of `M` and split `M` from that summand.
Thus the pairing rank is exactly the number of `M` summands.

The factorization hypothesis is automatic if `Hom_Ai(L_i,M)=0`.  It is also
automatic when `L_i~=M` and the extension is nonsplit: a nonzero restriction
to `L_i` would be invertible and give a retraction.

## Coordinate-rank corollary

For Claim 57's coordinate module, write

```text
c_i=rank(C_i),   d_i=rank(D_i),   t_i=rank(T_i),
e_i=t_i-c_i-d_i.
```

Then

```text
e_1-e_0 = (t_1-t_0)-(c_1-c_0)-(d_1-d_0).
```

The recurrence multiplicity is therefore preserved exactly when

```text
Delta rank(T)=Delta rank(C)+Delta rank(D).
```

On an identified common parameter base, polynomial stable equivalences

```text
C_1 ~ C_0 direct_sum I_r,
D_1 ~ D_0 direct_sum I_s,
T_1 ~ T_0 direct_sum I_(r+s)
```

up to zero-row and zero-column stabilization certify the equality on the
whole family.

A common algebra quotient alone does not supply a common syzygy core `Q`,
equality of the liftable subspaces, or factorization back to `M`.  Those are
separate hypotheses.  Likewise, the family statement requires an actually
identified common parameter base.

## Canonical implications

- Use the theorem, or the coordinate balance identity, when attempting to
  transport a recurrence across a terminal-arm modification.
- Retain the existing P9666 socle-switch obstruction: its unequal pairing
  ranks show that no proposed common-core data can satisfy all the theorem's
  hypotheses there.
