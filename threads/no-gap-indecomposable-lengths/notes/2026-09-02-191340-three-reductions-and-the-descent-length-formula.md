Date: 2026-09-02T19:13:40+0900
Agent: claude
Type: theory

# Three reductions and the descent length formula

## Scope

BT0(C): if a finite-length indecomposable of length `n > 1` exists in `C`,
one of length `n-1` exists. `k` is a commutative artinian ring or a field.
Everything here is elementary; the point is to locate the open problem
precisely and to set up a computable counterexample stratum.

## Result

1. (proved/agent) Let `C` be a Hom-finite abelian `k`-category (Hom of
   finite length over `k`). Then BT0 for all such `C` is equivalent to BT0
   for all artin `k`-algebras. Bongartz's reduction is field-independent.
2. (proved/agent) Let `A` be a finite-dimensional algebra over a finite
   field `k`, `K/k` a finite Galois splitting field with group `G`,
   `B = A ⊗_k K`. Then `ind A` is in bijection with the `G`-orbits on
   `ind B`, and for `M ∈ ind A` corresponding to the orbit of `N`,

   ```text
   length_A(M) = ( Σ_S |G_S| · [N : S] ) / |G_N|,
   ```

   the sum over the simple `B`-modules `S`, with `G_S`, `G_N` the
   stabilizers. In particular, if `G` acts freely on the simples then
   `length_A(M) = length_B(N)/|G_N|`.
3. (proved/agent, conditional on one literature input) Hereditary artin
   algebras over finite fields satisfy BT0.
4. (trivial, recorded because it bounds any search) For every artin
   algebra the length set contains `[1, L]`, where `L` is the largest
   length of a local or colocal indecomposable, since a local module of
   length `≥ m` has a local quotient of length `m`. A gap at `m` needs
   every indecomposable of length `≥ m` to be neither local nor colocal;
   in particular all projectives and injectives have length `< m`.

## Evidence

### 1. Category version equals the artin algebra version

Take an indecomposable `U` of length `n` and height `h`. Let `C(h)` be the
finite-length objects of height `≤ h` whose composition factors lie among
those of `U`, with simples `S_1,…,S_r`, `E_j = End(S_j)` division rings of
finite length over `k`.

If some `Ext^1(S,T)` has infinite length over `k`, it is infinite
dimensional over `E = End(T)` (left action). Choose `E`-linearly
independent classes `ξ_1,…,ξ_{m-1}` and let `X` be the extension of `S` by
`T^{m-1}` whose push-out along the `i`-th projection is `ξ_i`. Applying
`Hom(-,T)` gives the exact sequence

```text
0 → Hom(S,T) → Hom(X,T) → Hom(T^{m-1},T) = E^{m-1} → Ext^1(S,T),
```

whose last map sends `(e_i)` to `Σ e_i ξ_i` and is injective by
independence. So `Hom(X,T) = Hom(S,T)`, and `Hom(X,T') = 0` for simples
`T' ∉ {S,T}`. Hence `top X = S`: `X` is local of length `m`. This gives
every length `m ≥ 2`, so no gap.

If every `Ext^1(S_i,S_j)` has finite length, the usual universal-extension
induction (Bongartz, arXiv:0904.4609v2 lines 1958--1960, with
`Ext^1(P_i(h-1),S_j)` regarded as a right `E_j`-module of finite length)
produces a progenerator `P(h)` of `C(h)`, and `C(h) ≅ mod Γ` for
`Γ = End(P(h))^op`, an artin `k`-algebra because `C` is Hom-finite. The
indecomposables of `C(h)` of length `< n` are the ones of `C` with these
composition factors and height `≤ h`, so BT0 for `Γ` gives length `n-1`
in `C`. The converse direction is trivial (`mod Γ` is such a `C`).

### 2. Descent length formula over finite fields

`K/k` separable and `End_A(M)/rad` a field (finite fields have no
noncommutative finite division algebras). Then
`End_B(M ⊗ K)/rad = (End_A(M)/rad) ⊗_k K` is a product of fields, so
`M ⊗ K` is multiplicity free, its summands are permuted transitively by
`G`, and every `N ∈ ind B` is a summand of `M ⊗ K` for the unique
`M ∈ ind A` with `N | (M ⊗ K)` (restrict `N` to `A` and take an
indecomposable summand). This gives the orbit bijection.

For simples: `T ⊗ K = ⊕_{S ∈ orbit} S`, multiplicity free, so
`[M ⊗ K : S] = [M : T]` for `S` in the orbit of `T`. Therefore

```text
length_A(M) = Σ_T [M:T] = Σ_{orbits O} [M⊗K : S_O]
            = Σ_O (1/|O|) Σ_{S∈O} Σ_{g∈G/G_N} [gN : S]
            = Σ_S [N:S] · (|G|/|G_N|) / (|G|/|G_S|)
            = Σ_S |G_S| [N:S] / |G_N|.
```

Conversely every pair (split `B_0 = kQ/I`, automorphism `ρ` of `(Q,I)` of
order `d`) gives such an `A`: take `K = F_{q^d}`, `G = ⟨ρ ⊗ σ⟩` acting on
`B_0 ⊗ K`, `A = (B_0 ⊗ K)^G`. If `B_0` is representation-finite, its
indecomposables are defined over `k`, so `ind B = ind B_0` and the
`G`-action is the `ρ`-action. So the finite-field stratum is:

```text
representation-finite split B_0 over F_q, ρ ∈ Aut(Q,I),
length set = { Σ_v |⟨ρ⟩_v| [N:S_v] / |⟨ρ⟩_N| : N ∈ ind B_0 }.
```

A gap in this set is a counterexample to BT0 for artin algebras.

### 3. Hereditary artin algebras over finite fields

A hereditary artin algebra over a finite field is Morita equivalent to the
tensor algebra of a `k`-species, and its length function is the height of
the dimension vector in the root lattice of the associated symmetrizable
Kac--Moody algebra (each simple has length one). Literature input (not yet
source-checked here): Deng--Xiao, *A new approach to Kac's theorem on
representations of valued quivers*, Math. Z. 245 (2003), and Hua's earlier
counting work, show that over a finite field the dimension vectors of
indecomposables are exactly the positive roots. Then no-gap follows from
the Lie algebra: `n_+` is generated by the `e_i`, so `g_β` is spanned by
iterated brackets `[e_{i_r},[…,[e_{i_2},e_{i_1}]…]]`, and a nonzero
bracket of weight `β` has a nonzero inner bracket of weight `β - α_{i_r}`.
Hence every positive root of height `≥ 2` has a positive root of height
one less.

Ringel's `F_2` three-subspace example (arXiv:0912.5002v2, Remark 3) lives
here and is consistent: heights 1,…,5 all occur.

### 4. Search bound

If `M` is local of length `≥ m`, then `M/U` for a suitable `U ⊆ rad M` is
local of length `m`, hence indecomposable. Dually for colocal. So the
length set contains `[1, L]`.

## Canonical implications

- Claim 1 of the ledger extends: the category version is equivalent to
  the artin algebra version, so the open problem is exactly the artin
  algebra case.
- Hereditary artin algebras over finite fields are excluded as
  counterexamples (conditional on Deng--Xiao).
- The first computational stratum is the descent stratum of section 2.
