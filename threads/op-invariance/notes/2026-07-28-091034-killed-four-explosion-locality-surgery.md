# Killed 4-sets: classification closed off; locality and wall surgery

Date: 2026-07-28T09:10:34+09:00
Agent: claude
Thread: op-invariance
Depends on: `2026-07-28-090747-tq-op-corank-three-theorem.md`.
Scratch: inline harvest (400 random valid TQs, n = 5..7, seed 99991).

## 1. Negative finding: no finite local classification at size 4

Harvest of killed rooted 4-sets (rooted, ladder-dead, nonterm = dead)
on 400 random valid TQs (n = 5..7): 408 killed sets fall into 277
distinct isomorphism types of local data (induced arrows, induced
tau, wall flags).  The AR corank-4 classification (marked hooks,
double hooks, F, T) is short only because CBHR and the 2-cycle
axioms prune the zoo; TQ-generally the death configurations do not
form a finite bounded-size list worth enumerating.  The corank-3
method (classify, then balance families) does NOT extend to 4 by
hand.  The general mechanism must transport death certificates along
sigma-chains without classifying them — at 3 the transported object
was the certifying wall arrow, and the transport was the corank-2
chain plus the sigma-hop.

## 2. Locality lemma

Deletability of D depends only on: the arrows of Gamma between
members of D, the translation tau restricted to members whose image
lies in D, and the subset P cap D.  (Immediate from the ladder
recursion: theta_D and tau_D read only induced data, and the target
set of the criterion is P cap D.)  Consequently one can speak of the
deletability of a DECORATED induced structure, and LP(Gamma) is a
sum over occurrences of decorated structures.

## 3. Clean surgery at projective-injective vertices

Let t be projective and injective (tau-isolated).  Deleting t gives
a valid translation quiver Gamma - t, and no other vertex changes
its projectivity or injectivity.  By locality, for D not containing
t deletability agrees in Gamma and Gamma - t.  Hence

    LP_k(Gamma) = LP_k(Gamma - t) + #{D deletable, t in D, |D| = k},

and the same equation holds for the reversal with the SAME vertex t
(reversal fixes P cap I pointwise as a class).  By induction on the
number of vertices, TQ-OP for all valid translation quivers reduces
to:

  (i)  TQ-OP for translation quivers with NO projective-injective
       vertex (every projective is a tau-image source, every
       injective a tau-domain sink — the wall is "thick" nowhere);
  (ii) the pointed balance: for t in P cap I,
       #{D containing t deletable} = #{D containing t
       S-deletable}, graded by |D|.

For (ii) the member t is self-certified on both sides (t is a
deleted projective AND a deleted injective), so t acts as a free
certificate target; the pointed count is a relative LP of the pair
(Gamma, t).  Neither (i) nor (ii) is solved, but the split isolates
the boundary phenomenon (the sigma-hop of the corank-3 proof lives
exactly at P cap I vertices) from the bulk phenomenon.

## 4. State of the campaign after this session

Proved on ALL valid translation quivers (translation incidence,
tau-injectivity, loop-freeness, multiplicity-freeness only):

- TQ-OP at deleted sizes 0, 1, 2, 3 (notes 085939, 090747);
- rooted/corooted balance at EVERY size (corank-4 note Section 1,
  now checked to be TQ-general as written);
- so TQ-OP is equivalent to killed balance K_k(Q) = K_k(S) for
  4 <= k <= n.

Search totals (all clean): exhaustive n <= 4; random n = 5 (4,000),
n = 6 (800), n = 7 (400), n = 8 (300), n = 9 (150); acyclic
exhaustive n <= 6 (older); LP and Q_num(K^{-1}) are distinct
invariants, each separately reversal-symmetric everywhere tested.

Open, in order of promise:

1. Certificate transport at general k: canonical death certificate
   per killed set; slide along the certificate's sigma-chain;
   collisions at walls handled by sigma-hops (all three ingredients
   have proved corank-3 instances).
2. The surgery program of Section 3 (bulk/boundary split).
3. Counterexample strata not yet touched: multiplicity/valued
   arrows; n >= 10 thin cyclic specimens with many nonterminating
   sets.
