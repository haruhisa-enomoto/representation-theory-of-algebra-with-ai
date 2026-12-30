# Tensor-splitting reduction: exotic End-residues yield boundedness witnesses

Date: 2026-07-21T23:30:53+09:00
Agent: claude

Conventions: `k` a perfect field (finite fields and characteristic-zero
fields included); algebras are finite-dimensional over `k`; modules are
finitely generated right modules; `|M|` counts non-isomorphic indecomposable
direct summands; self-orthogonal means `Ext^i(M,M) = 0` for all `i > 0`.
For an indecomposable `M`, `End(M)` is a local finite-dimensional
`k`-algebra; its residue division algebra is `End(M)/rad End(M)`.  Call `M`
**exotic** if this residue is a commutative field `L` with `[L:k] >= 2`.
Over a finite field every residue division algebra is a finite field
(Wedderburn), so the only non-exotic case is `L = k`.

## Theorem (tensor-splitting reduction)

Let `A` and `A'` be split finite-dimensional `k`-algebras (i.e.
`A/rad A` and `A'/rad A'` are products of matrix algebras over `k`).  Let
`U = U_1 ⊕ ... ⊕ U_m` and `U' = U'_1 ⊕ ... ⊕ U'_{m'}` be basic
self-orthogonal modules whose indecomposable summands have commutative
End-residue fields of degrees `e_1..e_m` and `e'_1..e'_{m'}`, all separable
(automatic over perfect `k`).  Then `U ⊗_k U'` is a self-orthogonal
`A ⊗_k A'`-module with exactly

```text
|U ⊗ U'|  =  sum_{r,s} gcd(e_r, e'_s)
```

non-isomorphic indecomposable summands, while `|A ⊗ A'| = |A| * |A'|`.

Consequently the boundedness conjecture fails (over `A ⊗ A'`) whenever

```text
sum_{r,s} gcd(e_r, e'_s)  >  |A| * |A'|.
```

In particular:

- **(local case)** if a split local `k`-algebra has a self-orthogonal
  indecomposable `M` with exotic End-residue (`e >= 2`), then `M ⊗ M` over
  the split local algebra `A ⊗ A` is a witness: `|M ⊗ M| = e >= 2 > 1`;
- **(pair case)** if a split 2-simple `k`-algebra has a self-orthogonal
  pair `U_1 ⊕ U_2` (all cross and self Ext vanishing) with `e_1 >= 2`, then
  `U ⊗ U` is a witness over `A ⊗ A`:
  `e_1 + 2*gcd(e_1,e_2) + e_2 >= 2 + 2 + 1 = 5 > 4`;
- **(full-rank case)** if `|U| = |A|` and some `e_r >= 2`, then `U ⊗ U` is
  a witness over `A ⊗ A` since the diagonal contributes
  `sum_r e_r > |A|`.

## Proof

**(1) Künneth.**  Let `P_• -> M`, `Q_• -> M'` be projective resolutions
over `A`, `A'`.  Since `k` is a field, the total complex of `P_• ⊗_k Q_•`
is a projective `A ⊗ A'`-resolution of `M ⊗ M'`, and for finite-dimensional
modules the natural maps

```text
Hom_A(P_i, N) ⊗ Hom_{A'}(Q_j, N') -> Hom_{A⊗A'}(P_i ⊗ Q_j, N ⊗ N')
```

are isomorphisms (both sides additive; reduce to `P_i = e A`,
`Q_j = e' A'`, where both sides are `Ne ⊗ N'e'`).  Taking cohomology of the
total Hom complex and using the Künneth formula over the field `k`:

```text
Ext^n_{A⊗A'}(M ⊗ M', N ⊗ N') = ⊕_{i+j=n} Ext^i_A(M,N) ⊗ Ext^j_{A'}(M',N').
```

For `n >= 1` every term has `i >= 1` or `j >= 1`, so if `U, U'` are
self-orthogonal then so is `U ⊗ U'` (including all cross terms).

**(2) Simple count.**  `rad(A ⊗ A') ⊇ rad A ⊗ A' + A ⊗ rad A'`, the
quotient by which is `(A/rad A) ⊗ (A'/rad A')`, a product of
`M_{n_i}(k) ⊗ M_{n'_j}(k) = M_{n_i n'_j}(k)`: semisimple, so the inclusion
is equality (the displayed ideal is nilpotent).  Hence `A ⊗ A'` is split
with `|A| * |A'|` simples.

