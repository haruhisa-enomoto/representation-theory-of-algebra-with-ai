# Stratum P-51: the test concentrates at the top Ext, and its first layer is a grade condition

Date: 2026-07-31T22:32:00+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Three consequences of the finite test (claim 58), all for an artin
algebra `A` with `id(_AA) = n < ∞`. Notation: for a nonzero finitely
generated left module `M` put

```text
e(M) := sup{ i ≥ 0 : Ext^i_A(M, A) ≠ 0 }   ∈  {-∞, 0, 1, …, n}
```

(`e(M) = -∞` means `Ext^i(M,A) = 0` for every `i ≥ 0`, `Hom` included;
`e(M) ≤ n` because `id(_AA) = n`).

## 1. GSC implies the Strong Nakayama Conjecture on this range

**Theorem P51-1.** Let `id(_AA) < ∞`. If some nonzero finitely
generated left module `M` has `e(M) = -∞`, then `A` is not Gorenstein
and `id(A_A) = ∞`; so `A` refutes GSC. Consequently

- GSC implies the Strong Nakayama Conjecture (Colby--Fuller) for every
  algebra with `id(_AA) < ∞`;
- GSC implies the Generalized Nakayama Conjecture (Auslander--Reiten)
  for every such algebra, since GNC says exactly `e(S) ≥ 0` for every
  simple `S`.

Proof. `Ext^{≥1}(M,A) = 0` makes `M` semi-Gorenstein-projective.
`Hom(M,A) = 0` with `M ≠ 0` makes `M` non-torsionless, hence not
Gorenstein-projective. So `A` is not left weakly Gorenstein, and
claim 48(b) with `id(_AA) < ∞` gives `id(A_A) = ∞`. ∎

Equivalently in `GP.dim` terms: `Ext^{≥1}(M,A) = 0` forces
`GP.dim M ≤ 0` whenever `GP.dim M < ∞` (Chen 2547), i.e. `M`
Gorenstein-projective, i.e. torsionless — contradiction. So
`GP.dim M = ∞` and `A` is not Gorenstein.

This is the general-`n`, left-finite version of claim 30(d), which
recorded the same phenomenon at `n = 2` in the `𝒯 = {grade = ∞}`
coordinates.

## 2. The test concentrates at the top Ext

Assume from now on `e(S) ≥ 0` for the simple `S` under consideration
(otherwise §1 already decides the algebra), and write `e = e(S)`.

**Lemma P51-2 (free torsionfreeness).** For `e ≥ 1` and every
`m ≥ e`, the module `Ω^m S` is `(m - e + 1)`-torsionfree.

Proof. For `j ≥ e` we have `Ext^1(Ω^j S, A) ≅ Ext^{j+1}(S,A) = 0`, so
in `0 → Ω^{j+1}S → P_j → Ω^j S → 0` the inclusion is a left
`add(A)`-approximation (dualizing, `P_j^* → (Ω^{j+1}S)^*` is onto).
Hence `℧(Ω^{j+1}S) = Ω^j S` up to projective summands for `j ≥ e`, so
`℧^{i-1}(Ω^m S) = Ω^{m-i+1}S` for `1 ≤ i ≤ m - e + 1`, and each of
these is a syzygy with positive index, hence torsionless. Now apply
Ringel--Zhang 4.4 (`Ext^i(Tr X, A) = 0` for `1 ≤ i ≤ t` iff
`℧^{i-1}X` is torsionless for `1 ≤ i ≤ t`). ∎

**Theorem P51-3 (sharpened finite test).** Let `id(_AA) = n < ∞`. The
following are equivalent:

```text
(1) A is Gorenstein;
(2) e(S) ≥ 0 and Ω^{e(S)}S is Gorenstein-projective, for every
    simple left module S;
(3) Ω^n S is Gorenstein-projective for every simple left module S.
```

Moreover, if these hold then `GP.dim S = e(S)` for every simple and
`max_S e(S) = n`.

Proof. (3) ⟺ (1) is claim 58. For a simple `S` with `e = e(S) ≥ 0`,
`Ext^i(Ω^e S, A) ≅ Ext^{i+e}(S,A) = 0` for `i ≥ 1`, so `Ω^e S` is
semi-Gorenstein-projective and it is Gorenstein-projective iff it is
`∞`-torsionfree. By the proof of Lemma P51-2 the `℧`-orbit of `Ω^m S`
(`m ≥ e`) passes through `Ω^e S` after `m - e` free steps and then
continues along the `℧`-orbit of `Ω^e S`; so `Ω^m S` is
`∞`-torsionfree iff `Ω^e S` is. With `m = n` this is (2) ⟺ (3). If
`e = -∞` for some simple, both (1) and (2) fail, by §1. The
`GP.dim` statement is Chen 2547 (`GP.dim M = e(M)` once
`GP.dim M < ∞`), and `max_S GP.dim S = gl.GP.dim A = G.dim A = n`
(claim 58 §1). ∎

So the finitely many test modules may be taken at the position of the
top nonvanishing Ext, not at the uniform position `n`. Everything
above that position is free.

## 3. The first layer is a grade condition on the top Ext

**Theorem P51-4.** Let `S` be simple with `e = e(S) ≥ 2`, and put
`G = Ω^e S`. Then

