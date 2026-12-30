# Middle composition and marked deformation classes

Date: 2026-11-01T11:43:14+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent proofs, not independently
audited or owner-checked. No novelty claim.

This addresses nonzero composition between Hom bimodules cyclic on only one
side. It serves the full intrinsic-recognition program by identifying the
allowable marked deformation classes without quantifying over bases. The
class treated here is specified in §1; general local rings and general
composition targets remain outside the result.

The main distinction from a vanishing obstruction is that several products
may equal the same basis element. The resulting allowable Hochschild classes
form a finite union of lines, rather than only the zero class.

## 1. A class with one uniserial middle endomorphism ring

Let k be algebraically closed, R=k[t]/(t^m), and I and J finite disjoint
sets. There is one middle object v with endomorphism ring R, source objects
i in I and sink objects j in J with endomorphism ring k. Specify corners
using the convention that multiplication follows the order of the objects:

    A(i,v)=a_i R,       A(v,j)=R b_j,
    A(i,j)=k c_ij       for (i,j) in E ⊆ I×J.

The first two are free rank-one R-modules on the indicated side. All other
off-diagonal corners vanish. For every e=(i,j) in E choose a nonzero linear
functional ℓ_e:R→k and define

    (a_i r)(s b_j)=ℓ_e(rs)c_e.                         (1.1)

For pairs outside E the product is zero. Together with the endpoint actions,
these are all products. Balancing over R proves associativity; there is no
chain of three off-diagonal corners. Write G=(I⊔J,E) for the bipartite graph,
oriented from I to J.

This is a categorical hypothesis on the indecomposable projectives and their
composition maps, up to the usual opposite convention for their Hom spaces.
The temporary generators in (1.1) are not part of the recognition condition.
Its algebra has dimension

    m+(m+1)(|I|+|J|)+|E|.

All these algebras have distributive two-sided ideal lattices. Indeed every
corner's sub-bimodules form a chain: the R-ideals at v, the ideals of a free
rank-one R-module on an adjacent corner, and zero or the whole space at a
one-dimensional corner. Every ideal decomposes into its corners. Sums and
intersections are componentwise, so the ideal lattice is a sublattice of a
product of chains. This is also an instance of the classical Jans–Kupisch
criterion recalled in §9.

Zero functionals with nonzero terminal corners could be added without
changing the arguments: their terminal basis elements are independent
radical generators. We omit them from the stated class.

## 2. Frobenius coordinates and the forced shape of a normed basis

Let λ_t:R→k extract the coefficient of t^(m−1). The pairing
(r,s)↦λ_t(rs) is nondegenerate: its matrix on the powers of t is
anti-triangular with ones on the antidiagonal. Thus there is a unique
nonzero h_e in R such that

    ℓ_e(r)=λ_t(h_e r).

Write h_e=t^(s_e)u_e, where 0≤s_e<m and u_e is a unit modulo t^(d_e),
with d_e=m−s_e. The length d_e is the rank of the balanced pairing (1.1),
so is intrinsic. Changing a_i to a_iα_i, b_j to β_jb_j and c_e to γ_ec_e
changes h_e to α_iβ_jγ_e^(-1)h_e. Every α_i and β_j is an R-unit;
γ_e lies in k×. Replacing λ_t by another Frobenius functional multiplies
all h_e by the same unit.

After aligning primitive idempotents by conjugacy, any normed basis has
the following form. Its basis at v is

    1,u,…,u^(m−1)

for a uniformizer u of R. Indeed a basis element of valuation one has
nonzero independent powers exhausting the corner. A basis element a'_i
outside a_i rad R similarly has independent products a'_i u^r exhausting
its corner; the outgoing corner is exhausted by u^r b'_j. Each terminal
corner has one basis element c'_e. Consequently such a basis exists exactly
when these generators can be chosen so that each functional has moments

    ℓ'_e(u^r) in {0,1},       0≤r<m.                    (2.1)

The same condition then handles products with two powers, since they depend
only on the sum of their exponents. Conversely these power bases and terminal
vectors give a multiplicative basis if (2.1) holds. The nonidentity vectors
span the radical; every radical power is spanned by products of them, hence
is spanned by a subset of the same basis. The constructed basis is normed.

