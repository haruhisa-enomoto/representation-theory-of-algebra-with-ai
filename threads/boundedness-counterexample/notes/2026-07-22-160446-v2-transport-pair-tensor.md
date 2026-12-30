# The explicit v2-transport pair does not amplify in its six-letter tensor square

Date: 2026-07-22T16:04:46+09:00
Agent: codex
Status: verified-computationally

The previously found mutually all-degree Ext-orthogonal v2-transport pair
`M1,M2`, of dimension vectors `[2,0]` and `[6,2]`, was reconstructed directly
from matrices over `GF(2)`.  Adding all indecomposable projectives and
injectives gives six self-orthogonal split-residue letters.  The exact direct
compatibility number is two, there is no claim-20 three-module pattern, and
the unrestricted tensor-square word graph has maximum clique four, exactly
the tensor-product rank.

The explicit verifier avoids repeating the expensive module enumeration.
The full relation table, closure data, command, scope, and limitations are in
[v2-transport-pair-tensor-gf2.md](../../../results/boundedness-counterexample/v2-transport-pair-tensor-gf2.md).

## Canonical implications

The only recorded rank-two mutually orthogonal nonprojective pair remains a
valuable building block, but adjoining the natural projective/injective
letters supplies only two strong arrows and cannot amplify past rank in one
tensor square.  A continuation must add genuinely new directed geometry or
change the host; the explicit pair and this six-letter square need not be
recomputed.
