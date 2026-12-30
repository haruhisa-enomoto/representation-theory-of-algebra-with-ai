# The signed core formula: TQ-OP reduces to the wall-core identity

Date: 2026-07-28T10:00:51+09:00
Agent: claude
Thread: op-invariance
Depends on: `2026-07-28-095020-orbit-surgery-transpose-symmetry-mesh-category.md`,
`2026-07-13-2151-codex-simple-corank4-proof.md` (Section 1, for
comparison), `2026-07-28-090747-tq-op-corank-three-theorem.md`.
Artifacts: `experiments/op-invariance/tq_signed_core_formula.py`,
paired data/results files.

Setting as before.  This note proves an EXACT closed formula for the
ladder profile of every valid translation quiver, shows its bulk part
balances under reversal by the mesh rotation, and thereby reduces
TQ-OP to a single residual identity supported on rare, rigid "wall
cores".  This unifies the proved rooted-balance mechanism and the
proved corank-3 killed balance into one frame and supersedes both.

## 1. Death is local to the in-closure (lemma)

For x in D, the layers of the factor ladder from x inside D are
supported in cl_D(x), the closure of {x} under in-neighbors within D.
Proof: position z gains mass only from out-neighbors carrying mass; if
some out-neighbor of z lies in the closure then z is an in-neighbor of
a closure vertex, hence in the closure.  The tau-subtraction only
removes mass (positions clip independently at 0), so a subtraction
landing outside the closure has no effect, and the guard of tau_D at
v in cl reads N^-(v) cap D = N^-(v) cap cl.  Consequently the entire
ladder verdict for x in D coincides with the verdict for x in the
induced structure on cl_D(x) — in particular "x dead in D" depends
only on C = cl_D(x): write Dead(C) for the dead members of C.

## 2. The exact signed core formula (theorem)

For a subset C define

    mu_Q(C) = sum over U subset Dead(C) with cl_C(U) = C of (-1)^|U|,
    (a, b)  = (|C|, |C cup N^-(C)|).

**Theorem.**  For every valid translation quiver and every k,

    LP_k = C(n, k) + sum over C nonempty of mu_Q(C) * C(n - b, k - a).

Proof.  D is deletable iff no member is dead, so
LP_k = sum_D prod_{x in D} (1 - [x dead in D])
     = sum_D sum_{U} (-1)^{|U|} [every u in U dead in D].
Group the inner sum by C = cl_D(U) = union of the cl_D(u).  Given
(C, U) with cl_C(U) = C and each u dead in C, the sets D realizing it
are exactly D = C sqcup F with F avoiding N^-(C) \ C (this keeps every
closure inside C, and by Section 1 keeps every deadness verdict),
giving C(n - b, k - a) choices.  The pair (C, U) = (empty, empty)
contributes C(n, k).  QED

The same formula holds for the reversed quiver with out-neighborhoods
and S-deadness (targets I cap C).  Machine check: 80 random TQs, both
directions, all k: zero failures (artifact part A).

## 3. Bulk cores are shaped sets; bulk balance by rotation (theorem)

Call C a BULK core if C avoids P (Q side) or avoids I (S side); WALL
core otherwise.

**Lemma (bulk mu).**  If C avoids P then every member is dead
(no targets), and cl_C(U) = C iff U meets every sink SCC of Gamma[C].
The signed sum factors over vertices; the factor over vertices outside
sink SCCs vanishes unless there are none.  Hence mu_Q(C) is
(-1)^(number of SCCs) if Gamma[C] has no arrows between distinct SCCs
("shaped", exactly the shaped sets of the rooted-balance proof), and 0
otherwise.  Note shapedness is SELF-DUAL: all SCCs sinks iff all SCCs
sources iff no inter-SCC arrows.  Machine check: zero failures
(artifact part B).

**Theorem (bulk rotation).**  C -> tau C is a bijection from Q-side
bulk cores onto S-side bulk cores with mu_Q(C) = mu_S(tau C) and equal
classes (a, b).

Proof.  C avoids P means C is inside dom tau, and tau C inside im tau
avoids I; tau^{-1} inverts.  Two applications of translation incidence
give the digraph isomorphism Gamma[C] iso Gamma[tau C] (arrow a -> b
iff arrow tau a -> tau b), so shapedness and component count transfer;
S-side mu of tau C reads out-closures, which under the isomorphism and
self-duality of shapedness gives the same value.  For the class,
N^-(c) = N^+(tau c) elementwise gives N^-(C) = N^+(tau C) and the
overlap counts |C cap N^-(C)| = |tau C cap N^+(tau C)| as in the
rooted-balance proof (loop-freeness).  QED

This RECOVERS rooted balance: summing the formula over bulk cores only
is precisely the shaped-set inclusion-exclusion of
`2026-07-13-2151` Section 1.  The wall cores are precisely the killed
corrections, now with intrinsic signed weights.

## 4. The wall-core identity (the reduced conjecture)

Subtracting the two formulas and cancelling the bulk by rotation:

