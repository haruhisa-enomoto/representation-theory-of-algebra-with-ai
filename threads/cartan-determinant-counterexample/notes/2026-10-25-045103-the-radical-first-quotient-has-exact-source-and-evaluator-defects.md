# The radical first quotient and its actual Hom defects

Date: 2026-10-25T04:51:03+09:00
Agent: /root/field_reductions
Coauthor construction: `/root` selected q0:B_b->rad P0;
`/root/graded_realization` independently developed the same generator
equations while constructing the new relative kernel. The equations
are retained here as joint constructing input, not an audit. Status:
`proved/agent` over Q, not independently audited or owner-checked.
The only scalar calculation is multiplication by the displayed inverse
Cartan columns.

## 1. Source, relations, and the actual first extension

Use the fixed repaired source R with coefficient ideal J_c, encoded
algebra T of dimension d=318351, diagonal x, and right generator y.
Write zeta for the unique right augmentation-socle vector, so

    {t in T:tx=ty=0}=k zeta.                            (1)

The elements 1,x,x^2 are independent, since x has at least three
distinct diagonal values. Put R0=rad P0. Its ordinary projective
cover is

    (a,b):P1^2->R0.

The kernel is the actual module J1+kc*+kd*, with

    J1(t)=(-J12(xt),J12(t))

at the terminal coefficient position and the corresponding row
vectors at the other vertices, and

    c*=(-J12(1),c),       d*=(-J12(y),d).                 (2)

The precise row notation in (2) means the map t->(-xt,t) across
the three coefficient positions. Its c*,d* actions are f,h.
This supplied kernel is J_(1-f)+A.

The first source for the present task is the actual nonsplit
extension

    0 -> S2_s -> K=B_b --q0--> R0 -> 0.                 (3)

Write a_N,b_N for its vertex-one generators and J_N for its
coefficient row. Its products are

    a_N J(t)=J_N(t),       b_N J(t)=J_N(xt),
    b_N c=J_N,2(1),       b_N d=J_N,2(y)+s,
    s rad R=0.                                         (4)

The quotient sends a_N,b_N to a,b and kills s. The kernel and
the ordinary module are the constructing input of
`2026-10-25-032359-the-current-first-action-kernel-has-a-full-attached-row-cover.md`.

For any target Y, a map R0->Y is determined by p=image(a) and
q=image(b) in Y_1, subject to the complete kernel equations

    q J(t)=p J(xt) for all t,
    q c=p J12(1),       q d=p J12(y).                    (5)

These are exactly the row and the two head relations in (2).
The calculations below use (5), rather than a dimension guess.

## 2. All maps R0 to the ordinary projectives

For target P0 write

    p=alpha a+beta b+J01(t),
    q=gamma a+delta b+J01(v).

The first equation in (5) gives

    gamma+(delta-alpha)x-beta x^2=0.

Independence of 1,x,x^2 implies beta=gamma=0 and delta=alpha.
The last two equations in (5) then give vx=vy=0. Consequently
all such maps have precisely the form

    a -> alpha a+J01(t),
    b -> alpha b+mu J01(zeta),
    alpha,mu in k,       t in T.                        (6)

For target P1, the possible directed parts of p,q are scalar
e1 terms. Their first equation in (5) compares a scalar multiple
of 1 with a scalar multiple of x, so both vanish. For target
P2 there is no directed vertex-one part in the first place.
In either case the complete maps are

    a -> J_(j1)(t),       b -> mu J_(j1)(zeta).           (7)

Thus the exact projective-target row is

    Hom(R0,R)=(d+2,d+1,d+1).                             (8)

The two generators may independently map to the path generator
of Z: all equations (5) vanish there. Since S2 has zero vertex-one
component, there is no map to S2. Hence

    h(R0,Z)=2,       h(R0,S2)=0.                         (9)

## 3. Indecomposability and the quotient's categorical radicality

The same calculation with target R0 gives (6), with its coefficient
vectors in R0. The scalar alpha acts on both ordinary S1 tops
as alpha times the identity. The alpha-zero maps have image in
the coefficient row and kill that row: its vectors are generated
by a J(t), and their images are p J(t)=0. The product of two
such maps is therefore zero. In particular

    End_R(R0)=k id + V,       dim V=d+1,       V^2=0.     (10)

This is a split-local algebra. Thus R0 is split indecomposable;
indecomposability has not been inferred merely from (3).

Now solve (5) in target B_b. The first two equations again force

    p=alpha a_N+J_N,1(t),
    q=alpha b_N+J_N,1(v),       vx=0.

