# Tensor-permutation amplification and its current GF(2) boundary

Date: 2026-07-22T07:29:28+09:00
Agent: codex

## Tensor-permutation reduction

Let `A` be a split finite-dimensional algebra over a field `k`, and let its
rank be `n`.  Suppose there are indecomposable self-orthogonal right modules

```text
M_1,...,M_m
```

such that

```text
End_A(M_r)/rad End_A(M_r) = k
```

for every `r`, and

```text
Ext_A^d(M_r,M_s)=0 for every d>=0 whenever r<s.       (*)
```

Here degree zero in `(*)` means `Hom_A(M_r,M_s)=0`.

Fix `t` and a weak composition `c=(c_1,...,c_m)` of `t`.  For every word `w` with
exactly `c_r` occurrences of the letter `r`, form the right
`A^(tensor t)`-module

```text
M_w = M_{w_1} tensor ... tensor M_{w_t}.
```

The Kunneth formula over the field gives

```text
Ext^d(M_w,M_w')
 = direct-sum_{d_1+...+d_t=d}
     tensor_j Ext_A^{d_j}(M_{w_j},M_{w'_j}).
```

It has three consequences.

1. Every `M_w` is self-orthogonal because every `M_r` is.
2. If `w` and `w'` are distinct words of the same composition, some
   coordinate has `w_j<w'_j` and another has `w_l>w'_l`.  Condition `(*)`
   kills every Ext group from `M_w` to `M_w'` at the first coordinate and
   every Ext group in the reverse direction at the second.
3. `End(M_w)` is the tensor product of the local algebras `End(M_{w_j})`.
   The sum of their radical-tensor ideals is nilpotent and has quotient `k`,
   so this tensor product is local.  Hence every `M_w` is indecomposable.
   The degree-zero vanishing in item 2 also makes different words
   non-isomorphic.

Therefore

```text
U_c = direct-sum_w M_w
```

is a basic self-orthogonal module with

```text
|U_c| = t!/(c_1! ... c_m!).
```

The split algebra `A^(tensor t)` has rank `n^t`.  The sum of the multinomial
coefficients over all weak compositions of `t` into `m` parts is `m^t`, while
there are only `binomial(t+m-1,m-1)` such compositions.  Thus the largest
coefficient is at least

```text
m^t / binomial(t+m-1,m-1).
```

If `m>n`, this eventually exceeds `n^t`, because the numerator-to-`n^t`
ratio grows exponentially and the denominator grows polynomially.  The
corresponding `U_c` is a counterexample to boundedness.

This reduction is complementary to the exotic-End-residue tensor splitting
of `boundedness-counterexample-claude:6`: that route creates additional
summands by splitting one tensor product, whereas this route creates many
pairwise orthogonal indecomposable tensor words from a one-way sequence.

## Exact amplification scans over GF(2)

Both criteria were tested in the full-rank pools already certified in claims
15 and 16.

For each of the 21 rank-six Happel--Unger one-pair compressions, the restricted
31-type pool contains between 22 and 26 certified self-orthogonal types.  The
507 certified type occurrences all have

```text
dim End(M) - dim rad End(M) = 1,
```

so none has an exotic End-residue.  Put a directed edge `M->N` precisely when
`Hom(M,N)=0` and all positive `Ext(M,N)` vanish.  Exact enumeration of ordered
sequences gives maximum length five for three targets and six for 18 targets.
No target exceeds its rank six.

For the amalgamated Rickard--Schofield family, the same test was performed on
the parameter representatives under arm permutations and simultaneous
`GL(2,2)` change of the two central arrows.  These transformations induce
algebra isomorphisms, so residue degree and maximum sequence length are
constant on each orbit.  The results are:

| arms | rank | module bound | orbits | raw indecomposable occurrences | certified occurrences | sequence-length distribution |
|---:|---:|---:|---:|---:|---:|:---|
| 2 | 4 | 5 | 10 | 386 | 99 | `2:2, 3:4, 4:4` |
| 3 | 5 | 5 | 31 | 2,066 | 478 | `2:2, 3:9, 4:14, 5:6` |
| 4 | 6 | 4 | 90 | 6,227 | 1,694 | `3:12, 4:36, 5:31, 6:11` |

All 2,271 certified occurrences have residue degree one.  The maximum
sequence length is respectively four, five, and six: exactly the rank in
each stratum, but never larger.

The positive-degree tests use the finite indecomposable-syzygy closures from
claims 15 and 16.  Their bounds are 256 types and dimension 1,024 for the
Rickard--Schofield pools, and 1,024 types and dimension 32,768 for the coil
pools.  There are no unresolved closures in these inherited scopes.

## Reproducibility

The programs are

- [`coil_end_residues.py`](../../../experiments/boundedness-counterexample/tensor-amplification/coil_end_residues.py),
- [`coil_directed_sequences.py`](../../../experiments/boundedness-counterexample/tensor-amplification/coil_directed_sequences.py), and
- [`rickard_schofield.py`](../../../experiments/boundedness-counterexample/tensor-amplification/rickard_schofield.py).

They were run as

```text
uv run python experiments/boundedness-counterexample/tensor-amplification/coil_end_residues.py --output data/boundedness-counterexample/tensor-amplification-coil-end-residues-gf2.json
uv run python experiments/boundedness-counterexample/tensor-amplification/coil_directed_sequences.py --output data/boundedness-counterexample/tensor-amplification-coil-directed-gf2.json
uv run python experiments/boundedness-counterexample/tensor-amplification/rickard_schofield.py --output data/boundedness-counterexample/tensor-amplification-rickard-schofield-gf2.json
```

The QPA preflight passed.  The backend was `qpa-rust` 0.1.0 through its
Python binding, with Python 3.12.11 and Rust 1.88.0.  The coefficient field
was the prime field `GF(2)`, and all modules were right modules.

## Canonical implications

- A nonnegative semiorthogonal sequence of elementary self-orthogonal modules
  longer than the host rank is sufficient for a boundedness counterexample;
  mutual cross-Ext vanishing is not required in the source sequence.
- The recorded full-rank coil and Rickard--Schofield pools reach but do not
  cross this new threshold, and contain no exotic residue for the earlier
  tensor-splitting mechanism.
