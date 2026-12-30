# Simultaneous uniserial actions and marked derivations

Date: 2026-11-01T11:24:12+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent arguments, not independently
audited or owner-checked. Classical mechanisms are credited in §8; no novelty
claim. No computation is used.

This continues the intrinsic-recognition program from Claims 89–90.
It handles simultaneous one-sided cyclic actions, including ramified cycles,
when products of two off-diagonal corners vanish. In characteristic zero
or sufficiently large characteristic, recognition reduces to a linear
system in marked HH¹ spaces and an integer character test. For stars there
is also an all-characteristic torus-stabilizer criterion. The full goal
remains unresolved: general nonzero compositions and nonuniserial local
endomorphism rings are not covered.

## 1. The class and its intrinsic action maps

Work over algebraically closed k. Let A be basic finite-dimensional, with
primitive idempotents e_i, and write

    R_i=e_iAe_i,    M_ij=e_iAe_j for i≠j,
    M=direct sum_(i≠j) M_ij.

Assume every R_i is local uniserial, every nonzero M_ij is cyclic over
at least one endpoint ring, and M²=0. Thus A is the split square-zero
extension of product_i R_i by M. The first two conditions are the usual
distributive-algebra conditions; the third is an additional restriction.
All three can be read on the category of indecomposable projectives.

Write m_i=dim_k R_i, so R_i≅k[t]/(t^(m_i)). For each nonzero Hom bimodule
choose an endpoint over which it is cyclic. Call that endpoint c and the
other endpoint o; this notation concerns the action map and need not agree
with the direction of the original quiver arrow. Put

    T_e=R_c/ann_(R_c)(M_e),       d_e=dim_k M_e.

The opposite endpoint action gives a canonical homomorphism

    ρ_e:R_o→End_(R_c)(M_e)=T_e.

For a right-cyclic module the same formula uses the opposite action;
all endpoint rings are commutative, so no opposite-ring distinction remains.
The identification of the endomorphism ring with T_e is independent of a
module generator. Every ideal of R_c is a radical power, so this quotient
is intrinsic.

If ρ_e(rad R_o)=0, call the action zero and omit it from the tests below.
Otherwise define its ramification index r_e by

    T_e ρ_e(rad R_o)=(rad T_e)^(r_e),
    1≤r_e<d_e.

The active action graph has an edge o→c for each such nonzero action.
The graph can have cycles and parallel edges. Both endpoints of an active
edge have length greater than one.

If a Hom bimodule is cyclic on both sides, the two choices of cyclic side
give inverse truncated-ring isomorphisms, with r_e=1, unless its length
is one, when both actions are zero. Thus the tests are independent of
this choice; equivalence with normed-basis existence also proves that
independence directly.

## 2. The linear derivation condition

Let Der_rad(R_i) be the space of k-derivations preserving rad R_i.
It has dimension m_i−1, and is zero when m_i=1. Its members preserve
every radical power and hence descend to every T_e at that endpoint.
For m_i>1 let λ_i(D_i) be the scalar induced on the one-dimensional
cotangent space

    L_i=rad R_i/(rad R_i)².

Consider the following affine linear system in D_i in Der_rad(R_i):

    λ_i(D_i)=1                    for every i with m_i>1,
    D_c^(T_e) ρ_e = r_e ρ_e D_o  for every active edge e:o→c.    (D)

The integer r_e acts as a scalar in k. All the maps in these equations
are part of the given projective category. In characteristic zero,
Der_rad(R_i)=Der(R_i)=HH¹(R_i,R_i), since R_i is commutative. In positive
characteristic we retain the radical-preserving subspace explicitly.
Thus (D) is a finite linear test on marked first Hochschild cohomology
spaces, rather than a condition on their abstract dimensions.

The relevant elementary fact is the following. If char k=0 or char k=p≥m,
and D is a radical-preserving derivation of R=k[t]/(t^m) inducing the
identity on rad R/(rad R)², then there is a unique D-eigenvector u of
eigenvalue 1 lifting any specified nonzero cotangent vector. It is a
uniformizer, and

    D(u^a)=a u^a,     0≤a<m.

Indeed, in the basis 1,t,...,t^(m−1), D is triangular with diagonal
0,1,...,m−1. These scalars are pairwise distinct under the characteristic
hypothesis. The eigenvector for 1 has nonzero leading t coefficient and
can be scaled to the prescribed cotangent vector. Its powers form the
remaining eigenbasis. The same argument applies to every quotient T_e.

## 3. The scalar character condition

An active action map has a nonzero leading-term map

    q_e:L_o→L_c^(tensor r_e).

