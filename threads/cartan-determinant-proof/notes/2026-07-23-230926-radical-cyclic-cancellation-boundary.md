# The radical-cyclic cancellation boundary

Date: 2026-07-23T23:09:26+09:00
Agent: codex; ADR witness found by internal agent `radical_root_search`,
spectral-sequence analysis supplied by internal agent `cyclic_cancellation`,
and both audited by lead codex
Status: mixed; exact statuses are stated below

## A finite-global-dimension algebra with a unit-disk Cartan root

Work over `Q`. In the thread's left-module convention, set

```text
C = Q<x,y>/(x^2,y^3,xy-y^2x),
G = C direct_sum C/J^3 direct_sum C/J^2 direct_sum C/J,
A = End_C(G)^op.
```

Auslander's ADR lemma gives finite global dimension for `End_C(G)`, hence
also for its opposite `A`. The version needed here is quoted by Saorin at
`references/derived/text/saorin-monoid-gradings-cartan.txt`, lines 379--381.
Saorin's lines 524--526 give the six-element basis and Loewy length four for
the opposite source algebra.

**Verified-computationally.** Exact QPA calculation over `Q` gives

```text
dim A=48,       Loewy length(A)=9,       gldim A=4.
```

The projective-row radical-layer Cartan matrix is

```text
[1+t^2+t^3+t^5+t^6+t^8  t+t^3+t^4+t^6+t^7  t^2+t^4+t^5  t^3]
[t+t^2+t^4+t^5+t^7      1+t^2+t^3+t^5+t^6  t+t^3+t^4    t^2]
[t+t^3+t^4+t^6          t+t^2+t^4+t^5       1+t^2+t^3    t  ]
[t^2+t^4                t^2+t^3              2t           1  ]
```

and

```text
D_A(t)=1-t^2+t^3.
```

Layerwise the `(i,j)` entry is

```text
dim e_i(J^p/J^(p+1))e_j
  = [J^p A e_j/J^(p+1) A e_j:S_i],
```

so the QPA right-projective-row matrix is numerically already the thread's
left simple-row/projective-column matrix. Since `D_A(-1)=-1` and
`D_A(0)=1`, `D_A` has a zero in the open unit disk. Its unique such zero is
`-1/rho`, where `rho^3=rho+1`; the corresponding radical-graded cyclic-Euler
coefficients have exponential limsup rate `rho`, approximately `1.324718`.

Scalar extension from `Q` to `Qbar` puts the example inside the campaign's
algebraically closed characteristic-zero scope. Because the semisimple
quotient is split, the radical layers and `D_A(t)` are unchanged; base
change of the computed simple projective resolutions preserves global
dimension four.

Taking `End_C(G)` rather than its opposite transposes every radical-layer
Cartan matrix and changes none of these determinant assertions.

