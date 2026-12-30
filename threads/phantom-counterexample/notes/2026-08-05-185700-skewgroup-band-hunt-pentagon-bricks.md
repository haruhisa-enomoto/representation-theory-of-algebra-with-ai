# P58: Skew-group band-word hunt — triangle walls, pentagon bricks

Date: 2026-08-05 (JST). Engine: qpa-rust python binding, GF(1009), lambda=5.
Scripts: `experiments/phantom-counterexample/skewgroup_band_words.py` (word
combinatorics), `skewgroup_band_engine.py` (complex builder + hom engine),
`verify_twin_triangle_wtilde_sweep.py`, `verify_twin_triangle_crossconn_sweep.py`,
`verify_pentagon_onecross_sweep.py`, `verify_pentagon_twocross_sweep.py`,
`verify_pentagon_disjoint_hunt.py`.

Goal (P56/P57 program): find a gentle B with involution sigma and a band
complex X over B with (i) gradable band word, (ii) anti-balanced class
(coeff 0 at sigma-fixed vertices, coeff(v') = -coeff(sigma v') on free
pairs, some coeff nonzero — then pi_*[X] = 0 over Lambda = B x| Z/2),
(iii) End profile of Ind X equal to the minimal-object profile:
End^0 = 1, hom^{+-2} = 0, h^-1 + h^+1 = 1. By Reiten–Riedtmann,
End*_Lambda(Ind X) = End*_B(X) + Hom*_B(X, sigma X), so the target is
End*_B(X) = {0:1, 1:1} (or {0:1,-1:1}) and Hom*_B(X, sigma X) = 0.

## Engine correction (affects all earlier End^0 numbers)

The differential entries are now honest arrow morphisms via
`homomorphism_of_projectives_from_matrix` (calibrated: primitive Kronecker
band End* = {0:1, 1:1}; doubled band = {0:2, 1:2}, correct
eigenvalue-splitting). The earlier basis-pick could return arrow + rad^2
junk; on the triangle families the verdicts were unchanged. When the
binding rejects an entry (target projective has a dim-2 vertex component;
`HomFromProjective` returns fail), we fall back to a rad^2-complement
basis pick — any full candidate found under the fallback must be
revalidated independently.

Second correction: band words passing the letter-level junction rules can
still fail End^0 = 1. Calibration shows the engine is right: band objects
in K^b(proj) of a gentle algebra need not be bricks (degree-0 overlap
maps in the Arnesen–Laking–Pauksztello hom bases). End^0 = 1 is an extra
condition the word search cannot see; the engine is the arbiter.

## Closed strata (exact counts)

Word length is always even (gradability forces balance); "len<=N" scans
all legal primitive band words up to cyclic rotation and
reversal-inverse.

1. Twin-triangle + w-tilde attachments (family 1): 48 gentle finite
   hosts; len<=14: 24 hosts have class-condition words, every one has
   coefficient identically zero (sigma-symmetric digon shape). 0
   anti-balanced words.
2. Twin-triangle + w-tilde + one cross-connector pair (family 2): 24
   gentle finite hosts (12 with full w-tilde and cross-pair coexisting,
   32–37 bands each; rb=0 slice: only 6/216 configs gentle+finite);
   len<=14: 0 anti-balanced words.
3. Same 12 rich hosts, len<=18 (family 3): 5370 bands, 48 anti-balanced
   words (first nonzero stratum; all at length 16). Engine on all 48:
   every one has End* = {-1:1, 0:3, 1:3, 2:1} and
   Hom*(X, sigma X) = {-1:1, 0:2, 1:2, 2:1}. All fail End^0 = 1 and
   hom^{+-2} = 0. Uniform profile: single-w-tilde hosts force reuse of
   the i/o passage letters, giving degree-0 self-overlaps.
4. Twin-triangle + TWO full w-tildes + cross-pair: impossible.
   Proof: full attachment saturates every vertex (in-degree 2 =
   out-degree 2). In a gentle algebra with all vertices saturated, every
   arrow has exactly one nonzero successor, so every maximal nonzero
   path is infinite and lies on a closed nonzero cycle: B is
   infinite-dimensional. Confirmed: 0/all configs gentle+finite.
