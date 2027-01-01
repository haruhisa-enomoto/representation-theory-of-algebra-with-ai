# Resolving all diagrams with no socle at the interior of the grid

Date: 2027-01-01T07:17:56+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be self-injective of finite representation type, and assume the
monomorphisms over its stable Auslander algebra F have finite type.
Write H=L⊗L for two copies of the linearly oriented path algebra
on three vertices, oriented 1→2→3, and R=H⊗A. Use the generator
W in the [criterion for a three-by-three grid](2027-01-01-070552-exact-corner-and-generator-dimensions-for-a-three-by-three-grid-with-coefficients.md).
Then the following hold.

* Every diagram X of A-modules in which the two outgoing maps
  at each vertex (i,j) with i,j≤2 are jointly injective has a
  proper add W resolution of length at most one.
* The class add W is closed under ordinary syzygies over R.

This includes every torsionless diagram. Such diagrams have all
transition maps monic since they embed into projectives. The first
assertion also includes the sum of a diagram monic in just the
first direction and one monic in just the second, and all
subdiagrams of such a sum.

## The last obstruction for an arbitrary diagram

Use the notation of the
[pair of flags argument](2027-01-01-070000-a-proper-generator-for-squares-of-modules-and-a-reduction-for-pairs-of-flags.md#restricting-the-transpose-argument).
Thus M is the sum of nonisomorphic indecomposable A-modules,
E₀=End_A(M), E=H⊗E₀, U=H⊗M, and P=Hom_R(U,X). Write D
for vector-space duality. Set

    C_H=Ext_H²(DH,H),   C₀=Ext_{E₀}²(DE₀,E₀),    C=C_H⊗C₀.

In the Ext groups defining C take the dual regular module
on the left, so C is a right module. Let B be the quotient
H₂⊗H₂⊗F, with the sink removed from each chain. As before
C∈add B and W=U⊕Y_V, where V is the proper generator in the
[square approximation](2027-01-01-070000-a-proper-generator-for-squares-of-modules-and-a-reduction-for-pairs-of-flags.md#the-square-approximation)
over F and Hom_R(U,Y_V)=Ω_E² V. For any X the restriction of
P to E₀ is projective by evaluation at the vertices. In
particular pd_E P≤2. For instance use the tensor product
of the usual two-term path-algebra bimodule resolutions in
the H direction. For a line the terms of this resolution
are sums of representable pairs on the vertices and on
the arrows, with differential the difference of the two
ways of adjoining the arrow. Exactness follows path by
path by considering all cuts of that path. Tensoring
with P accordingly gives E-projectives.

For every B-module L there are natural isomorphisms or vanishings

    Ext_Eⁱ(L,P)=0  (i<2),
    Ext_E²(L,P)=Hom_B(L,t Ext_{E₀}²(F,P)),

where t restricts to the largest submodule supported on the
two-by-two square, and Ext in E₀ is applied at every vertex.
Indeed Ext_{E₀}ⁱ(F,P)=0 below degree two by grade and projectivity.
Apply Hom_{E₀}(F,−) vertexwise to an injective resolution of P
over E. This produces injectives over H⊗F by adjunction, and the
resolution restricts to injectives over E₀ since induction is exact.
The first two degrees of this complex are split exact up to their
images, so applying Hom from L computes degree two as the Hom
into the degree-two cohomology. This proves the formulas. In
particular 𝒥X=Ext_E²(V,P) always has projective dimension at
most one over End_B(V).

Suppose now Hom_H(C_H,P)=0. This holds under the stated
joint injectivity condition since C_H is supported on the
two-by-two square, where any nonzero image has a nonzero
joint kernel. We claim the natural identity

    D Ext_E²(P,E) ≅ Ext_E²(C,P).                                   (1)

To see this, compute the left side as Tor₂^E(P,DE). Using the
tensor product of projective resolutions of DH and DE₀ and
first taking homology in the E₀ direction gives

    Tor₂^H(P⊗_{E₀}DE₀,DH) = Hom_H(C_H,P⊗_{E₀}DE₀).

Here the equality follows from the leftmost kernel in a
length-two projective resolution of DH. On the other hand,
by the same grade argument as for L the right side of (1) is

    Hom_H(C_H,Ext_{E₀}²(C₀,P)).

We compare the targets directly. Dualize a length-two projective
resolution of the left E₀-module DE₀ into the regular module,
obtaining a complex of right projectives Z⁰→Z¹→Z² with
cohomology K⁰,K¹,C₀. The module K¹ is supported on F since
the left projectives at the projective A-labels are injective.
Indeed on those labels Hom_A(Q,M)=D Hom_A(M,νQ) by Nakayama
duality for projective Q. Hence Hom_{E₀}(K¹,P) and
Ext_{E₀}¹(K¹,P) both vanish by grade. Consequently maps from
ker(Z¹→Z²) to P equal maps from im(Z⁰→Z¹) to P by restriction.
The presentation of C₀ now gives an exact sequence

    0 → Ext_{E₀}²(C₀,P) → P⊗_{E₀}DE₀ → Hom_{E₀}(K⁰,P).

Indeed the middle term is Hom_{E₀}(Z⁰,P) modulo the image of
Hom_{E₀}(Z¹,P), and restriction to K⁰ has exactly the indicated
kernel. These identifications are natural, including the extra
module actions by comparison of resolutions. The last term
embeds as an H-module into a sum of copies of P. Applying Hom_H
from C_H therefore gives (1).

## The approximation

Take a right add W approximation W₀→X with kernel K. It is
exact on Hom from U and induces an epimorphism on 𝒥 since

    Hom_R(Y_V,X)/[U]=Ext_E²(V,P)

as before by the grade-four calculation. This works for all
X since Hom_R(U,−) is fully faithful on all diagrams. Thus 𝒥
takes the sequence to a short exact sequence, and 𝒥K is
projective. Formula (1) holds for both W₀ and X, so the map
on Ext_E²(−,E) is injective as C∈add V. The same long exact
sequence as for pairs of flags gives

    Ext_E¹(Hom_R(U,K),E)=0.

The kernel belongs to the category of intersection diagrams
since W₀ does. At this point the last paragraph of the pair of
flags proof applies unchanged. More generally it proves the
useful test for any intersection diagram Y

    Y∈add W  ⇔  Ext_E¹(Hom_R(U,Y),E)=0 and 𝒥Y projective.          (2)

In fact choose a map Y_L→Y, for L∈add V, inducing an
isomorphism on 𝒥 and add an approximation by U. By (1)
the map induces an isomorphism on second Ext. The first
Ext groups both vanish, so the kernel has projective image
under Hom_R(U,−), and the inclusion of the kernel splits by
the first Ext vanishing on Y. This proves (2) and the
resolution bound.

## Syzygies

For an intersection diagram Y the ordinary syzygy Ω_R Y
is again an intersection diagram. We verify both conditions
in (2). The group Ext_E¹(Hom_R(U,Y),E) classifies extensions
of Y by U split at every vertex. Indeed take an add U
approximation, which is split epic at each vertex since M
is an additive generator, and calculate both groups as the
same cokernel of Hom on its kernel. These vertexwise split
extensions remain in the category of intersection diagrams
because their underlying H-modules are projective. For this
last description, over k two flags of subspaces split
simultaneously by choosing complements of the sums of the
two preceding intersections at each position. Thus being
an intersection diagram is equivalent to being H-projective.

Consider the exact category of all H-projective R-modules
with all short exact sequences between them. It is Frobenius
with the ordinary R-projectives as projective-injectives.
Indeed for any such Y there are the action epimorphism from
Y⊗_k A and the adjoint embedding into Hom_k(A,Y), both split
over H by using the unit of A. These objects are R-projective
by self-injectivity of A. Projectivity and injectivity in the
exact category follow by induction and coinduction from H,
using H-split exactness. Hence syzygy is an autoequivalence
on the stable category and transports first extension groups.
It preserves the subgroups of vertexwise split extensions:
evaluation at each vertex is exact and sends projective-injectives
to projective-injectives over A, so commutes with syzygy in
stable categories. The subgroups in question are the kernels
of all the resulting maps on first extension groups. For U
the syzygy acts on each rectangular suffix by the syzygy of
its value, up to projectives. Thus Ω_R U and U have the same
additive closure in the stable category. This proves invariance
of the first vanishing in (2).

For the other condition put Z(Y)=Ext_{E₀}²(F,Hom_R(U,Y)).
Its component at an indecomposable nonprojective label T
of A is naturally

    Z(Y)_T = stable Hom_A(Ω_A² T,Y)

vertexwise. Use the length-two E₀-projective resolution of
stable Hom_A(M,T) coming from an ordinary projective
presentation of T. Its last cokernel after applying Hom
into Hom_A(M,Y) is exactly the displayed stable Hom, since
projectives are injective. Comparison by lifts gives the
indicated action on labels. Thus Z(Ω_R Y) is obtained
from Z(Y) by the autoequivalence of F-modules induced by
syzygy on the stable category of A, or its inverse according
to the pullback convention. This commutes with t. The
square tests V are preserved since their construction uses
all monomorphisms and only kernels, cokernels, direct sums
and the given morphisms. Finally 𝒥Y=Hom_B(V,tZ(Y)) is
projective exactly when tZ(Y)∈add V by the generator
property. The second condition in (2) is therefore invariant
as well, proving syzygy closure.
