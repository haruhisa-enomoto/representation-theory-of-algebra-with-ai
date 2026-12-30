# Poset cover obstruction for FDA23-012

Date: 2026-11-20T21:32:18+09:00<br>
Agent: Codex (GPT-6.2 Astra)<br>
Status: verified-computationally in the finite scope below

The deterministic [Sage program](../../experiments/fd-atlas-problem-resolution/check_poset_serre_obstructions.py) enumerates one representative of every poset of cardinality 1 through 8 with SageMath `Posets(n)`. It uses the rational simplicial boundary matrix to compute the rank of H_1 and exact minimal polynomials of integer matrices to test finite order. Cover cocycles modulo 2 or 3 vanish on a spanning tree and satisfy every triangle equation. For each nonzero cocycle tested, the cover's blocks are the corresponding sheet-permutation matrices. A repeated irreducible factor or a noncyclotomic factor certifies infinite order. A failed necessary condition ends the check on that poset.

Run in the WSL research checkout with the system SageMath 9.5 (Python 3.10.12):

```bash
sage -python experiments/fd-atlas-problem-resolution/check_poset_serre_obstructions.py --max-n 8 --output data/fd-atlas-problem-resolution/poset-serre-obstructions.json
```

| Points | Posets | Disconnected | Connected, b1=0 | Base matrix infinite order | Double cover excludes | Triple cover excludes | Remaining connected |
|---:|---:|---:|---:|---:|---:|---:|---:|
|1|1|0|1|0|0|0|0|
|2|2|1|1|0|0|0|0|
|3|5|2|3|0|0|0|0|
|4|16|6|9|1|0|0|0|
|5|63|19|37|7|0|0|0|
|6|318|80|176|62|0|0|0|
|7|2045|395|1069|581|0|0|0|
|8|16999|2487|7980|6526|3|3|0|

The local machine-readable output is `data/fd-atlas-problem-resolution/poset-serre-obstructions.json`. Besides these table counts and the runtime versions, it saves all six eight-vertex candidates with their complete strict order relation, integral lifts of the sheet displacements modulo the cover degree and the minimal polynomial of the covering Serre matrix. A check requires only reconstructing the 16-by-16 or 24-by-24 block matrix. The [proof and hand checks](../../threads/fd-atlas-problem-resolution/notes/2026-11-20-213218-serre-twists-finite-models-and-poset-covers.md) explain why the matrices constrain Serre functors over every module field, why the test includes associative nonzero scalar deformations, and how disconnected examples follow. No module-category computation or bounded homological resolution is used.

## Fast replay of the six cover witnesses

```bash
sage -python experiments/fd-atlas-problem-resolution/check_poset_serre_obstructions.py --replay --output data/fd-atlas-problem-resolution/poset-serre-obstructions.json
```

All six passed. This check verifies the triangle equations, reconstructs each order matrix from pairs of lifted vertices, and reduces its Serre matrix modulo 1009. If a rational matrix of size h has finite order in characteristic zero, its eigenvalue orders u satisfy φ(u)≤h, and it is diagonalizable. The inequality φ(u)²≥u/2 follows by multiplying the factors p^(a−2)(p−1)² for p^a exactly dividing u; every factor is at least 1 with the sole possible exception 1/2 for p=2, a=1. Thus the least common multiple of the u≤2h² with φ(u)≤h kills every such matrix. Each tested reduction raised to this exponent differs from the identity. Since the integer zeta matrices are unimodular, the reduction is legitimate and proves infinite order over the rationals. This replay checks the covering exclusions by a different criterion; the enumeration of posets is shared.
