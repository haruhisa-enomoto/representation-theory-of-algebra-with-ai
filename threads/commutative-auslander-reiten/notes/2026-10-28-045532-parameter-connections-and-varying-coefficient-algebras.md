# Parameter derivatives and a varying nonsplit coefficient algebra

Date: 2026-10-28T04:55:32+09:00
Agent: /root
Status: `proved/agent`, not independently audited or owner-checked. The
native diagnostic has only its stated rational specialization scope.
No ARC counterexample or novelty claim is made.

## 1. The coefficient input and its parameter class

Put F=Q(a), with a transcendental, and write the coefficient generators
as b,x,y,s to distinguish them from the fiber generators below. Thus

    B=F[b,x,y,s]/(b²,s²,xy,bx+2xs,by+ys,bx+y²,by−x²),

        [ b       −x      a y ],
    A = [−2y      b+3s      x ],        Ψ=(bx,0,0),
        [−12x/7    y      b+5s]

    C=coker A,          N=coker [A;Ψ].

Matrices act on columns. Use the grading with the first three
generators u₁,u₂,u₃ in degree zero and the fourth generator f in degree
−1. The [construction](2026-10-27-203124-positive-initial-betti-gap.md)
by /root/structural_route, using /root's augmented presentation, gives

    0 → Bf → N → C → 0,
    H_N(t)=t⁻¹+7+12t=t⁻¹(1+3t)(1+4t),
    Ext_B^i(N,B)=0 for every i>0.

These all-degree statements are over F; no rational specialization is
asserted to have them. The [endomorphism description](2026-10-27-203658-initial-gap-endomorphisms-and-actions.md)
by /root/canonical_engineering, with /root's first-Ext count, also
remains an input with its original provenance.

Replacing a by a+ε, where ε²=0, gives a flat graded deformation N_ε
over B⊗_F F[ε]/ε². Flatness also follows from the simultaneous
deformation argument in [the multiplicity note](2026-10-28-041702-positive-gap-multiplicities-and-full-end-actions.md).
Let η be its class in Ext_B¹(N,N). Then η≠0.

Here is a direct proof for this particular parameter direction. A
graded trivialization of N_ε would preserve its unique degree −1
line and hence its free submodule Bf. It would induce a trivialization
of C_ε. Write A=bI+xX+yY+sZ. An infinitesimal graded trivialization
of C_ε changes A by SA−AS: the identity b coefficient makes the
generator and relation changes agree. The derivative of A is yE₁₃.
Its x and s coefficients vanish, so S would commute with X and Z.
The distinct diagonal entries 0,3,5 of Z force S to be diagonal;
the three nonzero entries of the cyclic X then force S to be scalar.
It cannot satisfy [S,Y]=E₁₃. Thus the graded class is nonzero.
An ordinary splitting would give a graded splitting by taking its
degree-zero component, so η is nonzero in ordinary Ext as well.

## 2. A connection on the acting algebra forces nonrigidity

Let R be any unital associative F-algebra with a fixed map B→R.
Finite dimension, commutativity and B-flatness are not needed for
this statement. Suppose R has a Q-linear derivation ∇ satisfying

    ∇(λ)=dλ/da for λ∈F,
    ∇(b)=∇(x)=∇(y)=∇(s)=0.                         (1)

We call (1) a connection fixing the coefficient generators. For every
R-module M whose B-restriction is N^r, r≥1,

    Ext_R¹(M,M) → Ext_B¹(M,M)

has nonzero image. In particular M is not rigid over R.

To prove this, choose an F-basis of M identifying its B-action with
the direct sum of r copies of the displayed family N. Let ρ denote
the R-action and let ∂ differentiate matrix entries with respect to a.
Define

    d(r)=∂ρ(r)−ρ(∇r).                                (2)

Although the two summands are semilinear on scalars, their difference
is F-linear, and

    d(rq)=d(r)ρ(q)+ρ(r)d(q),       d(λ)=0.

Consequently the block matrices

    [ρ(r)  d(r)]
    [ 0    ρ(r)]

define an R-self-extension of M. On the coefficient generators its
class is the diagonal sum of r copies of η, since ∇ fixes those
generators. This class is nonzero: pull back to one copy of N and
project to that same copy. A different choice of basis adds an inner
cocycle and does not change the argument.

