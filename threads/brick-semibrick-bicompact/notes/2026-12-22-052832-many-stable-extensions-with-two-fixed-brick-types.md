# Many stable extensions with two fixed brick types

Date: 2026-12-22T05:28:32+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k.
Use finite modules and weights additive on composition
classes. We use the following equivalent torsion-pair
notation for any integral weight θ:

    t = {M : θ≥0 on every quotient of M},
    f = {M : θ<0 on every nonzero subobject of M}.

An object stable for θ has weight zero and every nonzero
proper subobject has strictly negative weight. It is in
particular a positive relative simple for (t,f), using
the terminology of [the extension theorem](2026-12-22-052738-extensions-with-three-relative-simple-terms-over-any-field.md).

## A Brauer–Thrall dichotomy

In E-finite type, if a nonsplit extension of a positive
relative simple V by a negative one U at **any** torsion
pair has a relative simple middle term, then every
nonsplit extension of V by U has that same middle module
up to isomorphism. This is the extension theorem above.

In E-infinite type one can choose θ and **two fixed
bricks** U∈f and V∈t so that a single semibrick of
θ-stable modules X of one endolength is obtained from

    0 → U^a → X → V^b → 0.                                    (1)

Both ends U,V themselves are stable at suitable other
weights. We have Hom(V,U)=0. The more precise assertions
are as follows.

* If k is infinite, take a=b=1. Infinitely many
  pairwise nonisomorphic X of the same class occur.
  U is negative and V is positive at (t,f). We can
  take the **least ordinary dimension** of a varying
  family stable at a common integral weight.
* If k=𝔽_q, there are positive integers d,m,u,v
  with u,v dividing m, and a constant c>0. For every
  sufficiently large multiple N of m, take a=N/u,
  b=N/v. There are at least

      c q^N / N

  different X of k-dimension dN with endomorphism
  field 𝔽_{q^N}. The ends satisfy End U=𝔽_{q^u} and
  End V=𝔽_{q^v}. All X at all these N belong to the
  same semibrick. Here d is the least geometric
  dimension with infinitely many stable types at
  some common weight from k. We do not require U
  and V to be relative simples after restriction.