**Theorem (reduction).**  TQ-OP holds for a valid translation quiver
iff for every k

    sum over C meeting P of mu_Q(C) C(n - b, k - a)
  = sum over C meeting I of mu_S(C) C(n - b, k - a).      (WALL)

Machine check: (WALL) holds on 120/120 random TQs (part C).  It does
NOT hold classwise: raw wall-core counts differ on 11/120 and per-size
signed sums on 10/120.  The discrepancies decompose into Pascal
triples: a Q-core of class (a, b) with a free vertex trades against
S-cores of classes (a, b+1) and (a+1, b+1) via
C(n-b, k-a) = C(n-b-1, k-a) + C(n-b-1, k-a-1).  Decoded example
(arrows (2,0),(2,1),(3,1),(4,1),(1,2),(1,3),(0,4),(1,4); tau 1->1,
2->3, 4->2; chain 3 <- 2 <- 4): the seven bulk cores match under
rotation; Q-wall-core {1,2,3} (contains the chain top 3, class (3,4),
free vertex 0) trades against S-wall-cores {1,2,4} (class (3,5)) and
{0,1,2,3} (class (4,5)), while {1,2,3,4} matches itself.

Structure of wall cores: mu_Q(C) != 0 with C meeting P requires a
nonempty Dead(C) whose closure spans C, and a dead vertex coexisting
with a projective means a mesh-blocked (killed-type) ladder.  The
smallest instances are exactly the corank-3 killed triples
{p, tau^{-1}p, z} (a = 3), whose balance is the proved corank-3
killed theorem — the sigma-hop is the first case of the wall calculus.

## 4b. Addendum: wall part = killed counts; zoo statistics

Summing the formula over bulk cores alone reproduces the shaped-set
formula for the ROOTED counts, so the wall part is exactly the killed
correction:

    K_k = - sum over C meeting P of mu_Q(C) C(n - b, k - a),

verified 60/60 random TQs.  The signed core formula is thus an exact
inclusion-exclusion formula for killed counts, and (WALL) is killed
balance in intrinsic form.  Zoo statistics (150 TQs, both sides, 336
nonzero wall cores): 332 have mu = -1 and are in-closures of a single
dead vertex; 4 have mu = +1 with two dead vertices whose separate
closures are proper.  The one-mesh-block anchor (tau^{-1}p in C for
every projective p in C) holds for 158/185 single-death cores sampled,
SOME anchor 11, NO anchor 16 — deaths can arise from longer-range
wavefront cancellation, so no single-mesh classification exists.  By
transpose symmetry, death of u in C says all of P cap C lies in u's
MESH SHADOW: path-reachable from the reversed ladder but Hom-killed —
a hammock-vanishing condition.  Size-4 wall cores: 263 specimens from
400 random TQs fall into 108 iso types and the harvest does not
saturate — classification-then-balance is closed off at size 4 even
with mu-compression (no-go); the calculus must transport death
certificates without classifying them.

**Atom split (verified 150/150).**  Restricting both sides of (WALL)
to the ATOMS — cores with mu = -1 admitting a single dead vertex u
with cl_C(u) = C — the identity still holds as generating polynomials
x^a (1+x)^(n-b); hence the composite cores (mu = +1, joined deaths)
balance separately.  The sharpened open statement is the ATOM
IDENTITY: the signed generating function of pairs (u, C) with C
co-rooted at u, u mesh-dead in C, and C meeting the wall (P on the Q
side, I on the S side) is reversal-invariant.  Deaths here are
hammock-vanishing events: all of P cap C lies in the mesh shadow of
u, so the atom identity is a counting self-duality of mesh shadows.
The PAIR-level version (summing over all pairs (u, C) with u a
spanning dead vertex, no mu filter) FAILS on 7/150 (and 4/150 wall-
restricted): cores with several spanning deads must be counted once,
not per anchor — the inclusion-exclusion weight is essential.

**Certificate anatomy (272 atoms sampled).**  Recording which mesh
subtractions actually fire during the dead ladder: 182 atoms fire a
single mesh, 72 fire two, 18 fire three or four.  The fired set is
sigma-linked (shares vertices or tau-consecutive) in only 188/272:
84 atoms have DISCONNECTED certificates, e.g. a tau-fixed absorber
mesh cooperating with a distant blocked mesh; 27 atoms have no mesh
with projective image at all (no corank-3-type anchor).  Any
transport proof of the atom identity must therefore move
multi-component certificates, not single anchored meshes.

## 5. Status

- Proved here: locality of death to the in-closure; the exact signed
  core formula (both directions); the bulk-mu shaped characterization;
  bulk rotation; the reduction of TQ-OP to (WALL).
- Open: the wall-core identity (WALL).  It is a statement about
  killed-type cores only — rare (about one nonzero wall core per
  random TQ at n <= 6) and rigid (closures of mesh-blocked dead sets).
  Known instances: all wall cores of size <= 3 (corank-3 killed
  balance); the Pascal-trade mechanism at chain ends.
- Relation to other reductions: this supersedes the rooted-minus-
  killed decomposition and is finer than the orbit surgery (claim 28);
  transpose symmetry (claim 29) is not needed for the formula but
  remains the tool for analyzing individual dead ladders.
