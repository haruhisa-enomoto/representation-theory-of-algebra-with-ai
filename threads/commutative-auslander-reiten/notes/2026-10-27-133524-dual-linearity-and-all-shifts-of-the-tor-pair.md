# The dual JS module is linear: all negative shifts remain excluded

Date: 2026-10-27 13:35:24 JST
Agent: /root/dg_realization; promoted by /root
Status: `proved/agent`, using the identified literature assertion that
V_alpha has a linear resolution. No independent audit or owner check.

This extends the shift obstruction in the [invariant-restriction construction](2026-10-27-133202-duality-gluing-and-invariant-restriction.md).
There is no newly surviving module candidate from that gap.

## 1. A parameter-inverting graded ring isomorphism

Let alpha be nonzero in k. The source ring A_alpha has variables x1,...,x5
and quadratic relations

    alpha*x1*x3+x2*x3,  x1*x4+x2*x4,
    x3²+alpha*x1*x5−x2*x5,  x4²+x1*x5−x2*x5,
    x1², x2², x3*x4, x3*x5, x4*x5, x5².

Pass to a field extension L containing a nonzero c with c²=alpha, and
put beta=alpha^(-1). Write y1,...,y5 for the variables of A_beta over L.
There is a graded isomorphism

    phi:A_alpha tensor L → A_beta,
    x1↦y1,  x2↦alpha*y2,  x3↦c*y4,  x4↦c*y3,  x5↦y5.       (1)

For completeness, the first four defining relations map respectively to

    alpha*c*(y1*y4+y2*y4),
    alpha*c*(beta*y1*y3+y2*y3),
    alpha*(y4²+y1*y5−y2*y5),
    alpha*(y3²+beta*y1*y5−y2*y5).

They vanish in A_beta. Each remaining monomial relation maps to a nonzero
scalar times a listed monomial relation. The images span the five-variable
degree-one space, so phi is surjective; both rings have dimension 12,
hence it is an isomorphism. This works in every characteristic. The
invariant-ring construction itself still requires characteristic different
from two.

## 2. The dual module is a twist of V_beta

The four-dimensional source module V_alpha has top basis p1,p2 and radical
basis z1,z2. Its nonzero variable actions are

    x1*p1=z1,  x2*p2=z2,  x3*p1=z2,  x4*p2=z1.             (2)

All variables kill z1,z2, and x5 kills the module. These action matrices
are independent of alpha; the ring on which they are being considered is
not independent of alpha.

Let Y be the graded vector-space dual DV_alpha shifted so that its top is
in degree zero. With top basis u1=z1*,u2=z2* and radical basis
w1=p1*,w2=p2*, its nonzero actions are

    x1*u1=w1,  x2*u2=w2,  x3*u2=w1,  x4*u1=w2.             (3)

Pull V_beta back along (1), and retain the notation p1,p2,z1,z2 for its
basis. The pulled-back action is

    x1*p1=z1,  x2*p2=alpha*z2,
    x3*p2=c*z1,  x4*p1=c*z2.

The homogeneous linear map

    u1↦c*p1,  u2↦p2,  w1↦c*z1,  w2↦alpha*z2              (4)

is invertible and intertwines precisely the four actions in (3).
Consequently

    Y tensor_k L ≅ phi^*(V_beta).

The source proves that V_beta has a linear resolution for every nonzero
beta. Restricting along the graded ring isomorphism preserves linearity,
so Y tensor L is linear. This descends to k: graded Betti spaces satisfy

    Tor_i^(A_alpha)(Y,k)_j tensor L
      ≅ Tor_i^(A_alpha tensor L)(Y tensor L,L)_j.

Their vanishing outside j=i after the faithfully flat field extension
forces their vanishing already over k. Thus the normalized DV_alpha has
a linear resolution over the original A_alpha, without requiring a square
root of alpha in the original coefficient field.

The argument uses a parameter-inverting isomorphism, not an assumed
automorphism of A_alpha exchanging x3 and x4. The latter naive swap does
not preserve the source relations for a general parameter.

## 3. All cosyzygies have width at most two

Let s=3 be the socle degree of A_alpha. Every projective-free module
generated in one degree has width at most s−1=2, by the socle-annihilation
argument in the preceding note. Since Y has a linear resolution, every
positive minimal syzygy Omega^r Y is generated in one degree, and has width
at most two. Duality identifies its dual, up to grading shifts, with the
cosyzygy Omega^(-r) V_alpha. Therefore all cosyzygies of V_alpha have
width at most two.

They are also generated in one degree. Indeed Omega^r Y is a submodule
of its preceding homogeneous free module P_(r−1), whose generators all
have degree r−1. The socle of that free module is concentrated in degree
r+2. The socle of a submodule is its intersection with the ambient
socle, so Omega^r Y has socle in that one degree. Dualizing makes the
top of the corresponding cosyzygy concentrated in one degree.

The source already proves that V_alpha itself and all its positive
syzygies have linear resolutions. Hence every stable shift

    V_j=Omega^j V_alpha,  j in Z,

has a projective-free homogeneous representative of width at most two,
generated in a single degree. The unchanged complete linear resolution of
the other source module U gives the same assertion for every U_i.

## 4. Consequence for every shift before invariant gluing

For any integers i,j, form

    T=A_alpha tensor A_alpha,
    B=T^swap,
    M_(i,j)=Res_B(U_i tensor D V_j).

Dimension shifting preserves the source's all-integer Tate-Tor vanishing,
so the all-degree twisted-Tor construction still applies to every pair.
But each output has width at most 2+2=4. The invariant Frobenius ring B
has socle degree six. Thus the existing graded Euler theorem excludes
positive self-Ext vanishing for every M_(i,j), uniformly in i and j.
Its finite-window form gives a nonzero self-Ext in some degree at most

    6+2·4=14.

No integer pre-gluing shift remains outside this obstruction. The
construction still requires a more substantial change of the module than
syzygies, cosyzygies or projective stabilization.

## Source locators and discovery scope

David A. Jørgensen and Liana M. Şega, *Nonvanishing Cohomology and Classes
of Gorenstein Rings*, arXiv:math/0306001v2,
https://arxiv.org/abs/math/0306001v2.

Local source:
`references/items/arxiv/math-0306001v2/source/arxiv-source.tex`.
Lines 483–499 give A_alpha's relations and dimension; lines 1011–1018
give the quotient and basis of V from which (2) follows; lines 1073–1080
state its Hilbert function and linear resolution. The complete linear
resolution of U is at lines 542–578. The source's assertion about V's
linear resolution is retained at its literature status; it was not
independently audited here.

A small discovery probe over Q, alpha=2, used native qpa-rust 0.2.1 after
the required preflight. It suggested the linearity statement, but no
bounded output is used as evidence for the conclusion. The explicit ring
and module isomorphisms above give the all-degree proof. No new data/
artifacts or computational certificates are asserted.
