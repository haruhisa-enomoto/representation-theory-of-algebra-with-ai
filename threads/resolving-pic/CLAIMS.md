# Durable claims: Resolving projective–injective counting

### 1. Contravariant and functorial finiteness coincide for resolving categories

Status: proved/literature

Statement: A full additive summand-closed contravariantly finite resolving
subcategory of finite modules over an Artin algebra is functorially finite.

Evidence: [Krause–Solberg source match](../homological-counterexample-structure/notes/2026-10-08-193856-resolving-approximations-and-injectives.md#contravariant-versus-functorial-finiteness).

Dependencies: none.

### 2. Resolving approximations supply a finite relative injective cogenerator

Status: proved/agent

Statement: For an Artin algebra A and a full additive summand-closed
contravariantly finite resolving X in mod A, there is a finite T in X with
Inj(X) = add T, and every X in X admits 0 → X → T_X → X' → 0 with
T_X in add T and X' in X, for the inherited exact structure.

Evidence: [Finite cogenerator construction](../homological-counterexample-structure/notes/2026-10-08-193856-resolving-approximations-and-injectives.md#finite-injective-cogenerators).

Dependencies: none.

### 3. Good Wakamatsu modules are exactly finite complete hereditary cores

Status: proved/agent

Statement: For an Artin algebra A and a finite left A-module T, T is good
Wakamatsu tilting in the sense of Wei and Chen–Wei if and only if some
complete hereditary cotorsion pair in mod A has core add T. Completeness
is in finite modules, with B = End_A(T)^op on the other bimodule side.

Evidence: [Core/good equivalence](notes/2026-10-08-195746-good-wakamatsu-equivalences.md#from-a-complete-cotorsion-pair-to-a-good-module).

Dependencies: none.

### 4. Equivalent resolving, dualizing exact and good Wakamatsu counting conjectures

Status: proved/agent

Statement: For each Artin algebra A, projective–injective counting for all
contravariantly finite resolving subcategories of mod A is equivalent to
|T|_A = s(A) for every good Wakamatsu tilting T, and to that equality for
the cores add T of all complete hereditary cotorsion pairs in mod A.
Universally over Artin algebras, or finite-dimensional algebras over a fixed
field, each is also equivalent to either universal one-sided bound
|T|_A ≤ s(A) or |T|_A ≥ s(A) for good T. Here |T|_A counts nonisomorphic
indecomposable summands and s(A) counts simple modules.

Over a fixed field, the universal assertion is also equivalent to |P|=|I|
for every skeletally small Hom-finite idempotent-complete k-linear exact
category which is a dualizing k-variety with exact projective generator P
and injective cogenerator I, and to that equality for extension-closed,
summand-closed functorially finite subcategories of finite module categories
with inherited exact structure. In the subcategory formulation one may
count all indecomposable projective and injective isomorphism classes,
allowing infinite cardinals, or restrict to finite counts. Finiteness of
either count supplies both generators.

Equivalently, require E to have a finite exact projective generator,
enough injectives and weak kernels; a finite injective cogenerator then follows.

Over a fixed field it is further equivalent to s(A)=s(B) whenever a
covariantly finite coresolving U⊆mod A is exact-equivalent to a
contravariantly finite resolving V⊆mod B. It is also equivalent to the
same count for triangle equivalences of stable repetitive categories
restricting to such U≃V in the canonical module subcategories.

Evidence: [Equivalence theorem](notes/2026-10-08-195746-good-wakamatsu-equivalences.md#the-equivalence-theorem)
and [duality of bounds](notes/2026-10-08-195746-good-wakamatsu-equivalences.md#one-sided-bounds-and-endomorphism-algebras);
[exact-category equivalences](notes/2026-10-08-201702-dualizing-exact-equivalences.md#equivalent-exact-counting-formulations);
[relative generators and infinite counts](notes/2026-12-27-160559-when-relative-projectives-have-a-generator.md);
[exact and repetitive counting equivalents](notes/2026-10-08-205240-stable-counting-converse-boundary.md#an-exact-subcategory-formulation-equivalent-to-resolving-pic).

Dependencies: resolving-pic:2; resolving-pic:3; resolving-pic:8; resolving-pic:154.

### 5. A resolving counting defect yields a symmetric stable counting defect

Status: proved/agent

Statement: Over any fixed field k, failure of resolving projective–injective
counting for a finite-dimensional A yields B and a k-linear triangle
equivalence between the stable module categories of A ⋉ DA and B ⋉ DB,
with different numbers of simple modules. Both are symmetric and have no
projective simples. Consequently stable invariance of the number of
nonprojective simples over k implies resolving PIC over k.
Over an algebraically closed field, Koenig–Liu's simple-minded-system
cardinality assertion restricted to symmetric trivial extensions already
implies resolving PIC. When A and B are split basic, the Wakamatsu
equivalence itself is of graded Morita type for the standard gradings,
with the image of every degree-zero stalk represented in degrees 0 and 1.

Evidence: [Trivial-extension consequence](notes/2026-10-08-195746-good-wakamatsu-equivalences.md#consequence-for-stable-equivalence),
using Chen–Wei's Wakamatsu equivalence theorem;
[simple-minded-system implication](notes/2026-10-08-222339-related-classical-conjectures.md#simple-minded-systems-give-an-incoming-counting-implication) and
[graded bimodule lift](notes/2026-12-12-065537-exact-approximation-functors-and-morita-type.md).

Dependencies: resolving-pic:4, resolving-pic:56.

### 6. Resolving PIC bounds self-orthogonal modules admitting resolving approximations

Status: proved/agent

Statement: Assume resolving PIC for an Artin algebra A. If a finite
self-orthogonal left module U lies in a contravariantly finite resolving X
contained in ^perp U, then |U|≤s(A). In particular the bound holds when
either res U or ^perp U is contravariantly finite; res U is the smallest
resolving subcategory containing U, and the perpendicular uses all positive
Ext degrees.

Evidence: [Boundedness consequence](notes/2026-10-08-200944-outgoing-implications.md#boundedness-with-resolving-approximations).

Dependencies: resolving-pic:2.

### 7. Resolving PIC forces comparable projectives and injectives to coincide

Status: proved/agent

Statement: Assume resolving PIC for an Artin algebra A. A contravariantly
finite resolving X is Frobenius if Proj(X) and Inj(X) are comparable by
inclusion. If X is contained in ^perp A, its projective-injectives are
proj A and every object of X is Gorenstein-projective. Consequently
contravariant finiteness of ^perp A implies ^perp A=Gproj A.

Evidence: [Frobenius and weak Gorenstein consequences](notes/2026-10-08-200944-outgoing-implications.md#frobenius-categories-and-weak-gorensteinness).

Dependencies: resolving-pic:2.

### 8. Intrinsic characterizations of resolving approximation finiteness

Status: proved/agent

Statement: Let E be a skeletally small Hom-finite idempotent-complete
k-linear exact category with projective generator P, over a field k.
Its exact Morita embedding Hom_E(P,-) into mod End_E(P)^op has resolving
image. E is a dualizing k-variety if and only if that image is
contravariantly finite, equivalently functorially finite, equivalently there
exist G in E and r≥1 such that every object is a summand of an admissibly
filtered object with at most r factors in add G. For nonzero End(P), r can
be chosen as its Loewy length. Consequently contravariant and functorial
finiteness are invariant under exact equivalences of resolving subcategories.
They are also equivalent to E having enough injectives and weak kernels;
a finite exact injective cogenerator and weak cokernels then follow.
Assuming enough injectives, they are further equivalent to existence of a
right almost-split morphism at every indecomposable projective. When a
finite exact injective cogenerator is fixed, existence of a left almost-split
morphism at every indecomposable injective is another equivalent condition.
P and coherence alone do not suffice: finite Kronecker preprojectives have
a finite exact projective generator and actual kernels and cokernels, but are not dualizing
and have no nonzero relative injectives. Their resolving subcategory is
covariantly finite but not contravariantly finite.

Evidence: [Intrinsic approximation criterion](notes/2026-10-08-201702-dualizing-exact-equivalences.md#dualizingness-supplies-approximations);
[extension generation](notes/2026-10-08-202914-intrinsic-generation-and-symmetry.md#a-stronger-intrinsic-characterization);
[coherence criterion and general counterexample](notes/2026-10-08-210119-coherence-and-dualizingness.md);
[progenerator counterexample](notes/2026-10-08-211003-coherent-progenerator-kronecker.md);
[enough-injectives criterion](notes/2026-10-08-211549-enough-injectives-and-weak-kernels.md);
[boundary almost-split criterion](notes/2026-10-20-230055-ar-boundaries-and-symmetric-counting.md#boundary-morphisms-characterize-dualizingness).

Dependencies: resolving-pic:1; resolving-pic:2.

### 9. Dualizing dimension symmetry is equivalent to good Wakamatsu tilting

Status: proved/agent

Statement: Universally over finite-dimensional algebras over a fixed field k,
every good Wakamatsu tilting module of finite projective dimension is tilting
if and only if every skeletally small Hom-finite idempotent-complete dualizing
k-linear exact category E with exact projective generator P and injective
cogenerator I satisfies pd_E I<infinity iff id_E P<infinity. This conjecture
implies ordinary Gorenstein symmetry and counting |P|=|I| whenever either
of these two dimensions is finite. If both dimensions are finite, counting
holds unconditionally.

The same universal conjecture implies |T|=s(A) for every good Wakamatsu
T over any A with either regular injective dimension finite. Over an
Iwanaga–Gorenstein A it makes every good Wakamatsu module tilting, without
an initial finite-pd assumption on T.

Equivalently, every good Wakamatsu module T admitting a Hom_A(-,T)-exact
coresolution 0→A→T_0→...→T_n→0 with T_i in add T satisfies pd_A T≤n.
This is the goodness-restricted form of Cruz's quasi-generator conjecture.

Evidence: [Dimension-symmetry equivalence](notes/2026-10-08-202914-intrinsic-generation-and-symmetry.md#dimension-symmetry-is-good-wakamatsu-tilting);
[finite regular injective dimension](notes/2026-10-08-212724-counting-dimension-bridges.md#dimension-symmetry-and-finite-regular-injective-dimension);
[good quasi-generator equivalence](notes/2026-10-08-222339-related-classical-conjectures.md#good-quasi-generators-are-equivalent-to-dimension-symmetry).

Dependencies: resolving-pic:3; resolving-pic:8.

### 10. A common Frobenius consequence has two equivalent module forms

Status: proved/agent

Statement: In the exact-category setting of claim 9, each of universal
dualizing counting and dualizing dimension symmetry implies that comparable
Proj(E) and Inj(E) coincide. Universally over finite-dimensional k-algebras,
this Frobenius assertion is equivalent both to every good Wakamatsu tilting
generator being projective and to every good Wakamatsu tilting projective
module being a generator. The Frobenius assertion alone implies ARC for M
when ^perp(A⊕M) is contravariantly finite, and ^perp A=Gproj A whenever
^perp A is contravariantly finite. Perpendiculars use all positive Ext degrees.
The res M branch of restricted ARC is unconditional by claim 14.

Evidence: [Frobenius module equivalents](notes/2026-10-08-202914-intrinsic-generation-and-symmetry.md#the-common-frobenius-consequence-and-its-module-equivalents);
[restricted homological consequences](notes/2026-10-08-202914-intrinsic-generation-and-symmetry.md#consequences-already-follow-from-the-frobenius-assertion).

Dependencies: resolving-pic:3; resolving-pic:8.

### 11. Tilting completion reduces dimension symmetry to the Frobenius assertion

Status: proved/agent

Statement: Universally over finite-dimensional algebras over a fixed field,
the Frobenius assertion of claim 10 is equivalent to every good Wakamatsu
module admitting a classical tilting completion being tilting, and equivalent
to tilting for every good Wakamatsu module of pd≤1. Equivalently,
pd_E I≤1 iff id_E P≤1 in the exact-category setting of claim 9.
Full dimension symmetry is equivalent to the conjunction of the Frobenius
assertion and existence of classical tilting completions for all finite-pd
good modules. Under the Frobenius assertion, dimension symmetry is also
equivalent to finite covers, or covariant finiteness, of all their T^perp.
Here classical tilting completion can equivalently be replaced by
silting-complex completion in K^b(proj A).
For a fixed A, resolving PIC for A alone still makes every completable
good A-module tilting. A good proper summand T of a classical tilting S
yields a good projective nongenerator Hom_A(S,T) over End_A(S)^op.
The full implication from counting to dimension symmetry remains unproved.

Evidence: [Fixed-algebra counting bridge](notes/2026-10-08-212724-counting-dimension-bridges.md#counting-and-tilting-completion);
[Frobenius reduction and completion factorization](notes/2026-10-08-220048-tilting-completions-and-frobenius-reduction.md);
[silting formulation and original proof provenance](notes/2026-10-08-222339-related-classical-conjectures.md#the-missing-completion-assertion-has-a-silting-formulation).

Dependencies: resolving-pic:4; resolving-pic:9; resolving-pic:10; resolving-pic:13.

### 12. Dimension symmetry is equivalent to finiteness of the finite-pd subcategory

Status: proved/agent

Statement: Let E be a nonzero skeletally small Hom-finite idempotent-complete
k-linear exact category with exact projective generator P and injective
cogenerator I, where d=pd_E I<infinity.
Write E_fin for its finite-projective-dimension objects. The following are
equivalent: id_E P<infinity; findim(E)<infinity; E_fin is dualizing;
E_fin has weak kernels; its resolving Morita image is contravariantly
(equivalently functorially) finite; E_fin=res_E I; E_fin is finitely
generated as a resolving subcategory; E_fin equals the finite-injective-
dimension subcategory. If E is dualizing, these are also equivalent to
contravariant or functorial finiteness of E_fin inside E. Under these
conditions id_E P=findim(E)=gl.dim(E_fin)=d and |P|=|I|.
Always E_fin has the same projectives and injectives as E. If id_E P
is infinite, every I-coresolution of P has cosyzygies K_n satisfying
n≤pd_E K_n≤n+max(d−1,0) for n≥1.

Evidence: [Finite-pd subcategory theorem and obstruction](notes/2026-10-08-214618-finite-projective-dimension-subcategories.md).

Dependencies: resolving-pic:8.

### 13. A fixed core determines finite-resolution objects and permits tilting restriction

Status: proved/agent

Statement: Let C be resolving in finite left modules over an Artin algebra
A, with exact injective cogenerator T. Write hat(C) for finite ordinary
C-resolution dimension and use all positive Ext degrees in perpendiculars.
Then hat(C)∩^perp T=C. Dually, for coresolving V with exact projective
generator T, check(V)∩T^perp=V. Thus for two finite complete hereditary
pairs (C,V),(C',V') with the same core add T, C'∩hat(C)⊆C and
V'∩check(V)⊆V. Equal finite-resolution closures force identical pairs;
a strict enlargement of C preserving its core introduces infinite
C-resolution dimension. In particular C∩P^{<infinity}(A)
=^perp T∩P^{<infinity}(A), without approximation finiteness.

For a finite-dimensional k-algebra, if C comes from a finite complete
hereditary pair and S is classical tilting with Ext_A^{>0}(S,T)=0,
then C∩S^perp is dualizing exact with generators S,T. The module
U=Hom_A(S,T) is good Wakamatsu tilting over R=End_A(S)^op, with
pd_R U≤pd_A T≤pd_R U+pd_A S, allowing infinity, and
|U|_R−s(R)=|T|_A−s(A).

Evidence: [Finite-resolution rigidity](notes/2026-10-21-080457-same-core-finite-resolution-rigidity.md);
[finite-pd independence and tilting restriction](notes/2026-10-08-220048-tilting-completions-and-frobenius-reduction.md#finite-pd-objects-are-determined-by-the-injective-cogenerator);
[dimension bounds and defect preservation](notes/2026-10-08-221017-dimension-to-counting-boundary.md#classical-tilting-restriction-preserves-the-obstruction).

Dependencies: resolving-pic:3; resolving-pic:8.

### 14. Generalized ARC holds for approximation-finite resolving closures

Status: proved/agent

Statement: Let A be an Artin algebra, M a finite left module, and r>=0.
If res M is contravariantly finite and Ext_A^i(M,M⊕A)=0 for every i>r,
then pd_A M<=r. Thus ordinary ARC with res M contravariantly finite, and
Tachikawa I with res(DA) contravariantly finite, hold unconditionally.
Moreover, for any resolving C with finite extension-and-summand generator G
and M in C, pd_A M<n iff Ext_A^n(M,G)=0 for each n≥1;
a single degree suffices.

Evidence: [Ext detection and generalized ARC](notes/2026-10-11-161559-resolving-closure-ext-detection.md#generalized-arc-for-an-approximation-finite-resolving-closure);
[single-degree detection and core towers](notes/2026-10-21-035159-canonical-truncations-are-not-ghosts.md).

Dependencies: none.

### 15. Self-orthogonal generators have a canonical finite-coresolution obstruction

Status: proved/agent

Statement: For a finite self-orthogonal generator T over an Artin algebra A,
res T is exactly the finite add T-coresolution category, with projectives
add A and injectives add T. If M is a nonprojective summand of T, then
id_(res T)(Omega_A^n M)=n for every n>=1, and res T is not contravariantly
finite; over a field it is not dualizing and has no weak kernels. If T is
good and nonprojective, any complete hereditary pair with core add T has left member C with
res T equal to its finite-injective-dimension subcategory. Every finite
extension-and-summand generator G of C then satisfies Ext_A^i(T,G)!=0
for arbitrarily large i, despite Ext_A^{>0}(G,T)=0.

Evidence: [Canonical category and the remaining goodness gap](notes/2026-10-11-161559-resolving-closure-ext-detection.md#the-exact-category-attached-to-a-self-orthogonal-generator).

Dependencies: resolving-pic:8; resolving-pic:14.

### 16. Controlled tensor products recover the simple count from repetitive K0

Status: proved/agent

Statement: Let R be a commutative Artin ring, Q the oriented two-cycle,
and Λ_R=RQ/(paths of length two), an R-free Frobenius algebra of rank four.
For an Artin R-algebra A put L=Q[t,t^{-1}] and let G(A) be its rational
shift-equivariant stable repetitive Grothendieck module. Then
G(A⊗_RΛ_R)≅G(A)⊕L^{s(A)}. If T is good Wakamatsu over A and
T⊗_RΛ_R is good over A⊗_RΛ_R, then |T|_A=s(A). Thus goodness ascent
under this fixed extension would prove resolving PIC for all Artin algebras;
ascent is not established and no converse is asserted.
Equivalently the required ascent asks for a complete hereditary pair in
finite two-periodic A-complexes with core the contractible complexes
whose terms belong to add T.
For a resolving C⊆mod A, contravariant finiteness of its degreewise
two-periodic lift forces {[X]:X∈C} to generate G_0(A). For C=proj A
this requires the integral Cartan matrix to be unimodular.
For any finite R-free algebra extension, goodness after extension is
invariant under finite block exchanges 0→W→U'_0→K→0 in which the two
maps are respectively left and right add U'-approximations. Thus the
fixed Frobenius ascent holds on every such finite exchange component
containing a tilting or cotilting core.

Independently, let A be a nonzero split finite-dimensional k-algebra, put
L=Q[t,t^{-1}], and let G(A) be the rational stable Grothendieck L-module
of its repetitive algebra, with t acting by degree shift. For d>=1 set
h_d(A)=rank_L G(A^{tensor d})+dim_Q tors_L G(A^{tensor d}), where tensor
products are over k. Then lim_(d->infinity) h_d(A)^(1/d)=s(A). More
precisely, if n=s(A) and r is the rational Cartan rank, then
max(0,n^d-2r^d)<=h_d(A)<=n^d, and h_d(A)=n^d when r=n.
Consequently, if T is good Wakamatsu over A, B=End_A(T)^op is also split,
and T^{tensor d} is good over A^{tensor d} for an unbounded set of d,
then |T|_A=s(A). Goodness of these tensor powers is not established;
this is a sufficient condition, not a resolution of resolving PIC.

Evidence: [Fixed-extension reconstruction over Artin rings](notes/2026-10-20-232729-fixed-frobenius-extension-counting.md);
[integral obstruction to the degreewise lift](notes/2026-10-20-234252-degreewise-periodic-lift-obstruction.md);
[block exchange and scalar ascent](notes/2026-10-21-031616-block-exchange-preserves-scalar-ascent.md);
[tensor-power reconstruction and the goodness obstruction](notes/2026-10-11-171536-tensor-power-rank-and-approximation-obstruction.md).

Dependencies: proj-inj:6.

### 17. AR conflations force Frobenius structure in Nakayama-stable resolving categories

Status: proved/agent

Statement: Let A be a finite-dimensional self-injective algebra over any
field, with Nakayama equivalence ν, and C a full summand-closed resolving
subcategory satisfying ν(C)⊆C. If C has AR conflations in both directions,
then it is Frobenius with projective-injectives proj A. For symmetric A,
having AR conflations is equivalent to closure under ambient cosyzygies.
Consequently resolving PIC holds for symmetric A, and every good Wakamatsu
A-module is a projective generator. Intrinsically, an exact category with
AR conflations and a finite exact progenerator P is Frobenius if End(P)
is symmetric; the dual conclusion holds for symmetric End(I).

For any finite-dimensional self-injective A, resolving PIC for A is
equivalent to every t-structure on its stable module category with
contravariantly finite coaisle having zero heart. For the t-structure
associated to a contravariantly finite resolving C with injective core
add T, the heart H is a finite module category with s(H)=|T|−s(A).
If J is the stable image of T and Σ=ν[-1] is the Serre functor, then
H^0:add J→inj H is an equivalence and H^0(Σ⁻¹J) is a projective
generator. Any one-sided bounded t-structure there is trivial; no automatic
boundedness or Nakayama-stability is asserted. Some positive power ν^m
does preserve every such C and its whole t-structure, over any field.
Finite periodicity alone does not force finite hearts to vanish in
abstract Hom-finite triangulated categories, even for functorially
finite coaisles; the explicit dg example lacks strong generation.
For G the direct sum of the ambient simple A-modules and each simple L
of a nonzero such heart, [H^n(G):L] tends to infinity as |n| tends to
infinity. This growth assertion holds over every field.
For H≠0, canonical upper-truncation transitions and their composites
are not G-ghosts; lower transitions and their composites are not G-coghosts.
More generally, every exact triangulated functor from the stable module
category of a self-injective Artin algebra to a category admitting a bounded
t-structure is zero. Consequently a fully faithful bounded derived
realization of the above heart with either adjoint forces the heart to vanish.
For any self-injective Artin A and nonzero stable J with
Hom(J,J[n])=0 for n>0, thick(J) is neither contra- nor covariantly finite.
If J is the nonzero stable core of a finite complete pair, neither of
the pair's finite extension generators admits either thick(J)-approximation.
If ν fixes every rigid finite A-module up to isomorphism, every heart
with enough injectives or projectives is zero, and every contravariantly
finite resolving C is Frobenius with core proj A. Here rigid means
Ext_A^1(M,M)=0. This condition holds for a Frobenius algebra over any
field whose Nakayama automorphism belongs, after algebraic closure,
to the identity component of the algebraic automorphism group.

Evidence: [AR sequences starting at syzygies](notes/2026-10-20-230055-ar-boundaries-and-symmetric-counting.md#resolving-categories-over-symmetric-algebras);
[the missing right AR sequence in the unrestricted witness](notes/2026-10-20-230055-ar-boundaries-and-symmetric-counting.md#the-known-symmetric-witness-misses-a-specific-ar-sequence);
[coaisle formulation](notes/2026-10-20-232959-selfinjective-coaisles.md);
[finite heart and exact counting discrepancy](notes/2026-10-21-004417-finite-heart-and-counting-defect.md);
[all-degree multiplicity growth](notes/2026-10-21-013939-heart-growth-and-loewy-generation.md);
[canonical truncations and certificate towers are detected](notes/2026-10-21-035159-canonical-truncations-are-not-ghosts.md);
[bounded targets and realization obstructions](notes/2026-10-21-005957-bounded-targets-and-heart-realizations.md);
[dg augmentation and pointwise approximation obstructions](notes/2026-10-21-025129-core-dg-augmentation-and-approximation-obstructions.md);
[rigid hearts and connected Nakayama automorphisms](notes/2026-10-21-021058-rigid-hearts-and-connected-nakayama-automorphisms.md);
[finite automorphism orbits](notes/2026-10-21-022920-automorphism-orbits-of-complete-pairs.md);
[finite-orbit obstruction and the remaining strong-generation question](notes/2026-10-21-023154-finite-serre-orbits-and-strong-generation-obstruction.md);
[failure of the natural heart-corner reduction](notes/2026-10-21-005957-heart-corners-retain-projectives.md).

Dependencies: resolving-pic:1; resolving-pic:3; resolving-pic:8.

### 18. Finite exact generators and full AR theory do not imply dualizingness

Status: proved/agent

Statement: Over every field, let R=k[x,y]/(x²,y²), M=R/(x), and
C=add Filt{R,M}, with the inherited exact structure and finite filtrations
of arbitrary length. Then C is Hom-finite, Krull–Schmidt and Frobenius,
with P=I=R, and has AR conflations in both directions. It is not a
dualizing k-variety. It has neither a right almost-split morphism ending
at R nor a left almost-split morphism starting at R.

Evidence: [AR theory and the parity obstruction](notes/2026-10-20-230055-ar-boundaries-and-symmetric-counting.md#ar-conflations-do-not-force-dualizingness-even-with-p-and-i).

Dependencies: resolving-pic:8; resolving-pic:17.

### 19. AR boundaries control functor tails and split singularity groups

Status: proved/agent

Statement: Let E be a Hom-finite Krull–Schmidt dualizing exact R-variety
over a commutative Artin ring, with finite exact projective generator P
and injective cogenerator I. Put M=mod E and H_X=Hom_E(−,X).
For every finitely presented functor F, all terms from degree three in
its minimal projective resolution belong to add H_I, and all terms from
degree three in its minimal injective resolution belong to
add D Hom_E(P,−). For the simple functor at an indecomposable projective
Q, the projective-tail bound starts in degree two; dually the
injective-tail bound starts in degree two at an injective J.

The eventual tails induce fully faithful triangle functors
D_sg(M)→D_sg(End_E(I)^op) and
D_cosg(M)→D_cosg(mod End_E(P)^op), where D_sg and D_cosg are the
bounded derived quotients by bounded projective and injective complexes,
respectively. Put Γ=End_E(G)^op for basic G with add G=add(P⊕I).
The corresponding embeddings into D_sg(Γ) and D_cosg(Γ) admit exact
retractions which are Verdier localizations. Their kernels are
thick{Hom_E(G,X):X∈E}/K^b(proj Γ) and
thick{D Hom_E(X,G):X∈E}/K^b(inj Γ), respectively, with thick closures
taken in D^b(mod Γ). Consequently their K_0 groups are integral direct summands
of the projective and injective Cartan cokernels of Γ, respectively.
The whole D_sg(M) is strongly generated by the projective-boundary
simples in at most ℓ layers, where ℓ is the Loewy length of Γ;
dually the injective-boundary simples strongly generate D_cosg(M)
with the same bound. No idempotent completion is inserted. Neither
density of the embeddings, independence of the generators, nor
termination of the tails follows.
Let U_P={Q∈P\I:τ⁻¹Q∉I} and U_I={J∈I\P:τJ∉P}, identifying P,I
with their indecomposable classes. Evaluation at add(P⊕I) compares
regular Ext over its endomorphism algebra with functor-category Ext,
with higher correction modules supported only on U_P and U_I,
respectively. The count defect is |P|−|I|=|U_P|−|U_I|;
equality of these remaining finite counts is not established.
Ordinary deletion of common or matched boundary vertices need not preserve
the derived correction data: even in a hereditary finite-type module
category it can create higher Tor at a matched vertex and lose a nonzero
Ext group between unmatched vertices, with hereditary or semisimple
quotient algebras.

Evidence: [Universal tails and finite singularity categories](notes/2026-10-21-015526-universal-functor-tails-and-finite-singularity-corners.md);
[exact retractions, integral splittings and global boundary generation](notes/2026-10-21-023331-split-finite-corner-singularity-groups.md);
[localization kernels](notes/2026-10-21-025129-localization-kernels-and-one-sided-nakayama.md);
[regular Ext and unmatched AR boundaries](notes/2026-10-21-021314-finite-corner-regular-ext-and-ar-errors.md);
[derived corrections lost by ordinary boundary deletion](notes/2026-10-21-063112-unmatched-boundary-quotients-and-trace-corrections.md);
[degree-two boundary terms](notes/2026-10-20-230055-ar-boundaries-and-symmetric-counting.md#higher-terms-of-the-boundary-resolutions).

Dependencies: resolving-pic:3; resolving-pic:8.

### 20. The infinite radical between exact generators detects infinite type

Status: proved/agent

Statement: Let E be a Hom-finite idempotent-complete exact dualizing
R-variety over a commutative Artin ring R, with finite exact projective
generator P and injective cogenerator I. Then E is representation-finite
if and only if rad_E^infinity(P,I)=0, equivalently rad_E^N(P,I)=0 for
some N, equivalently rad_E^N=0 for some N. The infinite radical is the
intersection of all positive powers of the categorical radical.

If E is representation-infinite and an ideal K⊆rad_E contains
rad_E^infinity(P,I), then E/K admits no exact structure retaining
the images of P and I as finite exact projective and injective generators.
This applies even to the globally nilpotent ideal generated by that
finite boundary space. The full quotient E/rad_E^infinity admits no
exact structure with any finite projective generator and injective
cogenerator.
More generally, if E has a finite extension-and-summand generator and
all infinite-radical maps factor through a finite common
projective-injective object, then E is representation-finite.
Infinite categorical radical depth need not give depth beyond
the first radical layer of End_E(P⊕I): the Kronecker module category
has a two-dimensional boundary space witnessing this.

Evidence: [Boundary radical criterion](notes/2026-10-20-232959-boundary-radical-and-defects.md#a-finite-boundary-space-detects-representation-finiteness);
[obstruction to exact radical quotients](notes/2026-10-21-015526-boundary-radical-quotient-obstruction.md);
[related exact-localization boundaries](notes/2026-10-21-015526-exact-localization-boundary-obstruction.md);
[stable persistence and first boundary layers](notes/2026-10-21-031616-infinite-radical-in-boundary-layers.md).

Dependencies: none.

### 21. Finite approximation data give a sufficient criterion for periodic ascent

Status: proved/agent

Statement: Let R be a commutative Artin ring and (C,V) a complete
hereditary cotorsion pair in finite left modules over an Artin R-algebra
A, with core add T. Partition the
simple modules into sets W and J. For each S_w in W choose a finite
proper C-resolution of length d_w, with initial term in C, all later
terms in add T, and successive kernels in V. For each S_j in J choose
exact sequences 0→V_j→C_j→S_j→0 and 0→C_j→T_j→Q_j→0, where
V_j∈V, C_j,Q_j∈C, T_j∈add T; set M_j=T_j/V_j. If
Hom_A(Q_l,M_j)=0 for l,j∈J and Ext_A^r(S_w,M_j)=0 for
w∈W, j∈J, 0≤r≤d_w, then T⊗_RΛ_R is good for the rank-four
extension of claim 16, and |T|=s(A).
The realizing resolving category lies between the acyclic complexes
with cycles in C and all two-periodic complexes with components in C.
Taking W to consist of the simples in C gives a criterion using only
Hom groups. These vanishings are not automatic even for minimal special
envelopes over a representation-finite algebra. There is a complete
hereditary pair over a self-injective Nakayama algebra for which no
permitted partition or choice of approximation data satisfies the criterion,
although another pair with the same core does.

Evidence: [Finite Hom/Ext criterion and its construction](notes/2026-10-21-000133-finite-hom-criterion-for-periodic-ascent.md);
[minimal-envelope obstruction and a different successful orientation](notes/2026-10-21-000545-nakayama-envelope-hom-counterexample.md);
[failure for all choices within a fixed pair](notes/2026-10-21-002432-fixed-pair-periodic-criterion-obstruction.md).

Dependencies: resolving-pic:4; resolving-pic:16.

### 22. The Hom pairing determines exact Grothendieck ranks and counting parity

Status: proved/agent

Statement: Let (C,V) be a complete hereditary cotorsion pair in finite
modules over an Artin R-algebra A, with core add T and B=End_A(T)^op.
There is a short exact sequence
0→K_0^split(add T)→K_0(C)⊕K_0(V)→K_0(mod A)→0, with core map
[T']↦([T'],−[T']) and second map induced by the two inclusions.
Both exact Grothendieck groups are free of rank (s(A)+|T|)/2.
The bilinear pairing h([C],[V])=length_R Hom_A(C,V) is rationally
perfect. If H is its matrix in integral bases, then
(det H)^2=∏_a length_R End_A(S_a) · ∏_j length_R End_B(L_j),
where the S_a and L_j run through the respective simple classes.
For split A and B over a field, dimension of Hom gives an integral
perfect pairing. Universally over Artin algebras, resolving PIC is
equivalent both to rank K_0(C)=s(A) and to rank K_0(C)≥s(A) for every
contravariantly finite resolving C. In particular, a contravariantly
finite Frobenius resolving C has K_0(C)≅Z^{s(A)}, including Gproj A.
In the exact-category setting of claim 8, K_0(E) is free of rank
(|P|+|I|)/2. These rank identities do not resolve counting.
If the projective Cartan matrix C_A is nonsingular over Q, then
rank C_B=(s(A)+|T|)/2 and nullity C_B=(|T|−s(A))/2. Put
M=D_B C_B, where D_B is the diagonal matrix of simple B-division
lengths over R. The spaces K=ker M and L=ker M^t are disjoint,
and (z,w)↦z^t M w is a perfect pairing K×L→Q. In particular
K=L, or symmetry of M, forces counting under this nonsingular-A
hypothesis. None of these extra conditions is asserted to follow from goodness.
The integral cokernels of C_A^P−C_A^I and
C_B^P−C_B^I are isomorphic, where projective and correspondingly indexed
injective Cartan columns record simple multiplicities. Consequently
|T|≡s(A) modulo 2, with no splitness or characteristic assumption.
If k is algebraically closed of characteristic different from two and an
involution of A preserves the pair, let f_P,f_T count its fixed
indecomposable projective and core classes. Then
s(A)−|T|+3(f_P−f_T)≡0 modulo 4; in particular free actions on both
sets imply s(A)≡|T| modulo 4.
Over an algebraically closed field, the loci of C-modules of fixed
dimension vector are open, their exact K_0 classes are locally constant,
and K_0(C) is the group completion of their connected-component monoid
under direct sum. These loci need not be connected.

Evidence: [Hom pairing, exact ranks, and integral refinement](notes/2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md);
[integral kernel comparisons and the remaining Cartan pairing](notes/2026-10-21-013939-cartan-kernel-sequences.md);
[exact Grothendieck presentations and parity](notes/2026-10-21-002432-cotorsion-grothendieck-groups-and-parity.md);
[equivariant refinement](notes/2026-10-21-004119-equivariant-ascent-and-parity.md);
[connected components and the limits of Hom positivity](notes/2026-10-21-021726-geometric-components-and-hom-positivity.md);
[boundaries of simple-precover generation and derived admissibility](notes/2026-10-21-012105-simple-approximations-and-derived-boundaries.md).

Dependencies: resolving-pic:3; resolving-pic:8; resolving-pic:23.

### 23. Finite diagram extensions and automorphism orbits of complete pairs

Status: proved/agent

Statement: Let R be a commutative Artin ring, A an Artin R-algebra,
and Q a finite acyclic quiver with q≥1 vertices. If T is good Wakamatsu
over A, then T⊗_R RQ is good over A⊗_R RQ. For any complete hereditary
pair (C,V) with core add T, the category of Q-diagrams whose incoming
arrow maps are jointly monic with cokernels in C is contravariantly
finite resolving and has relative injectives add(T⊗_R RQ).
Both the simple count and the core summand count are multiplied by q.

Also let a finite group G act on A by R-algebra automorphisms, with
|G| invertible in R, and suppose its twisting functors preserve C.
The inverse images of C,V under restriction from A⋊G form a complete
hereditary pair in finite modules, with core add((A⋊G)⊗_A T).
Invariance of the chosen pair is required.
For a finite-dimensional algebra over any field, Aut_k(A) has a finite
orbit on every finite complete hereditary pair: the stabilizer is an
open subgroup in its Noetherian Zariski topology on k-points. Over an
algebraically closed field this stabilizer contains Aut_k(A)^0.
Thus every automorphism has a positive power preserving the pair;
the original automorphism or a specified finite group need not preserve it.
For connected finite-dimensional self-injective A, a Nakayama-invariant
contravariantly finite resolving category is either proj A or mod A.
If proj A⊊C⊊mod A, the intersection of its finite Nakayama orbit is
contravariantly finite exactly when it is proj A; the resolving join
is contravariantly finite exactly when it is mod A. For a fixed finite
extension generator G_C, this join equals
add Filt(add(⊕_i ν^i G_C)), and is contravariantly finite exactly when
these filtrations have a uniform length bound up to summands.
Neither extreme equality is automatic, and neither is asserted to
force counting for the original C.

Evidence: [Finite monomorphism-category construction](notes/2026-10-21-002715-acyclic-quiver-goodness-ascent.md);
[finite equivariant construction](notes/2026-10-21-004119-equivariant-ascent-and-parity.md);
[finite automorphism orbits of complete pairs](notes/2026-10-21-022920-automorphism-orbits-of-complete-pairs.md);
[Nakayama orbit closure criteria](notes/2026-10-21-031616-nakayama-orbit-closure-criteria.md).

Dependencies: resolving-pic:3; resolving-pic:8; resolving-pic:17.

### 24. Monomorphic core mutation preserves goodness and exact Grothendieck groups

Status: proved/agent

Statement: Let A be an Artin algebra and C a contravariantly finite
resolving subcategory with basic injective cogenerator U=U'⊕W, W
indecomposable. If a minimal left add U'-approximation W→U'_0 is monic
with cokernel K, then C⁺=add(C*add K) is contravariantly finite resolving
with injective cogenerator U'⊕K. Here C*add K consists of extensions
with subobject in C and quotient in add K. The module K is indecomposable,
K∉C, Ω(C⁺)⊆C, |U'⊕K|=|U|, and inclusion induces K_0(C)≅K_0(C⁺).

If A is self-injective and U' contains a projective generator, iterating
this exchange with U' fixed gives strict inclusions C_n⊊C_{n+1} and
pairwise nonisomorphic new summands W_n. Their union C_∞ is resolving
with injectives add U', has K_0(C_∞)≅K_0(C_0), and has no finite
extension-and-summand generator; it is not contravariantly finite or
dualizing. Parity rules out any finite complete hereditary pair with
core add U'. For each fixed self-injective Artin A, resolving PIC is
equivalent to finiteness of the set of isomorphism classes of basic good
Wakamatsu modules, and to the basic projective generator being its sole
member. These equivalent assertions remain open.
Along the chain, injdim_(C_n)(W_m)=n−m for n≥m. If A is
finite-dimensional over any field, dim W_n tends to infinity.

For finite-dimensional self-injective A over a field, the exchange is
the HRS tilt of the associated finite heart at the Serre subcategory
generated by the simple corresponding to W; its marked simple becomes
L[1]. Iteration gives L[n].

Evidence: [Good mutation and the nondualizing deletion limit](notes/2026-10-21-012105-good-mutation-and-deletion-limit.md);
[heart mutation and the unchanged exact lattice](notes/2026-10-21-012105-mutation-hearts-and-grothendieck-lattices.md);
[suspension orbit and homological growth](notes/2026-10-21-014024-perpendicular-reduction-and-mutation-growth.md).

Dependencies: resolving-pic:3; resolving-pic:8; resolving-pic:17; resolving-pic:22.

### 25. Perpendicular reduction forces Gorenstein-projective approximation failure

Status: proved/agent

Statement: Let A be a self-injective Artin algebra, (C,V) a complete
hereditary pair in mod A with basic core U, and R a direct summand of U
containing a basic projective generator P. Put B_R=End_A(R)^op and
Z_R={X:Ext_A^{>0}(R,X)=0=Ext_A^{>0}(X,R)}. With inherited exact
structures, Hom_A(R,−) identifies Z_R with Gproj B_R and transports
C∩Z_R to a resolving subcategory of mod B_R which is contravariantly
finite in Gproj B_R, with projective count |R| and injective count |U|.
Moreover, Z_R is contravariantly finite in mod A if and only if Z_R
has weak kernels, if and only if Gproj B_R is contravariantly finite
in mod B_R. Equivalently, each of the |R| modules K_s=ker_A d_s
has a right Z_R-approximation, where Hom_A(R,d_s) is the map between
projectives in a minimal projective presentation of a simple B_R-module.
These equivalent conditions force |R|≡|U| modulo two.
Objectwise, K_s has a right Z_R-approximation if and only if the
corresponding indecomposable summand R_s admits a right almost-split
morphism in Z_R. For R=P⊕J with J indecomposable nonprojective, the
distinguished K_J always has a minimal left Z_R-approximation;
its right approximability is not established.

Thus any retained generator summand R of odd codimension in U has
non-contravariantly-finite Gproj B_R. In particular, for every
indecomposable nonprojective summand J of a good Wakamatsu core over
self-injective A, Gproj End_A(P⊕J)^op is not contravariantly finite.
No transfer of this approximation property from A to these endomorphism
algebras, or existence of such a nonprojective good core, is asserted.

Evidence: [Inherited perpendicular category and the parity obstruction](notes/2026-10-21-014024-perpendicular-reduction-and-mutation-growth.md);
[finite kernel tests and the failure of finite perpendicular correction](notes/2026-10-21-015753-finite-boundary-tests-and-perpendicular-correction.md);
[projective AR boundary maps and the distinguished heart brick](notes/2026-10-21-021726-ar-boundary-kernel-and-heart-brick.md).

Dependencies: resolving-pic:3; resolving-pic:22.

### 26. Syzygies in a wide subcategory give an exact Grothendieck basis

Status: proved/agent

Statement: Let C be resolving in finite left modules over an Artin
algebra A. Suppose C contains a full wide subcategory W, closed under
ambient projective covers, and every M∈C has some Ω^n M∈W; n may
depend on M. Here wide means closed under ambient kernels, cokernels
and extensions. If W contains q indecomposable ambient projectives,
then W has exactly q simple objects E_1,...,E_q, and
{[E_1],...,[E_q]} together with the classes of ambient indecomposable
projectives outside W is a Z-basis of the exact K_0(C).
Thus rank K_0(C)=s(A), without approximation-finiteness assumptions.

The hypothesis is satisfied if every object of C has some semisimple
syzygy, with no uniform bound and with the quantifier including direct
sums. It also holds when all composition factors of ΩM lie in C for
every M∈C; then the basis is the ambient simples in C together with
the projective covers of the remaining simples. In particular it holds
for every resolving C over a radical-square-zero Artin algebra.
Resolving PIC follows for every contravariantly finite C satisfying
any of these conditions. Such W need not exist: over every field,
the Frobenius category of monomorphisms over k[ε]/(ε²), viewed as a
resolving category over its triangular matrix algebra, has finite
representation type and period-one nonprojectives but admits no such W.
The example satisfies PIC; it refutes automatic applicability of this criterion.

Evidence: [Wide subcategories and eventual syzygies](notes/2026-10-21-023154-wide-syzygy-tail-basis.md);
[composition-factor basis and square-zero case](notes/2026-10-21-021314-syzygy-composition-factors-and-exact-grothendieck-basis.md);
[periodic-cover obstruction](notes/2026-10-21-025129-periodic-cover-obstruction-to-wide-tails.md).

Dependencies: resolving-pic:22.

### 27. Finite syzygy types give a three-term presentation of exact K0

Status: proved/agent

Statement: Let C be resolving in finite left modules over an Artin A.
Suppose E=add G⊆C for a finite module G, E contains proj A, ΩE⊆E,
and every C-object has some syzygy in E. Then K_0(C) is the free
abelian group on the indecomposable E-objects modulo the relations
[Y]=[X]+[Z] from ambient short exact sequences with all three terms
in E. These hypotheses hold whenever Ω^n C⊆add M for some finite M
and some n. No exact structure on E is assumed, and the presentation
does not supply a bound on the sums needed to generate its relation lattice.
The inherited exact triples need not satisfy Quillen's pushout axiom,
and finite syzygy type need not admit a finite-type resolving subcategory
absorbing eventual syzygies. Both failures occur for the two-loop
radical-square-zero local algebra, the second over every infinite field.
The presentation alone does not establish the rank s(A).

For basic G, set Γ=End_A(G)^op, let e select its ambient projective
summands, and put Σ=Γ/ΓeΓ. The relation subgroup is exactly the span
of Euler vectors χ_Γ(F) for finite Γ-modules with eF=0 and pd_Γ F≤2.
The general quotient-simple criterion is recorded in claim 32; it
does not require finite syzygy type.

The finite-projective-dimension condition can fail even over the
Kronecker algebra with C=mod A and G containing both an extension
generator and the core. A finite enlargement repairs that example,
but adjoining all internal AR kernels still produces an infinite
strict chain. No general finite repair or rank theorem is asserted.

For any resolving C and finite G∈C with proj A⊆add G, the radical-image
term ∑_{f∈rad End_A(G)} im f belongs to C iff C is submodule closed. For a
complete pair this makes the core classical one-cotilting. Requiring
finite global dimension of End_A(G) can be impossible for every such G
even in finite Frobenius type where the quotient-simple condition holds.

Evidence: [Finite syzygy types and the additive relation lattice](notes/2026-10-21-025129-finite-syzygy-additive-presentation.md);
[Euler relations and the relative-resolution criterion](notes/2026-10-21-040329-finite-syzygy-euler-relations-and-resolution-criterion.md);
[Kronecker obstruction and finite repair](notes/2026-10-21-040329-kronecker-relative-resolution-obstruction.md);
[Iyama radical-image and global-dimension boundaries](notes/2026-10-21-040916-iyama-radical-image-boundary.md).

Dependencies: resolving-pic:22.

### 28. One-sided boundary defects give explicit failures of total reflexivity

Status: proved/agent

Statement: In the dualizing exact Artin setting of claim 19, assume
add P⊆add I, put Γ=End_E(I)^op, and N_X=Hom_E(I,X). Then every N_X
is reflexive and Ext_Γ^{>0}(N_X,Γ)=0, while
Ext_{Γ^op}^n(N_X*,Γ)≅Ext_E^n(I,X) for every n≥0, where
N*=Hom_Γ(N,Γ). More generally evaluation r at I gives
Ext_Γ^n(rF,Γ)≅Ext_{mod E}^n(F,H_I) for every finitely presented F
and every n≥0.

For every nonprojective indecomposable J∈add I, N_{ΩJ} is not
Gorenstein-projective. With e selecting P and Λ=Γ/ΓeΓ, its two
successive projective approximation cokernels can be chosen as
ΓeΓe_J and Λe_J. The first is torsionless, nonreflexive and
semi-Gorenstein-projective; the second is nonzero and satisfies
Ext_Γ^n(Λe_J,Γ)=0 for all n≥0. The partial derived Nakayama functor
on the two localization kernels of claim 19 kills this nonzero
singularity object, so it is not conservative when add P⊊add I.

Consequently add P=add I if Γ is left weakly Gorenstein, in particular
if it is virtually Gorenstein. Equality is equivalent to
Gorenstein-projectivity of the finitely many test modules N_{ΩJ}.
The global weak Gorenstein hypothesis is not necessary and is not
automatic: split exact categories proj B allow every Artin B as Γ.
The finite test and the comparison of localization kernels do not
resolve the common Frobenius assertion or full counting.

Evidence: [One-sided localization and total-reflexivity obstructions](notes/2026-10-21-025129-localization-kernels-and-one-sided-nakayama.md),
including the classical Auslander–Reiten provenance and the checked
Li virtual-to-weak Gorenstein ingredient.

Dependencies: resolving-pic:19.

### 29. Finite data certify complete resolving pairs and permit field extension

Status: proved/agent

Statement: Let A be an Artin algebra and G,T finite left modules.
Put C=add Filt(add G), allowing arbitrary finite filtration lengths.
Then C is contravariantly finite resolving with injectives add T
provided A,T,ΩG∈C, Ext_A^1(G,T)=0, there is
0→G→T_0→G'→0 with T_0∈add T and G'∈C, and every ambient simple S
has 0→V_S→C_S→S→0 with C_S∈C and Ext_A^1(G,V_S)=0.
Here ΩG may be the kernel of any finite projective epimorphism onto G.
Every contravariantly finite resolving category admits such data.
Thus goodness of T has a finite certificate using only degree-one Ext
tests and finitely witnessed filtrations, exact sequences and splittings.

If A is finite dimensional over k, K/k is a field extension and
(A/rad A)⊗_k K is semisimple, the certificate gives a contravariantly
finite resolving add Filt(add G_K) with injectives add T_K.
In particular good Wakamatsu modules ascend under such extensions.
The semisimplicity hypothesis holds for arbitrary K when A/rad A is
separable over k. No unrestricted tensor-ascent assertion is made.
Goodness also ascends under finite étale extensions of commutative
Artin coefficient rings. For a finite Galois field extension K/k,
induction identifies K_0(C)⊗Q with the Galois invariants of
K_0(C_K)⊗Q, and likewise for the right classes.

Evidence: [Finite completeness certificates and field extension](notes/2026-10-21-031616-finite-completeness-certificates.md);
[étale ascent and rational Galois descent](notes/2026-10-21-031851-etale-ascent-and-galois-cycle-counts.md).

Dependencies: resolving-pic:2; resolving-pic:3.

### 30. Perfect-field and perfect-residue Artin PIC reduce to finite fields and rings

Status: proved/agent

Statement: Let A be finite dimensional over a field k and T the injective
cogenerator of a contravariantly finite resolving category. Assume that
A/rad A and End_A(T)/rad End_A(T) are separable over k. A nonzero defect
|T|−s(A) then yields a nonzero resolving-PIC defect over a finite field;
positive characteristic is preserved. The new defect need not have the
same magnitude or sign, and the finite-field witness need not be split.
Consequently universal PIC over finite fields is equivalent to PIC for
all such separable-quotient pairs, and to PIC over all perfect fields.
The same equivalences hold separately in each positive characteristic.
They also cover equicharacteristic Artin coefficient rings with perfect
residue fields, using coefficient fields on the local factors.

If both A and End_A(T) are split, specialization preserves the two
counts individually and keeps both algebras split. Thus universal PIC
for split pairs over finite fields, for split pairs over arbitrary
fields, and over algebraically closed fields are equivalent, also
separately in each positive characteristic. A split pair means that
both A and End_A(T) have split semisimple quotients.
More generally, every nonzero resolving-PIC defect over an Artin
algebra with a commutative Artin base whose residue fields are perfect
yields a nonzero defect over a finite ring. For a local base of residue
characteristic p and an algebra of characteristic p^n, the witness
is a finite W_n(f)-algebra of characteristic p^n for a finite field f.
Thus universal finite-ring PIC is equivalent to PIC over all such
perfect-residue Artin bases. Only nonvanishing of the defect is retained.
Neither finite-field nor finite-ring counting itself is proved, and
imperfect residue fields remain outside this reduction.
Every exact additive functor mod(Z/p²)→E to a field-linear exact category
is zero. Thus a uniform exact-functor transfer of the given resolving
category cannot supply the missing finite-ring-to-field reduction.

Evidence: [Separable finite-field reduction](notes/2026-10-21-032103-separable-finite-field-reduction.md);
[split specialization with unchanged counts](notes/2026-10-21-031851-split-finite-field-specialization.md);
[Galois cycle counts and equicharacteristic Artin bases](notes/2026-10-21-031851-etale-ascent-and-galois-cycle-counts.md);
[checked Chebotarev input](notes/2026-10-21-031949-chebotarev-specialization-source-check.md);
[perfect-residue finite-ring reduction](notes/2026-10-21-033449-perfect-residue-finite-ring-reduction.md);
[exact-functor obstruction to a field reduction](notes/2026-10-21-033841-finite-ring-to-field-exact-functor-obstruction.md).

Dependencies: resolving-pic:29.

### 31. Jordan–Hölder forces resolving projective–injective counting

Status: proved/agent

Statement: Let C be contravariantly finite resolving in finite left
modules over an Artin algebra A, with basic injective cogenerator T.
If C has the Jordan–Hölder property for its inherited exact structure,
then |T|=s(A), and this is also the number of exact-simple isomorphism
classes of C. No finite homological dimension assumption is imposed.
The same assertion holds for the dualizing exact categories of claim 4.

Without Jordan–Hölder, the number q of exact-simple classes, possibly
infinite, satisfies q≥max(s(A),|T|). If q is finite, the kernel of the
surjection from the free group on these classes onto K_0(C) has rank
q−(s(A)+|T|)/2≥|s(A)−|T||/2. More generally every resolving subcategory
has at least s(A) exact-simple classes, without approximation finiteness.

Minimum-length C-quotients of distinct indecomposable ambient projectives
need not have independent K_0 classes. Over every field there is a
finite-type Frobenius resolving category with four projective classes,
six exact-simple classes and K_0≅Z^4, in which every such quotient is
unique and equals its projective, but their classes span rank three.
This refutes the proposed independence extension, not PIC or the
general lower bound rank K_0(C)≥s(A).

Evidence: [Minimum exact-simple quotients and Jordan–Hölder counting](notes/2026-10-21-035159-jordan-holder-counting-and-minimum-quotients.md);
[dependent unique minimum quotients](notes/2026-10-21-040701-dependent-unique-minimum-quotients.md).

Dependencies: resolving-pic:8; resolving-pic:22.

### 32. Uniform ordinary resolutions give a full-scope exact K0 criterion

Status: proved/agent

Statement: Let C be contravariantly finite resolving in finite left
modules over an Artin algebra A, with relative injective cogenerator T.
If J=rad A and J^ℓ=0, the finite object E=T⊕⊕_{s=1}^ℓ C_(A/J^s),
using minimal special C-precovers, gives every C-object an ordinary
add E-resolution of length at most ℓ−1. It contains proj A up to add;
the first resolution term can be ambient projective. Exactness after
Hom_A(E,−) is not asserted.

More precisely, for any complete hereditary pair (C,V) with core add T,
let C_M→M be a minimal special C-precover of a finite module M.
If X∈C has an ordinary add M-resolution of length n, it has an ordinary
add(T⊕C_M)-resolution of length at most n. In each special-approximation
horseshoe, Hom_A(U,−)-surjectivity defects are preserved for every fixed
U∈C. In particular, if an ambient generator-cogenerator M has finite
endomorphism global dimension g and T⊕C_M∈add M, every C-object has
a proper add(T⊕C_M)-resolution of length at most g, and PIC holds.

Transport need not preserve properness, already in type A₃. More strongly,
over the morphism algebra of k[t]/(t³), an ambient generator-cogenerator M
of finite endomorphism global dimension can yield E=T⊕C_M whose quotient
has a simple of infinite projective dimension. The fixed Loewy recipe also
fails the quotient-simple condition, already for C=mod A over a
ten-dimensional algebra over every field. Both examples satisfy PIC.

More generally, let C be any resolving category and E∈C finite with
proj A⊆add E, such that every C-object has a finite ordinary add E-resolution.
Then K_0(C) is K_0^split(add E) modulo Euler vectors of bounded ambient-exact
complexes in add E. A uniform resolution bound d allows relation width
at most 3d+4. Taking E basic, put Γ=End_A(E)^op and let e select ambient projectives;
the relation subgroup is equivalently generated by bounded projective
Γ-complexes whose e-restrictions are acyclic. If every simple of
Γ/ΓeΓ has finite Γ-projective dimension, this subgroup is primitive
of rank |E|−s(A), so K_0(C)≅Z^{s(A)} and, when C is contravariantly
finite, PIC holds. The simple-pd condition is equivalent to finite proper
add E-resolution dimension for the kernels of internal right almost-split
maps at nonprojective E-objects. With a uniform ordinary bound d it is
also equivalent to finite proper add E-resolutions of all C-objects,
and to a uniform proper bound. Quotient-simple dimensions ≤r give proper
bound r+d; a proper bound q gives quotient-simple dimensions ≤q+2.
Finite enlargement preserves the ordinary bound.
Existence of an enlargement satisfying the simple-pd condition remains open.
For a fixed ordinary generator, short exact triples need not generate the
relation subgroup, even when Γ has finite global dimension.

Evidence: [Special-approximation horseshoes, uniform resolutions and the properness obstruction](notes/2026-10-21-041308-uniform-ordinary-resolutions-and-properness-obstruction.md);
[explicit Loewy generator and ordered resolution bound](notes/2026-10-21-043127-loewy-ordinary-resolution-generators.md);
[bounded exact-complex presentation and full Euler criterion](notes/2026-10-21-043127-bounded-complex-presentation-and-full-euler-criterion.md);
[properness transport and the sufficient ambient closure condition](notes/2026-10-21-043127-approximation-closed-ambient-generators.md);
[canonical-generator obstruction over every field](notes/2026-10-21-043801-canonical-generator-periodic-obstruction.md);
[fixed Loewy-generator counterexample](notes/2026-10-21-045736-fixed-adr-generator-counterexample.md);
[long exact relations without triple defects](notes/2026-10-21-045625-long-exact-relations-without-triple-defects.md);
[quotient simples and uniform proper resolutions](notes/2026-10-21-045940-quotient-simples-and-uniform-proper-resolutions.md);
[one-step closure and the new-vertex test](notes/2026-10-21-045736-one-step-approximation-closure-and-new-vertices.md);
[checked Iyama input](notes/2026-10-21-040916-iyama-radical-image-boundary.md).

Dependencies: resolving-pic:2; resolving-pic:3; resolving-pic:22.

### 33. Independent finite-pd Euler vectors give a one-sided counting bound

Status: proved/agent

Statement: Let C be contravariantly finite resolving in finite left
modules over an Artin algebra A, with relative injective cogenerator T.
Let E∈C be basic, contain proj A up to add, and ordinarily resolve every
C-object. Put n=|E|, p=s(A), Γ=End_A(E)^op, and Σ=Γ/ΓeΓ, where e
selects ambient projectives. If n−p finite Σ-modules of finite Γ-projective
dimension have rationally independent Euler vectors in K_0(proj Γ), then
rank K_0(C)≤p and |T|≤p. If additionally the ambient composition vectors
of the summands of E span Q^p, then rank K_0(C)=p and |T|=p.
The universal existence of such modules, without the composition-spanning
assumption, would suffice for universal PIC by the opposite realization.
No existence theorem or converse is asserted.

The test can succeed using modules of projective dimension at most two
even when all quotient simples have infinite projective dimension.
Over every field the monomorphism category of k[t]/(t³) has an ordinary
generator E with six independent such Euler vectors and six singular
quotient simples. Two finite-pd quotient modules can have identical
composition factors but unequal projective Euler vectors; in this example
composition vectors lose one of the six independent directions.
Conversely, quotient-simple finite projective dimension does not imply
enough pd≤2 quotient modules for a fixed E, even when Γ has finite
global dimension. Restriction to pd≤2 is a separate additional condition.

Even unrestricted finite-pd quotient modules need not give this rank for a
fixed uniformly ordinary generator: for A=k[t]/(t^n), n≥3, C=mod A and
E=A⊕A/(t), there is no nonzero finite-pd quotient module, although the
exact relation lattice has rank one. For n=4, adjoining all ambient
syzygies and cosyzygies of E gives finite-pd Euler rank one rather than
the required two. A bounded perfect complex with singular homology
supplies the missing relation. These are fixed-generator obstructions;
existence of a suitable finite enlargement remains open.

Evidence: [Finite-pd Euler defects and singular quotient simples](notes/2026-10-21-045736-finite-pd-euler-defects-and-singular-simples.md);
[the complementary line-algebra family](notes/2026-10-21-045625-long-exact-relations-without-triple-defects.md);
[no finite-pd quotient modules for a fixed ordinary generator](notes/2026-10-21-052145-perfect-euler-relations-without-finite-pd-modules.md);
[full syzygy-window obstruction and perfect-complex repair](notes/2026-10-21-052145-ordinary-ext-annihilation-and-syzygy-window-boundary.md).

Dependencies: resolving-pic:4; resolving-pic:22; resolving-pic:32.

### 34. Large cotorsion cores and exact compact-comparison criteria

Status: proved/literature for the filtered-colimit extension and core;
proved/agent for the degree-one tests, uniform filtrations and compact comparisons.

Statement: Let (C,V) be a complete hereditary cotorsion pair in finite
left modules over an Artin algebra A, with core add T. Put B̂=C^⊥¹,
Â=^⊥¹B̂ in Mod A. This is a set-generated complete hereditary pair
restricting to (C,V), with core Add T. In fact Â=Ind C and B̂=Ind V,
where Ind means filtered-colimit closure in Mod A. For finite special
approximations X→A/rad A and A/rad A→Y, one has
Â=filt(Add X)=^⊥¹Y and B̂=filt(Add Y)=X^⊥¹; filt includes summands
of finite filtrations. Both classes are closed under products, filtered
colimits and pure submodules. If (rad A)^ℓ=0, every M∈Â, respectively N∈B̂,
acquires a filtration of at most ℓ factors in Add X, respectively Add Y,
after adding a complement in Add T; the bound can be its own Loewy
length. Finite modules need only finite sums and a complement in add T.
Every M∈Â embeds in Add T with cokernel in Â.

For B=End_A(T)^op, the Becker coderived category of Â and Becker
contraderived category of B̂ are equivalent to K(Add T)≃K(Proj B).
They are compactly generated, with compact category
D^b(mod B^op)^op and compact K_0 free of rank |T|. These equivalences
use the cited Positselski and Jørgensen theorems.

The nested pairs give natural left adjoints
K(Proj A) --L→ K(Add T) --U→ K(Inj A).
L preserves compacts iff pd_A T<∞; U does so iff id_{B^op}T<∞;
UL does so iff pd_A DA<∞. The composite is independent of the
intermediate pair and generally differs from termwise Nakayama.
For Q the A-dual of a resolution of the right module A/rad A by finite
projectives, already compactness of L(Q) forces pd_A T<∞.
The derived comparison permits unbounded intermediate Tor and Ext;
no finite Euler sum follows from their cancellation.

Finite C-coresolutions need not rationally span compact K_0, even when
C=proj A. The natural common domain K^+(add T) of target compacts
and L-images of source compacts has K_0=0. Over a self-injective A,
coproduct preservation by the right adjoint to L on the single family
T[−i], i≥0, is equivalent to T being projective; termwise finite
filtration bounds do not supply it. These comparisons do not give the
counting equality or remove finite-module completeness.

Evidence: [Krause–Solberg source match and finite Ext tests](notes/2026-10-21-053353-krause-solberg-large-pairs-and-finite-tests.md);
[constructing big-core proof and compact realization](notes/2026-10-21-052145-finite-pair-big-core-and-compact-boundary.md);
[one-compact obstruction and full-module counterexample](notes/2026-10-21-052554-natural-compact-comparison-forces-finite-pd.md);
[nested comparisons, derived cancellation and the K_0 obstruction](notes/2026-10-21-053644-nested-comparisons-and-unbounded-euler-obstruction.md);
[uniform Loewy filtrations and common-core complements](notes/2026-10-21-055121-uniform-loewy-filtrations-for-large-pairs.md).

Dependencies: none.

### 35. Finite restriction of large pairs and periodic obstructions

Status: proved/agent

Statement: Let (L,R) be a complete hereditary cotorsion pair in Mod G
for an Artin algebra G. Put L_f=L∩mod G and R_f=R∩mod G. Then
R=Ind R_f iff R=filt(Add W) for some finite W, with summands included
in filt. Either condition makes (L_f,R_f) complete hereditary; if R is
closed under filtered colimits, finite completeness also implies them.
When the large core is Add D for finite D, the finite core is add D.

For G=A⊗Λ_R from claim 16, existence of such a large pair with
contractible Add T core is equivalent to the required finite Frobenius
goodness ascent. Existence is not established. For a base large pair
(Â,B̂), both the standard acyclic-cycle and disk-generated pairs have
that core and colimit-closed right classes Ψ(B̂) (acyclic with cycles in B̂)
and dw(B̂) (components in B̂), respectively.
Any rotation-stable complete hereditary pair whose right class lies
between these two classes has the same core.

Neither prescribed lift always restricts to a complete finite pair.
Over every field, A=k[ε]/(ε²) gives explicit failures of finite right-class
density for Ψ(Mod A), starting from (proj A,mod A), and for dw(Proj A),
starting from (mod A,proj A). Each large pair is generated by two finite
modules and has the required core. At each endpoint the other lift
succeeds. These are fixed-construction obstructions, not counterexamples
to existence of another pair or to resolving PIC.

Evidence: [Finite restriction, finite filtration generation and acyclic failure](notes/2026-10-21-053644-finite-right-class-density-and-periodic-telescope.md);
[disk-generated pair, intermediate cores and shift obstruction](notes/2026-10-21-055013-disk-generated-periodic-pair-and-shift-obstruction.md);
[Krause–Solberg source match](notes/2026-10-21-053353-krause-solberg-large-pairs-and-finite-tests.md).

Dependencies: resolving-pic:16; resolving-pic:34.

### 36. Complete pairs split the derived quotient by their core

Status: proved/agent

Statement: Let (C,V) be a complete hereditary pair in finite left modules
of an Artin algebra A, with core add T. Put X=D^b(C), Y=D^b(V),
S=K^b(add T), inside D=D^b(mod A). Every X→Y map factors through S,
and X∩Y=S. The quotient q:D→D/S has a stable semiorthogonal decomposition
⟨X/S,Y/S⟩, with fully faithful components and Hom(X/S,Y/S)=0.
The projections of a module M are C_M and V_M[1], for a special precover
0→V_M→C_M→M→0. There are equivalences D/X≃Y/S and D/Y≃X/S.
Consequently there are Verdier localization sequences
D_sg(C)→D_sg(A)→D_sg(V) and D_cosg(V)→D_cosg(A)→D_cosg(C),
with fully faithful first arrows, before idempotent completion.
Here C has projectives proj A and injectives add T; V has projectives
add T and injectives inj A. The inclusion of Y descends to a section
Y/S→D_sg(A) exactly when pd_A T<∞.

If (rad A)^ℓ=0, the components are strongly generated in at most ℓ layers
by qC_(A/rad A) and qV_(A/rad A)[1], allowing shifts, sums and summands.
For a generator-cogenerator M containing T with Γ=End_A(M)^op of global
dimension g<∞, there is a Verdier localization D^b(mod Γ)→X/S sending
Γ to qC_M, which generates in at most g+1 layers. Its kernel is
thick(L⊕H(G_V)), where H=Hom_A(M,−), L is the sum of Γ-simples killed
by evaluation, and G_V is a finite extension-and-summand generator of V.
The other component uses G_C. Each kernel has a finite projective-complex
generator in degrees [−g,0]. These assertions hold before idempotent
completion and do not compute the thick kernel's Euler lattice.
For any finite generator M, without requiring finite global dimension,
Ext_Γ²(L,H(G_V))=0 iff M∈C iff H(G_V) is right-orthogonal to thick(L)
in every shift. With g<∞ this implies X=D; the converse can fail.
For the finite-global-dimension generator-cogenerator M above, an ambient
map E→M with E∈X and cone in S exists iff V_M∈S, iff X=D, iff all
finite modules have finite C-resolution dimension.

Every exact functor from X/S, Y/S, or D/S to a triangulated category with
bounded t-structure is zero. Either adjoint or an exact section of a
component localization forces that component to vanish and implies PIC;
either adjoint or an exact section of q forces D=S. For V_0∈Y a right
S-approximation exists iff V_0∈S; dually for C_0∈X and left approximations.
Testing an extension generator gives the respective finite-resolution case.
Quotient Hom-finiteness is not automatic. Even a connected, Hom-finite,
locally finite quotient with full AR/Serre theory can have components of
unequal Grothendieck ranks and no adjoints to q. Its intrinsic Serre functors
need not restrict the ambient one. Immediate K_0 identities give no new
counting bound; the singularity K_1 boundary can have arbitrary free rank
when the counting defect is zero. Even with g=3, attachment Euler entries
can be negative, and a nonzero degree-two attachment can cancel completely.

Evidence: [Core quotient, factorization and singularity localizations](notes/2026-10-21-054033-derived-core-quotient-and-singularity-localizations.md);
[finite ambient action, generation and compatible lifts](notes/2026-10-21-060823-finite-ambient-action-in-core-quotient.md);
[finite kernels and bounded-target vanishing](notes/2026-10-21-063219-finite-kernel-localizations-and-bounded-targets.md);
[degree-two kernel attachments and unbounded corrections](notes/2026-10-21-064655-finite-kernel-degree-two-attachments.md);
[degree-three cancellation and negative Euler entries](notes/2026-10-21-070234-global-dimension-three-attachment-cancellation.md);
[adjoints, AR projections and higher-K obstructions](notes/2026-10-21-060823-core-quotient-adjoints-and-ar-projection-boundary.md).

Dependencies: resolving-pic:22; resolving-pic:34.

### 37. Periodic derived classification and finite outer representability

Status: proved/agent

Statement: Let (C,V) be a finite complete hereditary pair over an Artin
algebra A, with core add T, and G its rank-four periodic extension.
Rotation-stable summand-closed coresolving classes Ψ(V)⊆R⊆dw(V), where
Ψ denotes acyclic complexes with cycles in V and dw denotes degreewise V,
correspond to thick U⊆D_2(V)=K_2(V)/Ac_2(V). Finite completeness of R
is equivalent to the following internal and outer conditions together.
Internally U is reflective, and every object of its left complement
has a finite add T-term representative left-orthogonal to Ac_2(V).
For each simple S choose 0→S→V_S→C_S→0 special and
0→C_S→T_S→M_S→0 with T_S∈add T and C_S,M_S∈C. Set Q_S=(C_S→T_S).
The outer condition says that Hom_(K_2(mod A))(Q_S,−)|_U is represented
by an object of U with a finite add T-term representative left-orthogonal
to Ac_2(V). Equivalently Q_S has a chain map to a finite add T-term
complex whose cone is homotopy-left-orthogonal to R in both parities.
The core is contractible add T; the identified large extension Ind R
has core contractible Add T and a bounded finite Add-filtration generator.

The internal condition alone gives finite special envelopes on dw(V).
With M=⊕M_S, vanishing of all outer functors is U⊆U_M, where
U_M=ker H^*Hom_A(M,−). For minimal choices the canonical class
R_M={Y∈dw(V):Hom_A(M,Y) acyclic} is finitely complete exactly when
U_M satisfies the internal condition. The outer representability criterion
is strictly more general: a finite-type four-cycle pair has noncomplete
R_M=Ψ(V), but a coinduced class Ψ(V)⊊R_alt⊊dw(V) is finitely complete
and its explicitly constructed large class equals Ind R_alt. Both global
canonical orientations can fail on a disconnected product. Universal
ascent and existence of a suitable component remain open.
For any U satisfying the internal condition, with χ(X)=[X_0]−[X_1],
image(K_0(V)→G_0(A))⊆span_Z{[T_i]}+χ(U).

At (mod A,inj A), if every simple right A-module has injective dimension
at least two, R_M=inj G and its canonical large class is Inj G.
For self-injective A=A_ss×A_ns, separating semisimple blocks, the
canonical pair is (proj G_ss×mod G_ns, mod G_ss×proj G_ns), with
large right class Mod G_ss×Proj G_ns=Ind R_M. For connected
nonsemisimple symmetric finite-dimensional A, every rotation-stable
finite complete hereditary pair over G is an endpoint. Unrestricted
individual Hom tests need not be representable, and finite classical
generation of K_2(proj A) can fail, even at successful endpoints.

Evidence: [Derived interval and endpoint rigidity](notes/2026-10-21-060823-periodic-derived-interval-and-endpoint-rigidity.md);
[canonical candidate and finite converse](notes/2026-10-21-063112-periodic-derived-converse-and-simple-envelope-candidate.md);
[adaptive outer criterion](notes/2026-10-21-080457-adaptive-outer-periodic-representability.md);
[coinduced rescue and actual large density](notes/2026-10-21-080457-coinduced-periodic-rescue-and-large-density.md);
[four-cycle canonical success](notes/2026-10-21-064917-four-cycle-canonical-success-and-idempotent-transport.md);
[nonrepresentable tests and periodic generation](notes/2026-10-21-064655-periodic-tests-and-generation-obstruction.md);
[self-injective endpoint](notes/2026-10-21-070745-selfinjective-canonical-endpoint-and-syzygy-tensor-detection.md);
[arbitrary-Artin injective endpoint](notes/2026-10-21-073830-core-summand-periodic-lifts-with-bounded-projective-dimension.md#5-the-canonical-injective-endpoint-for-arbitrary-artin-algebras);
[canonical failure and residual Euler obstruction](notes/2026-10-21-075058-four-cycle-canonical-failure-and-finite-support-gluing.md).

Dependencies: resolving-pic:17; resolving-pic:34; resolving-pic:35; resolving-pic:39; resolving-pic:40.

### 38. Finite-cohomology Euler classes retain the deleted corner's Cartan defect

Status: proved/agent

Statement: Let Γ be a basic finite-dimensional algebra of finite global
dimension over any field, with primitive idempotents u_1,...,u_n.
Let e select r of them, I their index set, J its complement, and
Q=Γ/^LΓeΓ the idempotent
derived quotient. Write C_Γ for the composition-factor Cartan matrix,
with projectives as columns. The classes [Qu_j], j∈J, span an independent
lattice Λ_Q≅Z^(n−r) in K_0(per Q). The category D_fd(Q) of dg modules
with finite total cohomology is contained in per Q, and its K_0 is free
on the surviving simple H^0(Q)-modules. Its Euler image in Λ_Q is the
column lattice of δ=(C_Γ^(-1))_(JJ). Integrally,
ker δ≅ker Cartan(eΓe) and coker δ≅coker Cartan(eΓe). The Euler image
has rank n−r−nullity Cartan(eΓe), with nullity over the rationals.
No assertion that Λ_Q exhausts
K_0(per Q) is needed.

For the finite ambient algebra of claim 36, both component functors kill
the core corner e_T, and e_TΓe_T≅End_A(T)^op.
The general e_A corner need not be killed. Thus this finite-cohomology
Euler construction retains the core Cartan cokernel, and supplies no
new counting inequality. The rank can be deficient even when PIC holds
and H^0(Q) is semisimple.

Evidence: [Derived quotient Euler matrix and integral corner comparison](notes/2026-10-21-063112-derived-quotient-euler-and-corner-cartan-defect.md).

Dependencies: resolving-pic:36.

### 39. Relative corner transport preserves finite completeness and periodic lifts

Status: proved/agent

Statement: Let E be Artin, e idempotent, B=eEe, and (C_B,V_B) finite
complete hereditary with core add T_B. Set F=e(−), L=Ee⊗_B− and
J=Hom_B(eE,−). If Tor_1^B(Ee,C_B)=0, the pair
(add(proj E * L(C_B)), F^(-1)V_B) is finite complete hereditary.
If Ext_B^1(eE,V_B)=0, so is (F^(-1)C_B, add(J(V_B) * inj E)).
The star denotes extensions in the displayed order. Both new cores satisfy
|T_E|=|T_B|+s(E/EeE), preserving the counting defect.

For Tor transport, 0→G_0(E/EeE)→K_0(F^(-1)V_B)→K_0(V_B)→0 is
split integral, and add T_E/[add L(T_B)]≃proj(E/EeE). If g selects
L(T_B) in Γ=End_E(T_E)^op, then Γ/ΓgΓ is Morita equivalent to E/EeE;
transport back through g is available exactly when Ee_B is projective.
The right-class construction also works for exact fully faithful left
adjoints with exact right adjoints, without a corner presentation.

Both transports preserve an existing rotation-stable finite periodic pair
with components in C_B,V_B and contractible add T_B core. The new core
is contractible add T_E and components lie in the transported classes.
Tor transport preserves Ψ(V_B)⊆R_per⊆dw(V_B); the analogous lower
right-interval inclusion for Ext transport is not automatic.

When _B eE is projective, set C_e={X:eX∈proj B}. For a finite complete
resolving C=add Filt(add G), C=C_e iff eG is projective and every
Y_S=S×_{J(eS)}J(P_S) lies in C, where S ranges over simple E-modules
and P_S→eS is a projective cover. Recognized pairs have |T|=s(E) and a
finite periodic lift with contractible core and left class between Ψ(C_e)
and dw(C_e), without projectivity of Ee_B or self-injectivity of B.

For (C,V) over A with core T, adjoining M∈C or N∈V to T gives a
corner of End_A(T⊕M)^op or End_A(T⊕N)^op satisfying relative Tor or
Ext for the counterpart over End_A(T)^op. Adding q types gives simple
count |T|+q and core count s(A)+q. Over self-injective A, the two
conditions for arbitrary X are equivalent to X∈C and X∈V, respectively;
both hold at the same enlargement exactly when X∈add T.

If B is self-injective and both corner bimodules are projective, Tor
transport of V_B=proj B gives V={X:eX∈proj B} and core proj E.
Its periodic right class {Y:eY∈proj(B⊗Λ)} is finitely complete with
core proj(E⊗Λ) and large class {Y:eY∈Proj(B⊗Λ)}=Ind R_per, also the
degreewise-Ind V complexes made acyclic by Hom_E(L(B/rad B),−).
Exact coinduction has the dual finite and large-density conclusions.

With both bimodules projective, Fν_E L≅ν_B and
Ext_E^n(LX,LY)≅Ext_B^n(X,Y). If E,B are self-injective and
proj B⊆add T_B, Nakayama stability of the transported left class or
core, and rigid fixation by ν_E, descend to B. Symmetric targets have
symmetric corners; finite global dimension forces B semisimple.

Evidence: [Exact-adjoint transport](notes/2026-10-21-064917-four-cycle-canonical-success-and-idempotent-transport.md);
[relative Tor and integral count](notes/2026-10-21-070234-tor-relative-corner-transport-and-defect-preserving-enlargement.md);
[relative Ext, simultaneous compatibility and periodic closure](notes/2026-10-21-082422-relative-coinduction-and-periodic-transport.md);
[core quotient and return corner](notes/2026-10-21-072632-transported-core-quotient-and-second-corner.md);
[exact coinduction and large density](notes/2026-10-21-080457-coinduced-periodic-rescue-and-large-density.md);
[Nakayama descent](notes/2026-10-21-070234-exact-corner-defects-and-nakayama-descent.md);
[finite corner recognition](notes/2026-10-21-083339-finite-recognition-of-projective-corner-pairs.md).

Dependencies: resolving-pic:4; resolving-pic:22; resolving-pic:35.

### 40. A second-syzygy tensor test detects contractible projective complexes

Status: proved/agent

Statement: Let A be an Artin algebra, J=rad A, and
L=Ω²((A/J)_A), computed from a minimal right projective resolution.
Suppose top L is sincere, meaning that it contains every simple right
A-module. Equivalently, every simple right A-module has injective
dimension at least two, with infinity allowed. For every two-periodic
complex Y of projective left A-modules of arbitrary cardinality,
L⊗_A Y is acyclic if and only if Y is contractible. Tensor acyclicity
is taken in modules over the commutative Artin base. The sincerity
condition holds for every nonsemisimple local Artin algebra and for
every self-injective Artin algebra without semisimple blocks.

Evidence: [Second-syzygy tensor detection and the self-injective endpoint](notes/2026-10-21-070745-selfinjective-canonical-endpoint-and-syzygy-tensor-detection.md).

Dependencies: none.

### 41. A core summand with bounded projective dimension gives periodic ascent

Status: proved/agent

Statement: Let (C,V) be a complete hereditary pair in finite left modules
of an Artin algebra A, with core add T and simple-envelope module M from
claim 37. Let M^(r) be obtained from M by r≥0 sequences
0→M^(j)→T_j→M^(j+1)→0, with T_j∈add T and M^(j+1)∈C.
Choose a summand T_e of T, put R=End_A(T_e)^op and F=Hom_A(T_e,−),
and let G_V be a finite extension-and-summand generator of V.
Suppose pd_R F(G_V)≤d for some integer d≥0 and M^(r) admits d+2
consecutive sequences 0→M_j→E_j→M_(j+1)→0 with M_0=M^(r),
all E_j∈add T_e and all M_j∈C. Zero support is allowed if M^(r)=0.

Let G and Γ_R be the rank-four periodic extensions of A and R, and
apply F degreewise to periodic complexes. Then
R_d={X∈C_2(V):pd_(Γ_R) F(X)≤d} is the right class of a finite
complete hereditary pair over G, with core the contractible complexes
on add T. Consequently |T|_A=s(A). The actual all-modules class
Rhat_d={X∈dw(Ind V):pd_(Γ_R) F(X)≤d} is a complete hereditary
right class with core the contractible complexes on Add T, and
Rhat_d=Ind R_d. For some finite R_*∈R_d it equals the summand closure
of Filt_ell(Add R_*), where ell is the Loewy length of G.

If r=0 and K=Hom_A(M,T_e), as a right R-module, detects contractibility
of finite periodic projective R-complexes by tensor acyclicity, then
R_d is the canonical finite class of claim 37; its canonical large class
is Rhat_d. Claim 40 supplies such detection when the second right syzygy
of R/rad R has sincere top and belongs to add K. For r>0 the theorem
constructs a successful class without identifying the original candidate.

For the minimal core coresolution of M, write I_j for its middle terms.
For a fixed nonzero support e, the hypotheses are equivalent to finiteness
of d_e=pd_R F(G_V) and existence of r with
⋃_(j=r)^(r+d_e+1) supp(I_j)⊆supp(T_e). Nonminimal envelopes cannot improve
this support condition. If C has finite type, the support sequence is
eventually periodic, so finitely many window starts suffice once d_e is
certified; no general projective-dimension decision procedure is asserted.
Universal availability is false even in finite type over every field:
a four-cycle pair defeats all finite d,r, all supports, and all nonminimal
choices of the initial simple envelopes and subsequent core envelopes.

Evidence: [Core-summand lifting and actual large density](notes/2026-10-21-073830-core-summand-periodic-lifts-with-bounded-projective-dimension.md);
[minimal windows and least bounds](notes/2026-10-21-075058-minimal-core-windows-and-eventual-support.md);
[failure for all finite bounds and late starts](notes/2026-10-21-075058-four-cycle-canonical-failure-and-finite-support-gluing.md).

Dependencies: resolving-pic:16; resolving-pic:35; resolving-pic:37; resolving-pic:39; resolving-pic:40.

### 42. Three finite pairs, core-quotient adjoints and AR rotation

Status: proved/agent

Statement: Let A be basic self-injective Artin and (C,V) a finite complete
hereditary pair with basic core T. Put p=s(A), i=|T|, B=End_A(T)^op,
H=Hom_A(T,−), let f select A⊆T, and write ν for Nakayama. The
counterpart (Y,Z)=(H(V),D Hom_A(C,T)) has common core
P0=add DT=add Bf=add D(fB), with p ambient projective-injective types.
Both Y,Z are thick under short exact sequences. Two further finite pairs are
Q=add(proj B * Z), R={W:fW∈νV}=Z^⊥1, and
P={W:fW∈C}={}^⊥1Y, S=add(Y * inj B).
Their cores have 2i−p types and contain DB and B, respectively. Moreover
Y∩Q=P∩Y=proj B, Z∩R=Z∩S=inj B, ΩQ⊆Z, Ω^(-1)S⊆Y,
Q-resdim X=pd_B X for X∈Y, and S-coresdim X=id_B X for X∈Z.
The remaining intersections are H(V∩νV) and the image of C∩ν^(-1)C
under D Hom_A(−,T). Also Q=Z iff S=Y iff i=p.

For Λ=B/BfB, the exact functor Λ⊗_B−:Q→proj Λ has object kernel Z
and Tor_n^B(Λ,Q)=0 for n>0. It is universal among exact functors
annihilating Z, equivalently the additive localization at inflations with
cokernel in Z; no equivalence with Q/[Z] or a derived quotient is asserted.
There is a split integral sequence 0→K_0(Z)→K_0(Q)→K_0(proj Λ)→0.
The last term is Z^(i−p), with section from projectives outside P0.
Its nonnegative object index is their projective-cover multiplicity vector,
vanishing exactly on Z; the extra core types have the matching unit indices.

In E=mod B/[P0], inclusion Y/[P0] has a right adjoint from special
Y-precovers, with object kernel Z/[P0]; inclusion Z/[P0] has a left
adjoint from special Z-preenvelopes, with object kernel Y/[P0]. These
adjoints are jointly conservative on objects. Ambient AR translation gives
τ:Y/[proj B]≃R/[inj B] and τ:P/[proj B]≃Z/[inj B].
The ambient stable coreflector has object kernel Q/[proj B] and commutes
with Ω; dually the costable reflector has kernel S/[inj B] and commutes
with cosyzygy. No inherited exact structure or triangulated recollement
of E is asserted.

Restriction of finitely presented contravariant functors gives two exact
Serre localizations from mod E to mod(Y/[P0]) and mod(Z/[P0]), with
fully faithful exact adjoints. Their common kernel contains a semisimple
Serre subcategory on i−p simple functors, those at the ambient B-simples
killed by f. Evaluation detects their independent Grothendieck classes.
This subcategory is not asserted to exhaust the common kernel. For every
nonzero indecomposable Λ-module N, its simple functor L_N has pd=id=2
in mod E, and Ext^n(L_N,F)=Ext^n(F,L_N)=0 for n≥2 and every F in
the common kernel. The distinguished i−p simples are mutually orthogonal
exceptional objects; their semisimple derived span has both bounded
adjoints and is killed by both singularity quotients. The quotient
coreflector and reflector invert the ambient AR maps ending and starting
at N, respectively. No deletion of this span as a finite complete module
pair, count equality, or periodic ascent follows.

Evidence: [Two-corner construction](notes/2026-10-21-072632-two-corner-transversal-pairs.md);
[exact localization and index](notes/2026-10-21-075058-transversal-pair-exact-localization-and-positive-index.md);
[complementary pair](notes/2026-10-21-082422-relative-coinduction-and-periodic-transport.md);
[core-quotient adjoints and AR rotation](notes/2026-10-21-082422-core-quotient-adjoints-and-ar-rotation.md);
[functor localizations and common Serre kernel](notes/2026-10-21-082422-stable-functor-localizations-and-common-serre-kernel.md);
[finite resolutions and admissible span](notes/2026-10-21-083339-common-kernel-simples-and-admissible-derived-span.md).

Dependencies: resolving-pic:4; resolving-pic:13; resolving-pic:39.

### 43. Ordinary acyclic periodic objects have finite core representatives

Status: proved/agent

Statement: Let (C,V) be a finite complete hereditary pair over an Artin
algebra A, with core add T, and D=D_2(V). Let P⊆D consist of finite
add T-term representatives homotopy-left-orthogonal to Ac_2(V), and let
O be the ordinary acyclic objects, without a restriction on their cycles.
Every finite ordinary acyclic Y on V fits into 0→W→Q→Y→0 with
W∈Ac_2(V), Q ordinary acyclic on add T, and cycles of Q in C.
Such Q are homotopy-left-orthogonal to Ac_2(V). Consequently P is
Hom-finite and thick, and O⊆P is fully faithfully equivalent to the
homotopy category of these ordinary acyclic core complexes. O is exactly
the object kernel of D_2(V)→D_2(mod A); full faithfulness of the
induced quotient functor is not asserted.

Taking both parities in orthogonals, P^⊥∩O=0 and P^⊥∩U_M=0 for
claim 37's canonical outer kernel U_M. Hence P^⊥=0 is necessary for
existence of any finitely complete right class in its periodic interval.
It holds whenever A∈add T, including every self-injective base pair.
If P^⊥=0, an object X has a right P-approximation exactly when X∈P,
equivalently Hom_D(−,X)|_P is finitely generated exactly then.
Such approximations can fail on a stalk retained by the successful
four-cycle component, with nonzero outer tests. Thus spanning does not
imply the admissibility needed for a smaller left component. Every
internally admissible decomposition restricts to P=⟨N,P∩U⟩; its outer
representing objects must lie in P∩U. Their universal existence is open.

For A=k[ε]/(ε²) and (C,V)=(mod A,proj A), over every field,
D_2(V)=O⊕thick(S_0(A)) is an orthogonal decomposition. Thus O has
both adjoints and its quotient is Hom-finite and classically generated.
Nevertheless the canonical outer functor is not representable on that
complement. The known successful choice U=0 is unaffected; admissibility
of O alone therefore does not give the required periodic pair.

Evidence: [Finite replacements, spanning and approximation obstruction](notes/2026-10-21-082422-ordinary-acyclic-core-replacements-and-spanning.md);
[admissible ordinary kernel and outer obstruction](notes/2026-10-21-083339-admissible-ordinary-kernel-and-outer-obstruction.md).

Dependencies: resolving-pic:37.

### 44. Polynomial syzygy relations and truncated path algebras

Status: proved/agent

Statement: If every finite module class in the rational split group modulo projectives is killed by a polynomial in syzygy nonzero at −1, then every resolving inclusion induces an isomorphism on rational exact K₀ and resolving PIC holds. For kQ/J^L over any field, L ≥ 2, PIC holds if the L-th power of the adjacency matrix has no eigenvalue one or if every cyclic strongly connected component has period coprime to L. In the latter case every resolving subcategory has a wide tail supported on a successor-closed vertex set.

Evidence: [Syzygy relations and truncated path algebras](notes/2026-11-18-094502-syzygy-relations-and-truncated-path-algebras.md).

Dependencies: resolving-pic:22, resolving-pic:26.

### 45. Finitely many torsionless types imply counting

Status: proved/agent

Statement: If the torsionless objects of a summand-closed resolving C in mod A have finite representation type, its exact K₀ is free of rank s(A). For contravariantly finite C this gives resolving PIC. In particular PIC holds over every torsionless-finite Artin algebra, including every finite truncated path algebra over any field.

Evidence: [Counting from finitely many torsionless indecomposables](notes/2026-11-18-094652-torsionless-finite-resolving-categories.md).

Dependencies: resolving-pic:22, resolving-pic:27.

### 46. Counting over nonnegatively graded algebras

Status: proved/agent

Statement: Resolving PIC holds over every finite-dimensional nonnegatively graded algebra over any field whose degree-zero algebra has finite global dimension, with arbitrary division algebras at the ambient and core vertices.

Evidence: [Arbitrary-field proof](notes/2026-11-18-095705-graded-counting-over-arbitrary-fields.md); [graded Hom rank and cyclic covers](notes/2026-11-18-095438-positive-grading-and-hom-rank.md).

Dependencies: resolving-pic:22, resolving-pic:23, resolving-pic:29.

### 47. A filtered cross-Ext criterion over Artin bases

Status: proved/agent

Statement: Let (C,V) be a finite complete hereditary pair over an Artin algebra A. Choose finite families rationally spanning their exact Grothendieck groups, with bounded radical-compatible submodule filtrations. If every cross-Ext between their associated graded modules over gr A vanishes in sufficiently high degrees, the core count is at most s(A), with equality if the Cartan matrix is nonsingular. Eventual vanishing can fail for a simple in C and a simple in V for every choice of their filtrations.

Evidence: [Filtered Euler comparison and simple tests](notes/2026-11-18-100324-filtered-euler-tests-and-simple-obstruction.md).

Dependencies: resolving-pic:22, resolving-pic:46.

### 48. Infinite free resolutions with central radical differentials

Status: proved/agent

Statement: If a member of the left class of a finite complete hereditary pair over an Artin algebra A has a free resolution with positive finite ranks in every degree and all entries in the central radical Z(A) ∩ rad A, the right class has uniformly bounded ambient injective dimension, the left exact Grothendieck group maps isomorphically to G₀(A), and PIC holds. Over an Azumaya algebra on an Artin local base the only contravariantly finite resolving subcategories are proj A and mod A.

Evidence: [Central resolutions and Azumaya blocks](notes/2026-11-18-100743-central-resolutions-and-azumaya-blocks.md).

Dependencies: resolving-pic:22.

### 49. Deleting a source and testing its radical

Status: proved/agent

Statement: For a one-point extension A=D[M] by a new source over k, let E be the restriction of a resolving C to the old support. Then K₀(C) ≅ K₀(E) ⊕ ℤ[P] with P the new projective. When C is contravariantly finite, E is contravariantly finite exactly when M has a right E-approximation. In that case the relative-injective count drops by one under deletion.

Evidence: [Source deletion and radical approximation](notes/2026-11-18-101734-deleting-a-source-and-approximating-its-radical.md).

Dependencies: resolving-pic:22.

### 50. Syzygies after successive source deletions

Status: proved/agent

Statement: If h sources are successively deleted from A leaving D, the restriction E of a contravariantly finite resolving C contains a functorially finite W containing Ω_D^h E. Resolving PIC holds after arbitrary successive one-point extensions of a self-injective algebra with periodic nonprojective indecomposables, or of a finite-dimensional local Hopf algebra with bijective antipode. If all objects of E have finite intrinsic injective dimension, E has uniformly bounded projective dimension and PIC holds for C.

Evidence: [Approximation after successive source deletions](notes/2026-11-18-102614-approximation-after-successive-source-deletions.md).

Dependencies: resolving-pic:22, resolving-pic:49.

### 51. Betti growth and regular Ext in finite syzygy type

Status: proved/agent

Statement: Over ℂ, if the syzygies of the core T use finitely many indecomposable types, the dimension of its (n+1)-st minimal projective term is bounded by a constant times a fixed-width sum of dim Ext^q(T,A) ending at n, for all large n. If Ω^h C is additively finite for some fixed h, arbitrarily long late gaps in this Ext sequence, finite pd T, and finite relative id of A are equivalent. In these cases T is classical tilting and resolving PIC holds.

Evidence: [Syzygy multiplicities and regular-module Ext](notes/2026-11-18-103534-syzygy-multiplicities-and-regular-ext.md).

Dependencies: resolving-pic:12.

### 52. Deformation invariance of the counting defect

Status: proved/agent

Statement: Over any finite free algebra on ℂ[[t]], every complete hereditary special-fiber pair lifts to a complete geometric generic pair with core generated by the rigid lift. The number of core summands minus the number of ambient simples is unchanged, even when the simple count changes. The decomposition maps of the algebra and its lifted core endomorphism algebra have isomorphic cokernels and equal kernel ranks after splitting the generic fibers.

Evidence: [Lattice pairs and both decomposition maps](notes/2026-11-18-105144-deformation-invariance-of-the-counting-defect.md); [lifting special approximations](notes/2026-11-18-103931-lifting-complete-pairs-in-algebra-deformations.md).

Dependencies: resolving-pic:3, resolving-pic:22, resolving-pic:29.

### 53. Marked lifts, openness of core counts and large characteristic

Status: proved/agent

Statement: Over a complete DVR with a finite free algebra having quotient O^p by a nilpotent ideal, every core count of a complete hereditary pair on the geometric special fiber occurs on the geometric generic fiber. In such finite locally free families on Noetherian bases the geometric existence locus for any set of core counts is open and finitely many certificate sizes suffice.

Evidence: [Lattice comparison and marked law spaces](notes/2026-12-27-105503-marked-lifts-and-large-characteristic-in-fixed-dimension.md), [certificate loci](notes/2026-11-18-104142-open-locus-of-positive-counting-defects.md).

Dependencies: resolving-pic:3, resolving-pic:22, resolving-pic:29, resolving-pic:52.

### 54. Inducing a core to a degeneration of a matrix algebra

Status: proved/agent

Statement: For a complete hereditary pair (C,V) over a finite-dimensional complex algebra A with basic core T, put E=A⋉(End_ℂ(T)/A) using the faithful action on T and square-zero multiplication. Then E satisfies PIC and has s(A) simples. The induced module E⊗_A T is Wakamatsu tilting with |T| summands. There is a four-dimensional radical-square-zero A with T=DA for which no complete hereditary pair over E has the induced module as core generator. Complete realization requires equality of the gcd of the vertex dimensions of T and the gcd of dim Hom_A(T_j,T) over its basic summands (for basic A).

Evidence: [Induced cores and the exterior-algebra obstruction](notes/2026-11-18-110101-induced-cores-on-matrix-degenerations.md); [torsion obstruction and failure of every complete realization](notes/2026-11-18-111537-torsion-obstruction-to-induced-core-goodness.md).

Dependencies: resolving-pic:29, resolving-pic:52.

### 55. Simultaneous deformations of the algebra and the core endomorphism algebra

Status: proved/agent

Statement: Over ℂ the full algebra-law schemes at A and at B=End_A(T)^op for a complete core generator T have a common pointed smooth cover on which the given bimodule stays a complete core generator.

Evidence: [Simultaneous deformations](notes/2026-11-18-111240-simultaneous-deformations-of-a-minimal-counterexample.md).

Dependencies: resolving-pic:3, resolving-pic:29, resolving-pic:52.

### 56. Exact functorial special approximations

Status: proved/agent

Statement: Let (C,V) be a complete hereditary cotorsion pair over a finite-dimensional k-algebra A and R a split finite-dimensional k-algebra. In the exact category of exact k-linear functors mod R → mod A with objectwise sequences, taking values in C and V defines a complete hereditary cotorsion pair. Both special approximation sequences can be prescribed on simple types. Its core is add{X⊗ₖHom_R(P,−) | X∈C∩V, P projective}. For R=A split this gives exact functorial special approximations of the identity.

Evidence: [Cotorsion pairs of exact functors](notes/2026-12-27-112618-cotorsion-pairs-in-categories-of-exact-functors.md), [lifting the columns over a nilpotent ideal](notes/2026-12-12-065537-exact-approximation-functors-and-morita-type.md).

Dependencies: none.

### 57. A bimodule trace formula for the counting defect

Status: proved/agent

Statement: For a complete hereditary pair (C,V) with basic core T and counterpart (Y,Z) over B=End_A(T)^op, suppose A,B split basic. There is a B–A bimodule U projective on both sides taking mod A into Y and C into proj B by tensor product, with tr on G₀(A) of T⊗_B U minus tr on K₀(proj B) of U⊗_A T equal to (s(A)−s(B))/2. This trace difference pairs the exact group of A–B bimodules in C on the left and DZ on the right with the exact group of such tensor functors, killing external products from C and DZ in the first variable and projective bimodules in the second.

Evidence: [Two traces and the external product subgroups](notes/2026-12-12-065537-trace-pairing-of-bimodules.md).

Dependencies: resolving-pic:3, resolving-pic:22, resolving-pic:56.

### 58. A corank bound on finite lists closed under adjoint approximations

Status: proved/agent

Statement: For a complete hereditary pair (C,V) with basic core T over split basic A with End_A(T) split, let F be any exact special precover functor of claim 56. Its left adjoint W takes all modules into C. Any finite list containing A and T closes under F,W and summands in one step. On the indecomposables of any such closed list the ordinary Hom-dimension matrix has rational corank at least half the absolute difference between s(A) and the number of summands of T.

Evidence: [Adjoint approximations and finite Hom matrices](notes/2026-12-12-075846-adjoint-approximations-and-finite-hom-matrices.md).

Dependencies: resolving-pic:22, resolving-pic:56, resolving-pic:57.

### 59. Lifting complete pairs across nilpotent ideals

Status: proved/agent

Statement: Let I be a nilpotent ideal of an Artin algebra S and (C,V) a complete hereditary pair over A=S/I. Suppose each layer N=Iⁿ/Iⁿ⁺¹ for n≥1 has Tor₁^A(N,C)=0 and N ⊗_A C ⊆ V. The S-modules M with M/IM in C and Tor₁^S(A,M)=0 form the left class of a complete hereditary pair. Reduction on this class is full, bijective on isoclasses and preserves and reflects the relative injectives. The counting defect is unchanged.

Evidence: [Square-zero lift and iteration](notes/2026-12-12-075846-lifting-over-nilpotent-ideals.md).

Dependencies: none.

### 60. Projective and injective column changes and graded Cartan transport

Status: proved/agent

Statement: For a complete hereditary pair (C,V) over basic complex A write P,J for its ambient projective and injective columns in dual exact bases. Square-zero extensions preserving the counts realize P↦P+LJ fixing J, or J↦J+MᵗP fixing P, for arbitrary nonnegative integral combinations L,M of outer products of classes of C-objects and V-objects respectively. Put B=End_A(T)ᵒᵖ for the basic core T. If det(C_A+t C_Aᵗ)≠0, the generator over B⋉DB transported from the radical truncations of the A⋉DA projectives by the graded equivalence has opposite endomorphism algebra of finite global dimension and graded Cartan determinant 1.

Evidence: [Changes of columns and transport](notes/2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md), [the determinant after counting](notes/2026-12-27-110111-geometric-counts-linear-actions-and-cartans.md#cartan-transport).

Dependencies: resolving-pic:3, resolving-pic:5, resolving-pic:22, resolving-pic:59, resolving-pic:107, resolving-pic:148, stable-simple-rank:48, stable-simple-rank:70.

### 61. Trace spaces on the core and the ambient injectives

Status: proved/agent

Statement: For a complete hereditary pair (C,V) over basic complex A with basic core T, take an exact special preenvelope functor E. Let L(M) be the space of functions e ↦ tr_M(m ↦ f(e ⊗ m)) on E(A) for A-maps f:E M→M, and L their sum over finite M. Then dim L(T)−dim L(DA)=(|T|−s(A))/2. The codimensions in L of L(T) and L(DA) are the respective ambient dimension-vector ranks of V and Hom_A(T,V), each minus the rank of the dimension matrix of T.

Evidence: [Evaluation, dual preenvelope and cyclic rotation](notes/2026-12-14-113207-trace-spaces-on-the-core-and-the-injectives.md).

Dependencies: resolving-pic:3, resolving-pic:22, resolving-pic:56, resolving-pic:57.

### 62. The coherent ring of splittings

Status: proved/agent

Statement: For a complete hereditary pair (C,V) over basic complex A with basic core T and exact special preenvelope η:Id→E, put S=T_A(E(A))/(η(1)−1). Then S is coherent on both sides. Its finite-dimensional left modules forget exactly onto V. Induction identifies K₀(C) with K₀ of finitely generated projectives over S and G₀(A) with G₀ of finitely presented left S-modules. The right G₀ identifies with G₀ of finite right End_A(T)^op-modules. The left Cartan map agrees with restriction of projectives to a path algebra on s(A) vertices over which S is finite projective on the left.

Evidence: [Normal words, induced presentations and the Morita equivalence](notes/2026-12-14-114848-the-ring-of-splittings-and-coherent-grothendieck-groups.md).

Dependencies: resolving-pic:3, resolving-pic:22, resolving-pic:56, resolving-pic:61.

### 63. Simultaneous splittings and the projective rank of a hereditary algebra

Status: proved/agent

Statement: Over basic complex A with a complete hereditary pair of basic core T, impose both a retraction of an exact special preenvelope and a section of an exact special precover. The algebra representing these choices is hereditary on both sides and has a finite projective bimodule resolution of length at most one. Its left modules restrict exactly to Add T. Evaluation by Hom dimensions on one lift of each indecomposable T-summand identifies its projective Grothendieck group with ℤ^{|T|}.

Evidence: [Bimodule resolution and comparison with the endpoint over the core endomorphism algebra](notes/2026-12-14-121036-two-splittings-and-the-hereditary-algebra-of-the-core.md).

Dependencies: resolving-pic:3, resolving-pic:56, resolving-pic:58, resolving-pic:61, resolving-pic:62.

### 64. Lattice pairs with split semisimple generic fiber

Status: proved/agent

Statement: For a complete hereditary pair (C,V) over basic complex A with core T, let M_j in V contain T and DA up to additive closure and put R=∏ End_ℂ(M_j). The order Λ=A+tR[[t]] admits a complete hereditary lattice pair with left class Λ⊗_A C, core generated by Λ⊗_A T and a counterpart pair over the opposite core endomorphism order. Its two exact Grothendieck groups are K₀(C) and ℤᵐ ⊕ K₀(V)/⟨[M_j]⟩, with m tests. If the tests generate K₀(V) and C_A is nonsingular the signed core map and its counterpart both have zero kernel.

Evidence: [Induction, saturation and the two lattice pairs](notes/2026-12-14-132127-split-semisimple-orders-and-the-lattice-core-kernel.md), [counting](notes/2026-12-27-104752-resolving-projective-injective-counting-in-characteristic-zero.md).

Dependencies: resolving-pic:3, resolving-pic:22, resolving-pic:148.

### 65. Two-term models and the multiplicities in minimal approximations

Status: proved/agent

Statement: For a complete hereditary pair (C,V) over basic complex A with core T, the category of arrows from V to C modulo disks on add T realizes the two-term derived window in degrees −1,0. Write W_j=(T_j→C_j^+) and L_j=(V_j^-→T_j) for minimal left and right almost-split maps in C and V. Then Hom(W_j,M[1]) and D Hom(M,L_j) in the derived category naturally give the same half-exact functor of a module M. Its dimension is the multiplicity of T_j in the minimal core envelope of the minimal C-precover of M. The joint kernel ideal on maps is nilpotent. For a triangle with minimal representatives of the ends, the rank of its connecting map on Hom(W_j,−) counts the disks on T_j in the middle of a realizing conflation.

Evidence: [Two-term comparison, connecting ranks and the multiplicity functors](notes/2026-12-14-135621-two-term-models-and-middle-core-multiplicities.md).

Dependencies: resolving-pic:3, resolving-pic:22.

### 66. Simultaneous core resolutions and alternating ranks

Status: proved/agent

Statement: For a complete hereditary pair over basic complex A with basic core T and B=End_A(T)^op there is a minimal complex Q of finite projective B–A bimodules with TQ and QT resolving the two diagonals, split over right A and left B respectively. Its terms give transposed multiplicity tables for the minimal core resolutions of the simples on left A and right B. Summing the multiplicity of each input simple in the image in degree n of its own resolution, the difference A minus right B is (|T|−s(A))/2 in degrees zero and one, alternating with each step away from that pair. The negative parts through degree zero of Q and its projective dual resolve side-projective bimodules whose two products are projective bimodules.

Evidence: [Construction, minimization and the two tails](notes/2026-12-14-135837-simultaneous-projective-bimodule-resolutions.md).

Dependencies: resolving-pic:3, resolving-pic:56, resolving-pic:57, resolving-pic:61, resolving-pic:65.

### 67. A hereditary exact structure and derived equivalence of two functor categories

Status: proved/agent

Statement: For a complete hereditary pair (C,V) in X=mod A over ℂ, let E test short exact sequences with Hom(C,−) and Hom(−,V). Then E is hereditary with enough projectives P=add(C ∪ Tr D V) and enough injectives. The finitely presented contravariant functor categories on P, X/[P] and X/[C ∪ V] have global dimensions at most three, two and two respectively, and the last two are bounded derived equivalent. The indecomposables in C or V, counted once each, give a basis of K₀(X,E).

Evidence: [Relative projectives, tilting family and two bases](notes/2026-12-14-142210-hereditary-exact-structure-and-two-additive-quotients.md), [sharper bound for the union quotient](notes/2026-12-27-130609-the-preabelian-quotient-by-a-cotorsion-pair.md).

Dependencies: resolving-pic:1, resolving-pic:3, resolving-pic:65.

### 68. Winding of the graded Cartan determinant and the bar Laplacian

Status: proved/agent

Statement: For a basic finite-dimensional complex graded algebra with vertex algebra in degree zero and finite global dimension g, the exponent of its graded Cartan determinant is up to sign the winding of a ratio of two bar pairing determinants in weight zero. If the exponent is nonzero, for every n>g with n≥2 the least nonzero singular value of 1_J⊗dₙ on weight-zero diagonal words of length n+1 is at most twice the norm of radical multiplication, for any product metric orthogonal by vertex corner and weight. Here J is the radical and dₙ the open bar differential.

Evidence: [Twisted rotation, the marked letter and two pairings](notes/2026-12-14-152412-the-graded-cartan-exponent-and-a-circle-of-bar-comparisons.md).

Dependencies: resolving-pic:60, cartan-determinant-proof:17, cartan-determinant-proof:18, cartan-determinant-proof:19, cartan-determinant-proof:20, cartan-determinant-proof:22.

### 69. One-sided shifts and the graded exponent

Status: proved/agent

Statement: For a basic ℤ-graded finite-dimensional complex algebra D of finite global dimension with vertex algebra in degree zero, there is a right-projective bimodule with a regular tail u_n D, n≥0, up to a finite projective summand, such that a u_n = u_{n+w} a for every homogeneous element a of weight w and every large n. The graded Cartan exponent equals a sum of four signed finite dimensions for any such lift. One lift whose right top is semisimple on the left suffices for vanishing.

Evidence: [Trace of the tail, the index, and reflection](notes/2026-12-14-162048-one-sided-shifts-and-hochschild-traces.md).

Dependencies: resolving-pic:60, cartan-determinant-proof:20.

### 70. A pair of degree-zero Hochschild dimensions

Status: proved/agent

Statement: For a complete hereditary pair over basic complex A let H be the cokernel functor of an exact special preenvelope, H′ its analogue chosen independently for the dual pair, and c the rank of the dimension vectors of the basic core T. Then dim HH₀(A,H)=dim L_E(T)−c. The excess over the trace on G₀ is independent of the choice, and the two excesses for H,H′ sum to (s(A)+|T|)/2−c.

Evidence: [Two Hom spaces, characters and the square](notes/2026-12-14-191645-two-hochschild-traces-of-approximation-cokernels.md), with [the corrected B-dual in the factorization](notes/2026-12-20-105312-the-dual-in-the-character-factorization.md).

Dependencies: resolving-pic:22, resolving-pic:56, resolving-pic:57, resolving-pic:61.

### 71. A character invariant under nilpotent lifts and marked deformations

Status: proved/agent

Statement: For a complete hereditary pair (C,V) over basic complex A put m(C)=dim L(E)−tr₀(E) using all finite modules for the character space of the exact preenvelope. This is independent of choices and unchanged under marked deformations and the nilpotent lifts in either orientation. The sum m(C)+m(DV) is (|T|−s(A))/2 and m(DZ)=−m(DV) for the counterpart (Y,Z). For general exact endofunctors the difference defining m can have either strict sign.

Evidence: [Formula, invariance and two examples](notes/2026-12-14-194529-the-full-character-space-and-an-invariant-of-a-resolving-class.md).

Dependencies: resolving-pic:22, resolving-pic:52, resolving-pic:56, resolving-pic:57, resolving-pic:59, resolving-pic:61, resolving-pic:70.

### 72. Cofinite projective submodules over the splitting ring

Status: proved/agent

Statement: In the complex setting of claim 62, after adding sufficiently many copies of each T_j ⊗ e_a A to the preenvelope, every finitely presented left or right S-module has a cofinite finitely generated projective submodule. Both quotients by finite-dimensional modules have split exact sequences. The additions can be chosen so the Grothendieck ranks of the two quotients differ by (|T|−s(A))/2, right minus left.

Evidence: [Cofinite kernels and the two quotient groups](notes/2026-12-14-200132-cofinite-projective-submodules-on-both-sides.md).

Dependencies: resolving-pic:56, resolving-pic:60, resolving-pic:61, resolving-pic:62.

### 73. Cycles of images requiring new approximation summands

Status: proved/agent

Statement: Over an algebraically closed field or a finite field of order greater than two, take a finite list in C containing the core. Draw X→Y for an indecomposable image of a map X→Y whose minimal C-precover has a summand outside the list. At least h=(|T|−s(A))/2 vertices must be deleted to break all cycles. When h>0 over the finite field there are h disjoint infinite paths from the core through summands of minimal precovers of proper submodules or quotients, with the choice made independently at each vertex.

Evidence: [Hom separation by images, cycles and disjoint paths](notes/2026-12-16-013136-cycles-of-images-and-approximations.md).

Dependencies: resolving-pic:22, cartan-determinant-counterexample:68.

### 74. Simple quotients force bounded upward steps

Status: proved/agent

Statement: For Artin algebras and h=(|T|−s(A))/2>0, every finite list in C containing the core has at least h outside indecomposable successors obtained by taking a simple quotient of a list member and a summand of the minimal C-precover of its kernel. The increase in length is bounded by a constant from the simple precovers. Over finite fields this forces h disjoint infinite paths and a nonzero intersection of two cones in K₀(C) over ℝ. A version with linear Hom inequalities holds over algebraically closed fields.

Evidence: [Kernel separation, exact change and cone tests](notes/2026-12-16-024251-simple-quotients-and-bounded-growth.md).

Dependencies: resolving-pic:22, resolving-pic:30, resolving-pic:73.

### 75. An upper bound from simples of the counterpart pair

Status: proved/agent

Statement: Over algebraically closed fields or finite fields of order greater than two with A and B=End_A(T)^op split, let Δ be the B-simples belonging to neither half of the counterpart pair. If |T|>s(A), there are infinitely many indecomposable B-modules up to isomorphism with socle supported on Δ, and likewise with top supported on Δ. Thus finite type for either class gives |T|≤s(A).

Evidence: [Simple tests on images and finite-type specialization](notes/2026-12-16-033917-simples-of-the-counterpart-pair.md).

Dependencies: resolving-pic:3, resolving-pic:30, resolving-pic:65, resolving-pic:73.

### 76. A pairing of all modules and exact embeddings over the other algebra

Status: proved/agent

Statement: For a basic finite-dimensional complex algebra A with complete hereditary pair (C,V) and counterpart (Y,Z) over B, a bifunctor R(M,I) on mod A × (mod B)^op has simple evaluations equal in dimension to the minimal middle multiplicities. It dualizes on exchanging the pairs and is half-exact in both variables. The functor R(M,−) realizes the exact structure of claim 67 on mod A as the extension- and summand-closure of Hom_B(−,Z) and D Hom_B(Y,−) among finitely presented contravariant functors on mod B. Evaluation at DT is inverse.

Evidence: [Composition pairings, the rank formula and essential image](notes/2026-12-16-040926-pairing-and-exact-functor-embeddings.md).

Dependencies: resolving-pic:3, resolving-pic:65, resolving-pic:67, resolving-pic:75.

### 77. Logarithmic variance of internal degrees on bar tensors

Status: proved/agent

Statement: For a split basic finite-dimensional ℤ-graded complex algebra of finite global dimension, take unit eigenvectors of the open bar Laplacians of bounded eigenvalue in lengths tending to infinity, with any product metric orthogonal by corner and degree. In every limit of position averages, the total internal degree of k consecutive letters has mean zero and variance O(log(1+k)). A nonzero graded Cartan exponent forces such eigenvectors.

Evidence: [A differentiated twist and the degree correlations](notes/2026-12-16-044126-logarithmic-variance-of-internal-degrees.md).

Dependencies: resolving-pic:60, resolving-pic:68, cartan-determinant-proof:18, cartan-determinant-proof:19.

### 78. A trace map across the two approximations

Status: proved/agent

Statement: In the setting of claim 70 let G be the kernel functor of the exact special precover giving H′=D(G DA). A class of A-linear maps G DA→H modulo commutators with the right actions factors through add T and induces by precomposition a map Z(G DA)→HH₀(A,H) of rank (|T|−s(A))/2+rank C_A−c. Here Z takes central vectors. The class vanishes after every additive linear test to finite vector spaces exact on C or on V.

Evidence: [Rank computation, the class and its additive tests](notes/2026-12-16-061331-a-trace-map-across-the-two-approximations.md).

Dependencies: resolving-pic:56, resolving-pic:60, resolving-pic:61, resolving-pic:70.

### 79. Restricting Hom relations by relative extensions

Status: proved/agent

Statement: For a complete hereditary pair over any Artin algebra, |T|>s(A) forces infinitely many indecomposable X in C with Ext¹(X,M)=0 for any fixed rigid M in C. More generally the obstruction persists through a finite succession of tests by extensions that split on pullback from prescribed modules, with targets in the preceding class and vanishing on themselves. It can also be restricted to objects generated by the core when the targets lie there and the pullback tests include T.

Evidence: [Finite enlargement, separation and factorization](notes/2026-12-16-065356-extensions-and-support-of-hom-relations.md).

Dependencies: resolving-pic:22.

### 80. Images from syzygies to the radical of the core

Status: proved/agent

Statement: For a complete hereditary pair over an Artin algebra let G be the sum of the minimal C-precovers of the simples and L the nonprojective part of ΩG. If |T|>s(A), infinitely many pairwise nonisomorphic indecomposables in C are images of matrices over rad_C^∞(L,T), hence quotients of sums of L and submodules of sums of rad T. Regardless of the counts, on C-objects X without core summands the length of X is bounded by a fixed multiple of the length of Ext¹(G,X).

Evidence: [Syzygy detection, images and universal extensions](notes/2026-12-16-093323-syzygy-images-in-the-radical-of-the-core.md).

Dependencies: resolving-pic:29, resolving-pic:79.

### 81. Persistent Hom relations on relative syzygies

Status: proved/agent

Statement: For a complete hereditary pair over an Artin algebra suppose h=(|T|−s(A))/2>0. Fix H in C with A in add H. Among kernels of right add H-approximations in C, even after finitely many exclusions, every sufficiently large finite list under inclusion has a Hom-length matrix of nullity at least h. These kernels X are exactly the C-objects for which every map X→T factors through add H and every nonzero class of Ext¹(H,X) survives pushout to H along some X→H. In claim 80, enlarging the source to the nonprojective part of Ω(G⊕T) allows first syzygies of C-objects as the images and A as the matrix target.

Evidence: [Elimination, relative approximations and extension detection](notes/2026-12-16-101142-persistent-hom-relations-on-relative-syzygies.md).

Dependencies: resolving-pic:1, resolving-pic:79, resolving-pic:80.

### 82. Torsion and extension detection on the same Hom relations

Status: proved/agent

Statement: For a complete hereditary pair over an Artin algebra with h=(|T|−s(A))/2>0, fix H in C generating T and a torsion class U containing H and the kernel of its minimal right approximation of T. In C∩U where maps K→T factor through add H and maps K→H jointly detect Ext¹(H,K) by pushout, every sufficiently large finite list under inclusion carries h independent left Hom relations of zero class over ℚ. This permits finite exclusions, ambient tests and successive extension tests with pushout to H imposed. The relations also persist on H-generated X in C whose minimal right add H-approximation has kernel in U and gives a left add H-approximation of that kernel.

Evidence: [Finite elimination on the quotients of the kernels, two-sided tests and transfer](notes/2026-12-23-011429-torsion-and-extension-detection-on-hom-relations.md), [generation of T and the extra factorization condition](notes/2026-12-23-021803-generation-and-the-two-hom-restrictions.md).

Dependencies: resolving-pic:79.

### 83. Simultaneous detection of simple extensions by the right class

Status: proved/agent

Statement: Let A be finite as a set with a complete hereditary pair and h=(|T|−s(A))/2>0. Fix L in C generating T. There are finite lists in C generated by L, with h independent left Hom relations of zero class, on which every nonzero extension by any simple survives pullback from L or V. Arbitrary finite tests and exclusions are allowed. For L=T the kernels K of minimal core covers T₀→X on such a list satisfy K∩(rad A)T₀ ⊆ (rad A)K + tr_T K and can carry the transferred relations of claim 82.

Evidence: [Bounded quotients, detection and the two kernel tests](notes/2026-12-20-055029-simple-extension-detection-on-quotients.md).

Dependencies: resolving-pic:1, resolving-pic:79, resolving-pic:82.

### 84. Stable reflection and right Hom relations on torsionless modules

Status: proved/agent

Statement: Let A and End_A(T) be split basic for a complete hereditary pair with p=s(A)>i=|T|. The left adjoint W of an exact special precover induces the reflection to C modulo projectives. Finite lists containing the projectives and closed under W have ordinary Hom corank at least (p−i)/2. Over a finite field, after arbitrary finite exclusions, every sufficiently large finite list of torsionless C-objects under inclusion has (p−i)/2 independent rational right Hom relations of zero class, with arbitrary additional finite tests.

Evidence: [Stable reflection and quotients in the common kernel](notes/2026-12-20-104312-stable-reflection-and-torsionless-right-relations.md).

Dependencies: resolving-pic:22, resolving-pic:56, resolving-pic:58, resolving-pic:79.

### 85. Left Hom relations on lists closed under minimal preenvelopes

Status: proved/agent

Statement: Over an Artin algebra with a complete hereditary pair and b=(|T|−s(A))/2>0, every finite list containing T and closed under minimal V-preenvelopes admits b independent rational left Hom relations. The weighted preenvelopes cancel in the split group of V after adding core terms and the corresponding cokernels cancel in K₀(C) with the same correction. Persistence on preenvelope-closed lists permits the successive tests of claim 79 starting from all modules with targets in V.

Evidence: [Arrow description and preservation of the elimination](notes/2026-12-20-104312-left-relations-and-minimal-preenvelopes.md).

Dependencies: resolving-pic:22, resolving-pic:79.

### 86. Hom relations on images over a trace ideal

Status: proved/agent

Statement: Over a finite field suppose h=(|T|−s(A))/2>0 for a complete hereditary pair. Let U be the sum of the inverse Auslander–Reiten translates of the kernels of special precovers of the simples, with projective summands omitted, and I=tr_U A ⊆ rad A. There are finite lists of images of maps between sums of IT carrying h independent left Hom relations satisfying the two equations of claim 85 and arbitrary extra tests embeddable in sums of T. With only generation by IT one may use arbitrary ambient tests and exclusions.

Evidence: [Trace identity, decreasing integer and finite closure](notes/2026-12-20-135720-hom-relations-on-images-over-a-trace-ideal.md).

Dependencies: resolving-pic:79, resolving-pic:85.

### 87. Left Hom relations with a finite family of relative projectives

Status: proved/agent

Statement: For an Artin algebra with a complete hereditary pair, let H in C contain A up to additive closure, K denote kernel of minimal right add H-approximation and U consist of modules whose maps to C factor through add H. Let Q consist of X whose nonzero extensions by C survive pullback from H. The exact rank of C for sequences preserved by Hom(H,−) is (s(A)+|T|)/2+|H|−s(A). If b=(s(A)−|T|)/2>0, every sufficiently large finite list under inclusion in Q or add(H ∪ K(Q)) has b independent rational left Hom relations vanishing on C, with arbitrary finite tests and exclusions. This also holds on U, optionally imposing either or both of embedding into sums of H and membership in the torsion class generated by K(C). Over a finite ring there are lists in Q or U with the respective relations where nonzero extensions by simples survive pullback from C or K(C), respectively.

Evidence: [First perpendicular, syzygies and torsion elimination](notes/2026-12-23-022100-left-relations-from-the-first-perpendicular.md), [relative rank, approximations and simple tests](notes/2026-12-23-050229-left-hom-relations-with-relative-projectives.md).

Dependencies: resolving-pic:1, resolving-pic:22, resolving-pic:67, resolving-pic:79, resolving-pic:82, resolving-pic:83.

### 88. A defining-characteristic limit for the two image ranks

Status: proved/agent

Statement: For split basic A over a field of order q and modules P,Q with all simples in top P and soc Q, the unnormalized sum of z to the rank over maps P^m→Q^n converges in the defining characteristic's adic topology to (∏_{j≥0}(1−q^j z))^s(A) as m,n tend independently to infinity. For a complete hereditary pair with split basic A and B=End_A(T)^op, two nilpotent lifts preserving both counts give joint generating series for ranks of f:T^m→T^n and Hom_A(T,f) with limiting orders s(A) and s(B) at 1 in the two marginals. The joint limit is determined by and recovers the multiplicities in T/((rad A)T+T(rad B)) for the lifted pair.

Evidence: [Möbius inversion, convergence on bounded disks and the joint incidence series](notes/2026-12-23-025819-defining-characteristic-limits-of-two-image-ranks.md).

Dependencies: resolving-pic:59.

### 89. Additive maxima on the transported generator

Status: proved/agent

Statement: Let F:Λ-mod→Γ-mod be a stable equivalence of Morita type between split basic selfinjective algebras. Let W be a basic Γ-generator. If the maximum of a real weight on submodules of Hom(W,M) over End(W)ᵒᵖ equals bᵗd(M) for a fixed b>0 whenever M is a Γ-projective or an image of a Λ-simple, the weights are b on projective labels and zero elsewhere. The summed projective filtration defects near these weights are the support function of a polytope on the nonprojective labels containing zero in its interior. For the generator in claim 60 it is a translated product of scaled simplices.

Evidence: [Recognition, finite tests and submodule polytopes](notes/2026-12-23-073215-additive-maxima-on-a-transported-generator.md).

Dependencies: resolving-pic:60.

### 90. A rigid first perpendicular preserves the discrepancy

Status: proved/agent

Statement: In a contravariantly finite resolving C over a finite-dimensional algebra over a field, take rigid M in C and let n count distinct nonprojective summands of ΩM. The first right perpendicular to M in C with inherited conflations has a contravariantly finite resolving realization. Its projective and injective counts both increase by n. Its exact K₀ identifies with that of C for conflations preserved by Hom(ΩM,−). In a counterexample minimizing the total number of noncommon boundary types, the nonprojective injectives can be matched to distinct nonprojective syzygy summands whose relative AR translates are nonprojective, and dually for projectives.

Evidence: [Perpendicular category, rank and matchings](notes/2026-12-26-110250-rigid-perpendicular-and-boundary-matchings.md).

Dependencies: resolving-pic:4, resolving-pic:22, resolving-pic:87.

### 91. Square-zero traces of projective presentations

Status: proved/agent

Statement: Over basic complex A take the exact special preenvelope with cokernel H as in claim 70. The complexified exact group of C modulo the span of projectives embeds in HH₀(A,H) by the diagonal sums of square-zero matrices in the tensor algebra of H. All ordinary H-characters annihilate this image. It lifts to HH_(n−1)(A,Hⁿ) for every n≥2. For nonsingular Cartan it equals the image of claim 78. The direct summand test between image and kernel at step n of the canonical construction for X in C holds exactly for pd X≤n.

Evidence: [Trace construction, character identity and splitting test](notes/2026-12-26-110414-square-zero-traces-from-projective-presentations.md).

Dependencies: resolving-pic:22, resolving-pic:56, resolving-pic:70, resolving-pic:78.

### 92. Simple approximation tests and deletion of vertices

Status: proved/agent

Statement: For basic Artin A choose epimorphisms Fᵢ→Sᵢ onto the simples with kernels Gᵢ. They are special precovers in a complete hereditary pair exactly when Ext¹ and Ext² from ⊕Fᵢ to ⊕Gᵢ vanish. This determines the pair. Given also special preenvelopes Sᵢ→Eᵢ, the domains of special precovers of the Eᵢ together generate the core additively. For retained idempotent e, if every deleted simple S belongs to C and Ext²(C,S)=0, then eC is contravariantly finite resolving over eAe, its exact K₀ is the quotient by the deleted simple classes, and the counting defect is preserved.

Evidence: [One-sided and symmetric tests, core formula and deletion](notes/2026-12-26-110518-simple-approximations-and-deleting-core-simples.md).

Dependencies: resolving-pic:22, resolving-pic:29.

### 93. A graded quotient criterion for constant Cartan determinant

Status: proved/agent

Statement: Over a nonnegatively graded finite-dimensional complex algebra take finitely many graded modules remaining distinct indecomposables ungraded. Suppose their endomorphism algebra has finite global dimension. If their additive closure with shifts is closed under X↦X/⟨X_(<d)⟩ for every degree cut d, its graded Cartan determinant is constant. In claim 60 one can close finite lists simultaneously on both sides under these quotients and stable transport up to shifts, retaining finitely many labels. Preservation of finite global dimension is open.

Evidence: [Restriction of representables and simultaneous closure](notes/2026-12-26-110638-quotients-at-a-grading-cut.md).

Dependencies: resolving-pic:56, resolving-pic:60, resolving-pic:69.

### 94. Graded rank obstruction for a selfinjective base

Status: proved/agent

Statement: For a complete hereditary pair over basic selfinjective complex A with graded core T over a nonnegative grading, the generic rank of the graded Hom matrix of T exceeds the generic rank of the matrix of graded dimension columns by (|T|−s(A))/2. Over a periodic trivial extension of a basic algebra whose Cartan matrix has equal left and right kernels, the regular module plus a nonempty family of degree-zero stalks with identity Hom matrix cannot be the basic core.

Evidence: [Cyclic ranks and the five-layer candidate](notes/2026-12-26-111027-rank-test-for-added-stalks.md).

Dependencies: resolving-pic:22, resolving-pic:23, resolving-pic:46, resolving-pic:71.

### 95. Endomorphism dimension from one epimorphism

Status: proved/agent

Statement: Over a basic finite-dimensional algebra A over an algebraically closed field with nonsingular projective Cartan matrix D, take 0→G→F→A/rad A→0 and M with Ext¹(F,G)=Ext²(F,G)=Ext¹(M,G)=Ext¹(F,M)=0. If v is the composition column of M then dim End_A(M)=vᵗD⁻¹v. If m is prime to det D and divides every entry of v, then m² divides dim End_A(M).

Evidence: [Decomposing the epimorphism](notes/2026-12-26-111259-a-parity-test-with-one-epimorphism.md#splitting-up-the-epimorphism), [the dimension formula](notes/2026-12-27-110111-geometric-counts-linear-actions-and-cartans.md#one-epimorphism-and-a-divisibility-test), [all characteristics](notes/2026-12-27-114214-a-characteristic-free-adjoint-trace-theorem-and-resolving-counting.md).

Dependencies: resolving-pic:22, resolving-pic:92, resolving-pic:148.

### 96. Restriction to projectives over a Morita-equivalent subalgebra

Status: proved/agent

Statement: Let R⊂D be a unital inclusion of finite-dimensional algebras with D/R projective as a left R-module. Write U for restriction, G=Hom_R(D,−), L=UG and K=Hom_R(D/R,−). If KL takes values in projectives, the D-modules restricting to R-projectives form a contravariantly finite resolving class with core add GR. Then |GR|_D−s(D) equals twice the difference between the traces of L on projective and ordinary Grothendieck groups, in that order. Over an algebraically closed field every signed discrepancy occurs in this form with R and D Morita equivalent. If K itself takes values in projectives, the discrepancy is zero over any field.

Evidence: [Inclusion and trace formulas](notes/2026-12-26-113923-restriction-to-projectives-over-a-morita-equivalent-subalgebra.md), [count comparison via two adjoints](notes/2026-12-26-113919-a-dense-exact-functor-with-two-adjoints.md).

Dependencies: resolving-pic:22, resolving-pic:56, resolving-pic:58.

### 97. The discrepancy under finite changes and additive quotients

Status: proved/agent

Statement: Let E be an idempotent-complete exact category over a field with finite projective generator and underlying dualizing k-variety. The additive quotient E/[U] by maps through add U for any object U determines the injective count minus the projective count. Deleting finitely many indecomposable types from E, or adjoining finitely many modules to a functorially finite full realization in a module category, gives a full additive subcategory admitting an exact structure of the indicated kind with the same discrepancy.

Evidence: [Finite changes](notes/2026-12-26-115644-discrepancy-under-finite-additive-changes.md), [recovery from the quotient](notes/2026-12-26-115644-stable-quotients-and-first-syzygies.md#an-invariant-of-additive-quotients).

Dependencies: resolving-pic:4, resolving-pic:25.

### 98. The discrepancy on first syzygies

Status: proved/agent

Statement: For contravariantly finite resolving C over a finite-dimensional algebra A over a field, D=add(A∪ΩC) is functorially finite in mod A. With sequences preserved by Hom(−,A), D admits a contravariantly finite resolving realization with the same injective count minus projective count as C. After deleting projectives the remaining modules are annihilated by J^(l−1) for J=rad A and J^l=0.

Evidence: [Equivalence with a quotient of the left perpendicular](notes/2026-12-26-115644-stable-quotients-and-first-syzygies.md#the-whole-first-syzygy-category).

Dependencies: resolving-pic:90, resolving-pic:97.

### 99. Separating the top and socle preserves the discrepancy

Status: proved/agent

Statement: Over a basic finite-dimensional algebra A over an algebraically closed field with radical J, send each M in a contravariantly finite resolving C to the triple (M/soc M, JM, multiplication) over the triangular algebra with diagonal A/{a:Ja=0}, A/{a:aJ=0} and lower left bimodule J. The full additive image is extension closed and functorially finite, with a finite projective generator and the original discrepancy for the inherited exact structure.

Evidence: [Reconstruction, extension lifting and projectives](notes/2026-12-26-122454-separation-of-top-and-socle.md).

Dependencies: resolving-pic:4, resolving-pic:97.

### 100. Tops and semibricks of minimal simple precovers

Status: proved/agent

Statement: For contravariantly finite resolving C over an Artin algebra A let M be the basic sum of the indecomposable summands of the minimal C-precovers of all simples, H(X,M) the space of maps induced on tops, and Γ=H(M,M). The relative injective count is at most s(A) if Γ has nonsingular Cartan and every nonzero minimal syzygy X of a C-object has a nonzero projective Γ-submodule in H(X,M). This applies when Γ is semisimple, in particular if every summand of M has simple top. Over a field, if the nonprojective summands of M form a semibrick, equality holds.

Evidence: [Syzygy tops](notes/2026-12-26-122454-radical-maps-on-tops-of-precovers.md), [simple tops](notes/2026-12-26-122454-simple-tops-of-precover-summands.md), [semibrick equality](notes/2026-12-26-122454-semibricks-of-nonprojective-simple-approximations.md).

Dependencies: resolving-pic:22, resolving-pic:92.

### 101. Periodic support of a graded Cartan exponent

Status: proved/agent

Statement: Let D be split basic finite-dimensional of finite global dimension, with integer grading and degree-zero vertices. In the path category identifying the terms in each homogeneous relation, a nonzero graded Cartan exponent requires a cyclic class L with L^(m^r)=L for each m>0 and some r>0 depending on m. Its actual factorizations into a radical degree and a degree with nonzero Tor Euler coefficient contain a rotation cycle with nonzero total shift. Each sufficiently large prime permutes the classes with nonzero weight-zero logarithmic derivative coefficient by taking powers, preserving those coefficients.

Evidence: [Integral category algebra, Frobenius and the finite graph](notes/2026-12-26-122454-periodic-support-of-a-graded-cartan-exponent.md), [idempotent and all positive powers](notes/2026-12-26-124637-all-power-periodicity-of-a-cartan-current.md).

Dependencies: none.

### 102. Disjoint infinite paths of pairwise rigid modules

Status: proved/agent

Statement: In an idempotent-complete dualizing exact category over a field with finite projective generator, an excess d>0 of injective types over projective types forces d disjoint infinite paths starting at injectives. The union of the paths and the injectives is pairwise Ext¹-orthogonal. Each successor Y of X is a summand of τΩX with Ext²(X,Y)≠0. A count difference of either sign for a complete hereditary pair over a finite-dimensional algebra requires an infinite pairwise rigid family in each half.

Evidence: [Iteration and simultaneous matching](notes/2026-12-26-122535-disjoint-paths-of-pairwise-rigid-modules.md).

Dependencies: resolving-pic:4, resolving-pic:90.

### 103. Deleting vertices whose simples belong to the right class

Status: proved/agent

Statement: Let (C,V) be a complete hereditary pair over a basic finite-dimensional algebra A over a field, T its basic core, e a sum of primitive idempotents and B=eAe. Suppose mod(A/AeA)⊆V. With the exact sequences preserved by Hom_B(eA,−), the full image eV is functorially finite and admits a resolving realization of the same discrepancy as V. Its projective and injective counts are |eT|=|T|+n−s(A/AeA) and s(B)+n respectively, where n counts distinct summands outside add T of a minimal left V-approximation of Ae⊗_B eA.

Evidence: [Restriction, the proper structure and the two counts](notes/2026-12-26-124637-deletion-with-proper-exact-structure.md).

Dependencies: resolving-pic:4, resolving-pic:22.

### 104. Descent by correcting individual maps to precover summands

Status: proved/agent

Statement: For a complete hereditary pair (C,V) over an algebraically closed field, let M be the basic sum of summands of the minimal C-precovers of simples. For each summand Mᵢ outside V let Uᵢ be the common kernel on its top of all radical maps Mᵢ→M. Choose a map Dᵢ→Mᵢ from C inducing an isomorphism on tops onto a complement of Uᵢ. If some V₀ in V satisfies dim Hom(Mᵢ,V₀)>dim Hom(Dᵢ,V₀) for every such i, the relative injective count in C is at most s(A). More generally it suffices that the associated descent on first syzygies can always terminate.

Evidence: [One-map construction and independent relations](notes/2026-12-26-124637-one-map-descent-for-syzygies.md), [simultaneous construction with projective corrections](notes/2026-12-26-124637-projective-correction-on-precovers.md).

Dependencies: resolving-pic:22, resolving-pic:92.

### 105. Vanishing of the bimodule pairing by a one-sided filtration

Status: proved/agent

Statement: Use the split pair and bimodule classes of claim 57, with variables W,U. If (UW)ⁿU has finite projective dimension as a B–A bimodule for some n≥1, then tr₀(WU)=trₚ(UW). In particular this holds if W is a summand of a bimodule filtered by X⊗ₖL with X in C and L any right B-module, or dually by L⊗ₖX with X in DZ and L any left A-module. Either filtration of length l>0 bounds the bimodule projective dimension of UWU by l−1.

Evidence: [Trace on the kernel and cokernel, and a filtered complex](notes/2026-12-26-131624-two-traces-under-a-one-sided-filtration.md).

Dependencies: resolving-pic:22, resolving-pic:57.

### 106. External products with the counterpart pair

Status: proved/agent

Statement: Let (C,V) over basic A with core T and (Y,Z) over B=End_A(T)ᵒᵖ be counterpart pairs over an algebraically closed field. Put p=s(A), i=s(B). A complete hereditary pair over A⊗ₖB containing C⊗Y on the left and V⊗Z on the right has at least pi+(i−p)²/2 core types. These inclusions can be incompatible even for the dual numbers. If the Cartan of A is nonsingular it suffices for the bound to have T⊗B on the left and T⊗DB on the right.

Evidence: [External pairing, core functors and the dual-number obstruction](notes/2026-12-26-131624-a-pair-and-its-counterpart-on-an-external-product.md).

Dependencies: resolving-pic:3, resolving-pic:22.

### 107. Congruence of the counterpart Cartan and stable equivalence of the pencils

Status: proved/agent

Statement: For a split basic complete hereditary pair with split core endomorphism algebra, put p=s(A), i=|T| and h=(i−p)/2. The pencils C_A+tC_Aᵗ and C_B+tC_Bᵗ are equivalent after stabilization over ℤ[t,t⁻¹], with the second determinant equal to (−t)^h times the first. Over any coefficient field where C_A has equal left and right kernels, let d be its rank and c the rank of the ambient composition columns of T. Then 0≤c−d≤h and C_B is congruent to the nonsingular part of C_A plus nilpotent Jordan blocks of sizes 1,2,3 with multiplicities p−c,h−c+d,c−d.

Evidence: [The restricted form and the two complementary minors](notes/2026-12-26-134205-congruences-for-the-two-cartans.md).

Dependencies: resolving-pic:22.

### 109. An exact lift of the heart into modules

Status: proved/agent

Statement: For a split basic finite-dimensional selfinjective A, the inclusion of the finite heart of claim 17 into the stable category lifts to an exact functor X into mod A with values in C and νX in V. For L,M in its image the evaluation Hom_A(L,A)⊗_A M→Hom_A(L,M) is injective with cokernel the heart Hom, and the corresponding higher Tor groups vanish. If the stable core has no negative self-Hom, the resulting bounded derived realization is fully faithful.

Evidence: [Construction via the special precover and evaluation on injectives](notes/2026-12-26-134205-an-exact-module-lift-of-the-finite-heart.md).

Dependencies: resolving-pic:17, resolving-pic:56.

### 110. Two corner descriptions of the restriction construction

Status: proved/agent

Statement: Over an algebraically closed field take a finite basic N in C containing A and T up to summands. On modules over End_A(N) the exact precover and its left adjoint induce two complete hereditary pairs by precomposition. Their respective right and left classes are given by dual evaluation at A in C and at T in the counterpart right class. The induced adjunction restricts to these classes, preserves both boundaries and identifies their quotients by projective-injectives. Both discrepancies are s(A)−|T|, and their common boundary counts are |T| and s(A) respectively.

Evidence: [Corners, common objects and the restricted adjunction](notes/2026-12-26-134205-two-corners-of-the-restriction-construction.md).

Dependencies: resolving-pic:3, resolving-pic:39, resolving-pic:58, resolving-pic:96.

### 111. A Bott index formula for the graded exponent

Status: proved/agent

Statement: For D as in claim 77 with graded determinant ±u^e, in every sufficiently large length n there are explicit operators U,T on the weight-zero diagonal open bar boundaries, U unitary and T uniformly invertible and bounded, with ‖UT−TU‖=O(log²(n)/√n) and tr log(U⁻¹TUT⁻¹)/(2πi)=(−1)ⁿe using the branch near the identity.

Evidence: [The compressed prefix operator and the endpoint of the conjugation](notes/2026-12-26-135456-a-bott-index-of-the-bar-boundaries.md).

Dependencies: resolving-pic:60, resolving-pic:68, resolving-pic:77, cartan-determinant-proof:18.

### 112. The half-line of transported generators

Status: proved/agent

Statement: Over ℂ one may choose a finite graded generator in the transport construction of claim 60 so that on the transported list of shifts ≥0 the contravariant singularity category is equivalent to D_sg(C). Only the original Γ-projectives in grade zero can support contravariant simples of infinite projective dimension, and only the stalk summands of DT there can do so for covariant simples. For a B-simple with special Z-preenvelope Zⱼ the corresponding exceptional contravariant simple has high projective multiplicities given by the resolution of Hom_B(DT,Zⱼ) over A.

Evidence: [The two boundaries, high projective multiplicities and equivalence](notes/2026-12-26-135456-the-half-line-and-its-exceptional-simples.md).

Dependencies: resolving-pic:3, resolving-pic:19, resolving-pic:56, resolving-pic:60, resolving-pic:66, resolving-pic:93, stable-simple-rank:70.

### 113. Finite right classes by restriction along a split square-zero extension

Status: proved/agent

Statement: For a complete hereditary pair (C,V) of finite Artin modules and a split square-zero extension A⋉I with Tor₁ᴬ(I,C)=0, modules restricting into V give a complete hereditary right class iff iterating X↦I⊗_A coker(X→V_X) for minimal special V-preenvelopes terminates on every simple. Then termination is uniform, reduction identifies the left exact Grothendieck groups and the discrepancy is preserved. For finite two-periodic complexes, the degreewise V right class works iff C has finite exact global dimension, and dually for the degreewise C left class.

Evidence: [Square-zero iteration](notes/2026-12-26-140452-restriction-for-square-zero-extensions.md).

Dependencies: resolving-pic:22, resolving-pic:92.

### 114. Restriction from a nonnegatively graded extension

Status: proved/agent

Statement: For a finite-dimensional algebra S over a field, graded in degrees ≥0 with S₀=A and J=S_{>0}, assume Tor₁ᴬ(S,C)=0. Modules restricting into V form a complete hereditary right class iff the graded recursion of special preenvelopes using (J⊗_S M_{<j})_j terminates on every simple. In this case reduction identifies the left exact Grothendieck groups and preserves discrepancy. If all positive layers except d take C to V, the test is the square-zero test for S_d. For S associated graded of a filtered split semisimple algebra this last hypothesis forces finite exact global dimension of C whenever the restriction pair exists.

Evidence: [Graded construction](notes/2026-12-26-143623-graded-restriction-to-the-right-class.md) and [restrictions on the layers](notes/2026-12-26-143623-constraints-on-positive-layers.md).

Dependencies: resolving-pic:22, resolving-pic:92, resolving-pic:113.

### 115. Two complementary cores and a cotorsion triple

Status: proved/agent

Statement: For a finite-dimensional algebra over a field and core T with B=End_A(T)ᵒᵖ, put Λ=(A×B)⋉(T⊕DT) with off-diagonal ideal. The two unit idempotents g of A and B in Λ each give a complete hereditary core Λg⊕D(gΛ) with disjoint lists of summands, hence discrepancies s(A)−s(B) and s(B)−s(A). Inducing the product of the original and counterpart resolving classes gives the thick middle class of a complete hereditary cotorsion triple. For any split pair with ambient Cartan D and split core algebra the core count is at least s(A)−2(dim ker D−dim(ker D∩ker Dᵗ)) over every coefficient field.

Evidence: [Alternating induction, the two pairs and the Cartan bound](notes/2026-12-26-143623-a-cotorsion-triple-and-two-complementary-cores.md).

Dependencies: resolving-pic:3, resolving-pic:22, resolving-pic:59, resolving-pic:107.

### 116. One acyclic ambient algebra and one Kronecker brick

Status: proved/agent

Statement: There is a fixed quadratic three-vertex complex algebra of radical cube zero and global dimension ≤2 whose universal localizations at one map of finite projectives realize, up to matrix algebras, the complexifications of all finitely presented rational algebras. Every finite-dimensional complex algebra also has its module category as a functorially finite full exact subcategory of the three-arrow Kronecker category, closed under epimorphism kernels and extensions for the exact structure tested by Hom(H,−) for a brick H depending on the algebra.

Evidence: [Inverting one map of projectives](notes/2026-12-26-152302-a-fixed-three-vertex-localization.md) and [the hereditary variant](notes/2026-12-26-152302-a-fixed-three-vertex-localization.md#a-hereditary-variant-with-one-brick-testing-exactness).

Dependencies: none.

### 117. Proper deletion to the endomorphism algebra of one syzygy

Status: proved/agent

Statement: For C over a basic finite-dimensional algebra, let F sum the minimal simple precovers and M=Ωτ_C⁻¹F, ignoring injective inputs and retaining all summands of the syzygy. M generates each minimal first syzygy of an object of C by an epimorphism. In the proper resolving realization using A⊕M, every old simple label outside add M belongs to the right class, so proper deletion leaves just the corner at M.

Evidence: [Detection and deletion](notes/2026-12-26-152328-deletion-down-to-a-single-syzygy.md).

Dependencies: resolving-pic:81, resolving-pic:103.

### 118. Openness of prescribed pair membership

Status: proved/agent

Statement: Over a Noetherian scheme take a finite locally free algebra with split vertex quotient by a nilpotent ideal, and two modules M,N locally free of finite rank on the base. Existence in the geometric fiber of a complete hereditary pair (C,V) with M in C and N in V is open, including in mixed characteristic.

Evidence: [Lifting the top row of an action](notes/2026-12-26-154008-openness-of-pair-membership.md).

Dependencies: resolving-pic:92.

### 119. The minimal ordinary generator and all ordinary relations on first syzygies

Status: proved/agent

Statement: For a finite-dimensional algebra over a field let F₁ consist of the minimal first syzygies from C with all summands. With all ordinary short exact relations its group is free of rank m+(|T|−s(A))/2, where m counts the types in the minimal ordinary generator. Over a basic algebra over an algebraically closed field this generator is M=Ωτ_C⁻¹F up to additive closure, with F the sum of minimal simple precovers and translation omitting injectives. With full multiplicities, top M is the right regular module of E=End(F)/[T], and the image of End(M) on top M is E.

Evidence: [Ordinary relations](notes/2026-12-26-162320-ordinary-relations-on-first-syzygies.md) and [the top action](notes/2026-12-26-162325-the-minimal-ordinary-generator-of-the-syzygies.md).

Dependencies: resolving-pic:22, resolving-pic:97, resolving-pic:98, resolving-pic:117.

### 120. A resolving realization from the minimal ordinary generator

Status: proved/agent

Statement: In the algebraically closed setup of claim 119 let R=End_A(M)ᵒᵖ. The modules Z with M⊗_R Z in C form a resolving class U with exact K₀ of rank s(R)+(|T|−s(A))/2. It is contravariantly finite exactly when the C-objects generated by M are contravariantly finite, in which case the discrepancy is unchanged. Vanishing on tops for radical maps in add T suffices. A triangular enlargement adding one to each count gives this vanishing and a common simple top for every core summand.

Evidence: [Tensor induction, approximation and one new vertex](notes/2026-12-26-162548-resolving-over-the-syzygy-generator.md).

Dependencies: resolving-pic:22, resolving-pic:59, resolving-pic:117, resolving-pic:119.

### 121. A geometric sum test and the four folded marks

Status: proved/agent

Statement: In the crossed extension with minimal model B⊕U[1] and ternary product η, take a scalar mark with unique positive Ext in degree three of dimension one over B. Suppose U⊗ᴸ_B− fixes the mark with scalar q on the third extension and η acts nontrivially. Over the crossed algebra the positive self-extensions have dimension one in degrees 2r,2r+1 for r>0 with 1+q+⋯+q^(r−1)=0, and vanish otherwise. Over an algebraically closed field no individual mark in the 204-dimensional construction lies in a complete hereditary core.

Evidence: [The bar calculation and exclusion](notes/2026-12-26-163952-geometric-sums-for-twisted-spherical-modules.md) and [varying the pushforward](notes/2026-12-26-163946-deforming-the-derivative-of-the-folded-construction.md).

Dependencies: resolving-pic:118, self-orthogonal-pathologies:5.

### 122. Reduced Hochschild and cyclic homology across the pair

Status: proved/agent

Statement: For basic complex A and B=End_A(T)ᵒᵖ the Hochschild and cyclic homology groups reduced by the vertex quotients agree in all degrees compatibly with Connes’ sequence. The positive Hochschild groups split into two common summands from the approximation bimodules. In particular dim HH₀(B)−dim HH₀(A) and every even cyclic dimension difference equal s(B)−s(A).

Evidence: [Rotation, common mixed complexes and periodic acyclicity](notes/2026-12-26-164012-reduced-hochschild-and-cyclic-comparison.md).

Dependencies: resolving-pic:56, resolving-pic:61, resolving-pic:62, resolving-pic:70, resolving-pic:71.

### 123. Finite multiplicities for traces of adjoint incidences

Status: proved/agent

Statement: Over a split basic finite-field algebra, count submodules X of P Y with surjective adjoint for a linear right adjoint P. This matrix preserves composition. For endofunctors with dim Hom(X,P Y)≥m dim X dim Y at sufficiently large m, the convergent weighted diagonal series minus 2 is the product of one simple-variable Euler factor per vertex times a unit. With full tops on the core, a joint series for the two adjoints has the two simple counts as marginal orders already at finite multiplicity.

Evidence: [Möbius inversion, estimates and joint series](notes/2026-12-26-164012-finite-multiplicity-incidence-for-adjoints.md).

Dependencies: resolving-pic:56, resolving-pic:88.

### 124. Termination of universal extensions

Status: proved/agent

Statement: Over an Artin algebra, for C=add Filt Z, existence of a special C^⊥₁-preenvelope of M with cokernel in C is equivalent to termination of iterated universal extensions by Z with minimalization. The nonterminal iterates escape every bound on the lengths of their indecomposable summands outside C^⊥₁. For C resolving, termination on the simples characterizes contravariant finiteness and gives a uniform bound for all M.

Evidence: [Universal extensions and length escape](notes/2026-12-26-170128-universal-extensions-and-length-escape.md).

Dependencies: resolving-pic:92.

### 125. Descent to a subquotient by generation tests

Status: proved/agent

Statement: Over an algebraically closed field let 0→G_i→F_i→S_i→0 be the minimal special precovers of the simples for a complete resolving pair with core T over a basic A. If some N∈C generates all G_i but fails to generate T then the discrepancy occurs over a strictly smaller basic algebra, a quotient of a subalgebra of A. It suffices that N fail to generate T while G_i⊆(rad A)F_i+tr_N G_i for all i and T rad B⊆(rad A)T+tr_N T for B=End_A(T)ᵒᵖ.

Evidence: [Subspace descent](notes/2026-12-26-172400-subspace-descent-to-a-subquotient.md) and [two tests on tops](notes/2026-12-26-172443-two-tests-for-subspace-descent.md).

Dependencies: resolving-pic:117, resolving-pic:119, resolving-pic:120.

### 126. Common radical and socle

Status: proved/agent

Statement: For split pairs over fields every discrepancy occurs with (rad A)T=T rad B and soc_A T=soc_{Bᵒᵖ} T in the core bimodule, adding two to each count. All four classes of the pair and its counterpart are then thick under ordinary short exact sequences.

Evidence: [Equal radicals and socles](notes/2026-12-26-172400-equal-radicals-and-socles.md).

Dependencies: resolving-pic:3, resolving-pic:59, resolving-pic:120.

### 127. Two ramified marks surviving deformation

Status: proved/agent

Statement: Over each algebraically closed field a crossed extension has two mutually self-orthogonal marks with identity Hom matrix, even composition vectors and ambient Cartan of corank one modulo two. They lift with all positive mutual Ext vanishing through arbitrary finite free complete discrete valuation ring deformations of this algebra. Claim 138 excludes a common complete hereditary core.

Evidence: [Ramification in deformations of two marks](notes/2026-12-26-172400-ramification-in-deformations-of-two-marks.md).

Dependencies: resolving-pic:22, self-orthogonal-pathologies:5.

### 128. The resolving closure of the ramified marks

Status: proved/agent

Statement: Each of the two marks in claim 127 has an eventually two-periodic projective resolution. The smallest resolving category containing either or both of them lacks enough relative injectives and is not contravariantly finite.

Evidence: [A periodic resolution](notes/2026-12-26-172400-a-periodic-resolution-of-the-two-marks.md), [a trace restriction](notes/2026-12-26-172400-a-trace-restriction-on-the-periodic-syzygies.md) and [the fiber inequality](notes/2026-12-26-172401-a-fiber-inequality-for-the-smallest-resolving-closure.md).

Dependencies: resolving-pic:127.

### 129. Regular positive Tor and a necessary preinjective contribution

Status: proved/agent

Statement: In the folded construction of claim 127, eventual vanishing of Ext from Y to one mark forces all positive Tor with the quotient B to be Kronecker regular. Vanishing in all positive degrees also excludes preinjectives from B⊗_A Y. In any complete pair with a mark in the core T, generic unmarked regular simples belong to the right class. The cokernel of the old-to-auxiliary action on T has no preprojectives and has preinjective summands with sum of the dimensions at vertex 0, each truncated at four, at least four.

Evidence: [Regularity of positive Tor](notes/2026-12-26-184340-regularity-of-positive-tor-for-the-folded-pushforward.md), [crossing ranks](notes/2026-12-26-185448-crossing-ranks-and-the-first-derived-quotient.md), [an injective complex test](notes/2026-12-26-185448-an-injective-complex-test.md) and [the required cokernel](notes/2026-12-26-185606-the-cokernel-required-on-the-auxiliary-side.md).

Dependencies: resolving-pic:127, resolving-pic:128.

### 130. Growing multiplicities over two Kronecker blocks

Status: proved/agent

Statement: Over any field there is a split five-simple algebra of dimension 191 and Cartan determinant 16 with two self-orthogonal marks with identity Hom matrix, the same dimension vector and no positive mutual extensions. A larger version retains vanishing under complete discrete valuation ring deformations. On both versions positive Tor with the old quotient belongs to the additive closure of the marks for every Y with no positive extensions to either mark. Claim 137 excludes a common complete hereditary core on both versions.

Evidence: [A crossed extension with growing multiplicities](notes/2026-12-26-185644-growing-crossed-marks.md), [positive Tor rigidity](notes/2026-12-26-185644-tor-rigidity-for-the-growing-marks.md) and [the scalar corner exclusion](notes/2026-12-26-185644-exclusion-for-the-scalar-growing-algebra.md).

Dependencies: resolving-pic:22, resolving-pic:127.

### 131. Common-top restrictions

Status: proved/agent

Statement: For a complete pair over a field, restrict C to the objects whose composites A→X→T lie in any fixed subbimodule containing (rad A)T+T rad B. With ordinary short exact sequences this is a functorially finite exact category with finite generators, the same discrepancy and a contravariantly finite resolving realization. Its projectives and injectives come from the two minimal approximations. Iterated restrictions can continue indefinitely while retaining all the original ambient projective and injective types, already in an exact structure on Kronecker modules.

Evidence: [Restriction of the common top](notes/2026-12-26-185802-common-top-restriction.md), [kernel of evaluation](notes/2026-12-26-185802-kernels-of-common-top-restrictions.md), [rank of a pairing](notes/2026-12-26-185802-ranks-and-precovers-of-kernels.md) and [two Kronecker tubes](notes/2026-12-26-185802-infinite-restrictions-in-two-kronecker-tubes.md).

Dependencies: resolving-pic:97, resolving-pic:117, resolving-pic:119, resolving-pic:125.

### 132. Full additive restriction and the intrinsic boundary

Status: proved/agent

Statement: Over a field the restriction to a corner is fully faithful on C with ordinary resolving image exactly when each deleted simple S satisfies Hom(S,T)=Ext¹(S,T)=0, Ω²S∈C and Ext²(S,T) is simple over End_A(T). Then the image is contravariantly finite with the same discrepancy. A Hom-finite idempotent-complete linear dualizing variety admitting an exact structure with a finite projective generator has a largest such structure. Its indecomposable projectives and injectives are precisely those missing categorical almost split pairs at the respective ends.

Evidence: [A grade-two deletion test](notes/2026-12-26-185802-a-grade-two-deletion-test.md) and [intrinsic boundaries](notes/2026-12-26-185802-intrinsic-boundaries-of-dualizing-categories.md).

Dependencies: resolving-pic:97, resolving-pic:103.

### 133. A minimum of the number of noncommon types

Status: proved/agent

Statement: Fix a field and a nonzero signed discrepancy and minimize the total number of noncommon projective and injective types. Either at some minimum there is a projective-to-injective map which does not factor through common objects, or at every minimum the projectives have infinite coresolutions by common objects and the injectives infinite resolutions by them, with all positive Ext from injectives to projectives zero.

Evidence: [A dichotomy at the minimum](notes/2026-12-26-185802-a-dichotomy-at-the-minimum-noncommon-count.md).

Dependencies: resolving-pic:90, resolving-pic:102, resolving-pic:131.

### 134. A semisimple factorization of stable syzygy

Status: proved/agent

Statement: Over any field resolving PIC holds if some power of syzygy on the projectively stable left class factors k-linearly through a finite product of categories of finite-dimensional k-vector spaces. It suffices to have this factorization on a syzygy-closed finite additive list containing all projectives and some syzygy of each object.

Evidence: [A power of syzygy and its adjoint](notes/2026-12-27-082224-a-finite-semisimple-factor-of-syzygy.md).

Dependencies: resolving-pic:22, resolving-pic:25.

### 135. The syzygy index and polynomial growth

Status: proved/agent

Statement: Over a field, if a power of stable syzygy has only finitely many indecomposable summand types, syzygy and its left adjoint on rational split stable classes have identical nonzero spectra with multiplicities except possibly at −1. The multiplicity difference there is (i−p)/2. Over an algebraically closed field, polynomial growth of syzygy dimensions along each orbit then suffices for PIC. In fact any exact projective-preserving endofunctor on finite modules of polynomial growth over such a finite-dimensional algebra has identical nonzero spectra on projective and ordinary classes.

Evidence: [The index formula](notes/2026-12-27-082224-the-index-of-syzygy-and-its-adjoint.md) and [polynomial growth and traces](notes/2026-12-27-082224-polynomial-growth-and-bimodule-traces.md).

Dependencies: resolving-pic:22, resolving-pic:134.

### 136. Counting with bounded syzygies

Status: proved/agent

Statement: Over any field where A/rad A and End_A(T)/rad End_A(T) are separable, resolving PIC holds if the syzygies of a special precover of A/rad A have bounded dimensions. In particular it suffices that some Y∈V has 0 < dim Hom(P,Y) ≤ 2 dim Hom(P,soc Y) for each indecomposable projective P, or dually for the top of some X∈C tested against injectives.

Evidence: [The index under stabilization over finite fields](notes/2026-12-27-082224-bounded-syzygies-over-finite-fields.md), [specializing bounded syzygies](notes/2026-12-27-082224-specializing-bounded-syzygies.md) and [the socle criterion](notes/2026-12-27-082224-a-large-socle-criterion.md).

Dependencies: resolving-pic:22, resolving-pic:29, resolving-pic:30, resolving-pic:134, resolving-pic:135, gorenstein-symmetry-counterexample:336.

### 137. Exclusion on both growing examples

Status: proved/agent

Statement: For either algebra of claim 130 let E consist of modules with eventual Ext vanishing to both marks. This is equivalent to the first and second Tor with the old quotient belonging to the additive closure of the marks, or to vanishing above degree five. The two Tor groups determine all high syzygies. Every contravariantly finite resolving subcategory contained in E has only objects of finite projective dimension. In particular E is not contravariantly finite and the two marks cannot belong to the same complete hereditary core.

Evidence: [The two-Tor criterion](notes/2026-12-27-082224-two-tor-groups-for-the-growing-marks.md), [the syzygy formula](notes/2026-12-27-082224-syzygy-tails-for-the-growing-marks.md) and [exclusion by semisimple factorization](notes/2026-12-27-082224-exclusion-for-both-growing-examples.md).

Dependencies: resolving-pic:130, resolving-pic:134.

### 138. Bounded resolutions for the ramified construction

Status: proved/agent

Statement: For the algebra of claim 127, any module with eventual Ext vanishing to either one of the marks has bounded projective multiplicities along its minimal resolution. Every contravariantly finite resolving subcategory with this vanishing satisfies PIC. The two marks cannot belong to the same complete hereditary core.

Evidence: [Bounded resolutions on both sets of vertices](notes/2026-12-27-082344-bounded-resolutions-for-the-ramified-marks.md).

Dependencies: resolving-pic:22, resolving-pic:127, resolving-pic:129, resolving-pic:136.

### 139. Simultaneous inequalities on relative projectives

Status: proved/agent

Statement: Over an algebraically closed field take any basic H∈C containing the projectives. For a radical map P→P′ in add H whose cokernel admits a left C-approximation by add H, let m record the source multiplicities and a the codimensions of the images of precomposition into the summands of H. If counting fails, the Betti sums of a simple-sum precover in the proper realization have exponential rate ρ≥1, and one probability column w satisfies wᵗa≥(1+ρ)wᵗm for all such maps. A single map with 0<m and a≤2m suffices for counting. In that test one can omit all old projective types outside M when H is basic on A⊕M as in claim 117.

Evidence: [The presentation test and growth inequalities](notes/2026-12-27-084542-growth-inequalities-in-every-proper-structure.md).

Dependencies: resolving-pic:81, resolving-pic:97, resolving-pic:117, resolving-pic:136.

### 140. Equality of the two traces by twisting

Status: proved/agent

Statement: For a split basic R, suppose over an algebraic closure that the closure of the identity component of Aut(R) contains an endomorphism factoring through a finite-dimensional algebra of finite global dimension. Every linear exact projective-preserving endofunctor on finite R-modules has the same nonzero eigenvalues with multiplicities on projective and ordinary classes. This applies to a nonnegative grading on R with degree zero of finite global dimension regardless of the functor. It gives PIC in claims 96 and 135 under this hypothesis on the respective basic algebras.

Evidence: [The two specializations of Hochschild homology](notes/2026-12-27-085757-two-traces-by-twisting-hochschild-chains.md).

Dependencies: resolving-pic:96, resolving-pic:135 for the applications.

### 141. The grading cut on images of projective maps

Status: proved/agent

Statement: Over ℂ let Λ=A⋉DA. Sending M to the image of its minimal projective presentation after induction to Λ identifies stable A-modules with the stable graded modules generated at zero and cogenerated at one. The transported quotient at degree one acts there by the stable left adjoint of claim 84. On finite lists containing the projectives, the degree-zero endomorphism algebra of the images with Λ-projectives added is derived equivalent to the ordinary endomorphism algebra on the original list.

Evidence: [The stable identification and Cartan calculation](notes/2026-12-27-093606-the-transported-quotient-on-images-of-projective-maps.md) and [the tilting complex and the extra stalks](notes/2026-12-27-093606-tilting-and-the-reflection-on-a-finite-list.md).

Dependencies: resolving-pic:56, resolving-pic:84, resolving-pic:93.

### 142. Image closure and Euler integration of the Hom matrix

Status: proved/agent

Statement: Over ℂ it suffices for counting to have a bounded constructible family of indecomposables containing the projective and core types, closed under summands of both functors in claim 58 and under indecomposable images of maps between members. The Hom kernel on the family is then invertible for constructible convolution. Over a finite field of size q, on any finite list closed under those images the Hom determinant is congruent modulo q−1 to the product of the dimensions of the residue division rings.

Evidence: [Image factorizations of Hom matrices](notes/2026-12-27-093606-finite-and-constructible-image-factorizations-of-hom.md).

Dependencies: resolving-pic:58.

### 143. Trace tests from group gradings, multiplicative bases and linear resolutions

Status: proved/agent

Statement: For a split basic R the two traces of tensor by an R-bimodule projective on both sides agree if R has an amenable group grading with vertices in the identity degree and no nonempty product of radical degrees equal to the group identity, or the algebra and bimodule have compatible multiplicative bases giving projective decompositions on both sides. Either assumption gives equality of the nonzero spectra. For the traces alone it also suffices that the left and right resolutions of the two opposite tops are eventually linear for radical filtrations.

Evidence: [Finite sections for group gradings](notes/2026-12-27-093606-finite-sections-and-noncommuting-twists.md), [partial rotation](notes/2026-12-27-093606-partial-rotation-and-restrictions-on-its-twists.md), [matching with multiplicative bases](notes/2026-12-27-093606-a-common-multiplicative-basis-and-the-two-traces.md) and [eventually linear resolutions](notes/2026-12-27-093606-eventual-linearity-of-the-two-radical-filtrations.md).

Dependencies: resolving-pic:96, resolving-pic:135 for the applications.

### 144. Simple tensor algebra modules forced by a trace difference

Status: proved/agent

Statement: For a split basic R over ℂ and an R-bimodule M projective on both sides, unequal traces of tensor by M require a finite-dimensional simple module over the tensor algebra with simple R-top and nonsimple R-socle or conversely, of dimension at most dim R. The same conclusion holds over the algebraic closure of a finite field. The difference is an Euler integral over the two loci over ℂ and has a counting formula modulo q−1 over finite fields of order q.

Evidence: [Counting actions by their simple quotients and submodules](notes/2026-12-27-093606-simple-tensor-algebra-actions-with-small-top-or-socle.md).

Dependencies: resolving-pic:96 for the application.

### 145. Right Hom relations from the first perpendicular

Status: proved/agent

Statement: Let (C,V) be a complete hereditary pair over an Artin algebra finite as a set with b=(s(A)−|C∩V|)/2>0, counting indecomposable types. Put Q={M : Ext¹(M,C)=0}. There are finite lists supporting at least b independent rational right Hom relations vanishing on the list and all of Q, with prescribed finite tests and exclusions. On the support every map from a simple through C is zero. For the special Q-precovers the relations cancel their domains in the split group and kernels in the exact group of C after the same projective correction. In forming the new Q-precover after quotient by S, the extra cokernel has length bounded in terms of S alone.

Evidence: [Right relations and auxiliary equations](notes/2026-12-27-102910-right-relations-from-the-first-perpendicular.md) and [the uniform quotient bound](notes/2026-12-27-102910-bounded-extra-summands-after-a-quotient.md).

Dependencies: resolving-pic:22, resolving-pic:79, resolving-pic:87.

### 146. First perpendicular relations with equal socles

Status: proved/agent

Statement: Over a finite field take Γ=End_A(H)ᵒᵖ with H containing A and all simples, F=Hom_A(H,−), and C over Γ in the image of F. In claim 145 the support X and its minimal special Q-precover Q_X may be chosen with no nonzero submodule killed by restriction to A. On restriction, Q_X and its kernel have the same socle. Each restricted kernel divides an initial kernel plus a semisimple module, and the restricted domains have a uniform length bound from the initial list. Starting with projectives alone leaves only F h/F(soc h) for summands h of H.

Evidence: [Support over an endomorphism algebra](notes/2026-12-27-102910-right-relations-with-torsionless-support.md) and [socles of the approximations](notes/2026-12-27-103126-killing-the-socles-of-the-approximations.md).

Dependencies: resolving-pic:97, resolving-pic:145.

### 147. Two Hochschild transfers and the projective and ordinary traces

Status: proved/agent

Statement: Let R be a finite-dimensional k-algebra, M a finite bimodule projective separately on both sides and ε:M→R a bimodule map. If both contractions ε M and M ε from M² to M are invertible modulo maps through projective bimodules, the two coordinate transfers have equal traces on HH₀(R) and are projections onto ε_*HHₙ(R,M) in HHₙ(R) for n>0. If R is split in any characteristic, their difference is nilpotent on the radical part of HH₀. For split R, M⊗_R− on projective and ordinary classes has equal characteristic polynomials over ℤ even with just one contraction invertible modulo projective bimodule maps. Equivalently k-linear W ⊣ F on split idempotent complete add N with R=End(N) have equal characteristic polynomials on split classes if one of πF,Fπ for π:F→Id is invertible modulo maps through sums of U⊗ₖHom(P,−), U,P in add N.

Evidence: [Ordinary module characters in characteristic zero](notes/2026-12-27-122412-trace-symmetry-by-ordinary-module-characters.md), [Characteristic-free adjoint traces](notes/2026-12-27-114214-a-characteristic-free-adjoint-trace-theorem-and-resolving-counting.md), [cyclic repetition](notes/2026-12-27-113845-powered-traces-by-cyclic-repetition.md), [nilpotent words](notes/2026-12-27-113838-the-radical-by-cyclic-words.md), [Hochschild transfers](notes/2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md), [the cyclic sequence](notes/2026-12-27-104501-the-cyclic-sequence-and-the-radical-in-degree-zero.md), [Tate comparison](notes/2026-12-27-112958-removing-the-characteristic-bound-by-tate-comparison.md), [independent audit](notes/2026-12-27-154850-independent-audit-of-split-and-algebraically-closed-resolving-pic.md), [character formula in all characteristics, unaudited](notes/2026-12-27-155541-a-character-formula-in-every-characteristic.md).

Dependencies: none.

### 148. Resolving projective–injective counting over split pairs

Status: proved/agent

Statement: Let C be contravariantly finite resolving in finite left modules over a finite-dimensional k-algebra A, with add T the relative injectives and B=End_A(T)ᵒᵖ. In every characteristic, if A and B are split then C has s(A) indecomposable relative injective types, equal to the number of projective types. Over every algebraically closed field all the counts in claim 4 hold. If either semisimple quotient is separable over k then A and B have equal numbers of geometric simple types. This gives the original count if in addition every simple factor on each side has center of separable degree one.

Evidence: [Characteristic-free theorem and geometric consequences](notes/2026-12-27-114214-a-characteristic-free-adjoint-trace-theorem-and-resolving-counting.md), [counting by two approximations](notes/2026-12-27-112842-adjoint-traces-and-counting-by-two-approximations.md), [independent audit](notes/2026-12-27-154850-independent-audit-of-split-and-algebraically-closed-resolving-pic.md).

Dependencies: resolving-pic:3, resolving-pic:4, resolving-pic:29, resolving-pic:56, resolving-pic:147.

### 149. Cycle lengths on projective and core types

Status: proved/agent

Statement: Over an algebraically closed field k let a finite-order k-algebra automorphism of A of order invertible in k preserve a contravariantly finite resolving subcategory by twists. Its permutations of the indecomposable projective and relative injective types have the same cycle lengths with multiplicity.

Evidence: [Induction for every cyclic subgroup](notes/2026-12-27-110111-geometric-counts-linear-actions-and-cartans.md#finite-order-linear-symmetries), [extension to invertible orders](notes/2026-12-27-114214-a-characteristic-free-adjoint-trace-theorem-and-resolving-counting.md), [independent audit](notes/2026-12-27-154850-independent-audit-of-split-and-algebraically-closed-resolving-pic.md).

Dependencies: resolving-pic:23, resolving-pic:148.

### 150. Adjoint spectra with a perfect contraction cone

Status: proved/agent

Statement: Let R be a split finite-dimensional k-algebra, M a finite bimodule projective separately on both sides and ε:M→R. If one of ε M or M ε has perfect cone over R⊗ₖRᵒᵖ, then in every characteristic M⊗_R− acts with equal integral characteristic polynomials on projectives and composition classes. Equivalently k-linear W ⊣ F on an idempotent complete add N with R=End(N), π:F→Id and one of πF,Fπ giving such a cone, have equal characteristic polynomials on split classes.

Evidence: [Powered Euler calculation and cyclotomic Frobenius](notes/2026-12-27-120159-integer-traces-for-a-contraction-with-perfect-cone-in-all-characteristics.md), [reduction to syzygies](notes/2026-12-27-112442-the-perfect-cone-trace-theorem.md), [adjunction and determinant ratio](notes/2026-12-27-112842-adjoint-traces-and-counting-by-two-approximations.md).

Dependencies: resolving-pic:147.

### 151. Galois characters and Cartan kernels

Status: proved/agent

Statement: Under claim 148 with either semisimple quotient separable let U_R be the rational Galois permutation module on geometric types of R=A,B, D_R the geometric Cartan matrix, and W_R=ker D_R+ker D_Rᵗ. For each rational irreducible the multiplicity difference in U_A minus U_B is even, at most its multiplicity in W_A and at least minus its multiplicity in W_B. Thus if either W_R is multiplicity-free the permutation characters agree, giving counting over every extension of k. This includes nonsingular D_R on either side.

Evidence: [Multiplicity bounds and descent](notes/2026-12-27-114238-multiplicity-bounds-on-galois-characters.md).

Dependencies: resolving-pic:22, resolving-pic:29, resolving-pic:148.

### 152. Exact lifting by the radicals of projectives

Status: proved/agent

Statement: Let q:D→B be full exact k-linear between exact categories over a field and bijective on Ext¹. For split finite-dimensional R any prescribed lifts on simple representatives of an exact k-linear functor mod R→B extend to an exact k-linear lift, even without idempotent completeness of D. For R with separable semisimple quotient and D idempotent complete, a lift exists exactly when the images of simple representatives lift with their endomorphism division algebra actions. Such compatible lifts can be prescribed. Object lifts suffice for existence if D is Hom-finite and idempotent complete. For R with separable semisimple quotient and extension- and summand-closed additive classes X,Y of finite modules with Ext¹(X,Y)=Ext²(X,Y)=0, a natural short exact sequence of exact functors 0→Z→C→Ψ→0 with values of C in X and Z in Y exists for an exact k-linear Ψ from mod R to these ambient modules if and only if such sequences exist on simple representatives.

Evidence: [Split case without idempotent completeness, unaudited](notes/2026-12-28-085656-lifting-by-pushouts-of-radical-sequences.md), [original split case](notes/2026-12-27-122537-lifting-by-the-radicals-of-projectives.md), [independent audit of the original split result](notes/2026-12-27-154850-independent-audit-of-split-and-algebraically-closed-resolving-pic.md), [separable quotient and approximation criterion, unaudited](notes/2026-12-27-215740-lifting-exact-approximations-over-separable-quotients.md).

Dependencies: none.

### 153. Presentations over an Artin base

Status: proved/agent

Statement: Let E be an idempotent complete Hom-finite exact category over a commutative Artin ring with exact projective generator P. Put A=mod(add P), JX=E(−,X)|_{add P}. Suppose each L_M=A(J−,M) is finitely presented, as for dualizing E. Presentations E(−,U)→L_M epic with exact kernel form an exact category with componentwise conflations on U,M. Projection to M is full and dense, induces isomorphisms on Ext¹ and has kernel ideal exact contravariantly in the source. Over a field with End(P)/rad End(P) separable it has a k-linear exact section up to natural isomorphism.

Evidence: [Presentations of left exact functors](notes/2026-12-27-115259-projective-presentations-of-left-exact-functors.md), [independent audit of the earlier scope](notes/2026-12-27-154850-independent-audit-of-split-and-algebraically-closed-resolving-pic.md), [separable extension of scope](notes/2026-12-27-215740-lifting-exact-approximations-over-separable-quotients.md).

Dependencies: resolving-pic:152.

### 154. Intrinsic counting by the exact Grothendieck group

Status: proved/agent

Statement: A skeletally small idempotent complete exact dualizing k-variety E over a commutative Artin ring with finite exact projective generator P has a finite exact injective cogenerator I. The exact Grothendieck groups of E and of its finitely presented contravariant exact functors are free of rank (|P|+|I|)/2 and rationally perfectly paired by evaluation length. Over a field with End(P) and End(I) split the rank equals both counts. Over any perfect field the sums of the center degrees of the residual division rings on the two lists agree.

Evidence: [Characteristic-zero proof by characters](notes/2026-12-27-122644-exact-category-counting-from-the-character-formula.md), [Artin presentations and evaluation](notes/2026-12-27-115849-artin-presentations-and-the-evaluation-pairing.md), [intrinsic construction and traces](notes/2026-12-27-115431-an-intrinsic-count-by-the-rank-of-the-exact-category.md), [intrinsic extension of scalars](notes/2026-12-27-120140-ideal-quotients-of-exact-categories.md), [independent audit](notes/2026-12-27-154850-independent-audit-of-split-and-algebraically-closed-resolving-pic.md), [alternative trace argument, unaudited](notes/2026-12-27-155541-a-character-formula-in-every-characteristic.md).

Dependencies: resolving-pic:147, resolving-pic:153.

### 155. Preserving counting under an ideal quotient

Status: proved/agent

Statement: Let E be as in claim 154, N an ideal such that inflations remain monic and deflations epic in E/N. Suppose each map in N factors both through a fixed add L with first map in N and through a fixed add D with last map in N. Then E/N has a dualizing exact structure with finite exact generators on both sides and the same injective minus projective difference for each residual division ring type. For local k with perfect residue field f of characteristic p>0, put A=End(P)ᵒᵖ and B=ann_A(p). If maps of projective evaluations killed by B factor through a fixed add U over A/B, in particular if A/B is representation finite, the sums of center degrees over f agree on the original lists. Thus equal center degrees imply counting. The dual test with I also suffices.

Evidence: [Intrinsic criterion and scalar reduction](notes/2026-12-27-120140-ideal-quotients-of-exact-categories.md), [image ideals for resolving categories](notes/2026-12-27-115959-image-ideal-quotients-and-the-characteristic.md).

Dependencies: resolving-pic:154.

### 156. Free exact Grothendieck groups in length categories

Status: proved/agent

Statement: Let E be an essentially small full summand-closed extension-closed functorially finite subcategory of an abelian length category with exact projective generator P and exact injective cogenerator I of p and i indecomposable types. For V the finitely presented contravariant exact functors to abelian groups with objectwise conflations, K₀(E)⊕K₀(V) is free of rank p+i. Contravariant finiteness suffices. The ring End(P) is right coherent and semiprimary and its finitely presented right modules have free Grothendieck group of rank p. Even with both approximation directions End(P) can fail to be Artinian on both sides.

Evidence: [Ordered quotients and the filtration lemma](notes/2026-12-27-130002-ordered-projective-quotients-and-additive-functions.md), [splitting the presentation](notes/2026-12-27-130120-free-exact-grothendieck-groups-in-length-categories.md), [one-sided example and its product](notes/2026-12-27-130609-one-sided-artinian-endomorphisms-under-functorial-finiteness.md).

Dependencies: none.

### 157. Cartan indices and counting for additive categories

Status: proved/agent

Statement: Under the hypotheses of claim 156 with both approximation directions, write r=rank K₀(E). The Cartan maps from the split group to the Grothendieck groups of finitely presented contravariant and covariant functors by representables have finitely generated kernels and cokernels. Their kernel ranks minus cokernel ranks are r−p and r−i. Thus p=r=i when E has categorical kernels and cokernels or more generally when all finitely presented functors in both variances have finite projective dimension. In finite type p=r=i without generator assumptions, and any Serre subcategory of finitely presented functors has free Grothendieck group on as many generators as its support.

Evidence: [Splitting the defect inclusion and computing the indices](notes/2026-12-27-130842-the-two-cartan-indices-of-an-additive-category.md), [bounded length and the finite-type group](notes/2026-12-27-130444-bounded-length-and-almost-split-maps-without-a-ground-ring.md), [support ranks](notes/2026-12-27-130851-support-ranks-of-serre-subcategories.md).

Dependencies: resolving-pic:156.

### 158. Integral traces without a functorial section

Status: proved/agent

Statement: Under claim 156 choose the additive correction b on projective evaluations as in the proof. Let G record b(JI_l) in columns and put Z=j f−1 for j projective evaluation and f the corrected lift on Grothendieck groups. Then det(1−tZ)=(1+t)^(p−r) det(1−tG). Under the dualizing Artin hypotheses of claim 154, taking b zero on simples gives nonnegative matrices with tr Z−tr G=(i−p)/2 and a Hom-length formula for G using left almost split maps. For any finite Hom-length matrix H on E whose rows include all projectives and columns include all injectives, (i−p)/2≤dim ker H and (p−i)/2≤dim ker Hᵗ over ℚ, counting indecomposable types.

Evidence: [Matrices and rectangular Hom tests](notes/2026-12-27-130400-integer-matrices-from-presentations-without-functorial-lifts.md), [redundant summands by Hom lengths](notes/2026-12-27-130851-redundant-injectives-from-left-almost-split-maps.md).

Dependencies: resolving-pic:154, resolving-pic:156.

### 159. Stable traces and translation on homotopy quotients

Status: proved/agent

Statement: In the dualizing Artin setting of claim 154 relative AR translation extends to a triangle equivalence Kᵇ(E)/Kᵇ(add P) ≃ Kᵇ(E)/Kᵇ(add I). Both there and in the length setting of claim 156 with both approximation directions, the additive cyclic trace on each stable quotient has zero radical subgroup, and the radical trace on E is the image from either add P or add I.

Evidence: [Stable traces](notes/2026-12-27-130609-cyclic-traces-on-both-stable-categories.md), [translation on the quotients](notes/2026-12-27-130851-relative-translation-on-two-homotopy-quotients.md).

Dependencies: resolving-pic:153, resolving-pic:156.

### 160. A preabelian quotient by a complete hereditary pair

Status: proved/agent

Statement: For a complete hereditary pair (C,V) of finite modules over an Artin algebra A, let W=add(C∪V). Then (mod A)/[W] has kernels and cokernels. Finitely presented functor categories in either variance have global dimension at most two on this quotient and at most three on W.

Evidence: [Approximation kernels in the quotient](notes/2026-12-27-130609-the-preabelian-quotient-by-a-cotorsion-pair.md).

Dependencies: resolving-pic:1.

### 161. Local self-injective rings of radical cube zero

Status: proved/agent

Statement: For a two-sided Artinian local self-injective ring with radical J, J³=0, J² the simple socle on both sides and perfect multiplication on J/J² with values in J² on both sides, the only contravariantly finite summand-closed resolving subcategories of finite left modules are the projectives and the whole category.

Evidence: [The radical layer recurrence](notes/2026-12-27-130851-resolving-approximations-over-local-radical-cube-zero-rings.md).

Dependencies: none.

### 162. The exact Grothendieck group at radical cube zero

Status: proved/agent

Statement: For any Artin algebra A with (rad A)³=0 and any contravariantly finite resolving subcategory C, K₀(C)≅ℤᵖ for p=s(A). In particular C has p relative injective types. This includes claim 154 when End(P) has radical cube zero. No hypothesis on residue division rings is needed.

Evidence: [Two columns of a first syzygy](notes/2026-12-27-134817-an-upper-bound-from-two-layers-of-a-syzygy.md) and [image modules and an additive inverse](notes/2026-12-27-134913-the-exact-grothendieck-group-at-radical-cube-zero.md).

Dependencies: resolving-pic:3, resolving-pic:8, resolving-pic:154, resolving-pic:156.

### 163. The exact Grothendieck group under a joint bound on syzygy and its adjoint

Status: proved/agent

Statement: In the Artin setting of claim 154 let Ω be stable syzygy and G its left adjoint. Suppose for every stable object X the projective evaluation lengths of representatives without projective summands of wX are bounded uniformly over words w in Ω and G. Then K₀(E)≅ℤᵖ with p the number of indecomposable projective types.

Evidence: [The stabilized adjunction and the two Euler kernels](notes/2026-12-27-134948-the-exact-grothendieck-group-for-bounded-words.md).

Dependencies: resolving-pic:154, resolving-pic:157.

### 164. An integral numerical adjunction and rank tests over Artin bases

Status: proved/agent

Statement: For a complete hereditary pair (C,V) in finite modules over an Artin algebra A, corrected approximation assignments F,W valued in C satisfy length Hom(X,FY)=length Hom(WX,Y) on all finite modules. Write r=rank K₀(C) and p=s(A). On finite closed lists containing both boundaries tr F−tr W=p−r. There are formulas for p−r from almost split maps at the two boundaries and at every finite cut containing them. If p>r each finite list in C containing both boundaries has a member with a simple submodule whose quotient has a minimal left C-approximation with a summand outside the list. If r>p the dual test uses a kernel of a simple quotient and a right C-approximation.

Evidence: [Numerical adjunction](notes/2026-12-27-134948-an-integral-numerical-adjunction-on-finite-modules.md), [boundary Hom lengths](notes/2026-12-27-134948-a-boundary-formula-for-the-difference-of-the-traces.md), [cut formula](notes/2026-12-27-134948-the-grothendieck-rank-at-a-finite-cut.md) and [simple subquotients](notes/2026-12-27-134948-one-sided-rank-tests-by-simple-subquotients.md).

Dependencies: resolving-pic:154, resolving-pic:158.

### 165. Minimum Cartan nullity at fixed counting difference

Status: proved/agent

Statement: Over a local commutative Artin ring the least possible ambient Cartan nullity at any attained value of r−p is max(0,p−r), where p counts projective types and r is the exact Grothendieck rank. Thus any Artin counterexample yields one with nonsingular Cartan matrix and more relative injectives than projectives. Over a finite étale local Galois extension the same minimum can be attained simultaneously on each rational isotypic component, measured in multiplicities and preserving the differences componentwise.

Evidence: [Projective tests](notes/2026-12-27-143936-decreasing-the-cartan-nullity-by-single-projective-tests.md) and [simultaneous Galois minima](notes/2026-12-27-143936-simultaneous-minimum-cartan-nullities-over-a-galois-extension.md).

Dependencies: resolving-pic:4, resolving-pic:22, resolving-pic:29, resolving-pic:155.

### 166. Dualizing diagrams with one prescribed composite

Status: proved/agent

Statement: Over an Artin algebra over k, fix a contravariantly finite resolving C and H in C containing the two generators and special precovers of the radicals of indecomposable projectives up to additive closure. For q∈rad k the diagrams X→U→X of composite q with X∈C and U∈add H, split conflations on U, form a dualizing exact category with the same difference of counts by residual division type as C. A smaller ideal of maps through the new projective-injectives contains q² times every map and satisfies both finite factorizations of claim 155. Monicity and epicity can fail for the original conflations.

Evidence: [Construction and approximations](notes/2026-12-27-143936-dualizing-diagrams-with-one-prescribed-composite.md) and [obstruction for the quotient](notes/2026-12-27-143936-a-saturation-obstruction-for-one-relation-diagrams.md).

Dependencies: resolving-pic:4, resolving-pic:155.

### 167. Prime fields and the real and characteristic-zero counts

Status: proved/agent

Statement: A real pair specializes in the same algebra dimension to prime fields of arbitrarily large characteristic p ≡ 3 mod 4 preserving both lists of cycles. In each dimension bound the universal characteristic-zero count is equivalent to counting over all sufficiently large prime fields and also to counting over all finite fields of sufficiently large characteristic.

Evidence: [Specialization and lifting](notes/2026-12-27-153223-prime-field-specialization-and-unramified-lifting.md).

Dependencies: Claims 29–30, geometric counting, bar lifting, comparison of lattice groups and Serre’s Chebotarev theorem as detailed in the note.

### 168. Modular tests on geometric Cartan matrices

Status: proved/agent

Statement: Under the geometric counting hypotheses of claim 148, equality of the two kernels of either geometric Cartan matrix and its transpose over some coefficient field gives equality of Galois permutation characters. For a cyclic subgroup of smallest order m detecting failure, the fixed-label discrepancy is divisible by twice the product of the distinct prime divisors of m, with the modular asymmetry bounds of the note.

Evidence: [Modular tests](notes/2026-12-27-153253-modular-cartan-tests-for-galois-descent.md).

Dependencies: Geometric counting, integral exact presentations, Galois bounds.

### 169. Real and quaternionic labels

Status: proved/agent

Statement: Over ℝ the projective minus injective discrepancies for residual ℝ and ℍ are separately even. Each half-difference is bounded above by the asymmetry of the corresponding fixed-label Cartan block modulo two, and below by the negative of its counterpart. The full mod-two nullity bounds are given in the note.

Evidence: [Two real signs](notes/2026-12-27-153253-real-and-quaternionic-fixed-labels.md).

Dependencies: Claim 168 and conjugate-linear structures on modules and minimal approximations.

### 170. Descent for forms of split pairs

Status: proved/agent

Statement: Over a perfect field, if the geometric pair admits a form over the base with both boundaries split, then the two Galois permutation characters agree provided the orders of the two permutation images are invertible in the field.

Evidence: [Forms of split pairs](notes/2026-12-27-153253-forms-of-split-resolving-pairs.md).

Dependencies: Geometric counting, linear symmetries, automorphism orbits and finite certificates.

### 171. Sharp modular Cartan bounds over finite fields

Status: proved/agent

Statement: On the modular orbit components of the note the nullity minima max(0,p−r) can be achieved simultaneously for finitely many primes with the rational minima. At a smallest cyclic discrepancy the second note gives sharp full-component ranks and Smith factors.

Evidence: [Modular normalization](notes/2026-12-27-153802-modular-cartans-at-each-orbit-length.md) and [Smallest cyclic discrepancy](notes/2026-12-27-153802-sharp-bounds-at-a-smallest-cyclic-discrepancy.md).

Dependencies: Claims 165 and 168 and the equivariant integral presentations.

### 172. Prescribing the projective class and evaluation diagram

Status: proved/agent

Statement: Over finite fields the two maps U→X→U on geometric lattices can be prescribed equivariantly up to adjoining permutation identity diagrams, under the stable isomorphism condition in the note. Over local Artin bases the rank condition suffices after inverting the residual division lengths. The end bases are independent.

Evidence: [Prescribing the diagram](notes/2026-12-27-153802-prescribing-projective-classes-and-evaluation.md).

Dependencies: Claims 165 and 171, projective tests and the exact evaluation pairing.

### 173. Sharp determinantal bounds for the real signs

Status: proved/agent

Statement: Signed tests attain the stated simultaneous bounds on determinantal valuations of one geometric Cartan matrix, preserving the three discrepancies. Both sharp Smith forms together allow a numerical discrepancy without a known categorical realization.

Evidence: [Real normalization and numerical example](notes/2026-12-27-153803-integral-normalization-for-real-labels.md).

Dependencies: Claims 169 and 172.

### 174. Ordinary Cartan determinant test

Status: proved/agent

Statement: For a perfect field with common cyclic splitting extension, if the center degrees on one side are ones or prime powers and that ordinary Cartan determinant is nonzero and coprime to all these degrees, the center degree multisets agree. Over ℝ an odd determinant forces separate equality for all three residue division rings. Any real failure yields one with greater injective count and absolute ordinary determinant a power of two.

Evidence: [Ordinary determinants](notes/2026-12-27-154023-ordinary-cartan-determinants-and-prime-power-orbits.md).

Dependencies: Integral equivariant presentations, geometric counting and claims 169 and 173 for the real refinements.

### 175. Sharp ordinary determinant obstruction over finite fields

Status: proved/agent

Statement: The primewise orbit matching lower bound on the squared ordinary determinant is attained on the determinant after doubling the discrepancies and changing the category. Any failure over a finite field gives one with greater injective count and absolute determinant ∏_{ℓ|m} ℓ^{h/(ℓ−1)}, where h is half the new difference and m the detecting cyclic order in the note.

Evidence: [Matching orbit lengths](notes/2026-12-27-154328-the-least-ordinary-cartan-determinant-over-finite-fields.md).

Dependencies: Claims 168, 172 and 174.

### 176. A joint real and prime-field test

Status: proved/agent

Statement: A real failure would yield failures over ℝ and a positive-density set of prime fields of characteristic 3 modulo 4, in a common dimension with common excess 2h of relative injectives for an even h>0. Centers have degrees at most two. The ordinary Cartan cokernel is (ℤ/2)^h and the geometric one is ℤ^h.

Evidence: [Joint test](notes/2026-12-27-154543-a-joint-real-and-prime-field-test.md).

Dependencies: Claims 167, 169 and 173–174 and separable quaternion induction.

### 177. Convolution idempotents and a free-product obstruction

Status: proved/agent

Statement: For the counital comonad of the first note the transfer difference on simple idempotent actions is supported on zero and counit actions, leaving twice the original trace difference. In the second note's free-product lift with m≥3 and irreducible radical matrix with a nonzero edge, right perfection forces equal left and right multiplicity matrices.

Evidence: [Convolution actions](notes/2026-12-27-154557-convolution-idempotents-and-descent.md) and [Free-product lift](notes/2026-12-27-154557-a-free-product-obstruction-to-descent.md).

Dependencies: Coassociativity and the explicit reduced-word resolution in the notes.

### 178. A split projective test attached to a nonsplit simple

Status: proved/agent

Statement: Given a quotient of a right-class object onto a simple S over a field, the diagram construction adds split labels and an exact functor with values of dimensions dim End(S) and dim End(S)−1 on the two indicated projectives.

Evidence: [Split test](notes/2026-12-27-154557-a-split-test-for-a-nonsplit-simple.md).

Dependencies: Relative Auslander–Reiten duality and the diagram calculation.

### 179. Functorial right approximations by extensions

Status: proved/agent

Statement: In finite modules over a finite-dimensional algebra over any field, subcategories admitting k-linear functorial right approximations are closed under extension products and passage to summand closures. In particular every contravariantly finite resolving subcategory admits such approximations. This assertion does not include exactness of the approximating functor or any orthogonality of the kernel.

Evidence: [Functors for extension products](notes/2026-12-28-081658-functorial-right-approximations-by-extensions.md).

Dependencies: resolving-pic:8.

### 180. Exact lifting with one inseparable generator per center

Status: proved/agent

Statement: In characteristic p let R be finite dimensional over k and assume [F : k Fᵖ] ≤ p for each residual division center F of R. An exact k-linear functor out of mod R lifts along a full exact k-linear functor bijective on Ext¹ from a Hom-finite idempotent complete exact category if the values on simple representatives lift. The lift is exact and k₀-linear for some subfield k₀ with k/k₀ finite purely inseparable. In particular every complete hereditary pair in mod R admits exact special precover and preenvelope functors over such a subfield, minimal on simples.

Evidence: [Sections and compatible radical sequences](notes/2026-12-30-141958-exact-special-approximations-with-one-inseparable-generator-per-center.md).

Dependencies: resolving-pic:152.

### 181. Reordering simple quotients and a stable Hom test

Status: proved/agent

Statement: Over an Artin algebra let C be contravariantly finite resolving with relative injectives add T. Suppose that T has no projective summand. For each indecomposable projective P let B_P⁰ be the domain of the minimal right almost split map into P in C with all summands in add T removed. If every map T→B_P⁰ factors through a projective, then |T|≤s(A). More generally this inequality follows if paths through indecomposable summands of minimal C-precovers of kernels of simple quotients from the projectives and T have uniformly bounded lengths of objects and uniformly bounded numbers of consecutive steps outside add(A⊕T).

Evidence: [Reordering and finite selection](notes/2026-12-30-161440-reordering-simple-quotients-inside-a-resolving-class.md).

Dependencies: resolving-pic:164.

### 182. Adding first syzygies and cosyzygies to the two boundaries

Status: proved/agent

Statement: In a Hom-finite idempotent complete exact category over a commutative Artin ring with projective generator P and injective cogenerator I, add(P ⊕ ΩI) and add(I ⊕ ΣP) have equally many indecomposable types. Over a field their permutation lattices after finite Galois extension are isomorphic. Projective presentations of the second family give a two-term tilting complex over the first. Ω and Σ induce inverse additive equivalences from the deflation targets of injectives modulo the second family to the inflation sources into projectives modulo the first and back.

Evidence: [The two inverse matrices and complexes](notes/2026-12-30-164809-adding-first-syzygies-and-cosyzygies-to-the-two-boundaries.md).

Dependencies: The presentation argument of relative-program:188 motivates the construction. The proof is internal.