To define it, apply ρ_e to rad R_o and pass to radical degree r_e in
T_e. Terms from (rad R_o)² have degree at least 2r_e and disappear in
that quotient. Multiplication identifies the target degree with the
indicated tensor power because r_e<d_e≤m_c.

Choose nonzero vectors ℓ_i in the cotangent lines solely for calculation,
and write

    q_e(ℓ_o)=a_e ℓ_c^(tensor r_e),      a_e in k×.

Let w_e=r_e e_c−e_o in the free integer group on vertices of length
greater than one. The scalar condition is

    product_e a_e^(n_e)=1
    whenever Σ_e n_e w_e=0 in that integer group.                (S)

It is independent of the ℓ_i. Changing ℓ_i to b_iℓ_i multiplies a_e
by b_o/b_c^(r_e), whose value on every integer relation is 1.
Because k× is divisible, (S) is equivalent to the existence of scalars
b_i with a_e=b_c^(r_e)/b_o for all active edges. Explicitly, the tuple
(a_e) defines a character of the free group on edges; (S) says it descends
to the image of e↦w_e. That character extends to the free group on
vertices, giving the required b_i. A basis of the kernel of the integer
matrix with rows w_e gives a finite set of equations.

## 4. Exact recognition for square-zero off-diagonal products

**Theorem.** Under the hypotheses of §1, suppose char k=0 or
char k=p≥max_i m_i. Then A has a normed multiplicative basis if and
only if both (D) and (S) hold.

Suppose first that A has a normed basis, and conjugate its primitive
idempotents to the chosen ones. The basis in R_i consists of powers of
a uniformizer u_i. For a corner cyclic at c, take its valuation-zero
basis element b_e. Its basis consists of the d_e consecutive powers
u_c^a b_e, or b_e u_c^a when the cyclic side is on the right. These
exhaust the corner: they are independent by their distinct valuations.

For an active opposite-endpoint action, the product with u_o has valuation
r_e. Since there is exactly one corner basis element of that valuation,
multiplicativity forces

    ρ_e(u_o)=u_c^(r_e) in T_e.                   (4.1)

Define D_i on R_i by D_i(u_i)=u_i. These are radical-preserving
derivations, and (4.1) gives (D) on generators and hence on the entire
source ring. The cotangent vectors of these u_i make every a_e=1, so
(S) holds. Necessity in fact holds in every characteristic.

Conversely, solve (D) and choose cotangent vectors making every leading
coefficient 1, using (S). By §2, take the eigenuniformizer u_i of D_i
with that cotangent vector. Equation (D) shows that ρ_e(u_o) is an
eigenvector of D_c on T_e with eigenvalue r_e. That eigenspace is the
one-dimensional span of u_c^(r_e). The leading-term normalization fixes
the coefficient to 1, proving (4.1).

Choose any cyclic generator in each nonzero off-diagonal corner and use
its consecutive powers of the cyclic endpoint uniformizer as a basis.
Equation (4.1) makes all opposite-endpoint actions powers of the same
shift, while zero actions remain zero. Products of two off-diagonal
elements vanish by assumption. Together with the diagonal power bases
these elements therefore multiply to zero or another basis element.
All elements except the primitive identities span rad A, and products
of them span its powers. The basis is normed.

This theorem does not require a global grading or a single derivation
of A. It uses separately normalized endpoint derivations with ramification
factors in their compatibility equations. The condition is a linear system
and a character obstruction defined from the category; it does not ask
for compatible Hom bases or an auxiliary coalgebra structure.

## 5. Stars: a torus criterion in every characteristic

Consider a star with central corner R=k[x]/(x^n), n≥2, leaf corners
S_j=k[y_j]/(y_j^(h_j)), and only off-diagonal corners M_j from the
central vertex to leaf j. Suppose each M_j is nonzero cyclic as a left
R-module. Put T_j=R/ann_R(M_j), and let

    ρ_j:S_j→T_j,        H_j=im ρ_j.

These subalgebras are intrinsic images of the endpoint actions. Let G be
the algebraic subgroup of Aut_k(R) whose induced automorphisms of every
T_j preserve H_j. Every automorphism of R preserves the ideals used to
form these quotients, so G is a well-defined closed stabilizer subgroup.
Use its reduced subgroup when discussing algebraic tori.

**Theorem.** In every characteristic, the star algebra has a normed basis
if and only if G contains a one-dimensional algebraic torus acting
nontrivially on rad R/(rad R)². Nontriviality refers to the character
of the torus, not to its differential.

For necessity, a normed basis supplies a uniformizer u of R and
uniformizers v_j of the leaves with

    ρ_j(v_j)=u^(r_j)  or 0.

