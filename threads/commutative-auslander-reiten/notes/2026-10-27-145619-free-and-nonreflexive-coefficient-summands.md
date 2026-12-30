# Free summands, stable coefficient actions, and an actual mixed module

Date: 2026-10-27 14:56:19 JST
Agent: /root/dg_realization, with /root contributions attributed below; promoted by /root.

Status: new arguments are `proved/agent`, without independent audit or
owner checking. Constructing agent: `/root/dg_realization`. Root requested
the free-plus-nonreflexive branch and contributed the direct locality
argument for the constructed module. The coefficient ring, its resolution,
regular-target vanishing, and ordinary End/Ext calculations retain the
existing literature and canonical-agent provenance specified below.

The outcome is an explicit indecomposable module that couples a free
coefficient summand to L in both directions, over a finite free commutative
coefficient algebra. It has all positive regular-target Ext zero, but an
explicit nonzero first self-extension. Alongside it, the stable coefficient
endomorphism algebra and a necessary constraint on all commutative actions
on B direct_sum L are computed symbolically. General finite-free coupling
with larger mixed coefficient modules remains open.

## 1. The coefficient module and its maps to a free module

Let alpha have infinite multiplicative order in k, and put

    B=k[v,x,y,z]/(v^2,z^2,xy,vx+alpha*xz,vy+yz,
                 vx+y^2,vy-x^2).

Its basis is 1,v,x,y,z,p,q,r, where p=vx, q=vy, r=vz. Its radical has
cube zero and socle span(p,q,r). Set

    L=L_alpha=coker [[v,y],[alpha*x,z]].

Use the existing basis

    e1,e2; w1=x*e1,w2=z*e1,w3=v*e2,w4=x*e2,w5=y*e2,w6=z*e2.

The extra top actions are v*e1=-alpha*w4 and y*e1=-w6. The radical
annihilates every w_i. Thus L has Hilbert function (2,6), and the existing
calculation gives

    End_B(L)=k*id direct_sum J,
    J=Hom_k(span(e1,e2),span(w1,...,w6)), J^2=0.

A map L to B is a pair (h1,h2) satisfying

    v*h1+alpha*x*h2=0,  y*h1+z*h2=0.                  (1)

There is no nonzero degree-zero solution. Write a degree-one solution as

    h1=A*v+B*x+C*y+D*z,
    h2=E*v+F*x+G*y+H*z.

Equations (1), using the displayed multiplication table, give

    D=E=0, B=H, A=G,
    C+alpha*F=C+alpha^(-1)*F=0.

Since alpha^2 is not one, C=F=0. Consequently the degree-one part has basis

    f=(v,y), h=(x,z).                                  (2)

Every pair of socle elements gives a degree-two solution, accounting for
six more dimensions. There are no other degrees. Thus

    H_(Hom_B(L,B))=2t+6t^2,
    trace_B(L)=m_B.                                    (3)

The last equality follows already from the four values v,y,x,z in (2).

Formula (2) is stated for the original L_alpha. For a variable parameter
L_a, with a near alpha, the second generator may instead be taken as
(x,(alpha/a)z). The fixed map f=(v,y) is valid for every L_a used below.

## 2. The projective-factor ideal and stable End

Every map B to L is specified by the image of 1. Composing the two maps
in (2) with top-valued maps B to L gives the following four endomorphisms,
written as their values on (e1,e2):

    P1=(-alpha*w4,-w6), P2=(w3,w5),
    P3=(w1,w2),         P4=(w4,w6).                    (4)

They are independent: P2 and P3 have disjoint unique coordinates, while
the determinant for P1,P4 on their two remaining coordinates is nonzero
because alpha is not one. A socle-valued map L to B composes to zero
with every B to L map, since m_B^2 L=0. A degree-one map L to B followed
by a radical-valued B to L map also composes to zero. Hence (4) spans
the entire ideal of endomorphisms factoring through finite free modules.

It follows that

    underline End_B(L)=k direct_sum k^8,
    (rad underline End_B(L))^2=0.                      (5)

In particular its dimension is nine. This quotient does not erase any
nonzero linear coefficient direction. The scalar actions are

    v=(-alpha*w4,w3), x=(w1,w4),
    y=(-w6,w5),       z=(w2,w6).                       (6)

