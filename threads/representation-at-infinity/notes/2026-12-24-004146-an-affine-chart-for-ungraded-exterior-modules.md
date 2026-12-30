# An affine chart for the stable category of an ungraded exterior algebra

Date: 2026-12-24T00:41:46+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A=Λ_k(x₀,…,x_n) over any field, with n≥0. The variables
anticommute and have square zero, also in characteristic two.
Use ordinary ungraded finite left modules. The top monomial coefficient
gives a Frobenius pairing. Thus C=Dᵇ(A-mod)/per A is the stable module
category. Points p of projective space have residue fields κ(p),
possibly transcendental over k. With coordinates λ over this field put

    d_p = Σ_i λ_i x_i,      r_p(X) = dim_{κ(p)} (ker d_p / im d_p)
                              on κ(p)⊗_k X.

This dimension is independent of the chosen nonzero coordinate vector
for p. Put V(X)={p | r_p(X)>0}.

**Theorem.** These V classify thick subcategories of C. They are the
projective supports of a finitely generated even central action as in
the [support theorem](2026-12-24-003514-where-an-approximation-fails-and-how-many-maps-it-needs.md). Consequently the counting
and [profile criteria](2026-12-24-003807-how-a-closed-point-detects-all-its-generalizations.md) apply to all these
subcategories.

More explicitly let U be a multiplicative set of nonzero homogeneous
polynomials in u₀,…,u_n containing u₀. Use the localization

    P = k[t₁,…,t_n][1/f(1,t₁,…,t_n) | f∈U].

Let W_U consist of the objects whose support has no point with every
f in U nonvanishing. There is a triangle equivalence

    C/W_U  ≃  K₁(proj P),        X ↦ (P⊗_k X, x₀+Σ_{i>0} t_i x_i).    (1)

On the right take the homotopy category of finite projectives with
a square-zero differential, with no grading. In particular the
endomorphism algebra of the surviving simple k is P. The result is
before any idempotent completion.

