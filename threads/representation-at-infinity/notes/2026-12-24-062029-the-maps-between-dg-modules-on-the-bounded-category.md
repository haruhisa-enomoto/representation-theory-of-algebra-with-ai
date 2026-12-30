# The maps between dg modules on the bounded category

Date: 2026-12-24T06:20:29+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be split basic finite-dimensional over k, with J=rad A and
K=⊕ k e_i a vertex subalgebra, so A=K⊕J. Let S_i be the left
simples. Use 𝒟_A, the natural dg enhancement of Dᵇ(A-mod) on
finite left modules, and let 𝒞 be **any** small k-linear dg
category. Use cochain grading. We give a form of the
[calculation on the simples](2026-12-24-053604-reading-a-dg-module-on-the-bounded-derived-category.md)
that also computes morphisms and works with dg coefficients.

## 1. Formulation

A diagram means a covariant dg functor to right dg 𝒞-modules.
In the derived category of diagrams we invert objectwise
quasi-isomorphisms. Write h_Y=𝒞(−,Y). A module is homotopically
projective if every map to an acyclic module is null-homotopic,
also with shifts. For example h_Y has this property. We use
the same convention for diagrams. Homogeneous maps between right
modules commute with the right action without a sign.

Take the following dg category of complexes with an A-action.
Use finite lists of homotopically projective right dg 𝒞-modules
V_i, one per vertex. Give

    M=⊕ V_i⊗ₖ e_i A

the differential d=d_V+δ for any right A-linear and 𝒞-linear
degree-one perturbation δ with image in MJ and d²=0. Here
𝒞-linearity of δ means graded right-linearity. Morphism
complexes are **all** homogeneous maps commuting with both right
actions, with the ordinary differential of Hom. Use the homotopy
category, H⁰ of this dg category.

**Theorem.** The derived category of diagrams on 𝒟_A is equivalent
to this homotopy category. On the original dg category of bounded
complexes of finite modules, a diagram corresponding to M is given
by

    X ↦ M⊗_A X,                                                        (1)

and a map in the homotopy category gives its ordinary tensor map.
The equivalence is exact, with cones given by the block differential.
One can prescribe any given homotopically projective models for
the evaluations V_i on the simples, up to isomorphism in the derived
category of 𝒞-modules.

We will use this for quasi-functors to 𝒞. These are the diagrams
with each value quasi-isomorphic to a representable. For
pretriangulated 𝒞 it suffices to test this on the simples since
bounded complexes are built using shifts, sums and cones from
the simples. In particular in that case we can require V_i=h_{Y_i}.

## 2. Evaluation on the regular module

