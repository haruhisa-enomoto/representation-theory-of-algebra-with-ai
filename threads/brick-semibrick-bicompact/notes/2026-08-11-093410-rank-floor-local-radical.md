# A stable-corner rank floor is a local-radical rank jump

Date: 2026-08-11T09:34:10+09:00
Agent: codex

## Result

Use the canonical presentations and denominator of claims 50--51:

```text
0 -> K -> D -> C -> 0,            0 -> B -> U -> Q -> 0,
W=Hom_A(D,Q)i+q Hom_A(K,U) subset Hom_A(K,Q).                  (1)
```

Assume that the stable corner `Hom_A(K,Q)/W` is nonzero.  Choose a map
`phi:K->Q` of minimum rank among all maps outside `W`, and write its image
factorization as

```text
K --p->> M --j>-> Q.                                             (2)
```

Then:

1. `M` is indecomposable.
2. For every noninvertible `h in End_A(M)`, one has
   `j h p in W`.
3. Hence either `M` is a brick, or every nonzero
   `h in rad End_A(M)` gives a strict rank-jump pencil

   ```text
   j(h+lambda 1_M)p,              lambda in k,                  (3)
   ```

   whose special member lies in `W`, whose nonzero-parameter members lie
   outside `W`, and whose ranks jump from `rank(h)` to `dim_k M`.

Let

```text
alpha in Ext^1_A(C,M),            beta in Ext^1_A(M,B)           (4)
```

be the two nonzero classes associated with (2) by claim 51.  The radical is
invisible to their corner product:

```text
beta (h alpha)=(beta h) alpha=0       for h in rad End_A(M),
beta alpha!=0.                                                   (5)
```

Thus the minimum outside-rank mediator is a genuine brick, or it is an
indecomposable local object whose radical collapses entirely into canonical
factorizations.  In the latter case, if `h alpha` is nonzero, then
`alpha,h alpha` are linearly independent in `Ext^1_A(C,M)`; dually, if
`beta h` is nonzero, then `beta,beta h` are linearly independent in
`Ext^1_A(M,B)`.  The only remaining local-radical escape is simultaneous
annihilation of the two boundary classes by the relevant radical directions.

## Proof

Suppose that `M=M_1 direct-sum M_2` with both summands nonzero, and let
`e_1,e_2` be the two projections in `End_A(M)`.  Since `p` is epic and `j`
is monic, the maps

```text
phi_r=j e_r p,                    r=1,2,
```

are nonzero and have rank strictly smaller than `rank(phi)=dim_k M`.
Minimality of `phi` outside `W` therefore puts both `phi_1` and `phi_2` in
`W`.  Their sum is `phi`, contradicting `phi notin W`.  Hence `M` is
indecomposable.

By the Fitting lemma, `End_A(M)` is local.  If `h` is a nonzero nonunit,
then

```text
0 < rank(jhp)=rank(h) < dim_k M.
```

The minimum choice of `phi` again forces `jhp` into `W`; the zero
endomorphism is harmless.  This proves assertions 1 and 2.  If the radical
vanishes, the local endomorphism ring is a division ring and `M` is a brick.
Otherwise choose nonzero `h` in its radical.  Since `1_M+lambda^(-1)h` is a
unit for every nonzero scalar `lambda`, `h+lambda 1_M` is invertible.
Moreover,

```text
[j(h+lambda 1_M)p]=lambda[jp]
```

in the stable corner because `[jhp]=0`.  This proves every assertion about
the pencil (3).

By claim 51, `beta alpha=delta(phi)` is nonzero.  Replacing `phi` by `jhp`
in the same naturality calculation gives

```text
delta(jhp)=beta (h alpha)=(beta h) alpha.
```

The left side is zero because `jhp` belongs to `W`, proving (5).  Finally,
the radical of a finite-dimensional algebra is nilpotent.  If a nonzero
`h alpha` were a scalar multiple `c alpha`, nilpotence would give
`0=h^n alpha=c^n alpha`, hence `c=0`, a contradiction.  Thus
`alpha,h alpha` are independent.  The dual argument proves the assertion
for `beta,beta h`.

## Bimodule interpretation

For the fixed mediator `M`, the composition map of claim 51 is naturally
balanced over `End_A(M)`:

```text
R_M tensor_(End_A(M)) L_M -> Corner(K,Q),                       (6)
```

where

```text
L_M=Hom_A(K,M)/Hom_A(D,M)i,
R_M=Hom_A(M,Q)/q Hom_A(M,U).
```

For the distinguished cyclic tensors represented by `p` and `j`, assertion
2 says that the sandwich map

```text
End_A(M) -> Corner(K,Q),             h |-> [jhp]                 (7)
```

kills `rad End_A(M)` but not `1_M`.  It therefore descends to a nonzero
linear map from the residue division algebra of `End_A(M)`.  Over an
algebraically closed field that residue is `k`, so the isotrivial pencil (3)
accounts for exactly the scalar line through the original corner class.

This explains why rank-floor pencils need not themselves produce infinitely
many brick images: all nonzero members of (3) have the same kernel, image
`M`, and cokernel up to the automorphism `h+lambda 1_M`.  Further progress
must use the two independent first-extension directions in (5), when they
occur, or rule out the simultaneous radical-annihilation residue by the
canonical label filtrations.

## Canonical implications

- Every nonzero stable corner has a minimum outside-rank indecomposable
  mediator; it is a brick or a local-radical obstruction of the exact form
  (3)--(5).
- The strict rank-floor branch is not an arbitrary determinantal family.  Its
  nonbrick part is an isotrivial radical-to-unit pencil, and the radical kills
  the associated nonzero Yoneda product.
- A surviving nonzero radical action on either first-extension factor gives
  two linearly independent first-extension classes.  The residual case is
  radical annihilation on both sides.
