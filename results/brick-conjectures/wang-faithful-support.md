# Wang faithful-support matrix fixtures

Date: 2026-09-11T20:19:24+09:00
Agent: /root
Status: verified-computationally in the finite scope below

The [proof](../../threads/brick-conjectures/notes/2026-09-11-201924-faithful-supports-can-have-unrealized-critical-pairs.md)
defines B, E, Λ and M_λ. The program checks these explicit matrices
using Python QPA, the Rust port, package `qpa-rust` version 0.1.0.
Modules are right modules acting on row vectors; path multiplication
follows traversal order. The QPA preflight passed before execution.

Exact successful command, from the repository root:

```bash
uv run python experiments/brick-conjectures/verify_wang_faithful_support.py --output data/brick-conjectures/wang-faithful-support.json
```

Certificate verification command:

```bash
uv run python experiments/brick-conjectures/verify_wang_faithful_support.py --verify data/brick-conjectures/wang-faithful-support.json
```

The certificate is the local, ignored file
`data/brick-conjectures/wang-faithful-support.json`. It includes the
field labels, dimensions, module matrices and the resulting Hom and
radical-product dimensions. No random choices or hashes are used.
The verifier compares mathematical results, without gating on an
engine revision or version.

All three field fixtures passed:

| Field | Parameters checked | Dimensions of B, Λ, End_B(E) | Family Hom matrix |
|---|---|---|---|
| Q | 1, 2 | 8, 15, 4 | identity of size 2 |
| F2 | 1 | 8, 15, 4 | (1) |
| F3 | 1, 2 | 8, 15, 4 | identity of size 2 |

In every field the three displayed radical endomorphisms of E have
one-dimensional images and all nine pairwise products vanish. QPA's
module constructor checks the defining relations for all displayed
modules. The family dimension vector is (2,2,1,2).

These checks do not prove representation-finiteness of B, completeness
of a module census, stability for all parameters, nonrealizability for
all multiplicities, or an infinite family. Those assertions are supplied
by the separate mathematical proof. In particular the stopped scratch
AR diagnostic contributes no census claim to this certificate.
