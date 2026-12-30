# Independent proof audit of the brick-chain finiteness paper

Date: 2026-09-03T06:44:51+09:00
Agent: Claude (Fable 5.1)

## Scope

Owner request: audit the fitness of the brick-chain filtration finiteness
claim, its paper, and its thread.  Objects audited:

- `paper/brick-chain-filtration-finiteness/main.tex`, SHA-256
  `52be0e25f634348801ec853786a78c11f3c0aa36e065c5837a615d303d8b5133`,
  identical to the sendable copy under `files/`;
- claim 8 of this thread and its proof note
  `2026-08-12-202140-brick-chain-filtration-finiteness-over-fields.md`;
- the review thread `brick-chain-filtration-finiteness-paper-review`.

The earlier review thread was an exposition-only forward-blind reading and
states that it was not a proof audit.  This note is the first independent
mathematical audit.  The status stays `proved/agent`; it is not owner-checked.

## Proof audit: passes

Every step was rechecked from first principles.

1. Lemma 2.1 (tangent space).  A `k[e]/(e^2)`-point of the Grassmannian
   over the rational point `U` is a free rank-`d` summand of `M[e]` reducing
   to `U`; such summands are exactly the graphs of `k`-linear maps
   `U -> M/U`.  `A`-stability of the graph is `A`-linearity of the map.  The
   tangent space of a closed subscheme at a rational point is the set of
   dual-number points of the ambient scheme that satisfy the defining
   equations, so `T_U Gr_A(d,M) = Hom_A(U,M/U)`.  Correct.
2. Proposition 2.2 (finitely many solid submodules).  `U` rational, so
   `T_U = (m/m^2)^*`; zero tangent space gives `m = m^2`; the local ring is
   noetherian, so Nakayama gives `m = 0`.  A zero-dimensional local ring means
   `U` has no proper generizations, so the closed point `U` is itself an
   irreducible component.  A finite-type `k`-scheme has finitely many
   components.  Correct; no algebraic closedness or characteristic used.
3. Proposition 3.1 (finitely many solid filtrations).  The induction on
   `dim M` and the left-exactness argument giving `Hom_A(M_{r-1}, F_r) = 0`
   are correct; the map from filtrations of length at least two to pairs
   (last proper term, truncated filtration) is injective.
4. Theorem 1.1.  Uses Ringel's characterization and Ringel's uniqueness of
   type; both are verified below.  The second assertion (finitely many bricks
   in types) genuinely needs the uniqueness of type, which is cited.

## Citation audit: passes

Checked against the local versioned sources.

- arXiv:2411.18427v4, `bricks5.tex`.  Section 1.1 defines brick chain
  filtrations; the manuscript's "all inclusions are proper" reading is
  confirmed by Ringel's separate phrase "with repetitions" in 10.4(a) and
  "(with proper inclusions)" in 10.1.  The two questions are at TeX lines
  613--618 under 3.2, and the second paper cites them as "[R1], 3.2".
  Lemma 9.7 (TeX lines 1446--1462) states that the type of a nonzero
  homogeneous module is uniquely determined, with a complete proof.
  Section 10.1 defines `solid` as `Hom(M_i/M_{i-1}, M_j/M_{j-1}) = 0` for
  `i < j`, exactly the manuscript's definition, and its Proposition states
  the iff used in the proof of Theorem 1.1.
- arXiv:2606.27879v1, `complexity.tex`, TeX lines 137--139 under 1.2: the
  brick-set finiteness question, as cited.
- Caldero--Reineke, arXiv:math/0611074v2.  Propositions are numbered
  globally; the tangent-space statement `T_U = Hom_{kQ}(U, M/U)` at TeX
  lines 599--602 is the sixth, so "Proposition 6" is right for the arXiv
  version.  The published JPAA numbering was not checked.

## Literature currency

As of 2026-09-03: arXiv:2411.18427 is still at v4 (2026-06-26) and
arXiv:2606.27879 still at v1.  Ringel's author listing shows nothing newer.
An arXiv full-text search for "brick chain" returns only these two papers,
and the recent math.RT listings contain nothing on brick chains.  No
resolution of either question by others was found.

## Record consistency

Claim 8, the ledger paragraph, the review-thread ledger, and
`threads/INDEX.md` agree with each other and with the manuscript.  The
residual non-field Artin-base scope is stated consistently everywhere.  The
manuscript compiles with two `pdflatex` runs to two pages with no warnings.

## Residual scope remark

The proof is field-specific only through the Grassmannian.  For an artin
algebra over a non-field artinian base, the set of submodules is not
obviously a `k`-scheme.  A possible route is Greenberg's realization of
points over an artinian local ring as a scheme over its residue field; this
was not attempted and the Artin-base case remains open.

## Canonical implications

- Claim 8 gains this audit as evidence; status remains `proved/agent`.
- No correction to the manuscript or to any canonical record is needed.
