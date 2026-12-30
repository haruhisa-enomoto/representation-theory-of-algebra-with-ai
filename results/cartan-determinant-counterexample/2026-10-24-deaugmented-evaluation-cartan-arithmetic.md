# Exact matrices for the changed-quotient evaluation construction

Date: 2026-10-24T22:09:08+09:00
Agent: /root
Status: verified-computationally for the specified integer matrices only.
The algebra constructions and Hom dimensions are separate proved/agent
arguments, not independently audited or owner-checked.

The split basic seventeen-simple algebra over Q has dimension10704 and
Cartan determinant−1. Its global dimension is infinite by the separate
[full radical-return proof](../../threads/cartan-determinant-counterexample/notes/2026-10-24-220908-a-projective-cover-head-returns-the-radical-despite-a-nonremovable-attachment.md).
Its attachment cannot be removed through the action image and the chosen
generator, but another summand still returns. Adjoining the returned
radical gives a basic eighteen-simple algebra of dimension11252 and
determinant4. Neither is a CDC counterexample.

The exact calculation checks the changed sixteen-object host, its rank15
and cofactor1, the new primitive left and right kernels, the actual full
17-by-17 matrix, and the one specified radical adjunction. It performs
integer matrix arithmetic, not algebra/module operations or a search.

| Quantity | Exact value |
|---|---:|
| Host dimension | 9842 |
| Incoming column sum | 453 |
| Outgoing row sum | 389 |
| End(W40) dimension | 20 |
| Full dimension | 10704 |
| Full determinant | −1 |
| Radical-adjunction dimension | 11252 |
| Radical-adjunction determinant | 4 |

Regenerate from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/deaugmented_evaluation_cartan_arithmetic.py
```

The program contains its complete original sixteen-object matrix and
all changed columns and rows; no ignored data file is an input.
It writes the local, untracked certificate
`data/cartan-determinant-counterexample/2026-10-24-deaugmented-evaluation-cartan-arithmetic.json`.
Python 3.12.11, SymPy 1.14.0.

- [Program](../../experiments/cartan-determinant-counterexample/deaugmented_evaluation_cartan_arithmetic.py)
- Program SHA256: `00415ecb1c2974289edc20d0d23a57bb89eba8f756ec0374646701112f2fb29a`
- Certificate SHA256 at this checkpoint: `ae77a71cb8dbe6149bf359ff8badc5ead357fba98cc5b6ddeae1996cad933883`

Symbolic constructing evidence:

- [Host and changed Cartan kernel](../../threads/cartan-determinant-counterexample/notes/2026-10-24-220908-the-augmentation-ideal-evaluation-host-has-a-changed-left-cartan-kernel.md)
- [Actual action, incoming operators and nonremovable attachment](../../threads/cartan-determinant-counterexample/notes/2026-10-24-220908-changing-the-inflated-quotient-gives-an-actual-nonremovable-attachment.md)
- [Outgoing maps, End(W40) and basicness](../../threads/cartan-determinant-counterexample/notes/2026-10-24-220908-the-changed-quotient-algebra-has-dimension-10704-and-cartan-determinant-minus-one.md)
- [Actual radical adjunction](../../threads/cartan-determinant-counterexample/notes/2026-10-24-220908-adjoining-the-returned-radical-to-the-changed-quotient-gives-determinant-four.md)