Thus each H_j is generated by a single power of u, or is k. The scaling
action u↦a u preserves all the H_j and gives the required torus.

For sufficiency, a rational torus representation decomposes into its
character spaces. This can be seen directly from the coaction into
k[z,z^(-1)]: its Laurent coefficients are the weight components.
Consequently an eigenvector in rad R lifts its one-dimensional
cotangent representation. Choose such a uniformizer u. If its nonzero
integer weight is w, the powers 1,u,...,u^(n−1) have distinct weights
0,w,...,(n−1)w, even in positive characteristic.

Each invariant H_j is therefore spanned by some of the powers of u.
If its nonconstant generator has valuation r_j, projecting to its lowest
weight shows that u^(r_j) belongs to H_j. The dimension of H_j equals
the number of powers 1,f_j,f_j²,... with r_j times the exponent less
than dim T_j, where f_j=ρ_j(y_j). Thus H_j=k[u^(r_j)]. A preimage of
u^(r_j) in S_j has a nonzero linear term and can be chosen as a
uniformizer v_j. Now the usual endpoint power bases and cyclic corner
bases are normed. If H_j=k, choose any leaf uniformizer; its image is
zero. This proves the theorem. For n=1 every such star is normed without
any torus condition.

There is a simpler linear version when char k=0 or char k=p≥n. Define

    L={D in Der_rad(R): D^(T_j)(H_j)⊆H_j for all j},
    λ:L→k, the action on rad R/(rad R)².

Then the star has a normed basis if and only if λ is nonzero. Necessity
comes from the Euler derivation of a normed basis. For sufficiency, scale
D so λ(D)=1. Its distinct eigenvalues in every T_j show that all H_j
are generated by powers of a common eigenuniformizer, as in the torus
proof. Notice that this bound concerns n, not the leaf lengths h_j.

Equivalently, define the linear map

    Θ:Der_rad(R)→direct sum_j Hom_k(H_j,T_j/H_j),
    Θ(D)_j = D^(T_j)|_(H_j) modulo H_j.

The test is λ|_(ker Θ)≠0, or that adjoining λ to Θ increases its rank.
In characteristic zero this is a test on a marked subspace of HH¹(R,R).

In this linear range, failure is detected on at most n−1 branches.
Indeed, Der_rad(R) has dimension n−1. If the intersection of the branch
stabilizer spaces lies in ker λ, then λ belongs to the sum of their
annihilators in the dual space. Choose at most n−1 independent functionals
from this union spanning λ; the branches supplying them already give
failure. Thus a star is normed if every substar with at most n−1 branches
is normed. The bound depends on n and is not a uniform bound for the
full recognition problem.

## 6. Individual normalization does not imply compatibility

Assume char k=0 or char k=p≥5. Take

    R=k[x]/(x^5),     S_1=k[y]/(y³),     S_2=k[z]/(z²),
    M_1=M_2=R,
    ρ_1(y)=x²,       ρ_2(z)=x³+x⁴.

The images satisfy the source nilpotence relations, so these define a
20-dimensional star algebra. Each individual two-vertex algebra has a
normed basis by Claim 90, but the three-vertex algebra does not.

For a direct calculation write

    D(x)=a_1x+a_2x²+a_3x³+a_4x⁴.

Preserving H_1=span{1,x²,x⁴} forces a_2=0, by the x³ coefficient of
D(x²). Preserving H_2=span{1,x³+x⁴} forces

    3a_2+4a_1=3a_1.

Thus a_1=0, so every common stabilizing derivation has zero cotangent
action. Section 5 proves nonexistence. All proper vertex corners of this
algebra are normed; deleting the central vertex gives S_1×S_2.

This is a failure of simultaneous normalization in characteristic zero,
not a purely inseparable obstruction on one branch. It is detected by
the marked derivation system, even though each separate action passes
the single-edge test.

## 7. Characteristic and global-grading boundaries

The characteristic bound on derivations cannot be dropped. Let p≥5 be
prime, let char k=p, and put n=p+4. Take a star with central ring
R=k[x]/(x^n), two free left corners M_1=M_2=R, and

    S_1=k[y]/(y^(ceil(n/2))),  ρ_1(y)=x²,
    S_2=k[z]/(z^(ceil(n/3))),  ρ_2(z)=x³+x^(p+3).

The Euler derivation D(x)=x preserves both action-image subalgebras:
D(ρ_1(y))=2ρ_1(y) and D(ρ_2(z))=3ρ_2(z). In fact the network system
(D) has a solution with the leaf derivations D(y)=y, D(z)=z, and the
scalar condition (S) holds because all leading coefficients are 1.
Nevertheless the algebra has no normed basis.

