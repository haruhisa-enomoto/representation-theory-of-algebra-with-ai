# A self-orthogonal nonprojective in a degeneration of split semisimple algebras

Date: 2026-12-24T16:23:33+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We construct a finite free symmetric ℤ[t]-algebra R with a
perfect trace pairing and a character. There is one integer
m such that over **any** field, specializing t to a scalar a,

* for a≠0 the algebra is k × Mat_{m+1}(k) × Mat_m(k),
* for a=0 the character is nonprojective and has zero
  positive self-extensions.

So both Auslander–Reiten and Tachikawa II can fail at a
single prescribed parameter while every module off it
is projective. In particular no implication from failure
in characteristic p to failure in characteristic zero
holds for either conjecture on integral algebras, even
after passing to algebraic closures.

The construction uses right modules. Its input is an injective
simple S of infinite grade at one vertex of an algebra Δ,
with Δp=k p. Infinite grade means Extⁱ_Δ(S,Δ)=0 for i≥0.
Over a field alone any such split input works. We use
[the integral two-axis example](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md)
for a single family over ℤ, with its status proved/agent.
Here p is its last source and S the augmentation. All the
calculations below are elementary matrix and module arguments.

## 1. Two blocks suffice without the symmetric requirement

There is a shorter construction of an ordinary algebra with
the stated jump for Auslander–Reiten. In this section take
K=Δ, ε the character, e=1−p, J=ker ε=Ke. Denote left
multiplication on J by L. Include K as a unital subalgebra of

    P = k × Endₖ(J)                 by a ↦ (ε(a),L_a).

This is injective since ap=ε(a)p, and the formula retrieving
a from ε(a) and L_a(e) also splits it integrally. Use the
subalgebra K[t]+tP[t] in P[t]. With a vector space splitting
P=K⊕U it is free over k[t] on K and tU. Inverting t gives P.
The fibre at zero is

    B=K ⋉ I,                   I=P/K

with square-zero ideal I. The quotient I identifies as a
K-bimodule with Endₖ(J)/L_J, via (c,T)↦[T−cL_p]. This also
follows by subtracting the image of c p before taking the
quotient. In particular

    0 → J → J ⊗ₖ DJ → I → 0                                            (1)

is exact, with D vector space dual. The left K-module J is
projective and S⊗_K J=0, so S⊗ᴸ_K I=0. Thus induction
S⊗ᴸ_K B gives exactly the inflated character and preserves
its self-extensions by adjunction. It is nonprojective,
since extending back along B→K recovers S.

On the right DJ is injective. The sequence 0→J→K→S→0
gives Extⁱ_K(S,J)=0 for i≥2 by infinite grade and injectivity
of S. Hence Extⁱ_K(S,I)=0 for i>0 by (1). By induction
and adjunction this proves Extⁱ_B(S,B)=0 for i>0. More
precisely, Hom_K(S,J⊗DJ)=0 and Hom_B(S,B) is a line by
(1). We have obtained the desired ordinary example with
generic algebra k × Mat_{dim Δ−1}(k). The same argument
over each field applies to the one finite free ℤ[t]-table.

## 2. The trace condition for a symmetric construction

Here is a general recipe over a field. Suppose K has a
character χ with right module X of infinite grade and
zero positive self-extensions. Suppose there are two
projective left K-modules V,W with

    X⊗_K V = X⊗_K W = 0,

    tr(a|V) − tr(a|W) = χ(a)                   (a∈K).                   (2)

Require the representation K→P given by the three actions
to be faithful, where

    P=k × Endₖ(V) × Endₖ(W),           Θ(c,F,G)=c−tr F+tr G.

By (2), Θ kills K, so K⊆K^⊥ for the perfect symmetric
pairing (x,y)↦Θ(xy). Here K^⊥ is a K-bimodule. Use

    R=K[t] + t K^⊥[t] + t² P[t]              inside P[t].              (3)

The products stay inside by the bimodule property.
For a splitting P=K⊕U⊕Z with K^⊥=K⊕U the free module is
on the three pieces K,tU,t²Z. Its generic algebra is P
and the fibre at zero is the graded algebra

    R₀=K ⊕ (K^⊥/K) ⊕ DK,                                              (4)

in degrees 0,1,2. Here P/K^⊥≃DK by the trace. The products
are induced by the filtration, with all terms past degree
two zero. In particular (4) contains and retracts onto K.

The trace t⁻² Θ on (3) has polynomial values since Θ
vanishes on K^⊥. It is perfect. The pairing identifies
K with the dual of Z and is perfect on U by reduction
modulo K. In the matrix for the scaled trace these are
the blocks along the antidiagonal and everything above
that antidiagonal vanishes. This argument also works
over ℤ whenever the original inclusion K→P splits
on abelian groups. In that case dualizing the inclusion
gives a surjection P→DK with kernel K^⊥. All indicated
quotients are free, and the pairing on K^⊥/K is perfect
by the two exact sequences or by reduction in every field.
In particular (3) commutes with specialization, using
the three displayed free pieces. Evaluating t at zero
means taking the fibre, not the image inside P.

