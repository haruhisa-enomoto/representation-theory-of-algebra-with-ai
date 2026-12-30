# Tensor-amplification boundary over GF(2)

Two tensor mechanisms can turn a smaller configuration into a counterexample
to boundedness.

First, an exotic division residue in the endomorphism ring of a
self-orthogonal summand can split tensor products into extra indecomposable
summands; this is the mechanism of
`boundedness-counterexample-claude:6`.

Second, suppose a split rank-`n` algebra has indecomposable self-orthogonal
modules `M_1,...,M_m` with split endomorphism residues and

```text
Ext^d(M_r,M_s)=0 for every d>=0 whenever r<s.
```

If `m>n`, tensor words of a fixed weak composition give a boundedness
counterexample over a sufficiently high tensor power of the algebra.  The
proof is recorded as `boundedness-counterexample:17`.

The full-rank pools from the Happel--Unger pair-compressions and the
amalgamated Rickard--Schofield family were tested for both mechanisms.  In the
21 rank-six coil targets, all 507 certified self-orthogonal type occurrences
have residue degree one.  The longest nonnegative semiorthogonal sequence has
length five in three targets and length six in 18 targets, never more than the
rank.

For the Rickard--Schofield family, symmetry representatives give the following
exact finite results.  Projectives and injectives are included without a
dimension bound; other modules use the stated total-dimension bound.

| arms | rank | bound | parameter orbits | raw indecomposable occurrences | certified occurrences | sequence-length distribution |
|---:|---:|---:|---:|---:|---:|:---|
| 2 | 4 | 5 | 10 | 386 | 99 | `2:2, 3:4, 4:4` |
| 3 | 5 | 5 | 31 | 2,066 | 478 | `2:2, 3:9, 4:14, 5:6` |
| 4 | 6 | 4 | 90 | 6,227 | 1,694 | `3:12, 4:36, 5:31, 6:11` |

Every certified occurrence again has residue degree one, and every maximum
sequence is at most the rank.  Thus neither tensor mechanism produces a
counterexample in these pools.  Positive Ext vanishing is certified by the
finite syzygy closures already used in `boundedness-counterexample:15` and
`boundedness-counterexample:16`.

The exact programs are under
`experiments/boundedness-counterexample/tensor-amplification/`.  The three
machine-readable outputs are
`data/boundedness-counterexample/tensor-amplification-coil-end-residues-gf2.json`,
`data/boundedness-counterexample/tensor-amplification-coil-directed-gf2.json`,
and
`data/boundedness-counterexample/tensor-amplification-rickard-schofield-gf2.json`.
