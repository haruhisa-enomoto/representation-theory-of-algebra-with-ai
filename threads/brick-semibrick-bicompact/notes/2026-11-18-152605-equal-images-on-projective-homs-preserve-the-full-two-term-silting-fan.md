# Equal images on projective Homs preserve the full two-term silting fan

Date: 2026-11-18T15:26:05+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically closed
field. Write Hⱼᵢ=eⱼAeᵢ for the space of maps i→j in the projective
convention of categorical composition. Fix zᵢ∈rad(eᵢAeᵢ) and z=Σᵢzᵢ.
Suppose that for every pair of distinct vertices

    zⱼ Hⱼᵢ = Hⱼᵢ zᵢ.

Then reduction to A/(z) gives a bijection on two-term presilting objects
and on the indecomposable objects in this class. It preserves g-vectors
and compatibility in both directions, hence identifies the entire
two-term silting fans. In particular a minimal brick-infinite algebra
admits no nonzero such z. This applies to every diagonal radical element
satisfying Az=zA. There are no conditions on the kernels of the two
multiplications, on the diagonal Hom spaces, or on the characteristic.

The case of a central radical generator is included in the reduction
theorem of [Eisele, Janssens and Raedschelders](https://doi.org/10.1007/s00209-018-2067-4).
The earlier [equal-kernel argument](2026-11-18-152240-equal-kernels-and-images-on-projective-homs-preserve-the-two-term-silting-fan.md)
uses one quotient of the differential space on which the two endpoint
operators are injective. Here two representatives of the same orbit
supply a common value of those operators.

## An open orbit lifts across a common image

Let M be a finite-dimensional B,C-bimodule for finite-dimensional
algebras B,C. Suppose l∈rad B and r∈rad C satisfy

    D=lM=Mr,      lD=Dr=0.

The common image D is a subbimodule, since Mr is left B-stable and lM is
right C-stable. Write G=Bˣ×Cˣ, acting by left and right changes of bases.
If G has an open orbit O on M/D, its whole inverse image is one open
orbit on M. Conversely an open orbit on M projects onto an open orbit
on M/D. We prove the first assertion at an arbitrary h∈M above O.

Put I=B l B and J=C r C. These radical ideals send M into D on their
respective sides and kill D. The linear subspace L=I h of D is stable
under left multiplication by B. The subspace R=h J is stable under
right multiplication by C. We claim that L+R=D.

The two surjective linear maps from M/D to D given by left
multiplication by l and right multiplication by r each send O to a
dense open subset of D. Choose a common value d from these two open
sets and choose h₁,h₂ above O with l h₁=d=h₂ r. Then

    h₁=g₁ h s₁ + δ₁,       h₂=g₂ h s₂ + δ₂,

where g₁,g₂∈Bˣ, s₁,s₂∈Cˣ and δ₁,δ₂∈D. The tangent to O at the
class of h₁ gives M=B h₁+h₁ C+D. Indeed the stabilizer for the action
(g,s)·v=g v s⁻¹ is the invertible locus in the linear space of pairs
satisfying g v=v s, hence smooth in every characteristic. Apply l to
the tangent equality. This gives

    D=l B h₁+d C ⊆ L s₁+g₂ R ⊆ D.

For the first inclusion, l B g₁⊆I and l B δ₁=0. Also
d=g₂ h s₂ r, so d C⊆g₂ h J. Multiply the resulting equality by
g₂⁻¹ on the left and s₁⁻¹ on the right. The one-sided stabilities
of L and R give D=L+R, as claimed.

For a∈I and b∈J the radical units 1+a and 1+b induce the translation

    (1+a) h (1+b) = h + a h + h b.

The mixed term vanishes since D J=0. These translations fill h+D,
and transport by G fills every fibre over O. For the converse, the
equivariant surjective linear projection takes an open orbit to an
open set which is itself an orbit. This proves both assertions.

## Successive powers and indecomposability

On every off-diagonal Hⱼᵢ the left and right operations commute.
Equality of their first images implies equality of their p-th images
for every p≥1, by successively moving one factor to the other side.
Call the common image Dₚ,ⱼᵢ. It is exactly eⱼ(zᵖ)eᵢ. Indeed a product
bⱼᵥ zᵥᵖ cᵥᵢ with v≠j can be written zⱼᵖ b'ⱼᵥ cᵥᵢ. For v=j use
zⱼᵖ cⱼᵢ=c'ⱼᵢ zᵢᵖ. Both products are in Dₚ,ⱼᵢ. The other inclusion
follows from zⱼᵖ∈(zᵖ).

Let m≥1 be the largest nilpotency index of these off-diagonal
operations, using m=1 if they are all zero or there are no such spaces.
For m≥2 put p=m−1. On any fixed disjoint positive and negative projective
terms let M be the full space of differentials, let B,C be the
endomorphism algebras of the target and source terms, and take l,r to
be the amplified diagonal actions of zᵖ on those terms. The quotient
differential space over A/(zᵖ) is M/D with D=lM=Mr. Since 2p≥m, we
have lD=Dr=0. All quotient term units lift, so the open-orbit result
applies to the quotient algebra's own action. The surviving images of z
again agree on each off-diagonal space and their largest nilpotency
index is at most p. Iteration ends at A/(z). At m=1 the differential
spaces are unchanged and the quotient units lift, which proves the
same assertion in that case.

For a minimal complex on disjoint terms the quotient of M by
B h+h C is its degree-one self-Hom in the homotopy category. Thus
presilting is precisely the open-orbit condition. Every presilting
has disjoint signs, since a repeated projective on opposite terms
would give an identity component outside the tangent of a minimal
differential. A presilting orbit below therefore has all its lifts
in a single presilting orbit above. If a quotient presilting
decomposes, choose a blockwise lift and every lift decomposes.
Conversely every nonzero summand above retains its nonzero
minimal projective terms below. Applying the same argument to
direct sums gives the compatibility assertion. The correspondence of
bricks with two-term silting finiteness gives the minimality conclusion.

## Two three-dimensional coefficient spaces

Take a two-vertex triangular algebra. Its target and source corners are
k[x]/(x²) and k[y]/(y²), its reverse Hom is zero, and its forward Hom H
has basis a,b,c. Specifying the commuting left x and right y operations
specifies the algebra. In both examples put z=x+y.

First take x a=c and b y=c with all other products on the basis zero.
The two images are kc. The kernels are respectively span(b,c) and
span(a,c). The theorem identifies the full fan with that of A/(z),
the two-arrow Kronecker algebra. The two endpoint actions have
linearly independent coefficient functionals. In particular a central
diagonal radical element of this algebra has both endpoint coefficients
zero.

Now take x a=b and a y=c, with all other products on the basis zero.
Both kernels are span(b,c), while the two images are kb and kc.
The quotient A/(z) is the one-arrow algebra. On two source copies
and one target copy write the differential as three rows u,v,w,
the coefficients of a,b,c. When u,v are independent, source basis
changes normalize them to (1,0),(0,1). A source radical change adds
uT to w for an arbitrary two-by-two matrix T, so it clears w. This
gives one open orbit. Its complex is indecomposable. Any nontrivial
decomposition would have a source stalk summand since there is only
one target copy. That would make the stacked matrix with rows u,v
have a kernel. Its rank is invariant under term changes, which act on
these rows by invertible source bases, a common target scalar and
addition of a multiple of u to v. Over the one-arrow quotient every
differential on the same terms has a source stalk summand. Thus equality
of kernels alone can lose even an indecomposable presilting ray.
