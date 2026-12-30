# Excess-kernel resonance in the nineteen-dimensional family

Date: 2026-10-17T18:09:10+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

## Result and relation to the current test

In the remaining family of [note 174533](2026-10-17-174533-graded-cores-and-primitive-extension-covers.md),
every coefficient choice with

    h^2-h+1=0

has an infinite common-weight stable semibrick. Its members are faithful,
have dimension vector (9,6), and are stable for weight (2,-3).
This holds over every algebraically closed field, in arbitrary characteristic.

Thus the proposed unconditional finiteness test for all h!=0,1 cannot hold.
The new exceptional parameters are nevertheless excluded from an E-finite
or U counterexample: the pencil is uniform in all the higher coefficients.
The remaining sufficient graded test is now

    h(h-1)(h^2-h+1)!=0.

No finiteness assertion for those remaining parameters is made here.
This is not a counterexample to any authorized conjecture and does not
complete the unrestricted goal.

## 1. Algebra and module

Fix arbitrary scalars u,v,ell and a root h of h^2-h+1. In particular
h!=0,1, h^2=h-1 and h(h-1)=-1. Set

    C=k[x,y]/(x^2,xy^3,y^6),       B=k[y]/y^6,
    w=xy-y^3-u*y^4-v*y^5,
    z=xy^2-h*y^4-ell*y^5,
    R=span(1,x,w,z),
    Lambda=[[B,0],[C,R]].

Use finite left modules. The radical of R has square zero and the
multiplication identities are

    xy=w+y^3+u*y^4+v*y^5,
    wy=z+(h-1)*y^4+(ell-u)*y^5,
    zy=-h*y^5.                                            (1)

The corner/input dimensions are 6,4,9, so dim Lambda=19.
Put A=(1-h)*ell-u. The letter A here denotes a scalar, not the algebra.

For lambda in k let the source module be

    V=B p direct-sum (B/y^3B) s.

Write Y for multiplication by y. Define the three-dimensional subspace

    K_lambda=span(p,b,c_lambda),
    b=s+Yp+A*Y^2p,
    c_lambda=Ys+h*Y^2p+lambda*Y^3p.                         (2)

It generates V as a B-module. Set N_lambda=V/K_lambda and let F_lambda
be the ordinary quotient map. A basis of N_lambda is

    e_i=[Y^i p], 1<=i<=5,       f=[Y^2s].

In particular

    [s]=-e_1-A*e_2,       [Ys]=-h*e_2-lambda*e_3.

Give N_lambda the following R-action, independent of lambda in this basis:

    x e_1=e_3+u*e_4+v*e_5,    x e_2=h*e_4+ell*e_5,  x f=h*e_5,
    w e_1=(h-1)*e_4+(ell-u)*e_5,  w e_2=-e_5,
    z e_1=-h*e_5,

and zero on all unlisted basis vectors. All products of two radical
operators are zero, because their images lie in span(e_3,e_4,e_5), which
they annihilate.

### Compatibility with the input

For a vector k in K_lambda, identities (1) prescribe

    x F(Yk)=F((Y^3+u*Y^4+v*Y^5)k),
    w F(Yk)=F(((h-1)*Y^4+(ell-u)*Y^5)k),
    z F(Yk)=-h*F(Y^5k),
    x F(Y^2k)=F((h*Y^4+ell*Y^5)k),
    w F(Y^2k)=-F(Y^5k),       z F(Y^2k)=0,

and all radical operators kill F(Y^j k) for j>=3. The stated operators
satisfy these formulas on p,b,c_lambda. For b the two nontrivial scalar
conditions are

    h(1-h)=1,       (1-h)*ell=A+u.

For c_lambda the remaining nontrivial condition is x f=h e_5.
They hold by construction. Since BK_lambda=V, the formulas determine
the R-action and prove all cross relations. Thus X_lambda=(V,N_lambda,F_lambda)
is a Lambda-module of dimension (9,6).

The ordinary source top has dimension two, whereas dim ker F_lambda=3.
These objects have genuine excess kernels and are outside Claim 147's
minimal-evaluation image.

## 2. Ordinary Hom spaces and the cubic invariant

A B-linear map H:V->V carrying K_lambda into K_mu induces a unique map
on the quotients N_lambda->N_mu. It is R-linear: apply the compatibility
formulas above to each Y^j k, using H(k) in K_mu. These vectors span V.
Conversely every Lambda-morphism has this property and its old component
is determined by F_lambda. Consequently ordinary Lambda-Hom is exactly
the space of B-linear maps preserving the displayed kernel subspaces.

Write

    H(p)=a*p+b0*b+c0*c_mu,
    H(s)=P*Y^3p+Q*Y^4p+S*Y^5p+d*s+e*Ys+f0*Y^2s.

