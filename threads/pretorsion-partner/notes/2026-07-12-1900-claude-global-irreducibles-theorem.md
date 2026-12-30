Date: 2026-07-12 19:00 JST
Agent: claude
Type: proof

# Global irreducibles of the pretorsion lattice PT(A)

## Outcome

This resolves the first half of Frontier 1's NEXT item ("classify global
irreducibles and congruences of PT(A)").  For every finite-dimensional
algebra A over any field:

THEOREM I.
  CJI(PT(A)) = { (T, mod A)   : T in CJI(L_Q(A)) }
             ⊔ { (psi(F), F)  : F in CMI(L_S(A)) },
  CMI(PT(A)) = { (mod A, F)   : F in CJI(L_S(A)) }
             ⊔ { (T, phi(T))  : T in CMI(L_Q(A)) }.

Here CJI/CMI = completely join-/meet-irreducible; psi(F) is the least
first-half partner of F and phi(T) the least second-half partner of T (both
exist for every finite-dimensional A by ledger row 39).  In the two displayed
unions the first family lies on the boundary spine of row 45 and the second
on the psi-section (respectively phi-section); the families are disjoint
because a section element has second half ≠ mod A.

COROLLARY (finite type).  For representation-finite A,
  JI(PT(A)) = {(Gen M, mod A) : M in ind A}
            ⊔ {(psi(F), F) : F a copoint of the submodule convex geometry},
  #JI = #ind A + #copoints(L_S),   #MI = #ind A + #copoints(L_Q).
This explains row 32's observation "#JI ≥ 2·#ind, equality in linear-ish
cases": equality holds exactly when every point of the L_S geometry has a
unique attached copoint (true for linear A_n; false for fork A3, D4, ...).

COROLLARY (cover fan of a section element).  Every lower cover of
x = (psi(F), F) in PT(A) has first coordinate psi(F); the lower covers of x
are exactly (psi(F), G) with G an upper cover of F in the partner lattice
P_{psi(F)}.  (Dually for upper covers of phi-section elements.)

Everything is verified exactly against all 14 stored complete censuses
(script promoted to
experiments/pretorsion-partner/pretorsion_global_irreducibles_probe.py with
paired data/results); the verification includes the predicted irreducible
SETS, not only counts, and the cover-fan claim.

Conventions as in the ledger; all lattice formulas used below are ledger
rows 12, 13, 24, 25, 37, 39, 42, 45.  Everything below is conditional on
row 1 (Theorem A) in the same way those rows are.

## 1. Join-density: boundary plus section

FACT 1.  For every pretorsion theory (T,F):
  (T,F) = (T, mod A) v (psi(F), F),
  (T,F) = (T, phi(T)) ^ (mod A, F).

Proof.  (T, mod A) and (psi(F), F) are pretorsion (row 12; definition of
psi), and both are ≤ (T,F): psi(F) ⊆ T because T is a partner of F and
psi(F) is the least one.  Any upper bound (T'',F'') of the two satisfies
T ⊆ T'' (first inequality) and F'' ⊆ F (second), i.e. (T,F) ≤ (T'',F'').
So (T,F) is the least upper bound.  The meet identity is dual.  ∎

Consequently every CJI of PT(A) lies on the lower boundary
{(T, mod A)} ≅ L_Q or on the psi-section {(psi(F),F)}: if x = (T,F) is
CJI, Fact 1 exhibits x as a join of two elements ≤ x, so x equals one of
them.

## 2. The boundary

LEMMA 2.1.  (T, mod A) is CJI in PT(A) iff T is CJI in L_Q(A).

Proof.  Every y ≤ (T, mod A) has second coordinate containing mod A, hence
equal to mod A; so the down-set of (T, mod A) is contained in the boundary.
On the boundary, joins are computed as in L_Q: by row 39's join formula,
v_i (T_i, mod A) = (mp*_{mod A}(v_{L_Q} T_i), mod A), and mp*_{mod A} is the
identity because every quotient-closed class is a partner of mod A
(row 12: (T, mod A) is always pretorsion).  So the boundary is a complete sublattice isomorphic to L_Q whose
down-sets agree with those of PT(A), and complete join-irreducibility
transfers both ways.  ∎

