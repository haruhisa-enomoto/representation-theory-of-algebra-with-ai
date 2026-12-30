Date: 2026-07-12 08:16 JST
Agent: codex
Type: proof

# The two-axis crossing identity

This note proves the local weighted identity that replaces the one-axis
branch identity at the simplest genuine gentle crossing.  It also gives a
complete OP proof, as a laboratory rather than a campaign resolution, for
the two-parameter family with two incoming leaves and two directed outgoing
arms.  The reusable result is the two-axis identity in Theorem 1.

Throughout, modules are right modules and

`[a] = 1 + q + ... + q^(a-1)`,  `[a]! = product_{i=1}^a [i]`.

All closure statements below use quotients or submodules of **direct sums**.
The proof handles the resulting binary peak/costem rules explicitly.

## 1. The local identity

Fix `m,n >= 1`, put

`G = [0..m] x [0..n]`,  `t = [2] = 1+q`,

and let `C` range over subsets of `G` closed under coordinatewise joins.
Write `P_1(C),P_2(C)` for its coordinate projections and set

```
omega(C) = q^|C|
           product_{i in P_1(C), i>=1} q^i/[i+1]
           product_{j in P_2(C), j>=1} q^j/[j+1].
```

Let

```
a(C) = #{i : (i,0) in C},
b(C) = #{j : (0,j) in C},
delta(C) = 1 if (0,0) in C, and 0 otherwise.
```

### Theorem 1 (two-axis crossing identity)

One has

```
E_{m,n}
 = sum_C omega(C) (t^(a(C)+b(C))
                    + delta(C) q^3 t^(a(C)+b(C)-2))

 = Gauss(m+n+2,m+1) / [2]^2
   * ( [m+3][n+3]
       - q^4 [m+1][n+1]
       + q^3 [m+2][n+2] ).                         (1)
```

The first summand records independent modules on the two incoming arms.
The second is exactly the coupled contraction term: the incoming-turn string
may be selected only when both length-one incoming modules are selected.

### 1.1 Removing the origin

For an origin-avoiding join-closed set define

```
h(C) = #{i>=1 : (i,0) in C},
v(C) = #{j>=1 : (0,j) in C},
W(C) = omega(C) t^(h(C)+v(C)),
Z_{m,n} = sum_{C join-closed, (0,0) notin C} W(C).
```

Adding or removing `(0,0)` preserves join-closure.  It changes `omega` by a
factor `q` and does not change either positive-coordinate projection.  If the
origin is present, the factor in (1) is

`t^(h+v) (t^2+q^3)`.

Consequently

```
E_{m,n} = H Z_{m,n},
H = 1 + q(t^2+q^3) = [3][4]/[2].                  (2)
```

Thus it remains to evaluate the punctured rectangle.

### 1.2 Two constancy lemmas

For `U subseteq [0..m]` put

```
f_m(U) = q^(1+|U intersect [1..m]|)
         product_{i in [1..m] minus U} [i+2]/[i+1].
```

We use the following ordinary exchange sum.  Membership of `0` in `U` is
irrelevant, so it may be omitted.

```
T_m(U) = sum_{a=0}^m q^(1+|U intersect (a,m]|) chi(a)
         product_{i in (a,m] minus U} [i+2]/[i+1],

chi(a) = 1                         if a=0 or a in U,
         q^a/[a+1]                 otherwise.
```

Then

`T_m(U) = q[m+1]` for every `U`.                         (3)

For completeness, this follows by induction on `(m,|U|)`.  If `U` is empty,
the products telescope after using

`q^a/([a+1][a+2]) = q^(-1)(1/[a+1]-1/[a+2])`.

If `j=max U`, split the sum at `j`; the upper part is
`[m+2]/[j+2]-1`, while the lower part is

`q [m+2]/[j+2] (q[j]+1)`.

Their sum is `[m+2]-1=q[m+1]`, using
`q^2[j]+q+1=[j+2]`.  This is an independent check of the ordinary
`T`-constancy argument used in the in-degree-one theorem.

The shifted exchange sum is

