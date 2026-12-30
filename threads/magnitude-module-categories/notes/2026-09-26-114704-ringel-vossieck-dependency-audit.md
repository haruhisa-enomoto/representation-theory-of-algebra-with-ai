# Ringel–Vossieck dependencies in the current magnitude manuscript

Date: 2026-09-26T11:47:04+09:00
Agent: Codex (GPT-6)
Scope: dependency audit of the current manuscript, its direct appendix, and
the September 22 generalization brief. This is not a new complete proof audit
or a manuscript revision. Existing mathematical evidence statuses are unchanged.

## Conclusion

The magnitude conjecture still has a proof within the paper that does not
use Ringel–Vossieck's *Hammocks* as an external input. The required directed
quotient results have direct proofs in Appendix A. The main-text proof often
uses RV instead, but the appendix supplies an alternative for every such
input needed by directed deletion, including its equality implication.

The entire collection of results in the paper is not self-contained relative
to RV. The general poset theorem, Theorem 4.5 / introductory Theorem C,
uses results from RV for arbitrary representation-finite posets over arbitrary
fields. That broader structural theory is not proved in Appendix A.
Lemma 4.3 is also an explicitly imported RV statement; Appendix A.2 proves
the instance needed for the directed quotient, not the lemma's full scope.

This additional dependency arose from the September 22 proposal to state
the poset magnitude theorem in its generality. It did not arise from the
general Serre, extension-support, or graded-interval arguments.
The revision brief correctly named RV as a source but did not make the
resulting difference in self-containment prominent enough.

## Exact revision checked

- Current TeX:
  blob `f03a315e6ec5cdace2c857bccae80ec8669451dd`.
- Last commit changing that TeX: `d206f6600`, September 25, 2026.
- Writing state:
  September 25, 22:16:18; 32-page PDF, six main sections and Appendices A–B.
- The proof map still
  describes the September 22 source. It is useful provenance but does not
  identify all current labels or the subsequent owner-directed removals.

The owner has been reading the manuscript after stopping its review loop.
In particular, the earlier functorial interpretation subsection was deleted
on September 25. This audit does not propose reinstating it.

## 1. What Appendix A proves directly

All four parts work in Setting 4.6: a basic representation-finite
representation-directed algebra over the standing algebraically closed field,
with a primitive idempotent e and

    B=A/AeA,       𝒟=(mod A)/[mod B],       d_X=dim_k Xe.

| Result needed by deletion | Current internal proof | RV needed for that proof? |
| --- | --- | --- |
| Boundary multiplicity one, Proposition 4.12 / `prop:boundary-one` | Appendix A.1, lines 2500–2569: finite kernel types, scalar endomorphisms, injectivity, and AR duality | No |
| Height and radical-depth formulas, Proposition 4.15 / `prop:height` | Appendix A.2, lines 2571–2599: topological induction using the boundary arrows and AR translation | No |
| Explicit equivalence 𝒟 ≃ T-Sp, Proposition 4.18 / `prop:poset-equivalence` | Appendix A.3, lines 2601–2692: fullness by induction; essential surjectivity through an explicit module quotient and Ext vanishing | No |
| χ(𝒟)≥1 and its thinness/width equality criteria, Corollary 4.20 / `prop:intrinsic` | Appendix A.4, lines 2694–2783: chains of upward-closed subsets, commutative squares, two filtrations, and the evaluation identities | No |

The arrow count used by A.4 is also proved internally: Lemma 4.16 /
`lem:height-count` applies the explicit height sum in Lemma 4.2 /
`lem:height-arrows`. The latter does not use RV.

The dependence order is:

    evaluation and quotient tau-sequences
      → A.1 boundary multiplicity
      → boundary arrows
      → A.2 height and the internal arrow count
      → A.3 explicit poset equivalence
      → A.4 inequality and equality
      → directed deletion.

A.3 uses boundary multiplicity and quotient tau-sequences, and does not
use the general poset theorem. A.4 uses that explicit equivalence and the
height already proved; its use of the two-filtration lemma is independent
of RV. In particular, the equality step has not disappeared: the
commutative-square argument excludes a three-element antichain when
L=|T|, and the last step proves the converse from the evaluation identities.

Theorem 4.22 / `thm:directed-deletion` needs Proposition 4.12 to make
δ=0 and Corollary 4.20 to make χ(𝒟)−1 nonnegative and detect equality.
The general compensation theorem supplies c≥r without RV. Thus both
uses of RV in this route can be discharged by the appendix. The graded
reduction and final biseriality argument introduce no further RV import.

This is independence from this particular paper. Ordinary AR theory,
Iyama's quotient theorem, standard forms, and the cited graded and
biseriality results remain external inputs of the present manuscript.