Condition (2.1) is only a proof tool. The next section eliminates these
choices for m=2.

## 3. An intrinsic graph-cohomology criterion for m=2

Assume R=k[t]/(t²) and put L=rad R, an intrinsic one-dimensional space.
Let E₂ consist of the edges whose pairing has rank two, or equivalently
whose ℓ_e is nonzero on L. Put G₂=(I⊔J,E₂). The rank-one edges will impose
no further condition.

For e in E₂ the Frobenius coefficient h_e is a unit. There is a unique
decomposition

    h_e=h_e(0)(1+v_e),        v_e∈L.

The class

    η_A=[(v_e)] ∈ H¹(G₂;L)
        = L^(E₂) / { (x_i+y_j)_(i,j) : x_i,y_j∈L }    (3.1)

is independent of all module generators, terminal generators and the
Frobenius functional. To see this, use L²=0. Multiplication by normalized
units 1+x_i and 1+y_j adds x_i+y_j to v_e. Terminal rescaling changes
only h_e(0). Changing the Frobenius functional adds a constant element of
L on every edge, which is a coboundary because the graph is bipartite.
The quotient in (3.1) is ordinary graph cohomology: replace x_i by minus
the vertex cochain at i and y_j by its value at j. An isomorphism of the
middle ring transports the class through its induced isomorphism of L.

For a graph G₂ define the following finite union of lines in H¹(G₂;L):

    C(G₂,L) = ⋃_(δ:E₂→{0,1}) { [δ]⊗u : u∈L }.         (3.2)

Here δ is the indicated k-valued edge cochain; H¹(G₂;L) is canonically
H¹(G₂;k)⊗L. This set depends only on the graph and the coefficient line.
It is not a choice of lines inside any projective Hom space.

**Theorem 3.1.** In every characteristic, the algebra of §1 with m=2 has
a normed multiplicative basis if and only if

    η_A ∈ C(G₂,L).                                    (3.3)

**Proof.** Write a uniformizer as u=c t, c≠0. On a rank-two edge,
ℓ_e(u) is nonzero. After rescaling its terminal basis vector, the two
moments are 1 at u and δ_e∈{0,1} at 1 exactly when

    v_e=δ_e u.

The forced power-basis form of §2 shows that a normed basis therefore
implies η_A=[δ]⊗u.

Conversely, if η_A=[δ]⊗u with u≠0, the difference between (v_e) and
(δ_eu) is a coboundary. Multiplying the incoming and outgoing generators
by units of the form 1+x removes it. Each rank-two terminal generator can
then be rescaled to make ℓ_e(u)=1, and its remaining moment is δ_e.
On a rank-one edge ℓ_e(u)=0 and ℓ_e(1)≠0; independently rescale its
terminal generator to make this latter value 1. These scalings do not
affect any other edge. Section 2 supplies the normed basis.

Finally, if η_A=0, take δ=0 and any nonzero u in L. Thus including u=0
in the cone (3.2) introduces no exceptional case. □

This is a finite test: compute the class of a linear cochain and check
membership in finitely many explicitly graph-defined lines. There is no
remaining search over module generators or bases.

**Corollary 3.2.** For a fixed graph of rank-two pairings, every assignment
of the nondegenerate functionals gives a normed algebra if and only if
β₁(G)≤1.

If β₁=0 the cohomology vanishes. If β₁=1, the cochain supported on any
edge on its cycle has nonzero class, so its line fills the cohomology.
If β₁≥2, a finite union of lines is a proper subset of this vector space
over the infinite field k. Every class is realized by h_e=1+v_e, so
non-normed examples exist. This uses total cycle rank, including all
connected components: their shared middle ring supplies a common u.

## 4. The class is a marked Hochschild deformation class

Let B=gr_rad A for an algebra in §3. Its grading is particularly simple:

- degree one consists of t, a_i and b_j;
- degree two consists of a_i t, t b_j, and the rank-one terminal corners;
- degree three consists of the rank-two terminal corners.