5. Twin-pentagon + one full w-tilde + one cross-pair (family 5): 96
   gentle finite hosts; len<=18: 40 anti-balanced words, 4 BRICKS with
   End* = {0:1, 1:1} — exactly the minimal-object End profile, first
   ever in the campaign (at length 12). All 4 have
   Hom*(X, sigma X) = {0:1, 1:1}, so Ind X gets End^0 = 2: not minimal.
6. Twin-pentagon + one full w-tilde + two cross-pairs (family 6): 288
   gentle finite hosts; len<=16: 522 anti-balanced words, 48 bricks, all
   with total dim Hom*(X, sigma X) = 2 (32 bricks) or 10 (16 at
   len 16). 0 full candidates.

## Why the sigma-obstruction persists, and the escape route

With ONE cross-pair, any sheet-crossing word uses g1 or g2, and its
sigma-image uses the other; shared connector letters and shared pentagon
letters produce singleton/overlap homs. HKK picture: the brick X is a
curve gamma with gamma . sigma(gamma) = 2 intersections (algebraic 0,
consistent with [sigma X] = -[X] and chi(X, sigma X) = -chi(X,X) = 0).

Escape (being tested, `verify_pentagon_disjoint_hunt.py`): two
cross-pairs g: u->v, h: v->w attached at a common vertex carry the
forced gentle relation (g1, h2), so a word can pass through v2 using
only connector letters. Then X uses {g1, h2, sheet-1 pentagon letters},
sigma X uses {g2, h1, sheet-2 pentagon letters}: fully letter-disjoint.
Prefilter: letters(X) and sigma(letters(X)) disjoint; engine decides
Hom* (maps can still route through w-tilde paths).

Status of the "anti-balance needs cross-connectors" claim from the P57
era: NOT a theorem. The omega-parity argument (deg + sheet mod 2) shows
within-sheet letters and crossed w-tilde relation-passages alternate the
twisted sign, but straight relation-passages (i then o on the same
sheet) preserve it. The family-1/2 emptiness at len<=14 is an empirical
closure, not a proved wall; family 3 shows anti-balanced words do appear
at length 16.

## Two closures of the sigma-obstruction escape routes

7. Letter-disjoint hunt (family 6b): len<=18 over the 288 two-cross
   hosts: 522 anti-balanced words, 0 of them sigma-letter-disjoint. The
   connector-hop design (pass v2 by g1 h2 alone) is legal but never
   satisfies the class conditions at these lengths. Also: no NEW
   anti-balanced words at length 18 (all 522 have length <= 16;
   pentagon geometry quantizes the lengths).
8. Orientation-reversing isotopy escape is DEAD (theorem). The P56 idea
   "gamma isotopic to sigma gamma with orientation reversed, lambda^2
   != 1" corresponds to words with sigma(w) = rotation of
   reverse-inverse(w). Word-level theorem: such symmetry gives a
   position involution with exactly two fixed points (the branch
   passages i i'^-1 through a w-tilde, whose midpoint is the branch
   point); the degree involution is d -> C - d with C = 2 d_mid EVEN.
   Hence every free vertex satisfies coeff(sigma v) = +coeff(v), while
   anti-balance demands coeff(sigma v) = -coeff(v): the symmetric class
   contains NO anti-balanced words, at any length, in any host.
   (Geometric reading: an orientation-reversing invariant curve passes
   through two branch points; the branch symmetry forces the twisted
   class to be sigma-SYMMETRIC, not anti-symmetric.) Confirmed
   empirically: 0 symmetric anti-balanced words at len<=16 over all 384
   pentagon hosts.

Consequence: a minimal object over these skew-gentle algebras requires
a strictly asymmetric curve gamma (sigma gamma not isotopic to gamma in
either orientation) with geometric intersection i(gamma, sigma gamma) =
0. Intersections come in sigma-pairs (no fixed intersection points off
the branch locus), so i is always even; the sweeps so far always give
i = 2 (Hom total 2) or 10. No parity obstruction to i = 0 is visible;
whether the class conditions admit such a curve on these covers is
being tested by the length-20 sweep.

