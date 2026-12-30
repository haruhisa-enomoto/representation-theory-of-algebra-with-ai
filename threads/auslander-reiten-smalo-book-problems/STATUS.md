# Current status of the Auslander--Reiten--Smalø list

P11 comparison kernel and radical layers update: 2026-12-23T12:52:03+09:00 by Codex

P7 lifting criteria update: 2026-12-23T12:41:01+09:00 by Codex

C3 and C2 Artin update: 2026-12-23T12:15:33+09:00 by Codex

P9 Artin update: 2026-12-23T11:54:52+09:00 by Codex

P6 Artin update: 2026-12-23T11:52:25+09:00 by Codex

P1, P2 and P4 update: 2026-12-23T11:43:49+09:00 by Codex

P8 full Artin update: 2026-12-23T11:38:58+09:00 by Codex

C13 update: 2026-12-23T11:35:59+09:00 by Codex

C5 split biserial update: 2026-12-23T11:07:12+09:00 by Codex /root

C7 counterexample audit: 2026-12-13T08:12:38+09:00 by Codex

C1 block criterion update: 2026-12-16T03:17:48+09:00 by Codex

Status snapshot: 2026-08-02; C8–C12 updated 2026-10-07T08:56:15+09:00
C4 full-Artin literature resolution and proof audit: 2026-10-31T07:29:46+09:00 by /root
P3 resolution update: 2026-09-05T23:14:43+09:00 by codex
P4 field-scope resolution update: 2026-09-06T06:26:36+09:00 by codex
P9 field-scope resolution update: 2026-09-06T06:54:28+09:00 by codex
P9 structural follow-up: 2026-09-06T07:07:41+09:00 by codex
P9 path-algebra classification: 2026-09-06T07:23:15+09:00 by codex
P9 ownership transfer: 2026-09-06T07:27:59+09:00 by codex
P8 infinite split-field resolution update: 2026-09-06T07:50:20+09:00 by codex
P8 publication-novelty audit: 2026-09-06T08:00:21+09:00 by codex
P6 algebraically closed field-scope resolution: 2026-09-06T08:26:57+09:00 by codex
C4 perfect-field resolution and C1 consequence: 2026-09-06T09:04:57+09:00 by codex
P7(c) Artin-algebra refutation: 2026-09-06T23:26:13+09:00 by codex
P11 partial classification, P7(b) lifts, and 1978 source intake: 2026-09-08T16:04:10+09:00 by codex
P7(c) common-field obstruction: 2026-09-10T01:09:17+09:00 by /root

This report assumes the statements and notation in [`QUESTIONS.md`](QUESTIONS.md).
It records what later literature establishes, how the questions meet the
existing repository, the corrected full-Artin resolution status of `P10`,
and the agent-proved finite decision procedures for `P1`–`P3` and the
Artin tests for `P4`, `P6` and `P9`, the
block criterion for `P8` over all Artin algebras, and the
full-Artin literature proof of `C4` and the separate agent-proved
bounded-fiber theorem with its ordinary Brauer--Thrall consequence.

## Reading the status labels

- **Open** means that the full statement in the book's Artin-algebra scope is
  still explicitly treated as open by a checked source or by an existing
  source-audited repository claim.
- **Partial** means that a checked theorem settles a narrower field or algebra
  class, but not the full book statement.
- **Solved in the stated field-algebra setting** means that later literature
  supplies the requested characterization in the setting in which the book
  defines the problem.
- **Solved in full Artin scope** means that a checked theorem matches the
  book's full algebra class and requested conclusion. For `P10` this includes
  both printed alternatives. The new `P3` status is `proved/agent`, with a
  finite module-theoretic procedure and an explicit linear-algebra algorithm
  over fields; it has not been owner-checked.
- **No general resolution located** is deliberately weaker than **open**. It
  records the result of the targeted search through the snapshot date when no
  sufficiently current primary source explicitly certified the general status.
- A July 2026 arXiv v1 result is labeled **fresh preprint** even when its
  theorem statement is unambiguous.

## Principal conclusions