In finite type CJI(L_Q) = {Gen M : M in ind A}: L_Q is the closed-set
lattice of a convex geometry and its join-irreducibles are exactly the
point closures (anti-exchange argument recorded in the 2026-07-12-1330
correction note, section 2; row 44).

## 3. Elements below a section element

Fix F in L_S(A), F ≠ mod A, and write T0 = psi(F), x = (T0, F),
Z = T0 ∩ F.  By FFG reconstruction (row 37, necessity) F = alpha_Z(T0) =
{Y : t_{T0}(Y) in Z}.

LEMMA 3.1.  Every y < x has second coordinate F_y ⊋ F.

Proof.  F_y ⊇ F from y ≤ x.  If F_y = F then T_y is a partner of F
contained in T0 = psi(F), hence equal to it, so y = x.  ∎

LEMMA 3.2 (cover fan).  Every lower cover of x has the form
(T0, mp_{T0}(F'')) for some F'' ⊋ F, where mp_{T0}(-) is the least partner
of T0 containing the argument (row 39).  The lower covers of x are exactly
(T0, G) with G an upper cover of F in the partner lattice P_{T0}.

Proof.  Let y = (T'', F'') be a lower cover, so F'' ⊋ F by Lemma 3.1.
Using row 25/39's meet formula,
  y* := x ^ (mod A, F'') = (T0, mp_{T0}(F ∨_{L_S} F'')) = (T0, mp_{T0}(F'')),
since F ⊆ F''.  Then y ≤ y* ≤ x, and y* ≠ x because
mp_{T0}(F'') ⊇ F'' ⊋ F.  Covering forces y = y*.  Conversely, for a
partner G of T0 with G ⊳ F in P_{T0}, any z with (T0,G) ≤ z ≤ x has first
coordinate T0 (sandwiched) and second coordinate a partner of T0 between F
and G, hence F or G.  ∎

## 4. The key intersection lemma

LEMMA 4.1.  Let (F_i)_{i in I} be any family in L_S with F ⊆ F_i for all i
and ⋂_i F_i = F.  Put G_i = mp_{T0}(F_i).  Then ⋂_i G_i = F.

Proof.  ⊇ is clear since G_i ⊇ F_i ⊇ F.  For ⊆, describe G_i through its
middle.  By the fixed-half theorem (row 42) the realized middles of T0 are
exactly the relatively closed classes W = T0 ∩ Cogen W containing
Z0(T0) := T0 ∩ phi(T0), and the partner with middle W is alpha_W(T0) =
{Y : t_{T0}(Y) in W}; the assignment partner ↦ middle is an order
isomorphism (row 24).  A partner alpha_W(T0) contains F_i iff
t_{T0}(Y) in W for every Y in F_i.  Hence the least partner containing F_i
has middle
  W_i = cl_rel( Z0(T0) ∪ tr(F_i) ),   cl_rel(S) := T0 ∩ Cogen(S),
where tr(F_i) = add{ t_{T0}(Y) : Y in F_i }.

Now W_i ⊆ F_i: an object of W_i embeds into a finite direct sum of objects
of Z0(T0) ∪ tr(F_i); each t_{T0}(Y) is a submodule of Y in F_i; and
Z0(T0) ⊆ phi(T0) ⊆ F ⊆ F_i because F is a partner of T0.  Submodule
closure of F_i finishes the claim.

Take Y in ⋂_i G_i and put V = t_{T0}(Y).  Then V in W_i ⊆ F_i for every i,
so V in T0 ∩ ⋂_i F_i = T0 ∩ F = Z.  Hence Y in alpha_Z(T0) = F.  ∎

## 5. Proof of Theorem I (section part)

PROPOSITION 5.1.  x = (psi(F), F) with F ≠ mod A is CJI in PT(A) iff F is
CMI in L_S(A).

Proof.  (⇐)  Suppose F is CMI and x = v S for some family S ⊆ PT(A).  The
second coordinate of the join is ⋂_{y in S} F_y (row 39, formula (4.3)),
which must equal F.  If x ∉ S then every y in S is < x, so F_y ⊋ F by
Lemma 3.1, and F is an intersection of strictly larger elements of L_S,
contradicting complete meet-irreducibility.  So x in S.

