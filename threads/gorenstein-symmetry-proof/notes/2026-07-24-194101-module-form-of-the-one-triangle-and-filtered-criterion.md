# Stratum P-13: module form of the one-triangle condition; the filtered-cokernel criterion

Date: 2026-07-24T19:41:01+09:00
Agent: claude

Standing notation as in P-12: `id(_A A) = n = 2`, `σ ≅ D(A)`,
`V = V_A ∩ V_σ`, `DA^⊥ = {M : Ext^{1,2}(DA, M) = 0}` (higher Ext
vanishes automatically, `pd DA_A = 2`). `T_0 = P(DA_A)`,
`Ω DA := ker(T_0 ↠ DA)` (right modules). All triangles are in
`per(A) ⊆ D^b(mod-A)`.

## 1. The shape of any A-triangle is forced

**Lemma X0.** Every truncation triangle `u → A → v → u[1]` with
`u ∈ ⊥V`, `v ∈ V` is, up to isomorphism, the rotation of a stalk
short exact sequence: there are a module `G` and a class
`e ∈ Ext^1(G, A)` with

```text
u = G[-1],   v = E (stalk),   0 → A → E → G → 0  (class e),
```

and conversely such a datum is a truncation triangle iff
`E ∈ DA^⊥` and `G[-1] ∈ ⊥V`. Hence (one-triangle form, W1.1):

**GSC-direction at n = 2 for `A` ⟺ there exists an extension
`0 → A → E → G → 0` with `E ∈ DA^⊥` and `G[-1] ∈ ⊥V`.**

Proof. Forced homology of `u`: for every `j ≥ 0`, `DA[j] ∈ V`
(`DA` stalk is in `V`, and `V` is suspended), and
`Hom_{D^b}(u, DA[j]) ≅ D H^{-j}(u)` (the complex
`Hom^•(u, DA) = D(u)` computes it), so `u ∈ ⊥V` forces
`H^{≤0}(u) = 0`. Cone condition: from the homology LES of
`u → A → v`, for `j ≥ 1`: `0 = H^j(A) → H^j(v) → H^{j+1}(u) →
H^{j+1}(A) = 0`, so `v ∈ V_A` forces `H^{≥2}(u) = 0`. Thus `u`
has homology exactly in degree 1: `u ≅ G[-1]`, `G := H^1(u)`.
Then the LES gives `H^{≠0}(v) = 0` and
`0 → A → H^0(v) → G → 0`; set `E = H^0(v)`. For a stalk,
`v ∈ V ⟺ Ext^{>0}(DA, E) = 0 ⟺ E ∈ DA^⊥` (`V_A` is automatic).
The triangle datum is the Yoneda class `e`. QED

## 2. The E-side conditions on (G, e)

**Proposition X1.** Given `e: 0 → A → E → G → 0`, write
`∂_i: Ext^i(DA, G) → Ext^{i+1}(DA, A) = γ^{i+1}` for the
connecting maps (Yoneda composition with `e`). Then `E ∈ DA^⊥`
iff

1. `∂_0: Hom(DA, G) → γ^1` is surjective;
2. `∂_1: Ext^1(DA, G) → γ^2` is bijective;
3. `Ext^2(DA, G) = 0`.

Proof. The LES of `Hom(DA, -)` reads `Hom(DA,G) →∂0 γ^1 → 
Ext^1(DA,E) → Ext^1(DA,G) →∂1 γ^2 → Ext^2(DA,E) → Ext^2(DA,G)
→ γ^3 = 0`. Chasing exactness: `Ext^1(DA,E) = 0 ⟺` (∂0
surjective and ∂1 injective); given that, `Ext^2(DA,E) = 0 ⟺`
(∂1 surjective and `Ext^2(DA,G) = 0`). QED

Consistency: `G = Z_1`, `e` = the cosyzygy class, `E = I^0`
injective — (1)-(3) hold by dimension shift; this is the P-12
candidate pair.

## 3. The G-side: a filtration criterion

**Lemma X2.** `DA[-1] ∈ ⊥V` and `Ω DA[-1] ∈ ⊥V`. Consequently
any module `G` admitting a finite filtration with subquotients
in `{DA, Ω DA}` (in any order) has `G[-1] ∈ ⊥V`.

Proof. For `T ∈ V`: `Hom(DA[-1], T) = Hom(DA, T[1]) = 0` by
`V ⊆ V_σ`. For `Ω DA`: apply `Hom(-, T[1])` to the triangle
`ΩDA → T_0 → DA → ΩDA[1]`:

```text
Hom(DA, T[1]) → Hom(T_0, T[1]) → Hom(ΩDA, T[1]) → Hom(DA, T[2])
```

