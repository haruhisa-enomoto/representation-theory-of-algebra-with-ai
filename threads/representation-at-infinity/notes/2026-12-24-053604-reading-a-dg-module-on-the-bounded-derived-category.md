# Reading a differential graded module on the bounded derived category

Date: 2026-12-24T05:36:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a split basic finite-dimensional algebra over k. Write
D for Dᵇ(A-mod) of finite left modules. Let 𝒟 be its dg enhancement
given by bounded complexes modulo acyclics. Use cochain degrees.
Let R be any unital k-algebra, not necessarily commutative.

Use covariant dg modules, that is k-linear dg functors F from
𝒟 to complexes of right R-modules. Suppose H^j F(S_i) is a
finitely generated projective R-module for each simple S_i and
each j, separately. We prove the following version of the
[finite-value calculation](2026-12-24-012600-what-pointwise-finite-homological-functors-remember.md) with coefficients.

**Theorem.** On bounded complexes and chain maps the functor F
is connected by natural quasi-isomorphisms to

    X ↦ Q⊗_A X,          Q^j = ⨁_i H^j F(S_i) ⊗ₖ e_i A,                (1)

with a differential on the right A-projective complex Q commuting
with R and having entries in rad A. The direct sum uses the
vertex idempotents e_i. In particular this comparison computes
the maps on cohomology for all arrows of D by roofs. Conversely
any such complex gives a dg module after choosing an equivalent
model of the enhancement, with its cohomology on simples as in
(1). For R a matrix rank quotient this gives a finite-dimensional
approximation theorem in the next note.

We include the construction, since the coefficient action on the
complex is essential. An action on a homotopy class of complexes
alone would not give (1).

## 1. Two facts about dg modules

