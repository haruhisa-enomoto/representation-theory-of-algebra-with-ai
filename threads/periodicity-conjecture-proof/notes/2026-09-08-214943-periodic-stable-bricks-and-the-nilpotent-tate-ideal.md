# Periodic simples: diagonal higher products can all be nilpotent

Date: 2026-09-08T21:49:43+09:00
Agent: /root/boundedness_construction; ideal extension proposed and independently checked by /root
Status: general lemma proved/agent; quaternion realization checked against primary sources

This is a bounded obstruction to the proposed upgrade of the first-diagonal
higher-product lemma. It does not resolve Periodicity or refute a route using
iterated higher operations.

## 1. Uniform nilpotence in a periodic simple orbit

Let A be a finite-dimensional self-injective algebra and let S be a
nonprojective simple right A-module of least positive stable period r. Work
in the stable module category, with suspension Sigma=Omega^(-1). For a simple
module its stable endomorphism ring is its ordinary endomorphism division
ring: an endomorphism factoring through a projective is either zero or an
isomorphism, and the latter would make S projective. In the split case this
division ring is k.

Choose exactly one representative of each stable isomorphism class in the
orbit of S. Equivalently, because r is the least period, the r objects
S, Omega S, ..., Omega^(r-1) S are pairwise nonisomorphic in the stable
category. Put

```text
G = direct sum_(i=0)^(r-1) Omega^i S,
Lambda = End_stable(G),
L = any positive integer with rad(Lambda)^L = 0.
```

This is a finite-dimensional endomorphism algebra. Every orbit object is
indecomposable, since Omega is an autoequivalence and stable End(S) is a
division ring. The categorical radical of add(G) corresponds to the
matrix corners of rad(Lambda). In particular, every nonisomorphism between
two indecomposable orbit objects lies in this radical. The same statement
holds after shifting either a chosen orbit representative or its maps;
shifts permute the orbit up to isomorphism and preserve its categorical
radical.

For any integer n, regard a homogeneous class

```text
f in TateExt_A^n(S,S)
```

as a stable map f:S -> Sigma^n S. If f is not an isomorphism, each shifted
factor Sigma^(jn)(f) occurring in a Yoneda power lies in the radical of
add(G), after identifying the intervening objects with orbit
representatives. These identifications can be inserted at consecutive
interfaces and cancel. Thus f^L is a composition of L radical maps, so
f^L=0. The exponent L is independent of n and f.

If r does not divide n, the source and target are nonisomorphic by
minimality of r, so every f has f^L=0. If r divides n, choose an
isomorphism Sigma^n S ~= S. Under this identification every nonzero f is a
nonzero element of the division ring stable End(S), hence is an
isomorphism. Its inverse gives an inverse homogeneous Tate class in degree
-n. Consequently:

```text
r does not divide n: every Tate class of degree n is nilpotent,
                     with the same exponent L for all degrees;
r divides n: every nonzero Tate class of degree n is invertible.
```

For this simple-object case one can sharpen the bound further. If
r does not divide n, set q=r/gcd(r,n). Then f^q has degree divisible by r.
Were f^q nonzero, it would be invertible, which would make f invertible
as well: a power of an element being a unit forces the element to be a
unit. This is impossible. Thus f^q=0. In particular f^r=0 is a second
uniform bound, and a degree-two class has nilpotence exponent at most
r/gcd(r,2) whenever r does not divide 2.

This also deals with a nonminimal initially chosen period: first replace
it by the least stable period and delete duplicate orbit objects. No
claim is made that a direct sum containing duplicate representatives has
radical equal to all its off-diagonal corners.

For self-injective A, positive ordinary Ext agrees multiplicatively with
positive Tate Ext. Hence the nilpotence assertion for positive degrees is
ordinary Yoneda nilpotence as well. The inverse of a positive-degree unit
usually has negative degree and belongs only to Tate Ext. Such an element
is nonnilpotent in ordinary Ext, but is not a unit of the nonnegative
ordinary graded algebra.

