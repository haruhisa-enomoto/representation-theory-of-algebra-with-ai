# The Gorenstein symmetry conjecture reduces to finite base fields

Date: 2026-08-01T02:00:16+09:00 (OS clock)
Thread: gorenstein-symmetry-proof, stratum P-67
Status: proved/agent, self-contained modulo standard commutative algebra
(completion is faithfully flat, idempotents lift over complete local
rings, Nakayama, Zariski's lemma). Upgrades claim 72: the base-field
hypothesis the owner direction permits is now WITHOUT LOSS OF GENERALITY.
Novelty NOT established: the ingredients — spreading out an order over a
f.g. domain, semicontinuity of projective dimension — are standard, so
the assembly may be folklore. A literature check found no statement of
it; see §7.

## 0. Statement

**Theorem P67-1.** If GSC holds for every finite-dimensional algebra over
every FINITE field, then GSC holds for every finite-dimensional algebra
over every field.

Equivalently: every counterexample specialises to a counterexample over a
finite field. With Corollary P64-10 (`finite` ⟺ `𝔽̄_p` ⟺ locally finite
as far as GSC is concerned) the target of this campaign may now be stated
as

> Let `k` be finite. Is every finite-dimensional `k`-algebra `A` with
> `id(_AA) < ∞` Gorenstein?

and a positive answer proves the conjecture outright.

## 1. Setup and the two elementary inputs

Throughout `R` is a Noetherian commutative domain with fraction field
`F`, `Λ` an `R`-algebra that is finitely generated FREE as an `R`-module,
and for a prime `p ⊆ R` we write `κ(p)` for the residue field and
`Λ_{κ(p)} = Λ ⊗_R κ(p)`, a finite-dimensional `κ(p)`-algebra of the same
rank.

**Input 1 (field extension invariance; the engine of Lemma P64-1).** For
a finite-dimensional algebra `B` over a field `k`, a f.g. `B`-module `M`
and ANY field extension `k'/k`,

```text
pd_{B_{k'}}(M_{k'}) = pd_B(M) ,   id(_{B'}B') = id(_BB) ,  id(B'_{B'}) = id(B_B) .
```

*Proof.* `≤`: base change a projective resolution; it stays exact and
projective. `≥`: if `pd_B M > i` pick a simple `S` with
`Ext^{i+1}_B(M,S) ≠ 0`; flat base change gives
`Ext^{i+1}_B(M,S) ⊗ k' ≅ Ext^{i+1}_{B_{k'}}(M_{k'}, S_{k'}) ≠ 0`. The two
`id` statements follow from `id(_BB) = pd(D(B)_B)`,
`id(B_B) = pd(_BD(B))` and `D(B) ⊗ k' = D(B_{k'})`. ∎

No separability is needed; `rad(B ⊗ k')` may be strictly larger than
`rad(B) ⊗ k'` and the statement is unaffected, because minimality of
resolutions is never used.

**Input 2 (Zariski).** A field that is a finitely generated `ℤ`-algebra,
or a finitely generated algebra over a finite field, is finite. Hence a
finitely generated `ℤ`-algebra (or `𝔽_p`-algebra) is a Jacobson ring
whose closed points have FINITE residue fields, and closed points are
dense in every nonempty open subset of `Spec R`.

## 2. Projectivity generises

**Lemma P67-2.** Let `M` be a f.g. `Λ`-module that is FLAT over `R`. If
`M ⊗_R κ(p)` is `Λ_{κ(p)}`-projective for some prime `p`, then `M ⊗_R F`
is `Λ_F`-projective.

*Proof.* Localise: replace `R` by `R_p`, which changes neither `F` nor
`κ(p)` and preserves flatness. Let `Ŝ` be the `pR_p`-adic completion, a
Noetherian local ring, faithfully flat over `R_p`, with the same residue
field `κ = κ(p)`. Put `Λ̂ = Λ ⊗ Ŝ` and `M̂ = M ⊗ Ŝ`; `Λ̂` is a finite
`Ŝ`-algebra, hence `m`-adically complete, so idempotents lift from
`Λ̂/mΛ̂ = Λ_κ` to `Λ̂`, and so do idempotent matrices.

`M ⊗ κ` is projective, hence the image of an idempotent
`e ∈ M_t(Λ_κ)` acting on `Λ_κ^t`. Lift `e` to an idempotent
`ê ∈ M_t(Λ̂)` and set `P = ê Λ̂^t`, a projective `Λ̂`-module with
`P/mP ≅ M ⊗ κ`. Lift the isomorphism `P/mP → M̂/mM̂` through the
surjection `M̂ ↠ M̂/mM̂` to `φ : P → M̂`; `φ` is surjective by Nakayama
(`M̂` is f.g.). Its kernel `L` is f.g., and since `M̂` is `Ŝ`-flat the
sequence stays exact under `− ⊗ κ`, so `L/mL = ker(P/mP → M̂/mM̂) = 0`
and `L = 0` by Nakayama. Hence `M̂ ≅ P` is `Λ̂`-projective.

`R_p → Ŝ` is faithfully flat, so `Spec Ŝ → Spec R_p` is surjective;
choose `q ∈ Spec Ŝ` lying over `(0)`. Then `κ(q)` is a field extension of
`F`, and `M ⊗_R κ(q) = M̂ ⊗_{Ŝ} κ(q)` is projective over `Λ_{κ(q)}`. But
`M ⊗_R κ(q) = (M ⊗_R F) ⊗_F κ(q)`, so Input 1 gives
`pd_{Λ_F}(M ⊗ F) = pd_{Λ_{κ(q)}}(M ⊗ κ(q)) = 0`. ∎

Contrapositive, the form used below: *if `M ⊗ F` is NOT projective then
`M ⊗ κ(p)` is not projective for ANY prime `p`.* This is the usual
semicontinuity of projective dimension, read in the only direction we
need: `pd` cannot DROP under specialisation.

## 3. Finite projective dimension spreads out

**Lemma P67-3.** Let `M` be a f.g. `Λ`-module, flat over `R`. If
`M ⊗_R F` is `Λ_F`-projective then there is `f ≠ 0` in `R` with
`M ⊗_R κ(x)` projective for EVERY `x ∈ D(f)`.

*Proof.* Choose a surjection `π : P ↠ M` with `P` a f.g. projective
`Λ`-module; its kernel is `R`-flat because `M` is. `M` is finitely
presented over `Λ`, so `Hom_Λ(M, P)` and `Hom_Λ(M, M)` are f.g.
`R`-modules commuting with the flat base changes `R → R_f` and `R → F`.
Over `F` the sequence splits: there is `s_F` with `π s_F = id`. Clear
denominators: `f_1 s_F` is the image of some `s ∈ Hom_Λ(M,P)`, and
`π s − f_1·id ∈ Hom_Λ(M,M)` dies in the `F`-localisation, hence is killed
by some `f_2 ≠ 0`. Put `f = f_1 f_2`. Over `R_f` the map `s/f_1` is a
section of `π`, so `M_{R_f}` is a direct summand of `P_{R_f}` and every
fibre `M ⊗ κ(x)`, `x ∈ D(f)`, is a direct summand of a projective. ∎

## 4. Proof of Theorem P67-1

Let `A` be a counterexample over a field `K`: `dim_K A = d`,
`id(_AA) = n < ∞` and `id(A_A) = ∞`.

**(1) Descend the algebra.** Fix a `K`-basis `e_1,…,e_d` of `A` and let
`R ⊆ K` be the subring generated over the prime ring by the structure
constants `c_{ij}^l` and the coordinates of `1`. Then `R` is a finitely
generated `ℤ`-algebra (char `0`) or `𝔽_p`-algebra (char `p`), and a
domain. Let `A_R` be the free `R`-module on `e_1,…,e_d` with the same
structure constants. Associativity and unitality are identities between
coordinates that hold in `A`, and the `e_i` are `K`-independent, so they
hold in `R`: `A_R` is an `R`-algebra, free of rank `d`, with
`A_R ⊗_R K ≅ A`. Write `F = Frac R ⊆ K`, `A_F = A_R ⊗ F`. By Input 1
applied to `F ⊆ K`,

```text
id(_{A_F}A_F) = n < ∞ ,      id((A_F)_{A_F}) = ∞ .
```

**(2) One resolution per side, flat over the base.** `D(A_R) =
Hom_R(A_R,R)` is `R`-free of rank `d` and is an `A_R`-bimodule with
`D(A_R) ⊗ κ(x) = D(A_{κ(x)})` for every `x`. Take a resolution of the
RIGHT module `D(A_R)_{A_R}` by f.g. projective right `A_R`-modules,

```text
… → P_1 → P_0 → D(A_R) → 0 ,     K'_m = ker(P_{m-1} → P_{m-2}) ,
```

and similarly `L_m` for the LEFT module `_{A_R}D(A_R)`. Every syzygy is
`R`-flat by induction (`0 → K'_{m+1} → P_m → K'_m → 0` with `K'_m` flat),
so `− ⊗ κ(x)` keeps the resolutions exact and `K'_m ⊗ κ(x)`,
`L_m ⊗ κ(x)` are `m`-th syzygies over `A_{κ(x)}`. Hence for every `x`

```text
id(_{A_κ}A_κ) ≤ m  ⟺  K'_m ⊗ κ(x) projective ,
id((A_κ)_{A_κ}) ≤ m  ⟺  L_m ⊗ κ(x) projective .
```

(The resolutions need not be minimal; `pd ≤ m` iff the `m`-th syzygy of
ANY projective resolution is projective.)

**(3) The infinite side survives at every point.** `id((A_F)_{A_F}) = ∞`
means `L_m ⊗ F` is not projective for any `m`. By Lemma P67-2 (contra-
positive), `L_m ⊗ κ(x)` is not projective, for every `m` and every
`x ∈ Spec R`. So `id((A_{κ(x)})_{A_{κ(x)}}) = ∞` at EVERY point.

**(4) The finite side survives on a dense open.** `K'_n ⊗ F` is
projective, so Lemma P67-3 gives `f ≠ 0` with `K'_n ⊗ κ(x)` projective
for all `x ∈ D(f)`; there `id(_{A_κ}A_κ) ≤ n < ∞`.

**(5) Pick a closed point.** `D(f)` is a nonempty open subset of the
Jacobson scheme `Spec R`, so it contains a closed point `x`, and `κ(x)`
is a FINITE field (Input 2). By (3) and (4), `A_{κ(x)}` is a
`d`-dimensional algebra over a finite field with `id(_AA) ≤ n < ∞` and
`id(A_A) = ∞`: a counterexample over a finite field. ∎

Note which way each condition points, since that is the whole argument:
`id = ∞` is a decreasing family of CLOSED conditions and therefore
specialises downward automatically; `id ≤ n` is an OPEN condition and
therefore survives only generically — and a dense open is exactly what
the Jacobson property needs to produce a finite residue field.

## 4b. Down to the prime field: GSC is a statement about finite rings

**Corollary P67-4.** If every finite ring of prime characteristic
satisfies GSC, then GSC holds for every finite-dimensional algebra over
every field.

*Proof.* `id(_AA)` and `id(A_A)` are defined in the categories of left
and right `A`-modules and do not mention a base field, so `GSC(A)` is a
property of the RING `A`. If `k = 𝔽_{p^e}` is finite and `dim_k A = d`
then `dim_{𝔽_p} A = ed < ∞`, so `A` is also a finite-dimensional
`𝔽_p`-algebra — equivalently a finite ring with `p·1 = 0`. Apply
Theorem P67-1. ∎

So the conjecture, for algebras over fields, is equivalent to:

> Every finite ring of prime characteristic `A` with `id(_AA) < ∞` is
> Gorenstein.

Two honest limits. First, the reduction does not lower the
characteristic: a counterexample of `k`-dimension `d` over `𝔽_{p^e}`
becomes one of `𝔽_p`-dimension `ed`, and `p` is whatever the descent
produced, so a search over `GF(2)` alone closes only the `𝔽_2`-forms of
each dimension, not the dimension. Second, the argument is for algebras
over a FIELD; artin algebras over a general commutative artinian ring
(`ℤ/4`, `k[t]/(t²)`, …) are not covered, because the descent used that
`A` is free over a domain inside `K`.

## 4c. Finite AND split: the search shape is without loss of generality

Corollary P67-4 trades the field down to `𝔽_p` but pays for it: over a
non-algebraically-closed field a basic algebra need NOT be a quotient of
a path algebra — `A/rad A` is a product of matrix rings over division
rings, which over `𝔽_p` are the finite fields `𝔽_{p^m}` (Wedderburn), and
the resulting algebras are species, not quivers. The opposite trade is
available and is the one the search campaign wants:

**Corollary P67-5.** If GSC holds for every `A = kQ/I` with `k` a FINITE
field, `Q` a finite quiver and `I` admissible, then GSC holds for every
finite-dimensional algebra over every field.

*Proof.* By Theorem P67-1 take a counterexample over a finite field `k`.
`A/rad A = ∏ M_{n_i}(𝔽_{q^{m_i}})`, so a finite extension `k' ⊇ k`
containing every `𝔽_{q^{m_i}}` splits it: `k'/k` is separable, hence
`rad(A_{k'}) = rad(A) ⊗ k'` and `A_{k'}/rad = ∏ M_{n_i}(k')`. By claim
72(a) `A_{k'}` is again a counterexample, over a field that is still
finite. Its basic algebra is Morita equivalent, split, and therefore of
the form `k'Q/I`. ∎

The two corollaries cannot be combined — splitting may enlarge the
field, restricting scalars may unsplit it — but either one alone is a
legitimate normalisation. For the counterexample hunt, P67-5 is the
useful one: the quiver-with-relations shape the strata already search IS
the general case, provided the coefficient field is allowed to be any
finite field, not just `GF(2)`.

## 5. What this changes

- **The field hypothesis is free.** The owner direction allows any base
  field assumption. Claim 72 measured what the assumption buys; this
  note shows it costs nothing: proving GSC over finite fields proves it
  in general. Combined with Corollary P64-10 the same holds for `𝔽̄_p`.
- **Amendment to claim 72(b).** That part called `finite` a "genuine
  restriction of the target" — true for the class of ALGEBRAS (not every
  algebra is defined over a finite field), but false for the CONJECTURE.
  Read 72(b) as: not every algebra descends, yet every counterexample
  does.