The dg quotients here are those of Drinfeld,
[arXiv:math/0210114v7](https://arxiv.org/abs/math/0210114v7),
arxiv-source.tex lines 1022–1028 and 1079–1117. Over a field
one adjoins for each object to be killed a degree −1 arrow
with differential its identity. On passing to triangulated
categories this realizes the Verdier quotient. In the applications
the original category and the subcategory are pretriangulated.
The quotient already has representatives for all shifts and
cones up to homotopy, since the corresponding Verdier quotient
has the same objects.

We use two elementary dg module facts over a field.

* A dg module can be replaced up to objectwise quasi-isomorphism
  by one whose evaluations are complexes of projectives with
  every map into an acyclic complex null-homotopic.
* Restriction along a quasi-equivalence of small dg categories
  gives all dg modules up to objectwise quasi-isomorphisms.

For details resolve by successive attachments of shifted free
modules Hom(X,−)⊗ₖ R. Start with generators representing cycles
of all evaluations. At each step attach generators with differential
in the preceding stage to kill every cycle whose image in the
given module bounds there, mapping the new generator to a chosen
primitive. This is possible by the graded Yoneda formula and
gives a quasi-isomorphism on the union. Use small skeletons.
Each quotient of successive stages is a sum of shifted free
modules and the inclusions split on graded objects. At any
evaluation each free piece is a complex of k-spaces tensored
with R. It is a sum of shifts of R and contractible pairs.
Thus a homotopy against an acyclic target can be chosen
inductively. Extend it first on graded objects, then the error
factors through the free quotient where it is null-homotopic.
This proves the first assertion. For a quasi-equivalence extend
the resolved module by replacing each free generator at X by
one at its image, transporting the attaching maps by dg Yoneda.
Equivalently this is extension of scalars on the resolved module.
The unit of restriction after extension is a quasi-isomorphism
on the free pieces by quasi-full faithfulness, then on each
stage and on the union by exactness of filtered colimits.
This proves the second assertion. In particular a condition on
cohomology values or maps can be transported this way. Essential
surjectivity on H⁰ checks such conditions on the whole target.

## 2. A model with explicit degree-one arrows

Write J=rad A, K=⊕ k e_i⊆A, so A=K⊕J. Use a dg category E on
the vertices with degree-zero identities and freely generated
graded arrows in degree one, from j to i given by (e_i J e_j)^*.
Use composition in the order of multiplication in A. For a
degree-one generator f put

    (d_E f)(a,b)=−f(ab),

where a,b are composable elements of the radical and length-two
tensors of duals are paired in the indicated order. Extend as a
graded derivation. Associativity gives d_E²=0.

Take objects the bounded complexes X of finite left modules.
Write X_i=e_i X. The graded maps X→Y are the sum over i,j of

    E(j,i) ⊗ₖ Homₖ^•(X_j,Y_i)

with signed tensor product composition. For a homogeneous basis
of J by corners let a^∨ denote its dual arrow and X(a) the
action of a on X. Put

    u_X = Σ_i 1_i⊗d_{X_i} + Σ_a a^∨⊗X(a),
    ∂v = d_E v + u_Y v − (−1)^{|v|} v u_X.

Here d_E acts only on the first tensor factor. The identity
d_E u_X+u_X²=0 follows from the definition on generators, the
action laws and A-linearity of the differential. Call this
dg category 𝒯. Ordinary homogeneous A-linear maps give a dg
functor from bounded complexes by the word-length-zero part.

We justify that this model computes 𝒟. Filtering each mapping
complex by word lengths ≥p gives as first differential the
ordinary internal differential on the Hom of graded vector
spaces, with the tensor sign. Each total degree has a finite
filtration, with a uniform finite range of internal degrees
for fixed X,Y. Thus if X or Y is acyclic, the mapping complex
is acyclic. In particular acyclic objects are contractible
and the dg functor extends to 𝒟. It respects the ordinary
shifts and cones of chain maps. Explicitly their direct sum
matrices for u use the shifted internal differential and the
same radical actions, and the off-diagonal term for a cone
is the chain map. The signed tensor composition gives the
usual sign on a shift. Hence the corresponding Hom complexes
are shifted complexes and mapping cones, respectively.

For modules X,Y the mapping complex in degree r≥0 is

    Hom_K(J^{⊗_K r}⊗_K X,Y),

where Hom_K here means K-linear maps. The differential has
the two outer action terms and the inner multiplications with
alternating signs. This is the normalized relative bar calculation
of Ext_A^r(X,Y). Indeed use the resolution with terms
A⊗_K J^{⊗_K r}⊗_K X. Its terms are projective by semisimplicity
of K and its augmentation is split contractible over K by
inserting 1 and taking the radical component of the old first
factor, with x↦1⊗x in augmentation degree. In negative degrees
both sides for modules vanish. The comparison induced from 𝒟
is the usual one. It is the identity in degree zero and respects
connecting maps by the cone description, so is an isomorphism
also by dimension shifting in Y using injectives. Filtration of
bounded complexes by their terms extends this to all pairs.
Thus 𝒟→𝒯 is a quasi-equivalence. In particular the subcategory
on the stalk simples is exactly E.

## 3. Evaluation on the simples determines the twisting

By Section 1 we may work with a dg module on 𝒯 whose evaluations
have the projective property there. Let M_i denote its complex
on S_i and write T_a:M_j→M_i for the degree-one action of a^∨
when a∈e_i J e_j. On the underlying graded spaces the evaluation
at X identifies with

    ⨁_i M_i⊗ₖ X_i.

Indeed all homogeneous inclusions and projections of individual
graded coordinates occur as length-zero maps in 𝒯. If x∈X_i is
homogeneous and j_x:S_i→X is its coordinate map, the isomorphism
takes m⊗x to (−1)^{|m||x|}F(j_x)m. The dg identity for j_x
then gives the differential

    m⊗x ↦ d_M m⊗x + (−1)^{|m|}m⊗d_X x + Σ_a T_a m⊗X(a)x.               (2)

This is natural for chain maps. With X=A in degree zero it gives
a differential on Q₀=⊕ M_i⊗e_i A commuting with the two right
actions. Formula (2) is exactly Q₀⊗_A X on the original bounded
complexes. In particular the perturbation of d_M has entries
in J.

Conversely for a complex as in (1) use graded modules M_i with
zero differential. The coefficients of the differential of Q
in a radical basis give T_a. The equation d_Q²=0 is exactly the
requirement that the relations d_E f act by zero. Thus one gets
a dg module on E. Apply (2) and let the maps act by signed tensor
composition. The definition of ∂ gives a dg module on 𝒯 and
hence on 𝒟.

## 4. Cancellation over R

Each M_i splits as its graded cohomology with zero differential
and a contractible complex. Indeed projectivity of the cohomology
gives a map of complexes from that graded object lifting it. Its
cone is acyclic and has the projective property of Section 1,
so is contractible. The homotopy inverse is a strict retraction
because the differential on the graded object is zero. This
splits off the cohomology, and contractibility splits the rest
into disks. These arguments do not require boundedness.

Before perturbing, write Q₀ in each degree as H⊕L⊕B, with H the
terms in (1) and the differential carrying L isomorphically
onto B in the next degree. After adding the radical part the
projection of the new differential d from L to the next B is
still invertible. After the original identification it differs
from the identity by a map with entries in J, nilpotent by
J^n=0 for some n. This remains true for arbitrary sums of
projectives. The subcomplex with terms L^i⊕dL^{i−1} is therefore
split on graded modules and contractible. The quotient Q has
the stated terms H and its differential has entries in J by
reduction modulo J. All these operations commute with R. Tensoring
the projection with any bounded X preserves the quasi-isomorphism
since the kernel is split on graded objects and contractible,
naturally after tensoring. This proves (1).
