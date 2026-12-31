Date: 2026-12-31T20:17:34+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent. No independent audit or owner check. No computation
or novelty claim.

# Algebraic real descent for locally gentle algebras

## Result and conventions

Let A be a unital real algebra. Suppose that its complexification is
Morita equivalent over ℂ to a locally gentle algebra ℂQ/I on a finite
quiver, with the monomial quadratic relations of Li–Zhang. A may be
infinite-dimensional.

**Theorem.** Every connected component of A is locally complexified-gentle
of uniform type over ℝ or ℍ, or of special type, in the sense of
Li–Zhang, Definition 3.11. Here components are the factors belonging
to primitive central idempotents. There are finitely many. In particular
the necessity in Conjecture 3.16 holds for every connected real algebra
in the convention of [Claim 36](2026-09-13-095117-li-zhang-finite-dimensional-descent.md).
The reverse implication is Li–Zhang's Theorem A.

The componentwise statement specifies precisely what is true without a
connectedness hypothesis. The source also uses an unrestricted
presentation-based wording for connectedness. Section 8 distinguishes
the two readings and settles the literal one separately.

Source: Jie Li and Chao Zhang, *The locally complexified-gentle algebras*,
[arXiv:2512.08194v2](https://arxiv.org/abs/2512.08194v2),
local TeX,
lines 324–341 for locally gentle, 366 for connectedness, 370–480 and
493–605 for ordinary and special vertices and the two matching spaces,
654–685 for the types, and 757–759 for the conjecture.

The missing point in the [finite-dimensional argument](2026-09-13-095117-li-zhang-finite-dimensional-descent.md)
was algebraic descent of a positive grading. We first prove that any
semilinear real structure on a matrix enlargement of a locally gentle
algebra admits such a grading. The changes of generators here are
polynomial on each cyclic part. We never pass to completed path algebras.

## 1. Permitted paths and the polynomial model

Use multiplication of paths from right to left. In a complex locally
gentle presentation each arrow has at most one allowed successor and
at most one allowed predecessor. Thus on the finite set of arrows the
allowed-successor relation splits into chains and directed cycles. We
call these cycles permitted cycles. Their lengths count arrows. A quiver
vertex may occur more than once on one cycle.

We allow a matrix enlargement B from the start. Assign a space V_v of
positive finite dimension to each vertex v. A surviving path from v to w
has coefficient space Hom_ℂ(V_v,V_w), with the matrix product on composable
paths, and zero product at a forbidden pair. This is the algebra of the
corresponding sums of copies of the vertex projectives, with matrix
multiplicities dim V_v. Put

    S = ∏_v End_ℂ(V_v),       J = span of the positive-length paths.

Then B=S⊕J, and J^a consists of paths of length at least a. Let N be
the span of positive-length paths on the finite chains. It is a
finite-dimensional nilpotent ideal, and products of positive paths from
different chains or cycles vanish. Write C=B/N. Thus C retains only the
cycles and the vertices. For C denote its positive ideal by J_C.

There is a useful explicit embedding of C in a product of polynomial
matrix rings. For a permitted cycle c of length m number the occurrences
of vertices by i∈ℤ/m, with arrows i→i+1. Use E_i=V_{v(i)}, a separate
copy at each occurrence, and E=⊕_i E_i. Put

    H_c = {h(z) ∈ End_ℂ(E)[z] :
           the (i,j) block has degrees congruent to i−j modulo m}.

A positive path of length a on c is the corresponding matrix block
times z^a. The degree-zero part of S acts diagonally by the same matrix
at every occurrence of a vertex. Add separate copies of End_ℂ(V_v) for
vertices off all cycles. The image in this product consists of precisely
the elements with these agreements on constant terms. Indeed every
positive-degree block has a unique path of the specified length and
starting occurrence, and there are no further constraints. In particular
all matrices of zero constant term in H_c occur independently, supported
on c alone.

Use t_c for the central element supported on c with value z^m times the
identity matrix, the sum of the rotations of the cycle with identity
coefficients. Inverting it gives a full matrix algebra over
ℂ[t_c,t_c^{-1}]. To see this conjugate ordinary Laurent matrices in
t_c by diag(z^i 1_{E_i}), using representatives 0,…,m−1. These are
exactly the Laurent matrices with the indicated block degree
congruences. A sufficiently large power of t_c makes each such matrix
a positive polynomial matrix on c. This also shows C has no nonzero
nilpotent two-sided ideal, by localizing at each t_c and checking the
isolated vertex factors. Hence N is intrinsic, the largest nilpotent
two-sided ideal of B.

## 2. A polynomial basis lemma and the Morita reduction

We give the elementary equivariant basis argument we will need twice.
Suppose M⊆E[z] is a ℂ[z]-direct summand, and a finite group acts on M
by invertible complex-linear or conjugate-linear maps, semilinear for
polynomial-ring actions taking z to a nonzero scalar times z. The
action on M may be given by polynomial matrices. Then M has a
group-stable finite-dimensional complex subspace W mapping isomorphically
to M/zM, and

    ℂ[z] ⊗_ℂ W → M

is an isomorphism. Indeed filter M by the subspaces F_a of vectors all
of whose translates have polynomial degree ≤a. These are finite
dimensional, exhaustive, stable, and zero for a<0. In F_a take an
invariant complement W_a of F_{a−1}+z F_{a−1}. Such complements exist
by averaging a complex-linear projection, since conjugation by a
semilinear group element preserves complex linearity. As

    F_a ∩ zM = z F_{a−1},

the W_a together lift a direct-sum decomposition of M/zM. Only finitely
many are nonzero. By induction on a, W=⊕ W_a generates over ℂ[z]. A
polynomial relation, after cancelling the largest common power of z,
would contradict independence modulo z. This proves the assertion.

Apply this to an idempotent e of any matrix ring over C, treating the
extra matrix multiplicity as additional copies in V_v. In each cycle
factor an element of H_c is exactly a polynomial matrix commuting with

    L p(z) = diag(ζ^i 1_{E_i}) p(ζ^{-1}z),

for a primitive m-th root ζ. Both eE[z] and (1−e)E[z] are stable
under this cyclic group. Their reductions at zero are the image and
kernel of e(0), since the decomposition is split. Lift each by the
lemma. Together the lifts give a polynomial change of basis commuting
with L, equal to the identity at zero, and conjugating e(0) to e.
Its inverse is polynomial as well. These changes agree on constant
terms even at repeated vertices. Thus e is conjugate over the matrix
ring of C to its constant part.

The same conclusion holds for B. Units lift across its nilpotent ideal
N, and idempotents equal modulo a nilpotent ideal are conjugate. For
the latter, if e and f agree modulo the ideal, fe+(1−f)(1−e) is a unit
intertwining them. Consequently every finite projective over the
original complex algebra is a sum of vertex projectives. A generator
has positive multiplicity at each vertex by testing the quotient S.
By the usual full-corner description of Morita equivalence, the given
A⊗_ℝℂ is isomorphic to some matrix enlargement B of §1. Transport its
real structure to a conjugate-linear algebra involution θ of B.

## 3. Choosing a θ-invariant positive ideal

We first arrange that θ preserves J. This is automatic except for
choosing origins on completely separate one-loop polynomial factors.

In C, the center on the cycles consists of scalar polynomials in t_c
whose constant terms agree whenever cycles share a vertex. Indeed
localization in §1 forces a scalar Laurent polynomial on each cycle,
and the polynomial condition and the identifications at zero give
exactly the stated constraints. There are also scalar factors for the
isolated vertices. Thus each connected group of cycles has as center
a collection of affine lines joined at their origins, with coordinate
ring ℂ⊕⊕_c t_c ℂ[t_c] using componentwise multiplication in the positive
part. In particular a group with two or more cycles has an intrinsic
origin, the unique maximal ideal lying on more than one component.

For a single cycle of length m>1 the central fiber at the origin is
not a simple ring. It maps onto S for those vertices. If they are all
the same vertex, the positive ideal in the fiber is nonzero (an arrow
survives) and nilpotent (all lengths greater than m are divisible by
the central t_c within C). At every other point the fiber is a full
matrix ring by §1. This again distinguishes the origin. In a group of
several cycles the positive ideal of the origin fiber is likewise
nilpotent by the same length bound on each cycle. In each case the
preimage of the radical of that fiber is precisely the positive ideal
in the corresponding factor of C.

A remaining one-loop factor is M_r(ℂ[t]). Its origin is distinguished
if that vertex is incident with a finite chain, by the left or right
central support on the intrinsic C-bimodule N/N². Indeed this bimodule
has the finite-chain arrows as its matrix blocks, with positive paths
acting by zero. Otherwise this is a separate polynomial factor of B.
On two such factors exchanged by θ, choose origins transported to one
another. On a fixed one the induced involution of the affine line is
antilinear affine, since a polynomial automorphism in one variable has
degree one. It has a fixed point by taking an affine midpoint with its
image. Translate the variable so the chosen point is zero, using this
path grading on that component.

These distinctions are invariant under all isomorphisms, including
semilinear ones. The isolated matrix factors of C have zero positive
ideal. We have thus made J_C invariant, and so also J, its inverse
image in B. The associated graded algebra for J is canonically the
path-graded B itself. Write σ for the graded conjugate-linear involution
obtained from θ on this associated graded algebra. It preserves N by
§1. The linear automorphism

    φ = θ σ

acts identically on the associated graded and satisfies φ σ φ σ=1.
The same facts hold on C with its induced grading. In what follows
we use the same letters for maps induced on C when working there.

## 4. Automorphisms of the cycle quotient invisible on the graded algebra

**Claim.** A complex-linear automorphism φ of C preserving J_C and
acting identically on the associated graded has the form Ad(u) for
a unique unit u of C with u≡1 modulo J_C.

Indeed φ fixes the isolated factors and the center. For the center,
each group of cycles is fixed by the constant vertex blocks, and its
branches can only be permuted and scaled in their coordinates because
the origins are fixed. This includes the separate loop factors. A
permutation must preserve the initial homogeneous class of each t_c
in the path grading. Those classes are supported on distinct cycles,
so every branch and every t_c is fixed.

Fix a cycle c. Invert t_c and use the Laurent description of §1. An
automorphism of a full matrix algebra over a Laurent polynomial ring
acting trivially on its center is inner. Indeed the diagonal matrix
units give a decomposition of the free module into isomorphic rank-one
projectives, free since this ring is a PID, and the off-diagonal units
transport a basis. Thus in our z-model there is an implementing Laurent
matrix g with the block degree congruences of H_c, invertible over the
Laurent ring in z.

Write z^b g_b for its lowest nonzero matrix term. For each arrow on
the cycle and arbitrary block coefficient U, the corresponding positive
element has matrix zU. Its image under φ is zU plus higher terms.
Comparing degree b+1 in φ(zU)g=g(zU) shows g_b commutes with all
these U. Products of the rectangular blocks around the cycle span the
full matrix algebra on E. Hence g_b is a nonzero scalar matrix and b
is a multiple of m. Scale by a scalar and a power of t_c to make the
lowest term the identity in degree zero. The determinant is a Laurent
unit now with constant term one and no negative degrees, so it is the
constant one. This is a polynomial unit in H_c with value one at zero.

Glue these units on all cycles, with identity at isolated vertices.
They implement φ by the faithful product description. A central unit
of constant value one everywhere is one, since each scalar polynomial
unit is constant. This proves uniqueness.

## 5. An equivariant change on the cycles

On C the claim and the involution equation give θ=Ad(u)σ and

    u σ(u)=1.

Indeed the product is central and congruent to one. We will construct
a unit b≡1 modulo J_C with u σ(b)=b. On a pair of cycles exchanged by
σ choose b=1 on one and use the equation to define it on the other.
There is no compatibility issue at vertices since all constant terms
are one. It remains to treat a cycle fixed as a set.

We describe σ on this cycle explicitly. On S it permutes vertices
and acts by semilinear identifications of their spaces, by matrix
units. On any degree-one block it therefore acts on rectangular
coefficients by those identifications, with a semilinear change of
arrow multiplicity spaces. This follows by sandwiching with matrix
units. The individual cyclic arrow lines in C are preserved as a set.
Indeed for two parallel arrows there are two distinct allowed
predecessors, one for each. If these have different starting vertices
each singles out a zero-composition line. If they are parallel, the
quadratic relation block is spanned by two matched pure tensors, with
just those two projective rank-one points. Their factors recover the
arrow lines. This argument also works when the two factors are the
same loop space. With single arrows there is no choice. Hence the
permitted cycles and their successor orders are permuted, and on our
fixed cycle the occurrence permutation is a rotation i↦i+s.

Choose linear matrices Q_i for the corresponding antilinear maps from
E_i to E_{i+s} in chosen bases. The matrix action on the arrow i→i+1
has the form

    zU ↦ λ_i z Q_{i+1} overline(U) Q_i^{-1}

with λ_i≠0. Choose ρ with ρ^m=∏ λ_i, and rescale the Q_i successively
so the displayed coefficients λ_i are all ρ. The consistency around
the cycle is exactly this product identity. These rescalings need
only implement the same conjugations on the degree-zero blocks.
Write Q for the resulting block permutation matrix. The action on
the cyclic positive matrices is conjugation by the semilinear map

    T p(z) = Q overline(p)(ρ z),

where the bar conjugates coefficients. This also acts on the full
H_c. The scalar on t_c is ρ^m, so |ρ|=1 by involutivity. Hence T²
is constant linear, and it commutes with each arrow matrix because
σ²=1. As in §4 it is a scalar. This scalar is real since it commutes
with T. Scaling T by a common constant, we may take T²=1 or −1.

For L of §2 the relation is TL=ζ^s L^{-1}T. Put T'=uT using the
cycle component of u. Then T' satisfies the same relation with L and
has the same square as T. Consequently T' and L generate a finite
group of semilinear transformations, since products reduce to a
power of L and at most one T', times roots of unity from ±1 and ζ.
Apply §2 to M=E[z] with this group. The resulting lift of E=M/zM
is equivariant, and the actions at zero are those of L and T since
u(0)=1. Extend the lift ℂ[z]-linearly to a polynomial matrix b.
The basis conclusion says b is a polynomial unit. It commutes with
L, is the identity at zero, and satisfies T'b=bT because both sides
are semilinear for the same base action and agree on constants.
Thus b is the required unit of H_c with u σ(b)=b.

This constructs b on all factors and gives

    Ad(b)^{-1} θ Ad(b) = σ

on C. In particular rotations by a half-cycle and quaternionic squares
have been allowed, without any freeness assumption on the action at
the vertices.

## 6. Removing the finite remainder

Lift b to a unit of B congruent to one modulo J. Conjugate θ by this
inner change as in §5. Its associated graded action is unchanged,
and θ now agrees with σ modulo N. Set ν=θσ on B. Then ν−1 takes B
into N, and it raises the path filtration by one because ν is the
identity on the associated graded. As N has a finite path basis with
bounded lengths, ν−1 is nilpotent as a linear operator on B.

For any complex number t use the finite binomial polynomial
ν^t=Σ_j binom(t,j)(ν−1)^j. It is multiplicative and satisfies the
additive exponent law, by polynomial identities from nonnegative
integer exponents. With a=ν^{1/2}, this gives an automorphism and
σaσ=a^{-1} since σνσ=ν^{-1}. Hence

    a^{-1} θ a = σ

on B. This proves algebraic grading descent. In particular no
convergence or algebraization for a completed path algebra is used.

## 7. The descended presentation

We spell out the remaining step to include the loop possibilities
specific to infinite dimension. We use the relation-line argument
of the [finite-dimensional note](2026-09-13-095117-li-zhang-finite-dimensional-descent.md).

Take σ-fixed points in the graded algebra. Descent here is degree by
degree, by writing a vector as its real part plus i times its imaginary
part. The descended algebra is the tensor algebra of the real arrow
bimodule over the real degree-zero algebra, modulo the descended
quadratic relation bimodule. Indeed these assertions hold after
faithfully flat scalar extension, including compatibility of tensor
products over the degree-zero algebra. Pass to a full basic idempotent
in that real semisimple algebra. This is also a full idempotent in
the whole algebra. The resulting tensor presentation is obtained by
taking the corresponding bimodule corners, since for a full idempotent
e of a semisimple ring S₀ the multiplication

    S₀ e ⊗_{e S₀ e} e S₀ → S₀

is an isomorphism.

Each exchanged pair of complex vertices gives the division tag ℂ.
At a fixed vertex the antilinear identification on V_v squares to a
real scalar, normalized to a sign ε_v by scaling as in §5. For sign
+1 use a real basis, and for −1 a basis in quaternionic pairs. The
division tags are ℝ and ℍ respectively. One may see the latter basis
directly by taking pairs x,qx for an antilinear q with q²=−1 and
splitting them off using invariant Hermitian complements. Thus on an
arrow multiplicity space between fixed vertices v,w the induced
antilinear identification squares to ε_v ε_w. For exchanged vertices
use mutually inverse antilinear identifications on the two spaces.

Choose complex arrow lines giving a gentle monomial presentation, with
the set of lines invariant under this action. Here are details for
the possible two-dimensional spaces. The degree-two blocks are indexed
by their intermediate vertex as well as their endpoints. At the
level of multiplicity spaces their relation subspaces are tensor
subspaces with exactly the monomial description of the original
presentation, and the identifications above transport these subspaces.
For a two-by-two block the matching of forbidden pairs singles out
the two lines in each factor by its two rank-one points. For a
two-by-one or one-by-two block with a nonzero relation the forbidden
tensor singles out a line. All the lines so singled out in one arrow
space are members of the same original gentle basis, so there are at
most two. A block consisting of a two-dimensional loop space tensored
with itself is covered by the identical rank-one argument, whether
the forbidden matching is straight or crossed. The two factors then
recover the same unordered pair, and one basis works for both.

If both lines are specified keep them. For a fixed space with one
specified line the sign is necessarily positive, so take a real
complementary line. With no specified line take a real basis for
positive sign, and x,qx for negative sign. At exchanged spaces make
the choices on one and transport to the other. These choices preserve
all relation blocks and the gentle conditions. Thus we obtain an
involution on vertices and arrow lines preserving zero compositions.

The connected components of the complex quiver correspond to the
primitive central factors of B. Indeed a central idempotent has
constant value zero or identity at each vertex. Commuting with
degree-one terms forces the choices equal along edges. An idempotent
with zero constant term vanishes, since it lies in every J^a and
the path grading is separated. Apply this also to the complement on
each quiver component. It follows by descent that the real components
correspond to the orbits of complex components. We now work on a
single such orbit.

If an arrow line is fixed then its endpoints are fixed. At either
endpoint all arrow lines on its side are fixed, since at most two
occur. On the opposite side an exchanged pair would have the same
zero-composition status with the fixed arrow, contradicting the
gentle condition. A singleton there is fixed as well. Propagating
gives a single complex component with all vertices and arrows fixed,
and all signs equal since a line cannot have an antilinear action
squaring to −1. This is uniform type over ℝ or ℍ. Indeed a nonzero
fixed vector can be chosen on each multiplicity line, so each such
arrow has the regular division-ring bimodule, and the forbidden
paths kill the corresponding whole path bimodules. A single isolated
fixed vertex gives the same conclusion.

In the remaining case every arrow line is exchanged. At an exchanged
pair of vertices the quotient vertex is ordinarily gentle with ℂ.
Indeed each incident arrow orbit occurs once at either lift on its
specified side, so the counting and composition conditions descend.
The two paths at the two lifts of a middle vertex are exchanged and
have the same zero status. In particular with both neighboring tags
fixed the relation is the whole path bimodule or zero, as required
by the extra condition (G3).

Each fixed vertex has a pair of incident arrows on every nonempty
side. For a source or sink these are exactly the degenerate special
cases in Li–Zhang, lines 459–465. Otherwise there is one incoming
pair and one outgoing pair. With the two possible fixed middle tags
and three choices for each neighboring tag this is the list of
eighteen cases of Table 3.1. We specify why the relation is exactly
one of the two stated real matching bimodules.

* Between equal fixed tags an exchanged pair of lines has positive
  sign and can be normalized as the spans of x+i y and x−i y in a
  real basis of the multiplicity space. Between unequal fixed tags
  the square is −1, so a vector on one line and its antilinear
  image form the standard quaternionic pair. For a moved endpoint
  use conjugate choices at the two lifts. These are changes on whole
  arrow bimodules. In particular the same normalization works at
  both ends of an arrow, including loops.
* In these bases the real simple bimodules are exactly the ones in
  Li–Zhang, lines 145–171. Equivalently, over a fixed pair of equal
  tags we use two regular bimodules, over unequal fixed tags the
  single ℍ bimodule, and at moved endpoints the indicated ℂ,
  conjugate-ℂ, column or row bimodules. This follows by taking the
  fixed points on the two complex blocks with their standard real
  or quaternionic structures and then taking the basic corner.
* At a fixed middle vertex the two forbidden pairs form a perfect
  matching. Under the above arrow bases the two subspaces spanned
  by the straight and crossed products are precisely the complex
  basic corners of I_v^0 and I_v^1. This uses Li–Zhang's explicit
  block contractions in Table 3.2, lines 493–605. In their notation
  the equal-tag pair is written γ±iγ^i, and the other exchanged pairs
  are γ and its barred partner. The two columns give the two products
  for each matching. They exhaust the corresponding relation spaces
  since the two real bimodules sum directly to the four-path space
  after complexification and taking the basic corner. For instance
  in the real-real-real case the matching of like signs gives the
  real and imaginary parts of (α+iα′)(β+iβ′), and the crossed
  matching uses (α+iα′)(β−iβ′). When the two pairs are the same
  loops these computations use one common basis in both factors,
  as permitted by the remark preceding the special-vertex definition.
  Interchanging the two labels of a pair changes at most which
  matching is used. Faithful scalar extension and the full complex
  basic corner determine the real relation submodule uniquely.

This gives special type. All relations are generated by these local
bimodules by the descended quadratic presentation. The classification
therefore holds on every real component, proving the theorem.

## 8. The presentation wording of connectedness

The usual connectedness convention of Claim 36 is absence of a
nontrivial central idempotent. It is also equivalent to connectedness
of the graded real quiver just constructed, by the component argument
in §7. In contrast, line 366 of the source asks for Morita equivalence
to **some** quotient of a tensor algebra of a connected modulated
quiver. If arbitrary presenting ideals are admitted there, this condition
alone does not ensure connectedness. Under that literal reading the
single-type assertion is false even in finite dimension, quite
separately from the descent theorem.

For example take the real quiver with a loop x at 1 and one arrow
a from 1 to 2, and impose

    x²(x²+1)=0,       a x²=0.

The quiver is connected and the relations even lie in the square
of the arrow ideal. By the coprime factors at vertex 1 and the right
annihilation of x² on the arrow, the algebra is

    (ℝQ/(x²)) × ℂ.

Indeed the idempotent −x² cuts out the ℂ factor, acts trivially on
the arrow block, and the remaining block has just the relation x²=0.
Its complexification is gentle componentwise. The product cannot
have uniform type, because its simple modules have both ℝ and ℂ
as endomorphism rings. It cannot have special type either. In a
finite-dimensional graded presentation of the asserted type the
positive ideal is the radical, since the generators have degree one.
Each real-tag vertex in a special presentation has an even number
of incoming and of outgoing **complex** arrows after splitting and
taking the basic corner, by the special cases and their degenerations.
The real vertex 1 in the first factor has exactly one incoming
complex arrow, its loop. These counts are intrinsic from radical
modulo radical square in the basic complex algebra, with the real
vertex identified by the endomorphism division algebra of its simple
before scalar extension. Equivalently the outgoing count at the
other orientation supplies the same obstruction. Both arguments are
Morita invariant. Thus allowing arbitrary connected presentations
can mix types on separate central factors.

This wording issue does not provide the substantive resolution.
Sections 1–7 establish algebraic descent for arbitrary locally gentle
complexifications and the full classification on each actual connected
factor, including all infinite-dimensional ones.