```
T^+_m(U) = sum_{a=0}^m t^(1 if a=0 else 0)
           q^(1+|U intersect (a,m]|) chi^+(a)
           product_{i in (a,m] minus U} [i+3]/[i+2],

chi^+(a) = 1                         if a=0 or a in U,
           q^(a+1)/[a+2]             otherwise.
```

It satisfies

`T^+_m(U) = q[m+2]` for every `U`.                       (4)

Indeed, apply (3) on `[0..m+1]` to

`U^+ = {1} union {u+1 : u in U}`.

The terms indexed by `0` and `1` in that sum have ratio `q`; together they
are `t` times the `a=0` term above.  The remaining term indexed by `a+1`
is exactly the displayed `a`-term of `T^+_m(U)`.

### 1.3 Coupled deletion recurrence

Define the auxiliary partition function

`K_{m,n} = sum_C W(C) f_m(P_1(C))`,

again over origin-avoiding join-closed subsets of the rectangle.

Peel the top column `j=n`, with `n>=1`.  Given the old set `C'`, write
`U=P_1(C')`.  A nonempty new column has a minimum row `a`.  Join-closure
forces every old active row above `a`; each row above `a` not in `U` is an
independent optional new row.  After clearing the new projection denominator
`[n+1]`, its total multiplier is `q^n T_m(U)`, except that `a=0` carries the
extra boundary weight `t`.  Since `t-1=q`, (3) gives

`q[m+1] + q f_m(U)`

for this exchange sum.  The empty-column term contributes `[n+1]`.  Hence

```
[n+1] Z_{m,n}
 = [m+n+2] Z_{m,n-1} + q^(n+1) K_{m,n-1}.         (5)
```

For `K`, adding a new positive row `i` changes `f_m` by

`q[i+1]/[i+2]`.

Thus an optional row contributes

`1 + (q^(i+1)/[i+1]) (q[i+1]/[i+2]) = [i+3]/[i+2]`,

and a new minimum row changes `chi` to `chi^+`.  The nonempty-column
exchange sum is therefore (4).  This yields the second recurrence

```
[n+1] K_{m,n} = [m+n+3] K_{m,n-1}.                (6)
```

This is the promised coupled-minor rule: the unmarked evaluation does not
close under deletion by itself, but it closes after adjoining the single
projection statistic `K`.  No individual deletion or contraction fiber is
being equated.

### 1.4 Initial values and solution

When `n=0`, the origin is forbidden and every subset of
`{(1,0),...,(m,0)}` is join-closed.  A selected point `i` has weight
`t q^(i+1)/[i+1]`.  Therefore

```
Z_{m,0}
 = product_{i=1}^m (1 + t q^(i+1)/[i+1])
 = product_{i=1}^m [i+3]/[i+1]
 = [m+2][m+3]/([2][3]).                           (7)
```

Similarly, after including `f_m`, an inactive point contributes
`[i+2]/[i+1]` and an active point contributes
`t q^(i+2)/[i+1]`; their sum is `[i+4]/[i+1]`.  Hence

```
K_{m,0}
 = q [m+2][m+3][m+4]/([2][3][4]).                (8)
```

Put `G_{m,n}=Gauss(m+n+2,m+1)`.  Solving (6) from (8) gives

```
K_{m,n}
 = q [m+4][m+n+3]/([2][3][4]) G_{m,n}.            (9)
```

The Gaussian recurrence is

`[n+1]G_{m,n}=[m+n+2]G_{m,n-1}`.

Divide (5) by it and use (9).  At the `n`-th step the normalized increment is

`q^(n+2)[m+4]/([2][3][4])`.

Together with (7), this gives

```
Z_{m,n}
 = G_{m,n}/([2][3][4])
   * ( [4][m+3] + q^3[n][m+4] ).                  (10)
```

Multiplying by `H=[3][4]/[2]` from (2) yields

```
E_{m,n}
 = G_{m,n}/[2]^2
   * ( [4][m+3] + q^3[n][m+4] ).                  (11)
```

Finally, the expression in parentheses is the symmetric bracket in (1):

```
[4][m+3] + q^3[n][m+4]
 = [m+3][n+3]
   - q^4[m+1][n+1]
   + q^3[m+2][n+2].                               (12)
```

For an explicit algebraic check, expand

