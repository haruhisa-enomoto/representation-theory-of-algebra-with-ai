# Local-inclusion deformations and stable families

Date: 2026-10-11T09:01:48+09:00
Author: pi / openai / gpt-6-astra
Status: proved/agent for the arguments; verified-computationally for the
specified rational QPA checks. Constructing-agent work, not independently
audited or owner-checked.
Scope: the displayed algebras over C. No Demonet counterexample.

## 1. Result and relation to the target

The current target requires a brick-infinite, E-finite algebra over an
algebraically closed field. This note gives a non-split deformation that
really changes integral g-fan coverage, unlike the vertex-fixing skew
extensions of Claim 132. It does **not** retain brick-infinitude when it
becomes E-finite.

There is a flat 14-dimensional family A_c over C such that:

- A_0 has an explicit one-parameter semibrick of faithful modules of
  dimension vector (2,4), all stable for the weight (2,-1).
- For every c != 0, A_c is isomorphic to A_1. Its complete g-fan has ten
  rays and ten maximal cones, and it has exactly eight bricks.
- A separate differential-extension family H_N, N >= 2, has dimension
  9N-4 and H_2 is isomorphic to A_1. For every N >= 3 it has an explicit
  (5,-2)-stable family of dimension vector (2,5). Increasing the truncation
  length therefore restores brick-infinitude but also restores failure of
  E-finiteness.

The flat family changes both E-finiteness and brick-finiteness despite
having constant quiver and Cartan matrix. These conclusions classify the
displayed constructions, not arbitrary local inclusions or deformations.

## 2. Conventions and the flat family

Modules are right modules, matrices act on rows, and path products are
written in traversal order. There are vertices s,r, a loop z at s, an
arrow a:s->r, and loops x,y at r. Define

    A_c = C Q / (z^2, x^2, za-ax, yxy, y^2-cxyx).

The r-corner R_c has basis

    1, x, y, xy, yx, w=xyx.

Its products of four radical generators vanish. Reduction by x^2=0,
yxy=0 and y^2=cxyx gives this basis over C[c] as well: replacing yy
produces xyx; every potentially ambiguous longer product reduces to zero
(the two reductions of y^3 are cxyxy and cyxyx). Thus no parameter is
inverted. The s-corner has basis e_s,z, and the cross corner has basis

    a, ax, ay, axy, ayx, aw.

The relation za=ax is the action of C[z]/(z^2) on the regular R_c module
through z |-> x. These bases make A_c a free rank-14 C[c]-family. In the
ordered projective basis (P_s,P_r), the right projective dimension vectors
are (2,6) and (0,6), independently of c. For c != 0, replace y by c^(-1)y
to identify A_c with A_1.

For an integral weight theta, stability means theta(dim M)=0 and
 theta(dim L)<0 for every nonzero proper submodule L.

## 3. The faithful stable family on A_0

For each lambda in C, let B_lambda have s-space with basis u_0,u_1 and
r-space with basis v_0,v_1,v_2,v_3. The nonzero arrow actions are

    u_0 z = u_1,
    u_0 a = v_0,       u_1 a = v_1,
    v_0 x = v_1,       v_2 x = v_3,
    v_0 y = -lambda v_3,   v_1 y = v_2.

All unspecified actions vanish. These matrices satisfy the defining
relations, and v_0 w=v_3. The vector u_0 generates the whole module.

### Hom and faithfulness

A homomorphism B_lambda -> B_mu has s-component alpha I + beta z.
Since u_0 generates, this determines the entire map. Apply the relation
v_0(y+lambda w)=0 to its image alpha v'_0+beta v'_1. The result is

    beta v'_2 + alpha(lambda-mu)v'_3 = 0.

Hence beta=0 and alpha(lambda-mu)=0. Conversely scalar maps exist when
lambda=mu. Thus

    Hom(B_lambda,B_mu) = 0                 if lambda != mu,
    End(B_lambda) = C.

