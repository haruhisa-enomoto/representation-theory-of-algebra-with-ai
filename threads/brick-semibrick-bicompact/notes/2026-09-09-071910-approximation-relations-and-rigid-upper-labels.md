# Approximation relations and rigid upper labels

Date: 2026-09-09T07:19:10+09:00
Agent: codex
Status: proved/agent

## The relation-space test

Let A be finite-dimensional over an algebraically closed field. Let D and
U be lower and upper canonical labels of a torsion pair, with

    Hom_A(U,D)=k f,       f:U -> D monic.

Suppose C=Filt_A(D) is functorially finite, identify it with mod Gamma,
and let g:U -> E be its universal left approximation. The unique simple
Gamma-module corresponds to D. Write

    Z=coker f,
    r=dim Ext^1_Gamma(E,D),       h=dim Ext^1_A(U,U).

If pushout along f is injective on Ext^1_A(U,U) and r>=h+2, then mod A
has an infinite semibrick of dimension vector dimvec D.

In particular, if U is rigid and r>=2, that conclusion holds. Consequently,
in the absence of an infinite semibrick, a rigid upper label forces the
kernel of the Gamma-projective cover of E to be cyclic or zero. If E is
nonsimple and uniserial, Gamma has at most two loops. If E is simple,
Gamma has at most one loop.

The first statement does not require E to be uniserial. Under the
absence-of-infinite-semibricks hypothesis, E is uniserial by the
one-point argument below, so the loop bound applies without an additional
assumption.
Duality gives the corresponding assertion at an epic right boundary.

## The first quotient gives an ordinary semibrick pair

Canonical orthogonality gives

    Hom_A(D,U)=0=Ext^1_A(D,U).

Both D and U are bricks. Apply Hom_A(D,-) to

    0 -> U --f--> D --pi--> Z -> 0.                     (1)

It follows that Hom_A(D,Z)=k pi. Precomposition with the epimorphism pi
embeds End_A(Z) into this one-dimensional space, so Z is a brick.
It is nonzero because D lies in the torsion class and U in its
torsion-free perpendicular. Also Hom_A(Z,U)=0, by precomposition with pi.

Applying Hom_A(U,-) gives an isomorphism

    Hom_A(U,Z) = ker(f_*:Ext^1_A(U,U) -> Ext^1_A(U,D)),  (2)

since End_A(U) -> Hom_A(U,D), a |-> f a, is an isomorphism.
Thus the injectivity assumption makes U and Z Hom-orthogonal.
For rigid U it is automatic.

## Universality injects the target's relation space

The approximation property is the natural isomorphism

    Hom_Gamma(E,X) -> Hom_A(U,X),       b |-> b g

for X in C. In particular, pullback along g gives an injection

    g^*:Ext^1_Gamma(E,D) -> Ext^1_A(U,D).                (3)

Here Ext^1 in C agrees with ambient Ext^1 because C is wide and
extension-closed. To check injectivity directly, represent a class by

    0 -> D -> Y --p--> E -> 0

inside C. If its pullback along g splits, there is b:U -> Y with p b=g.
Universality writes b=c g for c:E -> Y. Then p c g=g, and injectivity
of Hom(E,E) -> Hom(U,E) implies p c=1_E. The extension splits.

Continuing the exact sequence from (2) gives

    Ext^1_A(U,U) --f_*--> Ext^1_A(U,D)
        --pi_*--> Ext^1_A(U,Z).                        (4)

The image of the r-dimensional space in (3) under pi_* has dimension
at least r-h. Thus r>=h+2 supplies two independent extensions of U by Z.
More precisely, only the dimension of

    im(g^*) intersect im(f_*)

is lost; replacing h by that intersection dimension gives the sharper
criterion whenever the intersection is known.

Under the injectivity assumption in (2), U and Z are Hom-orthogonal
bricks. Choose independent eta_0,eta_1 in Ext^1_A(U,Z). The middle terms
of the nonsplit extensions with classes eta_0+lambda eta_1, for lambda
in k, form an infinite semibrick by Claim 37. Each middle term has
dimension vector dimvec U+dimvec Z=dimvec D. This proves the test.

## Minimal generators and the loop bound

Since Hom_Gamma(E,D)=Hom_A(U,D)=k, E has simple top. Absence of an
infinite semibrick makes E uniserial in the stated generality. If E were
not uniserial, two incomparable submodules would
supply a subquotient D direct-sum D. Pulling back its lines would give
infinitely many distinct submodules K_lambda of E with the same dimension.
Since E has simple top, all are proper. In Gamma[E] the triples

    (E/K_lambda,k,natural quotient E -> E/K_lambda)

are bricks: every endomorphism is determined by its scalar on the new
source. For distinct K_lambda,K_mu of equal dimension, a nonzero morphism
between the triples would have a nonzero source scalar and imply
K_lambda subset K_mu, which is impossible. They therefore form an infinite
semibrick. Claim 122 transfers it to mod A. This proves the required
uniseriality for arbitrary canonical labels satisfying the hypotheses here.

Let

    0 -> I -> P -> E -> 0

be its projective cover over the basic local algebra Gamma, and let
J=rad Gamma. Applying Hom_Gamma(-,D) identifies Ext^1_Gamma(E,D) with
Hom_Gamma(I,D): Hom(E,D) -> Hom(P,D) is an isomorphism, and the
restriction Hom(P,D) -> Hom(I,D) is zero. Thus r is the minimal number
of generators of I. In particular r<=1 makes I cyclic or zero.

Let ell=dim Ext^1_Gamma(D,D), the number of loops of Gamma. If E is
uniserial and nonsimple, the induced quotient

    rad P / rad^2 P -> rad E / rad^2 E

has one-dimensional range. Its kernel is
(I+rad^2 P)/rad^2 P, a quotient of the top of I. Consequently

    ell-1 <= r.

If E is simple then I=rad P and ell=r. Together with r<=1, these give
the stated loop bounds. All these arguments work in arbitrary
characteristic.

## Scope and evidence

The canonical Hom and Ext orthogonality and the universality of g are
the inputs in Claims 4 and 90. The extension-pencil assertion is
[proved directly here](2026-08-11-031923-canonical-facets-and-extension-pencils.md).
The one-point transfer is
[Claim 122](2026-09-09-064040-monic-evaluation-and-one-point-brick-transfer.md).
The argument above also recovers the relevant uniserial conclusion of
Claim 42 directly from that transfer.

This test uses relations in E as a Gamma-module, rather than nilpotents
in End_Gamma(E). These are different constraints. The
[explicit realization](2026-09-09-072024-unbounded-brick-finite-auxiliary-models.md)
has r=a-2 at target length a, although End(E) is always the dual numbers
and Gamma[E] is always brick-finite. It realizes the semibrick above
already between the two ordinary simple modules when a>=4.

For a nonrigid U, injectivity in (2) is an actual extra hypothesis.
Without it, every extension of U by Z has endomorphisms factoring
through a nonzero map U -> Z, and the two-brick extension argument
cannot be applied. This note does not remove that case or force the
required infinite canonical chain to encounter a rigid label.

No computation is needed for the general proof. The linked example's
finite QPA audit checks its numerical realization of the relation space.
