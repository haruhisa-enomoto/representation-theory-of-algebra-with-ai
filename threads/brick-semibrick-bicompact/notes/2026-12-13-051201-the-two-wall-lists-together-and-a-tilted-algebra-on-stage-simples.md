# The two wall lists together and a tilted algebra on stage simples

Date: 2026-12-13T05:12:01+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Work over algebraically closed k at a strictly separated cut (t,f)
in finite left modules over B. Write D for vector space duality,
hom for k-dimension of Hom and add for closure under finite direct
sums and summands. Negative labels are the f-relative simples and
positive labels the t-relative ones.

The input consists of two nonempty finite lists. We make the choices
independently of one another, using the
[wall sequences](2026-12-12-170058-maps-across-lower-walls-free-paths-and-approximation-by-earlier-bricks.md)
of Claim 90 and the [stages](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
of Claim 95 in the minimum model. Use either of the following for
the negative list U₁,…,Uₐ.

* Take a finite subsequence of the negative wall labels in order of
  increasing size.
* Take distinct negative simples of any one finite stage, in any order.

On the positive side take T₁,…,T_b from the dual wall sequence in
increasing size or distinct positive simples of a stage. The two
stages can be different. Put

    U=⊕ U_i,   T=⊕ T_j,   X=U⊕T,   Γ=End_B X,   C=End_Γ X.

## Statement

On the left over Γ, X is faithfully balanced and has projective
and injective dimensions at most two. It satisfies

    Ext^p_Γ(X,X)=0                    for every p>0.

On the original B-side add X is closed under all images.
Put h_ij=hom_B(U_i,T_j). Define numbers m_i and n_j recursively by

    m_i=|U_i|−Σ_{r<i} m_r hom_B(U_r,U_i),
    n_j=|T_j|−Σ_{s<j} n_s hom_B(T_j,T_s),

where |−| is dimension over k. They are strictly positive. Then

    dim C = Σ_i m_i |U_i| + Σ_j n_j |T_j| − Σ_{i,j} m_i n_j h_ij.    (1)

When each list is a semibrick, Γ is the path algebra of the
bipartite quiver with h_ij arrows i→j, and X is a **classical
tilting module** over Γ. In particular C is tilted of rank a+b.
Every indecomposable C-module restricts either to a kernel or to a
cokernel of a B-map between objects of add X. It belongs to f in
the first case with source a sum of U_i, and to t in the second
with target a sum of T_j. Maps with these terms suffice, allowing
the unchanged summands of X as well.

For the full list of simples of a single stage C has rank that of B.
One step of the kernel and cokernel procedure of Claim 106 already
contains all C-modules. That procedure uses B-maps, with no assertion
that all of them stay linear over C. We make no tilting assertion in
the case of general lists with maps on both sides.

## Two trace properties

Write Λ=End_B U and Π=End_B T. The negative side has the following
properties.

1. Λ is a hereditary path algebra, with U projective over Λ.
   The indecomposable projectives Λe_i occur with multiplicities
   m_i for the vertex idempotents e_i.
2. The image of any map from add U to a module V in f belongs
   to add U. The epimorphism from the domain onto that image splits.
3. Every element in the kernel of

       Hom_B(U,V) ⊗_k U → V

   vanishes already in the tensor over Λ.

For a stage list, the first assertion is clear from the map tests
on simples. For every V∈f the evaluations from the U_i are jointly
injective on U_i⊗Hom_B(U_i,V), summed over i. Indeed let A be that
stage and E the product of the full matrix algebras on the indicated
simples, an algebra quotient of A. The cokernel of B→E belongs to t
on the left since it is a quotient of A/B. Precomposition gives an
injection Hom_B(E,V)→Hom_B(B,V). On the matrix factors this is exactly
the joint evaluation. This gives all three assertions by ordinary
linear algebra.

For a wall list the path theorem gives the quiver, injectivity of
the incoming arrows evaluated jointly at each vertex, and injectivity
of evaluation into V upon taking bases modulo maps through the later
members of the list. Choose vector space complements to the incoming
arrows at each vertex. By following the paths the copies generated
from these complements are a direct sum giving U. The multiplicities
are the m_i by counting all paths. They cannot be zero since a
U_i equal to the sum of the incoming images would be a direct sum
of earlier labels, contrary to being a different brick.

For the third assertion, the basis modulo factorizations gives a
spanning family for the tensor over Λ, taking vectors at each vertex
for the corresponding basis maps. This follows by moving a factor
through a later label across the tensor sign and continuing in order.
The resulting evaluation is monic by the path theorem. Finally the
second assertion follows even for an arbitrary subfamily of maps.
In detail the module Hom_B(U,V) is projective over Λ on the right.
Indeed the stated basis maps give generators, and a relation among
their paths starting at a common vertex gives zero upon evaluation
on that vertex. The independent joint evaluation first separates
the last basis maps, then linear independence of paths separates
the coefficients. For a map from add U take the image submodule
of the induced map into this projective. It is projective by
heredity, so the epimorphism onto it splits. Tensor back with U.
Evaluation into V is monic by the third assertion and flatness
of U over Λ. This proves the second assertion.

Dually T is injective over Π with injective multiplicities n_j,
and for every V∈t all images of maps V→add T are summands of
the target. The tensor assertion applies to D T over Πᵒᵖ.

For an arbitrary map in add X its image I has torsion radical tI
contained in the positive part of the target by Hom(t,f)=0.
Thus tI splits off the target and hence the image. The quotient
I/tI is an image from the negative part of the source into f.
This proves closure under images.

## Mixing the lists

Let

    L=End_Λ U,       P=End_Π T,       H=Hom_B(U,T).

The cokernel of B→L belongs to t on the left. Indeed as left
B-modules L identifies with Hom_Λ(U,Λ)⊗_Λ U by finite projectivity,
where the left B-action operates on the output U. Thus
Hom_B(L,V) identifies with Hom_B(U,V)⊗_Λ U by evaluation against the
projective dual basis. Under this identification the map to V given
by evaluation at 1_L is the map in assertion 3. This proves the
cokernel claim. Dually the cokernel of B→P belongs to D f on the
right. Write L₀,P₀ for the respective images of B. We get

    (P/P₀) ⊗_B (L/L₀)=0.

Consequently the difference map

    P ⊕ L → P ⊗_B L,       (p,l) ↦ p⊗1−1⊗l                         (2)

is surjective. Indeed its cokernel is the displayed tensor quotient
by moving coefficients from B between the two factors.

There is a natural isomorphism

    P ⊗_B L → Hom_Π(H⊗_Λ U,T),       p⊗l ↦ (h⊗u ↦ p h l(u)).       (3)

Use the projective decomposition of U over Λ and the injective
decomposition of T over Π. On one copy of Λe_i and D(e_jΠ)
the left hand side reads D T_j ⊗_B U_i and the right hand side
reads D(e_j H e_i). Both identify with D Hom_B(U_i,T_j) by the
formula shown. Equivalently use the two projective dual bases.

Now Γ has diagonal blocks Λ,Π, lower left H and zero upper right.
A left module has two components and a structure map from H
tensored with its first component into its second. There is an
exact sequence

    0 → (0,H⊗_Λ U) → (U,H⊗_Λ U) ⊕ (0,T) → X → 0.

In the middle the structure on the first summand is the identity.
The epimorphism uses evaluation on that summand and inclusion on
the second. The first summand is projective by projectivity over Λ,
and the parts with first component zero have projective dimension at
most one by heredity of Π. This bounds the projective dimension of
X by two. Use the opposite sequence for the injective dimension.
On applying Hom_Γ(−,X), the terms with first component zero have
no higher Ext since T is injective over Π. In degree zero we obtain
the map in (2) via (3), up to sign, with kernel C. Surjectivity
gives all the asserted higher vanishings. Counting dimensions
in (2) and (3) gives (1) since L=⊕ U_i^{m_i} as B-module and
D P=⊕ T_j^{n_j} using the right action on P.

The action Γ→End_C X is an isomorphism because the actions of B
are in C and Γ is defined by commutation with them. Thus X is
faithfully balanced. The general computation extends the
[two-label evaluation argument](2026-12-07-030645-independent-evaluation-and-a-forced-extension-at-a-rank-three-cut.md)
without imposing freeness on the paths which cross from one side
to the other. The two actions are of the type considered in the
[derived double centralizer test](../../self-orthogonal-pathologies/notes/2026-12-06-153909-testing-generation-by-the-derived-double-centralizer.md)
(proved/agent). We only use the ordinary double centralizer here.

## An inequality with arbitrary end modules

Take any finite B-modules A,Z. Use a minimal left add U approximation
α:A→U' and a minimal right add T approximation β:T'→Z, obtained
using finite Hom bases and removing redundant summands.

Assume Hom_B(A,U) is projective over Λ and Hom_B(T,Z)
projective as a right Π-module. These conditions hold if A is
projective and Z injective, or for arbitrary A,Z when the lists
are semibricks. Then α induces an
isomorphism Hom_B(U',U)→Hom_B(A,U). Indeed it is a projective
cover by the approximation and minimality, and likewise for β
on the other side.

It follows that coker α is in t. For a map U'→V with V∈f killing
α, its image belongs to add U by the trace property. The
isomorphism just proved for maps to add U forces the map to
be zero. Dually ker β is in f. Therefore the following map is
injective,

    Hom_B(U',T') → Hom_B(A,T') ⊕ Hom_B(U',Z),
    r ↦ (r α, β r).

Its image lies in the kernel of the difference of the two
compositions into Hom_B(A,Z). Hence

    hom_B(U',T') + dim (β Hom_B(A,T') + Hom_B(U',Z) α)
        ≤ hom_B(A,T') + hom_B(U',Z).

In particular for semibrick lists the multiplicities in U' and T'
are hom_B(A,U_i) and hom_B(T_j,Z) respectively. This version
can test particular vertices as well as total dimensions.

## Semibricks on each side

In this case Γ is hereditary as asserted. The tilting conclusion
uses the argument of [Crawley-Boevey, Ma, Rognerud and Sauter,
Theorem 1.3](https://arxiv.org/abs/1905.00613v2) (source, proof
at label t:tilting). Here are the details for the present setting.
Choose a finite presentation of X over C. Apply Hom_C(−,X) to get

    0 → Γ → X₀ → X₁

with X_i finite sums of X. The initial inclusion is a left add X
approximation by the choice of generators.
To check the approximation on the image of the second map,
argue directly.
If Z is its image then a map Z→X composed with X₀→Z is a row of
elements of C vanishing on the initial Γ. Hence that row gives
a relation among the chosen generators of X over C. The relations
used in the presentation generate all such relations, so the map
extends to X₁. Write V for the cokernel at X₁. The approximation
gives Ext¹_Γ(V,X)=0. Apply Hom_Γ(V,−) to the first short exact
sequence. Heredity gives Ext¹_Γ(V,Z)=0. Hence Z is in add X.
This proves the generation axiom of classical tilting. In particular
the rank is the number of vertices by the tilting equivalence.

Under the derived equivalence from right Γ-modules to left C-modules
given by tensoring with X, each indecomposable module on the C-side
comes from a shifted indecomposable Γ-module since Γ is hereditary.
A projective resolution of that module has two terms. Its tensor
with X therefore has just a kernel or a cokernel as the only
nonzero cohomology. Its differential is a map between sums of the
vertex spaces U_i,T_j and, using a minimal resolution, all nonzero
entries are arrows U_i→T_j. Hence any kernel is in f, any cokernel
on the T terms is in t, and unused vertex terms already belong
to add X. This proves the claim for one ordinary round.

## Canonical implications

Besides the separate path categories of Claim 90 there is simultaneous
self-orthogonality for the combined lists. The semibrick case
identifies the first double centralizer in Claim 106 for the
full simple list of any sufficiently late stage.
