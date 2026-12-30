Date: 2026-07-17T09:51:45+09:00
Agent: codex
Type: proof
Strand: representation-directed zero-flux
Related strands: E-orthogonality, Gate A, Hom--Schur converse

# Effective restricted Euler classes are projective in the representation-directed case

## Theorem

Let `A` be a basic representation-directed finite-dimensional algebra over an
algebraically closed field and let `E` be any set of indecomposable
`A`-modules.  Put

```text
H_E(X,Y)=dim_k Hom_A(X,Y),
h_E(M)_X=dim_k Hom_A(X,M),
u_E(M)=H_E^(-1)h_E(M).
```

Assume

```text
u_E(M)>=0 for every M in mod A.                         (G1)
```

Then for every module `M`, the restricted representable

```text
F_E(M)=Hom_A(-,M)|_(add E)
```

is projective over `End_A(direct sum E)`.  Equivalently, if
`rho_M:T_M->M` is the minimal right `add E`-approximation, then

```text
Hom_A(add E,ker rho_M)=0.                               (A1)
```

Thus the E-orthogonality target in claims 111--113 is proved at its
empirically predicted G0+G1 strength in the representation-directed
algebraically closed scope.  Here G0 is automatic: representation-directed
indecomposables are bricks and a Hom-compatible order makes `H_E`
unitriangular.

This theorem is not OP and does not by itself prove the Hom--Schur converse
or the profile identity.  It closes Gate A's former subtarget (A1); the
remaining full-gate input in claim 112 is End-dominance (A2), equivalently
the cover-rigidity/stable-once package after the recorded reductions.

## Proof

We induct on `|E|`.  The empty case is trivial.  Choose a Hom-minimal object
`X in E`, meaning

```text
Hom_A(U,X)=0 for every U in E-{X},
```

and put `U=E-{X}`.  In a Hom-compatible order with `X` first,

```text
H_E = [ 1   b ],       b_Y=dim Hom_A(X,Y),
      [ 0  H_U ]
```

and hence

```text
u_U(M)=H_U^(-1)h_U(M)>=0                               (1)
```

for every `M`.  The inductive hypothesis applies to `U`.

Let `rho:T->M` be the minimal right `add U`-approximation.  By induction,
`F_U(M)` is projective.  Since `F_U(rho)` is its projective cover, it is an
isomorphism.  Thus, for `K=ker rho`,

```text
Hom_A(add U,K)=0,                                      (2)
```

and if `m` is the multiplicity vector of `T`, then

```text
m=u_U(M).                                              (3)
```

The only point is to prove `Hom_A(X,K)=0`.

Suppose otherwise, and choose an indecomposable direct summand `Z` of `K`
with `Hom_A(X,Z)!=0`.  Write `K=Z direct-sum K'` and set `V=T/Z`.  The
quotient map

```text
q:T->V                                                  (4)
```

is again a minimal right `add U`-approximation and has kernel exactly `Z`.
Indeed, `V->im rho` has kernel `K'`.  Given `g:U_0->V` with
`U_0 in add U`, compose with `V->im rho` and lift through `rho`; the
difference from `g` lands in `K'` and is zero by (2).  Thus (4) is a right
approximation.  If `qa=q`, then `rho a=rho`, so right minimality of `rho`
forces `a` to be invertible.  This proves minimality of (4).

By (2), `Hom_A(add U,Z)=0`; hence applying `F_U` to (4) makes it an
isomorphism.  Consequently

```text
u_U(V)=m.                                              (5)
```

The `X`-coordinate of `H_E u_E(V)=h_E(V)`, together with (G1), now gives

```text
dim Hom_A(X,V)
 = u_X(V)+b u_U(V)
 >= b m
 = dim Hom_A(X,T).                                    (6)
```

On the other hand, the exact sequence

```text
0 -> Z -> T -> V -> 0                                  (7)
```

has `Hom_A(X,Z)!=0`.  Hence the map
`Hom_A(X,T)->Hom_A(X,V)` has a nonzero kernel.  In view of (6), it cannot be
surjective, and the long exact sequence of (7) yields

```text
Ext_A^1(X,Z)!=0.                                      (8)
```

If `X` is projective, this is impossible.  Otherwise AR duality gives a
nonzero stable map `Z->tau X`.  Together with a nonzero map `X->Z` and the
two radical maps through a summand of the almost-split middle term

```text
tau X -> theta X -> X,
```

it forms an oriented cycle of nonisomorphisms.  If either `X->Z` or
`Z->tau X` is an isomorphism, collapse that isomorphism; the remaining
maps still form such a cycle.  This contradicts representation-directedness.
Therefore

```text
Hom_A(X,K)=0.                                         (9)
```

It remains to build the projective model of `F_E(M)`.  By (9),
`Hom_A(X,T)->Hom_A(X,M)` is injective.  From the first row of the block
equation and (3),

```text
u_X(M)=dim Hom_A(X,M)-b m>=0.                          (10)
```

Choose `u_X(M)` maps `X->M` whose classes complement the image of
`Hom_A(X,T)`.  Together with `rho` they define

```text
tilde rho:T direct-sum X^(u_X(M)) -> M.                (11)
```

For every object of `U`, applying `Hom_A(-,(11))` is an isomorphism by the
inductive construction and `Hom_A(U,X)=0`.  At `X` it is an isomorphism by
the chosen complement and (10).  Hence

```text
F_E(tilde rho):F_E(T direct-sum X^(u_X(M))) -> F_E(M)
```

is an isomorphism.  Its source is projective, proving that `F_E(M)` is
projective.  Induction completes the proof.

## Checks against the prior frontier

- For `|E|=1`, the proof is the brick/Hom-orthogonal stratum already proved
  in `2026-07-17-020103-claude-eorth-stratum-theorems-and-lstar-reduction.md`.
- For a one-directional pair `X->Y`, the induction recovers that note's
  representation-directed Theorem B without the separate `(L*)` analysis.
- The quotient-by-a-kernel-summand step is the kernel-summand reduction from
  the same note, now used with the already proved `U`-orthogonality.
- The obstruction in a merely acyclic linear category is avoided exactly at
  (8): abelian kernels/quotients and AR duality turn a hidden composition
  relation into a forbidden cycle.

## Consequence for the OP program

Claim 112's chain closure may now take (A1) unconditionally from G1 in this
scope.  At a minimal missing quotient, the remaining mathematical target is
the full-Schur-gate inequality

```text
[K,K] > dim Ext_A^1(K,K),                              (A2)
```

or the sufficient cover-rigidity, stable-once, and rigidity statements in
claims 112--113.  Proving (A2) would close the Gate A converse route; it would
still need to be connected to a profile-reversal mechanism to prove OP.

## Proposed ledger changes

- Change E-orthogonality (A1) from `open` to `proved/agent` at G1 strength
  for representation-directed algebras over an algebraically closed field.
- Retain the earlier batteries as independent computational confirmation,
  not as proof evidence needed by the theorem.
- In claim 112, remove (A1) from the open Gate A list and leave End-dominance
  (A2), or its cover-rigidity/stable-once refinement, as the exact residue.
- Keep weak OP and graded OP open.
