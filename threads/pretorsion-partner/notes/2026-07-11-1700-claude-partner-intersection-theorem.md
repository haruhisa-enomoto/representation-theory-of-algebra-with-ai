# Partner intersection-closure theorem, trace reconstruction, and the pair-lattice program

Date: 2026-07-11
Time: 17:00 JST
Agent: claude
Type: proof

Session: first working session of the pretorsion research program (owner go,
2026-07-11 conversation; mandate note
threads/pretorsion-partner/notes/2026-07-11-1548-claude-program-mandate.md).
Conventions as in the thread ledger. Throughout, A is a finite-dimensional
algebra and mod A the finite-dimensional right modules; T ∈ L_Q(A),
F ∈ L_S(A), t = t_T the trace, r = r_F the reject, Z = T ∩ F. "Pretorsion
theory" and the criterion (i) r(X) = r(t(X)), (ii) t(X/r(X)) = t(X)/r(X)
(for every module X) are as in ledger rows 0-3; all results below are
CONDITIONAL on Theorem A (row 1: criterion ⟺ pretorsion), which this session
did not re-derive. Everything else is proved here from scratch.

## 0. P0 regression gate: passed

Re-ran the census on the nine default cases into the per-thread directories:
`data/pretorsion-partner/regression_2026-07-11.json`,
`results/pretorsion-partner/regression_2026-07-11.md`. All counts match
ledger row 9 exactly (A2 17; A3 155/163; rad² 91; lollipop 91; A4
2073/2297/2441; comm square 3325), and stable∩pretorsion overlap counts are
0 everywhere (row 4 rigidity). Pre-reset flat outputs left untouched.

## 1. Preliminaries (proved here, used throughout)

Let X, M, N range over mod A.

(P0) t and r are additive: t(M⊕N) = t(M)⊕t(N), r(M⊕N) = r(M)⊕r(N); both
are preradicals: g(t(M)) ⊆ t(N) and g(r(M)) ⊆ r(N) for every g: M → N.
Hence the criterion holds at every module iff at every indecomposable
(the ledger's row 1 quantification over indecomposables is equivalent).

(P1) t(M) ∈ T for all M: by finite-dimensionality finitely many images
realize the trace, so t(M) is a quotient of a finite direct sum of
T-objects, hence in T. Consequently every T-submodule of M lies in t(M),
and t(M) = M iff M ∈ T (for M ∈ T take the identity).

(P2) r(M) = 0 iff M ∈ F: the finite intersections of kernels of maps
M → F-objects form a downward-directed family; a member of minimal
dimension equals r(M); so r(M) = 0 exhibits M as a submodule of a finite
direct sum of F-objects, hence M ∈ F. Also M/r(M) ∈ F always.

(P3) If (T,F) satisfies the criterion then r(X) = r(t(X)) ⊆ t(X).

(P4) If F ⊆ F' in L_S then r_{F'} ≤ r_F pointwise (more maps, smaller
reject).

Two scope/phrasing remarks. (a) Ledger row 1 states (i) as
r(X) ≤ r(t(X)); this is equivalent to the equality form used here, since
r is a preradical and functoriality along t(X) ↪ X gives r(t(X)) ⊆ r(X)
unconditionally. (b) Row 1's verification note
(threads/result-audit/notes/2026-07-11-1502-q6-pretorsion-criterion-audit.md)
records explicitly that the criterion needs no representation-finiteness:
it holds over any finite-dimensional algebra. The proofs below use only
finite length (Krull–Schmidt, DCC/ACC on submodules), never
representation-finiteness or the field GF(2); rep-finiteness is invoked
exactly once, marked below, to make partner sets finite.

## 2. Lemma L2 (trace-quotient lemma)

Let (T,F₁) and (T,F₂) be pretorsion theories, rᵢ = r_{Fᵢ},
R(X) := r₁(X) + r₂(X) (submodule sum; R(X) ⊆ t(X) by (P3)). Then for every
module X:

    t( X / R(X) )  =  t(X) / R(X).

Proof. Write Y := X/r₁(X) with p: X ↠ Y, K := p(R(X)) = p(r₂(X)), and
V := X/R(X) ≅ Y/K.

(⊇) t(X)/R(X) is a quotient of t(X) ∈ T, hence in T (quotient-closed), and
is a submodule of V, hence ⊆ t(V) by (P1).

