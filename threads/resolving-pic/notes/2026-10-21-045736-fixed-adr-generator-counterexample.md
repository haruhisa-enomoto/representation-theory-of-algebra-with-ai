# The explicit approximated ADR generator can have a singular quotient simple

Date: 2026-10-21T04:57:36+09:00
Agent: /root/tensor_goodness
Status: `proved/agent`; not independently audited or owner-checked.
Scope: a counterexample over every field, hence to the universal Artin claim.
No novelty claim. The construction is symbolic; no computation package was used.

## Statement and scope

Let C be a contravariantly finite resolving category over an Artin algebra A,
with core add T, and choose minimal special approximations C_Y->Y. The
explicit ordinary-resolution generator is

    E_ADR = T direct-sum direct-sum_(s=1)^ell C_(A/J^s),
    J=rad A,  J^ell=0.

It need not satisfy the sufficient condition that every simple of

    Gamma/Gamma e Gamma,       Gamma=End_A(E_ADR)^op,

has finite Gamma-projective dimension, where e selects the ambient
projectives. This fails already for C=mod A, so that C_Y=Y and
T=DA. In particular the ordinary ADR object with DA adjoined is not
always an Auslander generator.

Below A is a ten-dimensional algebra with three simples and Loewy length
four. A specific simple of the displayed quotient has infinite projective
dimension. The example does not refute PIC: C=mod A has three projectives
and three injectives. It also does not rule out finite selective enlargement
of E_ADR. The counterexample refutes the fixed explicit recipe itself.

## The triangular algebra

Fix any field k and let D=Hom_k(-,k). Put

    R=k[t]/(t^2).

Let Lambda be the Kronecker algebra. We use finite left modules as
representations of two arrows alpha,beta:1->2. Its indecomposable
projectives and injectives are

    P_1=(k -> k^2),       alpha(1)=(1,0), beta(1)=(0,1),
    P_2=(0 -> k),
    I_1=S_1=(k -> 0),
    I_2=(k^2 -> k),       alpha=first coordinate, beta=second coordinate.

Define the Lambda-R bimodule

    N=(R --(1,t)--> R),

with right R-action given by multiplication at both vertices. Let B=DN,
an R-Lambda bimodule, and set

    A = [ R  B      ]
        [ 0  Lambda ].                                    (1)

Thus dim_k A=2+4+4=10. An A-module is a triple

    (V,X,f),     V in mod R, X in mod Lambda,
    f:B tensor_Lambda X -> V.

