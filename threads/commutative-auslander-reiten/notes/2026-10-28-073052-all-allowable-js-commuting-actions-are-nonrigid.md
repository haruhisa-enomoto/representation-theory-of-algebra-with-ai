# All allowable commuting actions on the JS fiber are nonrigid

Date: 2026-10-28T07:30:52+09:00
Agent: /root
Status: proved/agent, using the exact rational polynomial-identity
certificate described below. Not independently audited or owner-checked.
Novelty is unassessed.

Let k have characteristic zero. Use G,U,E,C and the maps a₀,...,a₆
from the [first-order obstruction note](2026-10-28-071225-first-order-obstruction-to-the-rigid-js-operator.md).
In particular U has dimension twelve, E=End_G(U) has graded dimensions
(1,12,4), and C=G/(uv)=Z(E) has dimensions (1,5,4). Write

    E′=C+span_k(a₀,a₁,a₂,a₃,a₄,a₆).

This is the sixteen-dimensional image allowed by every free lift
through the A-direction first-order ring deformation.

We prove:

> For every commutative k-algebra T with a map G→T and an action
> restricting to U, if its image on U is contained in E′, then
> Ext_T¹(U,U)≠0.

There is no grading or finiteness assumption on T. The conclusion
concerns the unchanged twelve-dimensional fiber module. It is not
a first-self-Ext theorem for every coefficient-coupled module.

## 1. Reduction to one six-parameter family

Let A be the faithful image of T on U. It contains C. Since C₂=E₂,
subtracting scalar and degree-two components shows that A is graded.
Write H_A(t)=1+dt+4t², d≥5. The
[earlier dimension formula](2026-10-28-065303-commuting-rigidification-of-the-js-fiber.md)
gives

    dim Ext_A¹(U,U)₁=4d+c_A−32,
    c_A=dim End_A(U)₁≥d.

Hence d≥7 already forces nonzero first Ext. For d=5, A=C and
dim Ext_C¹(U,U)=5. Only d=6 remains. Because A⊂E′, this case is

    A=C+kh,
    h=a a₀+b a₁+c a₂+d a₃+e a₄+f a₆,                   (1)

with (a,b,c,d,e,f) nonzero. Here d in (1) is a parameter, whereas
the degree-one dimension of A is now fixed at six.

The operator (1) has generator images

    h(p)=a tp−b zq+c(zp−tq)+d(wp−2uq)+e vp,
    h(q)=f(vp−zq).                                        (2)

For all parameter values define an abstract eleven-dimensional
commutative algebra A_x, x=(a,b,c,d,e,f), by adjoining h to C with

    uh=wh=0,
    vh=−c uz+a vt,
    zh=(b−e)uz+c vt,
    th=−2d uz+e vt+2f uw,
    h²=(cb−2ce−2ad)uz+(2ae+c²−cf)vt−cf ut+2af uw.         (3)

Its underlying vector space is C⊕kh. All radical products land
in C₂, and C₂ annihilates the radical, so these products are
associative. For x≠0, (2) identifies A_x with the faithful
operator image C+kh. At x=0 the abstract algebra retains the
extra square-zero generator h, although h acts by zero on U.
This extra point makes a flat algebra family of constant dimension
eleven. The U-action varies polynomially with x.

## 2. A nonzero extension on the open set cf≠0

Put r₁=up+zq and r₂=wp+vq. The following maps on these two
syzygy generators represent a basis of Ext_C¹(U,U):

| Class | Value on r₁ | Value on r₂ |
|---|---|---|
| η₀ | vp−zq | −2wp |
| η₁ | uq−wp/2 | 0 |
| η₂ | 0 | wp |
| η₃ | −zp | −zq |
| η₄ | 0 | uq |

The native computation obtains the complete first-Ext space,
of dimension five, and these representatives. There are no
other internal degrees. We construct an A_x-self-extension whose
restriction to C is

    ξ_x = 6c²f η₀+(8acd−4bc²)η₁
          +(−4a²d+2abc−6c³+9c²f)η₂
          +6acf η₃−6c²f η₄.                              (4)

For cf≠0 its η₀ coefficient is nonzero. Thus any such extension
is nontrivial even after restriction to C.

Here are explicit data for the extension. Let τ²=0. Represent
each η_i by a C⊗_k k[τ]-module with generator relations
r_j=τ η_i(r_j), normalized in the ordered basis

    p,q; vp,wp,zp,tp,uq,wq,zq,tq; uzp,vtp.                (5)

The native computation verifies that these five modules are free
of rank twelve over k[τ]/τ². Let Δ_i(g) be the resulting derivative
of the action of g∈{u,v,w,z,t}. Taking the same combination as in
(4) defines Δ_x(g). This constructs a C-action on
U⊕τU, with matrices A_g+τΔ_x(g).

To extend h, use (2) together with corrections

    h(p)=the right side of (2)+τ y_p,
    h(q)=the right side of (2)+τ y_q.

