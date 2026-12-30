# Durable claims: ARS book problems

### 1. A finite decision procedure for uniserial extensions

Status: proved/agent

Statement: Let `Lambda` be an Artin algebra over a commutative Artin ring
`R`, put `J=rad Lambda`, and let `U,V` be nonzero finitely generated
uniserial left modules. Set `c=ell_Lambda(V)` and choose any finite
projective presentation `0->K->P->V->0`. There is an extension
`0->U->E->V->0` with `E` uniserial if and only if the `R`-linear map
`Hom_Lambda(K,U)->Hom_Lambda(J^cP,U/JU)` given by restriction and top
projection is nonzero. It suffices to test a finite `R`-generating set of
`Hom_Lambda(K,U)`; any generator with nonzero restriction constructs
`E=P/ker f`. The corresponding map on `Ext^1_Lambda(V,U)` has kernel
exactly the classes with nonuniserial middle term. This solves ARS `P3`
by finite module calculations, and by linear algebra over an effective
field for finite-dimensional algebras, without field restrictions.

Evidence:
- [Proof and decision algorithm](notes/2026-09-05-230806-uniserial-extension-decision.md)
- [Finite QPA verification](../../results/auslander-reiten-smalo-book-problems/uniserial-extension-criterion.md)

Dependencies: none

### 2. Maximal-uniserial lengths

Status: proved/agent

Statement: For a nonzero Artin algebra of Loewy length L and radical J,
every maximal uniserial has length L exactly when for every indecomposable
projective P and indecomposable injective I there is no map f from P to I
with image Y of length r < L, r ≥ 1, J^{r−1}Y nonzero, JʳP contained in
J ker f and Jʳ(Y : J) = 0. Here (Y : J) consists of v in I with Jv ⊆ Y.

For a finite-dimensional algebra of Loewy length L over an algebraically closed field k, the following effective assertion also holds. From a finite
bound-quiver presentation of its basic algebra, one can construct finitely
many polynomial ideals such that every maximal uniserial left A-module
has composition length L if and only if all these ideals contain 1.
Maximal means neither a proper submodule nor a proper quotient of another
uniserial module. Gröbner ideal membership gives a terminating decision
algorithm when the presentation coefficients support exact field
arithmetic and equality. This answers ARS P4 for all finite-dimensional
algebras over algebraically closed fields, without a representation-type
restriction. The arbitrary-base characterization does not require elimination.

Evidence:
- [Artin criterion](notes/2026-12-23-114349-uniserial-type-and-maximal-length-over-artin-algebras.md)
- [Criterion, construction, and proof](notes/2026-09-06-062412-maximal-uniserial-length-criterion.md)
- [Symbolic examples and finite QPA verification](../../results/auslander-reiten-smalo-book-problems/maximal-uniserial-loci.md)

Dependencies: none

### 3. Finite indecomposable factor-module sets

Status: proved/agent

Statement: Over an Artin algebra every indecomposable has finitely many
isomorphism classes of indecomposable quotients if and only if each length
has finitely many indecomposables, equivalently every infinite block has
finite representation type. In a representation-infinite block with
infinite central residue field k, a single indecomposable has |k| distinct
indecomposable quotients of one composition vector, and dually for submodules.

Let k be an infinite field and A a finite-dimensional k-split
algebra, so A/rad A is a product of full matrix algebras over k. Then A
has finite representation type if and only if every indecomposable
finite-dimensional left A-module has finitely many isomorphism classes
of indecomposable factor modules. If A is representation-infinite,
there are nonzero indecomposable modules K,M and linearly independent
maps f,g: K -> M such that sf+tg is injective for every nonzero (s,t),
and its cokernels are indecomposable and pairwise nonisomorphic as
[s:t] ranges over P¹(k). This answers ARS P8 for all finite-dimensional
algebras over algebraically closed fields, and more generally in the
stated infinite split-field scope.

Evidence:
- [Artin theorem](notes/2026-12-23-113858-one-indecomposable-covers-a-family-over-an-artin-algebra.md)
- [Split pencil, source audit, and field boundary](notes/2026-09-06-074728-finite-indecomposable-factor-modules.md)
- [Publication-novelty assessment](notes/2026-09-06-075748-p8-publication-novelty-audit.md)

Dependencies: Claim 11, brauer-thrall-ii-simpler-proof:5, Bongartz, arXiv:1611.02017v5, source lines 54--66, 89--94,
and 754--769.

### 4. A finite criterion for almost-projective finiteness

Status: proved/agent

