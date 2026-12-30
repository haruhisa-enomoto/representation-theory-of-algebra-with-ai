# Height of a unit-square kernel image

Constructing author: `/root/fresh_candidates`, 2026-09-27.
Status: proved/agent as a conditional combinatorial lemma from the supplied
frontier rule and the separately constructed adjacent-empty-column
obstruction. Neither dependency is independently audited here. This note
is an ingredient toward DFI, not a claim that the whole conjecture is proved.

## Supplied framework

Let S be a subset of `Z²` invariant under translation by `(2,2)`. Selected
means membership in S. Vertices are the translation orbits. All frontiers
under discussion are closed: their first point is on the vertical axis and
their last point is on the horizontal axis.

For an unselected source v, its frontier consists of the coordinatewise
minimal elements of `(S−v)∩N²`, ordered

```
(a_1,b_1),...,(a_q,b_q),
a_1<...<a_q, b_1>...>b_q.
```

Every adjacent join `(a_(i+1),b_i)` contributes a kernel at its translated
orbit. Selected kernels are terminal projective contributions; unselected
ones are the outgoing edges of the directed kernel graph K. Height is
`1+max` of successor heights, with maximum of the empty set zero. A
reachable directed cycle gives infinite height.

The two vertices of a column can be written, for any integer j, as

```
R_j=(0,j),        S_j=(-1,j−1).
```

These two vertices are exchanged by τ, represented by translation `(1,1)`,
and their common strip
column coordinate is `x−y=−j`. Call a column empty if both these vertices
are unselected. The separately constructed obstruction supplied by
`/root/homological_candidates` says that in the globally acyclic situation
there are no two adjacent empty columns. The proof below takes this
consequence as an input, rather than verifying its proof.

## Lemma

Suppose K is acyclic, has no adjacent empty columns, and v is an unselected
unit-square image. After translating v to the origin, this means

```
(-1,0) and (0,-1) are selected;
(0,0) and (-1,-1) are unselected.
```

Then v has height at most two.

### A local square observation

The selected negative-axis neighbors imply that `(1,2)` and `(2,1)` are
selected, by translating each by `(2,2)`. If neither positive-axis neighbor
`(1,0),(0,1)` is selected, the frontier has consecutive points whose join
is `(2,2)`. Indeed the last frontier point with first coordinate less than
two has second coordinate two, and the next frontier point has first
coordinate two and second coordinate less than two. The forced selected
points `(1,2),(2,1)` guarantee these equalities. This join is v's own orbit,
so it is a self-cycle.

If both positive-axis neighbors are selected, v's frontier is
`(0,1),(1,0)` and its kernel is `(1,1)`. This kernel is unselected, since
`(1,1)` is equivalent to the unselected point `(-1,-1)`. Its two
positive-axis neighbors `(1,2),(2,1)` are selected, so its own frontier
again consists of its two unit-axis neighbors. Its kernel is `(2,2)`, the
orbit of v. Thus there is a two-cycle.

Consequently, in the acyclic case exactly one positive-axis neighbor of a
unit-square image is selected. Interchanging the two coordinates preserves
periodicity, the frontier rule and adjacency of empty columns. We may
therefore assume `(1,0)` is selected and `(0,1)` is unselected.

### The first kernel

Let b be the least positive integer with `(0,b)` selected; it exists by
closedness. We have `b>=2`. The whole frontier of v is now

```
(0,b), (1,0),
```

so its sole kernel orbit is `w=(1,b)`, equivalently `S_(b−1)`. If w is
selected, v has height one and the result follows. Suppose w is unselected,
and put `k=b−1`. Since `S_1=(-1,0)` is selected, this implies `k>=2`.

The following data have now been established:

```
R_0,...,R_k are unselected;
R_(k+1) is selected;
S_0 and S_k are unselected;
S_1 is selected;
R_(-1) and S_(-1) are selected.
```

Here `S_0` is unselected because it is equivalent to `(-1,-1)`,
`R_(-1)=(0,-1)` is a prescribed selected neighbor, and `S_(-1)` is
equivalent to the selected point `(1,0)`.

The columns `k−1,k` cannot both be empty. Since their R-coordinates are
unselected and `S_k` is unselected, `S_(k−1)` must be selected. Therefore w
is itself a unit-square image. At the representative `w=S_k=(-1,k−1)`,
its negative west neighbor is equivalent to `R_(k+1)`, its negative south
neighbor is `S_(k−1)`, and its southwest corner is equivalent to `R_k`.
The first two are selected and the last is unselected.

The positive east neighbor of this representative is `R_(k−1)`, which is
unselected. The local square observation, applied to w, consequently
forces its positive north neighbor `S_(k+1)` to be selected. Thus w's
frontier has the form

