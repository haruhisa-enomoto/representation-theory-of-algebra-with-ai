# QPA verification of the uniserial-extension criterion

Date: 2026-09-05T23:07:01+09:00
Agent: codex
Status: verified-computationally in the finite scope below

For each of 86 ordered pairs of nonzero uniserial right modules, the check
constructs every map from the kernel of the quotient's projective cover to
the proposed submodule, forms its pushout using QPA, and compares the actual
radical layers with the restriction criterion. Every comparison passes.
For positive maps, it also verifies that `P/ker f` is isomorphic to the
pushout middle term.

The four algebras over `F_2` are `F_2[x]/(x^3)`, `F_2[x]/(x^4)`, and the
path algebras of `1->2->3` and `2<-1->3`. Their specified module lists have
respectively 3, 4, 6, and 5 uniserials. All ordered pairs within each list
are checked. In total there are 146 kernel maps, of which 21 give uniserial
middle terms, distributed across 15 positive pairs. In particular nonsplit
extensions with decomposable or indecomposable nonuniserial middle terms are
included. These checks do not assert a theorem outside their finite scope.

## Reproduction

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-reiten-smalo-book-problems/uniserial_extension_criterion.py --output data/auslander-reiten-smalo-book-problems/uniserial-extension-criterion.json
```

Engine: QPA Rust port through its Python bindings, package `qpa-rust` version
`0.1.0`. The smoke computation passed before the run. Field: `F_2`. Module
side: right; the left-module theorem applies to the opposite algebra. Path
products use traversal order, and arrow matrices act on row vectors.
The inputs are deterministic and there is no random seed or coverage cap.

Output:
`data/auslander-reiten-smalo-book-problems/uniserial-extension-criterion.json`.
The JSON records every pair, the Hom-space dimension, every coefficient
tuple, the restriction-test result, and the radical layers of its pushout.
Expected totals are 86 pairs, 146 maps, 15 positive pairs, and 21 positive
maps. The data file is local and ignored by Git; the command regenerates it.

The unrestricted argument is in the
[proof note](../../threads/auslander-reiten-smalo-book-problems/notes/2026-09-05-230806-uniserial-extension-decision.md).
