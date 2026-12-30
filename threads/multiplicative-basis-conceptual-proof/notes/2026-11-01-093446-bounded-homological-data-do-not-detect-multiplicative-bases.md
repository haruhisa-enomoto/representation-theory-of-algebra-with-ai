# Bounded homological and module-category data do not detect multiplicative bases

Date: 2026-11-01T09:34:46+09:00
Agent: Codex
Status: proved/agent; constructing-agent arguments, not independently audited
or owner-checked. Classical inputs are identified below. No novelty claim.

## 1. The obstruction to a bounded recognition criterion

Let k be an algebraically closed field of characteristic zero. A multiplicative
basis here has every product equal to zero or exactly another basis vector;
allowing arbitrary scalar multiples would give a different property.

**Theorem.** Given positive integers L and N, choose an integer
d>max{L,N,2}. There are commutative local finite-dimensional k-algebras
A_+ and A_− with the following properties.

1. Both are homogeneous complete intersections of two degree-d equations
   in two variables, of dimension d², with Hilbert series
   (1+z+⋯+z^(d−1))² and Loewy length 2d−1.
2. A_+ has a normed multiplicative basis; A_− has no multiplicative basis
   at all, and hence no normed one.
3. Their categories of modules of composition length at most L are
   k-linearly equivalent, including all morphisms and the short exact
   sequences whose three terms lie in these subcategories.
4. The entire Yoneda algebras of their unique simple modules are isomorphic,
   including their internal gradings:

       Ext*(k,k) ≅ Λ_k(ξ_1,ξ_2) ⊗ k[η_1,η_2],
       |ξ_i|=(1,1),       |η_i|=(2,d).

   The first degree is cohomological; the second is positive internal
   weight, the negative of the usual dual Adams degree.
5. They admit internally graded minimal A∞ models on these Ext algebras
   whose operations agree through arity N on the whole Ext space. In fact
   m_r=0 for 3≤r<d for every algebra in this complete-intersection family.

Thus no fixed bounds on module length and higher-operation arity suffice
for a general characterization, even if the entire ordinary graded Yoneda
algebra of the simples is also supplied. The bounds may be chosen jointly
and arbitrarily large. This is a limitation on uniformly bounded data, not
on the full abelian category or on criteria whose bounds depend on A.
It does not resolve the intrinsic-characterization goal.

The subcategory in (3) need not be additive or extension-closed; no claim
that it is a Quillen exact category is intended. The equivalence preserves
the indicated short exact sequences in the ambient module categories.

## 2. Finitely many multiplication tables versus a family of pencils

Fix a dimension D. There are only finitely many isomorphism classes of
D-dimensional k-algebras with a multiplicative basis. To prove this,
label such a basis b_1,…,b_D. For each of the D² ordered pairs (i,j),
the product has D+1 possibilities: zero or one of the b_l. There are at
most (D+1)^(D²) tables. The associative and unital tables form a subset.
Changing the chosen basis can identify tables, but cannot increase this
finite number of isomorphism classes. This argument concerns exact
multiplicativity, not multiplication up to arbitrary nonzero scalars.

Put V=kx⊕ky and let U_d be the open subset of Gr(2,Sym^d V) consisting
of two-dimensional subspaces W whose polynomials have no common factor.
Equivalently, a basis f,g of W is a regular sequence in k[x,y]. The
condition is open by nonvanishing of the binary resultant, and U_d is
nonempty because it contains span{x^d,y^d}. It is irreducible of dimension

    dim U_d = 2((d+1)−2) = 2d−2.

For W∈U_d set A_W=k[x,y]/(W). Its graded Koszul resolution over k[x,y]
gives Hilbert series

    (1−z^d)²/(1−z)² = (1+z+⋯+z^(d−1))².

In particular A_W is local of dimension d². Since it is generated in
degree one, its radical powers are the truncations by degree:
J_W^r=(A_W)_{≥r}. Therefore A_W is canonically isomorphic to its radical
associated graded algebra.

It follows that

    A_W ≅ A_W' as ungraded k-algebras
    if and only if W and W' are in the same GL(V)-orbit.       (2.1)

Indeed, an ungraded algebra isomorphism preserves radical powers and hence
induces a graded isomorphism. Its degree-one restriction is an invertible
linear substitution of x,y, and its degree-d relation kernel is W.
The converse is immediate. Scalar matrices act trivially on the Grassmannian,
so every orbit has dimension at most dim PGL(V)=3.

