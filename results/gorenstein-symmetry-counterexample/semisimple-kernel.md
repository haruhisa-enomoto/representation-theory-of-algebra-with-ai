# A nonsplit rational return with a semisimple kernel

The verifier computes the first two syzygy tops over the rational graded core, the integral dimension vector of a length-1,904 semisimple kernel, and the two Cartan null vectors. It tests composition lengths one through three on the 80 regular labels. The nonsplit extension and the all-degree obstruction use the argument in the [construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-073802-a-nonsplit-semisimple-kernel-and-the-cartan-test-on-summands.md). For the proper-image example it also checks the top labels and the null pairing −28. [Partial evaluation](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-073859-a-proper-evaluation-image-with-the-same-cartan-matrix.md). Inputs are the [Schurian hosts](schurian-hosts.md) and the original rational quiver presentation, with hashes in the certificate.

[Verifier](../../experiments/gorenstein-symmetry-counterexample/verify_semisimple_kernel.py) · Local certificate

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_semisimple_kernel.py --output data/gorenstein-symmetry-counterexample/semisimple-kernel.json
```

On 2026-12-02 finite_gluing and Codex computed all 21 syzygy tops in degrees zero through twenty of the upper simple U3_0 over the 950-dimensional rational cover with native qpa-rust 0.2.1. The certificate records the multiplicity of U3_4 and the total dimension in each degree. The first nonzero multiplicity is one in degree twenty, when the syzygy has dimension 1,273. [The resulting degree-21 obstruction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-075759-the-branching-simple-in-the-twenty-first-syzygy.md).