```
(0,1), (a,0),
```

where a is its first selected positive horizontal coordinate.

### The second kernel

Along the horizontal axis from the representative `S_k=(-1,k−1)`, a point
at distance a is equivalent to

```
S_(k−a) if a is even,
R_(k−a) if a is odd.
```

All R-coordinates with indices from zero through k are unselected. Both
coordinates of column −1 are selected. Hence `a<=k+1`, and there are only
two possibilities:

1. a is even and `j=k−a>=0`, with `S_j` selected. It is the nearest selected
   S-coordinate of the same index parity below k.
2. The first selected point is the boundary point `a=k+1`.

In the first case the sole kernel of w, at relative position `(a,1)`, is
`S_(j+1)`. This vertex must be selected. Otherwise, if `a=2`, the two
columns `k−1,k` would both be empty. If `a>=4`, the column `j+1` would be
empty, so absence of adjacent empty columns forces `S_(j+2)` to be
selected. But `j+2<k` has the same parity as k, and would have been reached
at horizontal distance `a−2`, contradicting the minimality of a.

In the boundary case, a cannot be even: then k is odd and at least three,
and the known selected `S_1` is reached at the smaller even distance
`k−1`. Thus a is odd. The kernel at `(a,1)` is then `R_0=v`, giving the
two-cycle `v -> w -> v`. This is excluded by acyclicity.

Every possible kernel of the unselected w is therefore selected. Thus w
has height one, and v has height two. Together with the case where w was
already selected, this proves the lemma.

## Reduction of a width-one image under the same global hypotheses

Suppose instead that v has an empty southwest image rectangle of width
one and some positive height B: `(-1,0),(0,−B)` are selected, and no
selected point lies in `[-1,0)×[−B,0)`. The height B may be replaced by the
least positive j with `(0,−j)` selected; the empty-rectangle condition is
preserved.

For every `j=0,...,B−1`, the points `(0,−j)` are unselected by this
minimality and v's unselectedness. The points `(-1,−j−1)` are unselected
by the empty rectangle. These are precisely the two orbit types in the
same column `x−y=j`. Hence there are B consecutive empty columns. Under
the no-adjacent-empty-columns hypothesis we must have B=1. The width-one
image is then a unit-square image and the lemma applies.

The coordinate-transposed argument applies to a height-one image rectangle.
Thus, under the supplied global acyclicity obstruction, every width-one or
height-one kernel image has height at most two.

## Provenance and limits

The adjacent-empty-column obstruction and the frontier kernel rule belong
to `/root/homological_candidates`; they are supplied inputs, not audited
claims in this note. The square analysis and the endpoint argument above
are the new construction of `/root/fresh_candidates`.

The stronger local statement with only finiteness of the particular
vertex's height, allowing unrelated cycles elsewhere, is not proved here.
The proof uses the global no-adjacent-empty-column consequence. This is
appropriate for the finite-global-dimension route currently under study.
No full DFI conclusion or owner verification is asserted.

## Author extension: frontiers with a missing axis

The closed-frontier assumption can be dropped if the supplied frontier
kernel rule is available for arbitrary finite frontiers, with a singleton
frontier having empty kernel and height one. It also suffices to exclude
adjacent empty columns only inside the convex hull of selected columns.

The local square observation is unchanged: its forced selected points
`(1,2),(2,1)` produce the same central join when both positive unit-axis
neighbors are unselected, regardless of whether either frontier endpoint
lies on an axis. If both neighbors are selected, the same two-cycle occurs.
Thus acyclicity again leaves exactly one selected neighbor, say `(1,0)`.

If no selected point exists on the positive vertical axis, the entire
frontier is the singleton `(1,0)`: every selected quadrant point has first
coordinate at least one and is dominated by it. The kernel is empty and
the desired bound holds immediately. If a selected vertical-axis point
exists, let b be the least one. The preceding proof then applies unchanged.
In particular, the later intercept a at w is automatically finite: the
proof has already identified both vertices of column −1 as selected, and
its horizontal axis reaches that column at distance `k+1`.

Every use of the no-adjacent-empty-columns condition in the argument is
between columns −1 and b, both containing selected vertices. It therefore
lies within the convex hull of selected columns. The analogous reduction
of a width-one image uses empty columns between its two selected corner
columns and likewise needs no condition beyond that hull.

Accordingly the same height-at-most-two conclusion applies to unit-square
images, and to reduced width-one/height-one images, in arbitrary
bi-infinite periodic patterns whose kernel graph is acyclic and has no
adjacent empty columns inside the selected-column convex hull. Empty tails
outside that hull are allowed. This extension is a direct author deduction;
it is not an independent review of any other frontier theorem.