The outer terms vanish by `V ⊆ V_σ`; the second is
`Hom_A(T_0, H^1(T)) = 0` since `T ∈ V_A` (projective stalk
against vanishing cohomology). Exactness gives
`Hom(ΩDA, T[1]) = 0`. `⊥V` is closed under extensions and `[-1]`
of a filtration is a filtration by the shifted bricks. QED

**Theorem X3 (filtered-cokernel criterion).** Let `A` be any
algebra with `id(_A A) = 2`. If there exists an exact sequence

  (‡)  `0 → A → E → G → 0` with `Ext^{1,2}(DA, E) = 0` and `G`
       finitely filtered by copies of `DA` and `Ω DA`,

then `id(A_A) < ∞`. In particular no GSC counterexample at
`n = 2` admits (‡), and proving that every algebra with
`id(_A A) = 2` admits (‡) would prove GSC at `n = 2`.

Proof. Lemma X2 gives `G[-1] ∈ ⊥V`; `E ∈ DA^⊥` gives the stalk
in `V`; Lemma X0 makes the rotated sequence a truncation
triangle for `A`; Theorem W1 supplies the `A[1]`-triangle;
Lemma U3 assembles the co-t-structure; claim 19 (4 ⟹ 1)
concludes. QED

**Corollary X4 (P-1 a third time, and the exact wall).** At
`n = 1`, (‡) with `G = DA^r` filtered by `{DA}` alone always
holds: take `e` the universal extension on a basis of `γ^1`;
then `Ext^1(DA, E) = 0` because `Ext^1(DA, DA^r) = 0` — no
feedback. This is Bongartz's construction. At `n = 2` the same
one-step attempt fails in general because the bricks feed back:

- `Ext^1(DA, ΩDA)` is an extension of `Ext^1(DA, T_0)`
  (a `γ^1`-piece) by `coker(Hom(DA, T_0) → End(DA))`;
- `Ext^2(DA, ΩDA) ≅ Ext^2(DA, T_0)` (a `γ^2`-piece), which
  obstructs X1(3) whenever the cover `T_0` supports `γ^2`.

So condition X1(1)-(3) couples the filtration multiplicities and
order of `G` to the `End(DA) ≅ A`-module structure of the
`γ`-groups. This is the same obstruction in module clothing that
appears (a) in the silting literature as non-completable
presilting, (b) in P-12's scope warning as the `β`-kernel, and
(c) classically as the Rickard–Schofield failure of Bongartz at
`pd 2`. One obstruction, three costumes.

## 4. Large-module sanity check

In `Mod-A` (arbitrary modules), the Eklof–Trlifaj machine
applied to the set `S = {DA, ΩDA}` produces for every module a
special `S^⊥`-preenvelope with transfinitely `S`-filtered
cokernel — i.e. (‡) always holds if `E`, `G` may be infinite
dimensional. This matches the paper's large-completion theorem
(every classic presilting completes to a LARGE silting object):
the entire content of GSC at `n = 2` is the FINITENESS of one
preenvelope. (Recorded as orientation; not used in proofs.)

## 5. Status after P-13

GSC at `n = 2` now sits between:

- necessary (claim 20): every counterexample fails (★) for the
  candidate pair AND admits no `(G, e)` with X1(1)-(3) and
  `G[-1] ∈ ⊥V`;
- sufficient (X3): a finite `{DA, ΩDA}`-filtered special
  preenvelope of `A` closes the algebra.

The gap between "finitely filtered `G`" and "general `G` with
`G[-1] ∈ ⊥V`" is a completeness-of-cotorsion-pair question
localized at the single object `A`.

## 6. Frontier

1. Iterate universal extensions: `E_0 = A`; at each step attach
   `DA`- and `ΩDA`-copies killing current `Ext^{1,2}(DA, E_k)`
   generators; composite cokernels stay filtered. Termination
   measure: does
   `d_k := dim Ext^1(DA, E_k) + dim Ext^2(DA, E_k)` strictly
   drop under a good choice (e.g. attach `ΩDA` only along
   `Ext^2`-classes Yoneda-generated over `End(DA)`)? A
   termination proof = GSC at `n = 2`.
2. Case (1,1): run the iteration with the QF-3 anatomy
   (`T_0` projective-injective on the RIGHT side too — mirror of
   claim 17 via Mueller symmetry — so `Ext^2(DA, T_0)`-feedback
   is constrained by `T_0 ∈ add I^0`-structure).
3. Decide (★)'s support condition `top(Z_2) ⊆ 𝒯'` (P-12
   frontier 2) — a (‡)-independent shot at case (1,1).
4. General `n`: bricks `{DA, ΩDA, ..., Ω^{n-1}DA}`; the same
   forced-shape lemma holds (the X0 proof used only `n = 2` in
   naming `V`); couple with the `A[k]`-attachment problem.

Dependencies: claims 11, 17, 19, 20; Lemmas X0, X2, Proposition
X1, Theorem X3, Corollary X4 proved inline; Eklof–Trlifaj
(literature, orientation only).