There are only finitely many isomorphism classes of dimension d² having a
multiplicative basis. By (2.1), the corresponding subset of U_d is a finite
union of PGL(V)-orbits. Its Zariski closure has dimension at most 3. For
d≥3 we have 2d−2>3. Consequently a nonempty dense open subset of U_d
consists of algebras with no multiplicative basis. This gives actual k-points
over every algebraically closed k; no uncountability or transcendental
element is needed for this existence argument.

Choose W_− in that open subset and set A_−=A_W_−. Set
A_+=k[x,y]/(x^d,y^d). The monomials x^i y^j, 0≤i,j<d, form a normed
multiplicative basis of A_+. This proves (1) and (2).

## 3. The common category of short modules

For every W∈U_d and r≤d,

    A_W/J_W^r ≅ k[x,y]/(x,y)^r,                          (3.1)

because the defining relations have degree d and hence lie in (x,y)^r.
The isomorphism uses the same named variables x,y for all W.

Any finite-length module M over a finite-dimensional algebra satisfies
MJ^ℓ=0 when its composition length is ℓ. One proof is to consider the
chain M⊇MJ⊇MJ²⊇⋯: a nonzero equality MJ^i=MJ^(i+1) is excluded by
Nakayama's lemma, so every nonzero step strictly decreases length.
Thus a module of length at most L is a module over A/J^L.

Inflation identifies morphisms over A/J^L with morphisms over A and
preserves exactness. All algebras A_W are local with residue field k,
so composition length agrees with k-dimension and is preserved by the
common quotient in (3.1). Their full subcategories of modules of length
at most L are therefore canonically identified with the corresponding
subcategory for k[x,y]/(x,y)^L. Exactness of a sequence of these objects
is the same under the identification. This proves (3).

This argument does not identify extension classes whose middle terms lie
outside the specified length bound, or all Ext groups between these
objects. The assertion in (4) is a separate full calculation for the simple.

## 4. The common Yoneda algebra and the higher-operation gap

For a complete intersection R=Q/(f_1,…,f_c) in a regular local ring,
Sjödin's description presents Ext_R(k,k) using degree-one generators ξ_i
and central degree-two polynomial generators η_h. The squares and
anticommutators of the ξ_i are determined by the quadratic coefficients
of the f_h. In particular, when all f_h lie in the cube of the maximal
ideal, the algebra is exterior on the ξ_i and polynomial on the η_h.
The precise presentation is recalled in Avramov–Veliche, §8, at the
source location recorded in Section 8.

Apply this with e=c=2 to A_W. All equations have degree d≥3, so every
quadratic coefficient is zero. This proves the ordinary algebra assertion
in (4). The generators ξ_i are dual to x,y and have internal weight 1.
The two polynomial generators correspond to the two degree-d equations
and have internal weight d. These weights can also be read from the
homogeneous Tate resolution: its exterior variables have bidegree (1,1)
and its divided-power variables have bidegree (2,d). Thus the presentation
is an isomorphism of bigraded algebras. In particular dim_k Ext^n(k,k)=n+1
for all n≥0, independently of W and d≥3.

Homotopy transfer can be performed preserving the internal grading.
For example, choose cycle representatives, boundary complements, and
contracting homotopies separately in each internal degree in the bar-dual
DG algebra. The transferred minimal operations m_r have bidegree (2−r,0).
Lu–Palmieri–Wu–Zhang explicitly describe this grading-preserving transfer;
see Section 8.

A monomial in the displayed Ext algebra contains s exterior generators
(s∈{0,1,2}) and q polynomial generators (q≥0). Its cohomological degree
and positive internal weight are

    h=s+2q,       w=s+dq,
    w−h=(d−2)q.                                        (4.1)

For homogeneous inputs a_1,…,a_r, a nonzero value m_r(a_1,…,a_r) has
cohomological degree Σh_i+2−r and weight Σw_i. By (4.1) it must satisfy

    (d−2)(q_out−Σq_i)=r−2.                             (4.2)

Hence m_r can be nonzero only when r≡2 modulo d−2. In particular all
m_r with 3≤r<d are zero on the entire Ext space, not just on Ext¹.
The operation m_1 is zero by minimality, and m_2 is the common Yoneda
product. If N<d the chosen minimal structures therefore agree strictly
through arity N under the displayed bigraded algebra identification.
This proves (5).

The assertion is about the isomorphism class of the truncated minimal
structure. Arbitrary changes of minimal-model coordinates need not preserve
the internal grading or the literal zero formulas, but they do not destroy
the existence of the isomorphism just exhibited.

