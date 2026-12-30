# The classical q-orbit examples and the torus weight orbit are two fibres of one equivariant family

Date: 2026-12-08T19:27:40+09:00
Agent: Claude Fable 5.2 subagent (classical lineage) in the lead's 19:00–20:30 JST sprint of 2026-12-08; promoted by the lead without independent audit.
Status: proved/agent for the statements marked proved; literature statements carry their own labels (verified today or from memory). Not independently audited, not owner-checked.

Literature check route: where this note says that a source was verified, checked or confirmed on 2026-12-08, the statement was read on a public web page (an arXiv page or a search result), not through the repository's literature workflow (docs/LITERATURE.md), unless a path under references/ with a line range is given. No source was filed and no TeX line locator was recorded for those checks. They are at discovery level and do not support the status proved/literature.

Source check through the repository copy, 2026-12-08 (lead): Ringel–Zhang, arXiv:1808.01809v4, filed TeX `references/items/arxiv/1808.01809v4/source/arxiv-source.tex`, lines 392–400: for the 6-dimensional algebra Λ(q) of its section 6.1, if q has infinite multiplicative order then M(q) and M(q)^* are both semi-Gorenstein-projective and M(q) is not torsionless, with 3-dimensional modules M(α). This agrees with the use of that paper in the literature list at the end of this note; the relations of the algebra and the other papers in that list were not re-checked in this way.

