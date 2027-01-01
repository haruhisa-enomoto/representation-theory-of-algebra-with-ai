# Equal integral squared radii exclude cluster tilting for hereditary products

Date: 2027-01-01T07:52:58+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Theorem

Let H and K be path algebras of finite connected bipartite
quivers with all arrows directed from sources to sinks.
Parallel arrows are allowed. Suppose the adjacency spectral
radii of the underlying multigraphs have the same square

    h_H² = h_K² = r ∈ ℤ,             r≥5.

Then over **every** field k the category mod(H⊗ₖK) has
no 2-cluster tilting subcategory. As in the
[change of orientation theorem](2027-01-01-063942-transport-by-changing-the-projective-slice-in-higher-representation-infinite-type.md)
one may also make source and sink changes, including every
orientation for trees.

Together with the
[distinct growth theorem](2027-01-01-074756-commensurable-but-distinct-growth-rates-in-products-of-wild-hereditary-algebras.md),
this gives the exclusion whenever the two squared radii
are integers greater than four and the growth rates
λ_H,λ_K have equal positive powers. Here λ_H>1 satisfies
λ_H+λ_H⁻¹=h_H²−2, and similarly for K.

The argument for equal rates uses a finiteness statement
forced by cluster tilting at the level of **simple sheaves**.
The square of a wild star has infinitely many bounded
simple sheaves with the same dimension vector over any field
containing an algebraic closure of its prime field. We show
that this obstruction transfers to both new graphs by
adjunction.

## The finiteness statement

Use finite left modules. For a 2-representation infinite
algebra Λ with graded coherent higher preprojective algebra,
write ℋ_Λ for the HIO–Minamoto sheaf heart and Φ_Λ for the
inverse 2-shifted Serre functor, which is its twist (1).
Write B_Λ for the subcategory of objects Z in ℋ_Λ with

    dim H⁰(Φ_Λ^j Z) bounded as j→+∞,

where cohomology is taken in modules. In applications below
the required graded coherence holds on both sides by the
[hereditary product theorem](2027-01-01-051419-graded-coherence-for-tensor-products-with-a-wild-hereditary-factor.md).
We recall the general facts used here. The objects of ℋ_Λ
are the complexes that become modules in high twists. A
short exact sequence in the heart becomes exact in modules
after all sufficiently high twists. It follows that B_Λ is
a Serre subcategory of finite-length objects: each filtration
with nonzero factors gives a bound for its length by the
eventual bound on the dimensions. These facts require no
cluster tilting assumption.

**Lemma.** Suppose mod Λ has a 2-cluster tilting subcategory.
Then for each d there are only finitely many isomorphism
classes of simple objects S of B_Λ with dim S≤d, measured
in mod Λ.

Indeed by the
[bounded part theorem](2027-01-01-063235-the-bounded-part-of-a-hypothetical-two-cluster-tilting-subcategory.md),
B_Λ consists of regular modules, its inclusion into mod Λ
is exact, and every such simple S is periodic under Φ_Λ.
For each simple orbit let v be the sum of the dimension
vectors over its minimal period. That theorem also gives

    χ_Λ(v,v)>0,

where χ_Λ is the Euler form. For different simple orbits
with respective sums v,w we have χ_Λ(v,w)≤0. Indeed Hom
vanishes between the different simples, and Ext² vanishes
as well by Serre duality and disjointness of the orbits.
Thus a dimension vector of a simple object determines its
simple orbit: the sequence of translated dimension vectors
is determined by the linear action on the Grothendieck
group. If it comes from two orbits, their orbit sums are
positive multiples of the same vector by periodicity,
a contradiction. There are only finitely many vectors in
the given bound and each orbit is finite. This proves
the lemma.

## Infinitely many bounded simple sheaves on a square of stars

Let A be the path algebra of the r-leaf star, all arrows
toward the center. In this section the field k contains
an algebraic closure of its prime field. Put Λ₀=A⊗ₖA.
We prove that B_{Λ₀} has infinitely many pairwise
nonisomorphic simple objects represented by **regular
modules of one fixed dimension vector**.

Use the construction Y(D) of the
[all-field star theorem](2027-01-01-073831-the-square-of-every-wild-star-over-every-field.md).
We recall the data to make clear what will vary. On k^G
with G=ℤ/r let P be the cyclic shift, J the all-ones
matrix and

    A₀=P+P⁻¹+λJ,                 X=diag(x_l).

