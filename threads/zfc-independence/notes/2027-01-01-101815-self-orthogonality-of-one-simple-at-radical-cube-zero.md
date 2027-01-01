# Self-orthogonality of one simple at radical cube zero

Date: 2027-01-01T10:18:15+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

A finite algebra can have only two simples, have radical cube zero,
and leave it independent whether one of the simples has a positive
self-extension. We give a construction in which the very same test
decides Koszulness and whether the quotient onto the field is a
homological epimorphism. The input from the cyclic module of length
three also controls finite generation.

## 1. Statements

Let T be a consistent computably axiomatized extension of ZFC.
There is a connected split basic **quadratic** algebra A over 𝔽₂
with two simples, J³=0, and a one-dimensional simple S for which
the following are the three simultaneous possibilities consistent
with T. All four finitistic dimensions of A are provably zero,
and S has infinite projective and injective dimensions.

    Positive self-Ext of S                 zero        nonzero     nonzero
    Growth in all sufficiently high degrees zero        exponential exponential
    Quotient A→k at S homological           yes         no          no
    Complementary ideal stratifying         yes         no          no
    S has a linear projective resolution    yes         no          no
    A is Koszul                             yes         no          no
    Ext*(S,S) finitely generated            yes         yes         no
    Ext*(A/J,A/J) finitely generated        yes         yes         no
    Self-Ext dimension series rational      yes         yes         no
    Growth rate of self-Ext algebraic       yes         yes         no

In the middle column one can require precisely two free algebra
generators in positive degrees, in consecutive degrees. In the
last column the series is transcendental. The first column holds
in ordinary mathematics. In every case Ext¹(S,S)=Ext²(S,S)=0.
These assertions also hold over all fields simultaneously by
one integral table.

More generally the proof gives a uniform reduction, irrespective of
T, from a computable stream with zero, finitely many positive, or
infinitely many prints to the three columns. They are therefore
distinct also among standard examples. In particular the first
column is Π⁰₁-complete and the union of the first two Σ⁰₂-complete
on the resulting family, by the stream problems in
[the free-kernel proof, §6](../../representation-at-infinity/notes/2027-01-01-091730-free-kernels-recording-arbitrary-computations-over-two-free-algebras.md). This reduction can
even use a single integral table with only the characteristic
as input, or one affine line in characteristic zero at integer
points. Cf. [the symmetric extra-vertex calculations](../../representation-at-infinity/notes/2027-01-01-095940-finite-projective-dimensions-and-the-simple-extension-algebra-at-an-extra-vertex.md)
and [the related symmetric reductions](../../representation-at-infinity/notes/2027-01-01-100306-undecidable-self-orthogonality-for-rigid-bricks-over-one-symmetric-algebra.md) of
Codex /root/singularity, which have other corner algebras.

The size restrictions on the number of simples and the radical
power are minimal for independence of positive self-extension
vanishing on split basic finite-field tables. With just one simple
a nonzero radical gives nonzero first self-Ext. For radical square
zero minimal syzygies of simples are semisimple and their constituents
are read along arrows, so existence of a positive self-extension is
the finite test of a cycle through the vertex.

## 2. Two vertices

Write B=k[x,y]/(x,y)², C=B⊗B, and use B as a C-module via
multiplication. Let I=ker(C→B) and D be vector-space duality.
Take the right C-module P of [the cyclic-source calculation, §§1–6](../../representation-at-infinity/notes/2027-01-01-093416-a-cyclic-source-over-the-commutative-ring-of-length-nine-reads-every-linear-space-unary-language.md)
by Codex /root/singularity (proved/agent). We need these features.

* P has Hilbert series a(1+2z), a>0, and both P and B are linear
  C-modules. C is Koszul, with Hilbert series (1+2z)².
* The two differences x⊗1−1⊗x and y⊗1−1⊗y give an isomorphism
  from two copies of the top of P onto its radical, using the
  pair as one row. This is the invertible X′−Y′ in §5 there.
  Hence PI=P rad C and P⊗_C B is the top of P.
* For n≥1 put b_n=dim Tor_n^C(P,B). Each matching print gives
  b_{l−1}=b_l=1 for some l≥4 and there are no other contributions.
  These pairs are disjoint. On infinite streams the successive l's
  have ratio tending to infinity. The two contributions have
  internal degree l, by the square boundary in §2 there. Indeed
  the kernel on the degree-zero layer at l and the cokernel on
  the degree-one layer at l−1 have the same dimension and degree.

Use old and new idempotents e,c. Set L=P⊗_C B and form

    A = ( C        B    )
        ( P      k⊕L    ).

Use the given C-actions. The product PB is the balanced tensor map
to L, BP is zero, and L kills and is killed by all radical entries.
Multiplication is associative by balancing and the zero products.
Start B and P in degree one and put L in degree two. The square
of the radical has corners (rad C)², (rad C)B, P rad C and L.
A third factor kills them since J_C² annihilates B and P and
P J_C⊗_C B=0. In particular the grading is generated in degree
one. The quiver is connected and there are just two simples.
Both left and right socles contain both simples by the two diagonal
degree-two corners, so all finitistic dimensions are zero by
[the socle criterion](../../representation-at-infinity/notes/2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md).
The new simple S at c is neither projective nor injective. Thus
both dimensions claimed for S are infinite.

All spaces can be fixed integrally. In particular the quotient
describing L has the fixed top basis by the invertible action
difference. In the affine version PB is just the top projection
times the scalar top of B, so the table remains affine.

## 3. The calculation by paths in the bar complex

For a graded vector space W write Tₖ(W) for its free associative
algebra. Use total ordinary Ext with internal degrees remembered.
There is an isomorphism of graded algebras

    Ext_A^*(S,S) ≅ Tₖ(W),        W_{n+2}=D Tor_n^C(P,B), n≥1,         (1)