(⇒)  Suppose F is not CMI: F = ⋂_i F_i with F_i ⊋ F.  With
G_i = mp_{T0}(F_i) put y_i = (T0, G_i) ∈ PT(A).  Each y_i ≤ x (G_i ⊇ F)
and y_i ≠ x (G_i ⊇ F_i ⊋ F).  By row 39's join formula and Lemma 4.1,
  v_i y_i = ( mp*_{⋂G_i}(T0), ⋂_i G_i ) = ( mp*_F(T0), F ) = (T0, F) = x,
because T0 is itself a partner of F.  So x is a join of strictly smaller
elements, hence not CJI (in finite lattices: not JI).  ∎

Theorem I's JI half is Lemma 2.1 + Proposition 5.1 + join-density; the MI
half follows by module duality D: PT(A)^op ≅ PT(A^op), which swaps the two
displayed families.  (Directly: the upper boundary [e,⊤] ≅ L_S^op carries
meets as L_S-joins, giving the (mod A, F) family; the phi-section case is
Proposition 5.1 dualized.)  ∎

## 6. Exact verification

experiments/pretorsion-partner/pretorsion_global_irreducibles_probe.py
recomputes, in every one of the 14 stored complete censuses: all four
predicted irreducible sets (as sets of masks, via join-of-strictly-below
resp. meet-of-strictly-above), the join-density inputs (psi(F) ⊆ T for
every stored pair), CJI(L_Q/L_S) = point closures, and the cover-fan claim
(every maximal element strictly below a section element has first
coordinate psi(F)).  All pass; counts:

| case | JI = ind + copoints(L_S) | MI = ind + copoints(L_Q) |
|---|---|---|
| A2 | 6 = 3+3 | 6 = 3+3 |
| A3 linear | 12 = 6+6 | 12 = 6+6 |
| A3 rad² | 10 = 5+5 | 10 = 5+5 |
| A3 fork | 13 = 6+7 | 12 = 6+6 |
| lollipop rad³ | 14 = 7+7 | 16 = 7+9 |
| A4 linear / one-flip / alternating | 20 / 20 / 22 | 20 / 22 / 22 |
| commutative square | 23 = 11+12 | 23 = 11+12 |
| A5 linear | 30 = 15+15 | 30 = 15+15 |
| D4 (0,1,2,3-in) | 31 / 27 / 25 / 26 | 26 / 25 / 27 / 31 |

Op-duality swaps the columns between opposite orientations (D4 0-in vs
3-in etc.), as Theorem I predicts.

## 7. Remarks

1. Row 45's puzzle is resolved: the A2 torsion pair (Gen P1, P1-perp) is
   the section element of F = add S2, which has two upper covers in L_S;
   its two global lower covers are the cover fan of Lemma 3.2.  Fiber
   (Z = 0) join-irreducibility sees only covers inside the fiber; global
   irreducibility sees the full partner lattice of psi(F).
2. The section CJIs are indexed by copoints; each copoint F is attached to
   the unique indecomposable N with F ⊳ F ∪ add N in L_S, and the earlier
   trace computation shows t_{psi(F)}(N) = N, i.e. N ∈ psi(F) \ F.  So
   both families of Theorem I are pointed by indecomposables: (M; Gen M)
   on the boundary and (N; copoint at N) on the section.
3. Congruence classification of PT(A) (the other half of Frontier 1's
   NEXT) remains open; PT(A) is not semidistributive in general, so a
   JI-driven congruence theory is not available and small-case Con(PT)
   computations are the natural next probe.

## Proposed ledger changes

- New row: THEOREM I (global irreducibles of PT(A)) with the two
  corollaries (finite-type copoint form; section cover fan), status
  proved/agent (claude 2026-07-12; conditional on row 1 as usual),
  evidence this note + the promoted probe with paired artifacts.
- Update Frontier 1: "classify global irreducibles" RESOLVED by Theorem I;
  remaining: global congruences of PT(A).
- Row 32 refinement: #JI(PT) = #ind + #copoints(L_S) proves the observed
  "≥ 2·#ind with equality in linear cases".