There are no higher degrees. On a rank-two edge, a_i b_j is zero in B,
while (a_i t)b_j=a_i(t b_j) is its nonzero terminal generator. On a
rank-one edge, a_i b_j is already a nonzero degree-two terminal vector
and all products through t vanish. Hence B is normed in every case.

Write S=∏_x k e_x for the degree-zero subalgebra. Use normalized
S-relative Hochschild cochains and the internal grading: a degree +1
n-cochain raises the sum of the input degrees by one. Separability of S
allows this complex to compute ordinary Hochschild cohomology, including
each internal degree. In the relevant degrees the entire complex is

    C¹_(+1)=L^I ⊕ L^J,
    C²_(+1)=L^(E₂),
    C³_(+1)=0,
    (d(x,y))_ij=x_i+y_j.                              (4.1)

Here the identifications use the R-actions on the two adjacent corners and
their nondegenerate composition through L. For example a degree +1
one-cochain sends a_i to a_i x_i and b_j to y_j b_j. Its coboundary on
(a_i,b_j) is a_i(x_i+y_j)b_j. These are all possible one-cochains of this
degree: the other corners have no degree one higher available. The only
possible two-cochains are on (a_i,b_j) for rank-two edges. Three radical
inputs have total degree at least three, so a degree +1 three-cochain
would take values in the zero degree-four part.

It follows directly that

    HH²(B,B)_(+1) ≅ H¹(G₂;L).                         (4.2)

Choose a splitting of the radical filtration using the generators of §2.
The difference between A's multiplication and B's has internal degree +1
and is supported precisely on the rank-two pairs (a_i,b_j). Under (4.2)
its class is η_A. Changes of the splitting give exactly the coboundaries
in (4.1). The class, and membership in the cone, are transported naturally
by graded isomorphisms; no choice of t remains in (3.3).

Thus Theorem 3.1 is equivalently a marked homological test:

    the filtered deformation class of A in HH²(gr A,gr A)_(+1)
    belongs to the graph-defined cone C(G₂,L).

The ambient cohomology alone is insufficient, and vanishing of this class
is stronger than necessary. This is consistent with the general limitations
on unmarked Hochschild data already recorded in Claim 84. The present result
identifies the allowable classes in this family, rather than requiring a
section of the graded reduction or a trivial deformation.

## 5. An explicit 23-dimensional family

Take m=2, I={1,2}, J={1,2,3}, and E=I×J. Let

    h_11=h_12=h_13=h_21=1,
    h_22=1+t,       h_23=1+q t,       q∈k.

All six pairings are nondegenerate. In fundamental-cycle coordinates,
η_A is represented by (1,q)t in H¹(K_(2,3);L).

For a Boolean edge cochain set d_j=δ_2j−δ_1j. The possible d_j are
−1,0,1, independently in each column. Its cycle coordinates are
(d_2−d_1,d_3−d_1). Thus membership in (3.2) is equivalent to the three
values 0,1,q being contained in an affine image of {−1,0,1}.

If the characteristic is not two, either q is 0 or 1, or the three
distinct values form an arithmetic progression. Depending on which is
the middle value, this gives q=−1, 2, or 1/2. In characteristic two
the image of {−1,0,1} has at most two elements, so only q=0 or q=1
is possible. Uniformly in every characteristic the exact condition is

    A_q has a normed basis
      iff q(q−1)(q+1)(q−2)(2q−1)=0.                   (5.1)

Every algebra in the family has dimension 23, a distributive ideal lattice,
radical fourth power zero, and the same normed associated graded algebra.
Every proper vertex corner has a normed basis: deleting a source or a sink
leaves a graph of cycle rank at most one, and deleting v leaves an algebra
with radical square zero. These assertions concern vertex corners, not
all proper quotients.

For example q=3 gives a non-normed algebra in characteristic zero. Over
any algebraically closed field one can choose q outside the finite root
set of (5.1). These are explicit nonexistence examples with normed proper
vertex corners, proved without a computational enumeration.

More generally, on K_(2,r) write h_1j=1 and h_2j=1+q_jt. The same
argument proves that a normed basis exists exactly when all q_j lie in
one affine image a+b{−1,0,1}, with b≠0. Thus this family has an intrinsic
affine-configuration test, not just a condition on the dimension of HH².

