# The weighted-projective-line bound is refuted in the literature

Date: 2026-09-06T06:12:35+09:00
Agent: codex
Evidence: refuted/literature

Bochao Kong, Yeqin Liu, and Yu Shen, *A counterexample to a
global-dimension bound for weighted projective lines*,
[arXiv:2608.23981v1](https://arxiv.org/abs/2608.23981v1), refute Kalck's
Conjecture 13.43 in the frozen 2023 Atlas, repository coordinate
[`FDA23-046`](../QUESTIONS.md#fda23-046-weighted-projective-line-global-dimension-bound).
The versioned source was fetched with
`uv run python tools/fetch_arxiv.py 2608.23981v1 --source-only` after a local
catalog lookup and public discovery.

## Exact match and proof check

The source `references/items/arxiv/2608.23981v1/source/draft3.tex`, lines
76--91, states the Atlas conjecture and a counterexample over `C`: a
13-dimensional algebra of global dimension 4 derived equivalent to the
weighted projective line of weight type `(2,3,3)`. The proposed upper bound
is 3, so this is an exact refutation, not a change of field or category.

The source proof was read in full. Its quiver has arrows
`0->1->2->3->4` and `2->5->6`, and its algebra is the radical-square-zero
quotient. The domestic weighted line has hereditary derived type affine
`E_6` (lines 114--150). A height function on the displayed tree increases
by one along every arrow. Shifting the hereditary simple modules by these
heights gives a tilting object whose endomorphism algebra is the indicated
radical-square-zero quotient (lines 152--213): positive products vanish in
hereditary Ext degree 2. The source consistently specifies right modules
and categorical path composition. Right-projective syzygies in the quotient
follow paths ending at a vertex; the longest directed path has length 4
(lines 219--243). There are seven vertices and six arrows, giving dimension
13. These computations agree with the theorem's hypotheses and conclusion.

This is a source audit, not a new counterexample produced by this campaign.
The preprint predates the campaign and must be excluded from target selection.

## Canonical implications

Mark `FDA23-046` refuted by literature and add it to the settled-conjecture
selection index. The Atlas catalog now has eight exact closures and 62
nonclosed entries. The union campaign continues to a different problem.