Statement: An Artin algebra has finitely many almost projectives in the ARS sense iff every infinite block passes the following test. Write V_is=Hom(X_s,JP_i)/rad for the indecomposable projectives P_i and the indecomposable summand types X_s of their radicals. Require min(l_is,r_is)≤1 for its left and right division-ring dimensions. For each nonzero cover/kernel multiplicity pair b,a with b_i≤l_is, a_s≤r_is on the active pairs, choose one admissible inclusion f:K→JP by independent coefficients. Require End(P)⊕End(K)→Hom(K,JP), (p,q)↦pf−fq, onto. In the finite case there is exactly one class per such pair in each infinite block. Failure gives a full residue-field family at one pair.

Over an algebraically closed field, finitely many explicit polynomial rank-locus dimension
tests decide whether A has finitely many almost-projective left module
isomorphism classes, in the ARS projective-cover/subsplit sense. This
is a terminating algorithm over effective coefficients, using finite
module calculations and algebraic elimination. More precisely, for
basic A write A=direct_sum_i P_i and JP_i=direct_sum_s X_s^{m_si} with
indecomposable types. The possible nonzero projective-cover/kernel
multiplicity vectors b,a are exactly those satisfying
a_s+b_i<=m_si+1 whenever a_s,b_i>0. If D=max m_si, every almost
projective C has dim C<=D dim A-1. Semisimple algebras have none.

Evidence:
- [Artin classification and split star criterion](notes/2026-12-23-115225-almost-projective-finiteness-over-artin-algebras.md)
- [Criterion, proof, examples, and literature assessment](notes/2026-09-06-082657-almost-projective-finiteness-criterion.md)
- [Symbolic orbit tests and finite QPA verification](../../results/auslander-reiten-smalo-book-problems/almost-projective-finiteness.md)