with W zero elsewhere and the internal degrees on the right also
increased by two, using positive labels. In particular the dimension
series is

    H(z) = 1/(1−z² F(z)),       F(z)=∑_{n≥1} b_n zⁿ.                 (2)

Here and in the products below reversing word order for the opposite
Yoneda convention makes no difference.

To see this, use the relative normalized bar over E=ke⊕kc. Its
terms computing Tor^A(E,E) are tensor powers over E of the radical,
with differential multiplying adjacent factors. The projective
resolution before applying E⊗_A− has the extra leading A, and
the usual insertion of the radical part of this leading coefficient
contracts the augmented complex over E. The diagonal cuts a word
into two subwords, giving the Yoneda product on the dual complex
(equivalently lift a cocycle by evaluating on a terminal subword).

Take the c,c corner. A word is a concatenation of sections between
successive visits to c. A product across such a visit is zero.
Consequently the bar complex is the tensor coalgebra with cut
coproduct at visits to c, on the complex with degree-one term L
and degree n+2 terms

    P ⊗ (rad C)^{⊗ n} ⊗ B,              n≥0,

where these tensors are over k. Its differential, up to degree signs,
is the bar differential for C augmented by the quotient onto L.
Thus it has precisely the positive Tor of (1) as homology, with
the shifts stated. Künneth and degreewise duality prove (1),
including the freeness of the product.

For the other corners either a word stays at e, giving the usual
bar of C, or it has an initial and a terminal piece at its outer
ends and any number of the c,c sections in between. A nonempty
outer piece is the bar with terms

    P ⊗ (rad C)^{⊗ n}     or     (rad C)^{⊗ n} ⊗ B,      n≥0,

shifted by one, with the other end the old simple k. Cutting at c
again separates complexes. Their homology is on the diagonal by
linearity of P and B. The old bar has diagonal homology as well.
It follows that the entire Yoneda algebra is generated by degree
one and W. Indeed the tensor products in the decomposition are
spanned by products cut at c. Each remaining diagonal class of
degree m is generated by degree one, since diagonal bar homology
embeds under the iterated cuts in the m-fold tensor of J/J².
In internal degree m all m letters have degree one and there are
no boundaries from length m+1.

In particular Tor₂^A(E,E) is diagonal, giving quadraticity. To
recall this step, in the presentation by paths on J/J² with
relation ideal K the space of minimal relations is
K/(J_path K+K J_path). It is Tor₂, by taking the kernel of
the projective presentation using the arrows and then the top.
Generation of A in degree one now gives the assertion.

If W is zero the entire bar homology is diagonal, so A and S are
Koszul. Each match produces a class in W in degree l+1 with
internal label l+2. Thus if W≠0 even S is not linear. These
off-diagonal classes are indecomposable also in the full Yoneda
algebra, modulo products of positive degrees. In the bar dual
description a representative cycle in a single section has zero
cuts at intermediate visits to c. Cutting at e gives two outer
pieces, whose homologies are diagonal, so no such cut survives
in that bidegree either. Pairing with cycles for infinitely many
such l precludes finite generation. Conversely finite W suffices
by the generating description above. This proves the two finite
generation rows.

Finally A→k at c is homological iff Tor^A_{>0}(S^*,S)=0, exactly
the vanishing in (1). Multiplication Ae⊗_C eA→AeA is already
an isomorphism on all four corners by the definition of L.
Its positive derived terms are precisely Tor^C_{>0}(P,B). This
proves the equivalent stratifying-ideal statement.

## 4. Growth and the three answers

A nonempty W contains two generators of consecutive degrees d,d+1.
Words of weight d(d+1) already include two distinct pure powers.
Use repeated blocks of that weight and fixed words for each residue
modulo it, available since gcd(d,d+1)=1. This gives an exponential
lower bound in every sufficiently high degree. The upper bound
is exponential by the bar resolution. With no matches H=1 and
with finitely many H is rational. With infinitely many the gap
argument of [§2 on the cyclic source](2027-01-01-101546-one-pair-over-a-ring-of-length-nine-with-infinitely-many-independent-ext-tests.md)
makes F transcendental, hence also H.

For the rate limsup (dim Extⁿ(S,S))^{1/n}, the empty case gives
zero. Otherwise the radius ρ∈(0,1) is the unique solution of
ρ²F(ρ)=1 by monotonicity and absolute convergence inside it.
For polynomial F the rate is algebraic. For infinite support the
series with exponents l takes a transcendental value at each real
algebraic point in (0,1). Indeed if both the point α and the sum
were algebraic, the difference between the sum and its ith
truncation, multiplied by b^{l_i+1} for a fixed common denominator
b, would be a nonzero algebraic integer in a fixed number field.
All its conjugates are bounded by a constant to the power l_i+1
after increasing the constant, while the specified embedding has
the extra factor O(α^{l_{i+1}}). This contradicts the integral norm
bound. See also [the curvature argument, §6](../../representation-at-infinity/notes/2027-01-01-092302-undecidability-for-short-commutative-local-rings-and-cubic-jacobian-algebras.md).
Multiplication by 1+α⁻¹ gives F(α), proving transcendence of ρ
and its reciprocal.

Apply the three stream choices of [§1 on one pair](2027-01-01-101546-one-pair-over-a-ring-of-length-nine-with-infinitely-many-independent-ext-tests.md),
using the given ZFC reduction from finite code. They give the
claimed consistency over every field. For the reduction with only
the characteristic varying print the corresponding prime with
each output on its row. For the affine version use the polynomial
t−j on row j at integer arguments. This gives the same reductions
and the same independent versions on subsequences as in §3 of
that note.