(⊆) Six steps.
1. t(Y) = t(X)/r₁(X): criterion (ii) for F₁ at X.
2. K ⊆ r₂(Y): for g: Y → G with G ∈ F₂, the composite gp kills r₂(X), so
   g kills p(r₂(X)) = K; intersect kernels.
3. r₂(Y) ⊆ t(Y): criterion (i) for F₂ at the module Y.
4. t(Y/r₂(Y)) = t(Y)/r₂(Y): criterion (ii) for F₂ at the module Y.
5. Let q: V = Y/K ↠ Y/r₂(Y) (well-defined by 2). Then
   q(t(V)) ⊆ t(Y/r₂(Y)) = t(Y)/r₂(Y) by the preradical property and 4,
   so t(V) ⊆ q⁻¹(t(Y)/r₂(Y)) = (t(Y)+r₂(Y))/K = t(Y)/K, the last equality
   by 3.
6. t(Y)/K = (t(X)/r₁(X)) / (R(X)/r₁(X)) = t(X)/R(X) by 1 and the third
   isomorphism theorem. ∎

Remark (recorded negative): the companion reject identity
r_{F₁∩F₂}(X) = r₁(X) + r₂(X) is FALSE in general — the QPA probe
`experiments/pretorsion-partner/pretorsion_meet_lemmas_qpa.py` found
violations in all five small cases (e.g. 3/72 triples in A2; certificates in
`data/pretorsion-partner/pretorsion_meet_lemmas_qpa.json`), while its L2
column is 0 everywhere (14,249 triples total) — consistent with the lemma.
Only the inclusion R(X) ⊆ r_{F₁∩F₂}(X) holds ((P4), F₁∩F₂ ⊆ Fᵢ).

## 3. Theorem B: partner sets are intersection-closed (resolves Frontier 1)

THEOREM B. If (T,F₁) and (T,F₂) are pretorsion theories, so is
(T, F₁ ∩ F₂). Hence the partner set of a fixed T is closed under finite
intersections; dually (via the duality D: mod A ↔ mod A^op, which sends
(T,F) to (DF,DT) and preserves the criterion) partner sets of a fixed F
are intersection-closed. For representation-finite A — the thread's
standing convention, and the only place rep-finiteness enters — the
partner set is finite, so the unique minimal partners
φ(T) = ∩{all partners of T} and ψ(F) exist. (For arbitrary
finite-dimensional A, finite families follow by induction on the family
size: the auditors checked that L2 generalizes with Step 1 as the
(n−1)-case; arbitrary infinite intersections are not claimed.) This
upgrades ledger row 13 from verified-computationally to proved
(conditional on row 1) and puts φ, ψ (rows 14a, 21) on a rigorous footing.

Proof. F₃ := F₁∩F₂ ∈ L_S; r₃ := r_{F₃}; R(X), V as in L2.

Transport lemma. For every module M and every G ∈ F₃, composition with
π_M: M ↠ M/R(M) is a bijection Hom(M/R(M), G) → Hom(M, G): maps from M to
G kill both r₁(M) and r₂(M) (G lies in F₁ and in F₂), hence R(M), and
factor uniquely; conversely pull back. Therefore
  (a) r₃(M) = π_M⁻¹( r₃(M/R(M)) ),  hence R(M) ⊆ r₃(M) and
      r₃(M)/R(M) = r₃(M/R(M));
  (b) M/r₃(M) ≅ (M/R(M)) / r₃(M/R(M)).

We verify the criterion for (T,F₃) at every module X by induction on
dim X.

Base case R(X) = 0. Then r₁(X) = r₂(X) = 0, so X ∈ F₁ ∩ F₂ = F₃ by (P2).
Thus r₃(X) = 0; t(X) ⊆ X lies in F₃ (submodule-closed), so
r₃(t(X)) = 0 = r₃(X), and (ii) is trivial.

Inductive step R(X) ≠ 0, so dim V < dim X and the criterion for F₃ holds
at V.

First, R(t(X)) = R(X): criterion (i) for each partner gives
rᵢ(t(X)) = rᵢ(X). So the restriction ρ := π|_{t(X)}: t(X) ↠ t(X)/R(X) is
the quotient of t(X) by R(t(X)), and its target is t(V) by L2.

(i) at X:
r₃(X) = π⁻¹(r₃(V))            [Transport (a) at X]
      = π⁻¹(r₃(t(V)))          [(i) at V]
