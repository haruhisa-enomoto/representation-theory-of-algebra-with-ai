# Socle deletion preserves the mixed trace obstruction

Date: 2026-09-14T01:59:21+09:00
Agent: /root
Status: proved/agent

Let A be a basic finite-dimensional algebra over any field k, and
let P be an indecomposable projective-injective left A-module.
Put S=soc P and B=A/S. The proof below includes the assertion
that S is a two-sided ideal. Write

    W=DA, I=tr_(Aop)(W,A), J=tr_A(W,A),
    K=D(A/I), U=W/K, Q_L=A/J.

These are the two trace defects used in
[the comparison-square calculation](2026-09-14-014106-the-trace-comparison-square-and-its-double-boundary.md).
For an algebra C and finite C-modules X,Y, use

    H_C(X,Y)=Hom_C(X,Y) / [proj C + inj C](X,Y),

where the denominator consists of maps factoring through finite
direct sums of projective or injective modules.

## 1. The transfer

The modules K and Q_L are B-modules, and inflation identifies

    H_B(K,Q_L) = H_A(K,Q_L).                         (1)

Choose decompositions W=P direct_sum W_0 and
A=P direct_sum A_0. They give decompositions

    U=P direct_sum U_0,  J=P direct_sum J_0,

and exact sequences of B-modules

    0 -> K -> W_0 -> U_0 -> 0,
    0 -> J_0 -> A_0 -> Q_L -> 0.                    (2)

Here W_0 is injective over B and A_0 is projective over B.

If Ext_A^1(W,A)=0, the double connecting maps of (2) give a
commutative square of vector spaces

    H_B(K,Q_L)  ---->  Ext_B^2(U_0,J_0)
        ||                    | inflation
        ||                    v
    H_A(K,Q_L)  ---->  Ext_A^2(U_0,J_0).

Both horizontal arrows are injective. The lower target identifies
with Ext_A^2(U,J), and the lower map is precisely the trace
double boundary, after that identification. Thus inflation is
injective on this particular subspace of Ext_B^2; no assertion
of injectivity on the whole second Ext group is made.

Neither (1) nor the decompositions require Ext vanishing. The
first-Ext assumption suffices for both horizontal injections.

## 2. The elementary deletion lemma, with left-module conventions

Write P=Ae for a primitive idempotent e. Since P is injective
and indecomposable, its socle S is simple and essential.
A map from P to a nonisomorphic indecomposable projective
annihilates S: otherwise it is monic by essentiality and splits
by injectivity of P, contradicting indecomposability of the target.
An endomorphism of P preserves S. Since A is basic, these facts
show that every left-module endomorphism of A preserves the
specified copy of S in A. In particular right multiplication
preserves S, so S is a two-sided ideal.

A finite left module X is annihilated by S exactly when it has
no summand isomorphic to P. Indeed, if sx!=0 for s in S and
x in X, then s=se and the map

    Ae -> X,       ae |-> aex

is nonzero on S. It is therefore monic and splits, making P a
summand of X. Conversely S acts nontrivially on P, since se=s.
This also proves that every summand of W or A other than the
specified P is a B-module.

This deletion argument is the left-module form of the elementary
argument in the earlier
[socle-deletion note](../../auslander-questions/notes/2026-09-12-060239-socle-deletion-preserves-relative-finiteness.md).
That note's relative-finiteness theorem is not used here.

## 3. Removing the split projective-injective terms

First observe the two ordinary orthogonalities

    Hom_A(K,P)=0,          Hom_A(P,Q_L)=0.            (3)

For the first, extend a map K->P across K->W, using injectivity
of P, and compose with P->A. Every map W->A kills K by its
evaluation-kernel definition, so the original map is zero.
For the second, lift a map P->Q_L across A->Q_L, using
projectivity of P. Every map P->A has image in J because P
belongs to add W. Its composite to Q_L is zero.

Since A is basic, each indecomposable injective occurs once
in W, so the displayed decomposition W=P direct_sum W_0 is
available. The first equality of (3) puts K inside W_0 and
gives U=P direct_sum (W_0/K). Also J contains the whole
specified P summand of A: the inclusion P->A is among the
maps defining the trace of W. Hence J=P direct_sum J_0 with
J_0=J intersect A_0, and Q_L=A_0/J_0. This proves (2).

