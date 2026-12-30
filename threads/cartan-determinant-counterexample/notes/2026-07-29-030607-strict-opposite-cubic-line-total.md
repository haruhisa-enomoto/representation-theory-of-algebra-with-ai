# Strict opposite-cubic-line quartic total

Date: 2026-07-29T03:06:07+09:00

Agent: codex

Status: proved/agent; exact `GF(2)` D29/G6 leverage verified computationally

## Theorem

Let `X,Y` be finite-dimensional vector spaces over an arbitrary field. Let

```text
A <= X tensor Y,       C <= Y tensor X,
A intersect tau(C)=0,
```

and choose compatible cubic children

```text
E <= (A tensor X) intersect (X tensor C),
F <= (C tensor Y) intersect (Y tensor A).
```

Put

```text
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E).
```

If `dim F=1`, then

```text
dim W0 + dim W1 <= dim E.                           (1)
```

The source-reversed assertion holds when `E` is the line. The result is
characteristic-free, and (1) is sharp over every field.

## Proof

Write `F=kf`, `r=dim E`, and

```text
W0=H tensor F,       W1=F tensor K
```

for unique subspaces `H,K<=X`. Thus `dim H=dim W0` and
`dim K=dim W1`. For `alpha,beta in Y*`, let `a_alpha in X tensor Y` and
`c_beta in Y tensor X` be the first- and last-boundary contractions of `f`.
Compatibility gives

```text
H tensor c_beta <= E,       a_alpha tensor K <= E.  (2)
```

whenever the indicated contraction is nonzero.

Suppose the sum in (1) were greater than `r`. The two subspaces in (2) would
then meet nontrivially for every pair of nonzero boundary contractions. An
equality of nonzero tensors

```text
h tensor c_beta = a_alpha tensor k
```

forces both boundary contractions to be pure tensors with the same
middle-factor line in `Y`. Fixing one contraction and varying the other shows
that every first and last boundary contraction of `f` uses a common line
`ell<=Y`. Hence

```text
f in (ell tensor X tensor Y) intersect
     (Y tensor X tensor ell)
  = ell tensor X tensor ell.
```

Thus `f=y tensor x tensor y` for nonzero `x in X,y in ell`. Since
`F<=C tensor Y` and `F<=Y tensor A`, contraction gives

```text
y tensor x in C,       x tensor y in A.
```

This puts the nonzero tensor `x tensor y` in
`A intersect tau(C)`, contradicting transversality and proving (1).

For sharpness, choose `x0 in X`, an `r`-plane `H<=X` with `x0 notin H`,
and independent `z,y in Y`, and put

```text
C=k(z tensor x0),
A=(H tensor z)+k(x0 tensor y),
E=H tensor z tensor x0,
F=k(z tensor x0 tensor y).
```

Then the quadratic spaces are transverse and
`(dim W0,dim W1)=(r,0)`.

## Exact D29/G6 consequence

The complete binary Profile/Route-1 fixture consists of all 6,004
dimension-29 determinant-`-1` rank-two profiles having a one- or two-arrow
direction, at global-dimension bound six. Replacing the former total bound
`r+1` for `r>=3` by (1) closes exactly nine of the 129 former survivors:

```text
D29-S039-(3,2)-P256
D29-S043-(4,2)-P249
D29-S043-(4,2)-P252
D29-S043-(4,2)-P568
D29-S047-(5,2)-P188
D29-S047-(5,2)-P407
D29-S051-(6,2)-P243
D29-S043-(4,2)-P314
D29-S047-(5,2)-P225
```

The first seven have cubic-to-quartic dimensions `(3,1)->(2,2)` and the
last two have `(4,1)->(3,2)`. The exact residual is therefore 120 before
the higher-syzygy transition screen. Stage ordering attributes 521 profile
closures to the strengthened opposite-line stage. Relative to the preceding
129-survivor production baseline, it avoids 89 prescreens, 88 GLPK calls,
and 20 exact infeasibility audits.

The maintained control invocation is

```bash
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --pre-degree-one-simple-free \
  --pre-higher-syzygy-transition \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-pre-higher-syzygy-transition-control.json
```

The computation used Python 3.12.11, `swiglpk` 5.0.13/GLPK exact rational
LP, Z3 5.0.0 `QF_LIA`, `GF(2)`, rank two, determinant `-1`, dimension 29,
and global-dimension bound six. The exact invariant counts are 6,004
profiles, 120 survivors, 2,441 prescreens, 2,306 GLPK calls, and 992 exact
infeasibility audits. Concurrent machine load makes the recorded wall time
non-evidentiary.

## Canonical implications

- Strengthen Claim 53's opposite-cubic-line total to `dim W0+dim W1<=r`
  for every `r`.
- Route 1 uses this bound before constructing numerical feasibility systems.
- The intermediate exact D29/G6 residual is 120 profiles.
