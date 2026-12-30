Date: 2026-07-13 10:00 JST
Agent: claude
Type: proof

# D-series law, first components: no projective-injectives on branched trees (corank-1 proved); corank-2 reduced to τ-orbit lengths

Begins the proof of the D-series corank law (note 2026-07-13-0935).

> **THEOREM (branched trees have no projective-injectives).** Let
> Q be a tree quiver with a connected hereditary path algebra kQ. An
> indecomposable projective-injective exists iff Q is a linearly
> oriented A_n.
>
> PROOF. Suppose P_v ≅ I_w. supp P_v = reach(v) (vertices reachable
> from v; thin, since trees have at most one path between vertices)
> and supp I_w = coreach(w); so reach(v) = coreach(w) =: U. No arrow
> meets the boundary of U: an arrow u → x with x ∈ U gives u a path
> to w (as x has one: x ∈ coreach(w)), so u ∈ U; an arrow x → u with
> x ∈ U puts u ∈ reach(v) = U. By connectivity Q = U, and Q has the
> unique source v and unique sink w (any other source u would not be
> reachable from v; any other sink dually). Every degree-1 vertex of
> a tree is a source or a sink of the orientation, so Q has at most
> two leaves: Q = A_n as a graph, with a unique source and sink,
> which for a path forces the linear orientation (an interior source
> creates two sinks at the ends). Conversely linear A_n has
> P_1 = I_n. ∎
>
> **COROLLARY (corank-1 of the D-law, proved).** For every
> orientation of D_n (three leaves): P ∩ I = ∅, so by T-I1
> [q^{N−1}]R_I(D_n) = |P∪I| = 2n; likewise |P∪I| = 2n for every
> non-linear orientation of A_n, and 2n−1 for the linear one —
> explaining every corank-1 value in the round-4/5 tables.

COROLLARY-2 REDUCTION (corank-2 of the D-law). By T-I2″,
[q^{N−2}]R_I = C(2n,2) + E with E = #{irr P → X : X noninjective} +
#{irr X → I : X nonprojective}. For hereditary algebras the arrows out
of projectives into non-projectives number |Q_1| = n−1 (rad P_w =
⊕_{w→u} P_u; each quiver arrow contributes one AR arrow P_u → ...
precisely: Σ_P #(rad P summands) = #Q_1), and dually into injectives.
The loss terms vanish iff no τ⁻¹(P_u) is injective (and dually), i.e.
iff every τ-orbit of the AR quiver has length ≥ 3. Hence:

  E = 2(n−1) ⟺ all τ-orbits of kD_n have ≥ 3 modules —
  
a classical orbit-length fact for Dynkin AR quivers (orbit lengths of
D_n relate to the Coxeter number h = 2n−2 and are ≥ n−1 ≥ 3 for
n ≥ 4); verified computationally at 12 orientations (D4 ×2, D5 ×6,
D6 ×4 — every corank-2 value equals C(2n,2) + 2(n−1)). Exact-source
cite for the orbit-length statement pending (Gabriel/Bongartz frame);
with it, corank-2 of the D-law is proved. NOTE: this component holds
for D4 as well — only the Λ-term (corank 3) distinguishes D4.

Remaining for the full D-series law: Λ = E (each partner edge
contributes one depth-2 chain, cherry balance zero) — the tail mesh
census, staged.

## Proposed ledger changes

1. New row (branched-tree theorem + corank-1/2 of the D-law):
   proj-inj classification proved/agent (unconditional, all tree
   quivers); corank-1 D-law proved; corank-2 reduced to the τ-orbit
   fact (12/12 verified; source cite pending); Λ = E remains.

## Addendum (10:35 JST): Λ = E anatomy confirmed at D6; mixed = 0 proved

Refined strata extraction at D6 (all-in orientation): chains = 10 = E,
cherry balance = 0 with SELF-DUAL degree multisets (d = δ = {3,1⁷}),
mixed = 0. The Λ = E identity therefore decomposes into three parts:

  (i)  #mixed = 0 — PROVED for all D_n by the branched-tree theorem
       (mixed roots require a projective-injective);
  (ii) cherry balance Zch = Xch — observed via degree self-duality of
       the partner graph at every rigid orientation (D5-allin {3,1⁵},
       D6-allin {3,1⁷}; conjecture: Serre-duality pairing of the
       boundary arrows);
  (iii) #chains = E — each partner edge extends to exactly one
       counted depth-2 chain (10 = 10 at D6, 8 = 8 at D5).

Status: (i) proved; (ii)+(iii) verified at three fully-extracted
orientations (D5 ×2, D6 ×1) + forced arithmetically at the other nine
by the rigid totals; the mesh proofs of (ii)/(iii) are the last open
step of the D-series law.

## Addendum 2 (11:00 JST): the chain balance is NOT one-per-edge — explicit D5 table

Extraction of all 8 chains at D5-all-in (dim vectors, branch node third):

    P 11000 ; 21110 -> 11010 [G]      P 10100 ; 21110 -> 10110 [G]
    P 11000 ; 21110 -> 21111 [G]      P 10100 ; 21110 -> 21111 [G]
    P 10010 ; 21110 -> 10110 [G]      P 10011 ; 21111 -> 21121 [G]
    P 10010 ; 21110 -> 11010 [G]      I 11111 ; 11110 -> 11100 [C]

The three projective edges into the SHARED degree-3 partner module
21110 spawn TWO chains each (choosing complementary pairs from the
three successors {10110, 11010, 21111}, each successor appearing
exactly twice); the edges (P 10011, 21111) and (I 11111, 11110) spawn
one each; the remaining three edges spawn none. Total 6+1+1 = 8 = E by
GLOBAL balance, not per-edge bijection — the naive "each edge extends
to exactly one chain" formulation is REFUTED by this table (recorded
before it hardened into a lemma). The correct mesh statement to prove:
the chain multiplicity of an edge is determined by the local mesh
geometry at its partner module (the branch module's three successors
vs the tail modules' one), and the weighted sum telescopes to E. The
degree-3 vertex 21110 = τ⁻¹(rad-summand shared by three projectives)
is again the structural heart — the same vertex that makes D4 (where
it has no tail buffer) exceptional.