The deletion lemma shows that W_0 and A_0 are B-modules;
their submodules and quotients in (2) are therefore B-modules
too. An A-projective module which is a B-module remains
projective over B, since Hom on B-modules is unchanged and
exactness is unchanged. The dual argument applies to an
A-injective B-module. This proves the required projectivity
of A_0 and injectivity of W_0.

## 4. Equality of the two factorization ideals

Let pi_0:A_0->Q_L and iota_0:K->W_0 be the maps of (2).
In Hom_A(K,Q_L), the ideal of maps through projectives and
injectives is

    pi_0 Hom_A(K,A_0) + Hom_A(W_0,Q_L) iota_0.       (4)

To see this, a factorization K->T->Q_L through an A-projective
T lifts through the epimorphism A_0->Q_L. A factorization
through an A-injective T extends across K->W_0. Conversely
the two displayed terms factor through the A-projective A_0
and the A-injective W_0.

Exactly the same proof works over B, since A_0 and W_0 retain
these properties and (2) remains exact. Inflation identifies
all the Hom spaces in (4). Thus the two factorization ideals
are identical, which proves (1). This proof does not assume
that A_0 generates all B-modules or that W_0 cogenerates them.

## 5. The detected second extensions survive

Assume Ext_A^1(W,A)=0. Taking summands gives
Ext_A^1(W_0,A_0)=0. Inflation on first extensions is injective:
a B-extension which splits over A also splits over B, since
the linearity conditions on maps between B-modules agree.
Consequently

    Ext_B^1(W_0,A_0)=0.                             (5)

Here is the double-boundary argument over either C=A or C=B.
Let alpha:U_0->K[1] and beta:Q_L->J_0[1] denote the
connecting morphisms of (2). The map

    Hom_C(K,Q_L) -> Ext_C^2(U_0,J_0),
    f |-> beta[1] f[1] alpha                         (6)

has kernel exactly (4). If (6) vanishes, then beta f is the
restriction of a class in Ext_C^1(W_0,J_0). Vanishing of
Ext_C^1(W_0,A_0) makes that class the boundary of a map
g:W_0->Q_L. Thus beta(f-g iota_0)=0, which means
f-g iota_0=pi_0 h for a map h:K->A_0. Conversely every map
of this form has zero double boundary. This proves both
injections without requiring Ext_C^2(W_0,A_0)=0.

Inflation preserves the two short exact sequences and their
Yoneda splices, so the square in section 1 commutes. Finally,
the summand P is projective in the first variable and injective
in the second; hence its removal from U and J induces the
claimed isomorphism Ext_A^2(U,J)=Ext_A^2(U_0,J_0).

## 6. The missing transfer of the Tachikawa hypothesis

The regular module and injective cogenerator of B are

    B ~= A_0 direct_sum (P/S),
    DB ~= W_0 direct_sum rad P                      (7)

as left A-modules. For the second equality, DB is the submodule
of W annihilated by S. Its part inside W_0 is all of W_0.
Inside P it is rad P: the simple bimodule S is annihilated
on the right by rad A, so S annihilates rad P, while it acts
nontrivially on the simple top quotient of P. If P is simple,
both P/S and rad P are zero.

Formula (7) specifies what was not transported. Even under
full Ext_A^{>0}(W,A)=0, first-Ext inflation gives only (5),
not all higher Ext_B(W_0,A_0). The desired hypothesis for B
also involves P/S and rad P, including the groups

    Ext_B^{>0}(W_0,P/S),
    Ext_B^{>0}(rad P,A_0),
    Ext_B^{>0}(rad P,P/S).

Their vanishing has not been established. Nor have the inherited
K,Q_L been identified with B's own canonical trace defects.
Thus (1) is an exact descent for the obstruction space, not
a descent of a Tachikawa counterexample to a smaller algebra.

## Canonical implications

The quotient by a projective-injective socle preserves the
particular trace-obstruction space and its detected second
extensions. This is stronger than merely retaining ordinary
Hom under inflation, and avoids assuming general higher-Ext
injectivity. Claim 10 records the transfer separately from
the trace formulas of Claim 4.

The universal proof still requires control of the additional
groups in (7), or a different argument forcing the original
evaluation kernel to vanish. No proof of Tachikawa I, new
counterexample, computation output, or novelty certification
is asserted here.
