Date: 2026-12-31T18:11:14+09:00
Agent: /root/coxeter

# Coxeter support, prime cuts and the converse in order dimension two

Status: proved/agent. Constructing agent `/root/coxeter`, no independent audit
or owner check.

## Result

Let `P` be a nonempty finite bounded poset. For each `x`, write `u_x` and
`v_x` for the indicators of its principal up-set and down-set. They are the
dimension vectors of the right projective and injective for the incidence
algebra over any field. The zeta matrix is `Z[x,t]=1[x≤t]`. Thus
`B=Z Z^{-T}=-C` expresses the up-set basis in the down-set basis.

Suppose that the rows of `C` have distinct leftmost nonzero columns in one
linear extension. Denote the resulting bijection from rows to columns by
`p`, and its inverse by `q`. Then

1. For each matched pair `(x,y)`, the nonzero coefficients of `u_x` in
   the down-set basis occur only at `t≥y` with `q(t)≤x`. Dually, the
   nonzero coefficients of `v_y` in the up-set basis occur only at
   `a≤x` with `p(a)≥y`. Thus the same pivots work in every linear
   extension and the opposite poset has inverse pivots.
2. Every maximal element `m` outside some principal up-set has
   `P ∖ ↓m = ↑q(m)`. In particular the incidence algebra is
   2-Gorenstein, and the MacNeille completion of `P` is distributive.
3. If `P` embeds as an ordered set in a product of two chains, then the
   incidence algebra is Auslander regular. The class includes every poset
   of order dimension at most two. This proves the converse in
   Klász–Marczinzik–Thomas, arXiv:2501.09447v2, TeX lines 954–956, in
   that full class. The forward direction holds in arbitrary order
   dimension by Klász–Kleinau–Marczinzik, arXiv:2604.02146v1, TeX lines
   1319–1369.

No restriction on the field or the number of vertices is needed. The
converse in higher order dimension is left open by this argument.

## A projection argument for the two support conditions

Work over the rationals. Fix a column `y`, take all the columns `T`
strictly later in the chosen
order, and set `X=q(T)`. Triangularity and nonsingularity give

```text
W = span{u_a : a∈X} = span{v_t : t∈T}.
```

Evaluation on `X` is invertible on `W`, by the zeta matrix of the induced
poset on `X`. For any `z`, write evaluation at `z` on `W` as a
combination `∑_{a∈X} λ_a ev_a`. Evaluating the identity at the up-set
vectors gives

```text
∑_{a∈X, a≥b} λ_a = 1[b≤z]    (b∈X).
```

Descending induction gives `λ_a=0` unless `a≤z`. Evaluation at `v_t`
now says that `u_z−∑λ_a u_a` vanishes on `T`. For `z=x=q(y)` this
vector lies in `W + span{v_y}` and has nonzero `v_y` coefficient. Since
`v_y` vanishes on `T` and evaluation on `T` is invertible on `W`, this
gives the exact relation

```text
u_x − ∑_{a∈X, a≤x} λ_a u_a = B[x,y] v_y.
```

In particular `B^{-1}[y,a]≠0` forces `a≤x`. Regard `B^{-1}`, in matched
coordinates, as a matrix on the row poset with entries
`B^{-1}[p(x),a]`. A triangular matrix supported on pairs `a≤x` has
inverse with the same support, by elimination. Hence `B[x,t]≠0` forces
`q(t)≤x`.

For the opposite poset the two bases are interchanged, so its matrix is
`B^{-1}` after reordering. The support just proved gives distinct leftmost
entries at `q(y)` in every linear extension of the opposite order. Applying
the same argument there proves `t≥y` in the first assertion, and
`p(a)≥y` in its dual. This proves both support conditions.

## Prime cuts

Let `D_x=P ∖ ↑x`, and put `M=⋃_x Max D_x`. Each `m∈M` is a proper
vertex. Choose `x` exhibiting it and choose `j≤x` minimal outside
`↓m`. All strict upper bounds of `m` contain `x` and hence contain
`j`, so `m` is also maximal in `D_j`. The coefficient of `v_m` in
`u_j=v_1−1_{D_j}` is `−1`, and the coefficient of `u_j` in
`v_m=u_0−1_{P ∖ ↓m}` is `−1`. Indeed the expansion of a down-set
indicator uses only its elements with coefficient one at each maximal
element, and dually for up-sets. Triangularity in opposite directions for
a matrix and its inverse in the matched coordinates forces `p(j)=m`.