These bricks are faithful. On the r-space, the six operators
I,x,y,xy,yx,w are linearly independent: the entries v_1->v_2,
v_0->v_2, v_1->v_3 and v_0->v_3 distinguish y,xy,yx,w, and I and x
have separate entries. The six displayed cross-corner operators are also
independent: a,ax,ay,axy,ayx,aw have respective distinguishing entries
u_0->v_0, u_0->v_1, u_1->v_2, u_0->v_2, u_1->v_3, u_0->v_3.
Finally I,z act independently on the s-space. Vertex blocks separate
these three checks, proving Ann(B_lambda)=0 for every lambda.

### Stability, not just brick-infinitude

Set theta=(2,-1). The only proper nonzero z-invariant subspace of the
s-space is C u_1. The submodule it generates has dimension vector (1,3),
because v_1 generates v_1,v_2,v_3. A submodule with full s-space is the
whole module. Consequently a proper submodule either has zero s-space,
when its theta-value is negative, or has s-dimension one and r-dimension
at least three, when its theta-value is at most -1. Since
 theta(2,4)=0, every B_lambda is theta-stable.

Thus the required brick-infinitude is explicit, but the same construction
violates the proposed candidate's E-finiteness. In particular theta is
outside the g-fan: at a weight in a two-term silting cone, the corresponding
semistable category is a finite-module-category tau-tilting reduction and
has only finitely many simple, hence stable, objects. This also agrees with
[brick-conjectures:5](../../brick-conjectures/CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family).
No reduction to unfaithful bricks is used here.

## 4. Complete fan of the nonzero fibre

The following certificate is for A_1 over Q, followed by scalar extension
to C. Hom and shifted-Hom dimensions in these finite linear systems are
unchanged by that extension. Put P_i=e_i A_1. For a two-term complex
U->V in degrees -1,0, write g=[V]-[U] and

    E(C,D) = dim Hom_K^b(proj A_1)(C,D[1]).

Besides the four stalk rays (1,0),(0,1),(-1,0),(0,-1), take these path
matrices. Rows index copies of the range P_s; columns index copies of the
source P_r. An entry ap is the right-projective map given by left
multiplication by ap.

    (1,-1): [ a ]

    (3,-2): [ ay  axy ]
            [ a    0  ]
            [ 0    a  ]

    (5,-3): [ a    0   ay  ]
            [ ay   0    0  ]
            [ 0   ay   axy ]
            [ 0    a    0  ]
            [ 0    0    a  ]

    (2,-1): [ a  ]
            [ ay ]

    (5,-2): [ a     0   ]
            [ ay    0   ]
            [ ayx  axyx ]
            [ 0     a   ]
            [ 0     ay  ]

    (3,-1): [ a   ]
            [ ay  ]
            [ ayx ]

Order the ten vectors cyclically as the four stalk rays, followed by the
six matrices in the displayed order. The verifier computes all 100
ordered shifted-Hom dimensions using QPA. It checks:

1. E(C_i,C_i)=0 for every i.
2. E(C_i,C_(i+1))=E(C_(i+1),C_i)=0, cyclically.
3. E(C_(i-1),C_(i+1))+E(C_(i+1),C_(i-1))>0 for every i.
4. Every consecutive determinant is one, and the complexes have the
   asserted g-vectors.

Here is why this proves the whole fan, rather than bounded lattice
coverage. By (1)--(2), consecutive direct sums are presilting. Two
independent g-vectors force their basicifications to have both possible
indecomposable summands, so the basicifications are silting. Their cones
contain the displayed sectors. Those ten sectors cover R^2. Hence a
finite collection of silting cones already covers R^2; the fan property
leaves no additional maximal cones outside this collection.

For exactness of the ray count, each C_i is indecomposable. Otherwise its
basicification has two summands, and compatibility with either neighbor
puts both neighbors in that same silting object. This contradicts (3).
Primitivity of g(C_i) excludes a nontrivial multiple of one summand. Thus
the ten displayed sectors are exactly the ten maximal cones. There are
no other indecomposable two-term presilting objects, since each has a
silting completion. Excluding the two shifted projectives gives eight
indecomposable tau-rigid modules. The tau-rigid/left-finite-brick bijection,
and brick-finiteness of a finite silting fan, give exactly eight bricks.