## Deep strata (all closed 2026-08-05 evening)

9. Two-cross pentagon family at length 20: 288 hosts, 4566 anti-balanced
   words, 116 bricks, 0 full candidates; sigma-hom totals {2:88, 9:8,
   10:20}.
10. Two full w-tildes + one cross (family 8), length 12: 1152 hosts, 384
    anti-balanced, 96 bricks, all sigma-hom total 2.
11. Three full w-tildes + one cross (family 9, NW=3), length 12: 2304
    hosts, 1152 anti-balanced, 288 bricks, all total 2.
12. FOUR full w-tildes, no connectors (family 9, NW=4) — the
    hyperelliptic-torus-like cover with 4 branch points — length 16:
    1536 hosts, 1728 anti-balanced, 768 bricks, ALL sigma-hom total 2.
    0 full candidates.

Total evidence: 1220 bricks across six host families, every one with
dim Hom*(X, sigma X) = 2 in degrees {0,1} (one sigma-orbit of
intersections; the degree pair {d, 1-d} is forced by
sigma-equivariance).

## The sigma-intersection wall (proto-theorem)

Claim: over these covers, a gradable anti-balanced band curve gamma can
never be disjoint from sigma gamma. Argument: if disjoint, [gamma] +
[sigma gamma] = 0 makes gamma u sigma-gamma bound a subsurface; sigma
either swaps the two sides (then Fix(sigma) = empty, contradicting the
existence of fixed vertices) or preserves the bounded side Sigma. In
the latter case the quotient region R = Sigma/sigma has one boundary
curve c with winding 0. HKK index count: if R is a disk with k cone
points and no inner boundary, w(c) = 0 forces k = 2; but a disk with 2
cone points has annulus double cover, so gamma is isotopic to sigma
gamma — the symmetric case, which the C-parity theorem (item 8) proves
anti-balance-incompatible. Genus g >= 1 needs k = 2 - 4g < 0:
impossible. REMAINING GAP: R containing inner boundary components
(marked points enter the winding formula; the P57 "mu(inner) = 1"
configuration). Either the gap closes (skew-gentle becomes the seventh
proved exclusion) or it prescribes exactly the host geometry that can
work: a cover region with inner boundary + cone points balancing the
winding. Next session: work out the HKK winding formula for that mixed
region and either finish the proof or build the prescribed host.

## Wall-closure sketch (the gap case self-destructs)

The inner-boundary case likely closes by the saturation theorem. In
gentle surface models, a full-relation n-cycle (our polygon sheets) is a
face containing an unmarked boundary circle; a face-parallel curve has
winding +-n (the all-direct word x y z u v is ungradable), so a region R
containing that circle needs n cone points to balance the winding
(sign conventions to be verified). But placing cone points at the n
vertices of that face means every vertex of the sheet polygon carries a
sigma-fixed attachment, consuming all 2n spare slots: exactly the
SATURATED configuration, which the saturation theorem proves
infinite-dimensional. So:
- disk region + 2 cones: symmetric case, dead by C-parity;
- genus >= 1: winding needs negative cone count, impossible;
- inner face-circle + n cones: host is saturated, not finite-dim.
If the sign bookkeeping confirms this (verify next session: exact HKK
winding formula for regions with unmarked inner boundary and orbifold
points, including mixed multi-face regions), the sigma-intersection wall
is a THEOREM: skew-gentle band transfers admit no minimal objects, and
skew-gentle joins the exclusion scorecard as the seventh wall. The
campaign then rotates to the ledger fallback fronts (P43 conservation,
P45 branch-counting, numerical GARC/AC, Yamagata).

## Verdict so far

The minimal-object End-profile is achievable over skew-gentle Lambda
(pentagon bricks), killing the "End^0 = 1 impossible" worry. The last
remaining obstruction is Hom*_B(X, sigma X) = 0. If the letter-disjoint
hunt produces a full candidate, the P46/P47 transfer fires next (partner
step). If it provably cannot, the sigma-intersection wall becomes the
seventh exclusion and the campaign rotates to the ledger fallback
fronts.