## 6. Forests and a single cycle at arbitrary middle length

Return to R=k[t]/(t^m) and arbitrary nonzero functionals. If G is a forest,
all these algebras have normed bases in every characteristic. Root each
component, choose a unit at its root, and recursively choose the unit at
the other endpoint of each edge so that u_e becomes 1 modulo t^(d_e).
The maps between the truncated unit groups are surjective, so every step
is possible. The resulting h_e=t^(s_e) has exactly one nonzero moment,
equal to 1. Section 2 completes the construction.

Now suppose the total cycle rank of G is one. On its unique cycle choose
alternating signs, and put

    d=min_cycle d_e,
    S=Σ_positive s_e−Σ_negative s_e,
    q=∏_positive u_e / ∏_negative u_e in (R/(t^d))×,
    Q=q/q(0).

The normalized unit Q is unchanged by endpoint generator changes,
terminal rescalings and a common change of Frobenius functional. For the
last assertion, the cycle has equally many positive and negative edges.

Choose a cycle edge with d_e=d, give it positive sign, and delete it.
Normalizing along the remaining tree leaves only this edge nonmonomial;
after a scalar normalization its residual coefficient is exactly Q.
Branches and forest components can be normalized afterward.

For a change of uniformizer t'=t v, with v a unit, the new coefficient
unit on an edge is w u_e v^(-s_e), where w is a common unit accounting
for the change of Frobenius functional. Hence, as elements of R/(t^d),

    Q' = Q (v/v(0))^(-S).                            (6.1)

Assume characteristic zero. If S≠0, choose the principal unit
v=Q^(1/S) modulo t^d and lift it to R. Such roots exist by a finite
binomial expansion or recursive coefficient solving. Equation (6.1)
makes Q'=1, and all edges become monomial after another tree normalization.

If S=0 and Q=1, the same conclusion already holds. Otherwise write
r=val(Q−1), 1≤r<d. Root extraction gives a uniformizer t' such that

    Q=1+(t')^r mod (t')^d.

Indeed Q−1=t^r w with w a unit, and an r-th root of w exists over k in
characteristic zero. Since S=0, (6.1) leaves Q unchanged as an element
of the ring. After tree normalization, all edges have h_e=(t')^(s_e)
except the deleted edge, where

    h_e=(t')^(s_e)(1+(t')^r).

This last functional has exactly two nonzero moments, both 1, at degrees
d−1 and d−1−r. Section 2 again supplies a normed basis.

**Theorem 6.1.** Every algebra in §1 has a normed basis if G is a forest,
in every characteristic, or if β₁(G)≤1 and char k=0, at every m.

No assertion for arbitrary m and a cycle in small positive characteristic
is made here. Nor may “total cycle rank at most one” be replaced by “at
most one cycle in each component”: the components share the same
uniformizer, as the simultaneous constraint in §3 already shows.

## 7. Why a nonzero cycle unit is not an obstruction by itself

On K_(2,2), take h_11=1+t^r, 1≤r<m, and all other h_e=1. The power
bases already give a normed algebra in every characteristic, though its
normalized cycle unit is 1+t^r, not 1. There are simply two nonzero
moments on one edge, both equal to 1.

In characteristic p, take m≥p+2 and h_11=1+t^p+t^(p+1), all other
h_e=1. This is again normed, now with three nonzero moments on that edge.
Its cycle unit minus 1 is not a p-th power. Thus the Frobenius-image
condition for monomializing a one-sided action in Claim 90 cannot be
imposed as a necessary condition for these middle compositions.

## 8. Even a normed middle-composition kernel need not become coordinate

This boundary is outside the distributive class because the terminal Hom
space now has dimension three. Take one source, one middle vertex with
R=k[t]/(t^6), and one sink. The adjacent corners are aR and Rb; the
terminal corner is W=k³ with basis e_0,e_1,e_2. Let λ extract t^5 and set

    f_0=1+t³,       f_1=t+t⁵,       f_2=t²+t⁴,
    μ(r)=(λ(f_0r), λ(f_1r), λ(f_2r)),
    (ar)(sb)=μ(rs).

