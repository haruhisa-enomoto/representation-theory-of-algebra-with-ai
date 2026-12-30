# Conceptual explanations of the ARC counterexample

Date: 2026-10-19T21:57:38+09:00
Agent: /root (Codex)
Status: source comparison and proof-organization deduction; existing mathematical evidence levels retained; no new independent proof audit

## Purpose and conclusion

This note assumes familiarity with finite-dimensional algebras, projective
resolutions, stable categories of selfinjective algebras and derived tensor
products. Modules are finite left modules over Q unless another field is
stated. Write D for linear duality, T(R)=R⋉DR for the ordinary trivial
extension, and [1]=Ω⁻¹ in a stable category. Stable Hom means Hom modulo
maps factoring through projectives.

For explaining why an ARC counterexample exists, the strongest starting point
among the compared public papers is the derived-induction and trace-obstruction
argument in OpenAI's Tachikawa paper. Kitamura supplies a compact rational
implementation; Tang supplies a detailed implementation over every field with
an infinite-order unit. The original OpenAI ARC paper instead constructs an
explicit Hochschild cocycle and homotopies. Its general triangular conversion
principle remains especially useful, but its particular lifting construction
is less attractive for the present explanatory purpose.

The recommended local construction uses the ordinary symmetric algebra
T(C⊗C), of dimension 200, rather than T(C)⊗T(C), of dimension 400.
This changes two degree-three Ext generators into one degree-five generator.
It therefore simplifies the Hom calculation as well as reducing the core.
Keep Kitamura's twist on derived induction, prove existence of the evaluated
maps by the trace obstruction, and stop at the triangular ARC algebra.
The symmetric transfer and its full negative-degree calculation are not
needed for this target.

The recorded 11296/164 pair is a quantitative implementation of this route,
at proved/agent level with specified finite QPA calculations. It is a useful
benchmark, not yet a wholly computation-free dimension proof. No new dimension,
counterexample, or minimum is asserted here.

## Owner direction

Owner direction (2026-10-19),
verbatim:

> Okay good. Then I want you to go on that direction: the aim is:
> - convince the human mathematicians in rep-theory that it actually works conceptually and theoretically as much as possible,
> - and ideally small dimension.
>
> Maybe, for the counterexample itself, I am not sure which one is cleanest "theoretical" explanation of why counterexample exists at all. Could you check other paper of OpenAI and maybe kitamura and also Tang?

Interpretation (agent): in this directed investigation, prioritize a readable
theoretical construction and treat dimension as a secondary criterion. Compare
the named proofs before selecting the exposition. This does not authorize
editing manuscripts or changing existing proof statuses.

## Sources and version checks

The local catalog was consulted before public checks. On October 19:

- OpenAI, *An explicit counterexample to the Auslander–Reiten conjecture*,
  September 23, 2026, at repository commit
  `adc7f1241b42e322a6451854ab7e4b4c146bf78a`.
  Read the conversion principle, cocycle data, cone construction and lifting
  argument in `build/02-conversion.tex`, `03-algebra.tex`, `05-cones.tex`,
  `06-lift.tex`, and `09-cochain.tex` in the
  [source directory](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-explicit-counterexample-to-the-Auslander-Reiten-conjecture-September-23-2026/build).
- OpenAI, *A counterexample to Tachikawa's second conjecture*, same date and
  commit. The main comparison is `build/sections/bimodule.tex`, especially
  lines 37–130 (finite representative), 132–318 (Hom profile), 320–534
  (perfect factorization and trace), and 536–696 (nonzero evaluated lifts),
  followed by `triangular.tex` and `transfer.tex` in its
  [source directory](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-counterexample-to-Tachikawas-second-conjecture-September-23-2026/build/sections).
  The public HEAD is now `1581d4cbdd69a0faf34b2089614fe2a814316a6a`.
  Both relevant preprint directories have identical Git tree hashes at the
  old and current commits: respectively `cd856f9a1eb57c6b5e416968420cd3f25c95a573`
  and `18f52352388d31709af9296acdb451482458f6eb`. Thus the compared papers
  are unchanged; no assertion about unchanged Lean dependencies is intended.
