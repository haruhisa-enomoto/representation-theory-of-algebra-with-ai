# Forced simple splitting and deflated Betti transitions

Date: 2026-07-29T05:30:47+09:00

Agent: codex

Status: proved/agent; current `GF(2)` D29/G6 impact audited exactly

## Setup

Let `B` be either `A`, for right modules, or `A^op`, for left modules.
Assume that `B` is split basic with a loopless two-vertex quiver. Write

```text
P_i=e_iB,                 a_i=#(arrows i->1-i).
```

Use Claim 42's projective-radical capacity matrix `rho` for `B`; its rows
are indexed by the next syzygy top and its columns by the source projective.
Thus every simple-summand-free minimal syzygy with preceding projective
Betti row `b` satisfies

```text
beta_j <= sum_i rho_(j,i)b_i.
```

All Betti rows below use minimal projective resolutions.

## Rowwise forced-summand floor

Let

```text
K=ker(P->M),              P=direct-sum_i P_i^(b_i),
```

where `P->M` is a projective cover. If `u_j(K)` is the multiplicity of
`S_j` as a direct summand of `K`, then

```text
u_j(K) >= beta_j(K)-sum_i rho_(j,i)b_i.             (1)
```

This is a rowwise statement: no hypothesis is imposed on simple summands
of the other isomorphism class.

To prove it, put `R=rad P`. In the filtered-rank proof of Claim 42, the
combined outgoing-arrow map

```text
Phi_j:R e_j -> (P J^2 e_(1-j))^(a_j)
```

has rank at most `sum_i rho_(j,i)b_i`, while its kernel on the relevant
semisimple layer is a direct sum of copies of `S_j`. Split

```text
K=S_j^(u_j(K)) direct-sum K'
```

with `K'` containing no `S_j` summand. The Claim-43 intersection argument
then gives

```text
beta_j(K') <= rank Phi_j <= sum_i rho_(j,i)b_i.
```

Since `beta_j(K')=beta_j(K)-u_j(K)`, this is (1).

The use of a projective cover is essential: (1) is not asserted for an
arbitrary nonminimal kernel.

## Deflating the maximal-simple resolution

Now assume that `B` has finite global dimension `g`, and label its two
simples so that Claim 43 gives

```text
pd S_r=g,                 pd S_s=g-1,       s=1-r.
```

Let `beta^r_n,beta^s_n` be their Betti rows and define

```text
d=max(0,a_r-rho_(s,r)).                              (2)
```

Since `beta^r_1=a_r e_s`, (1) shows that at least `d` copies of `S_s`
split from `Omega(S_r)`. Choose `d` of them and write

```text
Omega(S_r)=S_s^d direct-sum N.                       (3)
```

The number `d` is a guaranteed floor, not necessarily the full
multiplicity. Additivity and uniqueness of minimal resolutions make

```text
gamma_q=beta^r_(q+1)-d beta^s_q                      (4)
```

the Betti rows of `N`. In particular, componentwise,

```text
gamma_q>=0,
gamma_(q+1)<=rho gamma_q                 for every q>=0.   (5)
```

For the only new case `q=0`, note that `pd N<=g-1`. A simple summand of
`Omega(N)` would have projective dimension at most `g-2`, whereas the two
simples have projective dimensions `g` and `g-1`. Hence `Omega(N)` is
simple-summand-free, so Claim 42 applies. The later cases follow in the
same way, or directly from Claim 42's all-degree transition.

Equivalently, for all `q>=0`,

```text
beta^r_(q+1) >= d beta^s_q,

beta^r_(q+2)-d beta^s_(q+1)
 <= rho(beta^r_(q+1)-d beta^s_q).                   (6)
```

At the first step this includes the useful two-sided interval

```text
d a_s e_r <= beta^r_2
            <= d a_s e_r+(a_r-d)rho e_s.            (7)
```

The theorem is characteristic-free and determinant-free. It is applied
independently to `A` and `A^op`; matrices and arrow counts from the two
module sides must not be mixed. In Route 1, the system labelled `left` uses
the certificate side `right`, and the system labelled `right` uses the
certificate side `left`.

## Sharp family

Over any field, take `p>=1` arrows `a_i:0->1`, one arrow `b:1->0`, and
relations

```text
a_i b=0                 (1<=i<=p).
```

For right modules,

```text
pd S_0=2,                 pd S_1=1,
Omega(S_0)=S_1^p,
rho=[[0,1],[0,0]],        d=p.
```

Thus the forced multiplicity can be arbitrarily large, and (4)--(7) are
sharp. The cases `p=1,2,3` were also checked with the repository's
source-faithful QPA Python engine (`qpa-rust` 0.1.0 under Python 3.12.11)
over `GF(2)`, using right modules and left-to-right path multiplication.

## Exact current-frontier audit

The exact current D29/G6 artifact contains all 119 survivors from the
complete 6,004-profile `GF(2)` rank-two determinant-`-1` cover with
`min(arrows)<=2`:

```text
.research-scratch/cartan-determinant-counterexample/
2026-07-29-d29-g6-residual-119-current/survivors.json
```

For each survivor, both module sides have

```text
d=0.
```

The exact distribution is

```text
left:  d=0 on 119/119,
right: d=0 on 119/119.
```

Among all terminal-oriented D29 profiles, positive `d` occurs before the
current residual but every such profile already closes at an earlier
structural or individual numerical stage. A scratch insertion of (6) kept
the production counts unchanged:

```text
survivors                 119
prescreens              2,407
GLPK calls              2,278
exact audits              976
```

Accordingly, the theorem is retained as a strict, cheap future restriction
but is not added to the runner until a representative frontier contains a
positive-`d` residual.

## Canonical implications

- Add the rowwise summand floor and deflated recurrence to Claim 42.
- Record the restriction as proved but not integrated: it gives no work
  reduction on the current exact D29/G6 fixture.