The crucial tensor calculation uses the scalar factor
in P **once**. As a left K-module its other two factors
are sums of V and W. Consequently

    X ⊗ᴸ_K K → X ⊗ᴸ_K P

is an isomorphism. Indeed the scalar factor is the left
character DX. By duality X⊗ᴸ_K DX is the dual of the
derived self-maps of X, hence k in degree zero only.
The map on this factor is induced by χ and is nonzero
in degree zero. Further X ⊗ᴸ_K DK=0 by infinite grade.
The exact sequences

    0 → K^⊥ → P → DK → 0,            0 → K → K^⊥ → K^⊥/K → 0

now imply X⊗ᴸ_K (K^⊥/K)=0. Thus X⊗ᴸ_K R₀ is exactly the
inflated X. Adjunction preserves all its self-extensions,
and projecting back to K shows it cannot be projective.
This proves the construction once we achieve (2).

## 3. Obtaining the trace condition from three small projectives

Start again from Δ,S. Take the radical-square-zero algebra L
on the arrows

    1 → 2 ⇄ 3,

using the convention that a path from i to j lies in e_i L e_j.
Let T be the right simple at 1. It is injective. Put

    A=Δ⊗L,                        N=S ⊠ T,
    K=( k   N ),                  X=(k,0),
      ( 0   A )

with X the right character χ at the new vertex. Then N is
an injective simple of infinite grade over A by tensoring
resolutions. The new X is injective too. Its cover has
kernel (0,N). Into the old regular summand (0,A) the
derived maps from X vanish by infinite grade of N.
Into the new projective the calculation is just the map
from k to the derived self-maps of N, taking one to the
identity. It is an isomorphism. Thus X has infinite grade.

Let q_i be 1⊗e_i in the old block, and take

    V=K q₁ ⊕ K q₃,                     W=K q₂.

These are projective on the left and X annihilates them.
Their sum is the left ideal at the whole old block, so
the representation together with χ is faithful. Retrieving
an element on the two complementary idempotents again
splits the inclusion on the underlying abelian groups.

To compute traces look first just at L. The dimensions
of its three left projectives by vertices form the columns of

    ( 1  1  0 )
    ( 0  1  1 )
    ( 0  1  1 )

The first and third columns add to the second. All arrows
have zero trace. Thus for every element of L the first and
third traces add to the second trace. The same is true on
the old parts A q_i for any element of A, by tensoring
with the left regular representation of Δ and using the
product rule for traces. The only new contribution in K
is N q₁, a single line acted on by χ. This proves (2)
integrally, including in characteristic two.

For d=rank Δ the two ranks are 3d+1 and 3d. Thus m=3d
works in the theorem. The trace calculation explains the
three vertices. They realize one exact relation among the
projective columns with the required nonzero coefficient
at a source.

## 4. Specialization to an arbitrary scalar

The projection to the scalar factor gives a single
character of R over ℤ[t]. Write s=(1,0,0) in P. The
element t²s lies in R. It corresponds to the character
under the perfect trace pairing, and its image under
the character is t². In particular the actual composite
of the two maps

    character → regular → character

given by the pairing and the quotient is multiplication
by t². In the special fibre the first map is still nonzero,
whereas the composite is zero.

For any commutative nonzero ring U and a∈U use t↦a.
The character over the specialized algebra has zero positive
self-extensions and zero positive Ext into the regular
module. Indeed take the ordinary free bar resolution over
ℤ[t], split on the underlying modules, and the cochains
for either target. They have finite free terms. In every
positive degree the three terms are exact at the middle
after reduction to any residue field. This is the theorem
on fields, including the symmetric regular test. Near each
prime, unit minors of the two maps of the ranks at that
prime exhibit split exactness at the middle. Eliminate
the first minor and use the second on the complementary
summand, using the zero composite. Thus exactness persists
after all base changes.

If a is a unit the character is projective. Otherwise it
has infinite pd, since passing to a residue field at a
maximal ideal containing a would preserve any finite
projective resolution. Indeed the terms are U-projective
and the character itself is U-free. The resulting special
character over the field is nonprojective over a symmetric
algebra, so cannot have finite pd.

Taking a single nonzero integer gives a table for which
failure occurs in precisely the positive characteristics
dividing that integer, over **all** fields in those
characteristics. More generally any polynomial in any
number of parameters can be used for a. Its zero set is
exactly the failure locus on field points.
