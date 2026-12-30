# Four-arm double-fork ORT probe

Date: 2026-07-13

Command: `bash tools/uv-run python experiments/op-invariance/four_arm_double_fork_ort_probe.py`

Conventions: Finite-dimensional right modules over an algebraically closed field; quotient closure means Fac(add C), including quotients of arbitrary finite direct sums; the ORT kept-set grading is q^{|C|}.

The parameters `(a,b,c,d)` are the equioriented tail lengths beyond
`(2,3,4,5)`.  Total reversal is `(a,b,c,d) -> (d,c,b,a)`.

The exact four-line ORT inverse limit verifies on all 16 Boolean tuples:

```text
R = Nerve - D1                         if some arm is zero,
R = Nerve - D1 + q^21[2]^4[3][4][7]  at (1,1,1,1).
```

It also verifies the full `q` profile at `(2,1,1,1)` and its total reversal,
where the restoration is multiplied by `[3][8]`.

Uniformly on every exact control, the second term is recovered from the
first by

```text
E2/D1 = q^13 [4][7]/([2][5]) product_x [x]/[x+6].
```

This keeps the grouping dependence already present in `D1`.

The scalar total-length continuation is false.  At `(2,2,1,1)` the exact
restoration is **774,144**, whereas the total-only candidate
is **870,912**, leaving **-96,768**.
At the cross-position tuple `(2,1,2,1)`, both values are
**870,912**.

The first two ratios have the hypergeometric continuation

```text
T_k/T_(k-1) = -q^(5k+3) [k+2][2k+3]/([k][2k+1])
               product_x [x+2-k]/[x+4+k].
```

The cases `k=1,2` are verified at full `q`.  The first new term `k=3` is
verified at `q=1` on `(2,2,2,2)`, where the exact profile is
`322,555,322,880` and `T_3=-233,280`.  The general terms `k>=3` remain a
conjectural terminating very-well-poised continuation.

Equivalently, with `S=a+b+c+d`, the candidate normalized profile is

```text
lim_(f->infinity) 8W7(q^3;
  q^(-a-1),q^(-b-1),q^(-c-1),q^(-d-1),f;
  q,q^(S+12)/f).
```

This is the natural Bailey-argument degeneration of the very-well-poised
series; generic independent arms do not satisfy the extra `z=q` condition
of Jackson's terminating balanced specialization.

If one divides only by the four arm factors `binom(x+1,2)` and by the
minimal restoration, the smallest left/right table is

```text
[[1, 8],
 [8, 72]],
```

of determinant `8` and rank `2`.  Moreover the left-side distributions
`(3,1)` and `(2,2)`, which have the same total, give normalized values `72`
and `64`.  This is **not** a second-carrier asymmetry: after the correct
normalization by `D1`, `E2/D1` is symmetric in all four arms.  The table
only records the grouping dependence already carried by the nerve/`D1`
prefactor.

Verified scope: exact q profiles for all 16 tuples in {0,1}^4 and the reversal pair (2,1,1,1),(1,1,1,2); exact q=1 contractions for the ten listed controls, including four same/cross-position length-two tests and the first k=3 case (2,2,2,2), also evaluated exactly at q=2,3.
