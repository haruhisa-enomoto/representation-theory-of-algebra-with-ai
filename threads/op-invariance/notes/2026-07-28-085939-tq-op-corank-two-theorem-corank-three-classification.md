# TQ-OP: corank <= 2 proved on all translation quivers; corank-3 classification

Date: 2026-07-28T08:59:39+09:00
Agent: claude
Thread: op-invariance
Depends on: `2026-07-28-082407-combinatorial-op-cyclic-tq-gap-closed.md`,
`2026-07-16-115905-claude-mesh-reciprocity-is-reversal-invariance-at-validity.md`.
Artifacts: `experiments/op-invariance/tq_corank_small_theory_checks.py`,
`data/op-invariance/tq_corank_small_theory_checks.json`,
`results/op-invariance/tq_corank_small_theory_checks.md`.

Setting: Gamma a finite multiplicity-free loop-free translation quiver;
tau an injective partial map with translation incidence
N^-(x) = N^+(tau x) for every x in dom(tau).  Projectives P = vertices
outside dom(tau); injectives I = vertices outside im(tau); p = |P| =
|I| = i.  D is deletable when every factor ladder from D meets a
projective of D at a finite stage (nonterm = bad).  TQ-OP asserts the
deletable count at every size |D| equals that of the reversed quiver.

## 1. Two distinct reversal invariants (LP is not Q_num)

On the 3,970 exhaustive connected valid TQs at n = 4 with unimodular
mesh matrix K = I + T_tau - A: the ladder profile LP and the matrix
profile Q_num(K^{-1}) (note 2026-07-16-115905) DIFFER on 2,768 of
them, yet EACH is reversal-symmetric on all 3,970.  So the mesh-
reciprocity conjecture does not merge with TQ-OP; they are two
separate reversal invariants of the same objects.  TQ-OP (the ladder
form, the one equivalent to OP on AR quivers) stays the campaign
target; Q_num symmetry is independent corroboration that reversal
invariance at validity is a robust phenomenon.

## 2. Theorem: TQ-OP holds at deleted sizes 0, 1, 2 (all valid TQs)

Deletability classification (direct from the ladder recursion; the
first layer L_1 = theta_D L_0 has no tau-subtraction):

- |D| = 1: {x} deletable iff x in P.
- |D| = 2: {x,y} deletable iff x in P and (y in P or arrow x -> y).

Counts: 1, p, C(p,2) + #arrows(P -> nonP).  Reversed counts: 1, i,
C(i,2) + #arrows(nonI -> I).  Since p = i, TQ-OP at these sizes
reduces to

    #arrows(P -> nonP) = #arrows(nonI -> I).

Proof.  Define sigma on arrows by sigma(y -> x) = (tau x -> y),
defined when x is nonprojective; translation incidence makes this a
partial bijection (inverse sigma^{-1}(a -> b) = (b -> tau^{-1} a),
defined when a is noninjective).  Orbits are chains or cycles.  A
chain alpha_0 -> alpha_1 -> ... -> alpha_m (alpha_{t+1} =
sigma(alpha_t)) satisfies: writing alpha_t = (y_t -> x_t), we have
x_{t+1} = y_t and y_{t+1} = tau(x_t).  It terminates upward at the
first projective target (x_m in P) and downward at an injective
source (y_0 in I); a chain cannot be a cycle once it contains a
projective target, since sigma of an arrow with projective source
p... more precisely sigma(alpha_m) is undefined exactly when x_m in
P, and sigma^{-1}(alpha_0) undefined exactly when y_0 in I.

Within one chain:
- an arrow of type (P -> nonP) means y_t in P, x_t notin P.  Since
  y_t = x_{t+1}, projectivity of y_t forces t + 1 = m; and x_{m-1}
  notin P since the chain did not end at m-1.  So the chain contains
  EXACTLY ONE such arrow (alpha_{m-1}) when m >= 1, none when m = 0.
- an arrow of type (nonI -> I) means y_t notin I, x_t... on the
  reversed reading: target in I.  Targets x_t for t >= 1 equal
  y_{t-1}; y_t = tau(x_{t-1}) in im(tau) for t >= 1, so the only
  candidate target in I is x_1 = y_0, and y_0 in I holds by
  chain-start; the source of alpha_1 is tau(x_0), never injective.
  So alpha_1 is the unique (nonI -> I) arrow when m >= 1, none when
  m = 0.
Cycles contain neither type (all sources in im(tau), all targets in
dom(tau)).  Summing over orbits gives the identity.  QED.

