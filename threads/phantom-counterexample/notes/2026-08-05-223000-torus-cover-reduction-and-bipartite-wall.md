# Torus-cover reduction, the bipartite wall, and three dead hosts

Date: 2026-08-05T22:30:00+09:00
Agent: claude

Status: `proved/agent` (hand derivations).  The covering criterion
of P56 is reduced to a finite word-level search over covers of the
orbifold annulus, with a new parity wall narrowing the host list.

## 1. Word-level form of the covering criterion

Let B be gentle with involution sigma fixing the branch-arc
vertices w1~, w2~ and swapping the rest in free pairs.  For a band
word b over B with band object X_b (rank-1 local system):

- Ind X_b over Lambda = B x| Z/2 is a MINIMAL OBJECT iff
  (i) b gradable (degree-balanced word);
  (ii) class vector: coeff(w1~) = coeff(w2~) = 0 and
       coeff(X') = -coeff(sigma X') on each free pair;
  (iii) Hom*_B(X_b, X_{sigma b}) = 0 in all degrees.
- (iii) is equivalent to geometric disjointness (HKK: total Hom
  dimension = intersection number) and is directly computable by
  the chain engine; it also forces sigma X != X, hence Ind X_b
  indecomposable (char k != 2).
- Then End*_Lambda(Ind X_b) = End*_B(X_b) = k + k[-1] and
  [Ind X_b] = pi_*[X_b] = 0.  No surface drawing is needed for
  the certificate: conditions (i)-(iii) are pure word/linear
  algebra over B.

## 2. Homology bookkeeping on the genus-1 cover

Cover = 2-holed torus, sigma(u,t) = (1/2-u, -t), fixed points
(1/4,1/2), (3/4,1/2).  H_1 = <alpha, beta, delta_1>;
sigma_* : alpha -> -alpha, beta -> -beta + delta_1,
delta_1 -> delta_1.  Anti-invariant lattice:
x*alpha + z*(delta_1 - 2*beta).  Pairing with vertical fixed arcs
kills x; the candidate class is delta_1 - 2*beta (primitive).  The
naive circle (class beta-type) and the staircase curve (class
delta_1) both fail, as found by direct crossing counts.

## 3. The bipartite wall (new exclusion lemma)

> In a connected sigma-symmetric dissection graph with a
> sigma-fixed vertex, every free pair {X', X''} lies in the SAME
> part of any bipartition: a path w1~ -> X' maps under sigma to an
> equally long path w1~ -> X''.  Hence over a bipartite cover
> graph, X' and X'' have equal degree parity in every band word,
> so coeff(X') = -coeff(X'') forces both to vanish, and condition
> (ii) is unsatisfiable except by bands avoiding all free
> vertices, which do not exist (removing free vertices
> disconnects all cycles through w~'s or leaves even cycles).

So the cover graph must be non-bipartite: downstairs this needs an
odd cycle of arcs with trivial Z/2-monodromy.  On the orbifold
annulus with mu(cone)=1 forced and mu(inner)=1 (the genus-1
cover; mu(inner)=0 gives the planar cover, dead by P56), a cycle
has mu = #enclosed cones + #enclosed inner mod 2: an admissible
odd cycle must enclose exactly ONE cone point plus the inner
boundary.

## 4. Hosts closed by hand

- **Host A** (arcs w1: m1->p1, w2: m2->p2, g,h: m1->m2): cover =
  6 vertices, 8 arrows; graph bipartite ({w1~,g',g''} vs rest).
  Dead by S3.
- **Host B** (loop arc l at m1 around p1+inner, w1, w2, g): the
  quiver self-loop at l cannot occur: the inside face of a loop
  arc with adjacent ends is an annulus that no admissible arc
  system can cut to a disk.  Rerouted variants are bipartite.
  Dead.
- **Host C** (triangle v1v2v3 around p1+inner, w1: m1->p1,
  g: m2->y, w2: m3->p2): cover has an odd (length-5) cycle -- the
  first non-bipartite candidate.  But band-passability collapses:
  g', v1', v2' admit no legal band junctions (P'Q' not a
  relation; single in-arrows), and the surviving subgraph is the
  even cycle v3'-w1~-v3''-w2~ whose unique band has
  coeff(v3')=coeff(v3'') of equal sign.  Dead.

## 5. Design constraints for the next stratum

A live host needs simultaneously: (a) non-bipartite cover graph
(odd cycle enclosing one cone + inner boundary downstairs); (b)
the odd cycle passable by band junctions: every degree-2 vertex on
it needs its in/out composition IN the ideal (relation-chains of
faces), every other vertex needs >= 2 ins or >= 2 outs; (c) a
free pair at odd distance along a passable closed walk.  This is
a finite check per dissection, and dissections of the orbifold
annulus with <= 7 arcs form a small list.  Next action: enumerate
programmatically (build covers, enumerate band words to bounded
length, filter (i)-(ii), engine-check (iii)).

## Canonical implications

- The hunt has passed from surface topology to a finite
  combinatorial search with three sharp filters.  All hand
  analysis so far is consistent: every failure is explained by a
  proved wall (bipartite, passability, class parity), never by
  accident -- the walls are doing real work, and none of them yet
  covers the non-bipartite passable case.
- If the enumeration finds (i)-(iii): minimal object exists over
  an explicit skew-gentle algebra; the P46/P47 partner step then
  moves to the induced world (note: the two-sided intersection
  symmetry persists under induction -- the partner will need a
  derived-equivalence escape, recorded in the band note S3).
- If the enumeration closes empty with proofs: skew-gentle joins
  gentle in the exclusion scorecard (seventh wall), a strong
  no-go signal for all surface-model algebras.