This uses the linear differential of BGG and the support method of
Hopkins–Neeman. For comparison the input to the BGG correspondence
discussed by Kerner–Zacharia,
[arXiv:1701.01149v3](https://arxiv.org/abs/1701.01149v3), source
lines 85–99 and 156–166, consists of **graded** modules. Liu–Pollitz,
[arXiv:2502.13806v2](https://arxiv.org/abs/2502.13806v2),
source lines 229–269, work with dg modules over a Koszul complex.
In characteristic two the support classification for elementary
abelian groups is classical. We give the argument for the ungraded
chart and classification, making no priority assertion.

## 1. Central operators

Let H=k[u₀,…,u_n]. Identify H with Ext_A^*(k,k), the u_i having
degree one, by the standard Koszul resolution. Here are details
recording the central operators and the signs. In homological degree
m the bimodule resolution has free generators e_a, with a a vector
of nonnegative integers of sum m. Its differential is

    ∂e_a = Σ_i (x_i e_{a−ε_i} + (−1)^m e_{a−ε_i} x_i),

with missing terms zero and augmentation multiplication. Its square
is zero by the exterior relations. After tensoring on the right with
k one gets the left resolution with differential the first sum.
Exactness there can be checked in each multidegree b. A basis in the
strand consists of x_F e_{b−1_F} for subsets F of the support of b,
where x_F is the ordered monomial. The differential adds one index
with its exterior sign. For nonzero b this is the contractible simplex
complex, contracted by removing a fixed index with its sign. Degree
zero accounts for the augmentation. Filtering the bimodule complex
and augmentation by powers of the radical on the right now proves
exactness, since the associated graded sequences are copies of this
augmented left resolution.

On the left resolution, lowering the i-th index by one with the
factor (−1)^{m−1} in degree m gives a degree-one comparison for u_i.
Products of these maps commute and give the dual monomial bases
in cohomology, up to the common sign (−1)^{d(d−1)/2} in degree d.
Indeed evaluation at the augmentation on degree d picks exactly
the indicated exponent vector. For even d the same lowering by the
whole vector with that sign on the bimodule resolution is a chain
map to the d-fold shift. Their products realize the even subring
R=H^{even} and restrict to the corresponding classes on k.
Tensoring the resulting bimodule maps in the derived category
gives central transformations on bounded complexes and on C.
Equivalently these are the usual even Hochschild operators. One can
fix the common degree-one convention by the extensions in Section 2.

All graded Ext between finite modules is finitely generated over R
by finite filtrations by k in both variables and noetherianity.
Passing to stable degree zero preserves this property. The even
Veronese has the same Proj as H. Support of nonnegative graded stable
maps from X to k equals support of the graded stable endomorphisms of
X. Indeed at any projective prime the use of all shifts is equivalent
to using the nonnegative part, and k generates C, so vanishing into k
implies vanishing into X. The converse follows from the identity.
Support is empty only for a projective module, since eventual
Ext-vanishing into k implies finite projective dimension. All the
cone and nilpotence assertions of Section 1 of the support note up
to formula (1) there use just finite generation, which we now have.

## 2. The affine quotient

Work first in B=Dᵇ(A-mod). For homogeneous f∈U take the morphism
f:k→k[deg f] and kill all its cones, as well as A. Write B_U for the
Verdier quotient by the resulting thick subcategory.

For every X in B,

    Hom_{B_U}(X,k[j]) ≅ (U⁻¹ Hom_B^*(X,k))_j.                         (2)

The H-action on the right is by postcomposition with shifts of maps
on k. To verify this, localize the entire graded Hom. It vanishes on
A since u₀ is inverted, and on every cone above since multiplications
by those f become isomorphisms on H. Hence it vanishes on the whole
kernel. For a denominator k[j]→Y its cone therefore gives an exact
sequence in which the image of the identity of k[j] lifts after
postcomposition with some shifted product from U. In other words
there is a Y→k[j+d] with composite such a product of degree d.
This proves surjectivity from the indicated fractions. If a numerator
becomes zero, some denominator out of its target kills it, and the
same extension argument kills it by a product from U. This proves
injectivity. The degree-j piece at X=k is identified with P by
dividing out u₀^j and setting u₀=1.

In K₁ the shift negates the differential and homotopies have the form
d'h+hd. Use the usual cones, equivalently the stable category for
sequences split on the underlying projectives, with contractible
disks as projective-injectives. Send a bounded cochain complex X to
the direct sum of its terms over P with differential

    ∂_X + (−1)^i (x₀ + Σ_{j>0} t_j x_j)     on the i-th term.

This commutes with cones and shift and sends homotopies to homotopies.
For a bounded acyclic X the output is acyclic. Eliminate the rightmost
nonzero coordinate of a cycle by a horizontal boundary and repeat,
using exactness in the horizontal direction. Every acyclic differential
on a finite projective over P is contractible, since its cycle module
has finite projective dimension and is its own syzygy in a projective
presentation. We use the finite global dimension of a localized
polynomial ring. Thus this defines an exact functor on B.

The regular module is sent to a contractible object, since the displayed
linear form belongs to a basis of the degree-one free P-module and
exterior multiplication has a contraction. The simple goes to (P,0).
Use for u_i the two-dimensional extension of k by k with x_i sending
the top generator to the socle generator and all other x_j zero.
These classes agree with the basis of Section 1, up to a common sign
fixed by the connecting-map convention. Their connecting maps under
the functor are multiplication by 1,t₁,…,t_n, respectively, with the
same convention. Thus all required cones vanish and (2) for X=k
shows full faithfulness on the shifts of k. Long exact sequences and
generation by k give full faithfulness on the whole quotient.

For essential surjectivity let D be any finite projective with square-zero
differential. Its homology has a finite free resolution over P. Indeed
a finite presentation descends after clearing denominators to a
polynomial ring, where one uses Hilbert syzygy in the finite free
resolution form, then localizes. Lift the first free map to cycles
and map the corresponding sum of (P,0) to D. The cone has homology
the first syzygy in that resolution by the exact sequence on homology.
Iterating reaches a contractible cone. Thus the shifts of (P,0) generate
by finite cones and sums, proving the equivalence for B_U.

## 3. The support test on a chart

A differential on a finite projective over a local ring is contractible
iff its residue differential is acyclic. If the residue is acyclic,
lift a basis of a complement of the kernel. These lifts together with
their images form a basis by the local basis criterion. Hence the
support of D in Spec P, given by nonzero residue homology, is also
the support of its homology module, by finite global dimension, and
of its endomorphisms in K₁, by the identity test. Homotopy morphisms
localize since they are kernels modulo images on finite Hom modules.

Take just the powers of u₀. Applying (2) at j=0 identifies maps
from the differential of X to (P,0) with the degree-zero localization
of Ext_A^*(X,k) at u₀. On any further local ring these maps are the
homology of the dual differential. This vanishes exactly when the
original differential is contractible, by finite global dimension
and double duality. The localized degree-zero piece detects the
projective support on this chart since u₀ becomes a unit of degree
one. Restriction from H to the even subring gives the same test,
or use the two parity pieces and multiplication by u₀. Thus the
support from Section 1 is exactly the r_p test on this chart. The
other coordinates give the same conclusion on all of projective space.
For arbitrary U, residue fields on the localization give the restriction
of this test. Consequently the kernel on C is exactly W_U, proving
(1) of this note.

## 4. Thick generation for differential projectives

We give details since this step involves all ungraded differentials.
For D and E in K₁(proj P), if supp D⊆supp E then D belongs to thick(E).

Bounded complexes of finite projectives act by total tensor product
with signs as in Section 2. This preserves triangles in each argument
(with the usual sign on shifting the complex) and sends a differential
into its own thick subcategory. The latter follows by building the
bounded complex from summands of finite free modules.

Localize at a minimal prime p of supp D. Write B' for the resulting
regular local ring, κ its residue field and K a finite free Koszul
resolution of κ on a regular system of parameters. In K₁ over B'
the total complex K⊗E_p is a positive finite sum of copies of the
folded K (the total of K with the unit differential (B',0)).
Indeed the map to κ⊗E_p is a homology isomorphism by bounded
exactness of the augmented complex tensored with a projective,
as in Section 2. Over κ the target splits as its nonzero homology
and contractible disks. A sum of copies of the folded K thus maps
to this target inducing an isomorphism on homology. This map lifts
up to homotopy through K⊗E_p. To justify the lift use the homotopy
category of all differential modules, where the cone of the first
map is acyclic. Maps from (B',0) and all its shifts to any acyclic
object vanish there, hence so do maps from the folded K. The lift
is a homology isomorphism between projective differentials, so is a
homotopy equivalence. This proves the assertion. In particular the
folded K belongs to thick(E_p).

The support of D_p consists only of the closed point. Large powers of
the parameters kill its identity in the homotopy category, as its
endomorphism module has finite length. Taking cones of these powers
successively gives a sum containing D_p as a summand. This is the
action of the Koszul complex on the powers. That complex resolves a
finite length module, hence belongs to thick(K) among perfect complexes
by a composition series. Its action on D_p belongs to the thick
subcategory generated by the folded K, since K⊗D_p is a sum of
copies thereof by the preceding argument. This proves D_p∈thick(E_p),
including dimension zero with the empty parameter sequence.

To descend, every object in thick(E_p) is a summand of the localization
of an object of thick(E). Maps between localized objects are fractions,
so their cones lift after clearing a unit denominator. Taking summands
at the end suffices since cones of maps between retracts are summands
of cones after adding the complementary summands and using zero on them.
Clear denominators in the retract exhibiting D_p. There is an s outside
p for which s id_D factors through an object of thick(E), using also
localization of endomorphisms to clear the equality. The support of
its cone is a proper closed subset of supp D. By noetherian induction
the cone is in thick(E). In the quotient by thick(E) the map is both
zero and invertible, so D belongs to thick(E) as claimed.

## 5. Gluing the charts

Suppose V(X)⊆V(Y). In each chart Section 4 gives generation by the
image of Y. Writing C_i for cone(u_i:k→k[1]) in C, this means

    X ∈ thick(Y,C_i)         for every i.

Indeed the chart kills thick(C_i), so one may further project to the
quotient by thick(Y,C_i). In C/thick(Y), the even operator u_i² is
nilpotent on the image of C_i by Section 1, since its support lies
in the hyperplane u_i=0. The objects on which a central operator is
nilpotent form a thick subcategory. On a triangle the powers annihilating
the outside terms give their sum as an exponent for the middle term
by factoring once across the triangle. Thus some power of each u_i²
vanishes on the image of X.

Cut X successively by these powers in C. The result has empty support,
so is zero. In C/thick(Y) the cuts are all split cones by naturality
and commutation with shifts, and the result contains the image of X
up to shift as a summand. Hence X belongs to thick(Y). For an arbitrary
family covering the support use its finitely many generic component
points to select a finite subfamily, and take their direct sum.
The reverse implication follows from the triangle inclusion.
This proves classification.
