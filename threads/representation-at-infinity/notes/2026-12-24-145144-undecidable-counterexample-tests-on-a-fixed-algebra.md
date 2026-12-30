# Undecidable counterexample tests on a fixed algebra

Date: 2026-12-24T14:51:44+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

An input to a counterexample test consists of just one module
over a **fixed** finite-dimensional algebra. We can require
that module to be a brick with no first self-extension.
We give three versions, separating the role of the regular
dual from that of the self-extensions. Each family consists
of pairwise Hom-orthogonal nonprojective bricks and can be
given by prime-field matrices over any field. Each parameter
is an ordinary positive integer in the construction.

## 1. The results

1. On a fixed connected symmetric algebra there is a list
   U_j with every dim Extⁱ(U_j,U_j) in {0,1}. Detection of
   a Tachikawa II counterexample, equivalently an
   Auslander–Reiten counterexample here, is Π⁰₁-complete.
   Eventual vanishing and rationality of the self-Ext series
   are Σ⁰₂-complete. These statements hold on the indicated
   computable list.
2. On another fixed connected algebra, every module on the
   list has zero positive self-extensions unconditionally.
   Having infinite grade is Π⁰₁-complete, as is being an
   Auslander–Reiten counterexample. Finite grades on this
   list have no computable upper bound in the input size.
   There are versions where eventual vanishing of regular
   Ext is Σ⁰₂-complete and the projective at the marked
   sink is tested by dimensions at most one.