If a combination of (6) lies in the span of (4), its second-coordinate
w3 and w4 coefficients first force the v and x coefficients to vanish.
Its first-coordinate w6 and w2 coefficients then force the y and z
coefficients to vanish. Thus they remain independent in stable End, and

    B/m_B^2 embeds in underline End_B(L).               (7)

The ordinary and stable scalar annihilators of L are both m_B^2.

For N=B^p direct_sum L^q, q>0, deletion of the projective summand gives

    underline End_B(N)=M_q(k direct_sum k^8).           (8)

Also the positive coefficient self-Ext groups are exactly
M_q(Ext_B^n(L,L)): both mixed terms with B vanish, by projectivity in
the source and the recorded Ext_B^{>0}(L,B)=0 in the target. These
facts do not by themselves calculate self-Ext for an additional R action.

## 3. What a commutative action can mix

Write an action of a central B-algebra R on N in blocks as

    rho(a)=[[A_a,F_a],[G_a,H_a]],

with F_a:L^q to B^p and G_a:B^p to L^q. Multiplicativity gives

    H_(ab)=H_a*H_b+G_a*F_b.                             (9)

Thus the L block is a strict action only after passage to stable End;
the omitted curvature is precisely a map through the free summand.
This is the new datum absent from an action on L^q itself. In particular
one cannot apply the previous nine-dimensional deformation argument
merely by projecting to (8). Deforming the L block must also deform
the cross maps and solve (9), as well as the other three block equations.

There is a concrete additional constraint when p=q=1 and R is commutative.
Let u_a be the degree-zero part of G_a, viewed as a vector in
T=span(e1,e2). Let c_a be the degree-one part of F_a, viewed in the
two-dimensional space spanned by f,h in (2). Since End_B(L) is commutative,
the L block of [rho(a),rho(b)]=0 gives G_a F_b=G_b F_a. Taking degree one
and using the independence in (4) gives

    u_a tensor c_b=u_b tensor c_a for all a,b in R.     (10)

If both families u and c are nonzero, choose a with u_a nonzero. Equation
(10) forces c_a nonzero, since otherwise every c_b would vanish. Applying
linear functionals to the equality of simple tensors then proves

    u_b=lambda(b)*u_a, c_b=lambda(b)*c_a

for one linear functional lambda:R to k with lambda(a)=1. Thus all
bidirectional coupling in these lowest degrees occurs through one common
direction. The other possibilities are u identically zero or c identically
zero. This is a necessary constraint, not a classification of full actions:
higher-degree cross maps and diagonal corrections remain present.

## 4. An actual mixed indecomposable module

Let a be a parameter with a and a-1 nonzero, near alpha, and retain the
same coefficient algebra B. Put

    L_a=coker [[v,y],[a*x,z]], N_a=B direct_sum L_a,
    R=B[t]/(t^4).

The ring R is commutative, finite free of rank four over B, and has
dimension 32 over k. Define B-linear maps

    f:L_a to B, f(e1)=v, f(e2)=y,
    g:B to L_a, g(1)=e1,

and let t act on N_a by

    T=[[0,f],[g,0]].                                    (11)

The map f respects both presentation relations:

    v^2+a*x*y=0,  y*v+z*y=0.

Furthermore fg is multiplication by v on B. Consequently

    T^2=diag(v,gf),
    T^4=diag(v^2,g*v*f)=0.                              (12)

For the last equality, vf takes (e1,e2) to (0,q), and g annihilates q
because q*L_a=0. Thus (11) is an exact ordinary action of the fixed ring
R, with no omitted higher-order equation.