Use the [relative bar model](2026-12-24-053604-reading-a-dg-module-on-the-bounded-derived-category.md#2-a-model-with-explicit-degree-one-arrows)
𝒯 for 𝒟_A. Its graded maps X→Z use all homogeneous k-linear
coordinate maps e_j X→e_i Z with coefficients the words of
degree-one duals of the radical from j to i. The differential
uses the multiplication of J, the two radical actions and the
two differentials. Ordinary homogeneous A-linear maps are
included as length-zero maps, giving the dg functor on bounded
complexes. The comparison with 𝒟_A is by adjoining contractions
on bounded acyclics.

In either model we can resolve a diagram by successive free
attachments with pieces shifts of

    𝒯(X,−)⊗ₖ h_Y                                                     (2)

for objects X,Y of the source and 𝒞 respectively. Use the generator
and relation construction of [Section 1 there](2026-12-24-053604-reading-a-dg-module-on-the-bounded-derived-category.md#1-two-facts-about-dg-modules)
on the product of the source with 𝒞ᵒᵖ. It computes derived maps
out of the resolution by strict maps up to homotopy, since maps
to acyclics are null-homotopic by extending homotopies on the
free pieces. These resolutions are homotopically projective
also on each evaluation as right 𝒞-modules. Indeed the complexes
of vector spaces in (2) split into shifts of k and contractible
pieces. The same argument with extension of scalars gives the
equivalence of derived diagrams under quasi-equivalence of the
source. In that argument the unit is a quasi-isomorphism on free
generators and extends over the attachments, and restriction
detects quasi-isomorphisms by essential surjectivity.

For a diagram F on 𝒯, put M_F=F(A), with the right A-action by
right multiplications. By [the coordinate formula](2026-12-24-053604-reading-a-dg-module-on-the-bounded-derived-category.md#3-evaluation-on-the-simples-determines-the-twisting)
its graded form is ⊕ F(S_i)⊗e_i A, the extra differential δ
coming from the degree-one arrows. This formula applies to dg
coefficients. Indeed a degree-one arrow a^∨ acts by a homogeneous
degree-one map T_a of right 𝒞-modules. The relation

    d T_a + T_a d = − Σ_{b,c} μ^a_{bc} T_b T_c

uses the coefficient μ^a_{bc} of a in bc for a fixed corner basis
of J. This is exactly the condition for δ=Σ_a T_a⊗a to give a
square-zero total differential. On the original bounded complexes
the isomorphism (1) is

    M_F⊗_A X → F(X),          m⊗x ↦ (−1)^{|m||x|} F(j_x)m,

with j_x:A→X sending 1 to x. The right 𝒞-action on the left
uses the sign for crossing X. The isomorphism is natural for
all ordinary homogeneous A-linear maps, with the tensor signs.
A strict map of diagrams gives the tensor of its evaluation.
Conversely every M in Section 1 gives a diagram by the above
T_a on the arrow generators, acting on all graded coordinates
with the signed tensor rule. The displayed identity gives the dg
condition exactly as in the coordinate formula.

Suppose a quasi-isomorphism of diagrams has homotopically projective
evaluations on the simples on both sides. Its evaluation at A
is a homotopy equivalence for the two actions together. In fact
on the cone, reduction modulo J is contractible vertex by vertex,
since acyclic homotopically projective modules are contractible.
Extend its homotopy by the graded decomposition, tensoring by
the e_i A. For the full differential the commutator dH+Hd
equals 1 modulo J. It is invertible by nilpotence and commutes
with d. Composing H with its inverse gives a contraction. This
applies in particular to passage to a free attachment resolution.

## 3. Why evaluation gives every map

Let F₀ be resolved by free attachments and G any diagram on 𝒯.
We claim that evaluation at A is a quasi-isomorphism of complexes

    Hom_dg(F₀,G) → Hom_{A,𝒞}(M_{F₀},M_G).                              (3)

There is no assumption of projectivity for the joint action on the
right. We check the free piece (2) first. Put

    U=𝒯(X,A),                N=M_G(Y).

Then U is a bounded-below complex of finite projective right
A-modules. N is termwise projective as a right A-module, by the
graded decomposition. By Yoneda the right side of (3) for this
piece is Hom_{Aᵒᵖ}(U,N). The left side is G(X)(Y)≅N⊗_A X.

For a bounded complex Z we have natural isomorphisms

    𝒯(X,Z) ≅ U⊗_A Z ≅ Hom_A(P,Z),        P=Hom_{Aᵒᵖ}(U,A).

The first is the previous coordinate formula for the diagram
𝒯(X,−). The second uses termwise finite projectivity, with
finitely many contributions in every degree since Z is bounded.
Write ε:P→X for the chain map given by 1_X. For an ordinary
map X→Z its image in 𝒯(X,Z) is given by composition with ε.
The map ε is a quasi-isomorphism. To see this take Z=Dₖ A
with Dₖ vector-space duality. The ordinary Hom complex to this
injective computes derived maps, hence maps quasi-isomorphically
to 𝒯(X,Z) by the comparison with 𝒟_A. Since Dₖ A is an injective
cogenerator this proves the assertion.

Contracting a homogeneous map U→N with the element 1_X∈U⊗_A X
defines

    Hom_{Aᵒᵖ}(U,N) → N⊗_A X.                                          (4)

The composite of (3) with (4) is the Yoneda isomorphism. Indeed
write 1_X as Σ u⊗x in the above comparison. The value of a
natural transformation on 1_X⊗1_Y is then represented by
Σ α(u)⊗x where α is its evaluation on U⊗1_Y. The sign for moving
the transformation past j_x combines with (−1)^{|u||x|} to give
(−1)^{|α(u)||x|}, exactly the identification with G(X)(Y).

By finite projectivity (4) is tensoring with ε, with **product**
totalization on its source N⊗̂_A P. Indeed each component of
a degree-r map is N^{s+r}⊗_A Hom_{Aᵒᵖ}(U^s,A), and a map uses
all components. The contraction with 1_X is composition with ε
under this identification, using the cochain duality signs.
For any bounded-above acyclic complex Z the product totalization
N⊗̂_A Z is acyclic. Starting in the highest Z-degree, solve for
a primitive of a cycle using exactness of each N^p⊗_A Z.
Subtract its differential to move down one Z-degree, and continue.
The resulting sequence of components defines an element in the
product. Thus the cone of (4), obtained with Z=cone(ε), is
acyclic. This proves (3) for each free piece.

For sums of shifts take products. At each attachment both Hom
complexes restrict surjectively degree by degree to the preceding
stage since the attachment splits on graded objects, also after
evaluation. The comparison is a quasi-isomorphism by the short
exact sequences of complexes. On the union one takes inverse
limits. For such a tower the inverse limit is the kernel of
1−shift on the product, surjective by successive lifting, so
the comparison remains a quasi-isomorphism.

If both diagrams have homotopically projective vertex evaluations,
resolve the first and use Section 2 to replace its evaluated
resolution by a homotopy equivalent complex. This proves full
faithfulness for the equivalence in Section 1. It also proves
that the inverse sends a map between evaluated complexes to the
ordinary tensor map upon restriction to bounded complexes.
Indeed in the diagram representing a derived map out of F,
the replacement F←F₀ and the map F₀→G both restrict to the
tensor of their evaluations. The first evaluation has a homotopy
inverse for both actions. Cones are respected using the same
representatives. The construction from the T_a in Section 2
already gives essential surjectivity.

## 4. Choosing the vertex models

Let W_i be any prescribed homotopically projective models for
V_i. There are homotopy equivalences i:W→V and p:V→W with

    1−ip = d h + h d

before the perturbation, using vertexwise choices, h of degree
−1. Tensor by the corresponding e_i A throughout. Write ∂ for
the differential on graded maps before perturbation. Set

    a=δ(1+hδ)^{−1}=(1+δh)^{−1}δ,       δ'=p a i,       i'=i−h a i.

All series are finite since δ increases the radical filtration.
From ∂δ=−δ² and a=δ−δh a one obtains

    (1+δh)∂a = −δ² + δ² h a + δ(1−ip)a = −δ i p a,

so ∂a=−a i p a. Consequently ∂δ'=−(δ')² and

    ∂i' + δ i' = −(1−ip)a i + h(∂a)i + a i = i'δ'.

Thus i' is a chain map from W with perturbation δ' to V with
perturbation δ. Its reduction is i, so its cone contracts by
the argument in Section 2. This finishes the proof. No splitting
of cycles of a dg 𝒞-module as 𝒞-modules is required.