The second expression follows from Y^3s=0. Comparing H(b) and H(c_lambda)
with K_mu gives a scalar zeta and the equations

    d=a,        b0=h*zeta,       e=(1-h)*zeta,
    f0=-A*b0-c0,
    P=mu*zeta-2*A*b0-h*c0,
    Q=-A^2*b0-(mu+A*h)*c0,       S=-A*mu*c0,
    h^2*zeta=(mu-lambda)*a,
    c0=(mu+h*lambda-A*(h+1))*zeta,
    (P_A(mu)-P_A(lambda))*a=0,

where

    P_A(t)=t(t-A)^2=t^3-2*A*t^2+A^2*t.                    (3)

These equations are sufficient as well as necessary by substitution.
For the last equation, the remaining coefficient before simplification is

    h*[A*(lambda-A)+(h*mu+lambda-A)
                        *(mu+h*lambda-A*(h+1))]*zeta.

Using h^2=h-1 reduces this to
(P_A(mu)-P_A(lambda))*a. No division by 2 or 3 is used.
All coefficients of H are therefore determined by a. It follows that

    dim Hom_Lambda(X_lambda,X_mu)
        = 1 if P_A(lambda)=P_A(mu), and 0 otherwise.        (4)

For lambda=mu, zeta=c0=0 and H is scalar. Thus every X_lambda is a brick.
When the cubic values agree, a nonzero map is invertible: on the source
top its matrix is triangular with both diagonal entries a, and on K its
matrix has three diagonal entries a. Hence the isomorphism classes are
precisely indexed by the values of the cubic (3).

The cubic is nonconstant in every characteristic, including characteristic
three. Over the infinite field it has infinitely many values and finite
fibres. Choosing parameters with distinct cubic values gives infinitely
many bricks with all cross Hom spaces zero in both directions.

## 3. Stability in the ambient module category

First consider subspaces of K_lambda inside the B-module V. Every nonzero
line generates at least four B-dimensions. In fact a vector whose first
nonzero coefficient in the ordered basis p,b,c_lambda occurs in position
one, two, or three has Y-length respectively six, five, or four.

Every plane U in K_lambda generates at least seven dimensions. To see this,
K_lambda intersection YV is the line k*c_lambda.
If U has two-dimensional image in V/YV, then BU=V by Nakayama.
Otherwise U contains c_lambda. If its other generator has a nonzero p
coefficient, it generates a free cyclic B-summand of length six; modulo
that summand, c_lambda generates a length-two submodule of the remaining
C3. Hence dim BU=8.

The last case is U=span(b,c_lambda). Here

    c_lambda-Yb=(h-1)*Y^2p+(lambda-A)*Y^3p,

so BU=Bb+B*Y^2p. The summands have dimensions five and four, and their
intersection is span(Y^4p,Y^5p), of dimension two. Thus dim BU=7.
The full K_lambda generates all nine dimensions of V.

Now let (V',N') be a nonzero proper Lambda-submodule of X_lambda, and put
K'=K_lambda intersection V'. Because N' contains F(V'),

    2 dim V'-3 dim N' <= 3 dim K'-dim V'.                  (5)

If dim K' is one or two, the preceding bounds make the right side at most
-1. If K'=0 and V'!=0 it is negative as well; if V'=0, the nonzero old
component directly has negative weight. Finally dim K'=3 forces V'=V,
and surjectivity of F then forces N'=N, contrary to properness.
Since 2*9-3*6=0, this proves stability at weight (2,-3) against every ambient
submodule, not merely subobjects in a chosen framing category.

## 4. Faithfulness and current consequence

The source contains a free B-summand. The old radical generators are
linearly independent already on e_1, since h and h-1 are nonzero; thus
N_lambda is faithful over R. For the input, use the basis of C consisting
of the six B-powers and x,w,z. An input element annihilating V has zero
coefficients of y,...,y^5 by evaluating it on p. Evaluating on Yp then
kills its constant coefficient and its x,w,z coefficients. Hence every
X_lambda is faithful over the whole triangular algebra.

The fixed-weight infinite stable semibrick proves E-infinitude and failure
of U for all h^2-h+1=0, uniformly in u,v,ell. It also shows that a finite
minimal-evaluation subcategory, even if established, cannot alone settle
the exceptional branch: these witnesses have source top two and kernel
three.

Together with the h=1 pencil in note 174533, the live sufficient graded
finiteness test is now h(h-1)(h^2-h+1)!=0. Flat degeneration still transfers
finiteness from each such graded core to its higher coefficients. No
E-finiteness transport to specialization or general resolution is asserted.

## Finite sanity checks

The symbolic proof above is the all-characteristic evidence. The
[finite computation manifest](../../../results/brick-semibrick-bicompact/nineteen-resonance-pencil.md)
records QPA checks of the displayed modules and Hom formula over F3 and F7,
including nonzero higher coefficients: 34 modules and 214 ordered Hom
spaces. The verifier is
`experiments/brick-semibrick-bicompact/verify_nineteen_resonance_pencil.py`,
and its output is
`data/brick-semibrick-bicompact/nineteen-resonance-pencil.json`.
These checks do not independently audit the proof or infer stability in
arbitrary characteristic from finite samples.