The coordinates of y_p,y_q in the middle eight basis vectors of
(5), with all other coordinates zero, are:

| Coordinate | y_p | y_q |
|---|---|---|
| vp | 12acdf | 4a²df−2abcf+6c³f−6c²f² |
| wp | 4a²d²−2abcd+6c³d+12c²df | 2acdf−4bc²f+3c²ef |
| zp | −6abcf+6c³f | −6acf² |
| tp | 0 | 0 |
| uq | −12c²df | −4acdf+8bc²f−6c²ef |
| wq | 0 | 0 |
| zq | −8ac²d+4bc³ | −4a²df+8abcf−6acef+6c²f² |
| tq | −8a²cd+4abc²−12c³f | 0 |

Define h on the degree-one vectors by commuting it with their
displayed generating arrows. Concretely, if s=pg is one of those
vectors, its correction is

    A_g(y_p)+Δ_x(g)(h(p)),                                (6)

where h(p) on the right is the uncorrected vector (2). Use y_q
and h(q) for vectors s=qg. Set h to zero on the last two vectors
of (5). This describes all six action matrices on U⊕τU.

These matrices satisfy every relation of A_x. The exact
polynomial-identity verification in Section 3 proves this for all
parameters, not merely for the points used to discover the formulas.
They therefore give an exact sequence

    0→U→L_x→U→0                                           (7)

of A_x-modules. Its restriction class is (4), so (7) is nontrivial
on cf≠0.

## 3. Exact universal identity certificate

The [standalone native program](../../../results/commutative-auslander-reiten/js-allowed-commuting-actions.md)
first constructs the five C-extensions and the derivatives Δ_i.
It then builds the proposed 24-dimensional representation over
each A_x in a fixed grid. All quotient-algebra, module, Hom,
kernel and basis operations are native QPA over Q.

Every Δ_x(g) is homogeneous of parameter degree three. The
h correction has degree four, including the rows determined by
(6). The uncorrected h matrix has degree one. Consequently
the residual matrix of each defining relation has total parameter
degree at most five. In particular, h² has off-diagonal term
HΔ_h+Δ_h H of degree five; Δ_h² does not occur because τ²=0.
The coefficient polynomials in the right side of (3) have degree
at most two, giving the same bound.

The program checks the 462 points

    x∈Z_{≥0}⁶,           a+b+c+d+e+f≤5.                  (8)

At every point the algebra has dimension eleven and the proposed
action is a valid 24-dimensional module. These checks certify
that every relation residual vanishes identically. Indeed the
products of falling-factorial polynomials indexed by six-tuples
of total degree at most five form a triangular interpolation
basis on (8), with nonzero rational diagonal. Evaluation on (8)
is therefore injective on polynomials of total degree at most five.

The formulas have rational coefficients. Their polynomial
identities extend from Q to every characteristic-zero field.
This step is an exact bounded-degree argument, not extrapolation
from sampled Ext dimensions.

At x=(1,1,1,1,1,1), a separate native check gives
dim Ext_A_x¹(U,U)=1 and dim End_A_x(U)=13. Thus the lower bound
one is attained. This finite equality is not needed to extend
the obstruction to the special parameters.

## 4. Special parameters and arbitrary acting algebras

The algebras A_x form a polynomial family on the fixed
eleven-dimensional vector space C⊕kh, and U is a polynomial
module family on a fixed twelve-dimensional vector space.
The first three terms of the bar cochain complex computing
Ext_A_x(U,U) are consequently finite vector spaces of fixed
dimensions with polynomial differential matrices.

If d₀,d₁ are its first two differentials, then

    dim Ext_A_x¹(U,U)=dim C¹−rank d₀(x)−rank d₁(x).

The condition that this dimension be at least one is Zariski
closed, by the minors of the block-diagonal matrix with blocks
d₀,d₁. It contains the dense open set cf≠0 by (4)–(7), and
therefore contains every point. This proves

    Ext_A_x¹(U,U)≠0 for every x.                           (9)

One may apply this argument over an algebraic closure and descend
the conclusion by flat base change. It therefore holds over
arbitrary characteristic-zero fields, not only algebraically
closed ones.

Together with Section 1, (9) proves nonrigidity for every
commutative image A with C⊂A⊂E′. Finally, inflation along the
surjection T→A is injective on first Ext: an extension of A-modules
splits over T exactly when it splits over A. This proves the
theorem stated at the beginning.

## Canonical implications

Strengthen claim 84. Every compatible commuting enlargement of
an A-direction coefficient action covered there has a nonrigid
multiplicity module: its image on that module lies in E′, so the
present theorem applies. This includes arbitrary new algebra
relations and arbitrary numbers of commuting operators.

The distinction between the fiber and the full module remains
essential. This argument does not lift the surviving fiber
self-extension to the coefficient-coupled module. It does not
exclude making the full module rigid while its multiplicity
module remains nonrigid. Such a construction would have to
control both the surviving fiber directions and the coefficient
self-extensions. The general ARC campaign is still unresolved.