- **The sharpest target now covers everything.** By claim 71(b)/69(b),
  a counterexample with `id(_AA) = n < ∞` carries a semi-Gorenstein-
  projective left module that is not torsionless, hence not Gorenstein-
  projective. So

  > if every semi-Gorenstein-projective module over every
  > finite-dimensional algebra over a FINITE field is Gorenstein-
  > projective, then GSC holds over every field.

  That is a known open question (Ringel–Zhang ask exactly for an example
  with `k^*` torsion), and by claim 72 no mechanism in the literature
  produces one: every known witness needs a scalar of infinite
  multiplicative order.
- **What is still available there and nowhere else.** Over a finite
  field the pigeonhole of Lemma P64-3 applies: a witness must have
  `dim Ω^jG → ∞`, i.e. unbounded Betti numbers. That tool is now
  available for the FULL conjecture, not merely for a restricted case.

## 6. Why the same argument proves neither too much nor the wrong thing

- **It does not descend witnesses.** `G` semi-Gorenstein-projective is
  `Ext^i(G,A) = 0` for all `i ≥ 1`: an INFINITE INTERSECTION OF OPEN
  conditions, with no Noetherian or generic-point trick available. So
  the argument gives no way to specialise a Ringel–Zhang witness to a
  finite field, exactly as claim 72 predicts. No tension: `Λ(q)` has
  `id = ∞` on both sides and is not a GSC counterexample at all.
