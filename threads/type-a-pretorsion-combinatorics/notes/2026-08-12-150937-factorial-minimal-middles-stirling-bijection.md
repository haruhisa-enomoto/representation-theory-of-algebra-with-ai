# Factorial minimal middles and their Stirling permutation model

Date: 2026-08-12T15:09:37+09:00
Agent: codex
Type: proof
Strand: MIN

## Summary

For the equioriented path algebra `k(1 -> ... -> n)`, the number of distinct
minimum middles `Z_0(T)` is exactly

```text
n!.
```

More precisely, every fiber of the minimum-middle map has a canonical
coordinatewise maximum.  If `kappa(Z)` is the number of top coordinates in
that maximum, then

```text
sum_Z q^kappa(Z)=q(q+1)...(q+n-1).                 (1)
```

Thus the number with `kappa(Z)=k` is the unsigned Stirling number of the first
kind `[n k]`.  There is an explicit recursive bijection from the distinct
minimum middles to permutations of `[n]` under which `kappa` becomes the
number of left-to-right maxima.

The finite combinatorial theorem below is `proved/agent`.  Its interpretation
as a theorem about minimum middles of pretorsion theories depends on the exact
pretorsion criterion and linear-`A` minimum-middle formula in
`pretorsion-partner:1,30`, both `proved/agent`.  Earlier exhaustive checks are
no longer load-bearing.

This proof bypasses the unresolved claim that every fiber is closed under
coordinatewise join.  It proves the canonical-maximum property needed for the
count by a different induction; full join closure is not asserted.

## 1. The repeated-value crossing code

A quotient-closed subcategory has row-prefix coordinates

```text
beta_i in {i-1,i,...,n},            1<=i<=n.
```

Put `x_i=beta_i+1`, so `i<=x_i<=n+1`.  The linear-`A` formula for the minimum
middle says

```text
M[a,d] in Z_0(x)
 iff a<=d<x_a and x_i=d for some i<a.              (2)
```

Indeed, `d<x_a` is `beta_a>=d`, while an earlier occurrence `x_i=d` is
exactly an earlier row stopping at `d-1`.  Hence the entire problem is the
finite combinatorics of the map

```text
x |-> Z(x)={(a,d):a<=d<x_a and d occurs in x_1,...,x_(a-1)}.   (3)
```

Let `M_n` be its set of distinct values.

## 2. Parent and new column

For `x` of rank `n`, define its capped prefix

```text
rho(x)=(min(x_1,n),...,min(x_(n-1),n)).             (4)
```

This is a rank-`n-1` code.  For every `d<n`, capping preserves both predicates
in (2), so

```text
Z(rho(x))={(a,d) in Z(x):d<n}.                      (5)
```

The only new information is the last column

```text
S(x)={a:(a,n) in Z(x)}
    ={a:x_a=n+1 and x_i=n for some i<a}.            (6)
```

Thus a rank-`n` middle is uniquely its parent in `M_(n-1)` together with its
last-column set `S`.

We now prove inductively that every fiber has a coordinatewise maximum.  Let
`y*` be the maximum code of a parent fiber and put

```text
P={i:y*_i=n}={p_1<...<p_k}.                         (7)
```

The induction will also show that `P` is nonempty.

For any lift `x` of this parent, `x_a=n+1` with `a<n` forces
`rho(x)_a=n`, hence `a in P`.  Moreover `p_1` cannot belong to `S(x)`: an
earlier witness `x_i=n` would force `i in P`, contrary to the minimality of
`p_1`.  Therefore every possible last column satisfies

```text
S subset U(P):={p_2,...,p_k,n}.                     (8)
```

Conversely every subset in (8) occurs.  If `S` is empty, lift every position
of `P` and the new position `n` to `n+1`; there is then no occurrence of `n`.
If `S` is nonempty, put

```text
s=min S,                  r=max(P intersect [1,s)). (9)
```

The element `r` exists by (8).  Lift `y*` as follows:

```text
x_i=n+1                    for i in P with i<r,
x_r=n,
x_i=n+1 iff i in S         for i in P with i>r,
x_n=n+1 iff n in S,
x_i=y*_i                   otherwise.              (10)
```

The first occurrence of `n` is at `r`, and the later occurrences of `n+1`
are precisely `S`; hence (6) gives the desired last column.

