# A length-five framing family and the multiplicity obstruction

Date: 2026-10-17T10:07:47+09:00
Agent: OpenAI coding assistant
Status: proved/agent with the exact computational input specified below;
not independently audited or owner-checked

## Purpose and scope

The length-four argument in [Claim 137](../CLAIMS.md#137-uniserial-local-framings-admit-hom-faithful-polynomial-restriction)
forces a mixed brick's source to have no excess over the old top in its
remaining mixed Jordan type. This note tests that mechanism rather than
assuming it works for longer inputs.

We obtain a thirteen-dimensional family with uniserial input of length five:
two special fibres have explicit infinite stable semibricks, while one
rational fibre is brick-finite by a complete finite fan-cover certificate.
That finite fibre has a brick with nonzero excess source space. Thus the
naive excess-elimination conclusion fails even under finite-size uniqueness.
Neither special fibre is a counterexample to any authorized conjecture.
No full target is resolved.

## 1. The family and conventions

Let k be algebraically closed, of arbitrary characteristic. On M=k^5 put

    T=E12+E23+E34+E45,        Z_b=E24+b E13,
    R_b=k[I,T,Z_b],          Lambda_b=[[k,0],[M,R_b]].

Use finite left modules. The generator of the uniserial module M is e5.
The algebra R_b has basis

    I,T,T^2,T^3,T^4,Z_b,TZ_b

and presentation

    T^5=0,  Z_b^2=0,  T^2 Z_b=0,
    Z_b T=T^3+(b-1)T Z_b.                                 (1)

Indeed (1) reduces every word to the seven listed terms, whose natural
matrices are independent over every field and for every b. Moreover
R_b Z_b has basis Z_b,TZ_b, so M=R_b/R_b Z_b. Thus dim Lambda_b=13.
The seven matrix basis elements, the five T powers applied to e5, and the
new idempotent give a fixed basis with polynomial structure constants in b.
The primitive idempotents and radical blocks stay fixed.

A source-generated module is specified by an old R_b-module N and a source
subspace W in N, with k[T]W=N and Z_b W=0. The source map is the inclusion
of W. Hom-faithful polynomial restriction from Claim 137 applies.
In the following models use a Jordan basis v,Tv,... rather than the e_i
basis when displaying old module actions.

## 2. The fibre b=0 has an infinite stable semibrick

Take N=C_5=k[T]/(T^5), with cyclic generator v and the natural R_0-action.
For lambda in k set

    W_lambda=span(v, T^2v+lambda T^3v).

The old endomorphism ring is

    End_(R_0)(N)=k I + k T^2 + k T^3 + k T^4.

To see this, an endomorphism commuting with T is polynomial in T;
commutation with Z_0 kills its T coefficient, and T^2,T^3,T^4 commute
with Z_0. In particular Z_0 W_lambda=0.

For a morphism from the lambda model to the mu model, its value on v
forces the old endomorphism to have the form

    h=a I+c(T^2+mu T^3).

Applying it to the other source vector gives

    a(T^2+lambda T^3)v+cT^4v.

Membership in W_mu forces c=0 and (lambda-mu)a=0. Hence each model is
a brick and distinct parameters are Hom-orthogonal in both directions.
They have dimension vector (2,5), in source/old order.

They are all stable for weight (5,-2). A source line containing a vector
with nonzero v coefficient generates at least five old dimensions; the
remaining source line generates three. Either gives strict negative weight
for the corresponding proper submodule. A submodule with source zero has
negative weight, and the full source generates all of N. This proves
stability over every algebraically closed field.

## 3. The fibre b=1 has a different infinite stable semibrick

Let N=C_5 v direct-sum k z, with Tz=0. Define the additional old action by

    Zv=0,   ZTv=T^3v,   ZT^2v=T^4v,
    ZT^3v=ZT^4v=0,      Zz=-T^3v.

It satisfies (1) at b=1. For lambda in k put

    w_lambda=z+Tv+lambda T^3v,
    W_lambda=span(v,w_lambda).

Then Z W_lambda=0, and the source generates N. For a T-linear map carrying
W_lambda into W_mu, write

    h(v)=a v+c w_mu,       h(z)=d T^4v+e z.

The formula for h(z) follows from Tz=0. Comparing h(w_lambda) with W_mu
first forces c=0 through its T^2v coefficient, then e=a, d=0, and
(lambda-mu)a=0. Thus these are pairwise Hom-orthogonal bricks of dimension
(2,6). This Hom calculation already holds after forgetting Z, so gives
the required upper bound on ordinary Lambda-Hom spaces directly.

The common stability weight is (3,-1). Every nonzero source line generates
at least four old dimensions: w_lambda has T-length four, and a vector
with nonzero v coefficient has T-length five. The full source generates
all six old dimensions. The same submodule argument proves strict stability
in all characteristics.

## 4. A complete finite cover at b=2 in characteristic zero

The closed certificate is
[`verify_local5_framing_fan.py`](../../../experiments/brick-semibrick-bicompact/verify_local5_framing_fan.py).
Its [computation manifest](../../../results/brick-semibrick-bicompact/local5-framing-fan.md)
records the regeneration command and exact scope. It uses QPA over Q for
Lambda_2^op, encoding the left-module problem as right row-action modules.
Its fourteen cyclic g-vectors are

    (1,0), (0,1), (-1,0), (0,-1),
    (1,-1), (3,-2), (2,-1), (7,-3), (5,-2), (8,-3),
    (3,-1), (7,-2), (4,-1), (5,-1).

Every consecutive determinant is one. The nonstalk slopes increase from
the negative old axis to the positive source axis, so the consecutive
cones cover the whole plane exactly once. The fixed integer path matrices
are specified by a deterministic seed with no search or retry; the output
also lists all coefficients explicitly. QPA verifies all fourteen self
shifted-Hom vanishings and all twenty-eight directed adjacent vanishings.

Here is why that finite computation proves finiteness, rather than merely
sampling integral points. For every adjacent pair, the direct sum is a
two-term presilting complex. The two g-vectors are independent, so its
basic support has at least two indecomposable summands. There can be at
most two over a two-simple algebra. Its basic support is consequently a
two-term silting complex, and the cone spanned by the two displayed vectors
is contained in that silting cone. This remains valid even without assuming
that each displayed complex is itself indecomposable.

Thus finitely many actual silting cones cover the entire real plane. Any
other maximal fan cone would have an interior point in the interior of
one of this finite collection, contrary to the fan intersection property.
The fan therefore has finitely many maximal cones. The standard two-term
silting/tau-tilting/brick-finiteness equivalence proves brick-finiteness.
The Hom spaces commute with field extension, so the conclusion holds over
an algebraically closed characteristic-zero field, not just over Q.
No assertion about all parameters follows from the sampled calculations.

There is, however, a separate generic consequence. By the recorded
[openness theorem](../../brick-conjectures/CLAIMS.md#6-brick-finiteness-in-families-and-uniform-bounds),
the brick-finite locus of this fixed-basis family in characteristic zero
contains a nonempty open subset of the b-line, including b=2. Thus only
finitely many parameters can remain outside that open subset. We have not
computed that exceptional set or proved that it consists only of 0 and 1.
This invocation retains the openness theorem's proved/agent provenance.

## 5. Excess source space really occurs under uniqueness

For b not in {0,1}, put q=(b-1)/b, so q is neither zero nor one. On
N=C_5 v direct-sum C_2 z define

    Zv=0,   ZTv=T^3v,   ZT^2v=bT^4v,
    ZT^3v=ZT^4v=0,
    Zz=-T^3v,          ZTz=-(b-1)T^4v.

These satisfy (1). Let

    w=z+Tv,       ell=Tz+qT^2v,       W=span(v,w,ell).

Then ZW=0 and k[T]W=N. To calculate endomorphisms after polynomial
restriction, write

    h(v)=alpha v+beta w+gamma ell,
    h(z)=pT^3v+rT^4v+s z+tTz.

Comparing h(w) with W gives

    s=alpha, beta=q zeta, t+beta=zeta, p=-gamma q, r=0

for a scalar zeta. Comparing h(ell) with W gives

    q beta=0,              p+q^2 gamma=0.

Since q!=0,1, these force beta=gamma=zeta=t=p=r=0. Thus h is scalar.
The model is a brick of dimension (3,7).

But L=W intersect TN is k ell, so dim W=3 exceeds dim N/TN=2, and
T^2 ell=qT^4v is nonzero. At b=2 in characteristic zero, Section 4 proves
that the ambient algebra is brick-finite and hence satisfies finite-size
uniqueness. Therefore neither uniqueness nor the existence of an
annihilating local operator forces L=0 in longer inputs. The step T^2L=0
used in the length-four argument genuinely breaks.

## 6. The Euler discriminator does not settle this family

For every b, the left socle of R_b is span(T^4,TZ), of dimension two.
Indeed ker of left multiplication by T on the displayed basis has that
span, and its image on M lies in the simple socle, which all of rad R_b
annihilates. The [local injection-cone test](2026-10-17-094532-socle-injection-cone-for-local-framings.md)
therefore has (l,r,s)=(5,7,2), with Euler polynomial

    u^2-5uv+7v^2=(u-5v/2)^2+3v^2/4.

It is positive on every nonzero real pair, independently of b. Nevertheless
Sections 2 and 3 give infinite stable semibricks. Positivity only controls
projective-kernel presentations; it does not give the missing control of
all ordinary bricks.

## Canonical implications

The naive extension of the length-four excess-elimination step is now
excluded even under U, and positivity of the local Euler test cannot replace
it. The candidate family is brick-finite generically in characteristic zero;
its two explicit infinite fibres satisfy the expected stable-BT implication.
This closes the proposed generic counterexample lead without selecting a
new target. Keep the remaining exceptional parameters unclassified, not
labelled finite from samples. The primary investigation returns to the
orthogonality-preserving replacement and general extension-control gaps.