## 2. What remains imported for the general poset theorem

Theorem 4.5, at lines 1286–1363, starts with an arbitrary finite poset T
whose category T-Sp is representation-finite over an arbitrary field.
Its proof explicitly imports the following package:

| Input | Where it is imported in the current proof |
| --- | --- |
| Almost split sequences exact on total spaces and indexed subspaces | Item (a), lines 1304–1305; RV §1, p. 219 |
| The finite poset category's preprojective/mesh description, used to obtain split residue fields and its AR structure | Item (a), lines 1306–1308; RV §1, Theorem 2 and Corollary 4 |
| The distinguished source, sink, boundary objects and one-arrow boundary maps | Item (b), lines 1309–1316; RV §7, pp. 234–235 |
| The height/path-length input | Lemma 4.3, lines 1236–1244, applied at lines 1342–1346; RV §7 |
| L≥|T| and the equality-to-one-dimensionality criterion | Item (c), lines 1317–1320, used at lines 1349 and 1352–1354; RV §8, p. 237 |

The numerical arrow sum and the two-filtration/three-line arguments are
proved in the paper. The full package in this table is not.

The distinction is not just a missing cross-reference. Appendix A starts
with an actual finite-type directed module category and constructs a poset
from its primitive quotient. It does not prove that every finite-type poset
over every field arises in that setting, or establish its AR structure
independently. Using a general realization theorem to make that transfer
would itself add an external input.

The local RV source was checked at
`references/derived/text/ringel-vossieck-hammocks.txt):
§1, printed pp. 219–220 (lines 145–215), supplies the poset/preprojective
statements; §7, pp. 234–235 (lines 908–961), supplies the boundary and
quiver structure; §8, pp. 237–238 (lines 1069–1137), supplies the length
and equality facts. The source is Ringel–Vossieck, *Hammocks*, Proc. London
Math. Soc. (3) 54 (1987), 216–246,
[published article](https://doi.org/10.1112/plms/s3-54.2.216).

These are acknowledged literature dependencies, rather than assertions
left unsupported by any proof or source.

## 3. Where the broader dependency entered

The [consolidated proof](../SIMPLIFIED-PROOF.md), §§2–6, gives the specialized
quotient proof directly, and its literature list does not import RV.
Its [September 19 audit](2026-09-19-211636-mathematical-audit-of-simplified-proof.md)
specifically checked the boundary, height, equivalence, and equality steps.

Part 5 of the
[September 22 general-theory account](2026-09-22-180649-general-theory-inside-the-magnitude-proof.md)
then enlarged the claim to all representation-finite posets over any field.
Its proof invokes RV's general structure and length theorems. Section 6.1
of the writer brief
recommended presenting that theorem as a standalone result, with precisely
those imports. It also retained the direct appendix, but only for the
original module setting.

Consequently the present situation is consistent with the actual sources:
the original magnitude argument retained its direct replacement proofs,
while the extra poset theorem acquired a wider external dependency.
The prior brief should not be read as supplying an RV-independent proof
of every generalized result it recommended.

## 4. What would make the paper fully independent of RV

There are two distinct editorial choices:

1. Make the already established direct route the proof of the main theorem,
   while identifying Theorem 4.5 as a general consequence of RV. This is
   already mathematically supported, but the paper as a whole still uses RV.
2. Retain Theorem 4.5 at full scope and prove the necessary structure of
   finite-type poset subspace categories internally. This requires additional
   arguments; deleting citations or redirecting all references to Appendix A
   is insufficient.

For the second choice, the essential proof obligation is a structural
statement giving the finite directed split strict tau-category structure of
T-Sp, its boundary objects and maps, and the exactness of its AR sequences
on total spaces. The existing elementary height induction, arrow count,
upward-closed-set chains, commutative squares, and two-filtration proof could
then be formulated at that scope. A full mesh-category equivalence is stronger
than these later arguments need; it need not be the target of an internal
replacement. The missing structural proof has not been supplied in this audit.

The paragraph opening Section 4 (lines 1128–1130) is too broad when it says
that Appendix A proves the RV results “used here.” Its precise content is
that the appendix proves Propositions 4.12, 4.15, 4.18 and Corollary 4.20,
which suffice for directed deletion. It does not prove all the RV inputs
to Theorem 4.5. The final clause asserting independence of the directed
deletion theorem is supported by the checked dependency chain.

## Canonical implications

The current-state record should distinguish RV independence of the
specialized magnitude proof from the remaining imports in the general poset
theorem. Claim 131 already lists RV among its dependencies, so its statement
and evidence status need no correction. The other generalized claims do
not gain a new RV dependency. The live manuscript, previous writer brief,
claim catalog, and proof statuses are unchanged by this audit.