The rank formula and standard silting inputs are as in the
[previous presentation-fan note](2026-10-11-081356-skew-extensions-and-finite-presentation-fan-covers.md#3-why-presentation-spaces-give-exact-g-vector-tests).
This certificate is a closed finite calculation, not an independent proof
audit. A nongeneric pilot at the covered vector (5,-2) had positive E;
such a sample is not evidence of noncoverage and is not used here.

## 5. Lengthening the differential construction

For N>=2, define H_N on the same quiver. In the r-corner put b=xy-yx,
which is notation for a path combination, not an additional arrow. Impose

    z^N = x^N = 0,     za=ax,
    y^3=0,    xb-bx=-2y^2,    yb=by=b^2=0.

To see finite-dimensionality and the exact dimension, start with

    D=C[y,b]/(y^3,yb,b^2),
    delta(y)=b, delta(b)=-2y^2, delta(y^2)=0.

This is a well-defined derivation. The r-corner is D[x;delta]/(x^N),
with xd=dx+delta(d). The usual Ore basis, reduced modulo x^N, has just
two further linear reductions:

    b x^(N-1) = (N-1)y^2 x^(N-2),
    y^2 x^(N-1) = 0.

Indeed these follow by commuting x^N with y and b. Conversely, after
truncating at x-degree N, their span is closed under multiplication by
x,y,b on both sides; multiplication by y or b is zero, and multiplication
by x reduces to the second relation or to x^N. Thus they give precisely
the extra relations, not merely a spanning estimate. The corner dimension
is 4N-2. The s-corner has dimension N and the cross corner is the regular
r-corner with z acting by x. Hence dim H_N=9N-4.

For N=2, the double-commutator relation becomes y^2=xyx, and yb=0 gives
yxy=0. The converse implications follow from these relations, so H_2=A_1.
For N>=3, the further quotient z^3=x^3=0 is H_3.

### A stable family on every H_N with N>=3

For lambda in C\{1}, use s-basis u_0,u_1 and r-basis
v_0,v_1,v_2,v_3,v_4. The nonzero actions are

    u_0 z=u_1,       u_0 a=v_0,       u_1 a=v_1,
    v_0 x=v_1,       v_2 x=-lambda v_3,   v_3 x=v_4,
    v_0 y=v_2,       v_1 y=(1-lambda)v_3,
    v_2 y=((2-lambda)/2)v_4.

These satisfy the H_3 relations directly, and so define H_N-modules
C_lambda by inflation for every N>=3. In particular x^3=z^2=y^3=0.
The operator b has v_0 b=v_3 and v_1 b=(lambda-1)v_4, which also checks
the double commutator and the three zero products involving b.

The s-component of a homomorphism C_lambda -> C_mu is again alpha I+
beta z, and u_0 generates. Applying v_0(yx+lambda b)=0 to its image gives

    alpha(lambda-mu)v'_3 + beta(mu-1)(lambda-1)v'_4 = 0.

Since both parameters differ from one, beta=0 and alpha(lambda-mu)=0.
Thus these form a one-parameter semibrick. For theta=(5,-2), the submodule
generated by u_1 has dimension vector (1,3): v_1 generates v_1,v_3,v_4
because lambda!=1. The same source-flag argument as in Section 3 gives
 theta(L)<=5-2*3=-1 when dim L_s=1; submodules with zero s-space also have
negative weight, and full s-space generates the whole module. Therefore
all C_lambda are theta-stable of dimension vector (2,5).

This proves failure of E-finiteness for every N>=3, not only for the two
powers checked computationally. It does not assert that these latter
bricks are faithful; they factor through H_3 and have further annihilators.

## 6. Computation boundary and next discriminator

The exact verifier and manifest are linked in
[the computation record](../../../results/brick-semibrick-bicompact/local-inclusion-deformations.md).
It checks four presentations over Q, 16 specified modules, 86 ordinary
Hom dimensions, 100 shifted-Hom dimensions, annihilators and source-flag
submodules. Infinite parameter families, flatness, scalar extension, the
fan-completeness argument and the all-N obstruction are proved above,
not inferred from those samples.

The useful change from the skew-extension test is a genuine jump in
integral coverage at fixed dimension. What is still missing is a
construction in which coverage improves without eliminating all infinite
brick behavior. In these examples the brick-infinite witnesses are
already stable by the displayed source flags. A different framing or
interaction must defeat that stability mechanism while retaining a
proved brick-infinite witness; lengthening this particular differential
extension cannot do so.
