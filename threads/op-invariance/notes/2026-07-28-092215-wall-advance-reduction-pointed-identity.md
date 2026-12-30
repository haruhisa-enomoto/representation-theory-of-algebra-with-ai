# Wall-advance reduction: TQ-OP is equivalent to a pointed identity at one wall vertex

Date: 2026-07-28T09:22:15+09:00
Agent: claude
Thread: op-invariance
Depends on: `2026-07-28-091034-killed-four-explosion-locality-surgery.md`
(locality lemma), `2026-07-28-090747-tq-op-corank-three-theorem.md`.
Artifacts: `experiments/op-invariance/tq_corank_small_theory_checks.py`
(part E), paired data/results files.

Setting as before: finite mult-free loop-free translation quiver,
tau injective partial, translation incidence; P, I the projective
and injective vertices; deletability by factor ladders, nonterm =
bad; LP_k = number of deletable k-sets.

## 1. Two exact surgery equations

Fix a projective vertex p.  Removing p (restricting tau to pairs not
involving p) yields a valid translation quiver Gamma - p.  If p is
noninjective, write u = tau^{-1}p; in Gamma - p the vertex u becomes
projective ("the wall advances"); if p is injective nothing else
changes.

**Equation (2), no-defect side.**  For any injective vertex j and
any D not containing j, Q-deletability of D is the same in Gamma and
Gamma - j.  Proof: by the locality lemma, deletability reads only
the induced arrows, the induced tau-pairs, and P cap D; removing an
injective changes no vertex's projectivity and no pair inside D.
Hence, applying this to Gamma^rev (where p is injective):

    LP_k(Gamma^rev) = LP_k((Gamma - p)^rev) + G_p(k),
    G_p(k) = #{D containing p, |D| = k, S-deletable in Gamma}.

**Equation (1), defect side.**  For D not containing p, deletability
in Gamma - p differs from Gamma only through the promotion of u to a
projective, and promotion is monotone (the ladder recursions are
identical — tau_D never used the pair (u, p) since p notin D — and
the target set P cap D only grows).  Writing

    F_p(k) = #{D containing p, |D| = k, Q-deletable in Gamma},
    E_p(k) = #{D avoiding p, |D| = k, Q-deletable in Gamma - p
              but not in Gamma}   (supported on D containing u;
              E_p = 0 when p is injective),

we get   LP_k(Gamma) = LP_k(Gamma - p) - E_p(k) + F_p(k).

Machine check (artifact part E, 200 trials, seed 2468, both p
types): zero failures for (1), (2), monotonicity, and the pointed
identity below.

## 2. The reduction theorem

**Theorem.**  TQ-OP holds for all valid translation quivers if and
only if for every valid Gamma with P nonempty there exists a
projective p with

    F_p(k) - E_p(k) = G_p(k)   for all k.        (POINTED)

Proof.  If TQ-OP holds, (POINTED) follows for every p by combining
(1), (2) with the symmetry of Gamma and of Gamma - p.  Conversely,
induct on the number of vertices.  If P is empty, no nonempty set is
rooted, so LP = 1 = LP of the reversal.  Otherwise choose p
satisfying (POINTED); by induction LP(Gamma - p) =
LP((Gamma - p)^rev); equations (1), (2) then give LP(Gamma) =
LP(Gamma^rev).  (Disconnected quivers: LP is multiplicative over
components.)  QED

All global difficulty of the conjecture now concentrates in
(POINTED): a statement about deletable sets THROUGH one marked wall
vertex, with an explicit defect term.  Note the geometry: by
translation incidence N^-(u) = N^+(p), so p, u and their common
neighborhood form the mesh of u; the three counts in (POINTED) live
on that mesh.

## 3. Interpretation of the terms

- F_p: p is a free Q-side certificate (a deleted projective);
  the rest of D must be certified with p available as a target.
- G_p: on the S side p is NOT free (p noninjective needs an
  S-certificate); D must S-certify p and everything else.
- E_p: sets D containing u but not p that are certified only when u
  is treated as projective — equivalently every factor ladder meets
  (P cap D) union {u}, but not every one meets P cap D.

So (POINTED) says: the Q-side advantage of a free projective versus
the S-side cost of certifying it equals the count of u-critical
sets.  At |D| <= 3 this is implied by the proved corank theorems; at
|D| = 3 the E-term is exactly the killed-triple count attached to p
(the mesh-block at u), which is how the corank-3 mechanism embeds.

## 4. Status and program

- The k-by-k killed-balance grind is closed off (both the 277-type
  explosion and the failed category balances at |D| = 4 — killed
  4-sets split as killed-triple extensions vs fresh 4-cores, 312 vs
  50 in 250 random TQs, and NO category balances separately).
- Death patterns (C, x) with core-boundary data (|C|, |C u Bd(C)|)
  do NOT balance bivariately on their own (17/120 fail); the
  rootedness coupling is essential.  Recorded as a no-go.
- The wall-advance recursion replaces all of this: ONE pointed
  identity per quiver, inducted through shrinking quivers.  Next
  step: prove (POINTED), starting with the clean case p projective-
  injective (E_p = 0, statement F_p = G_p), and use the second
  surgery at a vertex of the mesh of u for the general case.