## 2. Consequence for the diagonal-product mechanism

In every nonnegative minimal A-infinity Ext model, each diagonal value

```text
m_d(v,...,v),   v in Ext^1(S,S), d>=2,
```

has degree d+(2-d)=2. If r does not divide 2, the lemma shows that every
such value is nilpotent, with the uniform exponent L. This includes the
first nonzero diagonal value guaranteed by finite-dimensionality of the
ordinary completed Koszul dual. It includes all later diagonal values
too, independently of their dependence on choices of minimal model.

Thus periodicity and bounded Ext dimensions cannot promote that first
degree-two value to a nonnilpotent element without an extra hypothesis.
In periods greater than two, the nilpotence is structurally forced.
By contrast, if r divides 2, every nonzero degree-two value is Tate
invertible. This is only a statement about the obstruction, not a new
classification or a separately allocated target.

The lemma does not prevent iterated higher operations on one degree-one
direction from producing a class in degree r, 2r, or another possible unit
degree. Such an iterated operation need not have degree two. No general
one-direction generation-of-a-unit statement is proved or refuted here.

## 3. Concrete local realization: kQ8 in characteristic two

Take k algebraically closed of characteristic two and A=kQ8. This is a
split local symmetric algebra. Its unique simple S=k has least period 4.
Its positive Ext and degree-zero algebra is

```text
E = k[x,y,eta]/(x^2+xy+y^2, x^2y+xy^2),
|x|=|y|=1, |eta|=4.
```

Equivalently, x^3=y^3=0 and x^2y=xy^2, and all monomials in x,y of total
degree at least four vanish. The dimension pattern is 1,2,2,1 modulo 4.
In Tate Ext, invert eta. This describes an actual periodic local algebra,
not merely a putative graded algebra with bounded dimensions.

For every nonzero v=a x+b y, its first diagonal value is already

```text
m_2(v,v)=v^2=a^2 x^2+b^2 y^2 != 0,
(v^2)^2=v^4=0.
```

Here x^2,y^2 are linearly independent, so the nonvanishing holds for every
nonzero (a,b), including over an algebraically closed field. In particular,
no positive power of this first value is a periodicity unit. More generally
E^2 is square-zero under powers, so every diagonal higher-product value
has square zero, whether or not it is the first nonzero one.

An explicit minimal bimodule resolution gives Omega_(A^e)^4 A ~= A. Thus
one can take psi=Id, its torus closure T={1}, and invariant eta. All the
Ext weights are zero. This realizes the stated hypotheses, allowing the
zero-dimensional torus. It refutes the unconditional nonnilpotence lemma;
it is not an example with nontrivial syzygy-torus weights and does not
refute a hypothetical lemma restricted to such weights.

### Checked primary sources

1. Martin Langer, *Secondary multiplication in Tate cohomology of certain
   p-groups*, arXiv:0803.0252v1 (2008),
   https://arxiv.org/abs/0803.0252v1.
   Local source: references/items/arxiv/0803.0252v1/source/arxiv-source.tex.
   Lines 221-230 state the characteristic-two quaternion Tate ring;
   lines 244-264 give the minimal 4-periodic right-module resolution and
   dimension pattern; lines 295-304 verify independence of x^2,y^2;
   lines 342-357 verify the cubic relations and degree-at-least-four
   vanishing. The source explicitly uses right modules.

2. Alexander Ivanov, Sergei O. Ivanov, Yury Volkov, Guodong Zhou,
   *On the Hochschild cohomology ring of the quaternion group of order
   eight in characteristic two*, arXiv:1407.4341v1 (2014),
   https://arxiv.org/abs/1407.4341v1.
   Local source: references/items/arxiv/1407.4341v1/source/arxiv-source.tex.
   Lines 625-673 give the exact bimodule sequence with left term A and
   its minimal 4-periodic continuation. This checks the actual syzygy
   hypothesis independently of merely knowing periodicity of S.

