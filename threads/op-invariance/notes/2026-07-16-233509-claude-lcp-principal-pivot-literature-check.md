Date: 2026-07-16T23:35:09+09:00
Agent: claude
Type: synthesis
Campaign: merged-op-mechanism-selection
Strand: LCP-literature
Related strands: canonical-D4, E-orthogonality, valid-mesh-falsification

# LCP/principal-pivot literature check: bounded negative report

This closes support task A of the mandate
(`2026-07-16-225544-merged-op-mechanism-selection-campaign-mandate.md`).
Deliverable class: bounded negative report. **No known theorem subsumes or
materially changes the mesh principal-pivot reciprocity problem** (claims
93--94, 109--110). Neither campaign stop condition "literature theorem
subsumes the matrix problem" is triggered. The sweep was web+arXiv wide;
primary sources for every load-bearing statement were downloaded to the
`references/` workspace and pinned below.

Throughout, `K` is a unimodular mesh matrix, `M_D=[e_i:i notin D|Ke_j:j in D]`
the complementary basis at `D`, and the predicate is `M_D^{-1}>=0`; in LCP
language the `M_D` are the complementary bases of the pair `(I,K)` and the
predicate says the complementary cone contains the whole nonnegative orthant.

## 1. Verified negative facts (useful context for the conjecture)

1. **The exact counting question is absent from the literature.** No work was
   found counting complementary bases with nonnegative inverse (equivalently
   complementary cones containing the nonnegative orthant), under any tried
   phrasing. Murty's founding count (LCP solutions = cones containing a
   point; Linear Algebra Appl. 5 (1972) 65--108) and the INS theory
   (Stone, Math. Programming 34 (1986) 265--291; Cottle--Stone, Math.
   Programming 27 (1983) 191--213) count cones containing a *point*, never
   the whole orthant.