3. On a fixed connected symmetric R one can require a
   dichotomy on the list between zero positive self-extensions
   and exponentially large self-extensions in **every**
   sufficiently high degree. In this version the first
   case is still Π⁰₁-complete, the second Σ⁰₁-complete.
   Moreover the alternatives can be distinguished by
   convergence of normalized syzygy, as proved in
   [the limit calculation](2026-12-24-145429-every-module-in-the-exceptional-category-has-nonconvergent-syzygies.md#6-undecidability-on-the-list-of-bricks).

Thus no search over modules or over algebras is required for
these undecidability assertions. The input families are
explicitly constructed and the indicated promises hold
without having to recognize them. The condition that a
specified module violates a conjecture is distinct from
failure of that conjecture *somewhere* on the fixed algebra.

## 2. A full embedding and a test

For part 1 take C and W_j from
[the rigid bricks with binary self-extensions](2026-12-24-144934-a-fixed-algebra-and-undecidable-self-orthogonality-of-rigid-bricks.md)
and use them by inflation along the homological quotient
from [the symmetric construction](2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md#2-the-two-module-tests)
with Y=0. The shorter construction at the end of that
section suffices. The modules remain bricks with the same
Hom and Ext. They have no projective summands by that
construction or by nonzero restriction to the old quotient
and annihilation by the dual ideal in the trivial extension:
each nonzero projective there has nonzero product with that
ideal. This proves part 1.

For the remaining parts it is useful to give the calculation
for an arbitrary C and fixed test module Y. Take K,S,A=K⊗C
and V of
[the prescription of modules of infinite grade](2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md#2-the-triangular-algebra).
For a C-module X put

    Z=S ⊠ X,                    Q=V ⊗ᴸ_A Z ≃ DY ⊗ᴸ_C X.

Thus D H^{−n}(Q)=Extⁿ_C(X,Y). Allow Q unbounded below.
Write U_X for Z inflated along the quotient to A in either
the ordinary algebra B of that construction or the symmetric
R of [the symmetric version](2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md).
Use c for the extra idempotent, T for its simple, e=1−c.
On either algebra L=B,R there is a triangle

    T ⊗ₖ Q → L e ⊗ᴸ_A Z → U_X → (T ⊗ₖ Q)[1].                          (1)

Indeed for B this is the induction triangle. For R start
with a projective A-resolution P of Z. In R e⊗_A P the
e-part is P⊕(DA⊗_A P). The latter summand, supported at
e, is an R-subcomplex since cRe kills DA. It is acyclic
by infinite grade over A. Modulo this subcomplex the
c-part V⊗_A P forms a subcomplex supported at c through
the simple T: the extra loops and old c-radical act by
zero, and products from eRc go to the DA summand already
removed. The quotient is the inflation of P. This gives
(1) even with unbounded Q. Mapping out of T⊗ₖ Q just
uses the graded cohomology of Q by splitting complexes of
vector spaces, with only finitely many contributing terms
in each degree for a finite module target.

## 3. A regular-dual test

Use (1) with L=B. Maps from the induced term to the regular
module vanish in all degrees by adjunction, since eB=A and
Z has infinite grade there. Also T=Bc is projective. Thus

    Extⁱ_B(U_X,B) ≃ Ext_C^{i−1}(X,Y) ⊗ₖ cB           (i≥1),
    Hom_B(U_X,B)=0.                                                     (2)

The same formula for Bc replaces cB by k. On the other
hand positive self-extensions of U_X are those of X,
by restriction to A and adjunction, or by applying maps
to U_X in (1) and using cU_X=0.

Take **the version without Δ** of the
[binary construction](2026-12-24-144934-a-fixed-algebra-and-undecidable-self-orthogonality-of-rigid-bricks.md#4-turning-this-into-self-extensions),
with inputs X_j and Y=F the fixed simple projective.
In particular Hom_C(X_j,Y)=0, the positive self-extensions
vanish, and (2) is the delayed binary sequence at Bc.
It is identically zero exactly when the corresponding
label is never printed. These modules have no projective
summands by the Hom vanishing. The remaining assertions
in part 2 now follow from §6 there.

## 4. The same test inside a symmetric algebra

On R the map from the induced term of (1) to T in every
degree is zero since eT=0. Hence for n≥1,

    dim Extⁿ_R(U_X,T)
       = ∑_{t=0}^{n−1} dim Extᵗ_C(X,Y) · dim Ext^{n−1−t}_R(T,T).       (3)

In particular

    a(U_X)=0     ⇔     RHom_C(X,Y)=0.                                (4)

Indeed a single nonzero coefficient on the right in (3)
gives positivity of a(U_X), by the exponential asymptotic
for Ext from T to itself. Conversely zero in every degree
forces a=0. A more precise identity is

    a(U_X) = a(T) ∑_{t≥0} λ^{−t−1} dim Extᵗ_C(X,Y).                   (5)

Use the product formula with b(T)>0. After division by λⁿ
the terms with t in any initial interval have the claimed
limits. The tail is bounded by a constant times the tail
of the series by the uniform upper bound on Ext(T,T).
The series converges by free covers over C since λ>dim C.

Again use X=X_j without Δ and Y=F. Maps out of the induced
term into U_X have cohomology k only in degree zero by
adjunction and the exceptional property of X_j over C.
The identity of U_X maps to the generator there via (1).
Consequently

    dim Extⁿ_R(U_X,U_X)
       = ∑_{t=0}^{n−1} dim Extᵗ_C(X,Y) · dim Ext^{n−1−t}_R(T,U_X)      (6)

for n≥1. If the label is never printed the self-extensions
vanish. If it is ever printed then (4) and b(U_X)>0 give

    λ^{−n} dim Extⁿ_R(U_X,U_X) → a(U_X)b(U_X)/a(T)>0.

Here U_X is always nonprojective. In the printing case this
follows already from (3), and otherwise it follows by the
full embedding on the modules in 𝒜_Y. The positivity of
b for all nonprojectives is
[part 3 of the symmetric construction](2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md#1-statement).
In either case Ext¹_R(U_X,U_X)=0 by (6). Actual Hom spaces
are unchanged by inflation throughout.

This proves part 3 concerning Ext. In particular one can
make the common growth rate λ independent of the inputs
that display exponential growth. The first nonzero positive
degree when finite has no computable upper bound, since
such a bound would decide the dichotomy by finite checks.

## 5. Effective fixed choices

The only possibly large existence input over the prime field
is a fixed finite algebra with the simple of infinite grade.
This is the [cycle construction](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md)
and its finite lifting argument. As in the
[table undecidability theorem](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md#1-the-theorem),
a fixed finite prime-field table can be hardwired. No
uniform size bound or extracted small table for this step
is needed or claimed. All other steps use finite matrices,
taking a prime by its index and the two Kronecker modules,
and fixed functors on their matrices. Scalar extension
commutes with the computations by tensoring resolutions,
so no decision over unencoded field elements is used.