The first place the degree-d relation pencil can appear is m_d. The
higher-multiplication theorem identifies its restriction to tensor powers
of Ext¹ with the duals of the degree-d relation coefficients, in a
compatible model. This explains the gap rather than asserting that all
higher operations vanish. For the noncommutative tensor-algebra presentation,
the common commutator relation already appears in m_2, and the remaining
two relations first appear in arity d.

## 5. An explicit nine-dimensional pair

The generic existence proof above is sufficient for the theorem. There is
also a concrete witness for failure of recognition by the ordinary Ext
algebra. Let k be an algebraic closure of Q(t), with t transcendental, and
put

    A_0 = k[x,y]/(x³,y³),
    A_t = k[x,y]/(x³−txy², y³−tx²y).

The two cubic equations for A_t have no common projective zero. If x or
y vanishes, so does the other. Otherwise the equations imply
x²=t y² and y²=t x², hence t²=1, a contradiction. They are a regular
sequence, so both algebras have dimension nine and Hilbert function
(1,2,3,2,1). Both have the Ext algebra of Section 4 with d=3. A_0 has
its evident normed monomial basis.

We prove directly that A_t has no normed multiplicative basis. Write
J=rad A_t and z=x²y². The equations imply

    x³y=txy³,       xy³=tx³y,
    x³y=xy³=0,     x⁴=y⁴=t z.

The Hilbert function shows that J⁴=kz≠0 and J⁵=0. Hence the fourth-power
map J/J²→J⁴ is intrinsically defined: changing a lift by J² changes
its fourth power by an element of J⁵. In the displayed coordinates it is
the binary quartic

    (a x+b y)⁴ = [t(a⁴+b⁴)+6a²b²]z.                   (5.1)

An algebra isomorphism changes this quartic by an invertible linear
substitution in (a,b) and multiplication by a nonzero scalar.

The projective roots of (5.1) are r,−r,r^−1,−r^−1, where
r²+r^−2=−6/t. They are four distinct points because t is transcendental.
For this ordering their cross-ratio is

    ((r−r^−1)/(r+r^−1))² = (3+t)/(3−t).                (5.2)

This is transcendental over Q, as are its six possible cross-ratio
transforms for unordered roots.

Suppose A_t had a normed multiplicative basis B. Its Q-span would be a
Q-algebra containing 1, with a nilpotent radical spanned by B∩J and with
quotient Q. All radical powers would be spanned by the corresponding
subsets of B. Extension to k recovers A_t and those radical powers. Thus
the fourth-power map from J/J² to J⁴ would be defined over Q, and in
rational bases its four roots and their cross-ratios would be algebraic
over Q. This contradicts (5.2). Therefore A_t has no normed multiplicative
basis, despite having precisely the same graded Yoneda algebra as A_0.

This is a symbolic proof over the stated field, not a finite computation
or a claim that the particular rational-form obstruction works over every
algebraically closed field. The generic argument in Section 2 separately
supplies the theorem over every algebraically closed field of characteristic
zero. The explicit pair is a witness, not an additional independent catalog
claim beyond the general obstruction.

## 6. Neither openness nor closedness under flat deformation

The same examples give a second limitation on a geometric recognition test.
For every d≥3, in the variety of unital algebra structures on a fixed
d²-dimensional vector space over k, the locus admitting a normed
multiplicative basis is neither open nor closed. The same holds for the
locus admitting an ordinary multiplicative basis.

For failure of openness, take a local algebra A=k1⊕J with no multiplicative
basis, supplied by Section 2. On the fixed vector space define a family A_s
by retaining the unit action and setting

    u·_s v = s uv       for u,v∈J.

This is an associative unital multiplication with polynomial dependence on s.
For s≠0 the map 1↦1, u↦su identifies A_s with A. At s=0 the radical is
square-zero, and 1 together with any basis of J is a normed multiplicative
basis. The basis-existence locus pulls back to {0} on this affine line,
so it cannot be open.

For failure of closedness, write A=k[x,y]/(f,g) with f,g homogeneous of
degree d and without common factor. The polynomial map

    F: A²→A²,       (x,y)↦(f(x,y),g(x,y))

is finite flat of degree d². Here is a direct freeness argument. Lift a
homogeneous basis b_1,…,b_(d²) of k[x,y]/(f,g) to k[x,y]. Degree induction
shows these lifts generate k[x,y] over k[f,g]; finiteness implies that f,g
are algebraically independent. The Hilbert series of the resulting free
module mapping onto k[x,y] is

    (1+z+⋯+z^(d−1))²/(1−z^d)² = 1/(1−z)².

Thus the graded surjection has zero kernel. This proves the asserted
finite freeness with the displayed basis, including a basis vector 1.

