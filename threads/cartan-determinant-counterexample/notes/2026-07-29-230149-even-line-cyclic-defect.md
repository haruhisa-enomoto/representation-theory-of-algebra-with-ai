# Cyclic defect sharpens every even line-parent transition

Date: 2026-07-29T23:01:49+09:00

Agent: codex, with independent proof audits by `next_rank2_theory_2`,
`cyclic_defect_proof_audit`, `residual_strata_scan`, and
`even_line_integration_audit`

Status: proved/agent; the stated `GF(2)` D29/G6 impact is
verified-computationally

## Outcome

The cyclic-defect refinement of Claim 53 also applies when the line occurs
in the even layer itself. If the degree-`2m` quotient-dual layer dimensions
are `(r,1)`, the former `r+1` total bound on degree `2m+1` becomes

```text
r+min(1,B_(m-1)),
```

where Claim 45's cumulative lower-degree cyclic-trace budget is
`B_(m-1)`. This is characteristic-free and constant-time at the profile
stage.

On the exact D29/G6 residual left by the odd-line form, the theorem closes
four profiles and changes the residual from `96` to `92`.

## Tensor theorem

Let `m>=1`, and let `X,Y` be finite-dimensional vector spaces over a field.
Choose

```text
E <= (X tensor Y)^m,       dim E=r>=1,
F = kf <= (Y tensor X)^m.
```

Let the compatible odd children be

```text
A <= (E tensor X) intersect (X tensor F),       dim A=u,
B <= (F tensor Y) intersect (Y tensor E),       dim B=v.
```

Let `rho:(Y tensor X)^m -> (X tensor Y)^m` be one-step cyclic rotation and
let `theta` be two-step rotation on `(X tensor Y)^m`. Put

```text
c_m=dim(E intersect rho(F) intersect Fix(theta)).
```

Then

```text
u+v<=r+min(1,c_m).                                  (1)
```

The source-exchanged statement is identical. Because `F` is a line,
`c_m` is either zero or one. No global-dimension, transversality, or
field-size hypothesis enters this tensor statement.

## Proof

Claim 53's general line-parent theorem gives

```text
u<=r,       v<=r,       u+v<=r+1.
```

It is enough to show that equality `u+v=r+1` forces `c_m=1`.

Write `U_0,U_1` for the full universal overlaps containing `A,B`.
Claim 53 also gives

```text
dim U_0+dim U_1<=r+1.
```

Thus equality for the actual children forces `A=U_0`, `B=U_1`, and
`u,v>0`. Since `F` is a line, there are unique subspaces `H<=X` and
`K<=Y` such that

```text
A=H tensor F,       B=F tensor K,
dim H=u,            dim K=v.
```

Let `C_f` be the span of the terminal-`X` contractions of `f`, and let
`D_f` be the span of its initial-`Y` contractions. Put

```text
q=dim C_f>=1,       p=dim D_f>=1.
```

The two child compatibilities imply

```text
H tensor C_f <= E,       D_f tensor K <= E.          (2)
```

Fix `0!=a in D_f`. A first-factor functional nonzero on `a` is injective
on `ka tensor K`, while its restriction to `H tensor C_f` has image of
dimension at most `q`. Hence

```text
dim((H tensor C_f) intersect (ka tensor K))<=q.
```

Taking the span inside `E` gives

```text
r>=uq+v-q=(u-1)q+v.
```

The source-dual boundary contraction gives

```text
r>=u+(v-1)p.                                         (3)
```

### Both children have dimension greater than one

If `u,v>1`, substituting `r=u+v-1` into (3) forces `p=q=1`. Write

```text
f=c tensor x=y tensor a
```

with nonzero terminal and initial factors. The subspaces
`H tensor kc` and `ka tensor K` of `E` have dimensions `u` and `v`,
whose sum is `r+1`. They therefore meet. Choose nonzero `h in H,k in K`
with

```text
h tensor c=a tensor k.
```

Pure-tensor factorization across the two end cuts gives
`0!=w in (Y tensor X)^(m-1)` such that

```text
a=h tensor w,       c=w tensor k.
```

Consequently,

```text
(y tensor h) tensor w=w tensor (k tensor x).         (4)
```

The tensor-periodicity lemma says that, for nonzero `z,z'` and `w`,
`z tensor w=w tensor z'` forces `z,z'` to be proportional and `w` to be
proportional to a tensor power of their common line. Applying it to (4)
shows

