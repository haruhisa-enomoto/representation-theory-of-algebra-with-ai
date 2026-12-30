# All-degree syzygy-socle incidence

Date: 2026-07-29T18:23:25+09:00

Agent: codex

Status: proved/agent; finite leverage verified computationally in the stated
scopes

## Statement

Let `A` be a split-basic finite-dimensional algebra over an arbitrary field
whose quiver has two vertices and no loops. Work first with right modules,
write `P_i=e_iA`, put `bar(j)=1-j`, and let `a_j` be the number of arrows
`j->bar(j)`. Define

```text
H_q(k,i)=[rad^q P_i/rad^(q+1)P_i:S_k].
```

For `a_j>0`, set

```text
sigma_(j,i)
 = dim(P_i e_j)-sum_(q>=1) ceil(H_q(bar(j),i)/a_j).
```

If `a_j=0`, set `sigma_(j,i)=dim(P_i e_j)`. Let

```text
K subseteq P=direct-sum_i P_i^(b_i),
x_l(j)=dim(rad^l K)e_j.
```

Then, for every `j` and `l>=0`,

```text
x_l(j)-a_j x_(l+1)(bar(j))
 <= dim(soc K)e_j
 <= sum_i sigma_(j,i)b_i.                            (1)
```

In particular, if `K=Omega^n(S)` lies in the preceding projective
`P_(n-1)=direct-sum_i P_i^(beta_(n-1,i))`, then for every `n>=1`,

```text
x_(n,l,j)-a_j x_(n,l+1,bar(j))
 <= sum_i sigma_(j,i)beta_(n-1,i).                   (2)
```

The left-module statement is obtained by applying the same result to
`A^op`. No determinant or finite-global-dimension hypothesis is needed.

## Proof

Choose lifts `alpha_1,...,alpha_(a_j)` of the arrows leaving `j`. For any
right module `M`, define

```text
Phi_(M,j): M e_j -> (M e_(bar(j)))^(a_j),
            z |-> (z alpha_1,...,z alpha_(a_j)).
```

The arrow lifts generate `J/J^2`. Hence an element killed by all of them is
killed by `J` after iterating through the nilpotent radical filtration, and

```text
ker Phi_(M,j)=soc(M)e_j.                             (3)
```

Give `P_i` its radical filtration. At degree `d`, the associated-graded
coordinate maps of `Phi_(P_i,j)` have target
`gr_(d+1)(P_i)e_(bar(j))`. Their images span that target because

```text
rad^(d+1)P_i=rad^d(P_i)J.
```

If its dimension is `t`, one coordinate map has rank at least
`ceil(t/a_j)`, so the product map has at least that rank. Contributions in
different associated-graded degrees are filtration-independent. Summing over
`d>=0` and reindexing `q=d+1` gives

```text
rank Phi_(P_i,j)
 >= sum_(q>=1) ceil(H_q(bar(j),i)/a_j).
```

Together with (3), this proves
`dim(soc P_i)e_j<=sigma_(j,i)`. For `a_j=0`, the arrow map has zero target
and the stated evident bound applies.

For the lower bound, multiplication by an arrow sends
`rad^l K e_j` into `rad^(l+1)K e_(bar(j))`. Splitting the rank into the
contribution from the quotient by `rad^l K e_j` and from this subspace yields

```text
rank Phi_(K,j)
 <= dim(K e_j)-x_l(j)+a_j x_(l+1)(bar(j)).
```

Equation (3) is therefore the left inequality in (1). Finally,
`soc K=K intersect soc P`, so the projective-socle bound and direct-sum
additivity give the right inequality. Substituting a syzygy and its preceding
projective proves (2).

The degreewise projective rank bound and the filtration-cut bound are sharp
among abstract filtered linear maps having only the stated
degreewise-surjectivity data. This does not assert simultaneous sharpness
among realizable algebra presentations.

## Relation to the previous filtered-arrow row

For a module with no simple direct summand, the top multiplicity satisfies

```text
[top K:S_j] <= rank Phi_(K,j).
```

Combining this with the new lower bound on `dim(soc K)e_j` recovers Claim
42's earlier filtered-arrow inequality. Formula (1) is stronger in structure:
it sandwiches the same socle between intrinsic radical cuts of `K` and a
profile-only capacity of the preceding projective. Claim 43's terminal
short-projective bound is the terminal special case of the projective-socle
side, while (2) applies at every syzygy degree, both vertices, and both module
sides.

This argument is independent of the corrected filtered-minimality issue: it
does not infer minimal relations modulo `RI+IR` from associated-graded
flatness.

## Exact finite audits and production decision

The complete uncapped D29/G6 census has `8,266` profiles. Current production
Route 1 leaves exactly `145`; adding (2) closes only
`D29-S043-(4,2)-P757`, whose sole baseline-surviving terminal tuple
`(6,5,5,6)` is exactly integer-infeasible. On the exact saved set of `146`
survivors among the
`100,401` processed D36/G5 artifacts, (2) closes ten. This second count is
not a complete D36 frontier statement.

A paired complete 6,004-profile D29/G6 one/two-arrow benchmark changed the
screen from `14.083` seconds and `101` survivors to `19.099` seconds and
`100` survivors under eager enablement. Therefore the maintained production
hunter leaves this theorem disabled; the library certificate and an opt-in
exact Route-1 audit remain available. Full scope, commands, IDs, software,
and local data manifests are in
[`rank-two-syzygy-socle-incidence.md`](../../../results/cartan-determinant-counterexample/rank-two-syzygy-socle-incidence.md).

## Canonical implications

- Extend Claim 42 by the characteristic-free interval (1) and its
  all-degree syzygy consequence (2).
- Treat the former simple-summand-free filtered-arrow row as a consequence,
  not a separate endpoint.
- Keep the new Route-1 rows opt-in until a selective residual implementation
  demonstrates positive end-to-end leverage; do not invalidate production
  caches for the eager version.
