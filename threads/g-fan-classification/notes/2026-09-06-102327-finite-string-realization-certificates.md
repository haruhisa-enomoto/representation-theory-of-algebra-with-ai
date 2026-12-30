# Finite witnesses decide realization by a fixed string algebra

Date: 2026-09-06T10:23:27.599616+09:00
Agent: Codex
Status: proved/agent

Let A=kQ/I be a finite-dimensional string algebra with n vertices, and
let F be a finite complete simplicial fan with primitive integral rays
in the ordered projective coordinates, containing the positive and
negative projective cones. Put P_i=e_iA. For a ray vector v other than
a negative projective vector, define

`B_A(v) = Σ_i max(v_i,0) dim_k P_i`.

Then Σ(A)=F if and only if each such v can be assigned a string module
M_v with g(M_v)=v and dim_k M_v≤B_A(v), such that the assigned modules
and negative projectives in every maximal cone form a τ-rigid pair.
Thus realization by this fixed presentation can be decided by examining
only strings of length at most max_v B_A(v)−1 and finitely many
compatibility tests. No representation-finiteness assumption is needed.

## Necessity and the dimension bound

The support-τ-tilting correspondence identifies indecomposable two-term
presilting complexes with minimal presentations of indecomposable τ-rigid
modules and with shifted indecomposable projectives. For a τ-rigid M,
the terms P₁,P₀ of its minimal presentation have no common indecomposable
projective summand. Hence, if g(M)=v, necessarily

`P₀ = ⊕_i P_i^(max(v_i,0))`,

and the epimorphism P₀→M proves the dimension bound.
A string word of length r gives a module of dimension r+1, so this also
bounds the word length. Bands cannot contribute τ-rigid summands by the
[arbitrary-field string argument](2026-09-06-095734-field-independence-of-all-string-g-fans.md).

For precise standard inputs, AHIKM III, arXiv:2508.18678v1,
`2_Preliminaries.tex:51–57`, recalls the disjointness of the projective
terms for two-term presilting complexes over an arbitrary field.
Adachi–Iyama–Reiten, *τ-tilting theory*, arXiv:1210.1036v4,
`TAUTILTING5.tex:1768–1791`, gives the support-τ-tilting/two-term-silting
correspondence and the completion and summand-count criterion; its
minimal-presentation Hom criterion is at lines 686–704. Their direct
proof that the two projective terms have no common summand is at
lines 709–724. Our modules are right modules, so apply the left-module
formulation to Aᵒᵖ when needed.

## Sufficiency from complete coverage

Each maximal cone of F has n distinct rays. The corresponding compatible
indecomposable modules and shifted projectives therefore form a basic
two-term silting complex. Its g-cone is exactly that maximal cone.
Thus every cone of F is a genuine cone of Σ(A).

Since F is finite and complete, no further maximal cone of Σ(A) can
exist. A distinct full-dimensional cone would have interior intersection
with an existing full-dimensional cone of F, contradicting the g-fan
intersection property. Every indecomposable two-term presilting complex
has a two-term silting completion, so no additional lower-dimensional
cone can occur either. Hence Σ(A)=F.

The positive certificate argument actually works for every elementary
finite-dimensional algebra. The string assumption is needed to replace
an arbitrary module search by a finite word list: the string/band
classification and the exclusion of bands leave only the finitely many
words within the proved dimension bound. Existence of a compatible
assignment over that finite list is a finite decision problem; no
uniqueness assumption about the chosen witnesses is needed for this
formulation.

## The QPA certificate boundary

The maintained verifier `lib/g_fan_realization_qpa.py` reconstructs only
the supplied module witnesses in QPA. It checks indecomposability,
τ-rigidity, each integral g-vector, and every compatibility pair used by
a maximal cone. Its modules need not form a complete AR catalog.

To check completeness directly, it uses the fact just established that
all supplied cones are actual g-cones and hence have disjoint interiors.
For a unimodular cone in an orthant, its normalized intersection volume
with the ℓ¹ unit simplex is

`1 / ∏_(v in the cone) ||v||₁`.

The verifier requires the sum to be one in each orthant. A finite union
of closed cones with disjoint interiors and full volume covers the
orthant: any missing point would have a relative open neighborhood
missing from the closed union, of positive volume. These checks certify
the full fan. Supporting-hyperplane and mutation checks then certify
convexity. This volume argument does not presume arbitrary supplied
geometric cones are disjoint; it uses their QPA-certified g-cone status.

`lib/string_module_candidates_qpa.py` generates reduced string words
modulo inversion and produces their standard zero-one matrix input in
QPA's row-action convention. QPA's checked constructor validates the
relations, and all module operations remain in QPA.

Tests cover A₂, loop strings with distinct projective and injective
branching, and the representation-infinite algebra

`k⟨a,b⟩/(a²,ab,ba,b²) × k × k × k`.

Only its four projective module witnesses are needed to certify its
16-cone rank-four fan. Removing one actual cone is rejected by the
coverage check. These tests exercise the certificate mechanism, not
an exhaustive classification of realizing algebras.

## Small negative certificates

Nonconvexity requires even fewer witnesses. Certify one actual maximal
g-cone with rays v₁,…,v_n and one further actual primitive g-ray w.
Let b be the unique linear form with b(v_i)=1. If b(w)>1, the algebra
cannot be g-convex. In a convex union of g-simplices, the outer facet of
any maximal simplex must be supported by its height-one hyperplane:
inside that maximal cone, no other g-cone has interior overlap, so the
outer facet is a boundary facet of the union. The violating ray contradicts
that necessary supporting inequality.

The verifier `verify_nonconvexity_witness` therefore needs at most n+1
module witnesses, with negative projectives treated directly. It proves
nonconvexity without auditing an entire saved AR catalog or its other
cones. Its test uses the hereditary D₄ quiver with arrows 0→1, 0→2,
3→0 and rejects a corrupted supporting value.

## Canonical implications

Representation-infinite string presentations are accessible to an exact
fixed-presentation realization test. The bound is proved and depends on
the target rays and the actual projective dimensions; it is not an
arbitrary string-length cap. A general bound on realizing presentations
is still missing. This result therefore supplies a construction and
verification method without closing the full classification by itself.
