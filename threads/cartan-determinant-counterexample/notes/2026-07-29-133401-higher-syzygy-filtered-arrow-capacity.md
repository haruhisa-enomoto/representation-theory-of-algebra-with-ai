# Higher-syzygy filtered-arrow capacity

Date: 2026-07-29T13:34:01+09:00

Agent: codex

Status: proved/agent (theorem); verified-computationally (stated audits)

## Statement

Let `A` be a finite-dimensional split-basic algebra whose ordinary quiver
has two vertices and no loops. Work on one fixed module side. Let `a_j` be
the number of arrows from `j` to `1-j`. If a finite-dimensional module `M`
has no simple direct summand and

```text
b_j=[top M:S_j],       x_l(j)=dim (rad^l M)e_j,
```

then for every vertex `j` and every `l>=0`,

```text
b_j<=dim(M e_j)-x_l(j)+a_j x_(l+1)(1-j).             (1)
```

Equivalently,

```text
b_j<=sum_(m<l) dim gr_m(M e_j)
     +a_j sum_(m>=l+1) dim gr_m(M e_(1-j)).           (2)
```

For a nonsemisimple finite-global-dimension rank-two algebra, Claim 43 makes
every nonzero `Omega^n(N)`, `n>=2`, simple-summand-free, so (1) applies at
every higher syzygy. The assertion is characteristic-free and does not use
the determinant.

## Proof

Choose arrow lifts `alpha_1,...,alpha_(a_j)` leaving `j` and form

```text
Phi_j:M e_j -> (M e_(1-j))^(a_j),
      x |->(x alpha_1,...,x alpha_(a_j)).
```

The loopless arrow lifts generate the radical, so
`ker Phi_j=soc(M)e_j`. Since `M` has no simple direct summand, every simple
submodule lies in `rad M`; therefore

```text
b_j
 <=dim(M e_j)-dim(soc M)e_j
 =rank Phi_j.
```

Multiplication by an arrow raises the radical filtration:

```text
Phi_j(rad^l M e_j)
 <=((rad^(l+1)M)e_(1-j))^(a_j).
```

Split the rank into the contribution from the quotient by `rad^l M e_j`
and the image of that subspace. This gives the right side of (1). Expanding
the filtration gives (2).

The bound is optimal from these data alone. For an otherwise arbitrary
filtration-raising linear map, the maximum rank is the matching number in a
Ferrers bipartite graph; its vertex-cover cuts are exactly the right sides
of (2). A stronger profile-only screen therefore needs new incidence data,
such as actual arrow-image subspaces or linear parts of consecutive
differentials.

## Exact runner audit

The corresponding Route-1 rows were inserted only in a disposable audit.
On the complete uncapped `D29/G6` census, current Route 1 closes `8,121` of
`8,266` profiles and leaves `145`; (1) closes no additional profile. On the
`93` saved Route-1 survivors then present in the live `D36/G5` hunt, it
again closes none.

The maintained runner is therefore unchanged: adding solver rows with zero
current differential would increase its hot-path work. The theorem remains
available when a future profile system retains finer syzygy-filtration data.

## Canonical implications

- Add (1) to Claim 42 as a reusable all-degree transition criterion.
- Record explicitly that the present `D29/G6` and saved `D36/G5` frontiers
  do not justify integrating these rows.