Finite global dimension gives `HC_*(A,J)=0` in characteristic zero.
Consequently this is an actual homologically smooth algebra in which the
exponential `E_1` signal from
[`cartan-determinant-proof:3`](../CLAIMS.md#3-negative-determinant-forces-exponential-radical-graded-cyclic-cancellation)
is canceled completely.

The durable computation package is:

- [`adr-radical-cartan-unit-disk-root.md`](../../../results/cartan-determinant-proof/adr-radical-cartan-unit-disk-root.md);
- `adr-radical-cartan-unit-disk-root.json`;
- [`verify-adr-radical-cartan-root-python-qpa.py`](../../../experiments/cartan-determinant-proof/verify-adr-radical-cartan-root-python-qpa.py).

This is not a positive-real-root example:

```text
D_A(t)=1-t^2(1-t) >= 23/27
```

on `[0,1]`.

## A fiber-product ADR family with positive Cartan roots

The positive-real strengthening also fails. Let

```text
B^(1)=Q<x,y>/(x^2,y^3,yx-xy^2)
```

with its augmentation to `Q`, and let `B_r` be the fiber product of `r`
copies over these augmentations. Equivalently, use generators `x_s,y_s`
for `1<=s<=r`, impose the displayed three relations in each branch, and
kill every product between generators in distinct branches. If `I_s` is the
radical of branch `s`, then

```text
B_r=Q 1 direct_sum direct_sum_s I_s,
J^a=direct_sum_s I_s^a,
dim B_r=1+5r,        J^4=0.
```

Put

```text
M_a=B_r/J^a              (1<=a<=4),
G_r=M_4 direct_sum M_3 direct_sum M_2 direct_sum M_1,
Gamma_r=End_(mod-B_r)(G_r),
A_r=Gamma_r^op.
```

**Proved/literature for global dimension; proved/agent reduction from a
verified-computationally seed for the determinant.** After extending scalars
to `K=Qbar`, Tsukamoto's right-module result proves

```text
gldim(Gamma_r tensor_Q K)<=4.
```

Indeed, each Loewy-length stratum of this local ADR module has one
indecomposable, so `n_M=4` in her Corollary 2.8; see
`references/items/arxiv/1805.08085v2/source/arxiv-source.tex`, lines
208--220, 365--394, and 509--522. Finite-dimensional duality gives the same
bound for `A_r tensor_Q K`. Over `Q`, Saorin's ADR lemma already gives the
finiteness needed for the seed calculation. The radical-layer determinant is

```text
D_(A_r)(t)=1-r t^2+r t^3.                         (1)
```

Here is the structural proof of (1). A right-module map
`f:M_a->M_b` is determined by `z=f(1)` and is well-defined exactly when
`zJ^a=0` in `M_b`. Writing `z=lambda+sum_s z_s` gives

```text
Hom(M_a,M_b)
  = (Q q_ab if a>=b, else 0) direct_sum direct_sum_s K_s(a,b),
```

where `q_ab` is the common quotient map and `K_s(a,b)` consists of maps
whose value at one is supported on branch `s`. The `q_ab` span the chain
incidence algebra `T`. The spaces

```text
K_s=direct_sum_(a,b) K_s(a,b)
```

are two-sided ideals, and `K_s K_u=0` for `s!=u`. Since each `K_s` is
nilpotent and `Gamma_r/(direct_sum K_s)=T`,

```text
rad Gamma_r=N direct_sum direct_sum_s K_s,
N=rad T.
```

For `p>=1`, let `L_(s,p)` be the span of the length-`p` words in
`N` and `K_s` containing at least one `K_s` letter. Expanding words and
using the cross-branch zero products gives

```text
(rad Gamma_r)^p=N^p direct_sum direct_sum_s L_(s,p).
```

Moreover `T+K_s` is canonically the one-branch endomorphism algebra.
Consequently, entry by entry and up to the harmless transpose between
`Gamma_r` and `A_r`,

```text
C_r(t)=U(t)+r Delta(t),        Delta=C_1-U,

U(t)=
[1 t t^2 t^3]
[0 1 t   t^2]
[0 0 1   t  ]
[0 0 0   1  ].
```

The exact seed matrix `C_1` is the QPA-certified matrix in the preceding
section. Direct multiplication gives

```text
U^(-1) Delta =
[0                 0                    0          0]
[t                 0                    0          0]
[t^6-t^5+t^4+t     t(t^4-t^2+t+1)      t^2(t-1)  0]
[t^4+t^2           t^2(t+1)             2t         0].
```

This is lower triangular, so

```text
det C_r(t)
 = det(I+r U^(-1)Delta)
 = 1+r t^2(t-1),
```

which proves (1) without extrapolating a finite search.

For `r=7`, `dim B_7=36`, `dim A_7=276`, and

```text
D_(A_7)(1/2)=1/8,
D_(A_7)(2/3)=-1/27,
D_(A_7)(1)=1.
```

Thus `D_(A_7)` has one root in `(1/2,2/3)` and another in `(2/3,1)`.
Since `D_(A_7)'(t)=7t(3t-2)`, it is strictly decreasing before `2/3`
and strictly increasing after `2/3`; each of these roots is unique.
Scalar extension to `Qbar` preserves the split radical layers and the
finite projective resolutions, giving the same example over the campaign's
algebraically closed characteristic-zero field.

The exact family calculation is preserved in:

- [`fiber-adr-positive-roots.md`](../../../results/cartan-determinant-proof/fiber-adr-positive-roots.md);
- `fiber-adr-positive-roots.json`;
- [`verify-fiber-adr-positive-roots.py`](../../../experiments/cartan-determinant-proof/verify-fiber-adr-positive-roots.py).

## Exact universal spectral-sequence bounds

**Proved/agent.** Let `J^L=0` and filter the ordinary relative cyclic total
complex by total `J`-adic weight across its tensor factors. Write `E_r(p,n)`
for filtration degree `p` and total cyclic degree `n`. Then

```text
E_1(p,n)=HC_n^p(gr_J A,J(gr_J A)),
d_r:E_r(p,n) -> E_r(p+r,n-1).
```

The `E_1` page lies in the wedge

```text
ceil(p/(L-1))-1 <= n <= p-1.
```

The lower bound follows because a cyclic chain in total degree `n` has at
most `n+1` tensor factors, each of radical weight at most `L-1`. The upper
bound is the positive-internal-degree vanishing
`HC_n^p=0` for `n>=p`, recorded in Bergh--Madsen at
`references/items/arxiv/0803.3550v1/source/arxiv-source.tex`, lines 184--210.
It follows that a differential incident with `(p,n)` satisfies

```text
outgoing: r <= (L-1)n-p,
incoming: r <= p-n-2.
```

After an `A/J`-bimodule splitting, the cyclic differential has filtration
components

```text
d=d_0+d_1+...+d_(L-3).
```

Connes' operator preserves radical weight; only multiplication of two
positive-weight factors can raise it, by at most `L-3`. Nevertheless,
higher-page differentials remain unbounded through zigzags, even when the
chain differential has only `d_0+d_1`.

If `rho_(r,p,n)` is the rank of `d_r` out of `(p,n)`, pagewise Euler
transport is

```text
chi_r(t)-chi_(r+1)(t) = (1-t^r)Q_r(t),
Q_r(t)=sum_(p,n)(-1)^n rho_(r,p,n)t^p.
```

There is no sign constraint on `Q_r`.

## A sharp formal cancellation model

**Proved/agent.** The universal wedge and slope constraints cannot exclude
even an eventual one-sign exponential signal associated with a positive real
singularity.

Let `chi(t)=sum_p a_p t^p` be any integer series after discarding a finite
prefix, and put

```text
q_p=sum_(i<=p)a_i,
chi(t)=(1-t)sum_p q_p t^p.
```

For every sufficiently large `p`, choose `n_p` near `p/2` with parity
`(-1)^(n_p)=sign(q_p)`. Put `|q_p|` generators in each of

```text
X_p: (p,n_p),       Y_p: (p+1,n_p-1),
```

and let `d_1:X_p->Y_p` be an isomorphism. The choices can be made so that

```text
p>n_p,       p+1<=3n_p,
```

which puts both terms inside the Loewy-length-four wedge. The `E_1` Euler
series is exactly `chi`, the complex dies at `E_2`, and the total complex is
contractible by a homotopy that loses only one filtration step.

This is a filtered-complex countermodel, not an algebra realization. It
proves that the listed filtered-complex consequences of finite global
dimension--zero abutment, convergence, the filtration slopes,
bounded-shift contraction, and even eventual coefficient sign--cannot by
themselves turn the positive real root into a contradiction. A successful
cyclic proof must use additional multiplication or mixed-complex orientation.

## Canonical implications

- The proposed unit-disk zero-free strengthening is refuted.
- The narrower positive-real zero-free strengthening is also refuted by the
  seven-branch ADR algebra.
- Mere exponential radical-graded cyclic growth is compatible with finite
  global dimension in an actual algebra, and actual positive-real
  singularities can be canceled.
- Universal spectral-sequence bounds do not protect even a positive-real
  singularity.
- The endpoint distinction still visible is parity/orientation: this family
  has `D(0)=D(1)=1` and two positive roots, whereas a determinant-negative
  algebra would have `D(0)=1,D(1)=-1` and odd crossing parity. A surviving
  cyclic proof must control that orientation, not the existence of roots.