The infinite-field uniqueness property therefore
characterizes E-finiteness. It also gives a test over
an arbitrary ground field after adjoining one variable,
by [Claim 1](../CLAIMS.md#1-rank-two-and-purely-transcendental-extension).
Over k itself, in all cases, the existence of two
nonisomorphic positive relative simples at the same
torsion pair with presentations (1) using the same
U,V,a,b characterizes E-infinitude. Indeed they would
have the same class and a nonzero map between them
would have to be epic, hence invertible. Use [Claim 9](../CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction).
In the finite-field assertion one also gets arbitrarily
large finite semibricks of a single **ordinary** class
as N grows.

## Choosing the ends

The input is [the stable family theorem, including
Frobenius descent](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).
In E-infinite type work over k itself if infinite, and
over the algebraic closure if k is finite. There are
infinitely many stable modules of one dimension at
one integral weight from k. In the second case use
the geometric step in that proof, before restriction.
One can use projective weights, since clearing positive
denominators realizes any rational additive function
on composition classes over the ground field.
Write ℓ for vector-space dimension, represented by the
regular projective. Choose the least possible dimension
d and fix a witnessing weight θ. After passing to an
infinite subfamily all modules X have the same class.

Use the [maximum proper weight cut](2026-11-27-222404-unique-extensions-at-the-greatest-proper-weight-of-a-stable-brick.md)
with a tie convention. Choose a nonzero proper U′⊂X
of greatest weight −δ, taking one of greatest length
in a tie. Discard the finitely many ordinary simples
first. Put V′=X/U′. For a nonzero proper subobject of U′
the weight is at most −δ. For a nonzero proper subobject
of V′ the weight is strictly negative, by the tie
convention on its inverse image. Every nonzero quotient
of U′ with nonzero kernel has nonnegative weight.
All nonzero quotients of V′ have positive weight.
Thus U′ is negative and V′ is positive for (t,f).
Furthermore U′ and V′ are stable at

    ℓ(U′) θ + δ ℓ,              ℓ(V′) θ − δ ℓ,

respectively. Both weights still come from k. The
parameters take finitely many values by the dimension
bound. By minimality of d only finitely many types
U′,V′ can occur. Fix a pair giving infinitely many X.
For infinite k this proves the assertion with U=U′,
V=V′, after fixing the endomorphism dimension among
its finitely many possibilities.

## A line of extensions over a finite extension of 𝔽_q

In the finite-field case keep the geometric pair and
take two extensions with distinct stable middle terms.
Choose a finite field k_m=𝔽_{q^m} over which both
sequences, with the same models of the ends, are
defined. Choose vector-space splittings and interpolate
their off-diagonal entries on an affine line, writing
X(z) for the result with the two terms at z=0,1.
These are representations since the cocycle equations
are linear. The stable locus is open, by projecting
the finitely many closed incidences with submodules
violating the inequalities. Thus only finitely many
geometric parameters are unstable. This uses stability
over the algebraic closure.

Here is a counting argument that ensures full
**isomorphism orbit** degree. For each j=0,…,m−1
use the family X^{[j]}(w) obtained by raising its
coefficients to the q^j power. There is a nonzero
polynomial P_j(z,w) whose vanishing is necessary for

    Hom(X(z),X^{[j]}(w)) ≠ 0.

Indeed at any fixed stable w on the right at least
one of the two nonisomorphic stable terms at z=0,1
has no map to it. Frobenius preserves θ. Use a full
column minor of the Hom equations nonzero there.
Let D bound all individual degrees of these finitely
many polynomials.

Take N a multiple of m. For any proper divisor s of
N, if X(z) is isomorphic to its s-th Frobenius
conjugate then

    P_{s mod m}(z,z^{q^s})=0.

For q^s>D this is a nonzero polynomial of degree at
most D(1+q^s), since distinct monomials have distinct
exponents. For the finitely many smaller s use instead
a fixed multiple s′ of s with q^{s′}>D. Fixedness up to
isomorphism for s implies the same for s′. Hence among
z∈𝔽_{q^N} only O(N q^{N/2}) values must be removed to
ensure a stable module with geometric isomorphism orbit
of cardinality exactly N.

For all but finitely many z, the polynomial P₀(z,w)
is nonzero in w. Discard the exceptions. Each selected
geometric isomorphism class now comes from at most
max(1,D) remaining parameters. Each Frobenius orbit
accounts for at most N such classes. Consequently there
are at least c q^N/N orbits for some c>0 independent
of sufficiently large N divisible by m.

## Restriction

Restrict the entire extension for each selected z
from 𝔽_{q^N} to k. Over the algebraic closure its
middle becomes the sum of the N distinct conjugates,
all stable at θ. It is semisimple in the semistable
category. Any weight-zero subobject defined over k
would select an invariant subset of this transitive
list. Hence the restriction is stable. Its endomorphism
algebra extends to N copies of the algebraic closure,
so it is the finite field of degree N. Distinct orbits
give different modules and the stability weight is
unchanged. Their endolengths equal d.

For each fixed end use its own auxiliary weight. Its
geometric conjugates are again stable at that weight,
but repetitions may occur. A geometric stable orbit
of size u gives a stable module U over k with that
multiplicity-free orbit as its scalar extension, as
proved in [the Frobenius descent argument](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md#frobenius-descent-over-a-finite-field).
The restricted end is a direct sum of N/u copies of U.
Indeed each simple factor in the semistable category
must be U, by applying Hom after base change to the
geometric direct sum. The resulting extensions split
since they split after scalar extension, which is
faithful on Ext¹. Likewise the other end is V^{N/v}.
These integers u,v are orbit sizes dividing m.
Their endomorphism fields have the asserted degrees.
Finally U∈f and V∈t since the corresponding inequalities
hold on the geometric conjugates, hence on their direct
sums and on all subobjects or quotients defined over k.
This proves (1) over the ground field.
