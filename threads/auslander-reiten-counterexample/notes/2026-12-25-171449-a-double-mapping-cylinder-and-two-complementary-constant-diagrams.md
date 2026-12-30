# A double mapping cylinder and two complementary constant diagrams

Date: 2026-12-25T17:14:49+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

There is a way to construct ordinary Auslander–Reiten
counterexamples in which **both pieces of the witness are
specified by their supports**. In the example using one
undirected cycle, put a line wherever the support says
to, with constant maps there and zero extra differentials.

There are two copies of a product with a common comparison
diagram between them. In topological terms the maps are

    C² × S¹   ←   ∂(C²) × (S¹ ∨ S¹)   →   C² × S¹,

where C is a cone on the circle, C²=C×C and
∂(C²)=(S¹×C) ∪ (C×S¹). Both maps include the boundary.
One keeps the first circle of the wedge and collapses
the second. The other keeps the second and collapses
the first. We use a short interval between the marked
points as a model of the wedge. The degree-three class
is the orientation of ∂(C²). The last test is whether
the two maps on first cohomology give a basis.

§1 specifies the construction from a graph and the
operations on its two modules. §2 gives the algebraic
theorem over any field and a criterion for changing
the maps.
The proof is in §§3–5. §6 realizes the extension by one
simplex. All cited repository proofs have status
proved/agent. Use finite left modules over a field k.

## 1. The diagram of a single cycle

Take a finite connected acyclic quiver Q with as many
arrows as vertices. A pair of parallel arrows suffices.
For a poset take an alternating cycle of even length at
least four, for example the nonempty proper faces of a
triangle. Pick a vertex p. Cut one edge a to get a tree.
Choose a unit q of infinite order, for instance 2 in
characteristic zero.

Use the following diagrams of vector spaces.

* **Q.** Include a square-zero operator d at each vertex.
  All arrows intertwine these operators, with the rule
  Y(a)d=q dY(a) at the cut edge.
* **C.** Give Q a terminal vertex t, without d. The maps
  into t agree along every arrow and kill d.
* **J.** In C×C leave out (t,t). In products require all
  operations in different coordinates to commute.
* **W.** Take two copies of Q and a vertex o. Put an arrow
  from p in each copy to o. There are no further conditions
  on these two arrows. There is no d at o.

Use two copies of the **end diagram** D=C×C×Q and the
**middle diagram** H=J×W. Take representations U,V on
the ends and Z in the middle, with two maps of H-diagrams

    F₁ U → Z ← F₂ V.                                                     (1)

For Fᵢ restrict the first two coordinates to J. On the
last coordinate keep the given representation on branch i.
On the other branch put the constant diagram with value
the space at p, using zero differential there in this
coordinate. Use that same space at o with both maps into
it the identity. Carry along the other two actions.

These are all the rules for the algebra Γ. If Q is an
alternating cycle, then apart from the d operators the
whole diagram is a **poset**. Indeed both maps H→D on
indices are order preserving. For a point u on end i
and z in the middle impose u≤z precisely if u≤Fᵢ^{ind} z,
where Fᵢ^{ind} is the indicated index map. There are
no other comparisons between pieces. Commutativity
for this order is exactly the naturality in (1) for
the underlying diagrams. Retain the stated rules for
d, including naturality for d in (1). In particular
the differential on the collapsed branch kills the
incoming map from that end.

### The module

Let X be the constant line on the **first end** and
zero elsewhere. Let Y be the constant line on the
**complement**, the second end and the middle. On each
support all the ordinary maps are 1, and all the d
operators are zero everywhere. Here Ω denotes the kernel of a projective cover. Take

    0 → Y → Z₀ → Ω³ X → 0                nonsplit,
    K = Ω⁶ Z₀.                                                         (2)

Compute these covers over Γ throughout.
**The extension space is one-dimensional.** All nonsplit
choices are isomorphic. The module K is nonprojective
and Extⁱ(K,K⊕Γ)=0 for all i>0.

