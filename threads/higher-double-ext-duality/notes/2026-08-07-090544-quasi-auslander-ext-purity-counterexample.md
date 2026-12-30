Date: 2026-08-07T09:05:44+09:00
Agent: codex
Type: refutation

# A quasi-Auslander-Gorenstein counterexample to first-Ext purity

## Question answered

Huang and Qin ask whether the Auslander-Gorenstein purity theorem extends to
left and right quasi Auslander-Gorenstein rings: must

```text
Ext_Lambda^{grade M}(M,Lambda)
```

be pure for every finitely generated module `M`?  This is the unnumbered
Question following Proposition 3.8 of Zhaoyong Huang and Hourong Qin,
*Homological Behavior of Auslander's k-Gorenstein Rings*,
arXiv:math/0409161v2, TeX lines 936--948.

The answer is no, already for the three-vertex hereditary algebra used in
their Example 3.6.

## Counterexample

Let `k` be a field and let `Lambda=kQ`, where

```text
        a
    1 ----> 2
     \
      \ b
       ----> 3.
```

Huang--Qin Example 3.6 states that `Lambda` is left and right quasi
Auslander-Gorenstein, with both self-injective dimensions equal to one, but
is not Auslander-Gorenstein (source lines 859--868).

Work with finitely generated right `Lambda`-modules and let `S_1` be the
simple at the branching vertex.  Write `P_i=e_i Lambda`.  Its minimal
projective resolution is

```text
0 -> P_2 (+) P_3 --(a,b)--> P_1 -> S_1 -> 0.
```

Applying `Hom_Lambda(-,Lambda)` gives

```text
0 -> Lambda e_1 --(a,b)--> Lambda e_2 (+) Lambda e_3 -> N -> 0,
```

where `N=Ext_Lambda^1(S_1,Lambda)`.  The first arrow is injective, so
`Hom_Lambda(S_1,Lambda)=0`, while `N` is nonzero.  Hence
`grade_Lambda S_1=1`.

The left ideals have bases

```text
Lambda e_1 = k e_1,
Lambda e_2 = k e_2 (+) k a,
Lambda e_3 = k e_3 (+) k b,
```

and the image of `Lambda e_1` is the line `k(a,b)`.  Thus

```text
N = (Lambda e_2 (+) Lambda e_3) / k(a,b).
```

The class of `(a,0)=-(0,b)` spans a left submodule `L` isomorphic to the
simple projective `Lambda e_1`.  Therefore

```text
grade_{Lambda^op} L = 0.
```

For completeness, the displayed presentation of `N` is minimal.  Dualizing
it on the left gives

```text
0 -> Hom_{Lambda^op}(N,Lambda)
  -> e_2 Lambda (+) e_3 Lambda
  -> e_1 Lambda
  -> Ext_{Lambda^op}^1(N,Lambda) -> 0.
```

Here `e_2 Lambda=k e_2`, `e_3 Lambda=k e_3`, and the middle map sends
`(lambda e_2,mu e_3)` to `lambda a+mu b`.  It is injective with cokernel
the right simple `S_1`.  Consequently

```text
Hom_{Lambda^op}(N,Lambda)=0,
Ext_{Lambda^op}^1(N,Lambda) = S_1 != 0,
```

so `grade_{Lambda^op}N=1`.  Since `0 != L <= N` has grade zero, `N` is
not pure.  This refutes the right-module form of the question for `Lambda`;
taking opposite rings gives the counterexample to the displayed left-module
form as well.

## Relation to the higher triangle theorem

The counterexample identifies the exact sharpness boundary of
[`higher-double-ext-duality:1`](../LEDGER.md).  The host
`N=Ext_Lambda^1(S_1,Lambda)` has grade one, so its higher evaluation is a
split monomorphism.  Its submodule `L`, however, has grade `n-1=0`, exactly
the one degree not excluded by the quasi-Gorenstein strong-grade estimate.
Thus the `n`-Gorenstein hypothesis in the finite-level purity corollary
cannot be replaced by the two-sided quasi Auslander-Gorenstein hypothesis.

## Verification and prior-resolution check

The proof above is field-independent.  As a separate sanity check, the QPA
Python port over `GF(5)` computed

```text
grade profile S_1 = (0,3,0),
dimvec Ext^1(S_1,Lambda) = (1,1,1),
grade profile Ext^1(S_1,Lambda) = (0,1,0),
grade profile L = (3,0,0).
```

The disposable check is
`.research-scratch/higher-double-ext-duality/2026-08-07-ext-module/probe_quasi_fork.py`.
The exact numbers depend on the split basic presentation, while the vanishing
and nonvanishing assertions used in the proof do not.

A bounded literature check on 2026-08-07 found the question only in the
original source: exact-phrase search of the local source corpus and targeted
web searches for quasi-Auslander-Gorenstein Ext-purity answers or
counterexamples returned no later claimed resolution.  Novelty remains
`unverified` beyond that bounded check.

## Canonical implications

- Huang--Qin's unnumbered purity question has a negative answer.
- The grade-`n-1` obstruction left by the quasi-Gorenstein hypotheses is
  genuine already for `n=1`.
- The finite-level `n`-Gorenstein purity and delooping theorem is sharp with
  respect to replacing strong grade `n` by the quasi strong-grade bound
  `n-1`.
