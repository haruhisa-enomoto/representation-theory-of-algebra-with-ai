# Endpoint connectivity need not imply connectivity: constructing proof

Date: 2026-09-28. Main constructing author: `/root/fresh_candidates`.
Matrix-ray constructing author: `/root/homological_candidates`.
Status: complete constructing-agent refutation over C, using the complete
elementary matrix theorem in the companion proof identified below.
There has been no independent mathematical audit or owner checking.

## Target

Fu–Geng–Liu–Zhou, arXiv:2108.01925v4, formal conjecture
`c:conj-reach`, `source/arxiv-source.tex:315–318`, asserts that for a
connected finite-dimensional algebra over an algebraically closed field,
a path from the regular module A to the zero module in the support
τ-tilting graph implies that the whole graph is connected. Its existing
repository record is entry175 in the ninth-campaign formal-conjecture pool.

The counterexample below proves that the graph has at least two connected
components. It does not claim an exact count of all components.

## Algebra and conventions

Let k=C. Let A be the path algebra of the quiver

    x:1→1,   g:1→2,   y:2→2

modulo x⁴, y⁴ and xgy. Products are read in traversal order. Use finite
right modules and P_i=e_iA. The algebra is connected and has dimension15:
its two corners have bases (e₁,x,x²,x³), (e₂,y,y²,y³), and its cross corner
e₁Ae₂ has basis

    g, xg, x²g, x³g, gy, gy², gy³.

All opposite cross paths vanish. These paths are exactly the paths avoiding
the three monomial relations. In particular the ideal is admissible.

For a two-term projective complex, degree−1 precedes degree0. Its g-vector
is the multiplicity vector in degree0 minus that in degree−1. The standard
correspondence between basic two-term silting complexes and basic support
τ-tilting pairs identifies A with P₁⊕P₂ and the zero module with
P₁[1]⊕P₂[1]. A basic two-term presilting complex with two indecomposable
summands is silting; an almost complete two-term silting complex has exactly
two completions. These are the Adachi–Iyama–Reiten completion and mutation
theorems.

Exact primary locators: Adachi–Iyama–Reiten, *τ-tilting theory*,
arXiv:1210.1036v4, `source/TAUTILTING5.tex`: two-term correspondence,
lines1768–1775 (`sptsil4`); completion and the summand-count criterion,
1779–1785 (`silt2.28`); τ-rigidity versus positive homotopy Hom,
1799–1812 (`sptsil1`); two completions and adjacency,1919–1925
(`sptsil5`); graph identification,1935–1938 (`sptsil6`).

## A path between the required endpoints

There is a path of two edges

    P₁⊕P₂  —  P₁[1]⊕P₂  —  P₁[1]⊕P₂[1].

Indeed Hom_A(P₁,P₂)=e₂Ae₁=0. The middle complex is consequently presilting
and has two summands, hence is silting. Consecutive displayed objects share
one indecomposable summand and are distinct, so the two-completion theorem
makes each pair an edge. Loops do not invalidate this argument.

## A rigid object outside the proposed endpoint component

Let C be the cokernel of g:P₂→P₁. This map is injective since its images
g,gy,gy²,gy³ are independent. Thus C has minimal projective presentation

    0 → P₂ —g→ P₁ → C → 0,

dimension vector (4,3), and g-vector (1,−1). Every endomorphism of this
presentation is a pair r(x)∈k[x]/x⁴, s(y)∈k[y]/y⁴ satisfying
r(x)g=gs(y). The displayed cross-corner basis forces r and s to be the
same scalar. There are no homotopies because Hom_A(P₁,P₂)=0. Hence
End_A(C)=k and C is indecomposable.

The positive self-Hom of its projective complex is

    e₁Ae₂ / (k[x]g + gk[y]) = 0.

Therefore C is τ-rigid. It has a support τ-tilting completion. To refute
the conjecture, it remains to show that no vertex of the endpoint component
contains this summand.

## Transporting the locally free matrix problem

Put B=A/(x) and S=k[y]/y⁴. Thus B has corners k,S and cross corner gS.
Consider a B-projective complex

    Q₂^a —gF(y)→ Q₁^b,      F(y)∈Mat_(b×a)(S),

where F(0) has full column rank. Replace Q_i by P_i and keep the same
matrix to obtain an A-complex T(F).

The following two facts hold both for an individual matrix and for a
block diagonal matrix representing a finite direct sum.

First, T(F) is presilting if and only if its B-complex is presilting.
The positive self-Hom is the cokernel of the tangent map

    (L,H) ↦ L·gF − gF·H,

where over A, L∈Mat_b(k[x]/x⁴), H∈Mat_a(S), and the target is
Mat_(b×a)(e₁Ae₂). Reduction modulo x gives exactly the analogous map
over B. The remaining target directions are x^i g U_i, i=1,2,3, for
arbitrary scalar matrices U_i. Because xgy=0,

    (x^i L_i)gF(y) = x^i g L_iF(0).

Full column rank of F(0) makes L_i↦L_iF(0) surjective. Every extra
direction is therefore in the image, which proves the cokernel assertion.