In particular this applies whenever B_Q→R_Q is a map of Q-algebras
and R=F⊗_Q R_Q, with the induced coefficient map. The connection is
entrywise differentiation on the F factor. Thus no action of any such
fixed algebra on N(a)^r can be rigid, regardless of its size, ring
relations, grading or multiplicity. An algebra B-isomorphic to one of
these fixed algebras has the transported connection and is excluded
as well. A general parameter-dependent algebra need not have (1).

The existing nonsplit 96-dimensional ring with only the A-direction
is defined over Q and is therefore excluded on every N(a)^r. This
extends beyond the tensor-algebra obstruction. It does not subsume
the latter for tensor factors whose algebra structure itself varies
with a, nor its quantitative fifteen-dimensional restriction bound.

There is a useful comparison with the earlier End construction.
For E_r=End_B(N^r), the evaluation action has zero restriction to
B in every positive Ext degree, by the split-evaluation theorem in
the multiplicity note. Hence E_r cannot have a connection satisfying
(1): applying (2) to its evaluation module would contradict that
zero restriction. The End operation therefore already produces an
algebra that records the module parameter in this precise relative
sense. Passing from it to a commutative acting algebra while retaining
the needed self-Ext control is a separate construction problem.

## 3. A relative parameter that cannot be removed

Consider instead the following commutative B-algebra:

    R(a)=B[u,v,w,z,t]/(
      u², v², wz, 2uw+vw, uz+vz,
      w²+2ut−vt−bw,
      z²+ut−vt−a bz,
      wt, zt, t²).
                                                               (3)

It is finite free of rank twelve over B. To obtain it, take the
A+aB combination of the two conormal directions in
[the negative deformation construction](2026-10-27-144759-negative-ring-deformations-and-unchanged-ext-tails.md)
and base change F[ε]/ε²→B by ε↦b. The conormal equations and their
flat first-order construction commute with field extension: their
Q-linear solution space supplies every F-linear combination as well.
This use does not extrapolate a finite rational sample.

Its fiber G has Hilbert series 1+5t+5t²+t³ and is the recorded
twelve-dimensional Gorenstein JS algebra. All nine generators in
(3) have degree one, so

    H_R(t)=(1+4t+3t²)(1+5t+5t²+t³)
          =1+9t+28t²+36t³+19t⁴+3t⁵.                  (4)

The fiber basis may be chosen as

    1,u,v,w,z,t,uv,uw,uz,ut,vt,uvt.

Its lifts are a B-basis. Since the fiber is Gorenstein, a lift of
its Frobenius functional gives Hom_B(R,B)≅R as R-modules: its
pairing determinant is a unit after reduction modulo m_B and hence
over B. Restrict an R-free resolution to B and apply this adjunction.
It gives, for every finite R-module M,

    Ext_R^i(M,R)≅Ext_B^i(M,B).                       (5)

Thus every compatible action of (3) on N^r still has all positive
regular-target Ext groups zero. The new obligation is self-Ext.

Unlike the fixed ring, R(a) has no connection satisfying (1). We
prove this directly, without a classification of algebra isomorphisms.
If such a connection existed, its homogeneous degree-zero component
would be another such connection. Reduce that component modulo m_B R.
Its values on the fiber generators give a degree-zero F-linear
derivation of the fixed fiber G, after subtracting coefficientwise
d/da.

Every degree-zero derivation of G has the form

    δu=αu,  δv=αv,  δw=e w,  δz=e z,
    δt=(2e−α)t.                                    (6)

For clarity, (6) follows using the independent degree-two monomials
uv,uw,uz,ut,vt. The equations δ(u²)=δ(v²)=0 first make δu and δv
scalar multiples of u and v. Differentiating w(2u+v) and z(u+v)
makes these scalars equal and leaves only possible additional
terms d(v−2u) in δw and j(v−u) in δz. The equation δ(wz)=0 kills
both. The equations for wt and zt make δt a scalar multiple of t.
Finally the two square relations make the weights of w and z equal
and the weight of t equal to 2e−α.

Lift (6) to R(a). The degree-one correction to each generator lies
in B₁. Differentiating u² and v² kills their corrections, because
u and v are distinct members of the B-basis. Differentiating wz
kills the corrections to w and z; differentiating wt then kills the
correction to t. The connection must therefore have exactly (6) on
the fiber generators. Applying it to the last two square relations
in (3) now gives

    e·bw=0,          (ae−1)·bz=0.

Both bw and bz are nonzero, again by B-freeness. The first equation
forces e=0 and the second is impossible. This proves the assertion.
In particular the relative parameter cannot be removed by a
B-algebra isomorphism to an algebra defined over Q; such an
isomorphism would transport the coefficientwise connection.

