# Irrational refinements and the local-stabilizer gap

Date: 2026-10-17T10:46:40+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

## The question tested

Could a positive rank-two presentation form, bounded exchange coefficients,
and coverage of every integral g-vector force finitely many rays, or force
an uncovered rational ray at an infinite end?

Not from those numerical and combinatorial conditions alone. The explicit
refinement below satisfies them and misses only an irrational ray. It is
NOT the two-term silting fan of the displayed algebra. The exact failure
is indecomposability: the new rays are classes of decomposable presilting
complexes, whose endomorphism rings are not local.

This is a test of a proposed proof step, not a counterexample to Demonet or
another authorized target. The algebra used to expose the distinction is
brick-finite, and already belongs to the length-two case of Claim 137.

## 1. A unimodular irrational refinement

Let F_0=0,F_1=1,F_(m+1)=F_m+F_(m-1), and put

    U_m=(F_(2m+1),-F_(2m))       (m>=0),
    L_m=(F_(2m+2),-F_(2m+1))     (m>=0).

Thus U_0=(1,0), U_1=(2,-1), U_2=(5,-3), while L_0=(1,-1),
L_1=(3,-2), L_2=(8,-5). Take the coordinate rays and the following cones:

- the three coordinate quadrants outside the positive-first/negative-second
  quadrant;
- the cone from (0,-1) to L_0, then all cones from L_m to L_(m+1);
- all cones from U_(m+1) to U_m.

Include all their faces. Consecutive displayed generators have determinant
one, by the Fibonacci determinant identity. Their slopes approach the same
ray

    rho=R_(>0) (phi,-1),       phi=(1+sqrt(5))/2,

from opposite sides. Consequently these cones form an infinite rational
unimodular fan with support R^2 minus rho. In particular EVERY integral
vector lies in its support; this is stronger than fan density or bounded
sampling. The irrational number here belongs to real g-vector geometry,
not to the coefficient field of a module.

On both infinite tails, successive generators satisfy

    V_(m+1)=3 V_m-V_(m-1).

At the remaining coordinate vertices the analogous coefficients are 0,1,
or 2. All exchange coefficients in this numerical sense are therefore
bounded by three. A bound on such coefficients does not by itself force a
rational accumulation direction.

## 2. The positive presentation form is compatible with the refinement

Use the local framing

    R=k[t]/(t^2),       M=R,       Lambda=[[k,0],[R,R]],
    P=(k,R,id),         Q=(0,R,0),

over an algebraically closed field of arbitrary characteristic, with left
modules. Its projective Euler matrix in the order P,Q is

    C=[[1,0],[2,2]],

and its mixed-sector presentation form is

    q(u,-v)=u^2-2uv+2v^2=(u-v)^2+v^2.

It is positive definite. Thus the presentation-space obstruction cannot
exclude any of the displayed integral vectors. This does not show that
they are rays of the actual g-fan: an integral vector in a silting cone can
be the class of a decomposable object.

The missing distinction is visible without a large computation.

## 3. The actual central cone consists of two indecomposable summands

Put complexes in degrees -1,0 and consider

    X: Q -> P^2,        differential (1,t)^transpose,
    S: Q -> P,          differential 1.

They have g-vectors (2,-1) and (1,-1). A chain endomorphism of X has
scalar matrix on P^2 of the form

    [[a,b],[0,a]],

and acts on Q by a+bt. Thus End_K(X)=k[t]/(t^2), while End_K(S)=k.
There are no degree-zero homotopies, since Hom(P,Q)=0. In particular X
and S are indecomposable and nonisomorphic.

Their direct sum has differential

    D=[[1,0],[t,0],[0,1]]: Q^2 -> P^3.

For a chain endomorphism write A=(a_ij) on P^3, a matrix over k, and B on
Q^2, a matrix over R. The equation AD=DB gives

    a_21=0, a_22=a_11, a_13=a_23=0,
    b_11=a_11+a_12 t, b_12=0,
    b_21=a_31+a_32 t, b_22=a_33.

There are exactly five free scalar parameters. The change-of-bases tangent
map has a domain of dimension 9+8=17 and kernel dimension five, so its image
has dimension twelve, the full dimension of Hom(Q^2,P^3). Hence
Hom_K(X direct-sum S,(X direct-sum S)[1])=0.

The same elementary description supplies the neighboring cones. The entries
1,t of X span Hom(Q,P), so P direct-sum X is presilting. The identity entry
of S gives that S direct-sum Q[1] is presilting. The three outside coordinate
cones are presilting, using Hom(P,Q)=0 for the mixed stalk pair. These six
cones already cover R^2. They form a finite cover proving brick-finiteness;
this agrees with the recorded length-two classification.

## 4. What the added rays actually represent

For any integral g=(u,-v) in the central cone between (2,-1) and (1,-1),
write

    a=u-v>=0,       b=2v-u>=0.

Then

    g=a g(X)+b g(S).

Every added interior U_m or L_m has a,b>0. It is represented by the
presilting complex X^a direct-sum S^b, not by a new indecomposable. Its
endomorphism ring has semisimple quotient

    Mat_a(k) times Mat_b(k),

which is not local. Any presilting differential with the same minimal
projective terms lies in an open orbit of their common irreducible affine
presentation space. Two such open orbits must coincide. Therefore there
cannot also be an indecomposable presilting representative of that class.

The infinite numerical fan is simply a refinement of the actual finite
central cone. Its cones all lie in genuine silting cones, which is enough
for coverage arguments but not enough to make their one-dimensional faces
actual indecomposable rays. Confusing these assertions would turn even this
brick-finite algebra into a spurious counterexample.

## Canonical implications

The next rank-two test must use ordinary module or local endomorphism-algebra
structure, not just integral coverage, unimodularity, positive presentation
values, or bounded exchange coefficients. The missing ingredient is control
of indecomposable generic stabilizers as projective multiplicities grow.
This calculation introduces no new data output, and settles none of the
four targets. No additional claim-catalog entry is needed for this failed
proof-step test.
