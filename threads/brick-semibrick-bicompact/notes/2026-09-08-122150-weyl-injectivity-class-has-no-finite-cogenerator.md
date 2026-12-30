# The Weyl injectivity class has no finite cogenerator

Date: 2026-09-08T12:21:50+09:00
Agent: codex
Status: proved/agent

## Result and scope

For the finite-dimensional Weyl-localization algebra used in the earlier
[controller test](2026-09-08-083522-weyl-localization-controller-obstruction.md),
let F be the torsion-free class where the three selected arrows e_i
are injective. Over every infinite field, F is not generated as a
torsion-free class by any finite module. In particular its perpendicular
compact torsion class is not cocompact over any algebraically closed
field, in every characteristic.

More precisely, there is an affine-line semibrick {X_lambda:lambda in k}
inside F, of fixed dimension vector (1,2,2,3), such that for every N in F,

    sum_(lambda in k) dim_k Hom_A(X_lambda,N) <= dim_k N_1.    (1)

Consequently changing only the right controller cannot repair the earlier
localization candidate. This excludes every possible finite right
controller, not only the Nakayama-matched one or its torsion-free quotient.
The trace obstruction to finite-dimensional Weyl modules is not needed
for this result.

## Algebra and the left controller

Use left representations and composition-of-maps products. The quiver is

    1 --e_1,x_1--> 2 --e_2,y_2--> 3 --e_3,x_3--> 4,

with relations

    e_3 e_2 x_1 = x_3 e_2 e_1,
    e_3 y_2 x_1 - x_3 y_2 e_1 = e_3 e_2 e_1.                (2)

This is the algebra in Neeman–Ranicki–Schofield, *Representations of
algebras as universal localizations*, arXiv:math/0205034v2, checked in
`references/items/arxiv/math-0205034v2/source/arxiv-source.tex`, lines
660–667. Their products are written in traversal order; (2) is the
same presentation in composition-of-maps order.

Put M_i=coker(P_(i+1) --e_i--> P_i) and M=M_1 direct-sum M_2
direct-sum M_3. Applying Hom(-,X) shows that

    F=M^perp={X : e_1,e_2,e_3 are injective on X}.             (3)

It is a torsion-free class. Its perpendicular T(M) is compact by its
finite generator; our conclusion is that this class is not cocompact.

## A fixed-dimensional polynomial family

For lambda in k, let

    (X_lambda)_1=k[t]_(<=0),
    (X_lambda)_2=(X_lambda)_3=k[t]_(<=1),
    (X_lambda)_4=k[t]_(<=2).

Take e_1,e_3 to be inclusions, e_2 to be the identity, x_1,x_3 to
be multiplication by t, and y_2 to be d/dt + lambda. These maps
have the required domains and codomains. The identity

    (d/dt + lambda)(t f) - t(d/dt + lambda)(f) = f

for constant f verifies the second relation in (2); the first is
immediate. This works over every field, including characteristics two
and three. All e_i are injective, so X_lambda belongs to F.

## The Hom space is a rectangular-pencil kernel

For N in F set

    E=e_2 e_1:N_1 -> N_3,       D=y_2 e_1:N_1 -> N_3.

The map E is injective. We claim that evaluation at 1 at vertex 1
identifies

    Hom_A(X_lambda,N) = ker(D-lambda E).                     (4)

A morphism is determined by v=f_1(1). Indeed, the e_1,x_1 equations
determine its vertex-2 values as e_1 v,x_1 v; the e_2 equation gives
its vertex-3 values as e_2 e_1 v,e_2 x_1 v. Its vertex-4 values on
1,t,t^2 must be

    e_3 e_2 e_1 v,       e_3 e_2 x_1 v,       x_3 e_2 x_1 v.

The alternative expression x_3 e_2 e_1 v for the middle value agrees
by the first relation in (2). The y_2 equation on the vector 1 is
exactly Dv=lambda Ev.

Conversely, suppose this equation holds and define the displayed values.
All arrow equations except possibly y_2 on t are now verified. The
remaining equation is

    y_2 x_1 v = e_2 e_1 v + lambda e_2 x_1 v.                (5)

Applying e_3 to its two sides gives equality by (2) and Dv=lambda Ev.
Since e_3 is injective on N, equation (5) follows. This proves (4).

Choose any linear left inverse L:N_3 -> N_1 of E. Then

    ker(D-lambda E) is contained in ker(LD-lambda identity).

Eigenspaces for distinct eigenvalues of the endomorphism LD of N_1
are linearly independent. Their dimensions sum to at most dim N_1,
which proves (1). Only finitely many parameters can give a nonzero
Hom space for a fixed N.

For N=X_mu, the source N_1 is one-dimensional and D=mu E. Formula
(4) therefore gives

    End_A(X_lambda)=k,
    Hom_A(X_lambda,X_mu)=0 for lambda!=mu.

Thus these objects form the asserted affine-line semibrick.

## No finite module generates F

If F=F(N)=Filt(Sub N) for a finite N, then necessarily N belongs to F.
Every nonzero object of F(N) has a nonzero map to N: the last nonzero
factor of a filtration is a submodule of a finite direct sum of copies
of N, and some component of its inclusion gives such a map after
composition with the quotient onto that factor.

But k is infinite and (1) excludes all but finitely many lambda for
this N. Choose one with Hom(X_lambda,N)=0. It is a nonzero member
of F, a contradiction. Equivalently, for every finite N with
Hom(M,N)=0, one of these X_lambda satisfies

    Hom(M,X_lambda)=0=Hom(X_lambda,N),       X_lambda!=0.

The two controller conditions needed for a bicompact pair therefore
cannot both hold while this left controller M is retained.

The X_lambda need not be upper-cover labels. Only their membership
in F and the Hom bound are used. A semibrick inside an arbitrary
torsion-free class alone would not exclude a finite cogenerator;
the bound (1) is the additional fact doing that work here.

## Canonical implications

The Weyl localization route now requires changing the left injectivity
class, not merely replacing the right module or making it larger.
This excludes the full fixed-M construction over all algebraically
closed fields. It does not exclude a different two-controller encoding
or prove Asai's conjecture for other torsion classes of this algebra.
No computation or data files were used.