By the support assertion, the expansion of `v_m` uses only `u_a` with
`a≤j`. The only such element outside `↓m` is `j`. Therefore

```text
v_m = u_0 − u_j,       P ∖ ↓m = ↑j.
```

Write `j_m=q(m)`. The first injective term of every projective is the
projective `I(1)=P(0)` in degree zero. In degree one the summands have
labels in `M`, since the quotient by `P(x)` is the thin module on `D_x`.
Each `I(m)` for `m∈M` has projective dimension one by the exact sequence

```text
0 → P(j_m) → P(0) → I(m) → 0.
```

This proves the 2-Gorenstein assertion in the convention that the
Auslander inequalities are imposed in degrees zero and one.

Map each vertex to an ideal in `M` with the induced order by

```text
A_x = {m∈M : x≰m} = {m∈M : j_m≤x}.
```

The map preserves and reflects order. If `x≰z`, some maximal element of
`D_x` lies above `z` and distinguishes the two ideals. Moreover
`A_{j_m}=↓_M m` and `A_m=M ∖ ↑_M m`. Thus every ideal of `M` is both a
union and an intersection of ideals in the image. This identifies the
lattice of ideals with the MacNeille completion. Explicitly, the ideal
`A` gives the cut of all `z` with `A_z⊆A`, since the common upper bounds
of this set have intersection `A`. The two density statements show that
every cut is obtained once.

## Two chain coordinates and the coresolution

Assume now that `P` order-embeds in a product of two finite chains. For
each `m∈M`, choose one coordinate in which `j_m` is strictly higher
than `m`. Incomparable `m,n` cannot have the same chosen coordinate,
because `j_m≤n` and `j_n≤m`. Thus `M` is the disjoint union of two
chains, either of which may be empty. Use **new** coordinates for `x`,
the two cardinalities of the initial segments of these chains in
`A_x`. This is still an order embedding. Write `x=(i,j)` in these
integer coordinates. For an integer pair `b`, let

```text
Q(b) = {z∈P : z≤b coordinatewise},      W(b) = Max Q(b).
```

The pair `b` need not represent a vertex. Write `b≪c` for strict
inequalities in **both** coordinates and `e=(1,1)`.

For `x≠0`, the maxima of `D_x` are exactly the maximal elements of the
ideal `A_x` in `M`. Thus there are one or two. In the two-element
case, `D_x` is the union of the two principal ideals with coordinate
conditions `z_1<i` and `z_2<j`. Indeed, for example, the condition
`z_1<i` says that the `i`th element of the first chain does not belong
to `A_z`. Their intersection is `Q(x−e)`.

For any down-set with maxima `a,b` the injective envelope of the thin
module on it is `I(a)⊕I(b)`, with quotient the thin module on the
intersection `↓a∩↓b`. The diagonal inclusion and difference map give
this assertion vertex by vertex, and the inclusion contains the entire
socle. A one-maximum down-set already gives an injective. Consequently,
after the degree-one pair, the successive sets of labels in the minimal
coresolution are obtained by starting at `b_0=x−e` and taking `W(b_h)`.
Whenever this set has two members, write them as

```text
L_h=(l,v),       R_h=(u,r),        l<u,  r<v.
```

The next bound is `b_{h+1}=(l,r)`, their coordinatewise minimum.
Each intersection contains the bottom vertex, and the new labels lie
strictly below each of the preceding labels. At the first layer of
three or more maxima this description stops, but those maxima still
give exactly the injective envelope at that layer. They occur in no
other degree. Indeed all later labels lie strictly below some label of
this layer, by minimality and the fact that the quotient of the
injective envelope vanishes at its maximal vertices. Hence each has
nonzero coefficient in the Coxeter row.

## Excluding three or more maxima

Suppose there is a first such layer for some row, and choose `x`
minimal in the poset among the rows where this happens. Write
`b_0,…,b_d` for its bounds up to that first layer. Order the antichain
`W(b_d)` by first coordinate and choose an interior member `w`. There
are members `w^-` to its left and `w^+` to its right, with respectively
larger and smaller second coordinate than `w`.