The entire description applies to any finite directed
category with the k-cohomology of a circle, with the
[integer labels, choice of q and regular bound](2026-12-25-153807-a-constant-diagram-on-any-finite-category-with-the-cohomology-of-a-circle.md#3-the-calculation-for-general-diagrams)
there. Use q raised to the corresponding integer in
each commutation rule. Take 3 max(2,ℓ) in place of 6,
where ℓ is the longest string of nonidentity arrows.

## 2. Algebraic form and the exact test for the maps

Write [U,V] for all ordinary Ext, including Hom. Fix
a finite-dimensional algebra R, a finite R-module M,
an idempotent e and integers a≥1,h≥0 with

    dim eM=1,               [M,M]=k·1 ⊕ k·x,        |x|=a,
    Ext^{>h}(M,R)=0,        top I_R(M,M)≤l=−2a−3,                        (3)
    I_R(M,M)=RHom_R(M,R)⊗ᴸ_R M.

The top is the highest degree of nonzero cohomology,
with top −∞ allowed. Identify eM with k. This is the
same input as in the [tensor cube](2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md)
with the [finite weakening](2026-12-25-155402-a-cycle-of-complexes-for-a-one-sided-ext-calculation.md#3-the-bound-needed-by-the-cube).
The graph in §1 gives (3) for a=h=1 with zero I by
[the quiver test](2026-12-25-153807-a-constant-diagram-on-any-finite-category-with-the-cohomology-of-a-circle.md#2-the-elementary-quiver-calculation)
and [the calculation on a twisted differential](../../representation-at-infinity/notes/2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md#2-both-tests-from-one-projective-resolution).
Over every field the [two Kronecker blocks](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#4-the-input-over-every-field-consists-of-ordinary-modules)
with [four evaluation cones](2026-12-25-162711-four-evaluation-cones-give-the-successor-on-the-two-kronecker-blocks.md)
and the finite complex construction there give (3) for a=1.

Form the cone B by adjoining a sink t to R, with new
row M* and scalar diagonal, where * is vector-space
duality. Thus a module is an R-module U with a map
U→M⊗U_t. Let L be the injective at t, given by M→M
with sink k. Use T=L⊠L over B⊗B. Here ⊠ is the external
tensor product. Write C₀ for the corner algebra on all
pairs except (t,t), r for restriction, and T₀=rT.

For m≥1 form W with m branches over R and one sink o.
Its modules are

    V₁,…,V_m,       V_o over k,         eV_j → V_o     for 1≤j≤m,

where each V_j is an R-module. Put P=(M,…,M,k) with
all maps identities on the given line. For any subset
A⊆{1,…,m} define G_A on R-modules U by

    branch j∈A        U,
    branch j∉A        M⊗eU,
    centre o          eU,

with identity maps to the centre. Thus G_A M=P.
This uses the [two axes construction](2026-12-16-153307-the-two-axes-are-a-wedge-of-arbitrary-derived-endomorphism-algebras.md#2-the-wedge).

Set D=B⊗B⊗R and H=C₀⊗W. For two subsets A₁,A₂ use

    F_i=r⊠G_{A_i}: D-mod → H-mod,       N=T⊠M,        F_i N=T₀⊠P=U₀.

These are exact functors, given by tensoring with
their values on D with the natural right action.
Let Γ be the algebra of (1), with diagonal D,D,H
and last row F₁D,F₂D,H. Use the Γ-modules

    X=(N,0,0),                    Y=(0,N,U₀)

with the identity arrow into U₀ in Y. Put

    d=2a+1,             b=max(h,a+1),             n=3b.

**Theorem.** There is a unique line of extension classes

    0 → Y → Z₀ → Ωᵈ X → 0.

For any nonsplit one, Ωⁿ Z₀ is nonprojective with
zero positive regular Ext. It violates ARC **if and
only if** the two indicator columns of A₁ and A₂ give
a basis of kᵐ. Equivalently m=2 and the two subsets
are distinct and nonempty. The same holds for every
larger n.

In fact if u is the rank of the two columns, the
only possibly nonzero positive self-Ext dimensions are

    degree a      2−u,                  degree a+1      m−u.             (4)

In particular it is possible to see exactly what fails
if both end maps keep the same branches. The symmetric
choice in §1 gives the identity matrix. Keeping both
and keeping the first gives columns (1,1) and (1,0).

## 3. The two factors of the middle

Here are the comparisons for the boundary of the two
cones. Write J for the simple projective at t and M⁰
for M extended by zero there. The sequence J→L→M⁰
and restriction give

    [L,L]=k,           [L,M⁰]=[M,M],            [L,J]=k in degree a+1.

Indeed restriction to R preserves projectives, with
exact right adjoint extension by zero. The scalar of L
maps to the identity of M. In particular Ext from L
to a B-projective vanishes above b, by the submodule
at t and the projective restriction. Restriction r
also preserves projectives, since the removed corner
is a sink. Its right adjoint r_* is extension by zero.
The sequence J⊠J→T→r_*T₀ therefore gives

    [T,T]=k,                 [T₀,T₀]=k·1 ⊕ k·c,               |c|=d.    (5)

Indeed the missing corner receives the product class
in degree 2a+2. This is the join calculation. Regular
Ext from T and T₀ vanishes above 2b, by tensoring the
bounds and using the same corner sequence on projectives.
For T₀ it suffices to test into restrictions of
projectives, since these contain all corner projectives.

Use the [finite-component Hom calculation](2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md#3-why-the-same-lists-apply-after-shifting).
On projective resolutions keep just maps with finitely
many nonzero components in each homogeneous map. This is
I, by termwise evaluation and the direct-sum totalization.
In the target one can also use a specified complex,
as in applying a functor to a resolution. The bounds here are

    top I_B(L,L)≤a+1,              top I_{C₀}(T₀,T₀)≤l+a+1.              (6)

In detail, I_B(L,M⁰)=I_R(M,M), by discarding the
contractible target subcomplex at t and using restriction.
So I_B(L,J)→I_B(L,L) has cone of top ≤l. The source
is the full Hom complex up to quasi-isomorphism, since
J is projective. The external tensor square of the map
therefore has cone of top ≤l+a+1 by changing one
factor at a time. This cone is I_{C₀}(T₀,T₀). Indeed on
the resolution of T the subcomplex at the double sink
resolves J⊠J by projectives. The quotient is r_* of
the restricted resolution. Use adjunction in every
component. All these comparisons commute with the
maps from finite-component to full Hom.

For the wedge the resolution by induction from the
branches and the centre gives for any W-module V

    RHom_W(P,V) ≃ fib( ⊕_j RHom_R(M,V_j) ⊕ V_o → V_o^m ).              (7)

The map subtracts the common centre map from each
branch map on eM followed by the structure map. To
verify the formula, map the sum of the inductions
of M from the branches and k from the centre onto P.
The kernel is supported at the centre, one k for
each arrow source eM. The inductions are exact and
preserve projectives, proving (7).

Consequently [P,P] consists of k in degree zero and
kᵐ in degree a. The map on degree-zero cohomology
inside (7) is onto. Projection to the branches in
degree a identifies the action of G_A on x with the
indicator column of A, since the other copies use
only vector spaces. Also

    Ext^{>b}_W(P,W ⊕ G_A R)=0.                                          (8)

Indeed the branch restrictions of a projective are
projective. On G_A R the other possible terms use M
itself. At the centre the bound one suffices.

We need two versions of (7) with finite-component
maps. Resolve P on the target side, or apply G_A to
a resolution of M. The same exact sequence of
induced sources gives (7) with finite-component Hom
throughout, using the induced projective resolutions.
For an actual target resolution of P, restricting
to any branch gives a projective resolution of M,
and the centre complex is homotopy equivalent to k.
In the second version an unchanged branch again
gives the resolution of M. A collapsed branch gives
a complex homotopy equivalent to M since the vector
space resolution at e is split. Thus

    top I_W(P,P) ≤ 1,             top I_{G_A}(P,M) ≤ a,                 (9)

where the latter uses G_A on the target resolution.
Indeed the branch bounds are l for a resolution and
a for M itself, and taking the fibre at the centre
can add a term of degree one.

## 4. Three inductions and the effect of taking syzygies

Use J₁,J₂,J₀ for induction from the two ends and the
middle in (1). For example J₁ V=(V,0,F₁ V) with the
identity arrow and J₀ V=(0,0,V). These functors are
exact and preserve projectives. We have

    0 → J₀ U₀ → J₁ N → X → 0,           Y=J₂ N.                         (10)

By adjunction this gives

    [X,X]=[Y,Y]=[M,M],             [Y,X]=0,
    [X,Y]^{i+1}=[U₀,U₀]^i=([T₀,T₀] ⊗ [P,P])^i.                         (11)

Use zero groups for negative ordinary degrees. The
mixed list before increasing degrees by one has
degrees 0,a,d,d+a and dimensions 1,m,1,m respectively.
The two actions on c⊠1 are the two columns of §2,
up to signs. Indeed (10) is natural in its end module.
The action from X is restriction by F₁ on this
resolution triangle, and the action from Y is by F₂
on its middle entry. The sign convention for the
connecting map does not affect rank. In particular
Ext¹(ΩᵈX,Y) is a line by ordinary dimension shifting.

Testing into a projective gives

    Ext^{>3b+1}(X,Γ)=0,               Ext^{>3b}(Y,Γ)=0.                   (12)

For the ends use N against D. For the middle one
tests U₀ against H,F₁D,F₂D. These tests stop at 3b
by (5), its regular bound and (8). Thus for Z₀ of
§2 the regular bound is 3b by dimension shifting.

Here is why the lists (11) control the syzygies.
Let Q(U,V) be the quotient of full Hom on projective
resolutions by finite-component Hom. We give the
details since **a collapse need not preserve projectives**.
As in [the resolution proof for two inductions](2026-12-25-131557-the-last-comparison-from-one-marked-sphere-over-any-field.md#3-the-part-of-the-comparison-carried-by-projectives),
for I between two induced modules, use adjunction on
the resolutions. When the source is induced from the
middle, the target is its actual restriction there.
In the table a dash denotes the zero complex. Entries
are upper bounds on top I, with sources on the left.

                    J₁ N           J₂ N          J₀ U₀
    J₁ N            l+2a+2         —             —
    J₂ N            —              l+2a+2        —
    J₀ U₀           l+2a+1         l+2a+1        l+a+2

Indeed the two end diagonal terms are I_B(L,L)
twice tensored with I_R(M,M). The middle diagonal
is I_{C₀}(T₀,T₀)⊗I_W(P,P). From the middle to an
end we get I_{C₀}(T₀,T₀)⊗I_{G_{A_i}}(P,M), since r
takes a resolution to a projective resolution.
This proves the bounds by (6),(9). The tensor
formulas for I use direct sums, so follow by
regrouping the components of the tensor resolutions.

Finite-component Hom respects triangles of resolutions
by using horseshoes split in each degree. Replacing
the source J₁N by X can increase a bound from the
bottom row by one. In the target it can only decrease
the contribution from the last column by one. Thus
each I between X,Y in either order has top ≤−1.
In particular the lists (11) and their products
agree with H*Q in degrees ≥0.

## 5. The single comparison

The quotient Q ignores bounded complexes of projectives
in either entry. Hence it shifts both variables by
syzygies with the usual signs. This follows from the
triangle of the projective cover, or just taking tails.
In particular for X′=ΩᵈX the mixed list in Q satisfies

    H^{1+i} Q(X′,Y) = [U₀,U₀]^{d+i}                         (i≥0).

The class of the extension in §2 is a generator at
i=0. Indeed the dimension shift here uses the same
connecting maps as the ordinary comparison at degree
d+1 in (11). The reverse group H*Q(Y,X′) is zero
**in every degree** by the two zero entries from
J₂ N in the table and (10).

The self-map sequence of Z₀ in Q now compares
the diagonal self-maps of X′ and Y with maps from
X′ to Y raised by one degree, by the difference of
the actions on this generator. To see this, use a
horseshoe for Z₀. The triangular part of its Hom
complex modulo finite components computes all the
cohomology, since the remaining quotient is Q(Y,X′).
Projecting the triangular part to the diagonal has
kernel Q(X′,Y), and the connecting map uses exactly
the off-diagonal differential representing the extension.

At degree zero k² maps onto k by subtraction. At
positive degrees only the comparison at a is nonzero,
with the two stated columns up to signs. Its kernel
and cokernel give (4) in Q. The common identity at
degree zero lifts and is nonzero, proving infinite
projective dimension. By (12) the module Ωⁿ Z₀ has
zero positive regular Ext. Finite-component Hom
from this module to its own resolution therefore
has no positive cohomology, by filtering finite
truncations by target position and taking their
union. Thus Q computes exactly its positive self-Ext.
Shifting both arguments back preserves Q. This proves
the theorem.

## 6. Choosing the extension by one simplex

Here is an alternative to finding a nonsplit extension
by solving linear equations. Take Q to be an alternating
cycle. Ignore all differentials at first. On J in §1
choose **any** maximal chain of length three. Use the
cochain with value 1 there and 0 on the other chains
of length three.

To see that this works, orient the polygon and let u
be the sum of its edges with the corresponding signs,
using the increasing order for the basis of edges.
Coning the edges to t gives a two-chain v in C
with boundary u. In J there is the three-cycle

    v × u − u × v.

Here the cross product of two increasing chains sums
over all paths interleaving their steps, signed by
the shuffle. The boundary formula follows by cancelling
successive steps in different factors in pairs, and
by the alternating face signs for steps in one
factor. Every chain of length three occurs in the
displayed cycle with coefficient ±1. Indeed one
factor is a full cone triangle and the other an edge
in Q, since both cone points together are omitted.
The projections and the order of the steps recover
the summand. Thus our cochain is closed by dimension
and pairs nontrivially with this cycle in every
characteristic.

By the [projective resolution by strings](2026-12-25-153807-a-constant-diagram-on-any-finite-category-with-the-cohomology-of-a-circle.md#3-the-calculation-for-general-diagrams),
this is an Ext³ class of the constant diagram on J.
Give all diagrams in a representing extension zero
differentials. The class stays nonzero because forgetting
the differentials is an exact left inverse. By (5)
it gives c. Tensor the extension with P on W and
induce by J₀. Push out at its target by J₀ U₀→Y
and splice at its source with (10). This is the
generator of Ext⁴(X,Y) by the adjunction and connecting
map of (11). Ordinary dimension shifting along the
first three projectives of X gives the short exact
sequence (2). Thus the topological orientation itself
specifies the extension.

In the version with a directed category in place of
the polygon one may always use the line in §2 directly.
The recipe needs neither a choice of a basis for
Ext¹(M,M) nor a lift of it to an operation on all
modules.
