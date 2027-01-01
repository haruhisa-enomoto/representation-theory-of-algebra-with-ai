# Durable claims: Ringel combinatorial survey

### 1. Tree modules for Schur roots and isotropic roots

Status: proved/literature

Statement: Let Q be a finite acyclic quiver over an algebraically closed
field k. Every Schur root of Q is the dimension vector of an indecomposable
tree module. For every isotropic root and every imaginary Schur root there
are at least two nonisomorphic indecomposable tree modules of that dimension.
A Schur root admits a representation with endomorphism ring k; an isotropic
root has value zero under the Tits form; a tree module admits a basis whose
coefficient quiver is a tree.

Evidence:

- [Source check, section B](notes/2026-11-06-101943-literature-status.md#b-tree-modules-verified-partial-resolution-of-problem-9).
- Weist, [arXiv:1011.1203v3](https://arxiv.org/abs/1011.1203v3),
  `source/arxiv-source.tex`, lines 422–430; field assumption line 92.

Dependencies: none.

### 2. A common one-scalar matrix alphabet forces rational structure constants

Status: proved/literature

Statement: Let F be a subfield of k, let D be a finite subset of F, and fix a basis of a finite-dimensional k-algebra A. If infinitely many pairwise nonisomorphic faithful modules of the same finite dimension admit action matrices with entries in D∪{s} for a scalar s depending on the module, the structure constants and identity coordinates in the chosen basis belong to F.

Evidence: [00517 II, finite patterns and descent](../fd-atlas-problem-resolution/notes/2026-12-06-105454-four-hexagon-preprints.md#00517-ii-ringels-simultaneous-matrix-basis) · [Earlier complex case](notes/2026-11-06-102804-problem-8-counterexample.md).

Dependencies: none within this catalog.

### 3. Negative answer to Problem 8 for tubular canonical algebras

Status: proved/literature

Statement: Over every algebraically closed k there is a 16-dimensional tubular canonical algebra of type (2,2,2,2) with a faithful homogeneous tube and an infinite family of faithful indecomposable 12-dimensional modules. For each algebra basis only finitely many family members have matrices in {0,1,s} for any module basis and scalar s. For the single-exceptional-position formulation the ordinary Kronecker algebra already suffices.

Evidence: [00517 II, cross-ratio and Kronecker pencil](../fd-atlas-problem-resolution/notes/2026-12-06-105454-four-hexagon-preprints.md#00517-ii-ringels-simultaneous-matrix-basis) · [Earlier transcendental example](notes/2026-11-06-102804-problem-8-counterexample.md).

Dependencies: claim 2.

### 4. Tube preservation, dimension bounds and annihilators in Problem 12

Status: proved/agent

Statement: Let k be algebraically closed, A a basic finite-dimensional
k-algebra, and L the full exact Kronecker subcategory without simple direct
summands. Let F:L→mod A be an additive controlled exact embedding in the
survey's sense. If its essential image contains a homogeneous tube with
quasi-length-n modules S_n and d=dim S_1, then for some λ∈P¹(k),
F(R_{λ,n})≅S_n for every n≥1. There is an integral vector w with
−d≤w≤2d componentwise such that dim F(X)=a d+(b−a)w whenever
dim X=(a,b). In particular, every image is supported on supp(d).
Moreover, ann_A S_2 equals the common annihilator of the tube and of
the entire image of F. The tube's annihilator stabilization at n=2
holds independently of F, by claim 19.

Evidence: [Proof, sections 1–3](notes/2026-11-06-110615-problem-12-tube-restrictions.md).
[Annihilator assertion](notes/2026-11-06-131003-problem-12-annihilators.md).
The [uniform tube argument](notes/2026-11-06-193941-problem-12-uniform-annihilator.md)
replaces the fourth module by the second.
Constructing-agent proof; not independently audited or owner-checked.

Dependencies: claims 5 and 19 for the annihilator assertion.

### 5. Exactness and faithfulness tests for linear functors from L

Status: proved/agent

Statement: Let k be algebraically closed, A a finite-dimensional k-algebra,
and L the Kronecker exact subcategory without simple direct summands.
Given A-modules U,V and maps g_0,g_1:U→V, there exists a k-linear exact
functor F:L→mod A sending P_1,P_2 and their multiplication maps to these
data if and only if the map U^4→V^3 sending (u_0,u_1,u_2,u_3) to
(g_1u_0−g_0u_1,g_1u_1−g_0u_2,g_1u_2−g_0u_3) is injective.
The extension is unique up to natural isomorphism. Equivalently, the
underlying vector-space pencil is a sum of the preprojective blocks
P_0,P_1,P_2,P_3, where dim P_j=(j,j+1). The functor is faithful exactly
when a P_1 or P_2 block occurs. Control is not asserted.
If F sends a regular mouth to a brick mouth of a homogeneous stable tube
and sends its length-two self-extension to the almost split sequence,
then F sends the entire source tube to the prescribed target tube.

Evidence: [Proof, sections 1–5](notes/2026-11-06-113226-problem-12-exactness-test.md).
The [graded polynomial form](notes/2026-11-06-124532-problem-12-graded-obstruction.md)
gives a necessary four-step filtration and an almost split extension test
for excluding prescribed tubes.
The [brick-mouth construction](notes/2026-11-06-200024-problem-12-brick-mouth-realization.md#5-the-first-extension-forces-the-entire-tube-for-a-brick-mouth)
proves sufficiency of the first-extension test for those mouths.
Constructing-agent proof; not independently audited or owner-checked.

Dependencies: claim 20 for the brick-mouth first-extension test; none for
the exactness and faithfulness criterion.

### 6. Controlled embeddings into the Kronecker category are full

Status: proved/agent

Statement: Let k be algebraically closed, K the Kronecker algebra, and L
its full exact subcategory without simple direct summands. Every additive
controlled exact embedding F:L→mod K whose essential image contains a
homogeneous tube is full. Up to a field automorphism, target arrow change
and natural isomorphism, it is the inclusion or one of the two Kronecker
reflection functors restricted to L, with the vertex names interchanged.
Conversely, these three functors are full exact embeddings and contain
every homogeneous tube.

Evidence: [Classification, sections 2–5](notes/2026-11-06-115741-problem-12-global-control.md).
Constructing-agent proof; not independently audited or owner-checked.

Dependencies: claims 4 and 5.

### 7. Syzygy transport with exact natural projective covers

Status: proved/agent

Statement: Let A be a finite-dimensional selfinjective algebra, E an exact
category, and F:E→mod A a controlled exact embedding with additive control
class C containing all projectives. Suppose an exact projective-valued
functor P has a natural epimorphism π:P→F whose components are projective
covers. Then ker π is a controlled exact embedding sending X to ΩF(X),
with control class add(projectives ∪ {ΩC:C∈C}).

Evidence: [Proof, section 1](notes/2026-11-06-121703-problem-12-syzygy-transport.md).
The note also constructs explicit quaternion-algebra tube embeddings.
Constructing-agent proof; not independently audited or owner-checked.

Dependencies: none.

### 8. Controlled realization of local deformed-loop tubes

Status: proved/agent

Statement: Over an algebraically closed field of characteristic two, let
m≥2, λ≠0, μ∈k, and let B be the algebra with relations
(uv)^m=(vu)^m, u²=λ(uv)^m, v²=μ(uv)^m, (uv)^m u=(vu)^m v=0.
The exact Kronecker subcategory E of jointly surjective arrow pairs admits
a k-linear controlled exact embedding into mod B, with control generated
by the simple and the two alternating uniserial modules of lengths
2m−2 and 2m−1 starting with u. Its restriction to L contains every
homogeneous tube with mouth B/B(u−c v(uv)^(m−1)), c∈k.

Evidence: [Construction and control proof](notes/2026-11-06-122754-problem-12-deformed-loops.md).
Constructing-agent proof using the identified literature description of
the tubes; not independently audited or owner-checked.

Dependencies: none.

### 9. Full Kronecker embeddings for ordinary tubes under tilting complexes

Status: proved/agent

Statement: Let X be a weighted projective line over an algebraically closed
field k, T a tilting complex in D=Dᵇ(coh X), B=End_D(T), and
Φ=RHom(T,−), with right-module conventions. Suppose Φ(S_x[n]) is
concentrated in degree zero for some ordinary point x and n≥1, where
S_x[n] denotes the length-n torsion sheaf at x. Then there is a k-linear
fully faithful exact embedding mod K(2)→mod B containing Φ(S_y[m])
for every ordinary y and m≥1. For each y these modules form a whole
homogeneous tube with quasi-length m. Restriction to L has zero control
class. The hypothesis is equivalent to all bundle summands of T having
shift zero. Write T=V⊕Z with V the bundle part and Z the shifted
finite-length part, and let e project onto Z. Then ann_B Φ(S_y[m])=BeB
for every ordinary y and m≥2. The second module is faithful when Z=0.
Every tilting sheaf satisfies the hypothesis.

Evidence: [Construction, tube identification and annihilator proof](notes/2026-11-06-140553-problem-12-tilting-sheaves.md).
[Extension to tilting complexes](notes/2026-11-06-175016-problem-12-tilting-complexes.md).
Constructing-agent proof with the specified weighted-projective-line inputs;
not independently audited or owner-checked.

Dependencies: none.

### 10. Full Kronecker embeddings after generalized canonical tilting

Status: proved/agent

Statement: Let C=C(B,P,Λ) be a generalized canonical algebra over an
algebraically closed field, with distinguished branch paths u_i:ω→0,
e=e_ω+e_0 and K=eCe≅K(2). Let T be a classical tilting right C-module
of projective dimension at most one such that every u_i:T_ω→T_0 is
injective. Set B'=End_C(T) and r:B'→End_K(Te). There is a fully faithful
k-linear exact embedding mod K(2)→mod B' containing all
N_ξ[n]=Hom_C(T,S_ξ[n]) from the ordinary canonical tubes ξ∈P¹(k)\Λ.
These form whole homogeneous B'-tubes with quasi-length n, and
ann_B' N_ξ[n]=ker r for n≥2. The restriction to L is controlled with
zero control class. If T is cogenerated by the canonical family as in
the definition of a concealed generalized canonical algebra, the injection
hypothesis holds, r is injective, and every N_ξ[2] is faithful.

Evidence: [Coinduction, extension lifting and tilting construction](notes/2026-11-06-142542-problem-12-generalized-canonical.md).
Constructing-agent proof using the specified canonical tube classification;
not independently audited or owner-checked.

Dependencies: none.

### 11. Finite control for cyclic windings and special biserial tubes

Status: proved/agent

Statement: Let A=kQ/I be a finite-dimensional monomial algebra over an
algebraically closed field and w:S→Q a primitive cyclic winding satisfying
Krause's conditions (W1)–(W3), with ℓ vertices in S. There is a k-linear
faithful exact functor F:mod K(2)→mod A whose restriction to L is
controlled by the additive closure of the push-downs of interval strings
in S with fewer than ℓ vertices. Its image contains every band module
for w at every nonzero scalar parameter and every Jordan-block size.
For a string algebra these are the whole homogeneous band tubes.
Moreover, every homogeneous stable tube of every special biserial algebra
is contained in a finitely controlled exact embedding from L, obtained
from a common string quotient and the winding construction, including its
singular parameters for string tubes. Each such tube's common annihilator
equals the annihilator of its second module. Thus Problem 12 holds for
all special biserial algebras.

Evidence: [Construction, overlap factorization and control proof](notes/2026-11-06-143921-problem-12-band-control.md).
[Extension through a common string quotient](notes/2026-11-06-145452-problem-12-special-biserial.md).
Constructing-agent proof using Krause's block method and Butler–Ringel's
string and band classification, together with the special biserial
classification input specified in the extension note; not independently
audited or owner-checked.

Dependencies: none.

### 12. Realization, control and annihilators of syzygies of winding bands

Status: proved/agent

Statement: Let A=kQ/I be a finite-dimensional basic bound-quiver algebra
and w:S→Q a cyclic winding with S not a directed cycle. Suppose the
push-downs M_n(λ), formed by identities and one block J_n(λ), are
A-modules for all n≥1 and λ∈k×. There is a k-linear exact functor
H:mod K(2)→mod A with H(R_{λ,n})≅Ω_A M_n(λ) for λ≠0.
It is faithful on L whenever these syzygies are nonzero. If k is
algebraically closed, A is selfinjective, and infinitely many M_1(λ)
are pairwise nonisomorphic indecomposable nonprojective modules, H is
faithful on the whole Kronecker category. Moreover, ann_A Ω_A M_n(λ)
is independent of n≥2 and λ, and equals the common annihilator over
all n≥1 and λ∈k×. Analogous assertions hold for cokernels of minimal
injective envelopes. Outside the stated faithfulness criterion the
field is arbitrary, and A need not be monomial, tame, or selfinjective.
Tube identification is not asserted. If additionally k is algebraically
closed, A is selfinjective, and w is primitive and is a winding of a
monomial quotient B of A killing soc A, there are finitely controlled
exact embeddings from L containing respectively all Ω_A M_n(λ) and
all Ω_A⁻¹ M_n(λ). These controlled functors are constructed separately
from H and are not asserted to extend to the whole Kronecker category.

Evidence: [Projective-cover kernel argument](notes/2026-11-06-151523-problem-12-band-syzygy-annihilators.md).
[Exact functor construction](notes/2026-11-06-153056-problem-12-band-syzygy-functor.md).
[Controlled construction using a sink](notes/2026-11-06-163405-problem-12-controlled-band-syzygies.md).
Constructing-agent proof; not independently audited or owner-checked.

Dependencies: claims 7 and 11 for the controlled construction.

### 13. One pair detects every nonzero ideal of L

Status: proved/agent

Statement: Every nonzero ideal of L is nonzero at (P₁,I₁), where
these Kronecker modules have dimensions (1,2) and (2,1). Consequently,
for any faithful additive F:L→mod A and additive class C of A-modules,
the intersections F Hom_L(X,Y)∩[C](FX,FY) vanish for all X,Y∈L
if and only if the intersection vanishes at (P₁,I₁). This detects
directness of a proposed control decomposition, not whether the
remaining morphisms factor through C.

Evidence: [Detection lemma, section 1](notes/2026-11-06-160723-problem-12-finite-control-test.md#1-one-pair-detects-every-nonzero-ideal-on-l).
Constructing-agent proof; not independently audited or owner-checked.

Dependencies: none.

### 14. Controlled restriction and radical-square-zero tubes

Status: proved/agent

Statement: Let B be a basic finite-dimensional algebra over an algebraically
closed field, with primitive idempotents e_i and radical J. For a partition
(E_v) of its vertices set A=(⊕_v k·Σ_{i∈E_v}e_i)⊕J⊂B and let R be
restriction. If F:L→mod B is a k-linear controlled exact embedding with
control class C and [B/J](FX,FY)⊆[C](FX,FY) for all X,Y∈L, then RF is
controlled by add(RC∪{A/J}). For any full exact k-linear embedding
F₀:mod K(2)→mod B, the restriction RF₀|L is controlled by A/J alone.
Moreover, for every finite-dimensional A over an algebraically closed
field with (rad A)²=0, every homogeneous stable tube T is contained in
a k-linear exact embedding from L controlled by semisimple modules,
and ann_A(S₂)=ann_A(T), where S₂ has quasi-length two in T.
The radical-square-zero assertion does not require A to be tame.
The same controlled realization and annihilator conclusion hold for every
homogeneous stable tube whose mouth has composition length at most two,
without requiring (rad A)²=0.

Evidence: [Restriction theorem and separated-quiver application](notes/2026-11-06-170733-problem-12-radical-embeddings.md).
Constructing-agent proof using the classical separated-quiver correspondence;
not independently audited or owner-checked.
The small-mouth extension follows from the
[radical bound and faithful quotient reduction](notes/2026-11-06-183328-problem-12-mouth-length.md).

Dependencies: claim 9 for the hereditary input in the radical-square-zero
application; claim 15 for the small-mouth extension; none for the general
restriction theorem.

### 15. Finitely controlled formal realization of every homogeneous stable tube

Status: proved/agent

Statement: Let A be finite dimensional over an algebraically closed field k,
and let M_n be the quasi-length-n module in a homogeneous stable tube T.
There is a k[[t]]–A-bimodule W, free of rank dim_k M₁ over k[[t]], with
W/tⁿW≅M_n for every n≥1. Tensoring with W gives a faithful exact
k-linear functor F from finite-length k[[t]]-modules to mod A containing
the whole tube. It is controlled by C=⊕_j im(r_j), where (r_j) is any
k-basis of rad End_A(M₁): [C](FX,FY)=rad_A^∞(FX,FY) and
Hom_A(FX,FY)=F Hom(X,Y)⊕[C](FX,FY). The infinite radical on add T
is nilpotent; if C≠0 and (rad End_A(C))^s=0, its (s+1)-st power vanishes.
The generic fiber over K=k((t)) is absolutely indecomposable,
with End_(A_K)(W_K)/rad≅K, and is not isomorphic to a fixed A-module
over k even after a finite extension of K. For E=End_(k[[t]]–A)(W),
reduction gives E/tⁿE≅End_(k[[t]]/(tⁿ)–A)(M_n) for all n;
E is free of rank dim_k End_A(M₁). The orbit of M₁ is not open,
and there are infinitely many indecomposable isomorphism classes at its
dimension vector. Tameness and standardness are unnecessary. No global
extension to L or universality of the deformation is asserted.
If ℓ is the composition length of M₁ and I the tube's common annihilator,
then (rad A)^ℓ⊆I; equivalently A/I has Loewy length at most ℓ.

Evidence: [Compatible meshes, inverse limit and lattice argument](notes/2026-11-06-172806-problem-12-formal-tube-realization.md).
The radical bound is proved in the [mouth-length note](notes/2026-11-06-183328-problem-12-mouth-length.md).
The [generic-fiber argument](notes/2026-11-06-184726-problem-7-generic-annihilators.md)
proves absolute indecomposability and the stronger orbit conclusion.
The [local-control proof](notes/2026-11-06-190540-problem-12-local-finite-control.md)
gives finite control and nilpotence on the whole tube.
The [lifting argument](notes/2026-11-06-192507-problem-12-endomorphism-lifting.md)
gives the endomorphism reduction isomorphisms.
Constructing-agent proof; not independently audited or owner-checked.

Dependencies: none.

### 16. Full Kronecker embeddings without external short cycles

Status: proved/agent

Statement: Let A be finite dimensional over an algebraically closed field,
T a homogeneous stable tube, I=ann_A(T), and B=A/I. There is a k-linear
fully faithful exact embedding mod K(2)→mod A containing T if either
(i) T is generalized standard in mod B and B is derived equivalent to
a canonical algebra, or (ii) T has no external short cycle in mod B.
Such a cycle consists of nonzero maps M→Y→M with M in T and Y an
indecomposable outside T; the composite need not be nonzero. In either
case ann_A(M_n)=I for all quasi-lengths n≥2, and restriction to L has
zero control class. These conclusions hold for every cycle-finite
homogeneous tube, hence for every homogeneous tube of every cycle-finite
algebra. No tameness assumption is needed for the two criteria.

Evidence: [Derived translation, tubular mutations and external-cycle reduction](notes/2026-11-06-180529-problem-12-cycle-finite-tubes.md).
Constructing-agent proof using the cited standard-tube and concealed-canonical
theorems; not independently audited or owner-checked.

Dependencies: claims 4 and 9.

### 17. Controlled push-down of full Kronecker embeddings

Status: proved/agent

Statement: Let π:R→A=R/G be a Galois covering of a finite-dimensional
algebra over an algebraically closed field by a locally bounded category,
with G acting freely on objects. Let F₀:mod K(2)→mod R be k-linear,
fully faithful and exact, and let S be the union of the supports of the
images of the two simple modules. If S has trivial setwise stabilizer
in G, then π_!F₀|L is controlled by
add{π_!N : supp N⊆S∩gS for some g≠1}. The stabilizer condition holds
for torsion-free G. Control is finite if every overlap-support module
category is representation-finite. Every homogeneous tube contained in
this image has its common annihilator detected at quasi-length two.
More generally, for any k-linear exact H:mod K(2)→mod A,
ann_A H(R_(λ,n))=⋂_X ann_A H(X) for every regular parameter λ and n≥2.
No existence of a covering lift for an arbitrary tube is asserted.

Evidence: [Support criterion, covering decomposition and annihilator lemma](notes/2026-11-06-182359-problem-12-covering-control.md).
Constructing-agent adaptation of Han's covering argument; not independently
audited or owner-checked. No novelty is claimed for the covering method.

Dependencies: claim 4 for the tube annihilator consequence.

### 18. Generic modules match tube annihilators and mouth dimensions

Status: proved/agent

Statement: Let A be tame over an algebraically closed field. For every
homogeneous stable tube T with mouth dimension d, there is a generic
A-module G with ann_A G=ann_A T and endolength(G)=d.
Conversely, every generic module occurs in such a pair through its good
realization. Thus homogeneous mouth dimensions are exactly generic
endolengths: they form a finite set for domestic A and a singleton for
1-domestic A. Also, A has a faithful homogeneous stable tube if and only
if it has a faithful generic module. For domestic A,
Problem 7's 1-domesticity assertion is equivalent to the assertion that a
faithful generic module forces uniqueness of the generic module up to
isomorphism; that assertion remains unresolved here. A generic module is
indecomposable, infinite dimensional over the ground field, and of finite
length over its endomorphism ring. No identification of a prescribed tube
with the regular family of G is asserted.

Evidence: [Absolute indecomposability, parametrization and annihilator comparison](notes/2026-11-06-184726-problem-7-generic-annihilators.md).
The [endomorphism-lifting argument](notes/2026-11-06-192507-problem-12-endomorphism-lifting.md)
proves the exact endolength and domestic consequences.
Constructing-agent proof using Crawley-Boevey's tame parametrization theorems;
not independently audited or owner-checked.

Dependencies: claim 15.

### 19. The second module detects every homogeneous tube's annihilator

Status: proved/agent

Statement: Let A be finite dimensional over an algebraically closed field,
and let T be a homogeneous stable tube with quasi-length-n modules M_n.
Then top_A M_n≅(top_A M₁)^n and soc_A M_n≅(soc_A M₁)^n for all n≥1.
For every n≥2, ann_A M_n=ann_A T, and (ann_A M₁)²⊆ann_A T.
In particular, M₂ is faithful whenever T is faithful. Tameness,
standardness, and existence of a Kronecker embedding are unnecessary.
This eliminates delayed annihilators as a counterexample to Problem 12;
it does not prove existence of the embedding.

Evidence: [Almost split recurrences, quotient projectives and annihilator detection](notes/2026-11-06-193941-problem-12-uniform-annihilator.md).
Constructing-agent proof; not independently audited or owner-checked.
No historical novelty is claimed.

Dependencies: none.

### 20. Global exact Kronecker realizations of tubes with brick mouths

Status: proved/agent

Statement: Let A be finite dimensional over an algebraically closed field,
and let T be a homogeneous stable tube with mouth M and End_A(M)=k.
There is a k-linear faithful exact functor F:mod K(2)→mod A with
F(R_(0,n))≅M_n for every quasi-length n≥1. It can be chosen as a pencil
of extensions of fixed nonzero modules V by U, where 0→U→M→V→0
and Hom_A(U,V)=Hom_A(V,U)=0. These factors are rigid,
dim End_A(U)=dim End_A(V), and dim Ext¹_A(V,U)=2 dim End_A(U).
Tameness is unnecessary.
For an exact k-linear functor on a source tube, the mouth and its almost
split self-extension determine all image modules when the mouth is a brick.
Neither control nor fullness on the whole Kronecker category is asserted.

Evidence: [Submodule choice, extension-class lifting and construction](notes/2026-11-06-200024-problem-12-brick-mouth-realization.md).
The [extension-control argument](notes/2026-11-06-201517-problem-12-extension-control.md)
proves rigidity and the Ext dimension formula. The
[socle-extension argument](notes/2026-11-06-203633-problem-12-socle-extension.md)
proves equality of the endomorphism dimensions.
Constructing-agent proof; not independently audited or owner-checked.
No historical novelty is claimed.

Dependencies: claim 19 for the exclusion of simple mouths.

### 21. A finite control criterion for orthogonal extension pencils

Status: proved/agent

Statement: Let A be finite dimensional over an algebraically closed field,
U,V nonzero with Hom_A(U,V)=Hom_A(V,U)=0, and e₀,e₁ independent in
E=Ext¹_A(V,U). Let F be the faithful exact Kronecker functor with extension
class e₀⊗α+e₁⊗β at (X,Y;α,β). Its source Hom spaces on L always
meet the ideal [add(U⊕V)] trivially. Put B=End_A(U), C=End_A(V),
W=span(e₀,e₁). If vector-space complements B=k·1⊕B₀ and C=k·1⊕C₀
make W+B₀W+WC₀ a direct sum in E, then F|L is controlled by add(U⊕V).
If e₀ has a brick homogeneous mouth as middle module, a class e₁ with
(rad B)e₁=e₁(rad C)=0 and e₁∉B e₀+e₀ C always exists. If U,V are
indecomposable, this choice makes F|L controlled and realizes the whole
prescribed tube. If either factor is a brick, both are bricks and F is
full on mod K(2). No tameness is needed. Existence of an orthogonal cut
with brick factors, and hence a full realization, follows whenever the
brick mouth has a simple composition factor of multiplicity one.
An indecomposable orthogonal cut is not asserted for every brick mouth;
radical annihilation alone does not establish control for decomposable
factors.

Evidence: [Hom equations, factorization ideal and sufficient lift](notes/2026-11-06-201517-problem-12-extension-control.md).
The [duality and socle-extension proof](notes/2026-11-06-203633-problem-12-socle-extension.md)
establishes automatic existence of the lift and the resulting realizations.
Constructing-agent proof; not independently audited or owner-checked.
No historical novelty is claimed. The earlier extension-control note
exhibits a pencil whose two factors fail to control all extra morphisms.

Dependencies: claim 20 for containment of the prescribed tube in the
indecomposable-factor case.

### 22. Counting one-parameter families by components of projective varieties

Status: proved/agent

Statement: For a finite-dimensional algebra over an algebraically closed field the projective varieties of d-dimensional quotients of Aᵈ with a compactified nilpotent endomorphism have dimensions below d² for every d≥1 exactly in finite type, at most d² exactly in tame type. In wild type the excess is at least n² at all d=an for some a. For tame A the numbers of d²-dimensional components are the coefficients of the Euler product with exponents minus the minimal one-parameter family counts. In finite type the codimension-one counts relative to d² give the indecomposable counts.

Evidence: [Component formula and projective-cover variant](notes/2026-12-23-164733-counting-families-by-nilpotent-endomorphisms.md).

Dependencies: None.

### 23. Type and growth from radical multiplication

Status: proved/agent

Statement: Over an algebraically closed field the signed dimension lists of the proof classify finite, tame infinite and wild type for radical-cube-zero algebras and compute the tame family counts by degree. They use invariant subspaces for two arrays of Jordan matrices and ranks built from the radical multiplication tensor. For arbitrary A the supplementary list characterizes agreement of type with A/J³ and, in tame type, equality of the full family profiles. These are unbounded numerical criteria.

Evidence: [Tensor formula and additional rank strata](notes/2026-12-23-164733-representation-type-from-the-radical-multiplication-tensor.md).

Dependencies: Claim 22.

### 24. Finite control for every wild algebra

Status: proved/agent

Statement: Every wild finite-dimensional algebra over an algebraically
closed field admits a faithful exact embedding of finite matrix pairs
with the extra maps exactly the ideal through one finite control module,
contained in the radical. The control module can include any prescribed
finite list in its additive closure and its Hom tests in both directions
are exact on the image. Under any prescribed finite collection of exact
linear functors to tame or finite type targets the composites can be
taken naturally constant on underlying spaces of a fixed dimension.

Evidence: [Problem 10 and its strengthening, §§1–6](notes/2027-01-01-093905-every-wild-algebra-over-an-algebraically-closed-field-is-finitely-controlled-wild.md)
by /root/corners, without independent audit or owner check.

Dependencies: none.

### 25. Relative projective dimension over every wild algebra

Status: proved/agent

Statement: For each A as in Claim 24, any finite list of labels and
any finite-dimensional algebra B over the same field, a generator-
cogenerator G containing those labels in add G realizes minimal
syzygies, stable morphisms and positive extensions of B via the
relative structure defined by Hom_A(G,−). There is a fully faithful
triangle functor D_sg(B) → D_sg(End_A(G)). One G gives Σ⁰₁-complete
finiteness of relative projective dimension on indecomposables with
vanishing first relative self-extension over a fixed computable
coefficient subfield. A single indecomposable can force arbitrarily
large prescribed lower bounds on the global dimension of completions.

Evidence: [Relative syzygies and singularity categories, §7](notes/2027-01-01-093905-every-wild-algebra-over-an-algebraically-closed-field-is-finitely-controlled-wild.md)
by /root/corners, without independent audit or owner check.

Dependencies: Claim 24, the counter and relative constructions in
representation-at-infinity and the parameter-family bound in
corner-global-dimension as indicated.

### 26. Simultaneously constant restrictions in every wild block

Status: proved/agent

Statement: For a wild block of a finite group G over an algebraically
closed field of characteristic p with defect group P, the embedding in
Claim 24 may additionally have all indecomposable images of vertex P.
Restriction to each Q≤G containing no conjugate of P factors naturally
through underlying vector spaces by tensor with a fixed kQ-module,
and all maps between images through relatively Q-projective modules
lie in the control ideal. The same holds for the whole group algebra
with wild Sylow p-subgroup P.

Evidence: [Block construction](notes/2027-01-01-094027-wild-block-families-of-full-vertex-with-simultaneous-constant-restrictions.md)
by /root/corners, without independent audit or owner check.

Dependencies: Claim 24 and the group-theoretic inputs indicated there.

### 27. One five-dimensional symmetric test for wildness

Status: proved/agent

Statement: Over an algebraically closed field, wildness of A
is equivalent to every finite algebra being a split quotient of
some End_A(M) by a nilpotent ideal. Equivalently the five-dimensional
commutative symmetric algebra with diagonal nonsingular multiplication
on three generators embeds unitally in some End_A(M) as a bimodule
direct summand over itself.

Evidence: [The five-dimensional test and the four-module version](notes/2027-01-01-095451-five-dimensional-symmetric-test-and-four-successive-modules-for-wildness.md)
by /root/corners, without independent audit or owner check.

Dependencies: Claim 24.

### 28. Controlled endo wildness after stable equivalence

Status: proved/agent

Statement: In the same field scope controlled endo wildness using
nilpotent-kernel quotients is unchanged under passage to the
quotient category by maps through any finite additive generator
and hence under k-linear additive stable equivalence. No special
biserial algebra admits even an arbitrary endomorphism algebra
quotient isomorphic to the free algebra on two letters truncated
in degree eight.

Evidence: [Graph maps and the transfer after killing a finite subcategory](notes/2027-01-01-101004-a-fixed-local-algebra-excluded-as-an-endomorphism-quotient-in-special-biserial-type.md)
by /root/corners, without independent audit or owner check.

Dependencies: the winding and morphism descriptions cited there.