The moments μ(1),μ(t),…,μ(t^5) are respectively

    e_1, e_2, e_0, e_2, e_1, e_0.

They give a normed multiplicative basis together with the usual powers
and adjacent module power bases. This algebra has dimension 23.

Nevertheless its middle-composition kernel cannot be made the span of
some powers of a uniformizer by changing the uniformizer and adjacent
module generators. Under Frobenius duality, its annihilator is

    V=span{f_0,f_1,f_2} ⊂ R.

The permitted changes take V to wσ(V), with w a unit and σ an
automorphism of R. The valuation sequence of V is 0,1,2. If a transformed
kernel were coordinate, its dual space would be monomial; its valuations
force it to be span{1,t,t²}. The dimension of the span of pairwise
products is invariant under these changes, because

    (wσ(V))²=w²σ(V²).

But dim V²=6, whereas the square of span{1,t,t²} has dimension 5.
For an all-characteristic verification of the first equality, note that
f_1²=t², f_2²=t⁴, and

    f_0f_2−f_1²−f_2²=t⁵,
    f_1f_2=t³+t⁵,
    f_0f_1=t+t⁴+t⁵,
    f_0²=1+2t³.

These products span every power of t. This proves the claim even in
characteristic two. General recognition must therefore allow identifications
between different power products, not only coordinate kernels.

## 9. Literature comparison and scope

The standard normed-basis convention and its relation to zero-path and
path-difference presentations are in Bautista–Gabriel–Roiter–Salmerón,
*Representation-finite algebras and multiplicative bases*, §1.1, printed
p. 220, DOI [10.1007/BF01389052](https://doi.org/10.1007/BF01389052).
Local derivative:
`references/derived/text/bgrs-representation-finite-multiplicative-bases-section1.ocr.txt`.
The original page was checked in the preceding literature record. The
allowance for equal nonzero products is part of this classical definition.

Bongartz, [arXiv:1301.4088v2](https://arxiv.org/abs/1301.4088v2),
local `source/arxiv-source.tex`, lines 168–179, recalls the Jans–Kupisch
criterion for distributivity: uniserial endomorphism rings and Hom spaces
cyclic on at least one side. The direct ideal-lattice proof in §1 avoids
any additional reliance on that criterion.

The interpretation of multiplication perturbations as Hochschild
two-cocycles and changes of generators as coboundaries is classical
Gerstenhaber deformation theory: *On the deformation of rings and algebras*,
Ann. of Math. 79 (1964), 59–103,
[DOI 10.2307/1970484](https://doi.org/10.2307/1970484), §§1–2.
Local derivative `references/derived/text/gerstenhaber-deformation-rings-algebras-i.txt`,
lines 195–221, explicitly derives the first-order cocycle equation.
Here the complete relevant cochain complex is computed in (4.1), and
all displayed perturbations are actual associative algebras by (1.1).
No obstruction-vanishing theorem is needed to integrate them.

A focused catalog and public search for multiplicative bases with
bilinear pairings, cross-ratios and Frobenius methods did not identify
the exact cone criterion or graph normalization package. This is not an
exhaustive precedent audit and does not establish novelty. The Frobenius
coordinate calculation and spanning-tree normalization use elementary
classical mechanisms; the exact statements here retain proved/agent status.

## Canonical implications

- Add the all-characteristic marked HH² cone criterion for §1 with m=2,
  including its explicit nonexistence family and its exact graph scope.
- Record the arbitrary-length forest and characteristic-zero single-cycle
  positive result. These are compositions between one-sided cyclic Hom
  spaces, not consequences of the both-sided criterion or the zero-product
  network criterion.
- Do not require the marked deformation class to vanish. The permissible
  locus can be a union of nonzero lines, already at radical length four.
- Retain the kernel example as a boundary for attempts to extend torus or
  coordinate-subspace tests to general composition targets.
- The full characterization remains unresolved. The next extension must
  identify allowable marked classes for higher middle length and multiple
  cycles, and then handle general middle rings and composition targets.