Since r₃(t(V)) ⊆ t(V) and π⁻¹(t(V)) = t(X) + R(X) = t(X)  [L2; R ⊆ t],
this preimage is computed inside t(X) and equals ρ⁻¹(r₃(t(V))), which is
r₃(t(X)) by Transport (a) applied at the module t(X). So
r₃(X) = r₃(t(X)); in particular r₃(X) ⊆ t(X).

(ii) at X: with the third-isomorphism identification
X/r₃(X) ≅ V/r₃(V) (Transport (b)) carrying t(X)/r₃(X) onto
(t(V))/r₃(V) [L2 and Transport (a)]:
t(X/r₃(X)) = t(V/r₃(V)) = t(V)/r₃(V)  [(ii) at V]  = t(X)/r₃(X). ∎

Audit: two independent within-session adversarial verifications — one
refereeing the draft against the ledger and CFY source, one reconstructing
the proof from the bare statement — returned "no fatal findings" /
"verified" on every step. Both produced the worked instance in mod kA₂:
T = add(S₁⊕P₁) with incomparable partners F₁ = add(S₁⊕S₂),
F₂ = add(S₂⊕P₁), F₃ = add(S₂) (the torsion-free class of (gen P₁, add S₂)),
tracking all intermediate objects, including the decomposable stress test
X = P₁⊕S₁ where r₁ and r₂ live in different summands; the first also
recomputed the row 19 nonclassical A3 theory against the machinery. Their
three repairs (state the r₃(X) ⊆ t(X) step in (ii) — derived in (i) above;
fix an erroneous side remark in the draft's (P2), see §1 remark (a); scope
φ/ψ existence to finite partner sets) are incorporated in this note. Draft
with audit checklist: .research-scratch (session claude-dc279405),
superseded by this note.

## 4. Proposition R: trace-form reconstruction, and 2-out-of-3

PROPOSITION R. Let (T,F) be a pretorsion theory, Z = T∩F. Then
    F = { Y : t(Y) ∈ Z }        and dually        T = { X : X/r(X) ∈ Z }.
Consequently (T,Z) determines F, and (F,Z) determines T; for fixed T the
map F ↦ T∩F is an order-isomorphism of the partner poset of T onto the
poset of realized Z's (inverse Z ↦ {Y : t(Y) ∈ Z}).

Attribution: the determination statement per se is essentially known — CFY's
appendix (Prop. `prop_build_pret_fromlattices`(2), tex lines ≈1421-1448)
quotes [FFG, Prop. 2.7]: F = T^{⊥_Z} = {M : Hom(T,M) = Triv_Z(T,M)}. The
pointwise trace form above, and the dual reject form, appear to be sharper
working forms (one membership test t(Y) ∈ Z instead of a factorization
condition on all homs); the proof below is self-contained from the
criterion. FFG original not yet source-checked; pointer only.