Suppose there were a common uniformizer u supplied by such a basis.
Then u² belongs to k[x²]. Write u=x v with v a unit. Since p is odd,
comparison under x↦−x and invertibility of 2 show that v has only even
terms modulo x^(n−2): v(-x)²=v(x)² modulo that power, and the factor
v(-x)+v(x) is a unit. It follows that u³ has only odd powers modulo x^n;
the unconstrained highest terms of v contribute only in degrees at least n.

On the other hand, a valuation-three element generating the image of
S_2 has the form

    b_1 f+b_2 f²+... ,    f=x³+x^(p+3),    b_1≠0.

For j≥2 the additional terms of f^j lie beyond degree n−1, so those
powers contribute only x^(3j). Since p≠3, no such exponent equals p+3.
The displayed element therefore has nonzero coefficient b_1 at the even
power x^(p+3), and cannot equal u³. This contradicts the corner basis
condition. The torus criterion detects the failure; the derivation test
alone does not. Each individual branch is normed by Claim 90, since its
ramification index 2 or 3 is prime to p.

There is a separate reason not to require one global torus or one global
derivation for arbitrary networks, even in characteristic zero. Take two
endpoint rings R_1=k[x]/(x^5), R_2=k[y]/(y^5), with a corner M_12 free
on the left and right action y↦x², and a corner M_21 free on the left
and right action x↦y². Set all products of off-diagonal elements to zero.
The displayed monomial actions give a normed basis immediately.

An algebraic torus acting compatibly on this diagram would have cotangent
weights w_1,w_2 satisfying w_2=2w_1 and w_1=2w_2. In the integer
character lattice this forces both weights to vanish. A torus acting on
a truncated polynomial ring with zero cotangent weight acts trivially:
its action on each radical quotient is trivial and its representation is
semisimple. Thus no compatible torus acts nontrivially on the endpoint
rings. The separately normalized Euler derivations in (D), with their
ramification factors, do exist. This is why the network criterion is not
a global-grading criterion and does not conflict with Claim 86.

## 8. Literature comparison and the remaining scope

The cyclic-endpoint description of distributive algebras is classical;
see Bongartz, *On representation-finite algebras and beyond*,
[arXiv:1301.4088v2](https://arxiv.org/abs/1301.4088v2), local source
`references/items/arxiv/1301.4088v2/source/arxiv-source.tex`, lines 168–179,
which credits Jans and Kupisch. The M²=0 condition here is an additional
restriction, not part of that classical characterization.

The relation between semisimple derivations, gradings and algebraic tori
is also classical. Yves Cornulier, *Gradings on Lie algebras, systolic
growth, and cohopfian properties of nilpotent groups*,
[arXiv:1403.5295v3](https://arxiv.org/abs/1403.5295v3), treats arbitrary
bilinear algebras in §3: local source
`references/items/arxiv/1403.5295v3/source/arxiv-source.tex`, lines 635–666
and 766–815, gives this setting and the characteristic-zero grading
mechanism. The character-space proof in §5 supplies the particular
all-characteristic fact needed here; Cornulier's characteristic-zero
statements are not cited for that extension.

The use of Euler derivations to recognize quasihomogeneous structures is
an established mechanism. The present proof uses only elementary spectral
decomposition of a truncated polynomial ring, with the action-image
subalgebras as marked data. A focused search did not identify an exact
prior statement of these network and star criteria. That is not evidence
of novelty. The integer character extension uses divisibility of k×,
as in the earlier scalar normalization arguments.

The next missing case has nonzero products of off-diagonal Hom spaces.
Such a product can involve a nontrivial kernel in the middle endpoint,
not merely an intertwining map between the two outer local rings. The
unit obstructions of Claim 89 handle the case where every Hom is cyclic
on both sides, but that does not yet combine with arbitrary one-sided
composition maps. General local algebras with several radical generators
also remain outside both criteria. No full-scope completion is asserted.

## Canonical implications

- Add the square-zero off-diagonal network criterion and the all-characteristic
  star criterion as Claims 91–92. The first has a marked HH¹ linear test
  plus an integer character obstruction; the second handles the small
  characteristics where derivations alone can give false positives.
- Keep Claims 89–90: Claim 89 permits nonzero off-diagonal compositions,
  while Claim 90 gives an explicit all-characteristic Frobenius test on
  one branch. The torus formulation does not replace that explicit
  arithmetic formula; neither earlier claim is subsumed by the present
  network statement.
- Replace the pending simultaneous-action probe in the program by the
  remaining interaction with nonzero off-diagonal composition maps. The
  full intrinsic-characterization goal remains active and unresolved.