Here A₀ is the matrix called A in the star construction.
In W=(k²)^G, let U,V be the graphs of A₀,X respectively.
For an r-by-r matrix D=(d_{il}) with all entries nonzero,
D_i multiplies the l-th copy of k² by d_{il}. The module
Y(D) has central space W, row and column centers

    B_i=D_i U,                C_j=P^j V,

and leaf pairs B_i∩C_j of dimension two, with all maps
given by inclusions.

We use the following properties established there.

* There are even sequences x and a matrix A₀ for which
  this construction works on a nonempty open set of D.
  The inequalities (7) and (8) there hold geometrically on
  that open set. The dimension vector has 2r at the center,
  r at all row and column centers and two at all leaf pairs.
* The twist Φ_{Λ₀} acts by

      D ↦ (D°)^(−tr),

  with D° the entrywise reciprocal and −tr inverse transpose.
  Over the algebraic closure of a finite field the matrices
  D with an entire periodic orbit in the open are Zariski
  dense, by applying the same Frobenius intersection argument
  on each smaller nonempty open. These choices give regular
  modules, with all twists satisfying both inequalities.

We may and do require in addition that each value of x occurs
at most twice. Here are the details of a minor choice in the
recurrences of that note. In odd characteristic or in
characteristic two with r odd, use u_l=z^{3^l} for
2≤l≤⌊r/2⌋ in place of z^l. In odd characteristic the
formulas for w_{l−1}, R_l−R_{l−1} still give the same
limits at positions 0,1,2, and the pole orders for l≥3
are now 3^{l−1}. In particular v_l=u_l R_l still tends
to zero there. The largest-pole check for the reciprocal
edge products is unchanged. In characteristic two with
r odd the formula for the differences gives the same new
pole orders, and again all limits are unchanged. Thus
the rank and open conditions proved using these limits
remain valid. For either construction the poles of x_l
for l≥2 have strictly increasing orders, first 3² and
then 3^l−3^{l−1}, by x_l=(u_{l−1}+u_{l+1})/u_l and
evenness. At an opposite singleton for even r the
numerator doubles the preceding term in odd characteristic.
The limits of x₀,x₁ are −1,−2 in odd characteristic
and 1,0 in characteristic two. For even r=2m in
characteristic two use the construction there unchanged.
The values x₀=x_m=0 occur twice. At l=1 the order
of x₁ is positive and x₁≠0, while at 2≤l≤m−1 the
pole orders are g_l−g_{l−1}. The only possible equality
of two such orders is at l=2,3 for the exponents in that
note. Even then the Laurent polynomials are different:
the first terms agree but the second terms have orders
g₃−g₂ and g₄−g₃, taking g_m=D₀ if necessary. These
orders differ. Thus all the extra conditions can be
imposed on specialization. In every case x is even, so
the partition by equal values is into opposite pairs
and singletons, except that the two singletons are paired
together for even r in characteristic two.

In characteristic zero we also obtain a Zariski dense
set of D with every integer iterate in the required open.
Use the odd characteristic recurrence just described,
which works over ℚ as well, and fix a good specialization
over the algebraic closure of an odd finite field together
with one periodic D there. Lift the parameter z and the
entries of D to integers of a number field localized at
a prime with that residue field. This is possible by
lifting an irreducible polynomial generating the residue
extension. The formulas in the construction and the orbit
of D involve only divisions by units at the chosen prime.
In particular the rational solution v can be formed by
the displayed recurrence. The rank and inequality
conditions persist under lifting. For the inequalities
use the incidence tests on Grassmannians in the star
construction: a violating subspace over the geometric
generic field would specialize, after a finite extension
of the valuation, to one over an algebraic closure of
the residue field. The same holds for the projective
line test for the translate ranks. All iterates of D,
positive and negative, are still defined and good: at
each finite step the forward or inverse matrix formula
reduces to the corresponding step of the periodic orbit.
We can vary all entries of D independently with their
reductions fixed. This gives a Zariski dense set.
Consequently the resulting modules are regular and have
all twists of the indicated dimensions and satisfying
the two inequalities also in characteristic zero.

### Simplicity