Together with the standard bijection P <-> I (each non-cyclic
tau-orbit contains exactly one projective, its top, and one
injective, its bottom; cyclic tau-orbits contain neither), the
deletable sets of size <= 2 are in explicit bijection with the
reversed ones.  These are the first coranks of TQ-OP proved on the
FULL class of valid translation quivers - cyclic, non-realizable
specimens included - using translation incidence alone.

## 3. Corank-3 deletability classification (proved, engine-verified)

For |D| = 3 (machine check: 400 random TQs, 0 mismatches):

- {p,p',p''} all projective: deletable.
- {p,p',z}, z nonprojective: deletable iff p -> z or p' -> z.
- {p,y,z}, y,z nonprojective: deletable iff
    [p -> y  or  (z -> y and p -> z and tau(y) != p)]  and
    [p -> z  or  (y -> z and p -> y and tau(z) != p)].
- no projective member: not deletable.

The clause tau(y) != p is the MESH RELATION appearing at the counting
level: when p = tau(y), the certifying path p = tau(y) -> z -> y
crosses a full mesh (both arrows exist together by translation
incidence), and the ladder's tau-subtraction cancels the projective
from the layer at exactly the stage it would be reached.  A first
error in this session's derivation assumed a projective cannot be a
tau-image; that is false (that characterizes injectives), and the
corrected clause is where tau enters deletability for the first time:
at |D| <= 2 deletability depends only on the arrow graph and the
projectivity partition.

Conceptual reading: the factor ladder computes Hom-spaces in the mesh
category of the induced translation quiver on D (tau_D = tau
restricted where it lands in D and the theta-layer is nonzero), so
deletability = every vertex of D receives a nonzero mesh-morphism
from an OLD projective (P cap D; cut vertices that become projective
in the induced structure do not count).  Reversal dualizes the mesh
category, so TQ-OP is a self-duality statement about mesh categories
of vertex-induced sub-translation-quivers.

## 4. Corank-3 balance is irreducibly stratum-mixing

Writing c_3(Q) = C(p,3) + T2 + A + B with
T2 = #{({p,p'}, z): some wall arrow into z},
A  = #{(p, {y,z}): p -> y and p -> z}  (forks),
B  = #{(p,y,z): p -> y, no chord p -> z, y -> z, tau(z) != p} (paths),
the total c_3(Q) = c_3(S) held on 600/600 random valid TQs (n =
5..7), but EVERY natural sub-identity fails on ~15% of specimens:
T2, A, B, A + B, the wall-degree equidistribution (multiset of
projective-in-degrees over nonprojectives vs injective-out-degrees
over noninjectives), and the common-projective-in-neighbor pair
distribution all fail individually, with the T2 failures exactly
complementing the A + B failures.  So the two-projective stratum
exchanges mass with the one-projective stratum under reversal: no
stratum-preserving bijection exists, matching the rank-mixing no-gos
recorded at AR level for corank 5.

Sliding calculus for the sequel: sigma^{-1} slides a configuration by
half-steps (each half-step flips one arrow's orientation and moves
one endpoint by tau^{-1}); forks slide as cherries, alternating
forks-out-of-v and coforks-into-v down the tau-orbit; chain tops are
coforks at projectives (= the A-configurations) and chain bottoms
are forks at injectives (= the reversed A-configurations); B-terms
and T2 exchange through wall collisions of the slide.  The corank-3
proof should be completable by classifying these collisions; the
same calculus is the current best candidate for the uniform (all
corank) mechanism.

## 5. Extended counterexample hunt (negative)

Full profiles, both directions, nonterm = bad, seeds recorded in the
artifact: n = 6: 800, n = 7: 400, n = 8: 300, n = 9: 150 random
connected valid TQs, mixed dense/thin arrow densities (thin stresses
long chains; 25-50% of specimens per stratum contain non-terminating
deleted sets).  Zero asymmetric profiles.  Cumulative TQ-OP evidence:
exhaustive n <= 4 (all connected valid TQs), random n = 5 (4,000
cyclic) through n = 9, acyclic exhaustive n <= 6 (older sweeps), plus
Section 2's proof at deleted size <= 2 for every size of quiver.

## 6. Status

- Proved here: TQ-OP at deleted sizes <= 2, all valid TQs (Section 2).
- Proved here: closed-form corank-3 deletability (Section 3).
- Open: corank-3 balance (reduced to a finite collision analysis of
  the sliding calculus, Section 4); general corank; or a
  counterexample (hunt negative through n = 9).
