Date: 2026-07-13 01:40 JST
Agent: claude
Type: proof

# The U_x-form of the distributivity theorem; the Boolean classification

Three closing results: the one-line form of Theorem F1 (resolving the
conceptual half of F1a), the classification of the Theorem-B (Boolean)
class (resolving literature task L1 by direct proof), and literature
pointers for L4.

## 1. Theorem F1-U: the one-line distributivity criterion

For x ∈ ind A define the **non-dominating locus**
U_x = {y ∈ ind A : x ∉ icl(y)} = {y : x is not a matrix subquotient of y}.
Note x ∉ U_x.

**Theorem F1-U.** For every finite-dimensional algebra A:
L_I(A) is distributive ⟺ U_x is image-closed for every x ∈ ind A.

Proof. By Lemma PW, distributivity ⟺ pointwise decomposability ⟺ for
every x there is NO class S with x ∈ h(S) and x ∉ icl(y) for all y ∈ S.
Such an S is precisely a subclass of U_x, and by monotonicity the worst
case is S = U_x (finitary). So the condition is: x ∉ h(U_x) for all x.
Finally x ∉ h(U_x) ⟺ h(U_x) = U_x: any y ∈ h(U_x) ∖ U_x has
x ∈ icl(y) ⊆ h(U_x). ∎

Remarks. (a) For projective or injective x, U_x = ind A ∖ {x} and is
automatically image-closed (split escape), so the condition bites only
at npi x — consistent with Theorem F1, whose nested-cones + primeness
condition is exactly the unpacking of "U_x image-closed" and remains
the practical test. (b) In the rep-finite case, Theorem LOC refines
this: μ_I(x) = #{maximal image-closed subclasses of U_x} (every
image-closed class avoiding x lies in U_x, since a member dominating x
would pull x in), and μ_I(x) = 1 ⟺ U_x image-closed, with U_x itself
the unique copoint. (c) Comparison with CFY: their L_Q criterion "every
indecomposable has a unique maximal submodule" and ours "every
non-dominating locus is image-closed" are both one-line; ours quantifies
over loci rather than submodule structure — a genuinely lattice-flavored
criterion. F1a's remaining content is only whether "gen-prime" alone has
a submodule-style paraphrase.

## 2. Theorem B-C: classification of the Boolean class (L1 resolved)

**Theorem B-C.** Let A be a finite-dimensional elementary algebra
(A ≅ kQ/I, I admissible; e.g. any basic algebra over an algebraically
closed field). Then every indecomposable A-module is projective or
injective ⟺ A ≅ a finite product of path algebras of quivers A₁, A₂,
and A₃ with sink or source orientation. Hence L_I(A) is Boolean exactly
for these products.

Proof. (⇐) is the census-certified list (Theorem B examples). (⇒) Every
simple is projective or injective; S_v projective means no arrows leave
v, S_v injective means none enter, so every vertex of Q is a sink or a
source. Then Q has no paths of length 2, so rad²(kQ) = 0 contains I,
forcing I = 0 (admissibility): A = kQ is hereditary bipartite. On a
connected component with n ≥ 3 vertices, projectives and injectives are
disjoint (an indecomposable projective-injective star would force the
component to be a single edge), so the condition needs
#roots ≤ #proj + #inj = 2n; for A_n this means n(n+1)/2 ≤ 2n, i.e.
n ≤ 3; D and E types and all non-Dynkin bipartite quivers fail (the
latter have infinitely many indecomposables against ≤ 2n proj/inj). The
surviving connected bipartite quivers are A₁, A₂, A₃ zigzag. ∎

Literature status: three targeted web searches (2026-07-13) surfaced no
established name or source for this class — the closest hits are the
unrelated Auslander–Ringel–Tachikawa circle — so we record our own proof
and keep a likely-folklore flag rather than a citation. L1 closes as a
theorem instead of a citation.

## 3. L4 pointer

The copoint framework of Lemma CP is classical: Edelman–Jamison ("The
theory of convex geometries", Geom. Dedicata 1985) characterize convex
geometries by every copoint having a unique attaching point, and
Edelman–Saks compute cdim from the meet-irreducible poset. Our
distributivity clause (μ ≡ 1 ⟺ distributive) is in the immediate orbit
of their poset-convexity example and is likely folklore; our proof
stands as proved/agent with this pointer. (Web sources:
link.springer.com/article/10.1007/BF00149365 and the "Geometry of
convex geometries" survey, hal-04728856.)

## Proposed ledger changes

- Add THEOREM F1-U (one-line criterion: distributive ⟺ every
  non-dominating locus U_x is image-closed; general fin-dim; LOC
  refinement μ_I(x) = #maximal image-closed subclasses of U_x) —
  proved/agent. Mark F1a's conceptual half RESOLVED (remaining: a
  submodule-style paraphrase of gen-primeness alone, optional).
- Add THEOREM B-C (Boolean classification; L1 resolved by direct proof,
  likely-folklore flag, searches recorded) — proved/agent.
- L4: record the Edelman–Jamison / Edelman–Saks pointers on row 20.