Proof. (F ⊆) Y ∈ F ⟹ r(Y) = 0 ⟹ r(t(Y)) = r(Y) = 0 [(i) at Y]
⟹ t(Y) ∈ F [(P2)]; t(Y) ∈ T always [(P1)]; so t(Y) ∈ Z.
(F ⊇) t(Y) ∈ Z ⊆ F ⟹ r(t(Y)) = 0 ⟹ r(Y) = 0 [(i) at Y] ⟹ Y ∈ F [(P2)].
(T ⊆) X ∈ T ⟹ t(X) = X ⟹ t(X/r(X)) = X/r(X) [(ii) at X] ⟹ X/r(X) ∈ T
[(P1)]; X/r(X) ∈ F always [(P2)]; so X/r(X) ∈ Z.
(T ⊇) X/r(X) ∈ Z ⊆ T ⟹ t(X/r(X)) = X/r(X); by (ii) at X this equals
t(X)/r(X), so t(X) + r(X) = X; but r(X) ⊆ t(X) [(P3)], so t(X) = X, X ∈ T.
Order-iso: F ⊆ F' ⟹ Z ⊆ Z' trivially; Z ⊆ Z' ⟹ F = {t(Y) ∈ Z} ⊆
{t(Y) ∈ Z'} = F'. ∎

Easy general lemma (any T ∈ L_Q, F ∈ L_S, no pretorsion hypothesis):
Z = T∩F is closed under images of morphisms between its objects (the image
is a quotient of a T-object and a submodule of an F-object) — same argument
as ledger row 2. Not every add-closed class is image-closed
(add of the length-2 uniserial over k[x]/(x²) is not), so this genuinely
restricts realizable middles.

## 5. The pair-lattice program (new; owner seed question Q4 made precise)

Order PT(A) := {pretorsion theories} by (T,F) ≤ (T',F') iff T ⊆ T' and
F ⊇ F'. Bottom (0, mod A), top (mod A, 0); the Z = 0 locus is tors A.

Empirics (recorded run `pretorsion_pair_lattice_probe.py`, data/results in
the per-thread dirs): in all 10 census cases every checked pair of elements
has a meet (full O(n²) check for every case up to the commutative square,
#PT ≤ 3325; a fixed-seed sample of 6·10⁶ pairs for linear A5, #PT 38227).
The meet is NOT componentwise:
already in A2 the componentwise candidate (T∩T', F∨F') fails to be
pretorsion ((0,F) is pretorsion only for F = mod A). The T-part of the
meet always equals T∩T'.

Proved reductions (this session):

(5a) By Theorem B, for T̂ ∈ L_Q and G ∈ L_S the set of partners of T̂
containing G is intersection-closed and nonempty (mod A), so it has a
minimum mp_{T̂}(G). The pair m := (T∩T', mp_{T∩T'}(F∨F')) is always a
lower bound of (T,F), (T',F'). If the meet exists it equals m.

(5b) LEMMA U ((i) lifts up in T). If (T″,F‴) is pretorsion and
T″ ⊆ T̂ ∈ L_Q, then r‴(X) = r‴(t̂(X)) for all X, where t̂ = t_{T̂},
r‴ = r_{F‴}. Proof: images of T″-objects in X land in t̂(X), so
t″(t̂(X)) = t″(X); hence r‴(t̂(X)) = r‴(t″(t̂(X))) = r‴(t″(X)) = r‴(X),
using criterion (i) for (T″,F‴) at t̂(X) and at X. ∎
(So only criterion (ii) obstructs upward transfer; the A2 example below
shows it must.)

(5c) LEMMA E (reconstruction is stable under enlarging T). If (T″,F‴) is
pretorsion and T″ ⊆ T̂ ∈ L_Q then F‴ = {Y : t̂(Y) ∈ T̂ ∩ F‴}.
Proof: for Y ∈ F‴: t̂(Y) ∈ T̂, and t″(t̂(Y)) = t″(Y) ∈ Z″ (Prop. R), so
t̂(Y) ∈ F‴ (Prop. R again), i.e. t̂(Y) ∈ T̂∩F‴. Conversely if
t̂(Y) ∈ T̂∩F‴ ⊆ F‴ then t″(Y) = t″(t̂(Y)) ∈ Z″, so Y ∈ F‴. ∎

(5d) LEMMA P (trace trapping). If (T,F) is pretorsion, F ⊆ F‴ ∈ L_S, and
P ⊆ X is a submodule with r‴(X) ⊆ P and P/r‴(X) ∈ T, then P ⊆ t(X).
Proof: r‴ ≤ r := r_F [(P4)]; the image (P+r(X))/r(X) ⊆ X/r(X) is a
quotient of P/r‴(X), hence in T, hence ⊆ t(X/r(X)) = t(X)/r(X)
[(ii) for (T,F)], so P + r(X) ⊆ t(X). ∎

(5e) MEET FORMULA ⟸ LEMMA M′. Say a triple is a meet configuration if
(T″,F‴) ∈ PT(A), T̂ = T∩T' where T and T' each have some partner contained
in F‴, and T″ ⊆ T̂. LEMMA M′ (open): in every meet configuration,
(T̂, F‴) is pretorsion. Given M′, every lower bound (T″,F‴) of
(T,F),(T',F') satisfies: F‴ ⊇ F∨F' and (T̂,F‴) ∈ PT(A), so F‴ is a partner
of T̂ = T∩T' containing F∨F', hence F‴ ⊇ mp_{T̂}(F∨F') and
(T″,F‴) ≤ m. So M′ ⟹ meet(x,x') = m for all x,x' ⟹ PT(A) is a lattice
(finite, bounded) ⟹ the join is
   join((T,F),(T',F')) = ( mp*_{F∩F'}(T∨T'), F∩F' ),
where mp* is the dual minimal T-side partner (the candidate is pretorsion
unconditionally by dual Theorem B; any least upper bound is forced to have
F-part F∩F' and minimal T-part). Consequently, given M′, the projection
(T,F) ↦ T: PT(A) → L_Q(A) = L_t(A) preserves meets (meet formula) and
(T,F) ↦ F preserves joins — situating CFY's class lattice as a
semilattice quotient of the pair lattice.

(5f) LEMMA L2′ (single-theory trace-quotient). If (T,F) is pretorsion and
N ⊆ r(X) is any submodule, then t(X/N) = t(X)/N.
Proof: (⊇) as in L2. (⊆) q: X/N ↠ X/r(X) sends t(X/N) into
t(X/r(X)) = t(X)/r(X) [(ii)], whose preimage under q is
(t(X)+r(X))/N = t(X)/N [(P3)]. ∎
(N = r(X) recovers (ii); L2 is NOT a special case — there N = r₁+r₂ lies
below no single reject — but the two proofs share the mechanism.)

(5g) Status of M′: verified with ZERO violations in all 9 default cases
AND all four D4 orientations (recorded runs; e.g. 0 violations in 6305
configurations for D4 0-in); the count of meet configurations (T̂,F‴)
equals #PT(A) in every case, i.e. the meet-realizable pairs are exactly
the pretorsion theories.
Criterion (i) for (T̂,F‴) is unconditional (Lemma U). For (ii): in a meet
configuration, r‴ ≤ r_F and r‴ ≤ r_{F'} [(P4)], so L2′ for (T,F) and
(T',F') gives t(X/r‴(X)) = t(X)/r‴(X) and likewise for t'; hence with
W := X/r‴(X), t̂(W) ⊆ (t(X) ∩ t'(X))/r‴(X), and by Lemma E,
U := t̂(W) ∈ T̂ ∩ F‴. Also r‴(X) = r‴(t″(X)) ⊆ t″(X) ⊆ t̂(X). The one
remaining gap: U ⊆ t̂(X)/r‴(X), equivalently every map T̂₀ → W with
T̂₀ ∈ T̂ lifts (up to landing in the trace) along X ↠ W — a splitting/
lifting question for the extension 0 → r‴(X) → P → U → 0, P the preimage
of U. Note t_{T∩T'}(X) ⊊ t(X)∩t'(X) happens already in A2
(T = add(S₁⊕P₁), T' = add(S₂), X = P₁: intersection S₂, t̂ = 0), so the
configuration hypotheses are essential to close this gap.

Recorded negatives for this program:
- Naive antitonicity is FALSE: mp_{T̂}(G) ⊆ mp_{T″}(G) fails for T″ ⊆ T̂
  (hand-verified in A2: T″ = add(S₂) ⊆ T̂ = add(S₁⊕S₂) with
  φ(T″) = add(S₁) but φ(T̂) = add(S₂⊕P₁); matches the stored witness
  masks (1 ⊆ 3, mp 2 vs 5) and the probe's failure counts in all cases).
- Componentwise closure is FALSE both ways (probe; witnesses in JSON).
- Upward transfer without the configuration hypotheses is FALSE:
  (add(S₂), add(S₁)) ∈ PT(A₂) but (add(S₁⊕S₂), add(S₁)) ∉ PT(A₂)
  (criterion (ii) fails at P₁; consistent with Lemma U: (i) holds there).

## 6. Determination data, Z-statistics, and a negative on OP-refinement

From the recorded probe (all 10 cases):
- Fibers of F ↦ T∩F over fixed T are ALL singletons — the computational
  shadow of Prop. R / FFG determination. Owner seed question Q2
  ("2-out-of-3") is thus answered positively: (T,F), (T,Z), (F,Z) each
  determine the pretorsion theory.
- Realized Z's escape L_Q ∪ L_S massively (e.g. linear A4: 608 distinct
  realized Z's; 410 in neither L_Q nor L_S). Every T ∈ L_Q and every
  F ∈ L_S IS realized (Z = T for (T, mod A); dually), so the middle layer
  is a genuinely new class of subcategories; by the image-closure lemma
  (§4) it is constrained. Realizability classification = open (see
  frontier proposal).
- #(pretorsion with Z = 0) = #(stable ∧ pretorsion) = torsion-pair count
  in every case (as forced by rigidity, row 4).
- The joint profile {(|T|,|F|)} is swap-symmetric exactly in the cases with
  A ≅ A^op (A2, linear A3/A4/A5, rad² A3, alternating A4, comm square) and
  NOT for fork A3 (L¹-diff 14), lollipop (14), one-flip A4 (162): the
  op-invariance of the total count (row 11) does NOT refine to a
  fixed-algebra self-duality of the joint profile. This kills the naive
  "OP conjecture for pretorsion pairs" and sharpens what an OP-style
  statement could say (only D-induced symmetry).

## 7. Dynkin type D census (owner seed question Q3)

`experiments/pretorsion-partner/pretorsion_census_dynkin_d.py` (derived
from the census script; same criterion and conventions; outputs in the
per-thread data/results dirs) — D4, all four orientation classes
(k arrows into the hub, k = 0..3):

| orientation | L_Q = L_S classes | pretorsion | torsion pairs | im φ |
|---|---:|---:|---:|---:|
| 0-in (hub source) | 192 | 6305 | 50 | 50 |
| 1-in | 192 | 5353 | 50 | 58 |
| 2-in | 192 | 5353 | 50 | 58 |
| 3-in (hub sink = subspace) | 192 | 6305 | 50 | 50 |

Sanity checks, all passing: (a) op-invariance (row 11): the op-pairs
(0-in, 3-in) and (1-in, 2-in) agree; (b) |L_Q(D4)| = 192 = |W(D4)| —
consistent with the ORT-type parametrization of quotient-closed classes
by Weyl group elements in type D; (c) torsion pairs = 50 = the D4
Coxeter–Catalan number, orientation-free, and = stable∩pretorsion with
zero overlap (rigidity, row 4). New phenomena: the bipartite orientations
(0/3-in) MAXIMIZE the pretorsion count, matching the type-A pattern where
alternating A4 is maximal (row 10); and |im φ| = 50 = torsion count
exactly for the bipartite orientations (as for fork A3, where
|im φ| = 14 = Catalan), while the mixed orientations give 58 > 50 —
suggesting φ's image degenerates to the torsion locus precisely at
bipartite orientations (worth a targeted look; relates to row 21's Bell
phenomenon, which lives at the opposite, linear, extreme).
The order-theory probe was also run on the D4 data
(`*_pair_lattice_probe_d4.*`): meets exist in 6·10⁶ samples per
orientation with zero missing, M′ has zero violations, fibers are all
singletons, and #(Z=0) = 50 = torsion count — the whole §5/§6 picture
extends to type D unchanged. A D5 orientation sweep (three orientations)
was launched with separate output paths (`*_dynkin_d5.*`); results in a
follow-up note if not finished this session.

## Proposed ledger changes

- Row 13 → status: proved/agent (claude 2026-07-11; conditional on row 1;
  two within-session adversarial audits, no gaps; independent codex reproof
  welcome). Evidence: this note §3; the L1/L2 probe
  experiments/pretorsion-partner/pretorsion_meet_lemmas_qpa.py + paired
  data/results.
- New row: L2 trace-quotient lemma t(X/(r₁+r₂)) = t(X)/(r₁+r₂) for two
  partners of one T — proved/agent (this note §2); the companion reject
  identity r₃ = r₁+r₂ REFUTED (certificates in the same data file).
- New row: Proposition R (trace/reject reconstruction; 2-out-of-3) —
  proved/agent (this note §4); determination statement attributed to
  FFG Prop 2.7 via CFY appendix (pointer, not yet source-checked in FFG).
- New row: pair-lattice program — PT(A) has all meets in all census cases
  (full O(n²) check up to #PT 3325 and sampled 6·10⁶ pairs for A5; D4 also
  probed, see below); meet formula and lattice-ness REDUCED to Lemma M′
  (open; 0 violations in all cases checked; its criterion-(i) half proved
  = Lemma U; L2′/Lemma E/Lemma P localize the remaining gap to a lifting
  statement); joins explicit given M′. Antitonicity and componentwise
  closure REFUTED (recorded witnesses).
- New row: joint (|T|,|F|)-profile swap-symmetry holds iff A ≅ A^op in the
  census (verified-computationally; kills naive OP-refinement).
- New row: D4 pretorsion counts (QPA, GF(2), full L_Q×L_S enumeration):
  0-in/3-in 6305, 1-in/2-in 5353 (op-pairs agree, row 11 check);
  |L_Q(D4)| = 192 = |W(D4)|; torsion pairs 50 = Cat(D4) in all four;
  |im φ| = 50 (bipartite) / 58 (mixed); bipartite orientations maximal,
  matching the alternating-A4 pattern of row 10.
- Frontier: replace item 1 (RESOLVED by Theorem B) with (a) Lemma M′ /
  pair-lattice theorem; (b) realizability classification of (T,Z)
  [which Z ⊆ T arise; note T∩F_Z = Z is automatic for
  F_Z := {Y : t(Y) ∈ Z}, so realizability = when is (T, F_Z) pretorsion];
  Frontier 2 (intrinsic φ) now has the reformulation φ(T) = F_{Z_min(T)}.
