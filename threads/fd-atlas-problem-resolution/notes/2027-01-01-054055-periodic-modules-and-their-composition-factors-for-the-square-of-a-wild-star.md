# Periodic modules and their composition factors for the square of a wild star

Date: 2027-01-01T05:40:55+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Theorem

Let s≥6 be even, s≡2 modulo 4, and r=s². Write Q for the
star with r leaves pointing to the center. Over **every field**
the 2-representation infinite algebra

    Λ=kQ ⊗ₖ kQ

has **no 2-cluster tilting subcategory** in mod Λ.

We reuse the construction in the
[periodic trees note](2027-01-01-052329-periodic-regular-modules-exclude-cluster-tilting-for-products-of-two-wild-trees.md)
without subdividing the second tree. This time the fixed
space for the twist has a large positive summand for
the Euler form. We eliminate that summand from all the
composition factors of a suitable periodic module in the
sheaf category. A rigidity argument for quotients then
gives the obstruction.

## An obstruction from periodic composition factors

First take any 2-representation infinite algebra Λ and
suppose C is 2-cluster tilting. Write Φ for the inverse
2-shifted Serre functor. By the
[coherence note](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md)
we can work in the HIO–Minamoto heart ℋ=qgr Π of the
higher preprojective algebra in Dᵇ(mod Λ), with left modules.
The twist (1)=Φ is exact in ℋ and the Serre functor is
(−1)[2]. A periodic module is a module Y with ΦᵃY≅Y
for some positive a. It is regular by right t-exactness
of Φ and left t-exactness of Φ⁻¹ in the module t-structure,
so in particular lies in ℋ.

Every periodic module has finite length in ℋ. Indeed
dimensions of H⁰(ΦᵐY) are bounded, whereas any finite
strict filtration of Y in ℋ has all its nonzero factors
sent to nonzero modules by Φᵐ for m sufficiently large.
Thus the latter bound is also a bound on filtration
lengths. The finite set of isomorphism classes of simple
composition factors of Y is permuted by Φ. Each such
simple is periodic, hence regular, since a sufficiently
high positive twist is a module. The full subcategory
B of objects with finite filtrations by these simples
is a Φ-stable Serre subcategory of ℋ. Every member is
regular by closure under extensions at each twist.
In particular any short exact sequence in B is exact
on the underlying modules.

**Claim.** For each nonzero periodic Y there is a
nonzero periodic rigid module Q₀ in B.

Indeed the proof in the first section after the theorem
of the periodic trees note gives a nonzero map R→Y from
a periodic rigid member of the regular part of C. It
uses only minimal right approximations in the regular
part and preservation of that part by Φ, hence applies
to the present general Λ. Take the largest quotient
R→Q₀ of R in ℋ belonging to B. This exists since R has
finite length, by taking a minimal kernel and using
intersections. The quotient is nonzero by the image of
R→Y. It is periodic by uniqueness and Φ-stability of B.

Let L be its kernel. There is no nonzero map from L to
any object of B, since its image would give a strictly
larger quotient of R in B by extension closure. In the
derived category the two maps

    Ext¹(Q₀,Q₀) → Ext¹(R,Q₀) → Ext²(R,L)

are injective by Hom(L,Q₀)=0 and Ext¹(R,R)=0,
respectively. By naturality their composite factors
through

    Ext²(Q₀,L)=D Hom(L,Q₀(−1))=0.

Thus Q₀ is rigid. This proves the claim.

## Periodic dimension vectors

Return to Λ=kQ⊗ₖkQ. Use i,j for the leaves in the two
coordinates and * for either center. For a periodic
module Z its dimension vector has the shape

    dim Z_{ij}=a+u_{ij},         dim Z_{i,*}=sb,
    dim Z_{*,j}=sc,             dim Z_{*,*}=ra,
    b+c=sa,

where every row sum and column sum of u is zero.
Indeed on each factor the action of the inverse
1-shifted Serre functor on the plane of constant leaf
dimensions in the basis (all leaves 1, center s) is

    T = [ −1    s   ]
        [ −s   r−1 ].

Its eigenvalues are positive reciprocals λ>1 and λ⁻¹.
On the complementary space of leaf vectors of sum zero
the action is −1. These formulas follow from the
reflection calculation of the periodic trees note.
For a periodic vector under the tensor product only
the product of the complementary spaces and the
1-eigenspace on the product of the planes can occur.
Solving T M Tᵗ=M gives precisely the displayed formulas.
In particular

    ∑_{i,j} dim Z_{ij} = r dim Z_{*,*}.                         (1)

For a nonzero periodic Z with u=0, its self Euler form
is strictly negative. To see this, apply the independent
horizontal twists Fᵐ, as in the periodic trees note. They
preserve regular modules and commute with Φ. Thus the new
coefficients aₘ are positive for all integer m, since
otherwise all coordinates vanish. They belong to a fixed
discrete subgroup of the rationals and satisfy

    a₀=a,    a₁=sc−a,   a_{m+2}=(r−2)a_{m+1}−aₘ.

