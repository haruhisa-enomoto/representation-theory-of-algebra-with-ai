# Bicompact pairs under finite graded covers

Date: 2026-11-11T02:08:15+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

All modules are finite-dimensional right modules. The first theorem works
over every field and for every finite grading group, without a restriction
on its order in the field.

## The cover and the transfer theorem

Let A be a finite-dimensional algebra graded by a finite group G, with
1_A in the identity component. Define the finite-dimensional algebra

    B = { (b_(g,h)) in Mat_G(A) : b_(g,h) in A_(g^(-1)h) }.

Its multiplication is ordinary matrix multiplication using multiplication
in A, and dim B=|G| dim A. A right B-module is the same thing as a
G-graded right A-module. Write F:mod B->mod A for forgetting the grading
and P:mod A->mod B for pull-up, defined by

    (PX)_g = X,       x in (PX)_g acts by a_d into (PX)_(gd)
                      using the original A-action on X.

For s in G, the left grading shift Y^(s) has (Y^(s))_g=Y_(s^(-1)g).

**Theorem.** Suppose (T_A(M),F_A(N)) is a torsion pair and both M and N
are gradable for this G-grading. Then

    (T_B(PM), F_B(PN))
      = (F^(-1)(T_A(M)), F^(-1)(F_A(N)))             (1)

is a bicompact torsion pair. Its torsion class is functorially finite
if and only if T_A(M) is functorially finite.

In particular a bicompact counterexample with gradable generators lifts
to a bicompact counterexample over B. The theorem does not assert that
every bicompact pair over B descends to A.

## Exact functor identities

Both F and P are exact. Degreewise projection and inclusion give natural
isomorphisms

    Hom_B(PX,Y) = Hom_A(X,FY),
    Hom_B(Y,PX) = Hom_A(FY,X).                       (2)

For example a map PX->Y consists of maps X->Y_g. Their sum is an
A-linear map X->FY, and its degreewise components recover the original
graded map. The other adjunction is dual.

There is a graded decomposition

    PFY = direct-sum_(s in G) Y^(s).                (3)

At degree g, decompose FY as the sum of its original components Y_h.
The summand indexed by s is the component with h=s^(-1)g. This indexing
is preserved by the action of a_d, since both degrees are multiplied
on the right by d. In particular Y is a direct summand of PFY.

For arbitrary X there is an A-linear epimorphism

    FPX -> X,       (x_g)_g |-> sum_g x_g.          (4)

No division by |G| is used. Finally, if X is gradable, apply (3) to a
chosen graded lift and forget degrees to obtain

    FPX isomorphic to X^|G|.                       (5)

These identities are the complete functorial input to the proof.

## Proof of bicompactness

Put T=T_A(M), F_0=F_A(N). By (5), FPM is a sum of copies of M. Exactness
of F implies

    T_B(PM) subset F^(-1)(T).

Conversely, if FY belongs to T=Filt Fac M, exactness of P puts PFY in
T_B(PM). Its direct summand Y belongs there by (3). This proves equality.
The dual argument, using N and closure under submodules and extensions,
gives

    F_B(PN) = F^(-1)(F_0).

By the first adjunction in (2),

    T_B(PM)^perp = (PM)^perp
                = F^(-1)(M^perp)
                = F^(-1)(F_0).

This identifies the two generated classes as a torsion pair and proves
(1). In particular the argument does not assume that a torsion radical
commutes with forgetting the grading; that conclusion follows from (1).

## Proof of preservation and reflection of functorial finiteness

First suppose T=Fac C for a finite module C in T. Exactness of P and
C in Filt Fac M imply PC in T_B(PM). If Y belongs to that class, then
FY is a quotient of some C^r. Apply P, then project from PFY onto its
summand Y in (3). This proves

    T_B(PM) = Fac(PC).

Conversely suppose T_B(PM)=Fac Q. Then FQ belongs to T by (1). For
X in T, exactness gives PX in T_B(PM), so PX is a quotient of Q^r for
some r. Apply F and then the epimorphism (4). We obtain a surjection
(FQ)^r->X, and hence

    T = Fac(FQ).

A torsion class of finite modules is functorially finite exactly when
it has the form Fac of one finite module. These two equalities prove
both implications, with explicit finite generators. Neither averaging
nor a separability argument is involved.

## Cyclic covers of an integer grading

Now let k be algebraically closed and A split basic with a Z-grading
whose primitive idempotents have degree zero. For every positive integer
m, collect degrees modulo m and form the above cover B_m for G=Z/mZ.
Every canonical label of a bicompact pair is gradable for the integer
grading, by the open-orbit gradability input in Claim 172. Reducing these
gradings modulo m gives finite gradable generators on both sides.

**Corollary.** Every bicompact pair over A lifts by (1) to a bicompact
pair over B_m, with the same functorial-finiteness status, for every m.
Consequently Asai's conjecture for B_m implies Asai's conjecture for A.
This remains true when the characteristic divides m.

This is a one-way reduction between the assertions for the two algebras.
It gives no descent theorem for arbitrary pairs over the cover.

## Large directed girth for positive gradings

Assume additionally that A is positively graded, A_0 is the product of
the simple vertex fields, and A has at least one arrow. Choose a
homogeneous basis of rad A/(rad A)^2, and let w be the largest degree
of these arrows. All arrow degrees are positive.

The quiver of B_m has vertices (i,r), r in Z/mZ, and an arrow of degree d
from (i,r) to (j,r+d) for each corresponding arrow i->j of A. Indeed
rad B_m is the cover of rad A: this ideal is nilpotent, and its quotient
is k^(m n), where n is the number of simples of A. Its square is the
cover of (rad A)^2, giving the stated arrow spaces.

An oriented cycle of length l in this quiver has positive total degree
at most w l and congruent to zero modulo m. Therefore

    l >= ceil(m/w).                                (6)

Here girth means the length of a shortest oriented cycle in the quiver,
whether or not its path survives the relations. Thus B_m has arbitrarily
large directed girth as m increases (or no oriented cycles at all).
For m>w it has no loops. If A is generated in degrees zero and one,
the lower bound is m.

If such a positively graded A were an Asai counterexample, the preceding
corollary would give counterexamples over all these B_m. Their dimensions
and numbers of simples grow with m, so this is not a reduction to a fixed
rank or a fixed-dimensional algebra. For the trivial grading B_m is just
a product of copies of A; a grading must carry additional information
to make the reduction useful.

## Canonical implications

Finite graded covers preserve bicompactness and preserve and reflect
functorial finiteness for the lifted pairs with gradable generators.
For integer-graded algebras the gradability condition is automatic for
canonical generators, by Claim 172. Positive gradings allow a
counterexample to be spread over quivers of arbitrarily large directed
girth, without a characteristic restriction.

No general existence of a useful grading is proved. Nor is Asai proved
for the covering algebras. The full network goal remains open.
