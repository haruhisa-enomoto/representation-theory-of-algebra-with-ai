# Seven coefficient quotients and a rational ARC algebra of dimension 568

Date: 2026-12-05T13:56:33+09:00
Agent: single-factor sprint agent (all-degree correction and coefficient filtration)
Status: proved/agent. Independent audit and owner check are outstanding.

Seven successive quotients of the [808-dimensional two-block algebra](2026-12-05-132930-two-inflated-projective-generators-and-an-808-dimensional-arc-algebra.md) yield a split basic 568-dimensional algebra over ℚ with eight simple modules. A sufficiently high syzygy of the marked cone is nonprojective and has zero positive Ext to itself and the regular module. Use the split rational
49-dimensional algebra B=A⊗A, marked simple S=s⊗s, E=B⊗D,
D=ℚ[z]/z², and mark X=S⊗k. Here A has scalar source p and quantum
exterior corner R=eAe, yx=2xy. The inclusion of R-modules is j.
The crossing is W and its distinguished subbimodule is L⊗Endₖ(D),
where L=Hom_T(Gq,T) and T=B/Bp. The latter p is pp. What follows uses
successive quotients of W. Their common quotient map takes the original
bounded cone to a bounded cone with the same two marked diagonal components.

## The criterion for a quotient

For a B-bimodule U write

 F_U = Cone(RHom_B(S,U)⊗ᴸ_B S → RHom_B(S,U⊗ᴸ_B S)).

Suppose U is one of the successive subquotients of L through which we
divide, that RHom_B(S,U) and U⊗ᴸ_B S are bounded, and that HⁿF_U=0
for n>0. Then reduction modulo U⊗Endₖ(D) preserves the ARC construction.

Indeed, on the compact upper inflated and lower induced projectives
write i,j for induction and inclusion over the triangular algebra, with
jX→iX its marked map. The ordinary diagonal adjunctions and resolutions
show that singular Hom(iX,iX) and Hom(jX,jX) are the original H and that
singular Hom(iX,jX) vanishes. For the one remaining Hom, truncate a
bounded-above E-projective resolution P of X by perfect heads P_{{head},m}
and use the quotient tails as targets. The crossed singular Hom from jX
to iX is the direct limit of RHom_E(X,W⊗P_{{tail},m}). The correction
on quotienting W by U⊗Endₖ(D) is precisely F_U. For a finite projective
head, tensor-Hom evaluation identifies its contribution with
RHom_E(X,U⊗End(D))⊗_E P_{{head},m}. Passing to the direct limit gives
the derived tensor with X. The full untruncated term contributes
RHom_E(X,(U⊗End(D))⊗ᴸ_E X). End(D) is the outer free rank-one
D-bimodule via the Frobenius pairing, and its two D-evaluation terms
identify with one scalar under the evaluation map. This gives F_U over B.
The group comparison is consequently onto at zero and isomorphic in each
positive degree. The original two-branch commutator remains onto at zero
and invertible at every positive degree. Projection to the first diagonal
still detects X, so the new cone remains nonperfect.

Induction along the triangular quotient takes both columns and their map
to the indicated columns and map. Their evaluations are bounded since
U⊗ᴸ_B S is bounded. For regular-target vanishing one applies ordinary
adjunction to the quotient regular module. Its kernel inside the old
regular module is supported at the target diagonal with left coefficient
a sum of copies of U⊗D. Derived Hom from the marked cone to that kernel
is a shift of RHom_E(X,U⊗D), which is bounded by the imposed condition.
The old upper bound and this boundedness give eventual regular Ext
vanishing on the new cone. A high projective syzygy is an ordinary ARC
witness by the usual stable-syzygy comparison.

## A filtration

In the projective column bases of the [coefficient certificate](../../../results/auslander-reiten-counterexample/arc-520.md) write g₀,g₁ for the first and second ee
projective generator in the ep row, and h for its ep projective generator.
Put V=(x−y)R. The action of e⊗m sends g₀ to 2x₂+y₂ in the ee row and
annihilates g₁ and h. The first left variable x acts diagonally on g₀,
g₁,h by x₁,2x₁,4x₁. The first left y acts diagonally by y₁,−y₁,y₁
and has two off-diagonal entries: from g₁ into g₀ by x₂−y₂, and from
h into g₁ by −m₂. The displayed entries follow by evaluating the
multiplication table on the three right projective generators. Terms
ending in the right pp column already vanish.

Divide in order by these six subquotients of L. In the table the indicated
first and second factors refer to the right first and second coordinates.
The symbol M in a right p column as a coefficient span denotes span(m,xm);
R in a right e column is the regular four-dimensional coefficient space.

