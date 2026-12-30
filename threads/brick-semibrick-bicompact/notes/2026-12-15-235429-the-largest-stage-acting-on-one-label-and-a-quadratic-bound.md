# The largest stage acting on one label and a quadratic bound

Date: 2026-12-15T23:54:29+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model B with target F](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
at the strict cut (t,f) over algebraically closed k. Work with finite
left modules and write D for k-duality. All stage actions extend the
given B-action. Labels are relative simples at the cut.

## Statements

Every label P admits the action of a **largest finite stage** S(P)
in F. These largest stages are cofinal on either sign. For a
positive label P put S=S(P). Every positive label which is an
S-quotient of P has this same largest stage, including each of its
simple S-quotients. Use the induced cut on S, again written (t,f).
For T∈t and V∈f over S the map

    Hom_S(T,τ⁻V) → Homₖ(Hom_S(τ⁻V,P),Hom_S(T,P))                  (1)

is injective, by composition. In particular the common kernel of
all maps τ⁻V→P belongs to f. Also τP∈t, and τQ∈t for **every**
positive simple Q over S. Here both translations are over S.

There is a formulation in h=f[1]*t over S. Every natural transformation

    D Hom_h(−,Z) → Hom_h(Y,−)                                    (2)

is determined by its component at P, for arbitrary Y,Z in h. Its
images are projectively trivial maps, and the dual components have
injectively trivial images.

In S-coordinates write θ for the strict separator, C for the basic
Cartan matrix with projective classes as columns, and U_g for the
two-term presilting representative of an integral g near θ in
direction. For g/s→θ, s>0, one has

    dim ker(End U_g → Endₖ Hom(U_g,P)) = o(s²),
    0 < θᵀ C θ ≤ θ[P]²/2.                                       (3)

The endomorphism action is by precomposition and the first Hom on
the right is derived. For negative labels take the opposite assertion
with the dual label, or use its shift over S as the evaluation
object in (2) and (3). In particular these estimates require no
choice between stabilization and escape for the original interval
algebras.

## The maximum

For two stages acting on P take their sum A, again a stage. For P
positive, fix an ordinary epimorphism L→P from a sufficiently long
positive label L admitting an A-action. This exists by the label
tests of Claim 95. The map is linear over each stage by the source
test. Its kernel is thus stable under their sum. For P negative
use an embedding into a sufficiently long negative label and the
target test. This proves closure under sums. An infinite strictly
increasing sequence of stages exhausts F by the
[exhaustion argument](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md#loss-of-labels-and-exhaustion).
Such a sequence acting on P is impossible since the minimum simple
size escapes. This gives the maximum. All sufficiently long labels
admit each prescribed finite stage, proving cofinality.

A positive label X admits a stage A if and only if A⊗_B X≠0.
Indeed the unit is surjective by the stage signs. Take an
epimorphism L→X from a long positive label with A-action, and
let K be its ordinary kernel. The kernel of the unit on X is AK/K, by right exactness and
the unit isomorphism on L. This is an image of (A/B)⊗_B K,
hence in t. It cannot be a nonzero proper submodule of X.
An isomorphism of the unit gives the action and an action splits
the unit. This proves the criterion. In particular a positive label
which surjects onto a positive label with A-action itself admits A.
This proves the assertion on quotients of P. The same argument
works over S for all stages above it.

## A tensor need not map injectively

Fix any S and any nonzero tensor map

    α:T⊗ₖD V → F/S,      T∈t, V∈f.

The preimage A of its image is a proper enlargement, by the two
signs on the quotient. By the
[two connecting descriptions](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md#obtaining-a-tensor-at-any-stage),
α corresponds bijectively to η:T→τ⁻V. The identifications use the
regular and dual regular signs and the perpendicular tests on F.

For every positive S-label P we have

    P admits A    ⇔    bη=0 for every b:τ⁻V→P.                   (4)

To see this, pull A back as a bimodule along α to obtain
0→S→W→T⊗ₖD V→0 with a bimodule surjection W→A.
The boundary from T⊗ₖ Tor₁^S(D V,P) to P has image the sum of
the images of bη. Indeed the transpose computation of the
[boundary formula](2026-12-15-224646-removing-the-socle-at-one-positive-simple-by-a-tensor-extension.md#the-bimodule-extension)
applies to any T,V here. It uses the cocycle of the bimodule
extension, and a cycle of a projective resolution of D V tensored
with P represents b modulo projectives. Composites through
projectives vanish on T.

If P admits A, the unit P→W⊗_S P splits and is surjective, so
the boundary is zero. Conversely if this unit is invertible, take
an epimorphism L→P over S with L a long positive label carrying A.
The unit on L is invertible as well, with inverse the action
through A. The square of the two units shows that the kernel of
L→P is stable under all images of W in A. Hence P admits A.
This deals with any kernel of α without asserting surjectivity
on Tor after passage to the image or requiring an algebra structure
on W.

At S=S(P), (4) immediately gives (1). The common kernel assertion
uses its torsion radical as T. If τP has a nonzero f-quotient V,
the projection τP→V gives a nonzero η:P→τ⁻V by the other description
of the tensor. No composite P→τ⁻V→P can be invertible since τP
would then be a summand of V. Indeed tτP≠0 by the
[nonvanishing argument](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md#the-ordinary-torsion-class)
using integral generation by the tail over S. This contradicts
(1) since P is a brick. Now each positive S-simple Q with
fτQ≠0 would have a nonzero map to P by (1) applied to Q and its
translate quotient. It would be a nonzero torsion subobject of P,
hence Q=P, already excluded.

## The intrinsic test

Here are details on (2), working first at any stage S. Naturality
and the surjectivity of D Hom_h(−,Z) on epimorphisms give the
projectively trivial image assertion. Dualize for the other
assertion. By the [source formula](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md#maps-out-of-an-arbitrary-object)
all images factor uniquely through Y→H⁰Y. Dually the dual images
land in H⁻¹Z[1]⊆Z. Thus we may take Y=T∈t and Z=V[1] with V∈f.

Let J be the first two terms of a minimal injective coresolution
of V, placed in degrees −1,0. Then V[1]→J is a monomorphism in h
since the cokernel is a quotient of an injective. The inverse
Nakayama image of J is τ⁻V in degree zero since Hom(DS,V)=0.
Precompose (2) with the surjection

    Hom(τ⁻V,X) = D Hom(X,J) → D Hom(X,V[1])

at X∈h, using derived Hom. The result is a natural transformation
Hom(τ⁻V,−)→Hom(T,−) on h. On t it is given by precomposition
with a unique η:T→τ⁻V. Indeed evaluation on DS gives this formula
by commuting with its endomorphisms, and all t-objects embed as
ordinary modules in sums of DS.

The components on t determine the whole transformation after
precomposition. For X=U[1] with U∈f, any class in Ext¹(τ⁻V,U)
factors through I/U in t by choosing an embedding U→I into an
ordinary injective. For general X embed it in h into a sum of sufficiently
late upper cogenerators shifted by one. The
[cover assertion](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md#testing-the-ideal)
on the opposite side gives this embedding, and Hom_h(T,−)
preserves it. This proves determination. Now if (2) vanishes at
P at the largest stage S(P), (1) gives η=0, proving (2)'s test.
The assertions for the opposite heart use X↦(DX)[1].

## Asymptotic faithfulness at one label

Use weights in S-coordinates. For g and l sufficiently close to θ
in direction, U_g,U_l are projective resolutions of M_g,M_l with
Nakayama images N_g[1],N_l[1], respectively. The local coverage
and regular tests of Claim 95 apply over S. Choose g lower and
l upper, so M_g∈t and N_l∈f. Since M_l=τ⁻N_l, (1) gives

    Hom(U_g,U_l) → Homₖ(Hom(U_l,P),Hom(U_g,P))

injective. Here and below morphisms of projective complexes are
taken modulo homotopy. Write d(g,l) for the kernel dimension
for arbitrary such g,l.

We explain the passage to the diagonal since the two complexes
on it need not have these opposite properties. Use the orthant
of θ, all coordinates of which are nonzero by strictness. In a
two-term presentation of class g the projectives are specified
by the positive and negative parts of g. The open orbit assertion
for presiltings allows independent general differentials in the
two complexes, also for equal classes. Fix the first complex.
When changing l to l' in this orthant we may choose the second
differentials with identical blocks on the common projectives in
both degrees. Indeed block restriction from each affine matrix
space is surjective, so the simultaneous generic requirements are
nonempty open conditions on the space of matched matrices.

The dimension of the space of chain maps varies by at most
O(‖g‖ ‖l−l'‖). This follows by keeping the common variables and
equations of the chain map condition. The number discarded on each
side is bounded by this order, and on the common variables the
common equations agree. The same argument applies to the rank of
the homotopy boundary matrix. For the rank of the action at P,
put H_l=Hom(M_l,P), the kernel of the map on ordinary Hom from
the degree-zero term to the degree-minus-one term tested on P.
In the common degree-zero coordinate space H_l and H_l' contain
a common subspace of codimension O(‖l−l'‖) in each. Indeed first
set the extra coordinates to zero, then impose both lists of extra
equations. Restrict the action to this common subspace, at a cost
in rank of at most O(‖g‖ ‖l−l'‖). On the space of chain maps
supported in common variables satisfying both lists of equations
the restricted actions agree. This space has codimension of the
same order in each chain map space, by the same variable and
equation count. This proves the bound on the change in d.
Changing the first argument is proved by the same count, viewing
both targets of the action as subspaces of the sum of degree-zero
Hom coordinates, padding by zeros. On common chain maps the two
padded outputs agree.

Approximate sθ from strictly below and above in every coordinate
by integral weights of error O(1). They are lower and upper by
the numerical signs on the cut, and covered for large s. For
g/s→θ both changes in passing from that pair to (g,g) are o(s).
Thus d(g,g)=o(s²). This argument works directly for positive
labels of arbitrary S-length.

Finally write Γ=End U_g. Its radical acts by strictly triangular
matrices in a suitable basis on Hom(U_g,P), of dimension g[P]
by the strict quotient test. The semisimple quotient has dimension
o(s²) by the [small quotient estimate](2026-12-13-031517-small-quotients-of-the-endomorphism-algebras-near-a-strict-cut.md)
over S, since the kernel in that estimate is nilpotent. Hence

    gᵀ C g = dim Γ ≤ d(g,g) + g[P](g[P]−1)/2 + o(s²).

This proves (3), with strict positivity supplied by Claim 95.
Equivalently for negative labels one can dualize the complexes
by projective duality and use the degree-one Hom test on the
original label. The square bound in either sign is in the same
projective quadratic form.

## Canonical implications

This adds the largest-stage test and its estimate to Claim 104.
It controls the quadratic at a stage depending on the label.
These quadratics themselves tend to zero by Claim 101.