Dependencies: [Linear test for transitivity on lifts](#13-a-linear-test-for-transitivity-on-lifts)

### 5. Finite Galois restriction of indecomposables is isotypic

Status: proved/agent

Statement: Let A be a finite-dimensional k-algebra, L/k a finite Galois
extension of degree m, and B=L tensor_k A. Every finite-dimensional
indecomposable left B-module X restricts to Y^a for a unique indecomposable
A-module Y up to isomorphism and an integer 1<=a<=m. For each fixed Y,
at most m indecomposable B-isomorphism classes restrict to a positive
power of Y. The same statements hold for right modules.

Evidence:
- [Proof and finite verification](notes/2026-09-06-090317-composition-factors-and-galois-descent.md)

Dependencies: none

### 6. Bounded composition-factor fibers characterize finite type

Status: proved/agent

Statement: Let A be a finite-dimensional k-algebra with A/rad A separable
over k, in particular any finite-dimensional algebra over a perfect field.
Then A is representation-finite if and only if the numbers of
indecomposable finite-dimensional left module isomorphism classes with
any prescribed composition-factor vector have a uniform finite bound.
In particular, ARS C4 holds in this scope. If k is infinite and A is
representation-infinite, infinitely many composition lengths each admit
infinitely many indecomposables with one common composition-factor vector;
thus ARS C1 and Atlas FDA23-004 hold in that infinite-field scope.

Evidence:
- [Proof, field boundaries, and source assessment](notes/2026-09-06-090317-composition-factors-and-galois-descent.md)
- [Finite QPA verification](../../results/auslander-reiten-smalo-book-problems/composition-factor-descent.md)

Dependencies: 5; Bongartz, arXiv:1611.02017v5, source lines 21--22,
54--66 and 754--769.

### 7. Stable equivalences need not admit additive lifts

Status: proved/agent

Statement: For every prime p, the Artin algebras
`Lambda=F_p[t]/(t^3)` and `Gamma=Z/(p^3)` have equivalent stable
categories of finitely generated modules, linearly over the common
Artin base `R=Z/(p^3)`. No additive functor from mod Lambda to
mod Gamma which sends projectives to projectives induces a stable
equivalence. Also, for every field k of characteristic p and c∈k\k^p,
put L=k[a]/(a^p−c). The 3p-dimensional k-algebras L[t]/(t³) and
k[z]/((z^p−c)³) have k-linearly equivalent stable categories, but no
additive k-linear projective-preserving functor from the first module
category to the second induces a stable equivalence. Thus ARS P7(c)
fails both in general Artin scope and over a common imperfect field.

Evidence:
- [Stable-category calculation, obstruction, and source conventions](notes/2026-09-06-232613-stable-equivalence-without-additive-lift.md)
- [Direct 1978 source for the stable-equivalence ingredient](notes/2026-09-08-160410-finite-field-uniserial-symmetry-and-stable-lifts.md#checked-source-and-canonical-intake)
- [Common-field proof and all projective stabilizations](notes/2026-09-10-010917-inseparability-obstructs-common-field-stable-lifts.md)

Dependencies: none

### 8. Symmetry loss for finite-field local uniserial algebras occurs only in length two

Status: proved/agent

Statement: Fix a finite field k. Every nonsemisimple local uniserial
finite-dimensional k-algebra has a presentation A(σ,n)=K[x;σ]/(x^n),
where K/k is a finite field extension, n≥2, and xa=σ(a)x for
σ in Aut_k(K). It is self-injective and is symmetric exactly when
σ^(n−1)=id. For two algebras in this class, additive stable
equivalence preserves symmetry when their Loewy length is at least
three, and forces k-algebra isomorphism when it is at least four.
At length two, all twists with the same K have k-linearly equivalent
stable categories, while precisely the identity twist is symmetric.
Thus for every extension degree at least two, symmetry fails to be
an additive stable invariant in that length-two class. This is a
partial classification for ARS P11; both compared algebras must lie
in the stated local uniserial class.

Evidence:
- [Proof and checked Fuller–Haack–Hullinger source](notes/2026-09-08-160410-finite-field-uniserial-symmetry-and-stable-lifts.md)

Dependencies: none

### 9. Half-exact stable lifts over a common finite field need not admit exact lifts

Status: proved/agent

Statement: Let K/k be a finite extension of finite fields and let
A_σ=K[x;σ]/(x²), A_τ=K[x;τ]/(x²), with σ,τ in Aut_k(K).
The functor M↦soc M/(rad A_σ)M, regarded as a semisimple A_τ-module,
is k-linear, additive, half-exact, and projective-preserving, and
induces a stable equivalence. There exists an additive exact
projective-preserving functor inducing a stable equivalence between
these algebras if and only if σ=τ. Their stable categories are triangle
equivalent if and only if σ=τ. The two nonexistence assertions for
distinct twists hold even without requiring k-linearity. This gives
a half-exact versus exact distinction for ARS P7(b).

Evidence:
- [Explicit lift and syzygy obstruction](notes/2026-09-08-160410-finite-field-uniserial-symmetry-and-stable-lifts.md#half-exact-lifts-and-the-exact-lifting-obstruction)

Dependencies: 8

### 10. Composition-factor uniqueness forces finite type for every Artin algebra

Status: proved/literature

Statement: Let A be an Artin algebra over a commutative Artinian ring.
If any two indecomposable finitely generated left A-modules with the same
simple composition multiplicities are isomorphic, then A is
representation-finite. Thus ARS C4 holds in its full Artin-algebra scope.

Evidence:
- Chen–Chen–Wen–Xia, [arXiv:2610.38813v1](https://arxiv.org/abs/2610.38813v1), Theorem 1.1; `main_5_.tex`, lines 209–212 and 3053–3100.
- [Proof audit and repository comparison](notes/2026-10-31-072946-composition-factor-paper-audit.md); agent audit of the main proof and its dependencies, not owner-checked.

Dependencies: none within this catalog; external proof inputs are identified in the audit.

### 11. Ordinary Brauer–Thrall families are detected blockwise

Status: proved/agent

Statement: For an Artin algebra A, infinitely many pairwise nonisomorphic finite indecomposables occur at one ordinary composition length if and only if some representation-infinite block has infinite residue field in its center. In this case infinitely many ordinary lengths have this property. ARS C1 holds for connected infinite Artin algebras of infinite representation type. Its literal extension to arbitrary products with infinite underlying set is refuted.

Evidence: [Artin proof](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md) and [block criterion and product example](../fd-atlas-problem-resolution/notes/2026-12-04-085536-tang-endolength-brauer-thrall.md#canonical-implications).

Dependencies: brauer-thrall-ii-simpler-proof:12.

### 12. Finite uniserial type and ordered uniqueness

Status: proved/agent

Statement: An Artin algebra has finite uniserial type exactly when in
each infinite block the ordered list of simple radical layers determines
a uniserial up to isomorphism. In such a block with central residue
field k each step of appending a simple socle to a given uniserial has
zero, one or |k| possibilities. A finite recursion by division-ring
dimensions and radical actions decides which and lists the classes in
finite type. For any two nonzero uniserials of equal length, isomorphism
is detected by nonzero projection of some central module generator of
their Hom to the target top, without any residue-field hypothesis.

Evidence: [Proof, tests and comparison with Bongartz](notes/2026-12-23-114349-uniserial-type-and-maximal-length-over-artin-algebras.md)

Dependencies: none

### 13. A linear test for transitivity on lifts

Status: proved/agent

Statement: Over an Artinian local base with infinite residue field k, let a finite (B,C)-bimodule H project onto V over quotient k-algebras B₀,C₀ with nilpotent kernels. Suppose a nonempty invariant open set in V has division algebras of squares at all k-points. The units of B and C act transitively on its full preimage iff (p,q)↦ph−hq maps B⊕C onto H for any one admissible h. Otherwise there are |k| orbits.

Evidence: [Open sets, affine fibers and simple bimodule quotients](notes/2026-12-23-115225-a-linear-test-for-transitivity-on-lifts.md)

Dependencies: none

### 14. Endolengths in infinitely many components

Status: proved/agent

Statement: If A is a representation-infinite Artin algebra, some h has the following property. For each n≥1 some length in [n,hn] over the full endomorphism ring occurs among indecomposables in infinitely many distinct ordinary Auslander–Reiten components. Over a local Artinian base with separably closed residue field infinitely many sequences with common composition vectors nd, n≥1, have mutually disjoint sets of components. This proves ARS C3 and C2, Atlas 14.29 and 14.28, and AUS-049.

Evidence: [The component argument and its predecessors](notes/2026-12-23-121533-endolengths-in-infinitely-many-ar-components.md)

Dependencies: [Artin first family and transverse pencil](../brauer-thrall-ii-simpler-proof/CLAIMS.md), Claims 5 and 12. The ordinary component conclusion is also claimed in [Tang v2](https://hexagonmath.org/2612.00281v2).

### 15. Additive lifts of stable diagrams

Status: proved/agent

Statement: For a given R-linear stable equivalence of Artin algebras the additive lifting obstruction in P7(a), after choosing representations of the source module category over the target projective residue division rings, consists of at most twice the target Loewy length successive linear obstruction classes. A successful sequence is necessary and sufficient. Over a field every stable diagram from the module category of a representation-finite algebra with separable indecomposable residue division rings lifts additively. In particular P7(c) always has a positive answer for such sources given the stable equivalence, including representation-finite sources over perfect fields.

Evidence: [The obstruction classes and a two-cokernel construction](notes/2026-12-23-124101-lifting-stable-diagrams-by-projective-additions.md)

Dependencies: none

### 16. Finite presentations for the four lifting conditions

Status: proved/agent

Statement: For Artin algebras Λ and Γ over R every R-linear half-exact functor mod Λ→mod Γ is given by Hom(U,−)/Hom(P,−)b for a single map b:U→P to a projective, with a Γ-action in a specified finite endomorphism ring. Right exactness allows U projective, left exactness allows P=0 and exactness allows both, each with converse. A given stable equivalence in P7(b) is induced in the corresponding case exactly when such data send Λ to a projective and pass the stable linear comparison tests on all finite connected lists.

Evidence: [Generation, relation and comparison proofs](notes/2026-12-23-124101-four-exactness-conditions-for-lifting-a-stable-equivalence.md)

Dependencies: none

### 17. Symmetry from the comparison on the socle quotient

Status: proved/agent

Statement: For a basic selfinjective Artin block A of Loewy length at least three put B=A/soc A, J=rad A. Symmetry is equivalent to a transpose-fixed tensor in the kernel of Hom_B(DB,B)→Hom_st(DB,B) surjecting onto rad B and passing the extension test on (J²∩[A,A])/[J,J]. Over a field with separable residue it suffices that one transpose-fixed element project nontrivially modulo J². Together with the small-block tests this gives a criterion in P11 using a single comparison kernel on each longer block.

Evidence: [Comparison kernel and residual trace](notes/2026-12-23-125203-symmetry-from-one-kernel-over-the-socle-quotient.md)

Dependencies: none

### 18. The Nakayama automorphism of a stable partner of a symmetric algebra

Status: proved/agent

Statement: Let A be basic selfinjective additively k-linearly stably equivalent to a symmetric algebra with both semisimple quotients separable over k. On every block of Loewy length at least three some Nakayama representative acts trivially on the entire radical grading. Such a block is symmetric if it is isomorphic to that grading, if the Nakayama class has finite order invertible in k, or if k is perfect and the class has a semisimple representative. In particular every length-three block is symmetric. In general the remaining obstruction is a linear correction in the radical.

Evidence: [The two transported pairings and the consequences](notes/2026-12-23-125203-the-first-radical-layer-of-the-nakayama-automorphism.md)

Dependencies: Claim 17, [stable-simple-rank:38](../stable-simple-rank/CLAIMS.md#38-realization-of-simple-minded-systems-by-stable-equivalences-of-morita-type), and the cone and syzygy transport used there.