This differs from multiplying one fixed deformation direction, or
one fixed linear combination, by a nonzero scalar λ(a). Scaling all
five fiber generators by λ identifies that deformation with the
constant one: the original relations are quadratic and their
corrections are b times linear forms. Such a common scale still has
a connection and cannot remove the parameter self-extension.

## 4. A multiplicity constraint on this new family

Suppose M is an R(a)-module with M_B≅N^r and all positive self-Ext
zero. Then

    12 divides r.                                    (7)

Here (7) is a necessary condition, not an existence assertion. Pass
to an algebraic closure of F. Self-Ext vanishing is preserved, and
rigidity gives a grading by the Amiot–Oppermann result used in
[the tensor-action note](2026-10-28-043738-all-tensor-actions-on-positive-gap-powers.md).
Its graded decomposition argument applies to the B-restriction:
it is a sum of shifts of N. Consequently

    H_M(t)=H_N(t)P(t),        P(t)∈Z[t,t⁻¹],
    P has nonnegative coefficients,        P(1)=r.

The [graded Euler identity](2026-10-27-111719-graded-euler-bounds.md)
requires H_M(t)H_M(t⁻¹)/H_R(t⁻¹) to be a Laurent polynomial.
Using (4), this quotient is

    t³(1+3t)(1+4t)(t+4) P(t)P(t⁻¹)
    --------------------------------.
          (t+1)²(t²+4t+1)

None of the three displayed linear numerator factors cancels a
denominator factor. Thus P(−1)=0. The irreducible polynomial
t²+4t+1 is reciprocal, so its divisibility into P(t)P(t⁻¹) forces
it to divide P(t). Both factors are monic and coprime; hence

    (1+t)(1+4t+t²) divides P(t) in Z[t,t⁻¹].

Evaluating at one proves (7). In particular a hypothetical witness
in this coefficient class has dimension at least 240. This does not
bound the search from above, and it does not assert nonrigidity when
r is divisible by twelve.

## 5. Induction is still insufficient

Let D=F[ε]/ε². The same first-order conormal family supplies a
D-free lifted module U(a)=coker [[u,w],[z,v]] over its rank-twelve
D-algebra; U(a) has D-rank twelve. The associated induced module

    M=U(a)⊗_D N

over (3) restricts to N¹². It has the regular-target vanishing (5).
It is nevertheless nonrigid: keep U(a) fixed and tensor it with the
B-self-extension N_ε from Section 1. D-freeness makes this an exact
R-self-extension, whose B-restriction is twelve diagonal copies of
η and is nonzero. Here the infinitesimal deformation variable is
separate from the fixed D-coefficient ε used in the tensor product.

Thus the ring change leaves a genuine module-construction problem.
Failure of the ring connection is not proof that η is obstructed for
a particular action, much less proof of rigidity or all-degree
self-orthogonality.

## 6. Native finite diagnostic

At a=1 over Q, the standalone native program
`experiments/commutative-auslander-reiten/initial_gap_ring_connection.py`
constructs (3), verifies dimension 96 and the stated twelve-element
B-basis, and computes the degree-zero connection equations. There
are 45 unknown coefficients, one degree-one image for each of five
fiber generators, with the four coefficient generators fixed.

The homogeneous equation matrix has rank 44. Appending the target
obtained by changing only the coefficient of bz raises the rank to
45, so that connection equation is inconsistent. Appending the
target that scales both corrections together leaves rank 44. This
also checks the common-scaling control.

The [manifest](../../../results/commutative-auslander-reiten/initial-gap-ring-connection.md)
gives the exact commands, sparse matrix certificate, engine version
and local data hash. The replay passed after normalizing JSON tuple
representations in the verifier. The general conclusions above have
symbolic proofs; they do not follow by extrapolating this a=1 check.

## Canonical implications

Every fixed coefficient algebra defined over Q, including the previous
nonsplit 96-dimensional ring, is excluded on all powers of N(a).
More generally a connection fixing the coefficient generators is an
obstruction. The family (3) passes that necessary ring-level test,
retains automatic regular-target Ext vanishing on N^r, and requires
r divisible by twelve for any self-orthogonal action. Its natural
induced module is still nonrigid. A changed coupled action, or a
different coefficient module, remains necessary. The arbitrary
commutative Noetherian local ARC campaign is unresolved.
