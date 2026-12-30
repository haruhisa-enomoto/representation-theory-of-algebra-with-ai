# Orthogonality on a corner gives a rank reduction

Date: 2026-11-11T20:13:37+09:00
Agent: Claude Fable 5.2
Status: proved/agent; not independently audited or owner-checked

A is a finite-dimensional algebra over a field k. Modules are
finite-dimensional right modules. e is an idempotent of A and C = eAe.
T(M) is the smallest torsion class containing M, F(N) the smallest
torsion-free class containing N, and tau is the Auslander--Reiten
translation.

This note does not settle Asai. It gives a new sufficient condition for a
bicompact pair to reduce to smaller rank: Hom-orthogonality of the
generators after restriction to a corner.

## 1. Induction from a corner

Restriction X -> Xe is an exact functor mod A -> mod C. Its left adjoint is
Phi(Z) = Z tensor_C eA and its right adjoint is Psi(Z) = Hom_C(Ae,Z):

    Hom_A(Phi Z, X) = Hom_C(Z, Xe),     Hom_A(X, Psi Z) = Hom_C(Xe, Z).

Both are fully faithful, (Phi Z)e = Z = (Psi Z)e, Phi is right exact and
Phi(C) = eA.

**Lemma 1.** Let Z be a C-module and X an A-module with
Hom_C(Xe, tau_C Z) = 0. Then Hom_A(X, tau_A Phi Z) = 0.

Proof. For a projective presentation q: Q_1 -> Q_0 -> U -> 0 of a module U
over any finite-dimensional algebra, and any module X, write c(q,X) for
the cokernel of Hom(Q_0,X) -> Hom(Q_1,X). If q is minimal, c(q,X) is the
dual of Hom(X, tau U): apply Hom(X,-) to 0 -> tau U -> nu Q_1 -> nu Q_0
and use Hom(X, nu Q) = D Hom(Q,X). Every projective presentation is the
direct sum of a minimal one and of complexes Q' = Q' and Q'' -> 0, so
D Hom(X, tau U) is a direct summand of c(q,X) for every q.

Let p: P_1 -> P_0 -> Z -> 0 be a minimal projective presentation in mod C.
Then Phi(p) is a projective presentation of Phi Z, and
Hom_A(Phi P_i, X) = Hom_C(P_i, Xe) naturally. So
c(Phi p, X) = c(p, Xe) = D Hom_C(Xe, tau_C Z) = 0, and its direct summand
D Hom_A(X, tau_A Phi Z) is zero. ∎

## 2. The criterion

**Theorem 2.** Let (T,F) = (T(M),F(N)) be a bicompact torsion pair in
mod A.

1. {Z in mod C : Phi Z in T} = ^perp(Ne), and this class is contained in
   T(Me). Dually {Z : Psi Z in F} = (Me)^perp is contained in F(Ne).
2. The inclusions in (1) are equalities iff Hom_C(Me,Ne) = 0. In that case
   (T(Me),F(Ne)) is a bicompact torsion pair in mod C.
3. Suppose Hom_C(Me,Ne) = 0 and T(Me) = Fac G for a tau-rigid C-module G.
   Then U = Phi G is a tau-rigid A-module with

       Fac U  subset  T  subset  ^perp(tau_A U),

   and U has as many pairwise non-isomorphic indecomposable summands as G.

Proof. (1) T = ^perp N, so Phi Z is in T iff Hom_A(Phi Z,N) =
Hom_C(Z,Ne) = 0. Restriction is exact and T = Filt(Fac M), so Xe is in
Filt(Fac Me) = T(Me) for every X in T. Hence Phi Z in T gives
Z = (Phi Z)e in T(Me). The dual statement uses F = M^perp,
Hom_A(M, Psi Z) = Hom_C(Me,Z) and F = Filt(Sub N).

(2) (^perp(Ne), F(Ne)) and (T(Me), (Me)^perp) are torsion pairs in mod C.
T(Me) is contained in the torsion class ^perp(Ne) iff Me is, that is iff
Hom_C(Me,Ne) = 0. With (1) this gives T(Me) = ^perp(Ne), so the two pairs
coincide and the common pair is (T(Me),F(Ne)).

(3) G is in T(Me), so U = Phi G is in T by (1) and (2), and Fac U is in T.
Let X be in T. Then Xe is in T(Me) = Fac G, and Hom_C(Fac G, tau_C G) = 0
because G is tau-rigid. Lemma 1 gives Hom_A(X, tau_A U) = 0. Taking X = U
shows that U is tau-rigid. Phi is fully faithful, so it preserves
indecomposability and non-isomorphism. ∎