```text
f proportional to (y tensor h)^m,
rho(f) proportional to (h tensor y)^m.
```

The latter tensor is proportional to `h tensor c`, so it belongs to `E`;
it is also fixed by `theta`. Thus `c_m=1`.

For `m=1`, `w` is a nonzero scalar and the same proportionalities follow
directly from (4), without invoking the positive-length form of the
periodicity lemma.

### Exactly one child has dimension greater than one

Suppose `u>1,v=1`. Then `r=u`, and (3) forces `q=1`; write
`f=c tensor x`. The first inclusion in (2) has dimension `r`, so

```text
E=H tensor c.
```

Choose `0!=k_0 in K`. The other compatibility gives a nonzero
`z in Y tensor H` with

```text
f tensor k_0=z tensor c.
```

Append `x` and use `c tensor x=f`:

```text
f tensor (k_0 tensor x)=z tensor f.
```

Tensor periodicity in `Y tensor X` gives

```text
f proportional to (k_0 tensor x)^m,
z proportional to k_0 tensor x.
```

Since `z in Y tensor H`, one has `x in H`. Therefore

```text
rho(f) proportional to (x tensor k_0)^m=x tensor c in E,
```

and this line is `theta`-fixed. Hence `c_m=1`. The case `u=1,v>1` is
source-dual.

### Both children are lines

If `u=v=1`, equality gives `r=1`. The two inclusions in (2) force
`p=q=1`, and their two one-dimensional subspaces both equal `E`. The
first argument then applies verbatim.

This proves (1). Every step uses only contraction, pure-tensor
factorization, subspace dimension, and tensor periodicity over the original
field. The theorem is therefore characteristic-free.

The estimate is sharp: for nonzero `x in X,y in Y`, take

```text
E=k(x tensor y)^m,       F=k(y tensor x)^m.
```

Both odd universal children are lines, so `r=u=v=c_m=1` and equality holds.

## Finite-global-dimension consequence

For the source-indexed quotient-dual radical layers of a finite-global-
dimension loopless rank-two algebra, put

```text
N=h_1(0)h_1(1),
nu_j(N)=(1/j) sum_(d|j) phi(d)N^(j/d),
B_(m-1)
 =sum_(j=1)^(m-1)
   (2N^j-h_(2j)(0)-h_(2j)(1)-nu_j(N)).
```

Claim 45 gives

```text
0<=c_m<=B_(m-1).
```

Thus, in either orientation,

```text
h_(2m)=(r,1)
  implies
h_(2m+1)(0)+h_(2m+1)(1)
  <=r+min(1,B_(m-1)).                                (5)
```

Together with the existing odd-line form, Claim 53 now has a cyclic-defect
refinement on both sides of every even layer.

## Exact D29/G6 replay

The exact input is the 101-profile residual in

```text
data/cartan-determinant-counterexample/
  backward-saturation-gap-d29-g6-20260729/audit-110-to-101.json
```

Removing the five established odd-line closures leaves 96 profiles. Among
these, the former even-line `r+1` bound has 24 equality events on 19
profiles. Exactly four of those equality events have zero cyclic budget, and
(5) closes their four distinct profiles:

```text
D29-S039-(3,2)-P447
D29-S039-(3,2)-P612
D29-S043-(4,2)-P748
D29-S043-(4,2)-P801
```

Every closure occurs at degree four: the even parent is `(2,1)` or `(1,2)`,
the degree-five child has dimensions `(2,1)`, and `B_1=0`. Hence the old
total bound is three and the new bound is two.

The deterministic verifier independently evaluates the necklace formula,
checks the maintained certificate on every residual row, and records

```text
96 -> 92.
```

Run:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
verify_even_line_cyclic_defect.py
```

The ignored machine-readable output is

```text
data/cartan-determinant-counterexample/
  even-line-cyclic-defect-d29-g6.json
```

The computation uses no presentation, solver, or QPA call.

## Canonical implications

- Strengthen Claim 53 by the even-line tensor theorem (1) and its finite-
  global-dimension form (5).
- Integrate the new constant-time check into the all-degree line-child
  certificate and advance Route-1 schema to `v15`.
- Update the exact D29/G6 residual from `96` to `92`; this does not advance
  the certified no-counterexample frontier.
