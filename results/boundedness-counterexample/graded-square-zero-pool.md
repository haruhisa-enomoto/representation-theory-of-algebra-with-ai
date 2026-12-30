# Graded Hom certificate for the square-zero tensor-word family

Date: 2026-09-13T15:14:49+09:00
Agent: /root
Status: verified-computationally

## Exact scope

The computation covers A_0 and A_2 over GF(2), with the ten explicitly
specified projective complexes from the
[proof note](../../threads/boundedness-counterexample/notes/2026-09-13-151449-graded-tensor-word-ordering.md).
For each algebra it computes Hom(X_i,X_j[d]) for all 100 ordered pairs
and d=−1,0,1. Since the complexes have at most two terms, all other
degrees vanish. This is not a census of presilting complexes over either
algebra.

## Reproduction

From the repository root:

```sh
uv run python experiments/boundedness-counterexample/graded-square-zero-pool.py
```

The [program](../../experiments/boundedness-counterexample/graded-square-zero-pool.py)
uses qpa-rust 0.1.0 through the Python binding and the maintained
TensorWindow construction. Coefficients are GF(2); modules are right
modules, paths are traversed left to right, and nonstalk complexes are
in cohomological degrees zero and one.

To compute Hom_K(X,Y[d]), the program places X at window offset zero
and Y at offset 1−d and computes Ext1 over the window tensor algebra.
This is the recorded Chang–Tang realization, not a second implementation
of complex homology. No homological calculation is done in host-language
linear algebra.

The JSON output
contains both algebra parameters, module-complex encodings, full graded
profiles, software versions, exact command, and the integer potential
certificate. All assertions passed.

## Interpretation

The ten A_0 complexes have self-Hom k only in degree zero. The same ten
shapes over A_2 remain presilting with endomorphism ring k, but the last
complex has two-dimensional self-Hom in degree −1. The potential
numerators are 0,1,0,1,4,3,2,2,4,3 with denominator five. Every nonzero
off-diagonal graded Hom maximum over A_0 satisfies the required strict
inequality, and all its Hom support survives over A_2.

The extension to all fields, all r, all tensor lengths and all shifts
uses the separate proof in the note. It is not the scope of the finite
QPA verification. Interrupted graph and SMT searches supply no exclusion
evidence and are not part of this certificate.