In characteristic zero, F is generically étale: the finite extension of
function fields is separable. Its branch locus is a proper closed subset.
Choose a nonzero value (a,b) outside it. Homogeneity and algebraic closure
imply that every nonzero scalar multiple of (a,b) is also outside it:
scaling (x,y) by c scales F(x,y) by c^d and preserves étaleness.
Consequently

    C = k[s,x,y]/(f−as, g−bs)

is free of rank d² over k[s], has C/(s)≅A, and has every nonzero fiber
isomorphic to k^(d²). The free basis just constructed makes this an
algebra-structure family on a fixed vector space with fixed unit. All
nonzero fibers have normed multiplicative bases; the zero fiber does not
have even an ordinary multiplicative basis. Hence neither existence locus
is closed.

This does not say the locus is nonconstructible. The finite-table argument
in fact expresses ordinary basis existence as a finite union of algebra
isomorphism orbits in each fixed dimension. The point is that a single
open or closed deformation condition cannot be the sought characterization.

## 7. Consequences for the characterization program

The theorem rules out every criterion depending only on the following
joint data, with uniform finite L,N:

- the category of modules of length at most L and its short exact sequences;
- the entire ordinary Yoneda algebra of the simple objects;
- the minimal A∞ operations on that algebra through arity N.

This is not a proof that no intrinsic categorical characterization exists.
In particular it leaves open criteria using arbitrarily long modules,
unbounded higher products, or a bound that depends on the algebra's radical
length. Recovering the full algebra from its full A∞ Ext structure is already
a reconstruction theorem and by itself would repeat the earlier problem.
The missing positive step is to extract a useful condition on such full data
without asking again for a compatible multiplicative basis in another form.

The earlier projective-trace condition also remains a usable necessary test,
but it is insensitive to every local algebra in this family. The obstruction
here is visible in higher multiplication tensors; the explicit witness makes
one such tensor intrinsic as a radical-power map. A next investigation can
therefore use radical-length-dependent extension and subobject data, rather
than continue searching for a uniform low-degree Ext test.

## 8. Sources and precise evidence boundary

- G. Sjödin, *A set of generators for Ext_R(k,k)*, Math. Scand. 38 (1976),
  199–210, Theorem 5. The original result is used through its explicit
  restatement in the next source; its original pages were not independently
  inspected in this session.
- L. L. Avramov and O. Veliche, *Stable cohomology over local rings*,
  [arXiv:math/0508021v3](https://arxiv.org/abs/math/0508021v3), §8, the
  presentation labelled `sjodin`. The local versioned source is
  `references/items/arxiv/math-0508021v3/source/arxiv-source.tex`,
  lines 2416–2452. Its exact assumptions and defining relations were read.
  They apply because the rings here are Artinian local complete intersections
  and their equations have no quadratic terms. This supports the classical
  Ext presentation, not the multiplicative-basis counterexample.
- D.-M. Lu, J. H. Palmieri, Q.-S. Wu and J. J. Zhang, *A-infinity structure
  on Ext-algebras*, [arXiv:math/0606144v1](https://arxiv.org/abs/math/0606144v1).
  Local source `references/items/arxiv/math-0606144v1/source/arxiv-source.tex`,
  lines 305–326 for the bidegrees, 415–456 for minimal transfer and its
  grading-preserving choices, and 186–201 for Corollary B on relations.
  These passages were read directly. The arithmetic gap (4.2) is the
  present deduction from those bidegrees and the complete-intersection
  Ext algebra.

Finite tables and finite-dimensional moduli are classical considerations;
the counting and dimension arguments needed here are supplied in full.
A focused search did not identify this exact combined obstruction. That
does not establish novelty, and no priority claim is made. No symbolic or
numerical software calculation is load-bearing, and no data certificate
was produced or needed for this proof.

## Canonical implications

- Add the combined unboundedness obstruction as Claim 79. It is a general
  restriction on possible characterizations, not a replacement success
  criterion for the still-active goal.
- Record the failure of both openness and closedness in each dimension d²,
  d≥3, as a separate deformation boundary. These are explicit flat-family
  arguments, not computed examples or evidence against constructibility.
- Ordinary Yoneda multiplication of the simples is insufficient even in
  the commutative local complete-intersection case; supplying any uniformly
  bounded number of higher operations and bounded-length modules does not
  repair the loss.
- Retain the earlier reconstruction equivalence as background and the
  earlier three-layer result as a useful positive criterion. Neither is
  contradicted. Update the program's homological route to require data with
  no fixed global bound on relation depth or module length.
