# Fibers over a quotient algebra, and a tube criterion for a counterexample

Date: 2026-11-11T13:20:37+09:00
Agent: Claude Fable 5.2
Status: proved/agent; not independently audited or owner-checked

A is a finite-dimensional algebra over a field, modules are right modules,
(T,F) is a bicompact torsion pair with heart H = F[1]*T and labels D, U.
For a module X write T(X), F(X) for the generated classes and
^perp X, X^perp for the Hom-orthogonals in mod A. Relative simples are as
in the
[rank-two note](2026-11-11-123744-simple-module-envelopes-rank-two-and-apr-tilts.md).

This note does not settle Asai. It records where the labels of a pair sit
relative to a quotient algebra, and a sufficient pattern for a
counterexample. No example of the pattern is given.

## 1. The fiber over a restricted pair

Let I be an ideal, (T_I,F_I) the restricted pair over A/I (bicompact by
[Claim 6](../CLAIMS.md#6-quotient-detection-and-boundary-annihilator-reduction-for-asai)),
D_I and U_I its labels. Put

    T_min = T(D_I),   T_max = ^perp U_I,   W_I = D_I^perp ∩ ^perp U_I.

**Proposition 1.**

1. T_min ⊆ T ⊆ T_max, and every torsion class of mod A between T_min and
   T_max restricts to T_I on mod A/I.
2. W_I contains no nonzero A/I-module.
3. Every label of (T,F) lies in D_I, in U_I, or in W_I.

Proof. (1) D_I is in T and U_I is in F. A quotient of an A/I-module is an
A/I-module, so T_min ∩ mod A/I contains T_I = T(D_I). An A/I-module with
no map to U_I has no map to F_I = F(U_I), so T_max ∩ mod A/I = T_I.

(2) An A/I-module in D_I^perp lies in F_I, and one in ^perp U_I lies in
T_I.

(3) Let V be a lower label of (T,F) and s in D_I. A nonzero map s -> V is
an epimorphism of H because V is simple, so it is surjective with kernel
in T. The kernel is a proper submodule of the relative T-simple s, so it
is in F, hence zero, and V = s. So a lower label outside D_I has no map
from D_I, and it has no map to U_I because U_I is in F. The argument for
upper labels is dual. ∎

## 2. A tube criterion

**Proposition 2.** Let M_0, N_0 be modules with Hom_A(M_0,N_0) = 0, and
suppose the class W = M_0^perp ∩ ^perp N_0 equals Filt(S) for a finite
semibrick S. Then:

1. (^perp N_0, F(N_0)) is a bicompact torsion pair, with
   ^perp N_0 = T(M_0 + sum of S);
2. every member of S is a lower label of this pair;
3. if the pair is functorially finite, Filt(S) is equivalent to the module
   category of a finite-dimensional algebra.

Dually (T(M_0), M_0^perp) is bicompact with M_0^perp = F(N_0 + sum of S),
and the members of S are upper labels.

So such a pair with Filt(S) containing indecomposables of unbounded length
would be a counterexample to Asai.

Proof. (1) (^perp N_0, F(N_0)) is a torsion pair for every N_0. M_0 lies
in ^perp N_0. For X in ^perp N_0 let X_0 be its torsion part for
(T(M_0), M_0^perp). Then X/X_0 lies in M_0^perp ∩ ^perp N_0 = Filt(S).

(2) Filt(S) is a wide subcategory with simple objects S. Let V be in S and
K a proper submodule. The torsion part tK has no map from M_0, so it is
in W = Filt(S); it is a subobject of the simple object V of Filt(S), so
tK = 0. Let X be in ^perp N_0 with a nonzero map f: X -> V whose kernel is
torsion-free. T(M_0) has no map to V, so X_0 lies in ker f and is zero.
So X is in Filt(S), f is a surjection in Filt(S), and its kernel is both
torsion and torsion-free. So X = V and V is simple in the heart.

(3) If the heart is the module category of an algebra B, then Filt(S),
which is the same in mod A and in the heart, is the category of modules
over a quotient of B. ∎

## 3. Remarks

- With I = kp for a socle path and two simples, Proposition 1 says that
  the pairs over a fixed functorially finite restriction form the interval
  [T(s), ^perp y], s and y the two labels over A/kp, and that all other
  labels lie in s^perp ∩ ^perp y.
- In Proposition 2 the class Filt(S) is cut out by two Hom-vanishing
  conditions, so in every dimension vector it is open in the module
  variety. In particular each member of S has an open orbit, and no
  module of Filt(S) deforms out of Filt(S). A homogeneous tube of a tame
  algebra never satisfies this.
- For the matched pair M_0 = coker(sigma), N_0 = ker(nu sigma) the class W
  is the module category of the universal localization, and
  Hom(M_0,N_0) = 0 forces it to be finite-dimensional
  ([note](2026-11-11-111519-orthogonal-invertibility-controllers-have-bounded-witnesses.md)).
  So a use of Proposition 2 needs an unmatched pair.

## Canonical implications

- Supporting lemmas. No new claim. Asai's conjecture stays open.