[C7](QUESTIONS.md#c7-a-self-extension-forces-infinite-projective-dimension) is refuted over F₂ by [fd-atlas-problem-resolution:86](../fd-atlas-problem-resolution/CLAIMS.md#86-a-loop-at-finite-global-dimension). The same example refutes the weaker global-dimension assertion reported in the book. The one-dimensional and algebraically closed cases remain valid.

The audited OpenAI counterexamples (2026-10-07) and the December 2026 integral ARC/GSC constructions refute `C8`–`C13` over **every field** (and ARC over every nonzero commutative ring): `C8`–`C10` and `C12` fail over every field via [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) / `PALOMAR-2026-12-24-000158` (`auslander-reiten-counterexample:1, 77`), and `C11` (FDC) and `C13` (GSC) fail over every field at `proved/literature` level via [`hexagon:2612.01488v1`](https://hexagonmath.org/2612.01488v1) / `PALOMAR-2026-12-23-000024` (`gorenstein-symmetry-counterexample:255`). After Chang–Tang’s perfect-field result, [the endolength proof](notes/2026-12-23-121533-endolengths-in-infinitely-many-ar-components.md) covers C3 and C2 over Artin algebras.

Chen–Chen–Wen–Xia's arXiv:2610.38813v1 proves `C4` for every Artin
algebra, including mixed characteristic and inseparable residue division
algebras. The [main-proof audit](notes/2026-10-31-072946-composition-factor-paper-audit.md)
passes; [Claim 10](CLAIMS.md) records the theorem at `proved/literature`.
The earlier [Claim 6](CLAIMS.md) remains `proved/agent` for finite-dimensional
algebras with separable semisimple quotient: a uniform finite bound on
composition-vector fibers characterizes finite type, and over infinite
fields the proof gives ordinary Brauer--Thrall II, hence `C1`. The new
paper does not extend these stronger conclusions to arbitrary Artin
algebras; Claim 11 now identifies the exact block condition for C1.

Among `P1`--`P11`, `P5` has a direct post-book solution in the
finite-dimensional field-algebra setting. P1 and P2 have finite procedures for all Artin algebras.
P4 has an incidence criterion in that generality. `P3` now has an agent-proved finite restriction test
for arbitrary Artin algebras, with construction of a middle term on positive
instances. Its historical explicit openness confirmation was in 2020. A
subsequent source correction identifies the 1998 Smalø--Venås theorem solving
both variants of `P10` in the full Artin-algebra scope. The second campaign
result solves `P4` for all finite-dimensional algebras over algebraically
closed fields by explicit finite polynomial-ideal tests. The third solves
`P9` in algorithmic form in the same field scope: constructible-set
dimension tests decide finiteness of modules with proper waists. The fourth
result answers `P8` over infinite split fields, where its finiteness property
is equivalent to finite representation type. In infinite type one
indecomposable has a projective line of nonisomorphic indecomposable
quotients, with a common indecomposable kernel type. The fifth result gives
an algorithmic answer to `P6` for all finite-dimensional algebras over
algebraically closed fields: a finite list of projective-cover/kernel types
and explicit polynomial rank-locus dimension tests. It does not supply a
general quiver-only classification or establish publication novelty.
Claim 7 refutes P7(c) in its full Artin-algebra scope. The rings
`F_p[t]/(t^3)` and `Z/(p^3)` have equivalent stable categories, but no
additive projective-preserving functor in the displayed direction induces
an equivalence. This uses the book's general commutative Artin base.
The [common-field continuation](notes/2026-09-10-010917-inseparability-obstructs-common-field-stable-lifts.md)
now also refutes the k-linear assertion over imperfect fields: if
c∈k\k^p and L=k[a]/(a^p−c), then L[t]/(t³) and
k[z]/((z^p−c)³) are k-linearly stably equivalent, but no k-linear
additive lift in the displayed direction induces an equivalence.
The proof covers arbitrary projective additions to the functor images.
This strengthens the existing P7(c) resolution without a new count.
Claim 15 settles the perfect-field existence question in finite type. The infinite-type case remains unresolved. The Artin theorem for P8 now covers every block, including finite ones. The Artin criteria for P6 and P9 also cover arbitrary residue fields. Claims 15–16 give general structural criteria for P7(a)–(b).

Claims 8–9 now give a finite-field boundary for P11 and P7(b).
Among local uniserial algebras over a finite field, symmetry is
preserved under additive stable equivalence at Loewy length at
least three, while it can fail in length two. The length-two family
admits half-exact lifts but no exact projective-preserving lift
between distinct twists. The owner-supplied Fuller–Haack–Hullinger
(1978) paper supplies classical stable-equivalence ingredients and
the theorem used at length at least four; it also directly covers
the known stable equivalence in Claim 7. These are proper-class
results. See Claims 15–18 for the later general criteria for lifting and symmetry.

The P9 results are owned by [`finite-waist-type`](../finite-waist-type/LEDGER.md).
Its Claim 1 is the general decision procedure. A structural description
is available in the radical-square-zero case: its Claim 2 characterizes
finite waist type by the absence of parallel arrows and four-cycles in
the separated quiver, and counts the modules explicitly. This includes
connected wild examples. Its Claim 3 gives the structural classification for
finite acyclic path algebras over infinite fields: unique directed paths
and no four-arrow rectangle, with explicit representatives for all waist
modules. A general structural classification for arbitrary bound-quiver
algebras remains separate from the algorithmic solution.

## Conjectures

| ID | Status in the book's full scope | Strongest checked later result | Repository relation |
|---|---|---|---|
| `C1` | Proved for connected infinite Artin algebras. Refuted under the literal infinite-set reading for arbitrary products. | An infinite ordinary-length family exists precisely when some infinite-type block has infinite central residue field. | [Claim 11](CLAIMS.md#11-ordinary-brauerthrall-families-are-detected-blockwise). [Artin proof](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md) |
| `C2` | **Proved/agent in full Artin scope** | One component forces finite type by C3. | [Claim 14](notes/2026-12-23-121533-endolengths-in-infinitely-many-ar-components.md) |
| `C3` | **Proved/agent in full Artin scope** | Infinitely many endolengths each meet infinitely many components. The ordinary component assertion is also stated in [Tang v2](https://hexagonmath.org/2612.00281v2). | [Claim 14](notes/2026-12-23-121533-endolengths-in-infinitely-many-ar-components.md) · [BT2 dependency](../brauer-thrall-ii-simpler-proof/CLAIMS.md) |
| `C4` | Proved/literature in full Artin scope | Chen–Chen–Wen–Xia, arXiv:2610.38813v1, Theorem 1.1 passes the main-proof audit. Claim 6 retains its stronger bounded-fiber and ordinary Brauer–Thrall conclusions under its separability hypotheses. | [Claim 10](CLAIMS.md); [audit and comparison](notes/2026-10-31-072946-composition-factor-paper-audit.md). |
| `C5` | Open | Chen–Xing–Zhang prove the count for every Artin stable partner of a split selfinjective biserial algebra over any field. Xi–Zhang cover principal centralizer matrix algebras over any field and Frobenius-finite algebras over an algebraically closed field. Over algebraically closed fields, one source of Loewy length `≤ 4` or with a suitable nonnegative grading modulo a socle ideal also suffices (`stable-simple-rank:97–98`, `proved/agent`). | [stable-simple-rank:95–98](../stable-simple-rank/CLAIMS.md) (`proved/agent`). Distinct from module `ARC` in `C10` and adjacent to `P7` and `P11`. |
| `C6` | Open | Proved for representation-finite algebras over algebraically closed fields ([`arXiv:2608.23132v1`](https://arxiv.org/abs/2608.23132v1)); general Cartan determinant conjecture remains open. | Owned by [`cartan-determinant-proof`](../cartan-determinant-proof/LEDGER.md) and [`cartan-determinant-counterexample`](../cartan-determinant-counterexample/LEDGER.md), and represented as isolated Claim 45 in [`homological-implications`](../homological-implications/CLAIMS.md). |
| `C7` | Refuted, audited literature | A three-dimensional simple over F₂ has a nonzero first self-extension despite finite global dimension. Take the opposite algebra for left modules. | [Proof and scope](../fd-atlas-problem-resolution/notes/2026-12-13-081238-tang-no-loop-audit.md) |
| `C8` | Refuted over every field (`proved/literature` + Lean `PALOMAR-2026-12-24-000158`) | Over every field `k`, `Γ_k` (`hexagon:2612.03817v1` Thm C) has infinite dominant dimension and is not self-injective; earlier witness over `F₂(q,H₁,H₂)` in Oct 7 audit. | [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) · `PALOMAR-2026-12-24-000158` · [Oct 7 audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| `C9` | Refuted over every field (`proved/literature` + Lean `PALOMAR-2026-12-24-000158`) | Over every field `k`, a nonzero simple `S` has `Ext^j(S, Δ_k) = 0` for every `j ≥ 0` (`hexagon:2612.03817v1` Thm A); earlier witness over `F₂(q,H₁,H₂)` in Oct 7 audit. | [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) · `PALOMAR-2026-12-24-000158` · [Oct 7 audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| `C10` | Refuted over every nonzero commutative ring and every field (`proved/literature` + Lean `PALOMAR-2026-12-24-000158`) | Over every nonzero commutative ring `R`, a finite-free nonprojective rank-one module satisfies `Ext^i(M, M ⊕ Δ_R) = 0` for every `i > 0` (`hexagon:2612.03817v1` Thm A, `hexagon:2612.03868v1`); earlier witness over `F₂(q,H₁,H₂)` in Oct 7 audit. | [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) · `PALOMAR-2026-12-24-000158` · [Oct 7 audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| `C11` | Refuted over every field (`proved/literature` + `proved/agent`) | Over every field `k`, Corollary B of `hexagon:2612.01488v1` gives infinite little finitistic dimension (`proved/literature`); also cyclic-averaging witnesses in `openai-homological-counterexample-audit:5` (`proved/agent`) and Oct 7 audit (`ℂ`, `F₂(q,H₁,H₂)`). | [`hexagon:2612.01488v1`](https://hexagonmath.org/2612.01488v1) · `PALOMAR-2026-12-23-000024` · [Oct 7 audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| `C12` | Refuted over every field (`proved/literature` + Lean `PALOMAR-2026-12-24-000158`) | Over every field `k`, a nonzero simple `S` has vanishing regular `Ext^j(S, Δ_k) = 0` in every degree `j ≥ 0` (`hexagon:2612.03817v1` Thm A); earlier witness over `F₂(q,H₁,H₂)` in Oct 7 audit. | [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) · `PALOMAR-2026-12-24-000158` · [Oct 7 audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| `C13` | Refuted over every field (`proved/literature` + Lean `PALOMAR-2026-12-23-000024`) | For every field some finite-dimensional R has finite left and infinite right regular injective dimension. | [Gorenstein symmetry, claim 255](../gorenstein-symmetry-counterexample/CLAIMS.md#255-gorenstein-symmetry-fails-over-every-field) · [Enomoto, Theorem A](https://hexagonmath.org/2612.01488v1) · `PALOMAR-2026-12-23-000024` · [Tang v2 audit](../gorenstein-symmetry-counterexample/notes/2026-12-15-072115-audit-of-tang-v2-on-gorenstein-symmetry.md) |

### Scope notes for the conjectures

The ordinary-length assertion requires infinite residue field on a representation-infinite central factor. The ring underlying a product can be infinite even when every representation-infinite factor is finite. [Proof audit](../fd-atlas-problem-resolution/notes/2026-12-04-085536-tang-endolength-brauer-thrall.md)

For `C4`, finite fields do not trivialize uniqueness by composition
factors. The repository's Claim 6 uses arbitrarily many irreducible polynomials of one
degree, then bounds both restriction multiplicity and the number of
classes that can become isomorphic after restriction. Representation
finiteness does not conversely imply uniqueness: the two projectives of
the radical-square-zero oriented two-cycle give a counterexample.
The new full-Artin proof instead combines a composition-preserving corner
replacement with a finite-field counting argument and an infinite-field
graded-support argument. Uniqueness is essential to that argument; it
does not prove the arbitrary-Artin bounded-fiber characterization.

Chang–Tang [v2](https://arxiv.org/abs/2607.24466v2) proves C3 over perfect fields. [Tang’s Hexagon v2](https://hexagonmath.org/2612.00281v2) states the Artin result and flags one external dependency. Claim 14 uses a different first-family input and a direct two-map argument on restriction.

For `C9` and `C10`, the book's statement that the conjectures are equivalent
is correctly read at universal scope: validity for every Artin algebra is
equivalent. The audited repository does not identify `GNC(A)` and `ARC(A)` for
one fixed algebra `A`.

The useful part of the `C11` implication neighborhood is side-sensitive. For a
fixed algebra the audited statements include

```text
FDC_R(A) => SNC_L(A),          FDC_L(A) => SNC_R(A),
(FDC_L(A) and FDC_R(A)) => GSC(A).
```

One-sided `FDC_L(A)` alone does not currently give full `GSC(A)` in the
repository's checked conventions.

## Open problems

| ID | Current assessment | Strongest checked later result or search boundary | Repository relation |
|---|---|---|---|
| `P1` | **Solved in full Artin scope, proved/agent** | Compare lengths and project a finite generating set of Hom to the target top. A nonzero projection supplies an isomorphism at equal lengths. | [Procedure](notes/2026-12-23-114349-uniserial-type-and-maximal-length-over-artin-algebras.md) |
| `P2` | **Solved in full Artin scope, proved/agent** | In each infinite block the ordered simple layers must determine every uniserial. This suffices and is decided by a finite recursion. | [Claim 12](notes/2026-12-23-114349-uniserial-type-and-maximal-length-over-artin-algebras.md) extends [Bongartz, Theorem 1](https://doi.org/10.1006/jabr.1996.6845) beyond algebraically closed residue fields. |
| `P3` | **Solved in full Artin scope: proved/agent** | Given `0->K->P->V->0` with `P` finite projective and `c=ell(V)`, test whether restriction followed by top projection `Hom(K,U)->Hom(J^cP,U/JU)` is nonzero. Testing generators suffices; a successful map constructs `P/ker f`. Over fields this is a linear-algebra algorithm. | [Claim 1](CLAIMS.md); [proof and source audit](notes/2026-09-05-230806-uniserial-extension-decision.md). |
| `P4` | **Artin characterization, proved/agent** | Finitely many explicit incidence loci in Hom from indecomposable projectives to indecomposable injectives must be empty. Effective in finite uniserial type and over algebraically closed fields. | [Claim 2, Artin criterion](notes/2026-12-23-114349-uniserial-type-and-maximal-length-over-artin-algebras.md) · [elimination](notes/2026-09-06-062412-maximal-uniserial-length-criterion.md) |
| `P5` | **Solved in the stated field-algebra setting** | Bardzell--Green, *An invariant characterization of monomial algebras* (1999), give necessary and sufficient, presentation-independent conditions using finite abelian group gradings and first Hochschild cohomology of associated covering algebras. | Adjacent to the repository's work with monomial algebras, but no existing thread owns this characterization problem. |
| `P6` | **Solved in full Artin scope, proved/agent** | A division-ring dimension obstruction and surjectivity at one map per admissible presentation type decide finiteness. Over an infinite split field, check stars after excluding multiplicities and rectangles. | [Claim 4](CLAIMS.md#4-a-finite-criterion-for-almost-projective-finiteness) · [Artin proof](notes/2026-12-23-115225-almost-projective-finiteness-over-artin-algebras.md) · [algebraically closed multiplicity theorem](notes/2026-09-06-082657-almost-projective-finiteness-criterion.md) |
| `P7` | **Criteria for (a) and (b), (c) refuted in general: proved/agent** | The additive criterion uses successive linear obstructions after choosing representations over division rings. Half-exact and stronger lifts are described by one finite presentation with a ring action plus stable comparisons on finite lists. Every G lifts additively in separable finite type. The perfect-field infinite-type boundary remains open. | [Claim 15](notes/2026-12-23-124101-lifting-stable-diagrams-by-projective-additions.md), [Claim 16](notes/2026-12-23-124101-four-exactness-conditions-for-lifting-a-stable-equivalence.md), [Claims 7 and 9](CLAIMS.md) and the [common-field obstruction](notes/2026-09-10-010917-inseparability-obstructs-common-field-stable-lifts.md). |
| `P8` | **Solved in full Artin scope, proved/agent** | Every block with infinite underlying set must have finite representation type, and that suffices. Otherwise one indecomposable surjects onto a family of one composition vector of cardinality the central residue field. | [Claim 3](CLAIMS.md#3-finite-indecomposable-factor-module-sets) · [Artin proof](notes/2026-12-23-113858-one-indecomposable-covers-a-family-over-an-artin-algebra.md) · [fixed indecomposable kernel in the split field case](notes/2026-09-06-074728-finite-indecomposable-factor-modules.md) |
| `P9` | **Solved in full Artin scope, proved/agent** | Two recursions for simple-top and simple-socle modules and linear tests on extension spaces decide finiteness. On infinite blocks each admissible pair in the finite case gives one marked class. | [Artin proof](../finite-waist-type/notes/2026-12-23-115452-finite-waist-type-over-artin-algebras.md) · [Claim 1 and three quiver classifications](../finite-waist-type/CLAIMS.md) |
| `P10` | **Solved in full Artin scope** | Smalø--Venås prove that an Artin algebra is representation-infinite iff the self-module lengths of the endomorphism rings of its finitely generated indecomposables are unbounded. A bound over the Artin ground ring implies a bound over the endomorphism ring, so the second printed alternative follows as well. The [Artin proof](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md) gives the stronger Loewy-length assertion as well. | [`bounded-endomorphism-rings:1--2`](../bounded-endomorphism-rings/CLAIMS.md): self-module theorem `proved/literature`; ground-ring corollary `proved/agent`. |
| `P11` | **General criterion and positive cases: proved/agent** | One kernel over the socle quotient and the trace extension condition characterize symmetry. With separable residue on both sides each block of length at least three has a Nakayama representative trivial on the radical grading. Symmetry follows for radically graded blocks in this range, including all of length three. The general higher correction remains open. | [Claim 17](notes/2026-12-23-125203-symmetry-from-one-kernel-over-the-socle-quotient.md) and [Claim 18](notes/2026-12-23-125203-the-first-radical-layer-of-the-nakayama-automorphism.md), using [stable-simple-rank:38](../stable-simple-rank/CLAIMS.md#38-realization-of-simple-minded-systems-by-stable-equivalences-of-morita-type). See [Claim 8](CLAIMS.md#8-symmetry-loss-for-finite-field-local-uniserial-algebras-occurs-only-in-length-two) for the finite-field uniserial boundary. |

## Relation to the repository foundations and threads

The project foundations contribute two load-bearing scope guards rather than
new conjecture statuses:

1. a universal implication may change the algebra and need not hold for one
   fixed algebra; and
2. duality changes module side, so opposite-side implications may not be
   silently reported as same-side statements.

Those guards are essential for `C9`--`C13`. The exact implication ownership is
already centralized in [`homological-implications`](../homological-implications/LEDGER.md),
so this thread links to those claims instead of duplicating their proofs.
Its own claim catalog contains the P3, P4, P6 and P8 results and the C4/C1
Galois descent package, together with the full-Artin literature theorem
in Claim 10; P9 is owned by
[`finite-waist-type`](../finite-waist-type/CLAIMS.md). `C6` and `C13` retain their
dedicated proof, counterexample, and paper-audit threads. The remaining entries
entered the repository initially as a status catalog. The later
owner-authorized union campaign selected and resolved P3, P4, P6, P8, P9
and C4 at their recorded scopes. C1 is a consequence of the earlier
Galois-descent proof in its infinite-field scope, not of the new
full-Artin C4 theorem. The October 31 literature audit adds no campaign resolution.

## Checked primary sources and locators

- Liang Chen, Zhenxian Chen, Yongyi Wen and Weiheng Xia,
  *Composition factors and finite representation type*, arXiv:2610.38813v1,
  Theorem 1.1; `main_5_.tex`, lines 209–212 and 3053–3100.
  The [audit](notes/2026-10-31-072946-composition-factor-paper-audit.md)
  records the full dependency review, external input checks, and comparison.
- Auslander–Reiten–Smalø, Open Problem (7)(c), printed p. 412;
  Section II.1, pp. 26 and 28, for Artin R-algebras and additive
  R-linear functors. All three passages were checked against the scan.
- Nan Gao, Julian Külshammer, Sondre Kvamme, and Chrysostomos Psaroudakis,
  *A functorial approach to monomorphism categories II: Indecomposables*,
  arXiv:2303.07753v3, `main.tex`, lines 1994–2017: the known stable
  equivalence of length-three local uniserial rings with a common residue
  field. The additive nonlifting argument is supplied in Claim 7's proof.

- Wen Chang and Quanyu Tang, *Infinitely Many Components of the
  Auslander--Reiten Quiver over Perfect Fields*, arXiv:2607.24466v1. Abstract,
  conjecture and main theorem: `references/items/arxiv/2607.24466v1/source/rep-inf-comp-inf.tex`,
  lines 121--127 and 151--168.
- Victor Blasco, *On Artin algebras whose indecomposable modules are
  determined by composition factors*, arXiv:2504.18021v1. Abstract and scope:
  `references/items/arxiv/2504.18021v1/source/arxiv-source.tex`, lines 142--164.
- Changchang Xi and Jinbi Zhang, *New invariants of stable equivalences and
  Auslander–Reiten conjecture*, arXiv:2207.10848v5, TeX 148–154, 188–193,
  487–531 and 853–887.
- Pengyun Chen, Bohan Xing and Zhen Zhang, *Simple-minded systems over
  self-injective biserial algebras*, arXiv:2612.34085v1, Theorem 6.5 and
  Corollary 6.6, TeX 1439–1485. [Proof audit](../stable-simple-rank/notes/2026-12-23-110712-chen-xing-zhang-simple-minded-systems-and-the-stable-simple-count.md).
- Qiyue Tang (contributor), [hexagon:2612.01270v1](https://hexagonmath.org/2612.01270v1), TeX 115–138, 193–884. [Proof audit](../fd-atlas-problem-resolution/notes/2026-12-13-081238-tang-no-loop-audit.md).
- Kiyoshi Igusa, Shiping Liu and Charles Paquette, *A proof of the strong no
  loop conjecture*, arXiv:1103.5361v1. Finite-dimensional elementary scope:
  source lines 509--530.
- Birge Huisgen-Zimmermann, *The geometry of uniserial representations of
  finite dimensional algebras*, arXiv:1407.2384v1. Scope and the isomorphism
  test: source lines 83--101 and 1201--1207.
- Birge Huisgen-Zimmermann, *The geometry of uniserial representations III:
  finite uniserial type*, arXiv:1407.2385v1. Scope, decision procedure and
  Algorithm 5.10: source lines 72--120, 1173--1207 and 2028--2065.
- Gabriella D'Este, Fatma Kaynarca and Derya Keskin Tütüncü, *The isomorphism
  problem for uniserial modules over an arbitrary ring*, arXiv:1910.06173v1.
  Open general status and partial result: source lines 63--104.
- Gabriella D'Este, Fatma Kaynarca and Derya Keskin Tütüncü, *Extensions of
  uniserial modules*, Rend. Sem. Mat. Univ. Padova 144 (2020), 73--86,
  doi:10.4171/rsmup/57. The introduction states `P3`; the acknowledgment on
  p. 86 says it was still open.
- Michael J. Bardzell and Edward L. Green, *An invariant characterization of
  monomial algebras*, Comm. Algebra 27 (1999), 2331--2344,
  doi:10.1080/00927879908826567. The published abstract states the necessary
  and sufficient invariant conditions.
- Fatma Kaynarca, Gabriella D'Este and Derya Keskin Tütüncü, *Almost
  Projective Modules Over Non-Hereditary Algebras*, Contemporary Mathematics
  785 (2023), 167--177, doi:10.1090/conm/785/15784. Published abstract.
- Maurice Auslander, Edward L. Green and Idun Reiten, *Modules with waists*,
  Illinois J. Math. 19 (1975), 467--478, doi:10.1215/ijm/1256050749.
  Proposition 1.4 on pp. 469--470 and Corollary 1.5 on p. 470 give the
  uniform length bound used for P9. Both pages were checked against source
  images; derivative:
  `references/derived/text/auslander-green-reiten-modules-with-waists.txt`.
- K. R. Fuller, J. Haack and H. Hullinger, *Stable Equivalence of
  Uniserial Rings*, Proc. Amer. Math. Soc. 68(2) (1978), 153–158,
  doi:10.1090/S0002-9939-1978-0463231-9. Theorem 1, p. 154, gives
  radical-quotient restrictions and a sufficient criterion for stable
  equivalence of local uniserial rings. Theorem 4, pp. 155–156, gives
  the commutative classification; Examples 6(1)–(2), p. 157, give the
  skew-polynomial stable-center comparison and the mixed-characteristic
  pair used in Claim 7. The relevant pages of the owner-supplied
  published scan were visually checked. [Source intake and uses](notes/2026-09-08-160410-finite-field-uniserial-symmetry-and-stable-lifts.md#checked-source-and-canonical-intake).
- Guodong Zhou and Alexander Zimmermann, *Auslander--Reiten conjecture for
  symmetric algebras of polynomial growth*, arXiv:1005.1150v1.
  Algebraically closed field convention: source lines 191–192.
  Domestic symmetric closure under stable equivalence: lines 798–810,
  with its representation-infinite context at lines 826–841.
- Kevin Schlegel, *Exact Structures and Purity*, arXiv:2406.19952v2 / Advances
  in Mathematics 479 (2025). Generalized second Brauer--Thrall formulation:
  `references/items/arxiv/2406.19952v2/source/main.tex`, lines 799--805.
- Raymundo Bautista, Efrén Pérez and Leonardo Salmerón, *A representation
  embedding for algebras of infinite type*, arXiv:2406.03370v2. Endolength
  definition and scope: source lines 204--230 and 286--300.
- Klaus Bongartz, *Representation embeddings and the second Brauer--Thrall
  conjecture*, arXiv:1611.02017v5. The `k`-split polynomial representation
  embedding used for `P10`, and the restricted Kronecker embedding used
  for `P8`: source lines 21--22, 54--66, 89--94 and 754--769.
- Sverre O. Smalø and Stig Venås, *Lengths of endomorphism rings of finitely
  generated indecomposable modules over artin algebras*, Archiv der Mathematik
  70 (1998), 182--186. Exact `P10` theorem and book pointer: p. 182; proof
  completed on p. 185. Reusable derivative:
  `references/derived/text/smalo-venas-lengths-endomorphism-rings.txt`.

For the exact current homological statuses and implications, the primary
evidence is already packaged in the linked `homological-implications` claims,
the Cartan-determinant Claim 1, and the Gorenstein-symmetry paper-audit ledger.

## Search limitations

The audit used the local source catalog first, then targeted title, statement,
author, citation, arXiv, publisher and journal searches through 2026-08-02.
Negative searches cannot certify nonexistence. Later agent proofs are recorded separately from the original search. The report should be revisited if
the submitted `P9` manuscript appears publicly. The P9 proof note records the targeted
2026-09-06 source and forward-citation audit; it does not certify novelty.
The P8 proof note records its separate targeted search and fully paginated
Bongartz forward-citation check. The P8 classification is an agent-proved
corollary of his embedding theorem. The subsequent [novelty assessment](notes/2026-09-06-075748-p8-publication-novelty-audit.md)
checks the 2016 first version and Ringel's published 2004 example. It
identifies no substantive new ingredient in either the characterization
or the stronger pencil. An explicit P8 formulation elsewhere was not
found; this does not support claiming publication novelty.

The September 8 [P11 proof and source intake](notes/2026-09-08-160410-finite-field-uniserial-symmetry-and-stable-lifts.md)
records the book and Zhou–Zimmermann citation checks, both incomplete
because Semantic Scholar returned HTTP 429, and the directly checked
Fuller–Haack–Hullinger scan. The finite-field deductions use classical
ingredients; publication novelty is uncertified.
