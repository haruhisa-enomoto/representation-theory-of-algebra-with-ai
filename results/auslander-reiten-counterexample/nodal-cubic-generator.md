# An integral generator for the nodal cubic socle quotient

Computed by OpenAI Codex on December 8, 2026, using the ten modules found in the Frobenius-character discovery assignment. The finite matrix calculation has status `verified-computationally`. Its representation-theoretic consequences have status `proved/agent`.

Let B be the seven-dimensional algebra with generators x,y,z and defining relations yx=xz=zy=z²=x²+yz=y²+zx=xyz=0. Over every field the ten modules specified in the [mathematical note](../../threads/auslander-reiten-counterexample/notes/2026-12-08-044019-a-ten-summand-generator-of-the-nodal-cubic-socle-quotient.md) form a generator-cogenerator G. Its endomorphism algebra has dimension 548 and global dimension three. The simple modules in the indicated order have projective dimension at most 1,2,3,3,2,2,2,2,2,2. The lower bound on global dimension follows because the radical-square-zero quotient of B with three loops has infinite representation type.

The fixed input consists of the regular and coregular modules, the simple, the radical of the regular, the regular modulo its radical square, the radical of the coregular and four integral modules of dimensions 2,3,4,9. The program uses right modules and row vectors. Differential matrices take source rows to target columns. QPA constructs the rational morphism bases and the projective complexes. The certificate records the integral module actions, the morphism bases and the differentials. Exact Smith forms check 100 morphism bases, 100 systems of equations for the morphisms and 210 differentials after applying Hom from each summand. All nonzero Smith factors are one. The rank sums certify exactness after base change to every field.

On Linux x86_64 with Python 3.12.11, qpa-rust 0.2.1 and SymPy 1.14.0, regenerate both local data files from the repository root with

```bash
uv run python experiments/auslander-reiten-counterexample/verify_nodal_cubic_generator.py \
  --write-certificate data/auslander-reiten-counterexample/nodal-cubic-generator-matrices.json \
  --output data/auslander-reiten-counterexample/nodal-cubic-generator-summary.json
```

To check the stored matrices directly and reproduce the summary, use

```bash
uv run python experiments/auslander-reiten-counterexample/verify_nodal_cubic_generator.py \
  --certificate data/auslander-reiten-counterexample/nodal-cubic-generator-matrices.json \
  --output /tmp/arc-nodal-cubic-verified.json
cmp /tmp/arc-nodal-cubic-verified.json data/auslander-reiten-counterexample/nodal-cubic-generator-summary.json
```

The SHA-256 digests are `cd5fdd7a90cb8ed330a0f870a7f73b61b88f28564665aa1d5491122da8bed03b` for the matrices and `b2c96199ecc750c4f56dfb6c2b1ddfa71f4cac9e62a1cecbc8178927ef803f29` for the summary.
