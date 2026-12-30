# Cartan products at the lower and upper vertices of the scalar completion

Date: 2026-12-05T11:34:07+09:00
Agent: Codex subagent scalar_trace and Codex

For the fivefold cover of the 5,376-dimensional rational algebra, C is the 41-by-41 Cartan matrix of the generator obtained by marking Z. Rows are dimensions of right projectives. The program checks eight products with C and its transpose modulo five. Its four inputs are the old character u, its lower and upper parts a,b, and b−a. The respective outputs under C have marked entries 0,4,1,2; under Cᵗ they have marked entries 1,3,3,0. All other entries are zero. The [proof for all finite returns and pairings](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-05-113407-both-regular-dimensions-for-every-return-at-the-scalar-marked-vertex.md) uses these products together with the two vanishing morphism blocks.

The verifier uses CPython 3.12.11 and standard-library integer arithmetic. Its inputs are `data/gorenstein-symmetry-counterexample/schurian-hosts.json` (SHA-256 `ec7df158597a26b655f4d9d8641c56014594f300dedcb4a69dea1d83f5c143bb`) and `data/gorenstein-symmetry-counterexample/scalar-envelope-classes.json` (SHA-256 `1f7f69890ae4803a521f36a79338e97fb084aeb1e849262eceffabbc9fe47740`). Their reconstruction commands are in the [old Cartan manifest](schurian-hosts.md) and [marked-class manifest](scalar-envelope-classes.md).

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_paired_scalar_return.py --output data/gorenstein-symmetry-counterexample/paired-scalar-return.json
```

The [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_paired_scalar_return.py) checks the original record, hash, vertex order and all products. The output SHA-256 is `2394911da613c63eea40e8e507653bc6dd2b30d1e1e36f7a0390d83455aeb617`.