- **It does not reduce the finitistic dimension conjecture.**
  `findim A = ∞` asserts, for each `d`, the existence of SOME module of
  finite projective dimension `≥ d`; the module changes with `d`, so
  there is no single flat family to specialise, and step (3) has no
  analogue. GSC is reducible here precisely because both sides are
  statements about ONE module, `D(A)`.
- **It does not prove the converse.** Nothing here produces a
  counterexample over a big field from one over a finite field; the
  reduction is one-directional, which is the direction a proof needs.

## 7. Consistency and computation

- `k[x]/(x²)`: `id = 0` on both sides over every field; both specialise
  trivially. ✓
- `Λ(q)` over `𝔽_p(q)`: `id = ∞` on both sides. Step (3) predicts
  `id = ∞` at every specialisation `q ↦ 𝔽_{p^m}^*`, which is what claim
  49(c) and the P-64 run report. ✓
- Step (4) predicts that in a one-parameter family the parameters with
  finite `id` form the points of a fixed Zariski OPEN subset of the
  parameter line — so over `GF(2^m)` the exceptional set must stay
  BOUNDED as `m` grows, while the majority class scales with `2^m`.
  This is the falsifiable shadow of the theorem that a finite field can
  see, and it is what stratum P-67 measures:
  [`results/gorenstein-symmetry-proof/p67-parameter-families.md`](../../../results/gorenstein-symmetry-proof/p67-parameter-families.md).
- The argument never uses that `A` is basic, connected, or split, and
  never uses minimality of a resolution — the two places where a field
  change could bite.

**Literature check (2026-08-01).** The local catalog (227 items) has no
entry on specialisation or finite-field reduction for the homological
conjectures. Two web searches — GSC with specialisation/finite fields,
and finitistic dimension with orders/semicontinuity — returned the
usual GSC status surveys (excellent extensions, weakly Gorenstein
algebras, CM-finite) and the standard algebraic-geometry statements of
semicontinuity, but no reduction of GSC or of any homological conjecture
for finite-dimensional algebras to finite base fields. So the statement
is recorded as proved here, with the caveat that both ingredients are
textbook and the assembly may well be known. If a source turns up, this
note should be re-labelled a rediscovery, as claim 63 was.