**(3) Endomorphism rings and splitting.**  By the degree-zero Künneth
isomorphism, `End(U_r ⊗ U'_s) = End(U_r) ⊗ End(U'_s)`.  Write
`E = End(U_r)`, `E' = End(U'_s)`, with residues `L = F_{q^{e_r}}`-type
fields (or degree-`e` separable extensions in characteristic 0).  Then
`rad E ⊗ E' + E ⊗ rad E'` is a nilpotent ideal of `E ⊗ E'` with quotient
`L ⊗_k L'`, which is semisimple because the extensions are separable; for
finite fields

```text
F_{p^a} ⊗_{F_p} F_{p^b} ≅ product of gcd(a,b) copies of F_{p^lcm(a,b)}.
```

So `E ⊗ E'` has exactly `gcd(e_r, e'_s)` primitive idempotent classes with
commutative semisimple quotient; lifting idempotents, `U_r ⊗ U'_s`
decomposes into `gcd(e_r, e'_s)` indecomposables, pairwise non-isomorphic
(an isomorphism between two of them would produce a matrix-block, i.e. a
noncommutative summand, in the commutative residue `L ⊗ L'`).

**(4) No collisions across distinct pairs.**  Suppose `X` is a common
summand of `U_r ⊗ U'_s` and `U_t ⊗ U'_u` with `(r,s) != (t,u)`, say
`U_r != U_t`.  Then `id_X` factors as a composition through `U_t ⊗ U'_u`,
which by the degree-zero Künneth isomorphism lies in

```text
[Hom(U_t,U_r) ∘ Hom(U_r,U_t)] ⊗ End-part  ⊆  rad End(U_r) ⊗ End(U'_s),
```

because for non-isomorphic indecomposables the two-sided composition lands
in the radical.  So `id_X` would be an idempotent inside
`rad(End(U_r ⊗ U'_s))`, impossible.  Hence the summand count is exactly
`sum_{r,s} gcd(e_r, e'_s)`.  ∎

## Remarks

1. **Tilting inputs cannot help.**  If `U` is a tilting module then
   `A ⊗ A` and `End(U ⊗ U) = End(U) ⊗ End(U)` are derived equivalent, and
   the number of simples is a derived invariant, so
   `sum gcd(e_r,e_s) = |A ⊗ A|` exactly: the inflation cancels.  The same
   holds for any `U` in whose presence `End(U)` is derived equivalent to
   `A` (silting-type inputs).  The reduction is only useful for
   self-orthogonal modules that are not tilting-like — which is exactly the
   territory where BC is open.
2. **Galois picture.**  Over `k = F_p`, an exotic self-orthogonal
   indecomposable with residue `F_{p^2}` is the descent datum of a
   Frobenius-conjugate pair `{M, M^sigma}` of geometrically rigid modules
   with all `Ext` between them vanishing; conjugation makes half of the
   orthogonality conditions automatic.  The reduction converts the excess
   count `|U| > |A|` into the different-looking condition "normal-sized
   self-orthogonal module, one exotic summand".
3. **Search consequence.**  Every self-orthogonal module discovered by any
   search (this thread's and the sibling thread's) should be scanned for
   its End-residue degree; the invariant had not been recorded before.
   A single certified exotic example over a split algebra finishes the
   campaign after one tensor square.
4. Over non-split algebras the same computation applies with
   `|A ⊗ A'| = sum_{i,j} gcd(d_i, d'_j)` over the simple-residue degrees,
   and the criterion becomes an inequality between the `U`-side and
   simple-side gcd-sums.
5. Characteristic-zero case: residues may be noncommutative division algebras;
   the count formula needs the residues commutative (number fields), where
   `L ⊗ L'` splits by the primitive element theorem; quaternionic residues
   give matrix-algebra residues (isomorphic summands) and no count gain.

## Canonical implications

- New primary search target for this campaign: certified self-orthogonal
  modules with exotic End-residue over split algebras (local: single
  indecomposable; 2-simple: any compatible pair with one exotic member;
  n-simple: full-rank family with one exotic member).
- The End-residue scan program
  (`experiments/boundedness-counterexample-claude/end-residue-scan-kronecker-return-python-qpa.py`)
  implements the detection over the sibling thread's Kronecker-return
  masks.
