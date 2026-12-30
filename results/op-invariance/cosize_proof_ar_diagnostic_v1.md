# End-to-end AR diagnostic of the compressed cosize-three/four proof

Date: 2026-08-14

Command:
`bash tools/uv-run python experiments/op-invariance/cosize_proof_ar_diagnostic.py`

Scope: 15 representation-finite algebras over GF(2), all with
field-independent AR-quiver combinatorics (hereditary A4, A5, D4; peak A3;
k[x]/(x^n) for n = 3, 4, 5; preprojective A2; cyclic Nakayama (2,2,2) and
(3,3); commutative square; a 3-cycle with tail; three loop/lollipop
variants).  Largest case: 30 indecomposables.  This is a diagnostic of the
drafted computer-assisted proof's bookkeeping, not a proof.

The script independently reimplements every layer of the drafted
Appendix C architecture and asserts, per algebra and per side:

- C1 AR sanity (squarefree middles, mesh incidence, no loops, no
  transitive triangle, two-cycle lemma, no arrow tau X -> X);
- C2 the factor-ladder criterion agrees with the module-theoretic
  Fac/Sub closure oracle (`subcat.qpa_lattice.Closure`) for every omitted
  set of size at most four, on both sides;
- C3 rooted j-sets = corooted j-sets for j <= 4;
- C4 the four-support classification on real rooted three- and four-sets;
- C5 K3 = q0 and K4 = W4 - B4 + F4 + T4;
- C6 the marked-blocker classification on real wall triples;
- C7 admissible-triple disjointness and the signed fourth-vertex count
  |P| + e(h) / e(h) against direct enumeration;
- C8 the wall decomposition W4 = |P| q0 + sum e(H,C);
- C9 the orbit-pair identities: raw contact balance U_q = U_s per matched
  pair, e+T = U - Rfix for C != H, Rfix balance, the diagonal identities
  U(H,H) = c + r and e - B = U - 2 for L >= 5 with the L <= 4 table, and
  cyclic hook-orbit balance with B = T = 0;
- C10 the final assembly and the cosize <= 4 equality of closed counts.

Result: **all assertions hold on all 15 algebras** (zero failures).
Machine-readable data: `data/op-invariance/cosize_proof_ar_diagnostic_v1.json`.

Coverage actually exercised by real algebras: chains of lengths 2--8
(so both wall tables L = 3, 4 and the generic L >= 5 diagonal identity),
double hooks (B4 up to 3), diagonal returns, cyclic sigma-orbits, and
off-diagonal m1/m2/m4 terms, i.e. the corner cells of the U-formulas where
an m1- or m2-term must cancel against an interior m4-term with a surviving
preliminary term.

Not exercised on this corpus: fixed returns (u <-> z), T-configurations,
and F-configurations.  These sectors are covered only by the exact R1--R8
pattern certificate (`four_support_ft_exact_v1`), which is sufficient for
the over-approximation proof; their realizability is irrelevant to it.

Audit observation recorded for the eventual paper edit: the drafted proof
of the distinct-orbit lemma derives e+T = U - Rfix from the blocker lemma
in one line, but this also uses the cell-to-term dictionary asserted after
the U-definitions ("the first sums encode m4 - m1 - m2, the second sums the
preliminary m3-terms"), whose corner cases involve a cancellation between
an m1/m2-term, an interior m4-term, and a surviving preliminary term.  The
dictionary held numerically in every exercised case, but the manuscript
should either prove it in a few sentences or certify it over bounded wall
windows.