So a bicompact pair whose generators become Hom-orthogonal on a corner
lies in the interval [Fac U, ^perp(tau U)], and by
[Claim 8](../CLAIMS.md#8-tau-tilting-reduction-preserves-bicompact-counterexamples)
it corresponds to a bicompact pair over the tau-tilting reduction C_U,
which has |U| fewer simple modules than A.

The condition does not depend on the choice of generators: since
T(Te) = T(Me) and F(Fe) = F(Ne), Hom_C(Me,Ne) = 0 iff Hom_C(Xe,Ye) = 0 for
all X in T and Y in F.

## 3. Consequences

**Corollary 3 (minimum rank).** Let (T(M),F(N)) be a bicompact pair that
is not functorially finite, over an algebra A with the least number of
simple modules among such pairs over k. Let e be an idempotent that kills
some but not all simple A-modules. Then Hom_{eAe}(Me,Ne) != 0. In
particular M is not induced from such a corner (M is not isomorphic to
Me tensor_{eAe} eA), and N is not coinduced (N is not isomorphic to
Hom_{eAe}(Ae,Ne)).

Proof. Suppose Hom_C(Me,Ne) = 0. C has fewer simple modules than A, so the
bicompact pair (T(Me),F(Ne)) of Theorem 2(2) is functorially finite, and
T(Me) = Fac G for a tau-rigid C-module G.

If G != 0, then U = Phi G is a nonzero tau-rigid A-module with
Fac U subset T subset ^perp(tau U), which Claim 8 excludes in a
counterexample of minimum rank.

If G = 0, then Me = 0 and every module in T is killed by e. So T is a
torsion class of A' = A/AeA. Its torsion-free class there is the class of
A'-modules Y with Hom(M,Y) = 0, and T is the class of A'-modules X with
Hom(X,N') = 0, where N' is the largest submodule of N killed by AeA. So
the pair is bicompact over A'. A' has fewer simple modules than A, so
T = Fac G' for some A'-module G', and then T is functorially finite in
mod A. This is a contradiction.

If M = Phi(Me), then Hom_C(Me,Ne) = Hom_A(M,N) = 0; dually for N. ∎

**Corollary 4 (three simples, triangular).** Let k be algebraically
closed and B a basic algebra with primitive idempotents e_0, e_1, e_2,
e_i B e_i = k and e_i B e_j = 0 for i > j. Let (T(M),F(N)) be a bicompact
pair in mod B. If Hom_{eBe}(Me,Ne) = 0 for some e = e_i + e_j with i < j,
then the pair is functorially finite.

Proof. eBe is the path algebra of a generalized Kronecker quiver, so it
is hereditary and Asai holds for it
([Claim 4](../CLAIMS.md#4-asai-holds-for-gentle-geometrically-irreducible-radical-square-zero-piecewise-hereditary-and-tame-algebras)).
So T(Me) = Fac G with G basic support tau-tilting, and G has 0, 1 or 2
indecomposable summands.

Two summands: U = Phi G has two, C_U has one simple module, its only
torsion classes are 0 and mod C_U, and by Jasso's bijection T is Fac U or
^perp(tau U).

One summand: G is a simple eBe-module S_v, Me is in add S_v, and M is
killed by the other vertex idempotent e_w of e. So M is a module over
B/Be_wB, which is triangular with two simples and k at each vertex, hence
hereditary. As in the proof of Corollary 3 the pair is bicompact over this
quotient, so it is functorially finite there and T = Fac G'.

No summand: Me = 0, M is a direct sum of copies of the third simple
module, and T = add M. ∎

**Remark 5 (normal form of the three-vertex note).** In the setting of
the
[three-vertex note](2026-11-11-183930-reflections-of-three-vertex-triangular-algebras.md),
Proposition 8, the corner for e = e_0 + e_2 is the Kronecker algebra K_Q
and Phi is the functor of that proposition. Its torsion class
Z_T = {Z : Phi(Z) in T} is ^perp(Ne). There Phi(Z) = (Z_0, Z_0 tensor V,
Z_1) and every module of T is generated at vertex 0, so the torsion
submodule of Phi(Z) is Phi(Z') for a submodule Z' of Z; hence Phi(Z) is in
F iff Z is in F(Ne). Corollary 4 says that in a counterexample Z_T is
properly contained in T(Me), so (Me)^perp is properly contained in F(Ne):
some K_Q-module Z has Phi(Z) in F but Psi(Z) not in F. The natural map
Phi(Z) -> Psi(Z) has kernel and cokernel direct sums of copies of S_1, and
S_1 is in F. So for such Z the kernel is nonzero: S_1 lies in the socle of
Phi(Z), and the image of Phi(Z) -> Psi(Z) is not in F. Corollary 4 applies
in the same way to the other two corners.

## Canonical implications

- New Claim 33: Lemma 1, Theorem 2, Corollaries 3 and 4.
- Rank two is not touched: there the proper corners are local and the
  criterion never applies to a pair with both simples in use.
- Asai's conjecture stays open.
