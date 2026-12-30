Date: 2026-07-13 00:40 JST
Agent: claude
Type: proof

# Restriction along algebra quotients: proved fragments and a program

## Outcome

Toward the injectivity kernel of the signed forcing order (21:40/22:15
notes), a new structural direction with two fragments PROVED and a
precise program.  Let I be a two-sided ideal of A and identify
mod A/I with the full subcategory of I-killed modules (closed under
submodules, quotients, extensions).

FRAGMENT 1 (proved).  For X in mod A/I and (T,F) in PT(A):
  t_{T ∩ mod A/I}(X) = t_T(X)   and   r_{F ∩ mod A/I}(X) = r_F(X).
(The T-trace of an I-killed module is I-killed, and every A-submodule of
X in T is in T ∩ mod A/I, giving the first; every map X -> F-object has
I-killed image lying in F ∩ mod A/I, giving the second.)  Consequently
Theorem A's criterion for (T ∩ mod A/I, F ∩ mod A/I) over A/I is
inherited from (T,F), and

  res_I : PT(A) -> PT(A/I),  (T,F) |-> (T ∩ mod A/I, F ∩ mod A/I)

is a well-defined order-preserving map.

FRAGMENT 2 (proved).  T |-> T ∩ mod A/I is a surjective lattice
homomorphism L_Q(A) ->> L_Q(A/I).  (Meets are intersections; for joins,
a quotient X in mod A/I of Y1 + Y2 with Y_i in T_i is also a quotient of
Y1/IY1 + Y2/IY2 with Y_i/IY_i in T_i ∩ mod A/I; surjectivity holds
because every quotient-closed class of I-killed modules is
quotient-closed in mod A.)  Dually for L_S.

PROGRAM (the designated next attack).
 (a) Show res_I is surjective and a lattice homomorphism
     PT(A) ->> PT(A/I) (the meet/join mp-corrections must commute with
     restriction; the fixed-half and based-forcing machinery is the
     natural tool: e.g. compare Z0-middles over A and A/I via Theorem
     PHI's forcing rules, which involve only quotients, submodules and
     traces/rejects -- all compatible with mod A/I by Fragment 1).
 (b) Then ker(res_I) is a congruence Psi_I of PT(A).  For a boundary
     prime p_{+,N}: res_I identifies its endpoints iff N is not
     I-killed, and separates them iff N in mod A/I.  With I = rad^k
     this yields LOEWY MONOTONICITY: theta_{s,M} >= theta_{s',N}
     implies LL(M) <= LL(N) (choose k = LL(N)); in particular no mutual
     forcing between labels of different Loewy lengths, a large step
     toward the injectivity of (s, M) |-> theta_{s,M} and the
     length-monotonicity conjecture (22:15 note).
 (c) More broadly, {Psi_I : I ideal} is a supply of congruences of
     PT(A) indexed by the ideal lattice of A -- a functoriality
     statement of independent interest (compare the op-invariance
     thread's localization theorems for L_Q), and a candidate origin
     for the cross-forcing order: which signed labels survive res_I is
     read off from supports and Loewy data.

Status: Fragments 1-2 proved/agent (this note); (a)-(c) open, with (a)
the gateway.  No computation performed; the statement of (b) was checked
by hand on A3 linear with I = rad^2 (the restriction collapses exactly
the M[1,3]-labeled primes, matching the shoulder-order tables of the
22:00 note).

## Proposed ledger changes

- New row: quotient-restriction fragments (Fragment 1: trace/reject
  compatibility and well-definedness of res_I; Fragment 2: one-sided
  surjective lattice homomorphisms), proved/agent; the res_I lattice-
  quotient program (a)-(c) as the sharpened route to forcing-order
  injectivity and Loewy monotonicity.
- Frontier: add (a)-(c) as the successor of the injectivity item.
