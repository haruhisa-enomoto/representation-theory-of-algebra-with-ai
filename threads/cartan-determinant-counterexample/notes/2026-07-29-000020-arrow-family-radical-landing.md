# Arrow families land in the opposite radical

Date: 2026-07-29T00:00:20+09:00

Agent: codex

Status: proved/agent; the stated dimension-29 Route-1 comparison is
verified-computationally

## Module inequality

Let `A` be a finite-dimensional split-basic algebra over an arbitrary field
whose ordinary quiver is loopless with vertices `0,1`. Fix one module side.
For a finite-dimensional module `M`, write

```text
D_j=dim M e_j,
t_j=[top M:S_j],
a_j=# arrows j -> 1-j.
```

If `S_j` is not a direct summand of `M`, then

```text
t_j+a_j t_(1-j) <= a_j D_(1-j).                 (1)
```

Equivalently, `t_j<=a_j dim(rad M)e_(1-j)`.

For right modules, combine multiplication by an arrow basis leaving `j`:

```text
Phi_j:M e_j -> (M e_(1-j))^(a_j).
```

Its kernel is `soc(M)e_j`. A simple submodule `S_j` splits from `M` exactly
when it is not contained in `rad M`; hence absence of such a summand gives

```text
t_j
 = D_j-dim(rad M)e_j
 <= D_j-dim soc(M)e_j
 = rank Phi_j.
```

Every arrow image lies in `rad M`, so

```text
rank Phi_j
 <= a_j dim(rad M)e_(1-j)
 = a_j(D_(1-j)-t_(1-j)).
```

This proves (1). The left-module statement is its application to `A^op`.
No coefficient-field hypothesis is used.

The factor `a_j` is sharp from these data alone. For the radical-square-zero
quiver with `a` arrows `0->1` and one reverse arrow, take
`M e_0=(k^r)^a`, `M e_1=k^r`, let the forward arrows be the coordinate
projections, and let the reverse arrow act by zero. Then the combined map is
an isomorphism, `S_0` does not split, and equality holds in (1).

## Coupled second-syzygy restrictions

On one fixed module side put

```text
K_s=Omega^2(S_s),
D_(s,j)=dim K_s e_j,
beta_(s,j)=[top K_s:S_j].
```

Claim 43's strict-kernel recurrence computes `D_(s,j)` from the
source-indexed radical-layer profile. Absence of the summand
`S_j | K_s` requires

```text
beta_(s,j)+a_j beta_(s,1-j)
 <= a_j D_(s,1-j).                                (2)
```

Finite projective dimension therefore imposes the two self inequalities

```text
beta_(0,0)+a_0 beta_(0,1) <= a_0 D_(0,1),
beta_(1,1)+a_1 beta_(1,0) <= a_1 D_(1,0),         (3)
```

and, separately on each module side, one of the two cross alternatives

```text
beta_(0,1)+a_1 beta_(0,0) <= a_1 D_(0,0),         (4a)
beta_(1,0)+a_0 beta_(1,1) <= a_0 D_(1,1).         (4b)
```

Indeed, failure of a self inequality gives
`S_s | Omega^2(S_s)`. Failure of both cross alternatives gives the
same-side two-cycle

```text
S_1 | Omega^2(S_0),       S_0 | Omega^2(S_1).
```

Left and right edges cannot be mixed.

Claim 43 also supplies the filtered outgoing-arrow capacity
`kappa(s,j)`. The complete absence condition combines both restrictions:

```text
beta_(s,j)
 <= min(kappa(s,j),
        a_j(D_(s,1-j)-beta_(s,1-j))).              (5)
```

For the cross disjunction, the same choice of absent summand must satisfy
both the `kappa` and radical-landing inequalities. Thus the logical form on
each module side is

```text
(kappa(0,1) condition and (4a))
or
(kappa(1,0) condition and (4b)).
```

Choosing the two disjunctions independently would be weaker and would not
encode the theorem.

The repository's source-projective convention sends right strict-kernel
data to Route-1 left systems and left strict-kernel data to Route-1 right
systems. The maintained certificate and shared binary selector use this
conversion.

## Exact D29/G6 comparison

The exact population is every one of the `6,004` dimension-29 profiles with
a one- or two-arrow direction at global-dimension bound six. The field label
is `GF(2)`; the new inequalities are characteristic-free.

The former Route-1 residual had `185` profiles. With only this theorem
enabled and the new line-parent theorem disabled, `180` survive. With both
new theorems enabled, `150` survive. The five radical-landing closures are:

```text
D29-S004-(4,2)-P34
D29-S019-(4,2)-P181
D29-S019-(4,2)-P197
D29-S019-(4,2)-P255
D29-S043-(4,2)-P657
```

They are disjoint from the 30 final-residual closures supplied by the
line-parent two-step theorem.

The exact commands, package versions, and local data paths are recorded in
[`rank-two-line-parent-and-radical-landing.md`](../../../results/cartan-determinant-counterexample/rank-two-line-parent-and-radical-landing.md).
Runtime measurements were made while the independent production hunt was
active and are not performance evidence.

## Canonical implications

- Claim 43 gains (1)--(5), including the self restrictions and the
  same-selector cross disjunction.
- Route-1 numerical artifacts use schema v7. Candidate and parked artifacts
  from an older numerical schema are recomputed rather than reused.
- Jointly with the line-parent theorem, the complete D29/G6 one/two-arrow
  Route-1 residual is `150`.
