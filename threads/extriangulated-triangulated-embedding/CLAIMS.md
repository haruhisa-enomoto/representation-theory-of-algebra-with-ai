# Durable claims: extriangulated-triangulated-embedding

### 1. Topological embedding

Status: proved/literature

Statement: If an extriangulated category C is equivalent, with its specified
structure, to the homotopy category of a small exact ∞-category, then C is
equivalent as an extriangulated category to a full extension-closed
subcategory of a triangulated category.

Evidence:

- [Survey, source K and source G](notes/2026-09-15-204224-initial-literature-survey.md#positive-embedding-results).

Dependencies: none.

### 2. Algebraic characterization

Status: proved/literature

Statement: For a skeletally small extriangulated category C, the following
are equivalent: C is equivalent as an extriangulated category to a full
extension-closed subcategory of an algebraic triangulated category; C has
an exact dg enhancement; C is equivalent as an extriangulated category to
B/[P₀] for a Quillen exact category B and a class P₀ of projective-injective
objects, with the induced quotient structure. These conditions define
algebraic extriangulated categories.

Evidence:

- [Survey, source C](notes/2026-09-15-204224-initial-literature-survey.md#positive-embedding-results).

Dependencies: none.

### 3. Algebraicity survives relative substructures

Status: proved/literature

Statement: If (C,E,s) is a small algebraic extriangulated category and
F ⊆ E is a closed additive subbifunctor, then (C,F,s|F) is algebraic.
Here closed means that the restricted data form an extriangulated category.

Evidence:

- [Survey, source M](notes/2026-09-15-204224-initial-literature-survey.md#recent-closure-results).

Dependencies: none.

### 4. Negative first extensions are necessary

Status: proved/literature

Statement: If F realizes (C,E,s) as a full extension-closed subcategory of
a triangulated category T with its induced extriangulated structure, then
E⁻¹(X,Y) = T(FX,FY[-1]), with the triangle connecting maps, is a negative
first extension structure on C in the sense of Adachi–Enomoto–Tsukamoto.
In particular both associated five-term sequences ending in Hom are exact.

Evidence:

- [Survey, source A](notes/2026-09-15-204224-initial-literature-survey.md#negative-extensions-and-the-obstruction-question).

Dependencies: none.

### 5. Negative first extensions from an exact Serre functor

Status: proved/agent

Statement: Let C be a Hom-finite k-linear extriangulated category over a
field k, with a k-linear extriangulated autoequivalence S and bifunctorial
isomorphisms Hom(U,V) ≅ D Hom(V,SU), where D=Hom_k(-,k). Then
N(X,Y)=D E(Y,SX), with the dual Hom–E connecting maps, is a negative first
extension structure in the sense of Adachi–Enomoto–Tsukamoto. In particular
S=Id applies whenever Hom(U,V) ≅ D Hom(V,U) bifunctorially.

Evidence:

- [First attack, Section 2](notes/2026-09-15-205447-first-attack.md#2-exact-serre-duality-supplies-negative-first-extensions).

Dependencies: none.

### 6. Finite split semisimple realization

Status: proved/agent

Statement: Over any field k, every k-linear extriangulated category whose
underlying category is equivalent to mod(k^n), n≥1, is equivalent as an
extriangulated category to a full extension-closed subcategory of
underline(mod Λ), where Λ is a product of finite-dimensional
radical-square-zero self-injective cyclic Nakayama algebras. Λ can be
chosen with at most 2n simple modules and dimension at most 4n.

Evidence:

- [First attack, Section 3](notes/2026-09-15-205447-first-attack.md#3-complete-realization-in-the-finite-split-semisimple-case).

Dependencies: none.

### 7. Finite-type reduction and one-indecomposable realization

Status: proved/agent

Statement: Let (C,E,s) be a Hom-finite, idempotent-complete k-linear
extriangulated category with finitely many indecomposable isomorphism
classes. Then C has enough E-projectives and enough E-injectives, and E
is finite-dimensional on each pair of objects. If either the E-projectives
or the E-injectives consist only of zero, the specified structure is
triangulated. In particular, if C has precisely one nonzero indecomposable
up to isomorphism, its structure is either split or triangulated and has
a full extension-closed triangulated realization. This applies to every
k-linear extriangulated structure on proj Λ for a finite-dimensional
local k-algebra Λ.

Evidence:

- [Finite-type reduction, Sections 2–6](notes/2026-09-15-210730-finite-type-defect-reduction.md#2-defect-support-is-exactly-the-nonprojective-support).

Dependencies: none.

### 8. Split two-indecomposable realization

Status: proved/agent

Statement: Let C be a Hom-finite, idempotent-complete k-linear
extriangulated category with precisely two nonzero indecomposable
isomorphism classes. If its E-projectives are add P and its E-injectives
are add I for the two distinct indecomposables P,I, then C has a full
extension-closed realization in an algebraic triangulated category.
Independently, if both indecomposable endomorphism division rings
are k, every specified extriangulated structure on C has a full
extension-closed triangulated
realization, without requiring the target to be algebraic. In the
connected Frobenius case with exactly one projective-injective
indecomposable, the target can be chosen algebraic.

Evidence:

- [Two-indecomposable realizations, Sections 2–5](notes/2026-09-15-211858-two-indecomposable-realizations.md#2-distinct-projective-and-injective-indecomposables).
- [Split two-object realization, Sections 1–6](notes/2026-09-16-010546-split-two-object-realization.md).

Dependencies: 2, 7, 10, 12, 13, 14.

### 9. Arbitrary split local nonprojective corners

Status: proved/agent

Statement: For every finite-dimensional local k-algebra R with
R/rad R=k, there exists a connected, Hom-finite, idempotent-complete
k-linear Frobenius exact category C_R with exactly two indecomposables
X,Q, with End(X)=R, projective-injectives add Q, and Ext¹(X,X)=k.
It has a full extension-closed exact realization in mod Γ_R for a
finite-dimensional algebra Γ_R of dimension dim_k R+4, and hence the
required triangulated realization in D^b(mod Γ_R).

Evidence:

- [Arbitrary local corners, Sections 1–4](notes/2026-09-15-215941-arbitrary-local-corners.md#1-the-ambient-algebra-and-its-module-description).

Dependencies: none.

### 10. Algebraicity survives injective-to-projective morphism ideals

Status: proved/literature

Statement: Let C be a skeletally small algebraic extriangulated category,
and let a be the two-sided ideal generated by a family of morphisms
I→P with I injective and P projective. Then C/a, with the unchanged
extension groups and the induced realization, is algebraic. The family
may consist of selected morphisms rather than all injective-to-projective
morphisms, and its generators need not be identities.

Evidence:

- [Morphism-ideal quotients, Sections 1–2](notes/2026-09-15-222213-morphism-ideal-quotients.md#1-checked-sources-and-precise-scope).

Dependencies: none.

### 11. Associative visible negative actions and Hom-finite kernel coverage

Status: proved/agent

Statement: Let C be an essentially small extriangulated category.
Let M(X,Y) consist of additive natural
pairs α:E(-,X)→C(-,Y), β:E(Y,-)→C(X,-) satisfying
α(e)^*ζ=β(ζ)_*e for every e∈E(Z,X), ζ∈E(Y,W).
The two evaluation pairings satisfy both alternating associativity
identities. They extend to an associative category on all integer
shifts of C, preserving C, E, and M as degrees zero, one,
and minus one. If C is Hom-finite k-linear over a field k,
use k-linear pairs: for each conflation A --f--> B→Y realizing δ, evaluation
(α,β)↦β(δ) surjects onto ker C(X,f), and the dual evaluation
surjects onto the kernel of precomposition with any deflation.
No enough-projective/injective or Ext-finiteness assumption is required.
Exactness at M terms, and triangulated realizability, are not asserted.

Evidence:

- [Global negative actions, Sections 1–4](notes/2026-09-15-223342-global-negative-actions.md#1-the-global-necessary-condition).
- [Visible associativity, Sections 1–3](notes/2026-09-16-022150-visible-associativity-and-repair-obstruction.md).

Dependencies: none.

### 12. Exact covers for permutation families and semisimple stable categories

Status: proved/agent

Statement: Let C be k-linear extriangulated over a field, σ a
permutation of {1,…,n}, and X_{σi}→P_i→X_i conflations with
projective-injective P_i and classes δ_i such that E(X_a,X_b)
is kδ_a if b=σa and zero otherwise. The full subcategory of finite
sums of the X_i,P_i and any finitely many additional
projective-injectives is extension-closed and algebraic, as is its
direct-summand closure if C is idempotent-complete. Consequently
every Hom-finite, idempotent-complete finite-type k-linear Frobenius
category whose stable category is additively equivalent to mod(k^n)
is algebraic. The two-object case includes stable End(X)=k, all
multiplicity-one cases with End(X)/rad End(X)=k, and all such
split cases with dim End(X)≤3.

Evidence:

- [Universal self-extension cover, Sections 1–6](notes/2026-09-16-000224-universal-self-extension-cover.md).
- [Semisimple stable exact cover, Sections 1–4](notes/2026-09-16-000852-semisimple-stable-exact-cover.md).

Dependencies: 2, 7, 10.

### 13. The residual two-object case has two elementary conflations

Status: proved/agent

Statement: Let C be connected, Hom-finite, idempotent-complete and
k-linear Frobenius, with indecomposables X,Q, projective-injectives
add Q, and End(X)/rad End(X)=k. Its stable endomorphism algebra
A=End(X)/[Q](X,X) is either k or k[ε]/(ε²). In the latter case
every conflation is a direct sum, up to isomorphisms, of split
conflations and copies of X→Q^m→X realizing a left A-module
generator δ of E(X,X), and X→X⊕Q^r→X realizing ε_*δ.
Here m≥2 and r≥1; the right action on E may be twisted.

Evidence:

- [Residual stable dual numbers, Sections 1–2](notes/2026-09-16-001933-residual-stable-dual-numbers.md).

Dependencies: 7.

### 14. Projective-brick classification by cusp categories

Status: proved/agent

Statement: Let C be a connected, Hom-finite, idempotent-complete
k-linear Frobenius extriangulated category over a field, with
indecomposables X,Q, projective-injectives add Q, and
End(X)/rad End(X)=k. If End(Q)=k, then C is algebraic.
Its nonsemisimple-stable cases are classified up to k-linear
extriangulated equivalence by r≥1: the cusp category C_r has
stable End(X)=k[ε]/(ε²), dim End(X)=4r², cross-Hom
dimensions 2r, and elementary middle terms Q^(2r), X⊕Q^r.
Every r occurs over every field.

Evidence:

- [Cusp covers and arbitrary multiplicity, Sections 1–4](notes/2026-09-16-003728-cusp-covers-and-arbitrary-multiplicity.md).
- [Projective-brick realization and radical quotient, Sections 1–7](notes/2026-09-16-004650-projective-brick-realization.md).

Dependencies: 2, 10, 12, 13.

### 15. Stably orthogonal finite-type Frobenius realization

Status: proved/agent

Statement: Let C be a Hom-finite, idempotent-complete
k-linear Frobenius extriangulated category with finitely many
indecomposable isomorphism classes and all indecomposable
endomorphism division rings k. If underline C(X,Y)=0 for
distinct nonprojective indecomposables X,Y, then C has a full
extension-closed triangulated realization of its specified structure.
If additionally C is connected and has a nonzero projective-
injective object, it is algebraic.

Evidence:

- [One-nonprojective realization, Sections 1–5](notes/2026-09-16-011627-one-nonprojective-realization.md).
- [Stable-block gluing, Section 6](notes/2026-09-16-012807-stable-block-gluing.md#6-application-when-different-nonprojectives-are-stably-orthogonal).

Dependencies: 2, 10, 12, 16.

### 16. Gluing exact covers of orthogonal stable blocks

Status: proved/agent

Statement: Let C be a skeletally small k-linear Frobenius
extriangulated category over a field, whose stable category has a
finite orthogonal triangulated decomposition into blocks T_i.
Let C_i be their full inverse images, and assume every object
of C is isomorphic to a finite direct sum of objects from the
C_i. If each C_i admits a full, essentially surjective k-linear
extriangulated functor from a skeletally small k-linear Frobenius
exact category inducing natural isomorphisms on E, then C admits
such a cover as well and is algebraic.

Evidence:

- [Stable-block gluing, Sections 1–5](notes/2026-09-16-012807-stable-block-gluing.md).

Dependencies: 2, 10.

### 17. Stable radical-square-zero two-cycle realization

Status: proved/agent

Statement: Let C be a Hom-finite, idempotent-complete k-linear
Frobenius extriangulated category with finitely many indecomposable
isomorphism classes and all indecomposable endomorphism division
rings k. If its stable additive category has two indecomposables
with scalar endomorphism rings, one-dimensional Hom spaces in both
directions, and zero composites of the two cross arrows, then C
is algebraic with its specified extriangulated structure. If C is also
connected and has only one indecomposable projective-injective Q
with End(Q)=k, its labelled equivalence classes are exactly C_{r,s},
r,s≥0 and r+s>0, parametrized by the two projective almost-split
multiplicities. Without labels, the pair is determined up to swap.

Evidence:

- [Stable two-cycle realization, Sections 1–10](notes/2026-09-16-020123-stable-two-cycle-realization.md).
- [Graded cusp comparison, Sections 1–3](notes/2026-09-16-014707-stable-two-cycle-comparison.md).
- [Two-cycle triangulation uniqueness, Sections 1–4](notes/2026-09-16-021130-two-cycle-triangulation-uniqueness.md).

Dependencies: 2, 10.

### 18. Associative negative first structures need not be realizable

Status: proved/agent

Statement: Over ℚ there exists an algebraic, Hom-finite,
idempotent-complete Frobenius extriangulated category C with two
indecomposables X,Q and projective-injectives add Q, carrying a
negative first extension structure N with N(Q,Q)=0 whose connecting
maps are linear and natural in extensions and whose two mixed
associativity identities hold, but which admits no natural map into
the negative morphism bifunctor of any triangulated realization of C
preserving its actions and connecting maps. Although C, E, and N admit
associative integer shifts preserving those degrees, no triangulated
completion can preserve all three with their specified pairings.
This does not obstruct realization of C with a different N.
Moreover C carries two such associative negative first structures
with no common target among negative first structures under natural
maps preserving both connecting families. In particular that category
of negative first structures has no weak terminal object.

Evidence:

- [Negative structures and rotated lifting, Sections 1–6](notes/2026-09-16-023432-negative-structures-fail-rotated-lifting.md).
- [Normalization and common targets, Sections 1–4](notes/2026-09-16-025104-negative-normalization-and-common-targets.md).

Dependencies: 2, 10.

### 19. Projectives determine restrictions with enough projectives

Status: proved/agent

Statement: Let (C,Σ,Δ) be a Puppe pretriangulated category, with
E(Z,A)=C(Z,ΣA) and its specified realization s. If F⊆E makes
(C,F,s|F) extriangulated with enough projectives P, then F(Z,A)
consists exactly of the δ∈E(Z,A) annihilating every map P→Z
from an object P∈P. Consequently a fixed pretriangulation on a
Hom-finite, idempotent-complete k-linear category with n indecomposable
isomorphism classes has at most 2^n extriangulated restrictions.
No octahedral axiom for Δ is required.

Evidence:

- [Type-A₅ restriction reduction, Section 1](notes/2026-09-16-030547-preprojective-a5-restriction-reduction.md).

Dependencies: 7.

### 20. Restricted Heller comparisons must lift exactly

Status: proved/agent

Statement: Let Λ be a finite-dimensional self-injective algebra, and
let Δ₀,Δ₁ be Puppe pretriangulations on proj Λ with the same
suspension Σ extending to an exact autoequivalence of mod Λ.
Assume Δ₀ is triangulated. Let S be a Serre subcategory of mod Λ.
If the restriction of Δ₁ to extensions with contravariant defect in S
is extriangulated, then every short exact sequence e in S admits an
endomorphism of Σ⁻¹e whose stable components are h_1,N h_0,N⁻¹.
Here h_i,N:Ω³N→Σ⁻¹N is the stable Heller connecting isomorphism
for Δ_i, and stability is modulo Λ-projectives.

Evidence:

- [Type-A₅ restrictions excluded, Section 1](notes/2026-09-16-032657-preprojective-a5-restrictions-excluded.md).

Dependencies: none.

### 21. Intrinsic partial shifts and canonical realizable cores

Status: proved/agent

Statement: For every essentially small extriangulated category C, the
zero-middle conflations define an extriangulated equivalence S:D→R,
where D={A:A→0 is an inflation} and R={B:0→B is a deflation};
both are full extension-closed subcategories. The objects admitting
arbitrarily many consecutive successors form a canonical right
triangulated subcategory C_+ whose stabilization fully realizes its
induced structure and embeds fully into every realization of C.
Objects admitting successors and predecessors in all degrees form the
largest full triangulated subcategory with the induced structure.
If C is Hom-finite, idempotent-complete and k-linear with n
indecomposable classes, n consecutive successors or n consecutive
predecessors already detect this two-sided core. In every triangulated
realization, its negative first morphism bifunctor satisfies naturally
N(A,Y)≅C(SA,Y) for A∈D and N(X,B)≅C(X,S⁻¹B) for B∈R.

Evidence:

- [Internal shifts and the triangulated core](notes/2026-09-16-034231-internal-shifts-and-triangulated-core.md).

Dependencies: none.

### 22. Second-extension faithfulness

Status: proved/agent

Statement: An extriangulated functor between essentially small
extriangulated categories that induces isomorphisms on all first
extension groups induces injections on all second extension groups.
Every realization C→T therefore gives canonical injections
E_C²(C,A)→T(FC,FA[2]). If a full E-preserving enlargement adjoins
a zero-middle successor SA for A, it necessarily gives an injection
E_C²(X,A)→E_C'(X,SA). Faithfulness of the degree-three comparison
is not automatic, even for an abelian C realized in an algebraic T.

Evidence:

- [Successor cones and second extensions, Sections 2–3](notes/2026-09-16-040004-successor-cones-and-second-extensions.md#2-second-extensions-cannot-be-killed-by-an-e-isomorphism).

Dependencies: none.

### 23. Intrinsic cone profiles and compatible pairings

Status: proved/agent

Statement: Let C be essentially small, Hom-finite and k-linear. For
each f:A→B, its specified extriangulated structure determines an
extension class of ker E(-,f) by coker C(-,f). Every full E-preserving
extriangulated enlargement in which f is an inflation realizes this
class as the restricted Hom functor of its cone. The classes are
compatible with commutative squares by pushout and pullback. No
Ext-finiteness or enough-projective/injective hypothesis is needed.
Without Hom-finiteness, the same individual class and comparison exist
whenever some inflation A→I kills ker E(-,f); enough injective objects
give an explicit cokernel presentation. Dual statements hold as well.
For Hom-finite C the profiles are half-exact and admit a natural
E-valued composition pairing satisfying both triangle boundary identities,
using the signed covariant profile, with no Ext-finiteness assumption. Such pairings also exist with enough
projective and injective objects, without Hom- or Ext-finiteness.
These assertions do not construct an extriangulated enlargement.

Evidence:

- [Intrinsic cone Hom profiles](notes/2026-09-16-041307-intrinsic-cone-hom-profiles.md).
- [Compatible paired profiles and the completion limitation](notes/2026-09-16-042528-paired-cone-profiles.md).
- [Half-exactness and pairings without Ext-finiteness](notes/2026-11-21-084948-hom-finite-cone-pairings.md).

Dependencies: none.

### 24. First-cone visible image and square-zero kernel

Status: proved/agent

Statement: Suppose C is realized in an arbitrary triangulated category T,
and let D=C*C[1] be the full subcategory of cones of maps in C.
The kernel I of the paired restricted-Hom functor
Z↦(T(C,Z),T(Z,C[1]),composition) is square-zero. Its image category B
gives an additive square-zero extension D→B, with I a bimodule over
(B/[C])ᵒᵖ×(B/[C[1]]). Here brackets denote factorization ideals.
The image need not be full in the paired-functor category, even if
I=0. If n kills every old identity, then nD(U,V)⊆I(U,V) and
nI(U,V)=0, hence n²D(U,V)=0. This exponent bound is attained
for prime n in an algebraic realization of split exact F_n-linear
input; the square-zero extension need not split as abelian groups.

Evidence:

- [First-cone image, kernel, and integral dg example](notes/2026-09-16-044013-first-cone-square-zero-kernel.md).

Dependencies: none.

### 25. Intrinsic cone cross-composites and nonfullness

Status: proved/agent

Statement: For maps f:A→B and f':A'→B' in an extriangulated C,
put K={η∈E(B,A'):f*η=f'_*η=0} and
Q=C(A,B')/(f'C(A,A')+C(B,B')f). Realizing η by A' --i→M --p→B
and choosing u:A→M, v:M→B' with pu=f and vi=f' defines
an intrinsic additive map θ:K→Q, η↦[vu]. In every realization,
for triangles A→B --g→Z→A[1] and A'→B'→Z' --h'→A'[1]
extending f and f', the image of t↦h'tg from T(Z,Z') to E(B,A')
is exactly ker θ. If A is E-injective and B' is E-projective,
the cokernel of the paired restricted-Hom map on T(Z,Z') is
canonically (f'C(A,A')∩C(B,B')f)/f'C(B,A')f.
If E=0, the whole visible image of the first cone layer is
intrinsically Arr(C)/N, where N is the ideal of
commutative squares inducing zero maps on both cokernel functors
coker C(-,f) and coker C(f,-). This assertion determines the
visible image, not the invisible extension or a general realization.

Evidence:

- [Intrinsic cross-composites, Sections 1–5](notes/2026-09-16-045109-intrinsic-cone-cross-composites.md).

Dependencies: none.

### 26. Intrinsic visible-image splitting obstructions

Status: proved/agent

Statement: For an essentially small extriangulated C, let P be the
paired-profile category of old conflations W→I⊕P₀→D with I
injective and P₀ projective. With χ,R,O as defined in the evidence,
Z=ker χ is an ideal, and each intrinsic sequence
0→O(U,V)→P(U,V)/R(U,V)→ker θ_{a_U,b_V}→0 must split
in every realization. The two-sided normalizer N of R gives a
full identity-on-objects functor N/R→P/Z of additive categories,
with square-zero kernel J=(N∩Z)/R. Every realization supplies
an additive functor section. For field-linear C the individual
sequences split, but the normalized degree-two composition class of
N/R→P/Z over the prime field must also vanish. Its vanishing is
equivalent to a prime-field-linear functor section, not to realization;
further prescribed-map conditions and the invisible extension remain.

Evidence:

- [Intrinsic splitting obstruction](notes/2026-09-16-053350-visible-splitting-obstruction.md).
- [Normalizer category and composition cocycle](notes/2026-09-16-054317-visible-composition-obstruction.md).

Dependencies: Claim 25.

### 27. Finite character and directed-union realization

Status: proved/agent

Statement: Let C be essentially small extriangulated with all Hom
and E groups finite as sets. Then C is realizable if and only if
every finite set S of old objects admits a functor to a triangulated
category, additive and fully faithful on C|S, together with natural
isomorphisms E(Y,X)≅T(FY,FX[1]) for X,Y∈S carrying every
labelled conflation with all three objects in S to a distinguished
triangle. The partial targets need not be compatible. Consequently
a directed union of full extension-closed realizable subcategories
is realizable under these finiteness hypotheses. No finite-object
witness bound or existence theorem for all partial realizations is
asserted; finite dimension over an infinite field is insufficient
for the stated hypothesis.

Evidence:

- [Finite character of realization](notes/2026-09-16-055600-finite-character-of-realization.md).

Dependencies: none.

### 28. Mixed-characteristic nontopological extriangulated categories

Status: proved/agent

Statement: For every prime p, the specified Z-linear category C_p
and extension realization in the evidence form a reduced 0-Auslander
extriangulated category with exactly three indecomposable objects P,M,I.
Its projectives are add P, its injectives are add I, Hom(I,P)=0,
End(P)=End(I)=F_p[ε]/(ε²), and End(M)=Z/p². It admits no realization
in the homotopy category of any stable ∞-category. In particular it
is nontopological and nonalgebraic as an extriangulated category.
Claim 29 gives triangulated realizations.

Evidence:

- [Construction and extension bimodule](notes/2026-09-16-062447-mixed-characteristic-presentation-candidate.md).
- [Full octahedral proof and nonalgebraicity](notes/2026-09-16-070053-mixed-characteristic-octahedral-proof.md).
- [Stable-enhancement obstruction](notes/2026-09-16-071403-mixed-characteristic-topological-obstruction.md).

Dependencies: none.

### 29. Triangulated realizations without stable enhancements and with a tilting object

Status: proved/agent

Statement: For every prime p the category C_p of Claim 28 embeds fully
and extension-closedly, preserving its specified E and conflations, into
a small idempotent-complete triangulated category with finite Hom groups.
In Kᵇ(proj R) for R = 𝔽_p[ε]/ε² one may replace the endomorphism rings
of all shifted intervals of any selected lengths ≥2 by ℤ/p² as in the
construction. The resulting categories satisfy (TR4), are pairwise
triangle inequivalent, have a tilting object with endomorphism ring R,
and admit no stable enhancement for nonempty selections. Every selection
containing 2 gives such a realization of C_p.

Evidence:

- [Puppe hull and the specified subcategory](notes/2026-09-16-073424-mixed-characteristic-pretriangulated-hull.md).
- [Simultaneous bases for octahedra, lifting and tilting](notes/2026-12-31-210344-simultaneous-bases-for-octahedra-and-mixed-characteristic-realization.md).

Dependencies: 28.

### 30. Idempotent-complete and Krull–Schmidt counterexamples

Status: proved/agent

Statement: For every field k the polynomial example is essentially small, k-linear and idempotent complete, with Hom groups finitely generated over k[t]. A Krull–Schmidt example exists with Hom groups finitely generated over the ring of algebraic power series in one variable over k. Both have vanishing second Yoneda extensions and finite conflation filtrations with exactly three simple isoclasses and unique multiplicities. Neither admits a fully faithful extriangulated functor into any triangulated category.

Evidence:

- [Construction and nonembedding proof](notes/2026-11-21-083134-polynomial-module-nonembedding.md).
- [Sequence modules and the Krull–Schmidt example](notes/2026-11-21-095718-polynomial-example-and-krull-schmidt-variant.md).

Dependencies: 37.

### 31. A fixed-universe obstruction for large abelian categories

Status: proved/agent

Statement: In a fixed universe there is a locally small abelian length category with finite Hom and Ext¹ groups whose ordinary exact structure admits no full extension-closed realization in a triangulated category locally small in that universe.

Evidence:

- [Degree-two obstruction](notes/2026-11-21-083249-large-abelian-degree-two-obstruction.md).

Dependencies: none.

### 32. Split square-zero extensions and failure of nonsplit lifting

Status: proved/agent for the split theorem. The unrestricted nonsplit assertion is refuted.

Statement: Over a field k, a split k-linear square-zero extension of an
essentially small k-algebraic extriangulated category by a pointwise
finite-dimensional separately right-exact bimodule is k-algebraic for
the section-induced conflations and unchanged extensions. For an
unchanged-extension extriangulated quotient onto an exact base,
separate right exactness is automatic. Even over such a base a nonsplit
extension can have no triangulated realization, as in Claim 42.

Evidence:

- [Split square-zero bimodule construction and triangulated realization](notes/2026-11-21-084736-split-square-zero-realization.md).
- [Exact base, counterexample and correction of the negative cohomology step](notes/2026-12-31-211018-correction-to-the-nonsplit-square-zero-lifting-claim.md).

Dependencies: 2, 42.

### 33. Algebraicity from a full embedding or from algebraic stages

Status: proved/agent

Statement: An essentially small extriangulated category is algebraic if it has a fully faithful extriangulated functor into an algebraic triangulated category, even without surjectivity on degree one. A directed union of algebraic stages with injective Hom and extension transitions is algebraic whenever its Hom sets are finite. Its extension spaces may grow without bound.

Evidence:

- [Exact structure on a Frobenius cover and the ultraproduct application](notes/2026-11-21-084907-algebraic-stages-finite-hom.md).

Dependencies: 2.

### 34. Algebraic realization from kernels of deflations and cokernels of inflations

Status: proved/agent

Statement: An essentially small Krull–Schmidt extriangulated category is algebraic if every deflation has a categorical kernel and every inflation has a categorical cokernel. This includes Hom-finite k-linear preabelian categories over any field. When C is Hom-finite and k-linear with an additive generator, the two hypotheses are equivalent to projective dimension at most two for the simple contravariant and covariant defects on their respective sides. In particular every extriangulated structure on proj Γ is algebraic for a finite-dimensional algebra Γ of global dimension at most two.

Evidence:

- [Partial suspension, exact cover, and finite-type criterion](notes/2026-11-21-091408-kernels-cokernels-exact-cover.md).

Dependencies: 2, 7, 21.

### 35. Algebraic realization for categories with radical square zero and split residues

Status: proved/agent

Statement: Over any field k, every k-linear extriangulated structure on an essentially small Hom-finite Krull–Schmidt category with square-zero radical and residue division ring k at every indecomposable has a k-algebraic realization. Arbitrarily many indecomposable classes and neighbors, loops, and parallel arrows are allowed. The residue condition holds automatically over an algebraically closed field.

Evidence:

- [Conflation shapes and realization by derived orbit categories and square-zero extensions](notes/2026-11-21-092329-radical-square-zero-quiver-realization.md).

Dependencies: 7, 21, 32, 33.

### 36. A full cohomological embedding for arbitrary Hom-finite input

Status: proved/agent

Statement: Every essentially small Hom-finite k-linear extriangulated category C admits a fully faithful additive functor J into a k-linear abelian category with an exact autoequivalence S. For every r≥0, natural product-preserving isomorphisms identify intrinsic Eʳ(Y,X) with Hom(JY,SʳJX), with E⁰=Hom. Every specified conflation and its connecting map give a bi-infinite exact sequence under S. Separately, a faithful extriangulated functor into a split triangulated category detects all positive Yoneda extensions.

Evidence:

- [Construction, fullness, and the cone obstruction for strict lifts](notes/2026-11-21-093924-hom-finite-cohomological-embedding.md).

Dependencies: none.

### 37. A coefficient criterion for the matrix categories

Status: proved/agent

Statement: Let R be a commutative PID, G ⊆ Rᴵ a submodule of a product, and C(G) the matrix category with the additional object X and finite-piece contractions. C(G) embeds fully faithfully and extriangulatedly in a triangulated category exactly when the evaluation embedding G → Gᵛᵛ has torsion-free cokernel. Equivalently, every finite subset of G lies in a finite free summand. In that case C(G) has a full extension-closed algebraic realization. This holds for every G and I exactly when R is a field or a complete discrete valuation ring.

Evidence:

- [Construction, equivalences, and categorical structure](notes/2026-11-21-095618-coefficient-dual-realization-criterion.md).
- [Classification of coefficient rings](notes/2026-11-21-095718-polynomial-example-and-krull-schmidt-variant.md#which-principal-ideal-domains-give-realizations-for-all-g).

Dependencies: none.

### 38. Star-quiver counterexamples with finite-dimensional extension spaces

Status: proved/agent

Statement: Over every field k there is an essentially small k-linear hereditary Krull–Schmidt extriangulated category with enough injectives, finite-dimensional first extensions and indecomposable endomorphism algebras, and at most countable-dimensional Hom spaces, admitting no fully faithful extriangulated functor to any triangulated category. Every countable family of its objects lies in a full extension-closed algebraically realizable subcategory. For the star-quiver construction from functions agreeing modulo finite support on pairwise overlaps, such a functor exists exactly when a single function agrees with every prescription modulo finite support. In that case the construction has a full extension-closed algebraic realization.

Evidence:

- [Construction, realization criterion, and examples](notes/2026-11-21-105538-star-quiver-uniformization-counterexamples.md).

Dependencies: none.

### 39. An inverse-limit criterion for interval categories

Status: proved/agent

Statement: For a surjective inverse system D of vector spaces over a field k indexed by a nonempty ordinal, the interval category C(D) admits a fully faithful extriangulated functor to a triangulated category exactly when every projection of lim D onto a stage is surjective. In this case it has a full extension-closed algebraic realization. Over every field the construction gives an essentially small hereditary Krull–Schmidt counterexample with enough injectives, ℵ₁ indecomposable classes all with endomorphism ring k, first extensions of dimension at most one between indecomposables, and at most countable-dimensional Hom spaces. Every countable family of objects lies in a full extension-closed algebraically realizable subcategory.

Evidence:

- [Interval construction, realization criterion, and size bounds](notes/2026-11-21-112448-inverse-systems-and-interval-counterexamples.md).

Dependencies: none.

### 40. Finite-type extension determination and obstruction to exotic Frobenius covers

Status: proved/agent

Statement: Let k be a field and Λ a finite-dimensional basic k-algebra. For any k-linear extriangulated structure (proj Λ,E,s) with E-projective idempotent e_P and quotient Λ̄=Λ/Λe_PΛ, every contravariant defect D∈mod Λ̄ has no nonzero Λ-projective summands and satisfies Ext¹_Λ(D,Λ)=0 and Hom_Λ(D,E)≅Tr(Ω¹_Λ D) as left Λ-modules; when (proj Λ,E,s) has enough E-projectives, E≅Tr(Ω¹_Λ Λ̄) as a left Λ-module (with right Λ̄-action determined up to maps factoring through Λᵒᵖ-projectives, hence as a Λ-bimodule if pdim_Λ Λ̄≤2). Separately, if k is perfect and Λ is basic, connected, non-separable and self-injective, then any triangulated structure (proj Λ,(-)_\tau,Δ) admitting a Hom-finite k-linear Frobenius extriangulated cover C with basic projective-injective generator Q, End_C(Q)/rad End_C(Q)≅k^r, and reduced functor (C/[rad End_C(Q)])(Q,-) faithful on proj Λ satisfies Ω³_{Λ^e}(Λ)≅Λ_\tau in mod(Λ^e) and is therefore algebraic. In particular, Díaz Cabrera–Muro's exotic triangulated category (proj P(L₂),Δ_σ) admits no such Frobenius cover, and every proper closed sub-bifunctor of (proj P(L₂),Δ_σ) is algebraic.

Evidence:

- [Extension determination and exotic Frobenius cover obstruction, Sections 1–2](notes/2026-11-22-004732-exotic-frobenius-obstructions-and-finite-type-structure.md).
- [Radical quotient reduction and sub-bifunctor classification, Sections 2–3](notes/2026-11-22-063139-square-zero-surjectivity-and-exotic-cover-frontier.md).

Dependencies: 2.

### 41. Automatic right-surjectivity of square-zero extriangulated kernels

Status: proved/agent

Statement: Let π:C→B be a full, identity-on-objects extriangulated quotient inducing natural isomorphisms on E whose kernel ideal M satisfies M∘M=0. Then for every conflation X→Y→Z of B and every object W, both M(W,Y)→M(W,Z) and M(Y,W)→M(X,W) are surjective. Consequently, no triangulated category admits a nonzero square-zero extriangulated extension with unchanged E, and if π admits an extriangulated section then M is automatically right exact on conflations of B in each variable.

Evidence:

- [Automatic right-surjectivity and corollaries, Section 1](notes/2026-11-22-063139-square-zero-surjectivity-and-exotic-cover-frontier.md).

Dependencies: none.

### 42. A Hom-finite four-object counterexample

Status: refuted by a proved/agent construction

Statement: For every prime p let k = 𝔽_p(xᵖ,yᵖ). There is a small
idempotent-complete k-linear extriangulated category with finite-dimensional
Hom and extension spaces, four indecomposables up to isomorphism, enough
projectives and injectives, and all projective and injective dimensions at
most one, such that no fully faithful additive functor to any triangulated
category takes its elementary nonsplit conflation to a triangle. This
refutes the unrestricted Hom-finite field-linear realization assertion.

Evidence: [The multiplication table, axiom checks and commutator contradiction](notes/2026-12-31-210811-a-hom-finite-extriangulated-category-with-no-triangulated-embedding.md).
The equivalent form of (ET4) used there is Kong–Lin–Wang, arXiv:2112.06445v1,
Theorem labelled thm3, (a) ⇔ (c).

Dependencies: none.