- Kenta Kitamura, *A characteristic-zero counterexample to Tachikawa's second
  conjecture*, October 9, 2026. The public HEAD still equals the local snapshot
  `46963814be5cc80f781fd78a3c27d3d93d2c2bd3`.
  Read the complete ten-page [manuscript](https://github.com/KitaKen1/tachikawa-characteristic-zero/blob/46963814be5cc80f781fd78a3c27d3d93d2c2bd3/PDF/tachikawa-characteristic-zero.pdf),
  especially Lemma 4.1, Proposition 4.2, Lemmas 5.1–5.2, Proposition 6.2 and
  Sections 7–9. Pages 5 and 8 were rendered using the repository utility
  and inspected to confirm the extracted trace and lifting formulas.
- Qiyue Tang, *A note on counterexamples to homological conjectures*,
  [Hexagon 2610.00143v4](https://hexagonmath.org/2610.00143v4), uploaded
  October 15, 2026; the text is dated October 8. The work API still names v4
  as current. The remote TeX matches the catalogued local bytes, SHA256
  `6649ca01792aa83a36246c40ecead88365ed86d599b370463f36c1645457b07e`.
  Locators in `A_note_of_self_orthogonal_modules.tex`: lines 200–418
  (seed and twists), 420–635 (derived induction, factorization, trace and
  lift), 637–730 (triangular construction), and 732–780 (transfer).
  The [versioned source](https://hexagonmath.org/api/v1/works/2610.00143v4/source?path=A_note_of_self_orthogonal_modules.tex)
  was accessible directly although the web browsing tool could not render
  the Hexagon page.

OpenAI's existing independent audit and Lean verification remain as recorded
in its [own thread](../../openai-homological-counterexample-audit/LEDGER.md).
Kitamura's advertised Lean proof was not built here. Tang's reported automated
review is not substituted for an independent audit. This comparison identifies
the arguments and their explanatory roles, not a new whole-proof certification.

## What distinguishes the four public arguments

| Source | How the crucial maps are obtained | Explanatory advantage | Remaining burden |
|---|---|---|---|
| OpenAI ARC | Explicit degree-three Hochschild cocycle, trace-dual tensors and two bar homotopies | Concrete formulas; a reusable triangular conversion proposition | The cocycle has 179 nonzero entries and additional boundary identities. Understanding why such a lift exists requires following these formulas. |
| OpenAI Tachikawa II | Derived induction, nonfactorization of a character map through perfect complexes, and symmetric stable duality | Replaces the special cocycle by an obstruction that forces the required map to exist | Finite stable representatives, a two-variable Koszul calculation, and characteristic-two trace cancellation |
| Kitamura | Right-twist derived induction by a sign involution; use a twisted trace to prove the same nonfactorization | Keeps the ambient core symmetric and works over Q; separates the lifting twist from the scalar actions | Compact treatment of the stable-category and Koszul steps; no modest final dimension established in the paper |
| Tang | Put the common sign involution into the branch twists and retain untwisted induction | Detailed proof of factorization, stable adjunction and lifting; only the ratio of the two scalar actions matters | Same 400-dimensional core and two-variable calculation; explicit full coinductions are very large |

The two placements of the sign involution are different constructions with
the same lifting strategy; the comparison does not assert an unproved
isomorphism between their final algebras. Kitamura uses scalars 2 and 3.
Tang uses q and 1 and leaves the common involution action as an invertible
operator G. Subtracting the comparison rows gives (q⁻ᵐ−1)G, so G itself
does not need diagonalization. This is a useful explanatory simplification.

The original ARC finite cocycle verification is an exact finite argument,
not a bounded Ext extrapolation. The distinction here is the amount of special finite data
the reader must inspect before the general mechanism applies.

## Why the trace argument explains existence

The desired ordinary bimodule map must remain nonzero after tensoring with
the distinguished simple X. A nonzero module map X→YX does not by itself
prove that such a bimodule map exists.

The derived-induction proofs address precisely this issue. A character map
from the coefficient algebra to a twisted dual takes value 1 at a marked
idempotent. A perfect factorization would, by a finite coinduction argument,
reduce to a factorization through a sum of copies of DB⊗B. Evaluating that
factorization at the marked idempotent expresses the value as an ordinary
twisted trace. In OpenAI's characteristic-two construction, even corner
dimensions make that trace zero. In the rational variants, the sign
involution pairs positive and negative contributions, again giving zero.
Thus the character map cannot factor through a perfect complex.

Restriction from the symmetric ambient algebra preserves the relevant
perfect objects because its restriction has finite projective dimension
on both sides. The nonfactorization consequently gives a nonzero stable
bimodule composite. Symmetric stable duality transposes this nonzero map,
and stable tensor–Hom adjunction shows that the resulting bimodule map has
nonzero evaluation on X. This is the hard existence step. Once it is proved,
ordinary representatives and finite kernels give the desired finite algebra.

## A simpler proof using the 200-dimensional symmetric core

The existing
[symmetric-core construction](2026-10-10-132151-symmetric-core-and-permuting-induction-twists.md),
Sections 1–3, combines the tensor-first construction with Kitamura's lifting
method. The following explains its dependencies; it is not an independent
reaudit of that recorded proved/agent argument.

Let C be the ten-dimensional rational seed, s its marked simple, and β its
sign involution. Set B=C⊗C, X=s⊗s and E=T(B). Then dim B=100 and dim E=200.
The small seed resolutions imply

```text
Ext_B^n(X,X)=0 for n>0,
RHom_B(X,B) is DX in cohomological degree 4,
pd_B DB ≤ 4 on both sides.
```

Writing J=E⊗_B^L X, the dual ideal sequence gives the triangle

```text
X[4] → J → X --τ→ X[5].
```

Derived adjunction computes Hom(J,X[n]), and the long exact sequence gives
Ext_E^*(X,X)=Q[τ], with |τ|=5. This replaces the two anticommuting degree-three
generators and the three-layer Koszul calculation in the 400-dimensional
construction.

Let θ extend β⊗β to E by the dual action. Take Y to be a finite bimodule,
projective on each E-side, representing the stable image of
(E⊗_B^L E)_θ[-1]. Such representatives exist by the finite side-projective
dimension bound and finite bimodule cosyzygies. The twist fixes X, so
YX is stably J[-1]. Put Hⁿ=stableHom_E(X,X[n]) and
Wⁿ=stableHom_E(X,YX[n]). The preceding triangle gives

```text
0 → coker(τ:H^(n−2)→H^(n+3)) → Wⁿ
  → ker(τ:H^(n−1)→H^(n+4)) → 0.
```

For ARC alone, the required consequences are only

```text
W⁻¹=0,  W⁰=Q,  Wⁿ=0 for n>0.
```

They follow from the positive polynomial algebra and the two elementary
negative groups H⁻¹=Q and H⁻²=0, supplied by symmetric stable duality.
For n=0 the kernel is H⁻¹ and the cokernel has zero target H³.
For n=−1 both the cokernel target H² and the kernel source H⁻² vanish.
For n=1 the cokernel target H⁴ vanishes and τ:H⁰→H⁵ is an isomorphism.
For n≥2, multiplication by τ identifies the relevant nonnegative groups.
Thus a proof of the full negative Tate profile, including its twisting
weights, can be omitted for the triangular ARC conclusion.

The twisted-trace argument supplies maps from the two regular bimodules
twisted by dual scalings 2 and 4 to this fixed Y, each evaluating nontrivially
in W⁰. Normalize them to the same generator. Adjoining a projective bimodule
surjecting onto Y and taking the kernel of the resulting map gives F.
The evaluated exact sequence then supplies v:X→FX with diagonal branch
projection (1,1), a one-dimensional stable Hom in degree zero, and two copies
of Hⁿ in every positive degree. The degree-one boundary uses the surjection
H⁰⊕H⁰→W⁰ and must be stated explicitly.

For Λ=[[E,0],[F,E]], form the usual cone module with upper component X.
Total acyclicity gives Extⁿ(Z,Λ)=0. The endomorphism-complex sequence gives

```text
0 → coker Δ^(n−1) → Ext_Λ^n(Z,Z) → ker Δ^n → 0   (n>0).
```

At n=5m>0 the comparison is the two-by-two scalar matrix with rows
(2⁻ᵐ,−1) and (4⁻ᵐ,−1), whose determinant is nonzero. At other positive
degrees the spaces are zero, and Δ⁰ is onto. This proves all positive
self-Ext vanishing. The nonprojective upper component X makes Z
nonprojective. No large matrix rank is needed for this abstract existence
argument; choosing economical finite representatives is a separate question.

## Dimension and the next mathematical task

The local [relative-complex construction](2026-10-09-160349-arc-below-ten-thousand.md)
uses the simple two-term complex

```text
L = [Ce ⊗_(Q[x]/x²) eC → C].
```

Its first term vanishes on s, so L acts as the identity on s. Inserting
L⊗L into derived induction therefore preserves the evaluated object and
transports the already established lifts. This has a short conceptual reason,
unlike the later corner and quotient optimizations. The symmetric-core note
transports its dimension calculation to the ordinary symmetric E above.

That calculation gives a kernel of dimension 10496, a connecting bimodule
of dimension 10896, and Λ of dimension 11296, with a 164-dimensional witness.
The four multiplicity-module dimensions are 8,60,60,130 and the projective
dimensions as vector spaces are 72,48,48,32. Thus the kernel count is
72·8+48·60+48·60+32·130=10496. The actual module identifications and
projective-free representatives underlying these counts presently use the
recorded finite projective prefixes and five minimal cosyzygies.

For the new purpose, the useful next step is to replace those finite
calculation dependencies by short explicit exact sequences or derive a
slightly larger bound from transparent projective-injective embeddings.
An upper bound with a short proof may serve the owner better than an exact
minimum for the chosen representative. The source comparison does not yet
supply that replacement calculation.

Keep the seed, tensor-first ordinary trivial extension, twisted-trace lift,
two scalar actions and triangular cone. Omit the skew-group corner,
the 676-dimensional contractions, coefficient minimization and optimized
integer presentations unless their savings justify their explanatory cost.
Do not revert to full coinduction as a quantitative solution: it proves
finiteness cleanly but gives huge dimensions. Do not add the symmetric
Tachikawa transfer to an ARC-only proof unless it serves a separately chosen
purpose.

## Canonical implications

The current directed comparison prioritizes a conceptual rational existence
proof, with a modest dimension as a secondary objective. The 200-dimensional
symmetric core and twisted-induction route is the recommended starting point;
the 11296/164 pair is an existing benchmark. No new claim-catalog entry is needed. No manuscript
was edited, no Lean or QPA calculation was run, and no data/ file was produced.
