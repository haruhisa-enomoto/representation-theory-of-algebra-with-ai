# Positive gradings obstructed by symmetric cross maps

Date: 2026-09-09T16:59:09+09:00
Agent: /root/fresh_arc_route; /root
Status: proved/agent
Provenance: /root/fresh_arc_route supplied the proof; /root/fresh_gsc_route independently audited the intrinsic grading obstruction and /root checked the synthesis.

## The proposed route and its boundary

For symmetric B and a self-orthogonal X, the generator-cogenerator
B direct_sum X has no positive self-Ext, and its endomorphism algebra
Gamma has infinite dominant dimension. A positive grading of Gamma
with semisimple degree zero would permit the classical graded
Generalized Nakayama theorem to conclude that Gamma is self-injective.
That would force X to be projective.

The missing positive grading cannot be obtained by merely retaining the
grading of B and shifting X. Below is an exact feasibility test, followed
by a stronger obstruction for symmetric LOCAL B: a hypothetical
nonprojective self-orthogonal X makes Gamma intrinsically incapable of
such a positive grading. This last conclusion concerns every positive
grading on Gamma, not just shifts of a previously chosen one. It is a
necessary restriction on a hypothetical counterexample, not a resolution
of Tachikawa II.

All module endomorphism gradings below retain every homogeneous map.
No radical filtration is identified with a grading.

## 1. Exact shift feasibility for a finite set of graded summands

Let M_1,...,M_r be pairwise nonisomorphic indecomposable graded modules
over a graded algebra, over an algebraically closed field. Suppose the
idempotents for these summands have degree zero in End(direct_sum M_i).
For every nonzero off-diagonal Hom space define

    delta_ij = min { d : Hom(M_i,M_j)_d is nonzero }.

Multiply all original degrees by a positive integer q, and shift M_i
upward by an integer c_i. A map M_i->M_j of old degree d then has degree

    q d + c_j - c_i.

Since distinct indecomposable summands give distinct primitive
idempotents in the basic endomorphism algebra, all off-diagonal maps
must have strictly positive degree if degree zero is semisimple.
Precisely the following inequalities are required:

    c_j - c_i >= 1 - q delta_ij.

They are feasible if and only if, for every directed cycle in the graph
of nonzero off-diagonal Hom spaces,

    q sum_cycle delta_ij >= length(cycle).

Necessity follows by summing the inequalities. Sufficiency is the
standard elementary difference-constraint argument: when all directed
cycle weights 1-q delta_ij are nonpositive, take the maximum weight
of paths from an added zero-weight source to define the c_i. Cycles
can be removed without decreasing path weight, so maxima are finite
and integral.

There is also a diagonal requirement, unaffected by the shifts:
each End(M_i) must have no negative degrees and its degree-zero part
must be the scalars. For an indecomposable finite module this is exactly
the requirement that no nonzero radical endomorphism has degree zero
or a negative degree. Subject to this diagonal requirement, the displayed
cycle conditions are necessary and sufficient for this shift-and-scale
construction to produce a positive grading with semisimple degree zero.

## 2. The symmetric cross-map cycle

Assume now that B is a connected positively graded symmetric algebra
whose homogeneous symmetrizing form has degree -ell. Let X be a graded
module supported in degrees a,...,b, with endpoints nonzero. Put w=b-a.
The full cross spaces are

    Hom_B(B,X) isomorphic to X,
    Hom_B(X,B) isomorphic to DX shifted upward by ell.

Thus their support intervals are respectively

    [a,b],  [ell-b,ell-a].

The second assertion is a graded version of the symmetric Frobenius
duality; it uses every map X->B, not only selected generators. After
scaling by q and shifting X by c, positivity of these cross spaces
requires

    q a+c >= 1,
    q(ell-b)-c >= 1.

Equivalently,

    q(ell-w) >= 2.

This is precisely the two-cycle condition of Section 1. In particular
such shifts can exist only if w<ell. For w<ell, these two inequalities
can be met after sufficiently large integral scaling; diagonal
endomorphisms may still obstruct the complete grading.

On the other hand, if X is self-orthogonal, the connected graded Euler
identity gives

    E_X(z) = H_X(z) H_X(z^-1) / H_B(z^-1),
    E_X(z) = z^ell E_X(z^-1),

where E_X is the Hilbert polynomial of the full graded endomorphism
space. The identity endomorphism has degree zero, so End(X)_ell is
nonzero. Every endomorphism degree lies between -w and w. Hence

    w >= ell.