| right column | left generator | coefficient subspace | dimension |
| --- | --- | --- | ---: |
| pe | g₀ | M⊗V | 4 |
| pe | g₁ | M⊗R | 8 |
| ep | g₁ | R⊗M | 8 |
| ep | h | R⊗k | 4 |
| ee | g₀ | R⊗V | 8 |
| ee | g₁ | R⊗R | 16 |

All pieces have left endpoint ep. The subquotient closure is immediate
from the preceding entries and the equality (2x+y)(x−y)=0. In the right
ep column the mixing of g₁ vanishes because (x−y)m=0. The outgoing maps
from the last two ee slices have already been cut in the pe/ep columns;
for g₀ its right ep image vanishes by V m=0. Right loop actions preserve
the indicated subspaces since V is a right ideal.

For either of the first two pieces the bimodule is an external left
module tensored over ℚ with an external right module, so F_U is zero.
The first left module is jM₁⊗s or jM_{−1/2}⊗s; the right modules
respectively are pA⊗V and pA⊗R, with right R inflated to A. The quantum
line resolution shows eventual Ext for the left member and eventual Tor
for the right member. In particular the pencil on either V or M_b
has rank one at all but one slope.

For the other four pieces use the following one-factor evaluations.
The twist R_a of the regular R-bimodule has left action making ordinary
M become M_a after tensor and both actions factor through A→R.
Then F_{R_a} is the complete stable Hom complex from M to M_a over R.
Indeed RHom_A(s,R_a) is Hom_R(M,R_a)[−1], while R⊗ᴸ_A s=M[1].
The evaluation is exactly the map from bounded-support to ordinary Hom
in the complete resolution of M. For the three twists here, a=1,
−1/2,1/4, and M_a≅M[r] for r=0,1,2 respectively. Its stable degrees
are therefore −r and 1−r. The other factor is always an external
bimodule with left s. If its right module is pA, its evaluation is the
identity of k. If its right module is a right R-module V' inflated
through A→R, its evaluation is the identity of (V'⊗ᴸ_R M)[1].
When this second evaluation is an identity, the two-factor F_U is the
first correction tensored with its value, by ordinary Künneth.

The positive singular corrections for rows three and four vanish since
their respective twist shifts are 1 and 2 and the second factor has
value in degree zero. Row five has twist shift zero and its other
factor (V⊗ᴸ_R M)[1] is concentrated in degrees ≤−1. Row six has twist
shift one and other factor M[1]. These prove all required positive
vanishings. Regular-target and Tor boundedness follow from the same
one-factor descriptions.

The deleted subbimodule of L has dimension 48. Its tensor with End(D)
has dimension 192, leaving the two-block algebra of dimension
808−192=616. This construction does not use the earlier 48-dimensional
left-row quotient as a subalgebra; the direction of the successive
triangular quotients is essential for surjectivity of the comparison at
degree zero.

## A seventh quotient lowers the dimension to 568

Work after the first six quotients. In the right ep-column let V₇ contain
the whole ee-row R⊗span(m,xm), which has dimension eight, and the g₀
slice R⊗k m in the ep-row, which has dimension four. These spaces form
a bimodule. Right multiplication stays in the ep-column since pp is zero,
and the right first R-variable acts regularly. Left e⊗m sends
g₀(1⊗m) to (2x+y)m=3xm in the ee row. At that row the second left
variables x,y act by 4x,y on span(m,xm) and the first variables act
regularly. All other incident maps are zero.

Consequently V₇=R⊗(Z⊗pA), as an external product over the two copies
of A. The first R has its two actions inflated by A→R. The left
A-module Z has one-dimensional p-space, e-space M_{1/4}, and arrow
m from its p-space into the socle of M_{1/4}. On applying Hom_A(−,Z)
to the projective-cover triangle for s, the resulting evaluation
from its p-space to Hom_R(M,M_{1/4}) is the isomorphism onto the socle
map. Ext_R^{n}(M,M_{1/4})=0 for n>0 since M_{1/4}=M[2] in the stable
module category and the positive stable self-Hom of M occurs only in
degree one. Thus RHom_A(s,Z)=0. The bounded derived tensor of V₇
with S is jM[1]⊗Z. Both terms defining F_{V₇} vanish by the same
RHom_A(s,Z) factor. This also proves regular-target boundedness for
the seventh quotient. The surviving coefficient has dimension 44,
giving 808−4·60=568.

The [coefficient verifier](../../../experiments/auslander-reiten-counterexample/verify_arc_568.py) reconstructs all seven pieces, including the last three action identities, from the rational matrices for the relative resolution.