Second, indecomposability is preserved. Reduction modulo x maps the
chain endomorphism ring of T(F) onto that of its B-complex: any B-chain
endomorphism (L₀,H), with L₀ scalar, lifts unchanged. The kernel consists
of pairs (Σ_(i=1)^3 x^i L_i,0) satisfying L_iF(0)=0, and is a nilpotent
ideal. There are again no homotopies, since the opposite cross corner
vanishes. A finite-dimensional ring with a nilpotent ideal is local if
and only if its quotient is local. Thus an indecomposable B-complex lifts
to an indecomposable A-complex.

The rank condition has a useful intrinsic source: a locally free B-module
with projective presentation Q₂^a→Q₁^b has at vertex2 an exact sequence
of S-modules 0→S^a→S^b→S^(b−a)→0. It splits over S; reduction modulo y
therefore makes F(0) injective. No choice of normal form is required.

## The constructed infinite ray

The companion elementary matrix theorem supplies an infinite sequence of
indecomposable B-complexes V_i, i≥0, with the following properties:

1. V₀=Q₁; each V_i has the displayed locally free presentation, allowing
   a=0 at i=0.
2. V_i⊕V_(i+1) is presilting for every i≥0.
3. Their g-vectors, written in the Q₁,Q₂ basis, are

       v_(2n)=(2n+1,−n),
       v_(2n+1)=(4n+4,−(2n+1))       (n≥0).

The first matrices after Q₁ are F₁=(1,y,y²,y³)^t and F₂=(1,y,y²)^t.
The companion theorem proves their infinite continuation, full column
rank at y=0, local endomorphism rings, and tangent-map surjectivity for
every neighboring block sum. Its construction consists of two explicit
kernel/cokernel reflections over k[y]/y⁴. It holds over every field and
in particular over the chosen field C. No geometric or root-system
classification is needed for this input.

The complete companion proof is
`../homological/rigid-truncated-polynomial-matrices.md`, authored by
`/root/homological_candidates`, SHA256
`9b41021bc88227119cae6e6c49ad486b6e0df578c5ebbab85f37805f4f46b267`.
That authored theorem is used by provenance, without an independent audit.
Its matrix tangent map is precisely the B-complex tangent map above.
Its local endomorphism rings establish indecomposability because there
are no opposite-corner homotopies. Thus all three listed ray properties
follow directly at the required scope.

Finite QPA probes supported the first four steps during discovery but
are not used to prove the infinite ray. Their exact limited scope and
explicit termination are recorded separately in `probe-status.md`.

## The entire endpoint component

Let T_i be the transported indecomposable A-complexes. The transport
lemma and the two-term completion theorem make every

    U_i=T_i⊕T_(i+1)

a two-term silting complex. The vectors are pairwise distinct, so these
are distinct vertices. U_i and U_(i+1) share T_(i+1), hence are adjacent.
For i≥1, U_(i−1) and U_(i+1) are the two different neighbors of U_i.
U₀ also shares T₀=P₁ with A, so its other neighbor is A.

The algebra has an anti-isomorphism exchanging vertices1,2 and x,y,
and fixing the reversed connecting arrow. The duality on projective
complexes, followed by the shift putting degrees back in [−1,0], sends
g-vectors (u,v) to (−v,−u). It preserves indecomposability, presilting,
and adjacency. It sends A to A[1], the vertex corresponding to zero.
It therefore gives a second infinite ray W_i of silting vertices starting
at zero, whose indecomposable g-vectors are −swap(v_i).

Together, the U-ray, A, the intermediate vertex P₁[1]⊕P₂, zero, and the
W-ray form a bi-infinite path. Every vertex on this path already has its
two distinct neighbors on the path. The support τ-tilting graph of a
two-simple algebra is2-regular, so this path is an entire connected
component.

Every positive-first, negative-second g-vector on its U-ray satisfies
u>2(−v); on its W-ray it satisfies −v>2u. The finite bridge uses only
±standard basis vectors. Thus (1,−1) occurs nowhere on this component.
Since the indecomposable τ-rigid C has a completion, a vertex outside
this component exists. The support τ-tilting graph is disconnected,
although its required endpoints are joined by the explicit two-edge path.

This proves the asserted counterexample to the exact broad conjecture.
The main argument and its companion matrix proof are symbolic; neither
depends on extrapolation from a numerical calculation.

## Selection and evidence boundary

An internal exact-author/identifier search found no previous closure in
the settled-conjecture index or homological-implications claim catalog.
The earlier eleventh- and twentieth-campaign handoffs retained this exact
target unresolved, with no continuing allocation. The lead explicitly
allocated it to this strand. The existing source uses right modules and
an algebraically closed field (source lines315,333), matching the proof.

The lead owns the current source-version and forward-citation screen;
the supporting source-screen agent reported no general settlement in
arXiv:2401.05158v4,2212.10880v1,2602.17197v3. Those papers concern
proper algebra classes. This note makes no publication-priority claim.
The main author did not inspect or independently verify the matrix
author's proof; both complete constructing arguments must be retained
with their separate provenance.