`[n+1]=1+q[n]`, `[n+2]=[2]+q^2[n]`,
`[n+3]=[3]+q^3[n]`.

The terms multiplied by `[n]` become

`q^3[n]([m+3]+q^(m+3))=q^3[n][m+4]`,

and the remaining terms become `[4][m+3]` by

`[2][m+2]-q[m+1]=[m+3]`.  This proves (12) and Theorem 1.

## 2. The isolated linear-arm crossing family

Let `k` be algebraically closed.  For `m,n>=1`, let `A_{m,n}` be the
gentle algebra on

```
x --a--> v --c_1--> c_1 --c_2--> ... --c_m--> c_m,
y --b--> v --d_1--> d_1 --d_2--> ... --d_n--> d_n,
```

with relations

`a d_1 = 0`,  `b c_1 = 0`,

and no others.  Thus `a c_1` and `b d_1` are the two live crossing flows.
The underlying quiver is a tree, so there are no bands; `A_{m,n}` is a
representation-finite gentle algebra.  This is a crossing laboratory, not a
named class proposed as the campaign endpoint.

### Theorem 2 (OP for the laboratory family)

For every `m,n>=1`,

```
R_Q(A_{m,n};q) = R_S(A_{m,n};q)

 = [m+n+2]!
   * ( [m+3][n+3]
       - q^4[m+1][n+1]
       + q^3[m+2][n+2] ).                         (13)
```

Equivalently, if the two outgoing arms have `r+1,s+1` arrows, this is

```
[r+s+4]!
* ( [r+4][s+4] - q^4[r+2][s+2] + q^3[r+3][s+3] ).
```

### 2.1 Quotient side

There is one indecomposable with nonsimple top: the incoming-turn string `X`
supported on `x -> v <- y`.

All other indecomposables are wedges with simple top.  They split by their
top as follows.

- At `v`, the wedges form the rectangle `[0..m] x [0..n]`; quotient closure
  is an order ideal and has profile `Gauss(m+n+2,m+1)`.
- Strictly down the two outgoing arms, the one-arm grids contribute
  `[m+1]!` and `[n+1]!`.
- At `x` there is a quotient chain of `m+2` modules
  (`S_x,a,a c_1,...,a c_1...c_m`); its ideal cutoffs have profile `[m+3]`.
  The analogous `y`-chain has profile `[n+3]`.

The first two bullets multiply to `[m+n+2]!`.

For a simple-top target, a direct sum generates it only if one component is
already surjective: some component must hit its one-dimensional top, and
Nakayama then makes that component surjective.  Thus no unrecorded
direct-sum rule occurs among the wedges.

The two peaks of `X` are hit precisely by the length-one modules `a` and `b`
(or by longer modules whose quotient closure already contains them).  Hence
the sole nonunary peak rule is

`{a,b} -> X`.

If `X` is absent, the two chain cutoffs may not both have size at least two.
Their contribution is

`[m+3][n+3] - q^4[m+1][n+1]`.

If `X` is present, its indecomposable quotients `S_x,S_y` force each cutoff
to have size at least one, giving

`q (q[m+2])(q[n+2]) = q^3[m+2][n+2]`.

This proves the right side of (13) for `R_Q`, with direct sums included.

### 2.2 Submodule side

For the wedge modules, the exact submodule model is:

1. the selected points in each wedge grid are join-closed;
2. every selected point forces the proper arm tails.

Indeed, the coordinatewise join wedge embeds in the sum of the two wedge
modules.  Conversely an indecomposable wedge has socle dimension at most two;
from an embedding into a direct sum, one may retain at most two components
whose joint kernel misses the socle.  The string graph-map endpoint rule then
produces one selected costem for each socle arm, and their coordinatewise join
is the target.  This proves that the two conditions capture submodules of
direct sums, not only individual submodules.

The module `X` has indecomposable proper submodules `a,b,S_v`.  No sum of
wedge modules forces `X`: every map from `X` to a wedge kills its central
socle, so the joint kernel of any such family still contains that socle.  In
the reverse direction, a map from a wedge `W` to `X` can be nonzero on
`soc(W)` only for `W` equal to one of `a,b,S_v`, precisely the submodules
already listed.  Thus `X` creates no additional mixed costem rule and is an
optional element exactly when `a,b,S_v` are present.