2. **Complementary-cone statistics are transpose-sensitive in general.** The
   Q-property is not transpose-invariant: Murty, *Linear Complementarity,
   Linear and Nonlinear Programming* (Heldermann 1988), Exercise 3.63,
   `references/derived/text/murty-lcp-lnlp-webbook-ch3.txt` line 2397 ("If
   M is a Q-matrix and PSD, is M^T also a Q-matrix?" with hint matrix).
   Self-contained verification of the hint (this session, exhaustive over
   all four complementary cones): `M=[[1,-1],[1,0]]` has PSD symmetric part
   (eigenvalues `0,1`) and is Q, while `M^T=[[1,1],[-1,0]]` fails at
   `q=(-0.38,-0.15)` (any `q` with `q_1<0,q_2<0,q_1<q_2` fails: the four
   cones of `M^T` are the first orthant, `pos(e_1,(1,0))` degenerate to the
   half-plane `x>=0` intersected with `y=0`... exhaustive numeric check in
   session log; deterministic re-check is one line with any LCP solver).
   Hidden-K is also not transpose-closed: Cottle--Pang--Stone, *The Linear
   Complementarity Problem*, discussion after Theorem 3.11.19 and Example
   3.11.20, `references/derived/text/cottle-pang-stone-lcp-book.txt` lines
   10920--10935 ("the transpose of a hidden K-matrix is not necessarily
   hidden K"), example `M=[[2,-3,-4],[-1,2,3],[2,-2,5]]`. By contrast `Z`
   and `K` (Minkowski) are transpose-invariant (same text, lines
   10338--10339), and `INS intersect Q = P` (lines 31440--31442).
3. **Sign data of minors does not determine cone statistics.** Morris,
   "Counterexamples to Q-matrix conjectures", Linear Algebra Appl. 111
   (1988) 135--145: two matrices with identical signs of all corresponding
   subdeterminants, one Q and one not. (Identity and abstract verified from
   the journal listing; full text not read — scope this citation
   accordingly.) This matters here because `det M_D = det K_{D,D}` and
   principal minors of `K` and `K^T` coincide, so all determinantal data of
   the two families agree automatically; the reciprocity content is purely
   the inverse-nonnegativity refinement.
4. **Degree theory is blind to the refinement.** The PL-map degree is a
   signed cone count and transforms under principal pivoting by
   `deg(PPT) = deg x sgn(det pivot block)` (CPS Theorem 6.6.23, lines
   31455--31460); by fact 3's principal-minor symmetry, all signed counts
   for `(I,K)` versus `(I,K^T)` agree trivially. No statement comparing
   `deg(M)` with `deg(M^T)` exists in the sources checked (CPS; Gowda,
   Math. OR 18 (1993) 868--879; Howe--Stone 1983).
5. **Principal pivot transform literature has no transpose statistics.**
   Tucker 1960/1963 and Tsatsomeros, Linear Algebra Appl. 307 (2000)
   151--165 (arXiv math/9807132: domain-range exchange, involution, full
   pivot = inverse, P-invariance) contain no transpose-behavior statement.
6. **Adjacent structural theories do not contain mesh matrices.** Leontief
   substitution systems have the ancestral fact "every feasible basis has a
   nonnegative inverse" (Dantzig 1955; Veinott, Linear Algebra Appl. 1
   (1968) 181--194; quoted in Adler--Cosares, Oper. Res. 39 (1991)
   955--960), and the Leontief transpose duality is least-element versus
   greatest-element (Cottle--Veinott, Math. Programming 3 (1972) 238--249)
   — order-theoretic, not counting-theoretic; mesh columns have two `+1`
   entries, so mesh matrices are not (pre-)Leontief. The Moebius/poset
   reciprocity angle (Stanley-type) yielded nothing beyond analogy. No
   AR-quiver-specific counting-symmetry statement was found; the folklore
   `mod A ~ (mod A^op)^op` reversal gives no matrix-level statement.

## 2. Ranked leads (for the decision package; no new route is opened)

1. **Oriented-matroid complementarity duality.** Todd, SIAM J. Algebraic
   Discrete Methods 5 (1984) 467--485; Fukuda--Terlaky, J. Oper. Res. Soc.
   Japan 35 (1992). The OM of `[I|K]` has Gale dual realized by `[-K^T|I]`,
   and Todd's complementarity structure is preserved under OM duality: the
   one classical framework in which `K -> K^T` is literally a duality of
   the complementary-basis system. Consistent with (and sharpening) the
   claim-94 caution: the missing ingredient is the fixed reorientation
   `-K^T -> K^T` plus the orthant-containment (not point-containment)
   predicate.
2. **Hammocks.** Ringel--Vossieck, Proc. LMS 54 (1987) 216--246 (already
   thread infrastructure, claims 95--96): hammock functions are the
   rows/columns of `H=K^{-1}` on supports, with built-in source/sink
   reversal and a poset classification; the natural home of the structural
   input that the Igusa--Todorov audit
   (`results/op-invariance/igusa_todorov_mesh_failure_audit.md`) shows the
   synthetic failures lack.
3. **Hidden-Z/least-element placement.** Pang, Linear Algebra Appl. 23
   (1979) 201--215; CPS sections 3.11 and 4.8 (the transpose of hidden-K
   governs n-step vectors). Deciding whether mesh matrices are hidden-Z (or
   where they sit relative to that class and its transpose) would either
   import least-element machinery or explain why that machinery cannot see
   the symmetry.

## 3. Evidence grades

- Exact-pinned locally (file+line above): Murty Ex. 3.63; CPS 3.11
  transpose facts and Example 3.11.20; CPS 6.6.22--6.6.23; INS discussion.
  Local artifacts: `references/items/books/murty-lcp-lnlp-webbook/`,
  `references/items/books/cottle-pang-stone-linear-complementarity-problem/`
  with derived texts as cited.
- Identity/abstract only (do not import statements without reading):
  Morris 1988; Kelly--Watson 1979; Gowda 1990/1993; Todd 1984;
  Fukuda--Terlaky 1992; Veinott 1968; Cottle--Veinott 1972; Zacharia 1983;
  Klasz--Marczinzik--Thomas arXiv:2501.09447.
- Unverified content (flagged): Dantzig--Veinott, Math. OR 3 (1978)
  102--103 (access rate-limited during sweep).

## 4. Strand disposition

Support task A is closed with verdict: the reciprocity conjecture appears to
be new; general theory confirms that its truth, if it holds, must come from
mesh/translation structure, since both the determinantal shadow (fact 3) and
the signed/degree theory (fact 4) are automatically symmetric while the
transpose-sensitivity of finer cone statistics is a documented general
phenomenon (fact 2). Claude proceeds to strand S2 (E-orthogonality) per the
mandate ordering.

## Proposed ledger changes

- Record support task A as closed (bounded negative report, this note) in
  the next synchronization; fold Section 2's ranked leads into the eventual
  decision package. No claim statuses change; no new route is opened.
