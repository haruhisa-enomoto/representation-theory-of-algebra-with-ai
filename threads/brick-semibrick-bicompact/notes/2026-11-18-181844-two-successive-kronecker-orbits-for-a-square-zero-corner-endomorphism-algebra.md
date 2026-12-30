# Two successive Kronecker orbits for a square-zero corner endomorphism algebra

Date: 2026-11-18T18:18:44+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional basic algebra over an algebraically closed
field, L a brick at a generating corner and R an indecomposable at a
cogenerating corner. Put F=End(R) and let V be the left F-module of row
maps between the two labels, acted on by postcomposition.

**Theorem.** If (rad F)²=0 and infinitely many pairwise nonisomorphic
A-bricks in this generating and cogenerating class restrict to powers
of L and R, then A admits an infinite semibrick of some fixed ordinary
dimension vector. The assertion holds for arbitrary V and in every
characteristic. Duality interchanges the two corners.

## The smaller root and the top tuple

Assume A is brick-discrete. Infinitely many bricks in the indicated
class give an unbounded sequence of formal brick matrices of sizes
(s,t) with open orbit, in Mat_{t,s}(V). The group is
GLₛ(k)×GLₜ(F). Passing to annihilators of the joint scalar column
on the larger-root side replaces V by V* over Fᵒᵖ and s by
(dim V)t−s. This reverses formal Hom and preserves the orbit
dimension equation. Rename the small-side coefficient W and
the sizes s,t. [The two orientations and the missing integer
ratios](2026-11-18-181124-the-top-of-a-corner-coefficient-and-its-minimal-projective-cover.md#choosing-the-smaller-root).

Write J=rad F, p=dim J, S=JW, T=W/S, l=dim S, g=dim T and
v=g+l. We use F for the acting algebra in either orientation.
For p≤1 it is Frobenius and the [Frobenius endomorphism
theorem](2026-11-18-180836-splitting-the-regular-module-from-a-large-corner-coefficient.md#frobenius-endomorphisms)
applies. Take p≥2. The action on W is faithful, since any
nonzero element killing all entries of a brick matrix yields a
target-only endomorphism. Thus J is a p-dimensional subspace
of Homₖ(T,S), and p≤gl. In particular l>0. The algebra k⊕J is
commutative, so if g=1 the faithful cyclic W must be free of
rank one. This is already covered by [the free coefficient
theorem](2026-11-18-180651-reflecting-arbitrary-free-corner-coefficients-and-their-duals.md).
We assume g≥2.

The orbit equation is

    s²+(p+1)t²−(g+l)st=1.                                          (1)

The ratios r=s/t lie strictly below and tend to the smaller
positive root ρ of r²−vr+p+1=0. A positive square discriminant
would bound all solutions, by factoring (2s−vt)²−(v²−4p−4)t²=4.
Projection to T gives a g-arrow Kronecker representation X with
sizes (s,t) and a dense orbit under GLₛ(k)×GLₜ(k). Indeed the
projection is linear and onto and sends the open full matrix
orbit to one top orbit. Hence s²+t²−gst≥1. The limiting
ρ cannot lie on the boundary r²+1−gr=0. Subtracting the
root equations would give lρ=p. For g≥3 the boundary roots
are irrational. For g=2 the boundary is 1 and p=l gives
the positive square discriminant l² in (1).

## Adjacent rigid Kronecker representations

Put u₀=0, u₁=1 and uₘ₊₂=g uₘ₊₁−uₘ. On the small-ratio side of
the g-Kronecker boundary a general top tuple of sizes (s,t) is
the sum of a copies of Pₘ and b copies of Pₘ₊₁, of respective
sizes (uₘ,uₘ₊₁) and (uₘ₊₁,uₘ₊₂). On the large-ratio side
use their transposed representations Iₘ,Iₘ₊₁ and the reversed
sizes. We spell out why this describes all the required orbits.

Start with P₀=(0,k) and P₁=(k,kᵍ) whose arrows include the g
coordinates separately. For an injective joint column kˣ→(kʸ)ᵍ,
take its cokernel and the g maps to it from kʸ. This changes the
sizes to (y,gy−x). Its inverse on surjective joint rows takes
their kernel and the g projections; the kernel and cokernel
diagrams preserve all morphisms. The operation sends P₀ to P₁
and constructs all Pₘ, which have only scalar endomorphisms.
A common scalar column kernel in a resulting mixed brick would
give a nonscalar endomorphism, so the construction continues.
Between adjacent terms Hom has dimension g from Pₘ to Pₘ₊₁ and
zero in reverse, as for P₀,P₁. The sum with multiplicities a,b
has endomorphism dimension a²+b²+gab, equal to the value of
s²+t²−gst by invariance under the size change. Therefore its orbit
is open. Transposition reverses the Hom orientation for the I's.

Consecutive size vectors have determinant of absolute value one.
Their slopes uₘ/uₘ₊₁ increase from zero to the smaller g-Kronecker
boundary, by the recurrence; their reciprocals cover the other
exterior region. Thus the appropriate pair spans each given
integral exterior size with nonnegative integer a,b. Since ρ
misses the boundary, we can fix m along a subsequence. A pure
multiple of either fixed size cannot be unbounded in (1), so
we may take a,b>0.

## The second orbit after radical translations

Split W=T⊕S as vector spaces. With the top tuple fixed, the
bottom blocks of a matrix vary freely in S⊗kᵗ⊗(kˢ)*.
The radical part of the target group adds hX to them for any
h∈Matₜ(J). On each output row this uses the map

    J⊗(kᵗ)* → S⊗(kˢ)*,         j⊗λ ↦ (j⊗λ)X.

The map is injective at a brick, since a kernel gives a nonzero
target-only endomorphism killing that matrix. Denote its cokernel
by Γ(X)*. Cokernels here are contravariant in X, by the ordinary
Kronecker morphism equations, so Γ is additive and covariant.
The space of bottom matrices modulo translations is
Homₖ(Γ(X),kᵗ). The remaining group Aut(X) acts on the two terms
by Γ and by evaluation at the sink, respectively. The original
open orbit meets the fibre over the chosen top tuple in a
nonempty open orbit of its stabilizer. Its projection to the
translation quotient gives a dense orbit of Aut(X).

Put A₀=uₘ, B₀=uₘ₊₁ and D₀=uₘ₊₂, so B₀²−A₀D₀=1 and
A₀+D₀=gB₀. Let k₀,k₁ be the dimensions of Γ on the first and
second fixed indecomposables. They are nonnegative and equal to l
times the source dimension minus p times the sink dimension, since
the row map is injective on each summand. In these coordinates (1)
becomes

    1 = a²+b²+gab − t(k₀a+k₁b).                                   (2)

On the P side, all off-diagonal morphisms go from the first
type to the second. In both Γ(X) and the sink kᵗ they act in
this same direction. The opposite block of a bottom matrix,
from Γ of the second type to the sink of the first, therefore
transforms using only GLₐ(k) and GLᵦ(k). Its entries form
B₀k₁ arrows from the b-space to the a-space. Projection onto
this full block is onto and equivariant, so that ordinary
Kronecker matrix space must have a dense orbit. In particular
a²+b²−B₀k₁ab≥1. On the I side the off-diagonal direction
reverses. The opposite block now has B₀k₀ arrows from a to b
and requires a²+b²−B₀k₀ab≥1.

## The two exterior regions

On the P side,

    t=B₀a+D₀b,       k₀=lA₀−pB₀,        k₁=lB₀−pD₀.

Here m=0 is impossible because k₀=−p. For m≥1 one has B₀≥g
and D₀≥g. From A₀k₁−B₀k₀=p it follows that k₁>0. If k₀≥1,
the coefficients of a² and b² in (2) are nonpositive and the
mixed coefficient g−B₀k₁−D₀k₀ is strictly negative. Hence k₀=0.
Put h=k₁≥1. Then p=A₀h and l=B₀h. Equation (2) reads

    1=a²+(g−B₀h)ab+(1−D₀h)b².

Both a,b grow with positive finite limiting ratio x=a/b, since
the coefficients of their squares are nonzero with opposite
signs. Put Q(x)=x²+(g−B₀h)x+1−D₀h. Its positive root is this
limit. The second dense-orbit inequality gives x²+1−B₀hx≥0,
hence x≤D₀h/g using Q(x)=0. But

    Q(D₀h/g)=1−h²A₀D₀/g².

This is strictly negative when h²A₀D₀>g² and then the positive
root exceeds D₀h/g. For m≥2, B₀≥g²−1 and A₀D₀=B₀²−1>g².
For m=1 one has A₀D₀=g²−1, which again gives strict negativity
unless h=1. That case has p=A₀h=1 and was excluded.

On the I side,

    t=A₀a+B₀b,       k₀=lB₀−pA₀,        k₁=lD₀−pB₀.

First consider m=0. Then g≤s/t<ρ and evaluating the smaller-root
polynomial at g gives p+1−lg>0. Together with p≤lg this forces
p=lg, so J is all of Hom(T,S). A brick column kˢ→Wᵗ is injective;
let its image be U. The radical matrices give all maps Tᵗ→Sᵗ.
If U does not project onto Tᵗ, some nonzero radical map kills U.
If U meets Sᵗ nontrivially, some nonzero radical map takes values
in that intersection and preserves U. Either contradicts brickness.
Thus U is a graph over Tᵗ, and a radical translation makes it the
split graph, whose endomorphisms include Matₜ(k). This bounds t
by one and excludes this subsequence.

For m≥1 the identity D₀k₀−B₀k₁=p implies k₀>0. As before both
k's positive would make (2) impossible, using B₀≥g. Thus k₁=0,
h=k₀≥1, p=D₀h and l=B₀h. This time

    1=b²+(g−B₀h)ab+(1−A₀h)a².

If A₀h>1 take the limiting positive ratio x=b/a. The identical
comparison with x=A₀h/g gives 1−h²A₀D₀/g² again. For m≥2
this is negative, and for m=1 with A₀h>1 one has h≥2 so it is
negative there also. This contradicts the second dense orbit.

## The graph at the double root

The only remaining possibility is m=1 and h=1 on the I side.
It has l=g, p=g²−1, v=2g and ρ=g. The faithful radical action
is a hyperplane in Hom(T,S). At (s,t)=(g,1) take the graphs of
two maps T→S in different cosets of J. They have zero Hom in
both directions: a nonzero scalar part carrying one graph into
the other would identify their cosets, and a purely radical part
must kill T and hence be zero. For matrix systems, the map on
kˢ is determined by the injective joint column. Taking diagonal
sums preserves the vanishing at every multiple.

If annihilators were used in passing to W, take them back to
the original V. They preserve orthogonality and change the ratio
g to v−g=g. The closed rational interval of originally admissible
ratios contains g as a limit of admissible sizes, so some multiple
of (g,1) is admissible. There the zero-Hom and admissible-pair
opens intersect, also on the dense open of constant ordinary
vertex ranks. The resulting pair belongs to one component of
an ordinary module variety and gives an infinite fixed-vector
semibrick. [Admissible ratios and the transfer to A](2026-11-18-180651-reflecting-arbitrary-free-corner-coefficients-and-their-duals.md#returning-to-admissible-modules)
and [Mousavand–Paquette, equivalences following Corollary D](https://arxiv.org/abs/2407.20877v2).
Thus no unbounded input of the stated kind can occur in a
brick-discrete algebra.