The simples `S_x,S_y` are independent on the submodule side and contribute
`t^2`.  Once the central grid `C` is fixed, each selected point `(i,0)`
allows the corresponding non-simple module on the `x`-chain to be chosen or
not, producing `t^a`; the `y`-chain produces `t^b`.  Choosing `X` requires
the two length-one modules and the origin and therefore contributes the
additional term `delta q^3 t^(a+b-2)`.  These are exactly the boundary
weights in Theorem 1.

It remains to sum the tails below the two outgoing arms.  The elementary
chain law says that forcing the set `T` of lengths on a directed arm changes
its free value by

`product_{i in T} q^(i+1)/[i+2]`.

One proof is the induction

```
H_l(T) = q^(sum_{t in T}(t+1))
         product_{k in [0..l] minus T} [k+2];
```

adding a free length uses `[k+1]+q^(k+1)=[k+2]`.  Hence the two free arm
factors are `[m+1]![n+1]!`, and a positive central projection coordinate
`i` or `j` contributes precisely the cost `q^i/[i+1]` appearing in
`omega(C)`.

Theorem 1 now gives

```
R_S(A_{m,n};q)
 = t^2 [m+1]![n+1]! E_{m,n}

 = [m+n+2]!
   * ( [m+3][n+3]
       - q^4[m+1][n+1]
       + q^3[m+2][n+2] ),
```

which proves (13).

## 3. Audit and crossing correction

For `m=n=1`, Theorem 2 gives

`[4]! ([4]^2 - q^4[2]^2 + q^3[3]^2)`.

Its coefficient vector is

```
(1,5,14,30,51,71,83,82,69,49,29,14,5,1),
```

exactly the recorded non-palindromic crossing profile.  This checks the
grading shift, the right-module orientation, and the coupled
deletion/contraction term at the first-contact specimen.

The naive four-line nerve scalar for this family is

`N_{m,n} = [m+n+2]! [4][m+3][n+3]/[3]`.

Using (13), the exact correction is the especially simple local rule

```
R_Q(A_{m,n};q) - N_{m,n}
 = - q^6 [m][n] [m+n+2]! / [3].                  (14)
```

For `m=n=1`, this is

`-q^6 [2]^2(1+q^2)`.

Thus crossing does not invalidate the maximal-line inverse-limit model; it
invalidates scalar inclusion-exclusion of the line profiles.  The correction
is produced by the single extra state `K` in (5)--(6).  This is precisely the
kind of coupled minor state that individual contraction fibers fail to see.

The proof was also checked algebraically at `(m,n)=(1,1),(2,1),(3,1),(2,2)`
against the exact Horn profiles already available during the campaign, but
no computation is load-bearing.

## 4. Scope and next use

Theorem 2 is a proper, shape-defined gentle subfamily, so it is not campaign
completion.  Theorem 1 is the substantive transferable result: it supplies a
closed two-state tensor for a genuine degree-two gentle crossing.  The next
proof obligation is to show that a general representation-finite gentle cut
reduces to compositions of the one-axis Gaussian state and this two-axis
state, with enough decoration to distinguish adjacent from separated
crossings.  Formula (14) is a regression test for any such composition.

The two-state recurrence is **not** universal under replacement of an arm by
an arbitrary precomputed boundary tensor.  Its closure uses the exact
one-axis response `product q^i/[i+1]`: those ratios are what turn the two
column exchange sums into the constant functions `q[m+1]` and `q[m+2]`.
It is therefore stable under attaching any subtree already proved to have
that same universal multiplicative boundary response (linear arms are the
case used here), but a general boundary tensor must be retained as part of
the state and can enlarge `(Z,K)`.  Treating an arbitrary attachment as a
scalar universal cost would be an unjustified global-composition step.

## Proposed ledger changes

- Add a `proved/agent` row for the two-axis crossing identity (Theorem 1),
  emphasizing the closed two-state recurrence `(Z,K)` and its direct-sum
  Horn interpretation.
- Add the isolated linear-arm crossing OP formula (Theorem 2) as a laboratory
  consequence, explicitly not campaign completion.
- Add the exact nerve correction (14) to the crossing boundary data.