Both coefficients of λᵐ and λ^(−m) must be positive,
by positivity and discreteness in the two directions.
Thus

    0 < (r−2)a₀a₁−a₀²−a₁² = r(bc−a²).

The tensor Euler calculation on the two planes gives

    χ(Z,Z)=r²(2a²−2bc)<0,

as claimed. Such a Z cannot be rigid in global dimension
two. By the preceding claim it will suffice to produce
a nonzero periodic Y all of whose simple factors in ℋ
have u=0.

## Arranging the maps to the center

Use the periodic square for the s-arrow Kronecker quiver
from the periodic trees note. Apply its change from s
arrows to r leaves to both coordinates with the periodic
parameter choice there, allowing a finite field extension.
Recall the scalar matrices in that change. A leaf is
indexed by (h,t)∈(ℤ/s)². It uses a matrix P_{h,t}
sending e_l to u_{tl} e_{l+h}, where the matrix U=(u_{tl})
has nonzero entries. The change under the twist replaces U by

    ((U^{∘−1})⁻¹)ᵗ,

with the inner superscript denoting entrywise reciprocals.
We can and do require U itself invertible as well as its
entrywise reciprocal. For U=xI+J with J all ones this
just excludes the additional values x=0,−s, avoided by
the same characteristic-zero fixed point or by avoiding
finitely many orbits in positive characteristic. Use V
in the other coordinate, with the same conditions.

We have the additional freedom to multiply each column
of U and of V by arbitrary nonzero scalars c_l and d_p
respectively. The rule under the twist commutes with each
such rescaling, so periodicity persists. All assertions
about these changes and periodicity therefore continue
to apply over a common finite extension.

Let E be the nonzero space from the periodic square.
The space of the resulting Y at each pair of leaves
is E, and at the central pair it is W=E^{s²}. The maps
from the former to the latter by either path of length
two are denoted by L_{h,t;k,w}. By the two changes of
quiver they have the following coordinate at (l+h,p+k),

    u_{tl} c_l v_{wp} d_p M_{lp},                              (2)

where M_{lp} is the composite D_l A_p of the original
square. We need only that all M_{lp} are invertible.
In particular for any fixed h,k these maps give a
direct sum decomposition of W with indices t,w. This
follows by the tensor product of the invertible scalar
matrices and the diagonal blocks M_{lp}.

We claim that the column scalars can be chosen so
that whenever h≠h′ and k≠k′, **every block** in the
transition between the two direct sum decompositions
is invertible. To express a map for h′,k′ in the
decomposition for h,k, first undo the diagonal factors
in (2), and then undo the scalar basis changes U,V.
Writing δ=h−h′, ε=k−k′, each resulting block is a sum
over l,p of terms

    α_{lp} (c_{l+δ}/c_l)(d_{p+ε}/d_p) M_{lp}⁻¹ M_{l+δ,p+ε}.

The α_{lp} are products of entries of U⁻¹, V⁻¹, U, V
with the corresponding indices. The last two matrices
have all entries nonzero and each indicated row or
column of either inverse has at least one nonzero entry.
Thus at least one α_{lp} is nonzero. The Laurent monomials
in this expression are distinct since δ,ε are nonzero.
Order them lexicographically. The coefficient of the
leading monomial is an invertible matrix, so the
determinant is a nonzero Laurent polynomial. All the
finitely many blocks can therefore be made invertible
simultaneously over the algebraic closure, hence over
a finite extension. Restrict scalars to the initial
field as in the periodic trees note. All the direct
sums and invertibility assertions persist as statements
about vector spaces over that field.

## Composition factors

Use B for the periodic Y just obtained. Every subobject
Z⊂Y in ℋ belongs to B. Thus it is a subrepresentation,
and (1) holds for Z by additivity over its periodic
simple factors. Write T=Z_{*,*}⊂W. For each fixed h,k,

    ⊕_{t,w} L_{h,t;k,w}(Z_{h,t;k,w}) ⊂ T.

The dimensions of the left sides summed over h,k
are r dim T by (1), and there are r choices of h,k.
Every inclusion is therefore an equality.

Transition from a decomposition with h′,k′ to one
with h,k for h′≠h and k′≠k. Each block must send its
source subspace into its target subspace, by the
two decompositions of T. Since all blocks are
invertible in both directions, all the leaf-pair
dimensions for those two decompositions are equal.
The graph on pairs h,k joining pairs that differ
in both coordinates is connected for s≥3, since
any two pairs have a common such neighbor. Hence
every Z⊂Y has constant dimension at all leaf pairs.

Taking successive differences in a composition series
proves u=0 for each simple factor, and then for every
object of B. This contradicts the existence of Q₀.
The theorem follows.