This contradicts the two-cycle condition for every q and c. Even if
End(X) itself happens to be nonnegatively graded with scalar degree
zero, the two cross spaces obstruct the proposed positive grading.

For the minimum-width hypothetical module on B=T(A_(T^2)), the socle
degree is ell=3 and the regular Hilbert vector puts X in degrees 0,...,3.
Thus the two cross spaces both start in degree zero. Positivity would
require c>=1 and c<=-1, after any scaling. The impossibility already
occurs before choosing any basis of their homogeneous components.

## 3. Intrinsic obstruction for symmetric local B

Let B be a finite-dimensional symmetric local algebra over an
algebraically closed field, and let X be an indecomposable nonprojective
self-orthogonal left B-module. Then

    Gamma=End_B(B direct_sum X)

admits NO positive grading with semisimple degree-zero algebra.

Proof. Suppose such a grading existed. Gamma is basic with two
primitive idempotents, since B and X are nonisomorphic indecomposables
and their endomorphism residue fields are the ground field. Its radical
is Gamma_(>0), so its degree-zero part is k^2. Primitive idempotents
lifting the two simple blocks are conjugate to those in degree zero.
After an inner conjugation of the grading we may therefore put the
actual summand idempotents e_B,e_X in degree zero.

The corner e_B Gamma e_B=End_B(B)=Bop consequently inherits a connected
positive grading. Equivalently B inherits such a grading after passing
to the opposite. The corner e_X Gamma e_B=Hom_B(B,X) gives X its
compatible grading. Composition with this corner shows that the
grading on every other Hom block of Gamma is exactly the grading of
homogeneous module maps induced by B and X. No additional maps may
be omitted or assigned unrelated degrees.

Any connected positive grading on a symmetric local B has a homogeneous
symmetrizing form. Indeed its one-dimensional socle is graded; the
highest nonzero degree ell is its socle degree, since that component
is annihilated by the positive radical. Take an ungraded symmetrizing
form and retain only its homogeneous component in degree -ell. This
component is still a trace, because commutators respect the grading,
and is nonzero on the socle. It is nondegenerate: every nonzero left
ideal meets the unique simple socle, so its kernel contains no nonzero
left ideal. Thus the hypotheses of Section 2 apply to this newly
induced grading, even if it has no relation to any earlier grading.

Because Gamma_0=k^2, both cross blocks are strictly positive. Section 2
forces w<ell. Self-orthogonality forces w>=ell. This contradiction
proves the assertion.

This proof does not invoke Generalized Nakayama to establish the
non-gradability. Generalized Nakayama would give the same necessary
restriction by the proposed dominant-dimension route; the proof above
identifies the unsatisfiable homogeneous cross-map cycle directly.

## 4. A rigid test where the grading construction does work

The cross-map inequalities are not automatically contradictory for
rigid modules. Let B be the path algebra of the oriented two-cycle,
modulo all paths of length three, with arrows in degree one. It is
symmetric, with socle degree two. Let X=S_1, a simple module at one
vertex. Its first self-Ext vanishes because the quiver has no loop at
that vertex, so X is rigid.

Its width is zero. Shift X into degree one. Then both cross spaces
Hom(B,X) and Hom(X,B) have degree one, End(X)=k has degree zero,
and the original corner B has its positive path-length grading.
This gives End_B(B direct_sum X) a positive grading with semisimple
degree zero. All cross compositions are retained: the nonzero
B->X->B compositions lie in the degree-two socle, and X->B->X
compositions vanish.

This example is not self-orthogonal. The projectives have composition
series (S_1,S_2,S_1) and (S_2,S_1,S_2). Thus

    Omega^2 S_1 = S_2,
    Omega^3 S_1 = rad P_2,

whose top is S_1. Its map to S_1 cannot factor through P_2, since
Hom(P_2,S_1)=0, so Ext^3(S_1,S_1)=k. The example tests the actual
grading construction while respecting the distinction between rigidity
and vanishing in every positive degree.

## Canonical implications

For a hypothetical indecomposable nonprojective self-orthogonal module X
over a symmetric local algebra B over an algebraically closed field,
End_B(B direct_sum X) admits no positive grading with semisimple degree
zero. The proof checks the homogeneous cross maps directly. It supplies
a precise obstruction to the proposed graded Nakayama transfer, not a
resolution of Tachikawa II or a novelty claim. The separate infinite-strip
transfer is proved in the linked [tail note](2026-09-09-165909-mixed-self-extensions-and-infinite-replicated-tails.md).