The lift (10) is the coordinatewise maximum of its complete rank-`n` fiber.
For any other lift, its capped prefix is at most `y*` by induction.  Outside
`P` this already gives domination.  Before `r`, (10) uses the top value.  At
`r`, another lift cannot use `n+1`: the witness required by the first member
of `S` would then also put `r` into `S`.  After `r`, an `n+1` outside `S`
would similarly be visible after that witness and create an unwanted member
of `S`.  Thus every coordinate is bounded by (10).

For `n=1`, both codes have empty middle and `(2)` is the maximum, with one top
coordinate.  This establishes the induction and proves:

```text
a parent with k top positions has exactly 2^k children.        (11)
```

## 3. The Stirling polynomial

The top set of the maximum child can also be read from the construction.  For
the empty last column it is `P union {n}`, of size `k+1`.  For nonempty `S`,
write `p_(k+1)=n` and suppose `min S=p_j`, where `2<=j<=k+1`.  Then (10) has
top set

```text
{p_1,...,p_(j-2)} union S.                          (12)
```

After choosing the first member `p_j`, the later members of `S` are arbitrary.
Consequently the top enumerator of the children of a `k`-top parent is

```text
q^(k+1)+sum_(j=2)^(k+1) q^(j-1)(1+q)^(k+1-j)
 =q(1+q)^k.                                         (13)
```

Let

```text
A_n(q)=sum_(Z in M_n)q^kappa(Z).
```

The base case and (13) give

```text
A_1(q)=q,                 A_n(q)=q A_(n-1)(q+1).    (14)
```

Induction now yields (1).  In particular,

```text
|M_n|=A_n(1)=n!,
[q^k]A_n(q)=[n k].                                 (15)
```

## 4. Explicit permutation bijection

The recursion gives a statistic-preserving bijection

```text
Phi_n:M_n -> S_n,
kappa(Z)=number of left-to-right maxima of Phi_n(Z).            (16)
```

Set `Phi_1(empty)=1`.  For a rank-`n` middle, let its parent have ordered top
set `P={p_1<...<p_k}` and define markers

```text
u_h=p_(h+1) for h<k,             u_k=n.
```

The new column `S` corresponds to the subset

```text
B={h:u_h in S} subset [k].                         (17)
```

Turn `B` into another subset `L subset [k]` by

```text
B=empty:       L=[k];
B nonempty:    L={1,...,m-1} union (B\{m}),
               where m=min B.                     (18)
```

This is a bijection on subsets: unless `L=[k]`, its inverse takes the first
missing index `m` and returns `{m} union (L intersect {m+1,...,k})`.

By induction, the parent word `Phi_(n-1)` has `k` left-to-right maxima.
Cut it immediately before those maxima into blocks `C_1,...,C_k`.  Their
first entries increase, and each first entry is the maximum of its block.
Define

```text
Phi_n(Z)
 =(concatenation of C_h with h in L),
   n,
   (concatenation of C_h with h not in L),          (19)
```

preserving the block order on both sides.  The left blocks contribute `|L|`
left-to-right maxima and `n` contributes one more; no entry after `n` does.
Equations (12), (17), and (18) give

```text
|L|+1=kappa(Z).                                    (20)
```

The construction is invertible.  Given a permutation word of `[n]`, split it
at `n`; cut each side at its own left-to-right maxima; merge the resulting
blocks by increasing first entry to recover the parent word and the subset
`L`; then invert (18), (17), and the parent bijection.  This proves (16), not
only the equality of cardinalities.

## 5. Relation to the former obstruction and literature check

The earlier attack tried to prove full coordinatewise-join closure of every
fiber and was left with one two-descent configuration.  The parent/last-column
induction shows that full join closure is unnecessary: a maximum fiber
representative follows directly from the visible-`n` witness rule (6).
The status of full join closure remains open.

A search of the repository reference catalog for the factorial/minimum-middle
and Stirling/pretorsion combinations returned no match.  A targeted web/arXiv
discovery search likewise found only the general pretorsion papers, not this
linear-`A` enumeration.  This supports novelty within the present literature
screen but is not an exhaustive novelty certification.

## Canonical implications

- Upgrade `enumeration:14` from open to `proved/agent`, conditional on
  `pretorsion-partner:1,30` for the representation-theoretic interpretation.
- Add the exact Stirling refinement and explicit permutation bijection to the
  type-`A` theory map.
- Remove MIN from current opportunities.  Preserve full join closure as an
  optional structural question, not as a dependency of the factorial theorem.