A morphism to (V',X',f') is a pair (u,h) satisfying

    u f = f'(1_B tensor h).                               (2)

For convenience write underline X=(0,X,0).

The centralizer of multiplication by t on the two-dimensional space R is
R itself. A Lambda-endomorphism of N has equal components, because
alpha=1, and that common component commutes with t, because beta=t.
Consequently the right-action map is an isomorphism

    R -> End_Lambda(N).                                   (3)

In particular N is indecomposable.

The three indecomposable injectives of A are

    I=(DR,N,theta),       underline I_1,       underline I_2,

where

    theta:B tensor_Lambda N -> DR,
    theta(b tensor n)(r)=b(nr).                            (4)

These descriptions follow directly by dualizing the three right
projectives e_i A. The map theta is an isomorphism. Indeed, dualizing
it and using tensor-Hom adjunction identifies D theta with (3):

    D(B tensor_Lambda N) = Hom_Lambda(N,DB) = End_Lambda(N).

The description also gives

    End_A(I)=R.                                          (5)

Explicitly an endomorphism is determined by h in End_Lambda(N);
equation (2) and invertibility of theta determine u uniquely. If h is
right multiplication by r, the resulting u is multiplication by r on
DR. As R is commutative, there is no opposite-ring ambiguity in (5).

## All Loewy quotients of the ambient projectives

Let P_0^A=(R,0,0), and let

    P_i^A=(B tensor_Lambda P_i, P_i, 1),       i=1,2.

The notation 1 denotes the canonical evaluation identification of the
first component with B tensor_Lambda P_i. These are the indecomposable
projective A-modules.

Identify DR with R by the Frobenius functional taking the coefficient
of t. Under this identification B e_1=B e_2=R as left R-modules.
Right multiplication by alpha takes B e_2 to B e_1 by the identity;
right multiplication by beta is multiplication by t. If j=rad Lambda,
then j^2=0 and

    (B j)e_1=R,          (B j)e_2=0.

Since

    J=rad A = [ tR  B ]
              [ 0   j ],

its upper-right blocks in degrees two and three are respectively

    tB+Bj,       tBj.

Their components at the two old vertices are (R,tR) and (tR,0).
It follows that J^4=0 and J^3 is nonzero. More explicitly the radicals
of the three projectives have the following vertex components:

    P_0^A:   (R,0), (tR,0), 0;

    P_1^A:   (R,P_1), (R,rad P_1), (R,0), (tR,0), 0;

    P_2^A:   (R,P_2), (R,0), (tR,0), 0.

The structural maps in these submodules are inherited. Therefore the
nonrepeated Loewy quotients P_i^A/J^s P_i^A have the following list:

    from P_0^A:   (R/tR,0), P_0^A;

    from P_1^A:   underline S_1, underline P_1,
                  (R/tR,P_1,bar f_1), P_1^A;

    from P_2^A:   underline P_2,
                  (R/tR,P_2,bar f_2), P_2^A.             (6)

Here bar f_i is the canonical quotient of the structural map to R/tR.
Only the Lambda-components will be needed. They are always among

    0, P_1, P_2, S_1.                                   (7)

For an alternative concrete presentation, A is the bound quiver algebra
with vertices 0,1,2, loop t at 0, arrows alpha,beta:1->2 and gamma:2->0,
and relations

    t^2=0,        gamma beta=t gamma alpha.

Composition is written from right to left. A basis consists of the three
vertex idempotents and

    t, alpha, beta, gamma, t gamma, gamma alpha, t gamma alpha.

The nonhomogeneous relation is compatible with the radical computation:
gamma beta belongs to J^3. The triangular description (1), rather than
any computation from this optional quiver presentation, is used in the proof.

## Hom from I to the proposed generator

First,

    Hom_Lambda(N,P_1)=Hom_Lambda(N,P_2)=0.                 (8)

For P_2 this follows immediately from alpha_N=1. For P_1 write the
components of a map as h_1:R->k and h_2:R->k^2. The alpha condition
gives h_2=(h_1,0), while the beta condition gives

    (h_1(tn),0)=(0,h_1(n))

for every n. Hence both components are zero.

If Y=(V,X,f) has X equal to 0, P_1, or P_2, equations (2), (4), and
(8) show that

    Hom_A(I,Y)=0:                                        (9)

the old component h must vanish, and then u theta=0 forces u=0.

For an inflated Lambda-module underline X, the new component of a map
from I is zero and equation (2) is automatic. Thus

    Hom_A(I,underline X)=Hom_Lambda(N,X).                 (10)

Both Hom_Lambda(N,I_1) and Hom_Lambda(N,I_2) are free rank-one modules
over End_Lambda(N)=R, with the action by precomposition. Indeed,
Hom_Lambda(N,I_1)=DR. A map to I_2 is determined by a functional
g:R->k at vertex 2; its vertex-1 component is

    n |-> (g(n),g(tn)).

Hence that Hom module is also DR, which is free rank one over R.

Now put

    M_ADR=direct-sum_(s=1)^4 A/J^s,
    E=M_ADR direct-sum DA.                               (11)

Equations (6)-(10) show that Hom_A(I,E) is a finite free R-module:
all the ADR summands in (6) contribute zero except underline S_1,
which contributes DR; the injective summands contribute R, DR, DR.
Repeated summands in (11) merely repeat these free modules. In particular,
for every X in add E,

    Hom_A(I,X) is a finite free R-module.                 (12)

To justify the last statement without assuming the displayed ADR
quotients are basic, Hom_A(I,X) is a direct summand of a finite free
R-module. Finite projective modules over the local ring R are free.

The module I is not ambient projective: (9) says Hom_A(I,A)=0,
whereas a nonzero projective is a summand of A^m and has a nonzero
map to A. Also I cannot occur as a summand of M_ADR. Restricting to
the old Lambda vertices would make N a summand of a direct sum of
P_1,P_2,S_1, contrary to Krull-Schmidt and the fact that N is
indecomposable and is not isomorphic to any of those three modules.

## The singular quotient simple

Replace E by its basic version and write Gamma=End_A(E)^op. Let f be
the primitive idempotent for I, and e the sum of the primitive idempotents
for the ambient projectives. Then

    f Gamma f = End_A(I)^op = R.

Restriction f(-):mod Gamma->mod R is exact. For an indecomposable
Gamma-projective of the form Hom_A(E,X), X in add E, it gives

    f Hom_A(E,X)=Hom_A(I,X).

By (12), restriction therefore sends every finite Gamma-projective to a
finite projective R-module.

Let S_I be the simple Gamma-module at the vertex I. Since I is not an
ambient projective, e S_I=0, so S_I is a simple of Gamma/Gamma e Gamma.
Its corner restriction is

    f S_I=R/(t)=k.

The R-module k has infinite projective dimension. Its minimal resolution
is

    ... -> R --t--> R --t--> R -> k -> 0,

which is exact since ker(t)=(t)=im(t). All the nonzero differentials
land in the radical, so the minimal resolution never terminates.

If S_I had finite Gamma-projective dimension, exact restriction f(-)
would give a finite projective R-resolution of k, a contradiction.
Therefore

    pd_Gamma S_I = infinity.                             (13)

This proves the asserted failure of the quotient-simple condition for
the fixed E_ADR in the complete pair (mod A,inj A).

## What remains open after this counterexample

The explicit Loewy generator still gives its established ordinary
resolution bound, here at most three. The ambient algebra
End_A(M_ADR)^op still has finite global dimension by the ADR theorem.
The additional injective I creates the obstruction in (13); the fixed
recipe has no choice of approximation to alter, because C=mod A.

Finite selective enlargements are not excluded. For example, adjoining
an inflated regular simple underline R_1, where R_1=(k,k;1,0), breaks
the projective-preserving corner test:

    Hom_A(I,underline R_1)=Hom_Lambda(N,R_1)=k

as an R-module, with t acting by zero. No assertion is made here that
this single enlargement repairs all quotient simples or yields finite
global dimension. A construction of a universally sufficient finite
enlargement remains open.

## Provenance and handoff

The parent suggested looking at Kronecker regular modules in a
one-point extension or coextension. The constructing agent replaced
the new field vertex by the dual-number ring, so that the regular
module's endomorphism ring survives at an injective vertex. The exact
triangular algebra, the Loewy list, the Hom calculations, and the
restriction argument above were constructed by /root/tensor_goodness.

The restriction mechanism is the same elementary mechanism used in the
earlier Kronecker arbitrary-enlargement obstruction; the present algebra
and generator are new to this bounded investigation. All necessary
calculations are included above. No prior counterexample was audited,
and no literature novelty claim is made.

The constructing agent wrote the scratch proof; /root promoted it without
an independent mathematical audit. No data/ outputs were produced.

## Canonical implications

The fixed approximated Loewy generator in
[the ordinary-resolution theorem](2026-10-21-043127-loewy-ordinary-resolution-generators.md)
does not automatically satisfy
[the quotient-simple criterion](2026-10-21-043127-bounded-complex-presentation-and-full-euler-criterion.md),
even for the whole module category. Its ordinary resolution bound remains
valid. Existence of a suitable finite enlargement remains open.
