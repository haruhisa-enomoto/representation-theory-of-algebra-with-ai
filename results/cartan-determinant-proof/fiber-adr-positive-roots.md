# Computation: fiber-product ADR positive roots

Date: 2026-07-23T23:39:20+09:00
Agent: codex; family found by internal agent `radical_root_search`,
independently audited by `fiber_adr_audit`, and verified by lead codex
Status: proved/agent reduction from a verified-computationally seed

## Question and scope

Test the proposed strengthening

```text
gldim A<infinity  =>  det C_(gr_rad A)(t) != 0 for 0<t<1.
```

The result is an exact infinite family over `Q`, with a 276-dimensional
member having two positive roots. Scalar extension gives the same witness
over `Qbar`.

## Family and conventions

Let

```text
B^(1)=Q<x,y>/(x^2,y^3,yx-xy^2)
```

and let `B_r` be the fiber product of `r` copies over their augmentations.
Thus `B_r` has generators `x_s,y_s`, the three displayed relations on each
branch, and all products between distinct branches equal to zero. Its
dimension is `1+5r` and its radical has fourth power zero.

For right modules put

```text
G_r=B_r + B_r/J^3 + B_r/J^2 + B_r/J,
Gamma_r=End_(mod-B_r)(G_r),
A_r=Gamma_r^op.
```

After scalar extension to `Qbar`, Tsukamoto's ADR bound gives
`gldim(Gamma_r tensor_Q Qbar)<=4`: in this local case each Loewy-length
stratum has one indecomposable, so her invariant is `n_M=4`. See
`references/items/arxiv/1805.08085v2/source/arxiv-source.tex`, lines
208--220, 365--394, and 509--522. Finite-dimensional duality gives the same
bound for `A_r tensor_Q Qbar`. The opposite is used to match QPA's
right-action/path convention. Keeping `Gamma_r` instead merely transposes
all radical-layer Cartan matrices.

## Exact structural reduction

Every map `B_r/J^a -> B_r/J^b` splits uniquely into a common scalar quotient
map, when `a>=b`, and one map supported on each branch. The common maps form
the chain incidence algebra `T`; the branch parts are ideals `K_s`, with
`K_sK_u=0` for `s!=u`. If `N=rad T` and `L_(s,p)` is the span of the
length-`p` words in `N` and `K_s` containing a `K_s` letter, then

```text
(rad Gamma_r)^p=N^p direct_sum direct_sum_s L_(s,p).
```

Since `T+K_s` is the one-branch algebra, the radical-layer matrix, in the
seed certificate ordering and up to transpose, is

```text
C_r(t)=U(t)+r Delta(t),       Delta=C_1-U,

U(t)=
[1 t t^2 t^3]
[0 1 t   t^2]
[0 0 1   t  ]
[0 0 0   1  ].
```

The separately reconstructible QPA computation supplies the exact matrix
`C_1`. It gives

```text
Delta=
[t^2+t^3+t^5+t^6+t^8  t^3+t^4+t^6+t^7  t^4+t^5  0]
[t+t^2+t^4+t^5+t^7    t^2+t^3+t^5+t^6  t^3+t^4  0]
[t+t^3+t^4+t^6        t+t^2+t^4+t^5     t^2+t^3  0]
[t^2+t^4              t^2+t^3            2t       0].
```

Exact expansion over `Z[r,t]` gives

```text
det C_r(t)=1-r t^2+r t^3.
```

This is a structural family calculation from one fully certified seed, not
an extrapolation from several computed values.

## The seven-branch witness

For `r=7`,

```text
dim B_7=36,        dim A_7=276,
D_(A_7)(t)=1-7t^2+7t^3,

D_(A_7)(1/2)=1/8,
D_(A_7)(2/3)=-1/27,
D_(A_7)(1)=1.
```

Therefore `D_(A_7)` has a root in `(1/2,2/3)` and another in `(2/3,1)`.
Its derivative is `7t(3t-2)`, so monotonicity makes each root unique.
Its ordinary Cartan determinant remains one.

The algebras are split basic. After extension from `Q` to `Qbar`, radicals
and their powers base-change exactly, while the ADR projective resolutions
remain finite. Hence the positive roots persist over the campaign's
algebraically closed characteristic-zero field.

## Reproduction

- Seed QPA certificate:
  `adr-radical-cartan-unit-disk-root.json`
- Family certificate:
  `fiber-adr-positive-roots.json`
- Seed verifier:
  [`verify-adr-radical-cartan-root-python-qpa.py`](../../experiments/cartan-determinant-proof/verify-adr-radical-cartan-root-python-qpa.py)
- Family verifier:
  [`verify-fiber-adr-positive-roots.py`](../../experiments/cartan-determinant-proof/verify-fiber-adr-positive-roots.py)
- Backend: qpa-rust Python binding `0.1.0` for the seed; SymPy `1.14.0`
  for the exact family determinant
- Coefficients/module side: `Q`, right modules
- Commands:

  ```text
  uv run python tools/research_preflight.py --profile qpa
  uv run python experiments/cartan-determinant-proof/verify-adr-radical-cartan-root-python-qpa.py
  uv run python experiments/cartan-determinant-proof/verify-fiber-adr-positive-roots.py
  ```

## Canonical implication

Finite global dimension does not make the radical-layer Cartan determinant
zero-free on `(0,1)`. A proof of the Cartan determinant conjecture through
this interpolation must control the parity or orientation of positive-root
crossings, rather than prohibit positive roots.
