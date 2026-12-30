# New diamond and v2 directed tables still have exact mixed tensor capacity

Date: 2026-07-22T16:11:13+09:00
Agent: codex
Status: verified-computationally

The diamond mutation pool and explicit v2-transport pool were mixed with the
13 previously recorded tensor pools.  All 27 pair products containing a new
pool have exact unrestricted capacity equal to product rank.  Among the
rank-at-most-four pools, all 121 triples containing a new pool also have exact
capacity equal to product rank.  Combined with claims 25 and 27, this closes
all 105 pair products in the expanded 15-pool list and all 286 triples in the
expanded 13-pool rank-at-most-four list.

The exact scopes, commands, machine decisions, solver provenance, and
limitations are in
[mixed-new-pool-capacity-gf2.md](../../../results/boundedness-counterexample/mixed-new-pool-capacity-gf2.md).

## Canonical implications

The newly found directed geometries do not complement any recorded pool at
two factors or any recorded rank-at-most-four pool at three factors.  Further
blanket tensor recombination now has low expected value; resume it only for a
new factor with a predicted graph break, or a structural mechanism beyond
these finite relation tables.