The d equation, using (4), is

    alpha s+J_N,2(vy)=0.

The extra s line is independent of the coefficient row, so
alpha=0 and vy=0. By (1), v=mu zeta. Therefore

    Hom_R(R0,B_b):
       a -> J_N,1(t),       b -> mu J_N,1(zeta),
    h(R0,B_b)=d+1.                                      (11)

Composition with q0 identifies the space (11) exactly with V
in (10). It follows directly that q0 is categorically radical:
for every g:R0->B_b, q0g belongs to rad End_R(R0), and
1-q0g is invertible. In particular q0 has no section, giving
an actual nonsplitting proof for (3).

Every map in (11) factors through the single retained inflated
P1. The lift and its second map are

    R0 -> P1,       a->J11(t), b->mu J11(zeta),
    P1 -> B_b,      e1->a_N.                            (12)

Equations (5) verify the lift, and (4) verifies its composite.
This is stronger than an abstract stable-Hom vanishing: the
projective and the actual lift are specified.

## 4. Full evaluators and their remaining loop space

For any nonzero finite right R-module D define

    M_D=Hom_k(D,S2_s),       B_D=R semidirect M_D,
    E_D=B_b(first)+D(second),
    (u,v)theta=(theta(v),0).

Its image, annihilator, and quotient are actual modules:

    E_D M_D=S2_s,       ann E_D=B_b,
    E_D/E_D M_D=R0+D.                                   (13)

The rank-one evaluation equations give every endomorphism the
unique form

    lambda id + [alpha q0, beta; 0,0],
    alpha:R0->B_b,       beta:D->B_b.                    (14)

In particular the scalar on the second D and on the image S2_s
is the same. The alpha-zero-operator block in (14) is controlled
by (11). Since alpha kills the coefficient row and q0 alpha'
has coefficient image, alpha q0 alpha'=0. Thus the ideal of
zero-operator endomorphisms in (14) has cube zero: a product
of two has only the upper-right block alpha q0 beta', and a
third product is zero. Consequently End_(B_D)(E_D) is split local.
This also proves the localness conclusion directly in this source,
in agreement with Claim 123 and categorical radicality of q0.

The evaluator has nonzero ideal action, so it is distinct from
the inflated R,Z,S2. The latter are the same basic summands as
before. Thus R+Z+S2+E_D is an actual basic six-object source for
every nonzero D, including decomposable D.

The first block alpha q0 in (14) always factors through retained
P1 by (12). Products of two zero-operator endomorphisms also
factor through P1 for the same reason. Hence the actual remaining
evaluator loop quotient is

    Hom_R(D,B_b)/[R+Z+S2](D,B_b).                        (15)

To see both directions, an upper-right map in (14) factors through
an inflated retained object exactly when its D->B_b map does;
all paths through such an object have this form on the second
coordinate. Modulo these paths the first block is zero and so
are products of radical evaluator maps. Thus no additional
radical-square identifications are hidden in (15). This statement
does not claim that (15) vanishes for arbitrary D.

## 5. Exact defects and the new determinant equation

The fixed source-row Cartan matrix and its relevant inverse columns
are

    C_R=[d+1,d,d-1; d+2,d+1,d; d+4,d+3,d+1],
    C_R^(-1)(0,1,1)^tr=(2-d,d-3,2)^tr,
    C_R^(-1)(0,0,1)^tr=(-1,2,-1)^tr.

Taking the dot products with (8), and using (9), gives

    beta(R0)=2-3=-1,
    gamma(R0)=0-(-1)=1.                                 (16)

Also delta(B_b)=h(Z,B_b)-dim(B_b)_1+dim(B_b)_0=-1,
from its actual coefficient-zeta chain and dimension vector
(d,d+2,d+5). Therefore the general two-quotient determinant
formula, now with this new first source, is

    det End_(B_D)(R+Z+S2+E_D)
       =-[d-2+beta(D)+(d-1)gamma(D)].                    (17)

Its first-source contribution is d-2, not -1. A negative unit
requires the exact equation

    beta(D)+(d-1)gamma(D)=3-d.                           (18)

For example the previously constructed injective domains have
beta(D)=gamma(D)=0 by their actual Hom vanishing, so they give
determinant -(d-2) in this new source, a nonunit. Equation (17)
does not classify other domains or establish finite global
dimension for any choice satisfying (18). The remaining
obligations are the actual second-domain loop space (15) and
the changed relative approximations, assigned separately.

Source provenance: frozen scratch SHA256 `7f7b110ff940207f5cc3b94ae12bba4acab5cedeaa907e0a23b2ca7c75c796d7` before date and reference normalization.
