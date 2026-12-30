# Fivefold covers with a scalar marked vertex

The two lifts of the specified rational 7,708- and 5,376-dimensional ARC examples have ordinary scalar endomorphisms. The native rational quiver Hom test examines five shifts of each lift. The certificate includes the two 41 by 41 Cartan matrices and the graded core inputs.

[Construction and conventions](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-071414-an-omitted-simple-with-a-scalar-projective-endomorphism-ring.md) · [Verifier](../../experiments/gorenstein-symmetry-counterexample/verify_schurian_hosts.py) · Local certificate

Reproduce from the repository root with Python 3.12 and qpa-rust 0.2.1.

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_schurian_hosts.py --output data/gorenstein-symmetry-counterexample/schurian-hosts.json
```

The same program computes the universal abelian grading in the displayed arrow and module bases. It uses exact Smith forms from python-flint 0.9.0, computes both remaining weights of the Tate class using bounded covers of the rational core, and records source hashes and degree intervals. [Proof and scope](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-073447-the-internal-degree-of-the-negative-tate-class.md) · Local grading certificate.

```sh
uv run --with python-flint==0.9.0 python experiments/gorenstein-symmetry-counterexample/verify_schurian_hosts.py --universal-grading --output data/gorenstein-symmetry-counterexample/universal-gradings.json
```