```text
coker( φ_G : G → G** )  ≅  Hom_{A^op}( Ext^e_A(S, A), A ) ,
```

and hence `G` is reflexive iff `grade Ext^e_A(S,A) ≥ 1`. (`Ext^e(S,A)`
is a right module; `grade X ≥ 1` means `Hom_{A^op}(X,A) = 0`.)

Proof. Write `U = Ω^{e-1}S`, `P = P_{e-1}`, so `0 → G → P → U → 0` is
exact and `X := Ext^1(U,A) ≅ Ext^e(S,A) ≠ 0`. Dualizing,

```text
0 → U* → P* → G* → X → 0 ,
```

so with `C := im(P* → G*)` we get `0 → U* → P* → C → 0` and
`0 → C → G* → X → 0`. Dualizing the second,

```text
0 → X* → G** →^π C* → Ext^1(X,A) .
```

Dualizing the first gives `0 → C* → P → U**`, where `P → U**` is
`φ_U ∘ (P ↠ U)`; hence `C*`, viewed inside `P`, is the preimage of
`ker φ_U = K(U)`. Since `e ≥ 2`, `U = Ω^{e-1}S` is a syzygy, hence
torsionless, so `K(U) = 0` and `C* = G` as submodules of `P`.
Naturality of `φ` on `G ↪ P` (with `φ_P` an isomorphism) says the
composite `G →^{φ_G} G** →^π C* = G` is the identity. So `π` is split
epi, `G** ≅ φ_G(G) ⊕ X*`, and `coker φ_G ≅ X*`. ∎

Equivalently `Ext^2_{A^op}(Tr G, A) ≅ Hom_{A^op}(Ext^e(S,A), A)`: the
second layer of the `∞`-torsionfreeness test is computed exactly by
the grade of the top Ext module.

**Corollary P51-5 (a computable refutation criterion).** Let
`id(_AA) = n < ∞`. If some simple left module `S` has `e(S) ≥ 2` and

```text
Hom_{A^op}( Ext^{e(S)}_A(S, A), A ) ≠ 0 ,
```

then `Ω^{e(S)}S` is not reflexive, hence not Gorenstein-projective,
hence `A` is not Gorenstein and `id(A_A) = ∞`: `A` refutes GSC.
Contrapositive: GSC implies that for every algebra with
`id(_AA) < ∞` and every simple `S`,
`grade Ext^{e(S)}(S,A) ≥ 1`.

Both are finite linear algebra over `A`: compute a projective
resolution of each simple, read off `e(S)`, form the right module
`Ext^{e(S)}(S,A)`, and test whether its socle meets `soc(A_A)`.

This is the level-1 instance of the Auslander condition
(`grade Ext^i ≥ i`) restricted to the simple modules and to the top
index only. Claim 10 already gives GSC for algebras satisfying the
full Auslander condition; P51-4/5 says which single instance of it the
first open layer of the finite test actually needs.

## 4. Verification

`A = kQ/rad²`, `Q : 1 →^α 2 →^β 3`, `gl.dim A = 2`, so
`id(_AA) ≤ 2` and `A` is Gorenstein — the criterion must pass.
`P_1 = ⟨e_1, α⟩`, `P_2 = ⟨e_2, β⟩`, `P_3 = ⟨e_3⟩`;
`Ω S_1 = S_2`, `Ω² S_1 = P_3`, so `e(S_1) = 2`. The dual complex
`e_1A → e_2A → e_3A` is `⟨e_1⟩ → ⟨e_2, α⟩ → ⟨e_3, β⟩` with
`e_1 ↦ α`, `e_2 ↦ β`, `α ↦ βα = 0`, so
`Ext²(S_1,A) = e_3A/⟨β⟩ ≅ T_3` (simple right module at vertex 3).
`soc(A_A) = ⟨e_1⟩ ⊕ ⟨α⟩ ⊕ ⟨β⟩ ≅ T_1 ⊕ T_1 ⊕ T_2` — a right module
`p A` sits at the *source* of `p` — so `Hom(T_3, A) = 0` and
`Ω²S_1 = P_3` is reflexive, as it must be. ✓

## Canonical implications

- Claim 60 (new): Theorems P51-1, P51-3, P51-4, Corollary P51-5.
- Claim 58: sharpened — the test module is `Ω^{e(S)}S`, and the layer
  above `e(S)` is free (Lemma P51-2).
- Claim 30(d): the `n = 2` SNC statement is now general `n` on the
  `id(_AA) < ∞` range.
- Claim 10: the first open layer needs only the level-1 instance of
  the Auslander condition at the top Ext of a simple.

## Frontier

1. Iterate §3: compute `Ext^3_{A^op}(Tr Ω^e S, A)` the same way. The
   expected answer is a grade condition on `Ext^{e-1}(S,A)` and
   `Ext^e(S,A)`; if the pattern is "`grade Ext^{e-j}(S,A) ≥ j+1`",
   then the finite test becomes exactly the Auslander condition
   restricted to simples, and claim 10 would be sharpened to an
   equivalence on the `id(_AA) < ∞` range.
2. Hand Corollary P51-5 to the sibling counterexample thread: it is a
   direct, cheap filter on any algebra with a computable finite left
   self-injective dimension.
3. Look for algebras with `id(_AA) < ∞` violating SNC (Theorem
   P51-1) — none is known, but the search space is now explicit.
