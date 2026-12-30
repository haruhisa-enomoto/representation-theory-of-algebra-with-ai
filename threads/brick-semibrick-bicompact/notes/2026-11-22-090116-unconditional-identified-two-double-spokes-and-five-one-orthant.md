# Unconditional identified two-double-spoke bisection, abstract `(3, 1)` stars, and rank-three `(5, 1)` orthant reductions

Date: 2026-11-22T09:01:16+09:00
Agent: Antigravity
Status: proved/agent; not independently audited or owner-checked

## Summary

Work over an algebraically closed field `k` of arbitrary characteristic (with
descent to split algebras over any field `k` via
[Claim 173](../CLAIMS.md#173-endolength-brick-discreteness-universal-localizations-two-term-thick-subcategories-and-base-change-over-arbitrary-fields)).
Let `A` be an `E`-finite finite-dimensional `k`-algebra. Write
`[X, Y]^1 := Hom_{K^b(proj A)}(X, Y[1])`.

1. **Unconditional identified two-double-spoke bisection (Theorem 1):** On any
   triple of rigid `2`-term presilting complexes `(C, L_1, L_2)` with
   `ℤ`-linearly independent `g`-vectors in one closed sign orthant,
   `[L_i, L_j]^1 = [L_i, C]^1 = 0`, `dim [C, L_i]^1 ≤ 2`, and a degree-zero
   morphism `f: L_1 → L_2` inducing a nonzero map `[C, L_1]^1 → [C, L_2]^1` (or
   the dual orientation), `cone([C], [L_1], [L_2])` contains only finitely many
   indecomposable `2`-term presilting complexes. This removes the nilpotent
   endomorphism hypothesis of
   [`2026-11-18-150906`](2026-11-18-150906-four-projective-maps-on-one-spoke-and-one-on-the-other.md)
   (shortening that `(4, 1)` proof substantially).
2. **Unconditional abstract `(3, 1)` star theorem (Corollary 2):** On any triple
   `(Z, L, B)` of rigid `2`-term presilting complexes with independent
   `g`-vectors in one closed sign orthant and `[L, Z]^1 = [B, Z]^1 = [L, B]^1 =
   [B, L]^1 = 0`, `dim [Z, L]^1 ≤ 3`, `dim [Z, B]^1 ≤ 1`, `cone([Z], [L], [B])`
   contains only finitely many indecomposable `2`-term presilting complexes.
3. **Rank-three `(5, 1)` raw orthant resolution (Theorem 3):** For a raw
   projective sign orthant on three labels `(E, L, B)` with
   `dim [E, L]^1 = 5`, `dim [E, B]^1 = 1` (arbitrary Loewy length and arbitrary
   maps between `L` and `B`), `E`-finiteness forces finitely many indecomposable
   `2`-term presilting complexes whenever:
   - `End(E)` acts scalarly on `[E, L]^1` (all `R, U, W`), OR
   - `End(L)` acts scalarly on `[E, L]^1` (all `R, U, W`), OR
   - both act nonscalarly and `r := dim(w S) ≥ 3` for generic `w ∈ [E, L]^1`
     (including all cases with `l := dim(R w) = 2`).
   Within the `(5, 1)` orthant, only the nonscalar case `r = 2, l ≥ 4` with
   `[Z, B]^1 = k` remains open.

---

## 1. Unconditional identified two-double-spoke bisection and `(3, 1)` stars

### Theorem 1 (Unconditional identified two-double-spoke bisection)

Let `A` be `E`-finite over `k = k̄`. Let `C, L_1, L_2 ∈ 2-psilt(A)` be rigid
minimal `2`-term complexes whose `g`-vectors are `ℤ`-linearly independent and
lie in a single closed sign orthant of `ℝ^n`. Assume
```text
[L_i, L_j]^1 = 0   (i, j ∈ {1, 2}),      [L_i, C]^1 = 0   (i ∈ {1, 2}),
dim_k [C, L_1]^1 ≤ 2,                    dim_k [C, L_2]^1 ≤ 2,
```
and suppose there exists a morphism `f ∈ Hom_{K^b}(L_1, L_2)` whose induced map
`f_*: [C, L_1]^1 → [C, L_2]^1` is nonzero. Then `cone([C], [L_1], [L_2])`
contains only finitely many indecomposable `2`-term presilting complexes. The
dual statement (arrows `L_1, L_2 → C` with `f: L_2 → L_1` inducing a nonzero map
`[L_1, C]^1 → [L_2, C]^1`) holds identically.

**Proof.** If `dim [C, L_1]^1 ≤ 1` or `dim [C, L_2]^1 ≤ 1`, the `Ext^1`-quiver
is a subgraph of a three-vertex path with at most one double and one single
edge, which is finite by double-spoke bisection
([`2026-11-18-145554`](2026-11-18-145554-a-double-edge-and-a-single-edge-in-a-projective-corner.md);
[`2026-11-18-151103`](2026-11-18-151103-an-effective-composition-bound-at-a-two-dimensional-projective-spoke.md)).

Assume `dim [C, L_1]^1 = dim [C, L_2]^1 = 2`. In the extension family
`A_{1,1}(L_1, C)` (representing `[C, L_1]^1`), the rigid locus is nonempty
Zariski open by `E`-finiteness and versality
([Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite)),
and `{ω : f_*([ω]) ≠ 0}` is nonempty Zariski open because `f_* ≠ 0`. Pick `ω`
in their intersection; the resulting rigid complex `Z = G_{1,1}(L_1, C)` fits
into an exact triangle
```text
L_1 → Z --π--> C --w--> L_1[1]
```
with `f[1] ∘ w ≠ 0` in `[C, L_2]^1`. Note `[Z] = [C] + [L_1]` lies in the same
closed sign orthant, and `([L_1], [Z], [L_2])` and `([C], [Z], [L_2])` are
`ℤ`-linearly independent triples covering `cone([C], [L_1], [L_2])`.

By Lemma 3 of
[`2026-11-10-232840`](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md),
`[L_1, Z]^1 = [Z, C]^1 = 0`, `dim [C, Z]^1 ≤ 1`, and `dim [Z, L_1]^1 ≤ 1`.
Applying `Hom(L_2, -)` to the triangle gives `[L_2, Z]^1 = 0`. Applying
`Hom(-, L_2[1])` yields the exact sequence
```text
Hom_{K^b}(L_1, L_2) --((-)[1] ∘ w)--> [C, L_2]^1 --π^*--> [Z, L_2]^1 → [L_1, L_2]^1 = 0.
```
Since `f[1] ∘ w ≠ 0`, `π^*: [C, L_2]^1 ↠ [Z, L_2]^1` is surjective and
`dim [Z, L_2]^1 ≤ 2 - 1 = 1`.

1. On `(L_1, Z, L_2)`, the only possibly nonzero degree-one Hom spaces are
   `[Z, L_1]^1` (`≤ 1`) and `[Z, L_2]^1` (`≤ 1`), forming a subgraph of `A_3`,
   hence finite by the quiver-root bound
   ([`2026-11-18-145129`](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md)).
2. On `(C, Z, L_2)`, the only possibly nonzero degree-one Hom spaces are
   `[C, Z]^1` (`≤ 1`), `[Z, L_2]^1` (`≤ 1`), and `[C, L_2]^1` (`= 2`), with
   `π^*: [C, L_2]^1 ↠ [Z, L_2]^1` surjective via `π: Z → C`. This is settled by
   the doubled direct-arrow bisection of
   [`2026-11-18-151103`](2026-11-18-151103-an-effective-composition-bound-at-a-two-dimensional-projective-spoke.md)
   (if `[Z, L_2]^1 = 0` it is a path; if `dim [Z, L_2]^1 = 1`, bisect `C ⇒ L_2`
   by a generic rigid triangle `L_2 → U → C --u--> L_2[1]` with `π^*(u) ≠ 0`,
   so `u ∘ π` spans `[Z, L_2]^1`, forcing `[Z, U]^1 = 0` and
   `dim [U, Z]^1 ≤ dim [C, Z]^1 ≤ 1`, splitting into two subgraphs of simple
   acyclic triangles `Ã_2`, both finite by
   [`2026-11-18-145129`](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md)).

The dual statement follows by passing to `A^{op}`. ∎

### Corollary 2 (Unconditional abstract `(3, 1)` star theorem)

Let `A` be `E`-finite over `k = k̄`, and let `Z, L, B ∈ 2-psilt(A)` have
`ℤ`-linearly independent `g`-vectors in one closed sign orthant, with
```text
[L, Z]^1 = [B, Z]^1 = [L, B]^1 = [B, L]^1 = 0,
dim_k [Z, L]^1 ≤ 3,      dim_k [Z, B]^1 ≤ 1.
```
Then `cone([Z], [L], [B])` contains only finitely many indecomposable `2`-term
presilting complexes.

**Proof.** Bisect `Z → L` by its generic rigid extension `L → Y --π--> Z → L[1]`
(`Y = G_{1,1}(L, Z)`). Then `[L, Y]^1 = [Y, Z]^1 = [B, Y]^1 = 0`,
`dim [Y, L]^1 ≤ 2`, `dim [Z, Y]^1 ≤ 2`, and `π^*: [Z, B]^1 ↠ [Y, B]^1` is
surjective (`dim [Y, B]^1 ≤ 1`).
- On `(L, Y, B)`, only `[Y, L]^1 ≤ 2` and `[Y, B]^1 ≤ 1` can be nonzero →
  finite by double-spoke bisection.
- On `(Z, Y, B)`, if `[Z, B]^1 = 0` or `[Y, B]^1 = 0`, only `[Z, Y]^1 ≤ 2` and
  at most one single edge survive → finite. Otherwise
  `π^*: [Z, B]^1 ≅ [Y, B]^1` (`dim 1`). Attaching the unique rigid extensions
  `B → Z_1 → Z → B[1]` and `B → Y_1 → Y → B[1]` exactly as in
  [`2026-11-18-150906`](2026-11-18-150906-four-projective-maps-on-one-spoke-and-one-on-the-other.md)
  yields `[Y, Z_1]^1 = [Y_1, Z_1]^1 = 0`, a surjection
  `[Z, Y]^1 ↠ [Z_1, Y]^1` induced by `Z_1 → Z`, and an isomorphism
  `[Z_1, Y_1]^1 ≅ [Z_1, Y]^1` induced by `Y_1 → Y`, splitting
  `cone([Z], [Y], [B])` into:
  - `(Z_1, Y_1, B)` (`B` isolated, rank-two bisection),
  - `(Z, Z_1, Y)` (finite by dual Theorem 1 if `[Z_1, Y]^1 ≠ 0`, or rank-two
    bisection if `[Z_1, Y]^1 = 0`),
  - `(Z_1, Y, Y_1)` (finite by Theorem 1 if `[Z_1, Y]^1 ≠ 0`, or isolated
    otherwise). ∎

---

## 2. Rank-three `(5, 1)` orthant reductions

Consider a raw projective sign orthant on three primitive labels `(E, L, B)`
with source `E` and targets `L, B`, `H := [E, L]^1` of dimension `d = 5`, and
`[E, B]^1 = k`, under full integral coverage (`E`-finiteness). Let `R, S` be the
effective local algebras at `L, E` acting on `H`.

### Lemma 3 (`5 × 5` nilpotent subalgebras with `c_2 = 2`)

Let `N ⊆ N_5(k)` be a subalgebra of strictly lower-triangular `5 × 5` matrices
whose projection onto each rectangle
`D_b := {(j, i) : 1 ≤ i ≤ b < j ≤ 5}` (`b = 1, 2, 3, 4`) is surjective. Let
`c_2 := 8 - dim_k proj_{D_2 ∪ D_3}(N) ≤ 2`. If `c_2 = 2`, then all four
subdiagonal linear functionals `Z ↦ Z_{2,1}, Z_{3,2}, Z_{4,3}, Z_{5,4}` on `N`
are nonzero scalar multiples of one another.

**Proof.** Surjectivity onto `D_1, D_2, D_3, D_4` provides `D, B, A, C ∈ N` with
`D_{2,1} = B_{3,2} = A_{4,3} = C_{5,4} = 1`. Then `C A B D = e_{5,1} ∈ N`,
`C A B ∈ e_{5,2} + k e_{5,1}` gives `e_{5,2} ∈ N`, and
`A B D ∈ e_{4,1} + k e_{5,1}` gives `e_{4,1} ∈ N`. Modulo
`span(e_{5,1}, e_{5,2}, e_{4,1}) ⊂ D_2 ∩ D_3`, the remaining five coordinates of
`D_2 ∪ D_3` are `((3,1), (3,2), (4,2), (4,3), (5,3))`. Since `c_2 = 2`,
`dim proj_{D_2 ∪ D_3}(N) = 6`, so `N` has dimension `3` on these five
coordinates while projecting onto both `{(3,1), (3,2), (4,2)}` and
`{(4,2), (4,3), (5,3)}`. Thus there exist scalars `a_{ij}, b_i ∈ k` with
`det([[a_{11}, a_{12}], [a_{21}, a_{22}]]) ≠ 0` such that for all `Z ∈ N`,
```text
Z_{4,3} = a_{11} Z_{3,1} + a_{12} Z_{3,2} + b_1 Z_{4,2},
Z_{5,3} = a_{21} Z_{3,1} + a_{22} Z_{3,2} + b_2 Z_{4,2}.
```
For any `X, Y ∈ N`, `Z = X Y ∈ N^2` satisfies `Z_{3,2} = Z_{4,3} = 0`,
`Z_{3,1} = X_{3,2} Y_{2,1}`, `Z_{4,2} = X_{4,3} Y_{3,2}`, and
`Z_{5,3} = X_{5,4} Y_{4,3}`. Substituting into the first equation gives
`a_{11} X_{3,2} Y_{2,1} + b_1 X_{4,3} Y_{3,2} = 0` for all `X, Y ∈ N`. Since
`X_{3,2}, Y_{2,1}, X_{4,3}, Y_{3,2}` are nonzero functionals on `N`:
- if `a_{11} ≠ 0` and `b_1 ≠ 0`, equality of two nonzero rank-one bilinear forms
  forces `X_{4,3} = λ X_{3,2}` on `N`, contradicting the linear independence of
  `Z_{3,1}, Z_{3,2}, Z_{4,2}` on `N` (from `N ↠ D_2`);
- if exactly one of `a_{11}, b_1` is nonzero, a nonzero rank-one bilinear form
  vanishes identically, contradiction.

Hence `a_{11} = b_1 = 0`. Invertibility then forces `a_{12} ≠ 0` and
`a_{21} ≠ 0`, and `Z_{4,3} = a_{12} Z_{3,2}` on `N`. Substituting `Z = X Y`
into the second equation gives
`a_{12} (X_{5,4} - b_2 X_{3,2}) Y_{3,2} = a_{21} X_{3,2} Y_{2,1}` for all
`X, Y ∈ N`. Since the right-hand side is a nonzero rank-one bilinear form,
`Y_{2,1}` and `X_{5,4}` are both nonzero scalar multiples of `Y_{3,2}` and
`X_{3,2}` on `N`. ∎

### Theorem 3 (Rank-three `(5, 1)` orthant reductions)

Under `E`-finiteness over `k = k̄`, the `(5, 1)` raw projective sign orthant has
only finitely many indecomposable `2`-term presilting complexes in each of the
following cases (for arbitrary effective maps `U, W` between `L` and `B` and
arbitrary Loewy length):

1. **`End(L)` acts scalarly on `H`:** By
   [`2026-11-18-150826`](2026-11-18-150826-two-step-projective-flags-with-maps-between-the-targets.md)
   (transposed remote-scalar section), every cutoff `p ≠ 2` satisfies
   `c_p ≤ min(p, 4 - p) ≤ 1` and is already finite. At `p = 2` (`c_2 ≤ 2`), the
   two three-type cones are `{(2, 0), (3, 0), (2, 1)}` (centre `(3, 0)`,
   canonical inclusion `(2, 0) → (2, 1)` inducing a surjection
   `[(3, 0), (2, 0)]^1 ↠ [(3, 0), (2, 1)]^1` of dimensions `≤ 2`) and
   `{(3, 1), (3, 0), (2, 1)}` (centre `(2, 1)`, canonical inclusion
   `(3, 0) → (3, 1)` inducing a surjection
   `[(3, 1), (2, 1)]^1 ↠ [(3, 0), (2, 1)]^1` of dimensions `≤ 2`). Both are
   finite by Theorem 1 (or double-spoke bisection when a dimension is `≤ 1`).

2. **`End(E)` acts scalarly on `H`:** Adopt the notation `0 ≤ t ≤ e ≤ 5`,
   `h = e - t`, `T(a, b)` (`t ≤ a ≤ b ≤ e`), and `E(α, β)` of
   [`2026-11-18-150826`](2026-11-18-150826-two-step-projective-flags-with-maps-between-the-targets.md),
   where `N = rad R ⊆ N_5(k)` projects surjectively onto `D_1, ..., D_4` and
   onto `E(a, b)` for all `t ≤ a ≤ b ≤ e`.
   - `h ≤ 1`: proved in `2026-11-18-150826`.
   - `h = 2`: For `(t, e) ∈ {(0, 2), (3, 5)}`, every unit-square arrow has
     dimension `≤ 1` and the quiver is acyclic (finite by `2026-11-18-145129`).
     For `(t, e) ∈ {(1, 3), (2, 4)}`, the only unit square with a double arrow
     is `{(2, 2), (2, 3), (3, 3)}`, whose quiver is a path with at most one
     double edge `((3, 3), (2, 2))` and one single edge, finite by double-spoke
     bisection.
   - `h = 3`:
     - For `(t, e) = (1, 4)`, every unit square has arrows `≤ 1` and acyclic
       except `{(2, 2), (2, 3), (3, 3)}`, where `[(3,3), (2,2)]^1 ≤ 2`,
       `[(3,3), (2,3)]^1 ≤ 1`, `[(2,3), (2,2)]^1 ≤ 1`, and the degree-zero
       inclusion `T(2, 2) → T(2, 3)` induces the surjection
       `[(3,3), (2,2)]^1 ↠ [(3,3), (2,3)]^1`, finite by the doubled
       direct-arrow bisection of `2026-11-18-151103`.
     - For `(t, e) = (0, 3)`, rigidity of `T(1, 2)` requires `N` to surject
       onto `{(2, 1), (3, 2)} ⊂ E(1, 2)`, so `c_2 ≤ 1` by Lemma 3 (and dually
       for `(2, 5)`, `T(3, 4)` separates `(4, 3), (5, 4)` so `c_2 ≤ 1`). Then
       `h ≤ 3` and `c_p ≤ 1` finish both cases by `2026-11-18-150826` (and
       alternatively Theorem 1 directly settles `{(2,2), (2,3), (3,3)}` via
       `T(2,2) → T(2,3)` or `T(2,3) → T(3,3)`).
   - `h = 4` (`(t, e) ∈ {(0, 4), (1, 5)}`): Direct inspection of the entry sets
     `E(α, β)` relative to the rigid sets `E(a, b)` shows that **every** arrow
     in **every** unit square adds at most one entry beyond a rigid `E(a, b)`
     (in particular, for `(0, 4)`, `E(2, 3)` misses only `(2,1), (5,3), (5,4)`
     and differs from `E((3,3), (2,2)) = D_2 ∪ D_3` in only one entry `(5,3)`),
     and every three-type quiver is acyclic (`(2,2) → (1,3) → (1,2)` with
     `(2,2) → (1,2)` for `(0, 4)`, and dually `(3,4) → (2,4) → (3,3)` with
     `(3,4) → (3,3)` for `(1, 5)`). Hence every unit square is a subgraph of
     `Ã_2`, finite by `2026-11-18-145129`.
   - `h = 5` (`(t, e) = (0, 5)`, i.e., `U = W = 0`): Rigidity of `T(1, 3)`,
     `T(2, 3)`, `T(2, 4)` forces `N` to surject onto `E(1, 3)` (missing only
     `(3,2), (5,4)`), `E(2, 3)` (missing only `(2,1), (5,4)`), and `E(2, 4)`
     (missing only `(2,1), (4,3)`). Choosing `X, Y, Z, W ∈ N` vanishing on all
     six non-subdiagonal entries `(j, i)` (`j - i ≥ 2`) with
     `(X_{2,1}, X_{4,3}) = (1, 0)`, `(Y_{3,2}, Y_{4,3}) = (1, 0)`,
     `(Z_{3,2}, Z_{4,3}) = (0, 1)`, and `(W_{3,2}, W_{5,4}) = (0, 1)`, the
     products `W Z Y X`, `W Z Y`, `Z Y X` yield `e_{5,1}, e_{5,2}, e_{4,1} ∈ N`,
     and then `Y X`, `Z Y`, `W Z` yield `e_{3,1}, e_{4,2}, e_{5,3} ∈ N` (each
     product vanishes on the other two super-subdiagonal entries). Thus
     `N_5(k)^2 ⊆ N`, so `N` is determined by its subdiagonal projection
     `V = π_sub(N) ⊆ k^4`. Rigidity of `T(a, b)` forces `V` to surject onto
     every pair of coordinates in `k^4`, so `dim V ≥ 2`. Every `E(α, β)` on a
     unit square contains at most three subdiagonal entries (and at most one
     diagonal entry, filled by the scalar `I_5`), and checking all unit squares
     shows that every unit-square quiver has at most two simple arrows (a
     subgraph of `A_3`; for `p = q` all arrows vanish). Hence finite by
     `2026-11-18-145129`.

3. **Both `End(E)` and `End(L)` nonscalar with `r := dim(w S) ≥ 3`:** For
   generic `w ∈ H`, `R w + w S = H` gives `l + r ≥ 6` (`l := dim(R w) ≥ 2`,
   `r ≥ 3`). With rigid triangle `L → Z --π--> E --w--> L[1]`, we have
   `dim [E, Z]^1 = 5 - r ≤ 2`, `dim [Z, L]^1 = 5 - l ≤ 3`, and
   `π^*: [E, B]^1 ↠ [Z, B]^1`.
   - On `(L, Z, B)`, `[Z, L]^1 ≤ 3` and `[Z, B]^1 ≤ 1` with all other `Ext^1`
     zero → finite unconditionally by Corollary 2 (covering both `l ≥ 3` and
     `l = 2`).
   - On `(E, Z, B)`, `[E, Z]^1 ≤ 2`, `[E, B]^1 = 1`, and
     `π^*: [E, B]^1 ↠ [Z, B]^1`. If `[Z, B]^1 = 0`, double-spoke bisection
     applies; if `dim [Z, B]^1 = 1`, attaching `E_1 = G_{1,1}(B, E)` and
     `Z_1 = G_{1,1}(B, Z)` splits `cone([E], [Z], [B])` into `(E_1, Z_1, B)`
     (rank-two bisection), `(E, E_1, Z)`, and `(E_1, Z, Z_1)`, both finite by
     Theorem 1. ∎

## Canonical implications

- Strengthens `2026-11-18-150906` by removing the nilpotent endomorphism
  hypothesis from identified two-double-spoke cones and adding unconditional
  abstract `(3, 1)` star finiteness.
- Closes both scalar-endpoint cases and all nonscalar `r ≥ 3` (including `l = 2`)
  cases of the first open rank-three raw orthant `(5, 1)`, leaving only
  `r = 2, l ≥ 4` with `[Z, B]^1 = k` inside `(5, 1)`.