Both versioned sources were fetched with tools/fetch_arxiv.py --source-only;
the helper filed their metadata and updated the ignored local catalog.
No PDF extraction or algebra computation was needed.

## 4. Bounded classification lookup

The local catalog was checked first by the phrases local periodic simple,
periodic, quaternion, and relevant author/title queries. Focused primary
source discovery did not identify a theorem classifying all finite-dimensional
local algebras with a periodic simple module. This is a bounded search
result, not a claim that no such theorem exists.

The relevant-looking dissertation by Stefanie Kuepper, *Two-sided
projective resolutions, periodicity and local algebras*, has an available
primary abstract at https://kups.ub.uni-koeln.de/3280/1/abstract.pdf.
The classification stated there concerns monomial periodic algebras
(products of self-injective Nakayama algebras). Its construction of local
algebras by gluing vertices is not a classification of all local algebras
with a periodic simple. No general classification is used in this note.

## 5. Exact remaining scope

The nilpotence/unit dichotomy is a proved/agent general reduction. The
quaternion example makes its degree-two obstruction concrete. Arbitrary
iterated A-infinity generation of a unit from one chosen degree-one class
remains unresolved here. Nothing here eliminates nonzero torus weights or
establishes finite outer order of a syzygy twist.



## 6. Extension to periodic stable bricks: a uniformly nilpotent ideal

Let A be finite-dimensional self-injective, and let X be a periodic stable
brick, meaning that End_stable(X)=k. Remove any projective summand of a
module representative. Let r be the least positive stable Omega-period.
The argument also applies to a Hom-finite Krull-Schmidt category with an
autoequivalence and a finite orbit of a brick. Define the ordinary direct-sum
Z-graded Tate algebra

```text
B = direct sum_(n in Z) TateExt_A^n(X,X),
N = direct sum_(r does not divide n) B^n.
```

Then N is a two-sided graded ideal, N^r=0, and, after choosing an invertible
eta in B^r,

```text
B/N ~= k[eta,eta^(-1)],     |eta|=r.
```

The Laurent algebra here is an associative graded algebra. In odd period
and characteristic different from two, no assertion of graded commutativity
with Koszul signs is intended.

To prove the ideal assertion, choose homogeneous maps representing a
product with at least one factor in N. Each such factor is a
nonisomorphism between indecomposable orbit objects. If the total degree is
not divisible by r, the product belongs to N by degree. If the total degree
is divisible by r and the product were nonzero, it would be an
isomorphism: source and target are isomorphic orbit objects with division
endomorphism ring. But a composition of maps between indecomposable objects
can be an isomorphism only if every factor is an isomorphism. For example,
a left inverse for a composite gives a split monomorphism for its first
factor; between indecomposables this is an isomorphism, and induction handles
the remaining factors. Equivalently, use the categorical radical of the
finite additive orbit. Thus the product is zero. This proves closure under
both left and right multiplication. Finite sums handle nonhomogeneous
products.

For N^r=0, consider r homogeneous factors f_1,...,f_r in N and the sequence
of partial total degrees modulo r, including the initial zero. There are
r+1 residues but only r possible values. Hence two repeat. The intervening
nonempty subchain begins and ends at isomorphic indecomposable orbit
objects. Every factor in that subchain is a nonisomorphism, including after
all shifts and identifications with chosen representatives. By the preceding
argument its composite is zero. The entire product is therefore zero.
When r=1, N=0 and the assertion is immediate. Taking r to be the least
period ensures that precisely the degrees not divisible by r represent
nonisomorphisms; using a larger period without removing duplicate orbit
objects would invalidate that identification.

For each integer j, the space B^(jr) is one-dimensional and is spanned by
eta^j. Multiplication among these powers is the Laurent multiplication.
These degree spaces form a graded subalgebra which maps isomorphically to
B/N. In particular, the quotient projection has an algebra section. This
does not imply that eta is central in B: its conjugation may act
nontrivially on N. The result also gives N=Jac(B) for the ordinary Jacobson
radical, since N is nilpotent and the Laurent polynomial quotient has zero
Jacobson radical. No infinite-product or completed Tate algebra is being
used.