For any of these Y=Y(D) a subobject Z in the sheaf heart
has bounded dimensions in high twists, as does Y/Z.
The dimension vector of a high twist of Z is periodic
under the linear action on the Grothendieck group: it
has only finitely many nonnegative integral possibilities
and the linear action is invertible. Thus the periodic
dimension calculation of the
[composition factor note](2027-01-01-054055-periodic-modules-and-their-composition-factors-for-the-square-of-a-wild-star.md#periodic-dimension-vectors)
applies to that vector. At the central pair let its
entry be d. The row and column center entries are
constant, say b,c with b+c=d, and the leaf-pair entries
sum to d on each row and each column. Take the twist
large enough that the subobject sequence is exact in
modules. Then inequalities (7) and (8) of the all-field
star theorem applied to this twist give d≤2b, d≤2c and
strictness in the second unless c=0 or r. Thus Z=0 or
Z=Y. This proves simplicity, without assuming any
cluster tilting on Λ₀.


### Distinguishing the modules

An isomorphism between two Y(D) induces an automorphism
of W preserving every C_j. This stabilizer has dimension
at most 2r. To see this, write an endomorphism preserving
these spaces in two-by-two blocks. A block W_l→W_n must send
the line of slope x_{l−j} into that of slope x_{n−j} for
every j. A nonzero rank-one block is impossible: it kills
at most two of the lines counted with multiplicity and its
image would have to be the same on at least r−2>2 entries.
An invertible block determines a projective transformation
on at least three distinct lines and is unique up to scalar
if it exists. Its translation by n−l must preserve the
partition just described. Such a translation is 0 or r/2
when available, since the pair 1,−1 must be sent to an
opposite pair. It cannot be sent to the exceptional pair
of the two singletons, whose cyclic distance is r/2>2
when that case occurs. This proves the bound.

On the other hand the family of ordered row spaces (B_i)_i
has dimension r²−r. A diagonal scaling preserves U precisely
when it commutes with A₀. The off-diagonal support graph
of A₀ is connected: it contains the cycle or its complement,
and both are connected for r≥5. Hence each row of D is
determined up to one scalar by its space B_i. This gives
the dimension assertion by the fiber dimension formula.
As r²−r>2r, the dense set of good choices cannot be
contained in finitely many orbits of the stabilizer. This
proves the required infinitude, even distinguishing the
modules after further extension of the field.

## A change of graphs with exact adjoints

Let H be one of the two path algebras in the theorem,
with source vertices s, sink vertices t, and incidence
matrix B with rows indexed by sinks. Choose strictly
positive integral vectors p on the sources and q on
the sinks such that

    Bp=q,                 Bᵗ q=r p.

Indeed choose a rational positive eigenvector of BᵗB
for its simple eigenvalue r and clear denominators.

We use the case of step one in the
[preprojective correspondence](2027-01-01-074756-commensurable-but-distinct-growth-rates-in-products-of-wild-hereditary-algebras.md#changing-a-factor-and-the-number-of-twists).
We give explicit formulas for the adjacency of successive
parameters and for the adjoint, including in characteristic
zero. Write an A-representation X as r arrows a_l:X_l→X_*
from the leaves to the center. For each source s of H
choose an invertible matrix M_s of size r p_s, with rows
indexed by the q_t copies for each incident arrow s→t
and columns indexed by the p_s copies of each leaf l.
Define T_M:mod A→mod H at the vertices by

    (T_M X)_s = ⊕_l X_l^{p_s},       (T_M X)_t = X_*^{q_t}.

The combined map at s uses the copies of the a_l and
then M_s on the copies of X_*. This is an exact functor.
It has the form Hom_A(U,−) for an A-H-bimodule U,
projective as a left A-module. Indeed use at the vertices
the sums of A-projectives representing those evaluation
functors and use the opposite maps given by the matrices.
The left adjoint L_M=U⊗_H− is **also exact**. In fact
U is projective as a right H-module: for each s the
sum of the incoming maps in the opposite orientation
is injective. At the center of the star this is the
transpose of M_s, and there are no other input spaces.
A representation of this bipartite quiver with injective
combined incoming maps at the sinks is projective, by
taking complements there.

### Compatibility with twists

Write Φ_A, Φ_H for the inverse 1-shifted Serre functors.
The following operation M↦M′ is birational on the product
of matrix spaces. Invert all M_s, then regroup their
entries into matrices N_{tl} with rows indexed by the p_s
copies at arrows s→t and columns by q_t. For fixed t,l
the rows are the l parts of M_s⁻¹ and the columns use
the t part for the given arrow. Each N_{tl} is square
by Bp=q. Invert all N_{tl} and regroup the entries back
to the original matrix positions to obtain M′. More
explicitly, for an arrow e:s→t, a source copy u and
a sink copy v,

    (N_{tl})_{(e,u),v}=(M_s⁻¹)_{(l,u),(e,v)},
    (M′_s)_{(e,v),(l,u)}=(N_{tl}⁻¹)_{v,(e,u)}.

These are inversions and permutations of entries on
the total affine space of matrix parameters, giving
the asserted birationality. In particular the simultaneous
invertibility conditions are nonempty open.

For good parameters there is a natural derived identity

    Φ_H T_M ≅ T_{M′} Φ_A.                                        (1)

Indeed source reflection first replaces the space at
s by the cone on its combined map. After using M_s⁻¹
on the target the cone is the sum of p_s copies of
each cone on a_l. On the new arrows the maps out of
X_*^{q_t} are the coordinate maps to those cones with
coefficients M_s⁻¹. The next reflection at t groups
these by l. Applying N_{tl}⁻¹ on those targets
turns the combined map into q_t copies of the map
from X_* to the sum of the leaf cones, the second
reflection for A. The new arrows have coefficients
precisely M′. This calculation uses cones of complexes,
so applies on the full derived category by the
[reflection formula](2027-01-01-052329-periodic-regular-modules-exclude-cluster-tilting-for-products-of-two-wild-trees.md#the-reflection-convention).
The same calculation works with a second commuting
algebra acting throughout.

Taking left adjoints in (1) and rearranging gives

    Φ_A L_M ≅ L_{M′} Φ_H.                                        (2)

Exactness of both adjoints on modules ensures the
same adjunction on derived categories.

Choose a sequence of good parameters in both directions
indefinitely. In positive characteristic choose a periodic
point by the Frobenius intersection argument of the
all-field star theorem, now for this product of matrix
spaces. In characteristic zero lift any such point at
an odd prime to the localization of a number field as
above. Both forward and inverse steps preserve good
reduction indefinitely, since the matrix inversions are
by units at each reduced step. Thus (1) and (2) can
be iterated.

Use these choices independently for H and K. Write Λ=H⊗K.
The product functors

    T:Dᵇ(mod Λ₀)→Dᵇ(mod Λ),        L:Dᵇ(mod Λ)→Dᵇ(mod Λ₀)

are obtained from the external tensor product of the
bimodules above. They are exact on modules, with L
left adjoint to T. For every m≥0 we have

    Φ_Λ^m T ≅ T_m Φ_{Λ₀}^m,            Φ_{Λ₀}^m L ≅ L_m Φ_Λ^m,

where T_m,L_m use the corresponding later parameters.
This follows from (1),(2) by the tensor product formulas.
Their dimensions on modules are bounded by a constant
times the input dimension independently of m: the
underlying bimodule spaces have fixed sizes. Consequently

    T(B_{Λ₀}) ⊂ B_Λ,                  L(B_Λ) ⊂ B_{Λ₀}.

Indeed high twists are modules of bounded dimension.
Finally T does not kill any of the simple sheaves Y(D)
constructed above, since their nonzero central space
appears at every sink pair.

## The contradiction

Suppose Λ admitted a 2-cluster tilting subcategory.
Pass to the compositum with an algebraic closure of
the prime field using
[separable algebraic ascent](2027-01-01-055415-cluster-tilting-coherence-and-arbitrary-field-extensions.md).
Then the constructions above apply. The nonzero objects
T Y(D) all have bounded ordinary module dimensions.
Each contains a simple object S of B_Λ. By the bounded
part theorem this inclusion is an inclusion of modules,
so the lemma leaves only finitely many choices for S.
One such S therefore has nonzero maps to infinitely
many T Y(D) with the Y(D) pairwise nonisomorphic.

By adjunction L S has nonzero maps to all those Y(D)
in B_{Λ₀}. Each map is epic because its target is simple.
This contradicts finite length of L S. This proves
the theorem.