Overlap with earlier claims (keyword check of all threads' claim catalogs on 2026-12-08, statements only; bare numbers are claims of this thread). Already recorded: the syzygy orbit ΩⁿM_a≅M_{q^{−n}a} (257; ringel-zhang-computation:1; periodicity-conjecture-proof:7), the field case of the Ext formula, twisted periodic algebras (periodicity-conjecture-proof:8), growth of syzygies (271; finite-stage-auslander-gorenstein-proof:5). Added here and recorded as claim 437: the equivariant family with its line bundle over ℤ[q^{±1}], the fixed point, the Ext formula over a commutative ring, the single-module form of twisted periodicity, the Zhang twist description, and the Ringel–Zhang algebra as a square-zero extension. A second reading of the catalogs on the same evening found further related earlier claims; they are listed in the Dependencies line of the claim and in the table at the end of the overview note 2026-12-08-195437.

Conventions. k a field, K its algebraic closure. Algebras finite-dimensional unless said otherwise, right modules.
Ω = minimal syzygy. Underlined Hom = Hom modulo maps through projectives. For an automorphism σ of A and a
module M, M^σ is M with the action m∗a = m·σ(a). "ARC-type": Extⁱ(M, M⊕A) = 0 for all i>0, M not projective.

## 0. Summary

Seven statements are proved. Together they give one picture.

- T1 (coefficient formula). For any ring D and central unit q, over Λ_D = D⟨x,y⟩/(x²,y²,xy+qyx) the modules
  M_a = Λ_D/(x+ay)Λ_D have Extⁿ(M_a,M_b) = ker L_n ⊕ coker L_{n−1}, with L_j(c) = c·a·q^{−j} − b·c.
  Commutative D: Ext¹(M_a,M_a) ⊇ D ≠ 0 always, and Extⁿ(M_1,M_1) = D/(q^{n−1}−1) ⊕ ann(qⁿ−1). Over ℤ[q^{±1}]:
  Extⁿ = functions on the torsion subgroup μ_{n−1} ⊂ G_m. Noncommutative D: the only way to kill Ext¹ is a
  surjective inner derivation ad(a), impossible when D is finite-dimensional over a central field.
- T2 (growth). Over any field, an ARC-type module has pairwise non-isomorphic rigid syzygies, and
  dim ΩⁿM → ∞. So no module with bounded Betti numbers is an ARC counterexample over an algebra over a field.
  Every classical q-family has bounded Betti numbers.
- T3 (twisted periodic modules). If ΩM ≅ M^σ, then either some M^{σ^m} ≅ M and Ext^m(M,M) ≠ 0, or
  Ext¹(M,M) ≠ 0; in characteristic 0 the surviving class is the value on M of a derivation in the Lie algebra of
  the Zariski closure of σ^ℤ, so it comes from HH¹(A). Over a field algebraic over a finite field the first
  case always holds.
- T4 (one equivariant formula, two orbits). On P¹ with the torus T = G_m, the universal point module 𝓜 of Λ_q
  satisfies Ωⁿ𝓜 ≅ (τ_qⁿ)^*𝓜 ⊗ O(−n), over every field and every q. At a free point one sees the classical
  orbit a ↦ q^{−n}a of k-points. At the T-fixed point one sees the weight orbit n ↦ n+1 on the character
  lattice ℤ, which is infinite over every field.
- T7 (twisted forgetful functor). Λ_q is the Zhang twist of the exterior algebra Λ_1 by σ_q, and
  Extⁿ_{A^σ}(FΦN, FΦN') = ⊕_d Extⁿ_gr-A(N, N'^{σ^d}(d)) for any graded A and graded automorphism σ. Over Λ_1,
  over every field, a point module has graded Ext (k, k, 0, 0, …) and pure weight orbit M_a(−n). The functor
  FΦ sends weight n to the point q^{−n}a. "q of infinite order" = this functor is faithful to weights.
- P6 (Ringel–Zhang). Their 6-dimensional Λ(q) is the split square-zero extension of the Schulz algebra Λ_q by
  a 2-dimensional bimodule that marks one free point of the pencil. Proved in §5.
- T5 (finite capture). The weight orbit lives in the ℤ-cover. A cyclic fold ℤ/m brings back periodicity
  (Ext^m ≠ 0, vanishing window of length m−1). An interval truncation has finite global dimension. So over a
  finite field a finite-dimensional algebra must carry weight n on a module whose size grows with n (by T2).

Overlap with the repository (grep, 5 minutes).
Already recorded: the dimension formula for Extⁿ(M_λ,M_λ) over the field case and "drift / pinning / spending
a Hochschild class" (`notes/2026-12-05-225127-why-the-192-dimensional-arc-example-exists.md` §§0, 2, 9);
τM ≅ M and H⁰=H¹=k for the Schulz module (`2026-10-19-234916-quantum-orbits-and-endomorphism-seeds.md`);
the leftover class of the quantum line is the value of the Euler derivation
(`2026-12-05-161152-two-graded-quantum-lines-…`); over finite fields the syzygies of an ARC-type module are
distinct and rigid (`2026-12-05-125014-hall-growth-and-finite-windows-of-orthogonal-syzygies.md`); finitely
many rigid modules per dimension by Artin–Voigt (used in `2026-12-06-174120-…`); weights of G_m and delay lines
(`2026-12-08-160830-torus-characters-…`).
New here, as far as the grep shows: T1 with arbitrary coefficient ring (integral form, Sylvester operators,
the exact role of Schulz's division ring); T2 stated over every field with the conclusion dim ΩⁿM → ∞ and the
bounded-Betti corollary; T3 in general (not only for H_q); T4; T5 as a stated dichotomy; P6; T7. For T7: the notes use a Zhang twist once, for the Jordan plane
(`2026-12-06-181747-the-jordan-plane-precedent-…`, additive analogue, "point map = translation by c"). The Ext
formula T7(2) and the reading "q of infinite order = faithful to weights" were not found by grep.

## 1. The orbit criterion (standard; recorded as "Fact 1")

**Lemma 1.** Let A be any ring, M a module with Extⁱ(M,A)=0 for all i>0, with a projective resolution and
syzygies ΩⁿM. Then for every module N and n ≥ 1

    Extⁿ(M,N) ≅ underline-Hom(ΩⁿM, N),

and Ext^j(M, ΩⁱM) ≅ Ext^{j−1}(M, Ω^{i−1}M) for j ≥ 2, i ≥ 1.

Proof. Extⁿ(M,N) = Ext¹(Ω^{n−1}M,N) = coker(Hom(P_{n−1},N) → Hom(ΩⁿM,N)). A map ΩⁿM → N through a projective Q
extends to P_{n−1}, because Ext¹(Ω^{n−1}M,Q) = Extⁿ(M,Q) = 0. The second claim is the long exact sequence of
0 → ΩⁱM → P → Ω^{i−1}M → 0 with Ext^{≥1}(M,P) = 0. ∎

So for such M: ARC-type ⇔ M not projective and underline-Hom(ΩⁿM, M) = 0 for all n ≥ 1. If ΩM ≅ M^σ, the test
objects are the orbit M^{σⁿ}.

## 2. T1: the quantum exterior plane with coefficients

Let D be any ring (not necessarily commutative), q a central unit of D, and

    Λ_D = D⟨x,y⟩/(x², y², xy + q·yx, dx − xd, dy − yd  (d ∈ D)).

Λ_D is free over D on 1, x, y, yx. For a ∈ D put ℓ_a = x + a·y and M_a = Λ_D/ℓ_aΛ_D.
For a, b ∈ D and j ≥ 0 define the additive map

    L_j = L_j^{a,b} : D → D,   L_j(c) = c·a·q^{−j} − b·c.

**Theorem 1.** For all a, b ∈ D:

1. ⋯ → Λ_D → Λ_D → Λ_D → M_a → 0, with n-th map left multiplication by ℓ_{aq^{1−n}} (n ≥ 1), is a free
   resolution. So ΩⁿM_a ≅ M_{aq^{−n}}.
2. Extⁿ(M_a, Λ_D) = 0 for all n > 0.
3. Hom(M_a,M_b) ≅ ker L_0 ⊕ D and, for n ≥ 1,  Extⁿ(M_a,M_b) ≅ ker L_n ⊕ coker L_{n−1}.

Proof. Products: ℓ_a·x = a·yx, ℓ_a·y = xy = −q·yx, and ℓ_aℓ_b = (a − qb)·yx.
(1) For λ = c + c₁x + c₂y + c₃yx we get ℓ_aλ = cx + acy + (ac₁ − qc₂)yx. This is 0 iff c = 0 and c₂ = q^{−1}ac₁,
that is iff λ = ℓ_{a/q}c₁ + yx·c₃. Since yx = −q^{−1}ℓ_{a/q}y, the right annihilator of ℓ_a is ℓ_{a/q}Λ_D.
(2) Hom(Λ,Λ) = Λ and the dual maps are right multiplications λ ↦ λℓ. The same computation on the other side:
λℓ_{a'} = cx + ca'y + (c₂ − qc₁a')yx, so ker(·ℓ_{a'}) = Λℓ_{qa'} = im(·ℓ_{qa'}). The dual complex is exact.
(3) ℓ_bΛ_D = {cx + bcy} ⊕ D·yx, so M_b has the classes [c + c'y] (c, c' ∈ D) with [cx] = −[bcy].
Hom(Λ,M_b) = M_b and the n-th coboundary is right multiplication by ℓ_{aq^{−n}}:

    [c + c'y]·(x + aq^{−n}y) = [(c·a·q^{−n} − b·c)·y] = [L_n(c)·y].

So δⁿ(c,c') = (0, L_n(c)) and Extⁿ = (ker L_n ⊕ D)/(0 ⊕ im L_{n−1}). ∎

**Corollary 1a (commutative coefficients, integral form).** Let D = R be commutative and a = b a unit. Then
L_j is multiplication by a(q^{−j} − 1), so L_0 = 0 and

    Ext¹(M_a,M_a) ≅ R ⊕ ann_R(q−1),    Extⁿ(M_a,M_a) ≅ R/(q^{n−1}−1) ⊕ ann_R(qⁿ−1)   (n ≥ 1).

For R = ℤ[q^{±1}] (or F[q^{±1}], F a field): Extⁿ(M_1,M_1) ≅ R/(q^{n−1} − 1) for all n ≥ 1. In words: the n-th
self-extension sheaf on the torus G_m = Spec R is the structure sheaf of the torsion subgroup μ_{n−1}, where
μ_0 = G_m. For a field point q ∈ k^× the dimension is [q^{n−1}=1] + [qⁿ=1] (the second term is the Tor term of
base change; it is ann(qⁿ−1)). Hence, for a commutative ring R:

    Extⁿ(M_1,M_1) = 0 for all n ≥ 2  ⇔  q^m − 1 is a unit of R for every m ≥ 1,

and Ext¹(M_a,M_a) ≠ 0 always. A point of G_m with this property is a non-torsion point. G_m(k) has a
non-torsion point iff k is not algebraic over a finite field. A commutative ring that is finite-dimensional
over a finite field is finite, so it never has such a q.

The surviving class is c' = 1 in degree 1: the map ΩM_a = M_{a/q} → M_a sending the generator to the socle
element [y]. Over a field this is the tangent vector of the family a ↦ M_a (see T3).

**Corollary 1b (finite-dimensional coefficients never help).** Let D be finite-dimensional over a field k that
is central in D. Then L_j is k-linear on a finite-dimensional space, so dim coker L_j = dim ker L_j
and

    dim_k Extⁿ(M_a,M_a) = dim ker L_n^{a,a} + dim ker L_{n−1}^{a,a}   (n ≥ 1).

Since 1 ∈ ker L_0, Ext¹(M_a,M_a) ≠ 0 for every a. (For D = Mat_r(k) this is Morita-trivial; the point is that
it holds for every finite-dimensional D.)

**Corollary 1c (what a noncommutative coefficient ring must do).** M_a is ARC-type over Λ_D (D a division ring,
so Λ_D is local and M_a is not free) iff

    ad(a): c ↦ ca − ac is surjective on D,  and  c ↦ c·a·q^{−n} − a·c is bijective on D for every n ≥ 1.

By 1b this forces D to be infinite-dimensional over every central subfield. So the first
condition is exactly the piece that a commutative parameter can never supply: over commutative D the operator
L_0 is zero, over noncommutative D it is an inner derivation, and an inner derivation can be onto only in
infinite dimension. Literature (from memory, not source-checked): Schulz, Arch. Math. 62 (1994) 497–500
[citation checked], builds a QF ring of this kind over a suitable skew field and gets a nonprojective M with
Extⁱ(M,M)=0 for all i ≥ 1; his ring is not an Artin algebra. I have not checked that his ring is literally
Λ_D with central q; Corollary 1c is proved here independently and shows what any such construction needs.

## 3. T2: growth of syzygies over every field

**Theorem 2.** Let A be a finite-dimensional k-algebra, k any field, and M a nonprojective module with
Extⁱ(M, M⊕A) = 0 for all i > 0. Then:

1. ΩⁿM (n ≥ 1) is nonzero and has no projective summand.
2. Ext¹(ΩⁿM, ΩⁿM) = 0 for all n.
3. ΩᵃM ≇ ΩᵇM for a ≠ b.
4. For each d, #{n : dim_k ΩⁿM = d} ≤ c_d, the number of irreducible components of the variety of
   d-dimensional A_K-modules. In particular dim_k ΩⁿM → ∞, and the Betti numbers of M are unbounded.
5. If k is finite and A has g generators, then max_{i ≤ n} dim ΩⁱM ≥ ( log_{|k|}((n+1)/2) / g )^{1/2}.

Proof. (1) If ΩⁿM = Q ⊕ N with Q projective, the projection to Q extends to P_{n−1} since Ext¹(Ω^{n−1}M,Q)=0;
then Q is a summand of P_{n−1} inside rad P_{n−1}, so Q = 0. ΩⁿM ≠ 0 since pd M < ∞ and Ext^{>0}(M,A)=0 would
make M projective.
(2) Ext¹(ΩⁿM,ΩⁿM) ≅ Ext^{n+1}(M,ΩⁿM) ≅ Ext¹(M,M) = 0 by Lemma 1.
(3) Let a < b and ΩᵃM ≅ ΩᵇM. By Lemma 1, Extᵇ(M,ΩᵃM) ≅ underline-Hom(ΩᵇM,ΩᵃM) contains the class of an
isomorphism, which is nonzero because ΩᵃM is not projective (by (1), or by assumption if a = 0). But Extᵇ(M,ΩᵃM) ≅ Ext^{b−a}(M,M) = 0. Contradiction.
(4) Base change to K keeps all hypotheses, and (ΩⁿM)_K = Ωⁿ(M_K), because ΩM ⊗ K ⊆ rad(P)⊗K ⊆ rad(P_K).
By Voigt's lemma a module with Ext¹(X,X) = 0 has an open GL_d-orbit in the scheme of d-dimensional modules.
An open orbit is dense in an irreducible component, and two orbits are disjoint. So there are at most c_d rigid
modules of dimension d. Apply this to the modules (ΩⁿM)_K, which are rigid by (2) and distinct by (3).
(5) A d-dimensional module is given by g matrices of size d, so there are at most |k|^{gd²} of them, and
Σ_{d ≤ C} |k|^{gd²} ≤ 2|k|^{gC²}. Use (3). ∎

**Corollary 2a.** Over a finite-dimensional algebra over a field, a nonprojective module M with
Ext^{>0}(M,A) = 0 and bounded Betti numbers has Extⁿ(M,M) ≠ 0 for some n ≥ 1. If moreover k is algebraic over
a finite field, then M is eventually periodic (finitely many modules of each dimension over a finite field of
definition), so Extⁿ(M,M) ≠ 0 for infinitely many n.

Remarks.
- All the classical examples have bounded Betti numbers: Schulz 1986 and Liu–Schulz (ΩM_α ≅ M_{qα}, constant
  dimension; from memory), Jorgensen–Şega, Ringel–Zhang (3-dimensional syzygies; source-checked).
  By 2a none of them, and no variant with bounded syzygies, can be an ARC counterexample over a field.
- Schulz 1994 is the one bounded example with all self-extensions zero. It is consistent with 2a only because
  his ring is not finite-dimensional over a field: there is no module variety and no Voigt lemma. Corollary 1c
  is the same fact in formulas.
- The repository's examples obey Theorem 2 in the expected way: the 192-dimensional example has (n+1)²+1
  summands in step n; in the all-field construction weight n is carried by a delay line on E ⊕ Eⁿ and rooted
  odd cycles of growing length. Theorem 2 says some growth of this kind is forced, over every field.
- Testable prediction: in the all-field construction the minimal resolutions of Y over B and of the scalar
  module k over A have unbounded terms, over every field. (Not checked against the repository's computations.)
- This also answers the variety form of question (iii): if Ω acts on a family of modules of one dimension
  parametrized by the k-points of a variety, the modules are bounded, so 2a applies; no hypothesis on the
  action is needed. Over a field algebraic over a finite field the orbit is finite.
- Parts (1)–(3) over finite fields are in the Hall-growth note. Part (4) over all fields and Corollary 2a
  are the additions. They are probably folklore; I did not find a reference in the time available.

## 4. T3: twisted periodic modules and the leftover class

**Theorem 3.** Let A be a finite-dimensional k-algebra, σ ∈ Aut_k(A), and M a nonprojective module with
Ext^{>0}(M,A) = 0 and ΩM ≅ M^σ. Then Extⁿ(M,M) ≅ underline-Hom(M^{σⁿ}, M) for n ≥ 1, and:

(a) If M^{σ^m} ≅ M for some m ≥ 1, then Ext^{m}(M,M) ⊇ underline-End(M) ≠ 0.
(b) If the modules M^{σⁿ} (n ≥ 0) are pairwise non-isomorphic, then Ext¹(M,M) ≠ 0.
(b′) In case (b) with char k = 0: let G be the Zariski closure of σ^ℤ in Aut(A_K). There is a derivation
     δ ∈ Lie(G) ⊆ Der(A_K) whose class δ_M ∈ Ext¹(M_K,M_K) is nonzero. Hence the characteristic map
     HH¹(A) → Ext¹_A(M,M) is nonzero.
(c) If k is algebraic over a finite field, σ has finite order, so (a) holds.

So a twisted periodic module over a finite-dimensional algebra over a field is never ARC-type.

Proof. Twisting commutes with Ω, so ΩⁿM ≅ M^{σⁿ}; use Lemma 1. (a) is clear.
(b) Twisting is an autoequivalence, so Ext¹(M^{σⁿ},M^{σⁿ}) ≅ Ext¹(M,M). If this is 0, the M^{σⁿ} are
infinitely many rigid modules of one dimension, also after base change to K (Noether–Deuring). This
contradicts Voigt's lemma as in Theorem 2(4).
(b′) Work over K. Let ρ: A → Mat_d be M. The group G × GL_d acts on module structures by
(g,h)·ρ = h(ρ∘g^{−1})h^{−1}. Let H be the stabilizer of ρ and N = pr₁(H) = {g ∈ G : M^g ≅ M}, a closed subgroup.
G/G° is finite, so σ^r ∈ G° for some r ≥ 1, and σ^r ∉ N by assumption. So N∩G° ≠ G° and dim N < dim G.
In characteristic 0 orbit maps and surjections of algebraic groups are separable, so
Lie(H) = {(δ,Δ) : ρ(δ(a)) = [Δ,ρ(a)] for all a} and Lie(N) = pr₁ Lie(H). Thus
Lie(N) = {δ ∈ Lie(G) : a ↦ ρ(δ(a)) is an inner derivation A → End_K(M)}.
The class of a ↦ ρ(δ(a)) in HH¹(A, End_K(M)) = Ext¹(M,M) is δ_M, the image of δ under the characteristic map.
Since Lie(N) ≠ Lie(G), some δ has δ_M ≠ 0. HH¹ and Ext¹ commute with base change, so the map is nonzero over k.
(c) A and σ are defined over a finite subfield F: A = A₀ ⊗_F k and σ preserves A₀. Aut_F(A₀) is finite. ∎

Example. A = Λ_q, σ = σ_q: x ↦ x, y ↦ qy. Then M_a^{σ_q} ≅ M_{a/q} = ΩM_a. For q of infinite order and
a ≠ 0, ∞: G = G_m, Lie(G) is spanned by the Euler derivation E (E(x)=0, E(y)=y), and E_{M_a} spans
Ext¹(M_a,M_a) = k. This is the class the repository "spends" (472-note: "the characteristic value τ of the
derivation δ"). Theorem 3(b′) says this is not special to H_q: in characteristic 0, every twisted periodic family
with infinite orbit leaves a class that comes from HH¹(A). That is the general reason the repository's two-factor
step can produce a class in HH³ (the boundary of δ⊗τ) and remove it by changing the algebra.

Why Λ_q itself is hopeless, in one line (question (i)). Λ_q is Frobenius with Nakayama automorphism
x ↦ −qx, y ↦ −q^{−1}y (or its inverse, by convention), and τM_a ≅ M_a (recorded in the quantum-orbits note).
So the stable Serre functor Ω^{−1}τ sends M_a to Ω^{−1}M_a = M_{qa}, and the Auslander–Reiten formula gives
Ext¹(M_a,M_a) ≅ D underline-End(M_a) ≠ 0. On this family the stable category behaves as 1-Calabi–Yau. The explicit list of stable maps
(Theorem 1 with D = k, using underline-Hom(M_b,M_a) = Ext¹(M_{qb},M_a) = ker L_1^{qb,a} ⊕ coker L_0^{qb,a}):
underline-Hom(M_b,M_a) has dimension [b=a] + [qb=a]; the two surviving maps are the
identity and the socle map M_{a/q} → M_a. Literature: Xia, arXiv:2609.24007 (abstract checked) proves ARC
for all finite-dimensional quantum complete intersections, including the Liu–Schulz algebras; so no module
at all works there.

## 5. Question (ii): what each construction adds

Read against Theorems 1–3, a way out of "Ext¹ ≠ 0 or periodic" has to break one hypothesis.

| construction | what it adds | which hypothesis it breaks | result |
|---|---|---|---|
| Schulz 1986, Λ_q over a field | nothing | none | bounded, not periodic, Ext¹ ≠ 0 (T1, 1a) |
| Liu–Schulz 1994 (symmetric local, three variables; from memory) | τ = Ω² so the Ω-orbit is a τ-orbit | none | bounded infinite τ-orbit; Ext¹ ≠ 0 by T3(b) |
| Schulz 1994 | noncommutative coefficients D | "finite-dimensional over a field" (T2, 1b) | all Extⁱ(M,M) = 0, but not an Artin algebra |
| Jorgensen–Şega 2006, Ringel–Zhang 2020 (third variable z; see Proposition 6) | a square-zero ideal that marks one free point of the pencil; the algebra is no longer selfinjective and σ_q is no longer an automorphism | selfinjectivity and torus symmetry | Extⁱ(M,A)=0 without Gorenstein-projectivity; syzygies bounded, so by 2a not ARC-type |
| repository, characteristic 0 | product of two quantum lines, one extra vertex, one cubic term | bounded syzygies (growth (n+1)²+1) and "the class is intrinsic" (it is in the image of HH, T3(b′)) | ARC-type module, needs q of infinite order and char 0 |
| repository, all fields | weights of G_m instead of points of G_m | the orbit is not an orbit of k-points (T4) | ARC-type over every field |

The single theorem behind the table is Theorem 2 + Theorem 3: over a field, bounded or twisted periodic syzygies
always leave Ext¹ ≠ 0 or periodicity; in characteristic 0 the leftover Ext¹ class is a Hochschild value.
So a counterexample must have growing syzygies, and the classical drift can only be used as an ingredient
whose leftover class is then removed by a change of the algebra.

**Proposition 6 (the Ringel–Zhang algebra is the Schulz algebra with one marked point).** Let
Λ(q) = k⟨x,y,z⟩/(x², y², z², yz, xy+qyx, xz−zx, zy−zx) (relations source-checked, arXiv:1808.01809 §6.1;
basis 1, x, y, z, yx, zx). Then I = (z) = kz ⊕ kzx is a square-zero ideal, the subalgebra generated by x, y is
Λ_q, and

    Λ(q) ≅ Λ_q ⋉ I   (split square-zero extension),
    I as a right Λ_q-module ≅ M_{−1} = Λ_q/(x−y)Λ_q,   I as a left Λ_q-module ≅ Λ_q/Λ_q·y.

Proof. rad³ = 0 by the given basis. Λ(q)·z·Λ(q) is spanned by z, zx = xz = zy, and yz = 0; so I = kz ⊕ kzx.
I² = 0 since z² = 0 and zx·z = z·zx = z²x = 0. The span of 1, x, y, yx is closed under multiplication and maps
isomorphically onto Λ(q)/I = Λ_q. Right action on I: z·x = z·y = zx, zx·x = 0, zx·y = −q·z·yx = −q·zx·x = 0.
So z(x−y) = 0 and I_Λ is the 2-dimensional cyclic module M_{−1}. Left action: x·z = zx, y·z = 0, rad·zx = 0;
so the left module is Λ_q/Λ_q y. ∎

Reading (not proved here; I did not redo the Ext computations of Ringel–Zhang). The third variable does not
change the pencil of point modules or the translation by q. It glues one bimodule whose right side is the
point a = −1 on the free orbit of the torus and whose left side is a torus-fixed point. This mark is not
torus-invariant, so σ_q is not an automorphism of Λ(q) and the family is no longer homogeneous: the orbit
points that meet the mark behave differently (M(q), M(1), M(q³) have different reflexivity properties,
§7.5 of their paper, source-checked). With q of infinite order an orbit meets the mark at most once, which is
what makes "Extⁱ(M,Λ)=0 for all i>0 but not Gorenstein-projective" possible. Over a finite field every orbit
returns to the mark. By Corollary 2a these modules still have a nonzero self-extension. Compare the
repository's one-point extension A = [K V; 0 k] in the 472-note: there too one point V of the quantum line is
marked by a new piece of the algebra, but by a new vertex instead of a square-zero ideal at the old vertex.

Jorgensen–Şega (source-checked, arXiv:math/0410257 §1): k is not algebraic over a finite field, α ∈ k has
infinite multiplicative order, R = k[V,X,Y,Z]/(V², Z², XY, VX+αXZ, VY+YZ, VX+Y², VY−X²). I did not work out
the analogue of Proposition 6 for R.

Marczinzik's gendo-symmetric examples: not used here; I found no direct link in the time available.

## 6. T4: one formula for the orbit of points and the orbit of weights

Let k be any field and q ∈ k^× any unit (q = 1 allowed). Λ = Λ_q. Let T = G_m act on Λ by t·x = x, t·y = ty
(the grading |x| = 0, |y| = 1), and on P¹ with coordinates [s:t'] so that ξ = x⊗s + y⊗t' is invariant.
Let τ = τ_q be the action of the k-point q^{−1}: τ[s:t'] = [s : q^{−1}t'].

    𝓜 = coker( ξ· : Λ⊗O(−1) → Λ⊗O ),   a T-equivariant family of right Λ-modules on P¹.

Its fibre at a = t'/s is M_a; the fibres at the two T-fixed points are M_0 = Λ/xΛ and M_∞ = Λ/yΛ.

**Theorem 4.** For every field and every q, the complex of T-equivariant bundles

    ⋯ → Λ⊗O(−3) → Λ⊗O(−2) → Λ⊗O(−1) → Λ⊗O → 𝓜 → 0,   n-th map = left multiplication by (τ^{n−1})^*ξ,

is exact, and T-equivariantly

    Ωⁿ𝓜 ≅ (τⁿ)^*𝓜 ⊗ O(−n).

Consequences:
1. At a free point a ∈ T(k) = P¹ ∖ {0,∞}: O(−n) is trivial and ΩⁿM_a ≅ M_{q^{−n}a}. The orbit is the orbit of
   the point q in the group T(k). It is finite iff q is a torsion point; always finite if k is finite.
2. At the fixed point ∞: τ acts trivially, and O(−n)|_∞ is the n-th power of a nontrivial character χ of T
   (the weight of y). So Ωⁿ_gr M_∞ ≅ M_∞ ⊗ χⁿ = M_∞(−n) as graded modules. The orbit is n ↦ n+1 on the
   character lattice X^*(T) = ℤ. It is infinite over every field, also for q = 1.
3. At the fixed point 0 the weight of O(−1) is 0: Ω_gr M_0 ≅ M_0. (The two fixed-point weights of O(−1)
   differ by 1; which one is 0 depends on the chosen linearization.)
4. Graded self-extensions at ∞: underline-End(M_∞) is 2-dimensional in degree 0 (identity and socle map), so
   Extⁿ_gr(M_∞, M_∞(d)) ≠ 0 iff d = −n. In particular Extⁿ_gr(M_∞, M_∞ ⊕ Λ(d)) = 0 for all n > 0 and all d:
   M_∞ is "ARC-type" in the category of T-equivariant modules, over every field.

Proof. Fibrewise at [s:t'] the n-th map is left multiplication by sx + q^{1−n}t'y. As in Theorem 1 the right
annihilator of sx + uy is (sx + q^{−1}uy)Λ, of dimension 2, for every (s,u) ≠ 0. So the complex is fibrewise
exact, hence exact with locally free kernels of rank 2. The image of the n-th map is the cokernel of the
(n+1)-st, which is (τⁿ)^*𝓜 twisted by O(−n). All maps are T-invariant. (2)–(3): yΛ ≅ (Λ/yΛ) with generator
in degree 1, and xΛ ≅ Λ/xΛ with generator in degree 0. (4): Lemma 1 in the graded category and
underline-Hom(M_b,M_a) of dimension [b=a] + [qb=a] at a = b = ∞ (by the symmetry x ↔ y). ∎

Reading. The classical examples and the all-field construction use the same torus and the same formula.
The classical ones read it at a free orbit, where only the translation τ_q is visible; this needs a
non-torsion k-point of G_m (Corollary 1a: Extⁿ lives on μ_{n−1}). The all-field construction reads it at a
fixed point, where only the line bundle O(−n) is visible; this needs nothing from the field, because the
character lattice of G_m is ℤ over every base. On functions on T the two are the same operator: translation by
q acts on the weight-n part of O(T) = ℤ[ℤ] by qⁿ. Theorem 4 also holds over the base ring ℤ[q^{±1}] (apply Theorem 1(1) with D = R[a] and D = R[a^{−1}] on the
two charts), so 𝓜 is one integral object. Remark (literature, from memory, not source-checked): the Koszul dual
of Λ_q is the quantum plane, which is the twisted homogeneous coordinate ring B(P¹, O(1), τ_q) of
Artin–Van den Bergh, where the degree shift is F ↦ τ^*F ⊗ O(1). Theorem 4 is the same formula on the Λ_q side:
the syzygy is a pair (τ, L) with τ ∈ Aut(P¹) and L ∈ Pic(P¹) = ℤ. The classical examples use the Aut part
(torsion over finite fields); the weight orbit uses the Pic part (ℤ over every field).
This is a theorem for Λ_q only. For the repository's B the
statement "tensoring with the weight-one line is the successor" is recorded in the torus-character notes; I did
not re-derive it.

## 6b. T7: the point orbit is the weight orbit of the exterior algebra, seen through a twisted forgetful functor

This is the sharpest form of (iv). It needs no geometry.

Let A = ⊕_{n≥0} A_n be a finite-dimensional graded k-algebra and σ a graded automorphism. The Zhang twist A^σ
is A with the product a∗b = a·σ^{|a|}(b). For a graded right A-module N let Φ(N) be N with n∗a = n·σ^{|n|}(a).
Let F be the functor that forgets the grading, and N^{σ} the twist of N by σ.

**Theorem 7.** (1) Φ: gr-A → gr-A^σ is an isomorphism of categories (Zhang). It is exact, preserves projectives
and syzygies, and Φ(N^{σ}) = Φ(N)^{σ}, Φ(N(d)) = (Φ(N)(d))^{σ^{−d}}.
(2) For finite-dimensional graded A-modules N, N' and all n ≥ 0:

    Extⁿ_{A^σ}(FΦN, FΦN') ≅ ⊕_{d∈ℤ} Extⁿ_{gr-A}(N, N'^{σ^d}(d)).

(3) Λ_q is the Zhang twist of Λ_1 = k⟨x,y⟩/(x²,y²,xy+yx) (the exterior algebra if char k ≠ 2) by σ_q: x ↦ x,
y ↦ qy, with |x| = |y| = 1, and ΦM_a = M_a. Over Λ_1, for every field and every a ∈ P¹(k):
Ω_gr M_a ≅ M_a(−1), and Extⁿ_gr(M_a, M_c(d)) ≠ 0 iff c = a and d ∈ {−n, 1−n} (dimension 1 each).
So in gr-Λ_1 every point module has the pure weight orbit M_a(−n), n ∈ ℤ, and

    Extⁿ_gr(M_a,M_a) = k for n = 0, 1 and 0 for n ≥ 2,   over every field.

(4) The functor FΦ: gr-Λ_1 → mod-Λ_q sends the weight orbit M_a(−n) to the point orbit M_{aq^{−n}}, and (2)
reads Extⁿ_{Λ_q}(M_a,M_b) = ⊕_{d ∈ {−n,1−n}} [a = bq^{−d}], which is Theorem 1.

Proof. (1) Associativity: (n∗a)∗b = nσ^{|n|}(a)σ^{|n|+|a|}(b) = n∗(a∗b). A graded map is A-linear iff it is
A^σ-linear, since it preserves degrees. An element of degree i in N(1) has degree i+1 in N, so on Φ(N(1)) it
acts by σ^i and on Φ(N)(1) by σ^{i+1}; this gives the shift rule. (2) Ext over A^σ of finite-dimensional
graded modules is the sum over d of graded Ext into the shift by d; by (1), Φ(N')(d) = Φ(N'^{σ^d}(d)).
(3) In A^σ: x∗y = q·xy = −q·yx = −q·y∗x and x∗x = y∗y = 0; the dimension is 4. In Λ_1, ℓ_a² = 0, so
Ω_gr M_a = ℓ_aΛ_1 ≅ M_a(−1), and Lemma 1 gives Extⁿ_gr(M_a,M_c(d)) = underline-Hom(M_a,M_c)_{d+n}; by Theorem 1
with q = 1 this is zero for c ≠ a and is spanned by the identity (degree 0) and the socle map (degree 1) for
c = a. (4) M_c^{σ^d} ≅ M_{cq^{−d}}; substitute. ∎

What this says.
- The Ext pattern (k, k, 0, 0, …) of the Schulz module is the graded Ext pattern of a point module over the
  exterior algebra in two variables. That pattern exists over every field. No arithmetic is in it.
- The parameter q enters only through the forgetful functor F: forgetting the grading adds the terms d ≠ 0
  in (2). Twisting by σ_q moves the d-th term to the point q^{−d}b. If q has infinite order and a is a free
  point, all terms with d ≠ 0 land on other points and vanish. So "q of infinite order" means exactly: the
  twisted forgetful functor FΦ is faithful to the weight grading on the free orbits.
- Over a field algebraic over a finite field every graded automorphism σ of a finite-dimensional algebra has
  finite order m. Then the terms with m | d in (2) are Extⁿ_gr(N, N'(d)): the group Extⁿ over the cyclic
  ℤ/m-cover of A is a direct summand of Extⁿ_{A^σ}. So a Zhang twist over a finite field is never better than
  the cyclic cover of Proposition 5(c).
- (2) is a general formula. Literature: the abstract of Xia, arXiv:2609.24007, announces a formula comparing
  ordinary self-extensions under graded twisting for quantum complete intersections; I did not compare.
  Zhang twists are standard (J. J. Zhang 1996; from memory). The Liu–Schulz parameters (cyclic q, product q³)
  are not a ℤ-graded twist of an exterior algebra; they need a ℤ³-graded cocycle twist (not done here).
- For the all-field construction this gives a precise target (open): find a finite-dimensional algebra B over
  𝔽_p with a functor from a graded category gr-A (with a self-orthogonal weight orbit) that is faithful to
  weights without using an automorphism of infinite order. By T2 and Proposition 5 such a functor must send
  weight n to modules of growing size. The repository's B does this by the insertion successor on growing
  cycles; I did not prove that B is the target of such a functor from an explicit gr-A.

## 7. T5: how much a finite-dimensional algebra can keep (question (iv), second half)

T-equivariant Λ-modules are modules over the ℤ-cover Λ̃ (objects ℤ, Hom(i,j) = Λ_{j−i}), which is not a
finite-dimensional algebra. By Theorem 4(4), ARC fails there for a trivial reason.

**Proposition 5.** Let A = ⊕_{n≥0} A_n be a finite-dimensional graded algebra and M a finite-dimensional graded
module with Ext^{>0}(M,A) = 0, M not projective, and Ω_gr^p M ≅ M(−w) for some p ≥ 1 and w ≠ 0.
(a) Graded: Ext^{pj}_gr(M, M(d)) ≅ underline-End_A(M)_{d+jw}, which is zero for |j| large (d fixed).
(b) Ungraded: Ext^{pj}_A(M,M) ≅ underline-End_A(M) ≠ 0 for all j ≥ 1.
(c) Cyclic fold: over A_m = A # k[ℤ/m]^* (the ℤ/m-cover, finite-dimensional), with m' = m/gcd(m,w),
    Ω^{pm'}M ≅ M and Extⁿ_{A_m}(M,M) = ⊕_{d ≡ 0 (m)} Extⁿ_gr(M,M(d)). So Ext^{pm'}_{A_m}(M,M) ≠ 0.
    For A = Λ_q, M = M_∞: Extⁿ_{A_m}(M_∞,M_∞) ≠ 0 iff m | n. The vanishing window has length exactly m−1.
(d) Interval: if A_0 is semisimple, the full subcategory of the ℤ-cover on weights 0,…,N is a triangular
    algebra with semisimple diagonal, so it has finite global dimension and every module X with
    Ext^{>0}(X, algebra) = 0 is projective.

Proof. (a) Lemma 1 in the graded category and Hom_gr(M(−jw), M(d)) = Hom(M,M)_{d+jw}. (b) Sum over d. (c) The
push-down of M(−w) is M with the ℤ/m-grading shifted by w, and m'w ≡ 0; Ext over a finite cover is the sum of
graded Ext over the fibre of d. For M_∞ use Theorem 4(4): only d = −n occurs. (d) Standard. ∎

So the two cheap ways to make the weight orbit finite-dimensional both fail, for opposite reasons: a finite
quotient of the grading group makes the orbit return, and a finite window of weights makes the resolution stop.
The ℤ/2-cover K of H_q in the repository's 472- and 192-dimensional examples is a finite cover of this kind,
but its marked module is a lift of a free-orbit point M_a, not of a fixed point. The infinite orbit there is
still the q-orbit of points, which is why those examples need q of infinite order.

Best precise statement about the growing odd cycles (partly proved).
- Proved (Theorem 2): over a finite field, in any ARC-type situation the objects ΩⁿM are pairwise
  non-isomorphic and their dimensions tend to infinity, at least like (log n)^{1/2}. A finite-dimensional
  algebra cannot keep an infinite orthogonal orbit on modules of bounded size. Therefore "weight n" must sit on
  a support that grows with n. The delay line on E ⊕ Eⁿ and the rooted cycles of lengths 3, 5, 7, … are such
  supports.
- Proved (Proposition 5): the growth cannot be avoided by a finite cover or a finite window of the weight
  grading of a twisted periodic family.
- Open: whether linear growth is the least possible, and whether the cycle lengths 2n+1 are forced. The lower
  bound (log n)^{1/2} is far from linear. I have no proof that the repository's B is, in a precise sense, a
  finite presentation of the ℤ-cover of a specific graded algebra A with Ω_gr M ≅ M(−1); that would turn the
  "weights instead of points" reading into a theorem for B itself.

## 8. Bibliographic status

- Liu–Schulz, Proc. AMS 122 (1994) 1003–1005; Schulz, Arch. Math. (Basel) 62 (1994) 497–500: citations
  checked by web search (reference list of arXiv:1309.1088). Contents quoted from memory, not source-checked.
- Schulz, J. Algebra 100 (1986), "Boundedness and periodicity of modules over QF rings": from memory, not
  source-checked.
- Ringel–Zhang, arXiv:1808.01809v4: source-checked (PDF text): 6-dimensional local algebra Λ(q) with the
  relations of Proposition 6; M(q) is semi-Gorenstein-projective and not torsionless when q has infinite
  multiplicative order; all syzygies of M and M^* are 3-dimensional; completes Jorgensen–Şega.
- Jorgensen–Şega 2006, arXiv:math/0410257: source-checked for the field condition and the ring (see §5).
  Jorgensen–Şega 2004 (Adv. Math.): from memory, not source-checked.
- Xia, arXiv:2609.24007: abstract checked (ARC and Tachikawa II for finite-dimensional quantum complete
  intersections over any field; Ext¹ = Ext² = 0 forces projective; applied to Liu–Schulz algebras).
- Voigt's lemma and finiteness of rigid modules per dimension: standard; used in the repository already.