At a=alpha the module has dimension sixteen and is nonfree over R.
It is indecomposable. Indeed an R-endomorphism is a B-endomorphism

    S=[[b,f'],[g',h']]

commuting with T. Its lower-left block equation is h'*g=g*b. On tops,
this forces the scalar of h' in End_B(L)/rad to equal b modulo m_B.
The ordinary End algebra of B direct_sum L has semisimple quotient
k times k, since these are nonisomorphic indecomposable B-modules.
The image of End_R(N_alpha) in that quotient is therefore the diagonal
k. Its kernel lies in the nilpotent radical of End_B(B direct_sum L),
so End_R(N_alpha) is local. This is root's direct locality observation.

The coefficient-free and nonfree summands therefore do not split as
R-modules. This is a genuine bidirectional mixed action, not just an
inflation of L with a separate free R summand.

## 5. Regular-target vanishing holds, but rigidity fails

Taking the coefficient of t^3 gives a Frobenius functional R to B.
The pairing (u,w) to the t^3 coefficient of uw is perfect over B, so

    R is isomorphic to Hom_B(R,B) as an R-module.

Restriction and coinduction consequently give, for i>0,

    Ext_R^i(N_alpha,R)=Ext_B^i(B direct_sum L,B)=0.       (13)

Thus the required regular-target condition is genuinely satisfied.

Nevertheless the family (11) gives a nonzero first self-extension over
this same R. Replace a=alpha by alpha+epsilon over k[epsilon]/epsilon^2.
The displayed basis of L_a remains free over this parameter ring, and
(11)--(12) remain valid. On restriction to B, the derivative of the first
presentation relation gives the Ext cochain

    (w4,0),                                            (14)

up to an irrelevant common sign. In the existing minimal Hom computation
for L=L_alpha, the boundaries in that weight are spanned by

    (alpha*w1,w2), (w3,w5), (alpha*w4,w6).

The vector (14) is outside their span, because a nonzero w4 coefficient
from the last vector necessarily has a nonzero w6 coefficient. Thus the
restricted B self-extension is nonzero. The mixed positive Ext terms
with B vanish, so adding the free summand does not remove that class.
If the R self-extension split, its restriction would split over B.
Therefore

    Ext_R^1(N_alpha,N_alpha) is nonzero.                 (15)

This explicit mixed module fails ARC's self-Ext hypothesis already in
degree one. It shows that a finite free monogenic coefficient extension
can realize the projective curvature in (9), but this particular action
does not cancel the parameter deformation. The existing regular-element reduction applies to this monogenic ring
construction, but the explicit deformation argument here concerns the
particular module. General finite free central extensions are not
classified by this example.

## Remaining construction problem

The stable coefficient algebra (8) still carries all four coefficient
directions, but an actual mixed action carries the additional curvature
G_a F_b. It is necessary to control the induced correction when lifting
the nine coefficient self-deformations through the full block action.
Neither the stable quotient alone nor the previous result on Filt(L)
settles this. The module (11) provides an explicit starting action and
an explicit surviving deformation that a further stage would have to
remove. Larger p,q can have several interacting matrix directions beyond
the rank-one constraint (10).

The earlier adjacent-syzygy calculation shows that a single exceptional
extension has a free middle module. It does not classify all iterated
mixed-syzygy extensions or actions on their sums with L. Those cases,
and genuinely nonsplit finite free coefficient algebras, remain open.

## Existing evidence used

- `threads/commutative-auslander-reiten/notes/2026-10-27-135032-endomorphisms-and-self-extensions-of-the-nonreflexive-input.md`:
  coefficient basis, End_B(L), its ordinary self-Ext calculation, and
  the all-degree regular-target vanishing input.
- `threads/commutative-auslander-reiten/notes/2026-10-27-135449-coefficient-filtrations-resist-all-finite-free-coupling.md`:
  the proved Filt(L) coupling obstruction, whose scope is not enlarged
  without the additional block equations above.
- `threads/commutative-auslander-reiten/notes/2026-10-27-135743-mixed-syzygy-extensions-and-obstructed-coefficient-lifts.md`:
  the cross-Ext formula and single-extension middle-term dichotomy.
- Original source: Jorgensen--Sega, arXiv:math/0410257v2, local
  `references/items/arxiv/math-0410257v2/source/arxiv-source.tex`,
  lines 297--320 for B, 426--445 for the differentials, and 483--544
  for the resolution and positive regular-target Ext vanishing.

All new calculations here are symbolic proofs, not numerical QPA claims.

## Canonical implications

Adding free coefficient summands creates actual off-diagonal multiplication
terms, so the Filt(L) obstruction cannot simply be applied to the stable
quotient. The stable algebra and scalar injection above give explicit data
for that mixed problem. The indecomposable sixteen-dimensional module is
an exact starting construction, but its first self-extension survives;
it is not an ARC counterexample. General finite free coupling of such
mixed coefficient modules remains open.