Set `x'=q(w)`. By the two support conditions, `x'≤x`, and `p(x)` lies
below every member of `W(b_d)`. Thus `p(x)≠w`, so `x'<x`. By the
choice of `x`, the row for `x'` has no layer with more than two labels.
Its terminal label is `w`, since the unique terminal label of such a row
is below all preceding labels and therefore is the pivot. It cannot
terminate at degree zero, as `w` is not the top. Nor can it terminate in
degree one, since then `D_{x'}=↓w` and both `w^-,w^+` would lie above
`x'`, forcing `x'≤w`. Thus the second row has a sequence of bounds

```text
c_0=x'−e, …, c_f,         W(c_f)={w}.
```

Each earlier `W(c_k)` has two members strictly above `w` in the poset.
In particular `w≤c_k` for every `k`.

First we show that some consecutive pair satisfies

```text
c_k ≪ b_d ≪ c_{k−1}.                                      (1)
```

Indeed `c_f≪b_d`. If the first coordinate of `c_f` reached that of
`b_d`, it would include `w^+` in `Q(c_f)`, which has maximum `w`.
The second coordinate works identically with `w^-`. Take `k` least with
`c_k≪b_d`. We cannot have `k=0`, for then `x'≤b_d` while `w≪x'`,
contradicting maximality of `w`. If the second coordinate of `c_{k−1}`
were at most that of `b_d`, both members of `W(c_{k−1})` would have to
exceed `b_d` in the first coordinate, since they are strictly above
`w`. Their coordinatewise minimum `c_k` would then also exceed `b_d`
in this coordinate. Interchanging coordinates gives (1).

Now suppose `c_k≪b_i≪c_{k−1}` for some `i>0`. Neither `L_{i−1}` nor
`R_{i−1}` can lie in `Q(c_{k−1})`. Otherwise a member of
`W(c_{k−1})` would dominate it and so dominate `b_i`. This is
impossible since each member of that pair shares one coordinate with
their minimum `c_k≪b_i`. Writing
`L_{i−1}=(l,v), R_{i−1}=(u,r)`, we have `b_i=(l,r)`, so exclusion
of the two vertices gives

```text
b_i ≪ c_{k−1} ≪ (u,v) ≤ b_{i−1}.                          (2)
```

No vertex in `Q(b_{i−1})` can exceed `b_i` strictly in both coordinates,
since every vertex there lies below `L_{i−1}` or `R_{i−1}`. If
`k−1=0`, the vertex `x'=c_0+e` would violate this by (2). Thus
`k≥2`. Both members of `W(c_{k−2})` dominate their minimum
`c_{k−1}≫b_i`. Each must therefore be outside `Q(b_{i−1})`. Since
one shares the first coordinate of `c_{k−1}` and the other shares the
second, (2) forces `c_{k−2}` to exceed `b_{i−1}` in both coordinates.
We have proved

```text
c_{k−1} ≪ b_{i−1} ≪ c_{k−2}.
```

Iterating from (1) forces some `c_h≫b_0`, contradicting
`c_h≤c_0=x'−e≤x−e=b_0`. This excludes the proposed first layer.

Every row now has a unique terminal label equal to its pivot. Bijectivity
gives terminal coverage, and [Claim 1](../CLAIMS.md) proves Auslander
regularity, since incidence algebras of finite posets have finite global
dimension. Equivalently, the argument establishes the terminal condition
called property `⊛` in arXiv:2608.03856v2, TeX lines 558–577, under the
pivot hypothesis and the order-dimension bound.

## Source and status

The target remains the bounded-poset question in both v1 and v2 of
Klász–Marczinzik–Thomas. The change to a 2-Gorenstein assumption in
arXiv:2501.09447v2, lines 907–912, concerns a different question with
an admissible ordering. No answer to that question is inferred.
The v2 AR-bijection paper cited above assumes its terminal condition
for the converse. Neither that assumption nor the lattice restriction
is used in the projection and prime-cut arguments. The source paper's
forward-citation lookup on 2026-12-31 returned 14 distinct leads after
both providers completed. No claim of priority is made.