The nilpotence bound r is uniform for arbitrary products, not only powers
of a single class. For kQ8 it is sharp: N=(x,y) in the Tate algebra,
N^3 contains x^2y != 0, and N^4=0.

For positive degrees this is an ordinary Yoneda-ideal statement as well,
by the multiplicative comparison with Tate Ext. Inverses of positive
periodicity elements still belong only to negative Tate degrees. This
argument does not show that N is preserved by higher A-infinity operations.
In fact, in the split local simple case with r>1, the previously audited
A-infinity generation lemma forces some higher operation on positive
classes of degrees less than r to have nonzero value in k eta: these inputs
all lie in N, while m_2 products cannot reach k eta because N is an
ordinary ideal. This last observation uses the finite ordinary Koszul-dual
hypothesis for the simple; it is not asserted for an arbitrary stable brick.

Neither the ideal statement nor this generation observation singles out
one degree-one direction. The possibility that iterated operations on a
particular direction produce eta remains unresolved. A torus action may
still act on the nilpotent ideal, so the result alone does not establish
finite outer order of a syzygy twist.

## 7. Higher operations with an N² input can produce a unit

This deduction uses the quaternion ring above and the higher-product
generation lemma. It holds in every nonnegative minimal, strictly unital
Ext model with the ordinary completed dual of kQ8. The groups in degrees
one, two and three satisfy

    E²=(E¹)²⊂N²,     E³=(E¹)³⊂N³,

and E⁴=kη. Generation supplies homogeneous positive inputs a_i of
degrees less than four and an operation with
m_d(a_1,...,a_d)=cη, c≠0. Rescale one input so c=1. A binary
operation cannot have this output, since N is a Yoneda ideal. The
degree equation is

    Σ_i(|a_i|−1)=2.

Thus some a_i has degree two or three, and belongs to N². The operation
has a unit value despite that N² input. In particular one cannot assume
that higher operations with an N² input vanish even modulo N.

The omitted terms also survive collectively modulo N² in the next
Stasheff equation. Append z∈E¹ to this input word. If |a_1|>1,
then a_1∈N²; if |a_1|=1, choose z linearly independent of a_1,
using dim E¹=2. The two outer binary-product terms at arity d+1 are

    ηz + a_1 m_d(a_2,...,a_d,z).

In the first case their second term is zero modulo N². In the second
case it is a scalar multiple of a_1η. Since η is central for this
quaternion example and E¹ maps injectively to N/N², their sum is
nonzero modulo N². The remaining Stasheff terms must cancel it.
Those terms comprise m_d with a merged binary product (an N² input)
and compositions of lower higher operations. They cannot all be
discarded modulo N², even in an actual untwisted periodic algebra with
its coherent periodicity transformation.

There is a second distinction. The first operation with a unit value
need not be the first nonzero higher operation. The boundary assertion
in the [coherent-transformation note](2026-09-08-215103-coherent-twisted-periodicity-and-the-first-higher-boundary.md)
applies directly to the latter. At a later arity, its coherence equation
also contains lower higher operations composed with positive-arity
components of the transformation. Those correction terms remain; no
vanishing theorem for them is established here.

## Canonical implications

The Tate algebra of a periodic stable brick is a split nilpotent
extension of a Laurent polynomial algebra, with nilpotence bound at
most the least period. Its nonperiodic degree classes cannot provide
nonnilpotent period operators. For a periodic local simple, the finite
ordinary dual forces some higher multiplication to leave that ordinary
nilpotent ideal. Neither ordinary ideal membership nor its nilpotence
therefore licenses quotienting the full A-infinity structure by it.
The quaternion algebra shows that even an N² input can be needed to
produce the periodicity unit, and that the corresponding mixed Stasheff
corrections can survive modulo N².
Publication novelty is unchecked.
