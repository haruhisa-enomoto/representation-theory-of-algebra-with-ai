# The image of the interval limit and maps between tilting generators

Date: 2026-12-12T22:41:21+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [minimum model](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)
(B,K) over algebraically closed k, the strict cut (t,f), its
separator θ, the [interval limit](2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md)
R and the [target on long labels](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
F. Thus both contain B, and we have the map R→F over B from restriction
to germs. Use left modules and k-duality D.

## A description by finite tensors

Let A₀ be the image of R in F. For T∈t and V∈f put K(T,V)=T⊗ₖD V,
a B-bimodule. The map

    Hom_{Bᵉ}(K(T,V),R/B) → Hom_{Bᵉ}(K(T,V),F/B)                   (1)

is an isomorphism. The target is naturally Hom_B(τ_B T,V).
Moreover R/B is the sum of all the images of the maps on the
left, and A₀/B is the sum of the images on the right.

In particular if the original interval simples stabilize then
**all** the indicated maps into F/B have images in the same finite
stage modulo B. Conversely this containment forces stabilization.
The tensor statement involves individual maps into a quotient by B.
It need not follow formally from the existence of an exhaustion
constructed by tensor maps into successive quotients.

To prove this recall the [elementary stage calculation](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md#obtaining-a-tensor-at-any-stage),
at the initial stage B. The right side of (1) is

    Hom_{Bᵒᵖ}(D V, Ext¹_B(T,B)) ≅ Hom_B(τ_B T,V).

On the left, the same connecting map is injective since Hom_B(T,R)=0.
Thus (1) is injective. For surjectivity take a map α into F/B
and pull back F→F/B along it, obtaining a bimodule extension

    0 → B → E → T⊗ₖD V → 0.

Write h:τ_B T→V for its connecting class under the identification
above. For every finite B-module X with

    Hom_B(T,X)=0=Hom_B(X,V),

restriction Hom_B(E,X)→Hom_B(B,X) is bijective. Only surjectivity
needs proof. For any map B→X of value x at 1, push out the extension
and test its class on each copy of T indexed by a vector λ∈D V.
Dualizing the projective resolution as in the
[pullback calculation](2026-12-12-191553-building-the-interval-limit-by-extensions-and-radical-quotients.md#the-bimodule-extension-is-an-algebra),
the natural surjection Hom_B(X,τ_B T)→D Ext¹_B(T,X) pairs a:X→τ_B T
with this class by λ(h a(x)). This is zero since Hom_B(X,V)=0.

Both tests hold on the entire defining category H_i of every
sufficiently late classical interval. Indeed its lower torsion class
contains T and its upper perpendicular contains V. Extend every
x:B→X uniquely to E. Evaluating these extensions at elements
of E gives a B-bimodule map E→S_i to the algebra of natural
operators, restricting to the given inclusion on B. Naturality in
X and compatibility with right multiplication in B both follow
from uniqueness. Passing to R and reducing modulo B gives the lift
of α by the connecting calculation. This proof does not equip E
with an algebra structure.

To see the generation assertion, take a lower classical tilting
generator M of an interval and N=τ_B M. We may suppose Hom_B(M,B)=0.
As in the [tensor generator proof](2026-12-12-191553-building-the-interval-limit-by-extensions-and-radical-quotients.md#tensor-generators),
S_i/B is generated on the left by M. The class in D N≅Ext¹_B(M,B)
of each map M→S_i/B kills the torsion radical tN. Indeed tN lies
in H_i, so every map B→tN extends to S_i, and pushout gives zero.
Use the pairing above or the tensor formula for the projective
resolution of M. Now (1) for V=N/tN lifts the inclusion
D V→D N. Its evaluations as λ ranges over D V contain all these
maps after passage to R/B by injectivity of the connecting map.
This proves generation. The finite image criterion follows from the
dichotomy and the image statement of Claim 95.

## A rank formula

Near θ denote by U_g the two-term presilting complex at an integral
weight g and put M_g=H⁰U_g, N_g=H⁻¹νU_g. Write ν for the Nakayama
functor. Choose the neighborhood in direction so the complexes are
projective resolutions and their Nakayama images shifted injective
resolutions. This follows by strictness on the dual regular and
regular modules. For a finite stage A⊆F, shrink further so that
A⊗_B U_g is presilting and a resolution as in Claim 95. Use

    Z=A/B,      L_C=(dim e_i C e_j)_{ij}      for C=B,A,

with primitive vertex idempotents of B. Let r_A(g,h) be the rank
of extension of scalars on Hom(U_g,U_h) in the homotopy categories.
It is the rank on maps M_g→M_h after applying A⊗_B −. Then

    r_A(g,h) = gᵀ L_B h + E(g,h) − k_Z(g,h),                      (2)
    k_Z(g,h) = dim Hom_{Bᵉ}(M_g⊗ₖD N_h,Z),

where E(g,h)=dim Hom(U_g,U_h[1]).

Indeed the first two terms give the source dimension by Euler.
Use the triangle of U_h→A⊗_B U_h→Z⊗_B U_h and adjunction.
The kernel of the map on Hom is Hom(U_g,(Z⊗_B U_h)[−1]) since
A⊗_B U_h is a resolution. The kernel in degree −1 of the two-term
tensor with Z is Hom_{Bᵒᵖ}(D N_h,Z), by dualizing the Nakayama
presentation. Applying Hom from M_g gives exactly the term in (2).

The formulas have continuous extensions, homogeneous separately,
to a smaller real cone by local integral coverage. For k_Z fix h
and apply the submodule support formula to Hom(M_g,X) with
X=Hom_{Bᵒᵖ}(D N_h,Z). Thus the function is convex in g,
nondecreasing in each coordinate and Lipschitz with constant
O(‖h‖) since dim X=O(‖h‖). Use the opposite formula for h with
weight −h and the right module D N_h. This gives separate convexity,
now nonincreasing in h, and the second bound. The usual support
formulas give continuity of E in the same way.

## A condition for stationarity

Call g lower if M_g∈t and h upper if N_h∈f. This includes full
chambers approached from strictly below and strictly above θ
coordinatewise. The following are equivalent.

1. The simple restrictions for the original interval construction
   stabilize.
2. There is a fixed finite stage A of F such that r_A(g,h)=0 for
   all sufficiently close lower g and upper h in direction.
3. There is such a stage with r_A(g_i,h_i)=0 on a sequence of
   lower and upper chamber interior points approaching θ in direction
   from strictly below and above coordinatewise.

Indeed in case 1 take A=A₀. In (2) the Hom defining k_Z then
agrees with the Hom into F/B by (1). Its dimension is

    hom_B(N_g,N_h) = hom_B(M_g,M_h).

Here N_g=τ_B M_g and the equality uses the equivalence on bounded
complexes of projectives and injectives given by ν. This proves 2
and hence 3. Conversely in case 3, equality of the Hom dimensions
shows that all bimodule maps M_{g_i}⊗D N_{h_i}→F/B factor through
A/B. Every T∈t is generated by M_{g_i} for large i, by strict
positivity on its nonzero quotients. Dually each V∈f is cogenerated
by N_{h_i}. Precompose any map K(T,V)→F/B with the resulting
surjection from copies of M_{g_i}⊗D N_{h_i} to prove case 1.

In particular in the stationary case there is a fixed finite stage A
such that on **every** sequence of nonzero integral x approaching
θ in direction,

    1 ≤ r_A(x,x) = o(‖x‖²).

The lower bound uses the identity and injectivity on projective
K₀. The upper bound follows from r_A(θ,θ)=0 by continuity. Meanwhile
the source and target dimensions are each bounded below by a
positive multiple of ‖x‖², by strict positivity at θ of the
[two quadratic forms](2026-12-12-210451-positive-quadratic-values-tending-to-zero-on-the-interval-images.md#strict-positivity-at-each-finite-image).
Every full tensor extension with bimodule quotient
T⊗D V has surjective endomorphism transfer sufficiently close to θ,
by the [rank argument](2026-12-12-191553-building-the-interval-limit-by-extensions-and-radical-quotients.md#the-rank-argument).
Indeed the term k in (2) is then the product g[T]·(−h[V]) near θ.

## Canonical implications

The finite tensor description (1) applies before deciding escape.
The stationary alternative forces vanishing on the indicated
crossing maps and subquadratic image on the diagonal. A lower bound
on the image cannot be inferred from the two endomorphism dimensions
alone.
