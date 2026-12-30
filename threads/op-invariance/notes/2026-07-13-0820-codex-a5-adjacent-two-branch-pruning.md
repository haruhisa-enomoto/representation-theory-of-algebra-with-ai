Date: 2026-07-13 08:20 JST
Agent: codex
Type: proof

# The A5 wall inequalities collapse the adjacent two-branch frontier to one through rail and the three-rail core

## 0. Outcome

Consider the adjacent serial case in the reduced two-branch classification:
the two branching meshes end at `b,c` and

```text
tau(b)=a,                 tau(c)=b.                         (0.1)
```

Assume the finite marked translation quiver is acyclic, exact,
multiplicity-free, every nonprojective mesh is nonempty, and these are its
only two branching meshes.  Assume moreover the positive additive/wall
condition A5 used in the realizability battery: there is `f:Gamma_0 -> R_{>0}`
such that

```text
f(tau z)+f(z)=sum_(w->z) f(w)               (z nonprojective),
sum_(w->P) f(w)<f(P)                        (P projective),
sum_(I->w) f(w)<f(I)                        (I injective).   (0.2)
```

Let `h` be the number of matched sigma rails passing through both fans.  Let

```text
U=pred(b) cap I,          V=pred(c) cap P,
u=|U|,                   v=|V|.                            (0.3)
```

Thus `U` comprises all unmatched first-fan arms which end at the injective
wall, and `V` all unmatched second-fan arms which begin at the projective
wall.  They include PI arms; no PI hypothesis is imposed.

The main result is:

> **A5 adjacent-pruning theorem.**  If `h>=1`, then precisely the following
> values can survive A5:
>
> ```text
> h=3:       U=V=empty;
> h=1:       U,V arbitrary subject to the two meshes being branching.
> ```
>
> In particular `h=2` and every `h>=4` are impossible.  In the `h=1`
> case the branching hypothesis forces `U,V` both nonempty.

Consequences for the current Euler campaign are immediate.

1. The fourth-moment sector requires `h>=4`, so it is disjoint from the
   AR-realizable A5 locus.  The sixteen-vertex fourth-moment certificate of
   `2026-07-13-0752-codex-two-branch-flux-propagation-and-fourth-moment.md`
   fails A5 for a theorem-level reason, not merely because a random witness
   search found no additive vector.
2. At `h=3` there are no unmatched arms at all.  In the minimally
   wall-completed HS family, the surviving decorations are exactly the
   orientations of the hereditary `D_4` packet, already proved by the
   alternating-fan theorem and by the adjacent two-fan theorem.
3. Every unmatched injective-only/projective-only boundary arm left outside
   the adjacent two-fan theorem is concentrated at `h=1`.  This is now the
   exact algebraic two-branch residue; no order-four transfer is needed for
   it.

The theorem is an abstract A5 marked-TQ statement.  It applies in particular
to an actual representation-finite AR quiver in the present acyclic
multiplicity-free exactly-two-branch scope, because the ordinary dimension
function supplies `(0.2)`.  It does not assert that A5 is a complete AR
realizability criterion.

## 1. The matched rails and the branch equality

Put

```text
X=pred(b)-I,             Y=pred(c)-P.                      (1.1)
```

Exact translation incidence gives a bijection

```text
Y -> X,                  y |-> tau(y).                    (1.2)
```

Indeed, if `y in Y`, then `y` is nonprojective.  The fan arrow `y->c`
translates first to `b->y`, and the latter translates to
`tau(y)->b`; moreover `tau(y)` is noninjective.  Conversely, for
`x in X`, put `y=tau^(-1)x`.  Translating `x->b` twice gives
`b->y->c`.  Thus, after labeling the paired vertices, every matched rail is

```text
a -> x_j -> b -> y_j -> c,                1<=j<=h,
tau(y_j)=x_j.                                             (1.3)
```

Acyclicity and loop-freeness make the displayed vertices distinct.  Since
`y_j` is nonprojective and is not one of the two branching endpoints, its
mesh is the singleton `{b}`.  Applying `(0.2)` gives

```text
f(x_j)+f(y_j)=f(b).                                      (1.4)
```

The predecessor sets split as

```text
pred(b)=X disjoint_union U,
pred(c)=Y disjoint_union V.                              (1.5)
```

The two branch-mesh equalities and `(1.4)` are therefore

```text
f(a)+f(b)=sum_X f+sum_U f,
f(b)+f(c)=sum_Y f+sum_V f,
sum_X f+sum_Y f=h f(b).                                  (1.6)
```

Eliminating the rail sums yields the exact balance

```text
(h-2)f(b)=f(a)+f(c)-sum_U f-sum_V f.                     (1.7)
```

This is the additive Euler balance of the adjacent core.  The unmatched
arms enter with a definite negative sign; treating them as harmless free
Boolean stubs would lose the realizability content.

## 2. The rail lower bound, including nonwall `a` and `c`

The load-bearing estimate is

```text
sum_X f>(h-1)f(a),             sum_Y f>(h-1)f(c).         (2.1)
```

The proof must not assume that `a` is projective or `c` injective.

Let `q` be the number of nonprojective vertices in `X`.  If `x in X` is
projective, the arrow `a->x` and the strict projective-wall inequality give

```text
f(x)>f(a).                                                (2.2)
```

If `x` is nonprojective, its mesh is not branching and contains `a`, hence
is exactly `{a}`.  Thus

```text
f(tau x)+f(x)=f(a),                                      (2.3)
```

and exact incidence gives `tau(x)->a`.

First suppose `a` is projective.  The wall inequality at `a` contains all
the distinct predecessors `tau(x)` for nonprojective `x in X`, so

```text
sum_(x in X-P) f(tau x)<f(a).
```

Using `(2.3)`,

```text
sum_(x in X-P) f(x)>(q-1)f(a).
```

Adding `(2.2)` over the other `h-q` rails proves the first inequality in
`(2.1)`.

Now suppose `a` is nonprojective.  Every `tau(x)` from `(2.3)` is a
predecessor of `a`.  If `q>=2`, the mesh ending at `a` would be a third
branching mesh.  Acyclicity excludes its coincidence with `b` or `c`, so
`q<=1`.  If `q=0`, all `h` terms satisfy `(2.2)`.  If `q=1`, the `h-1`
projective terms satisfy `(2.2)` and the remaining term is positive.  In
both cases

```text
sum_X f>(h-1)f(a).
```

The second inequality in `(2.1)` is the exact dual argument.  Explicitly,
an injective `y in Y` has `f(y)>f(c)` because `y->c`.  If `y` is
noninjective, put `s=tau^(-1)y`; its singleton mesh gives
`f(y)+f(s)=f(c)` and `c->s`.  If `c` is injective, sum the `s` terms in the
injective-wall inequality at `c`.  If `c` is noninjective, two such `s`
would become two predecessors of `tau^(-1)c`, a third branching mesh, so
there is at most one.  This proves all of `(2.1)` without a hidden wall
assumption.

Summing `(1.4)` and applying `(2.1)` gives

```text
h f(b)>(h-1)(f(a)+f(c)).                                 (2.4)
```

## 3. Unmatched arms and the numerical collapse

Every `e in U` is injective and has the arrow `e->b`.  Hence the injective
wall inequality gives

```text
f(e)>f(b).                                                (3.1)
```

Every `e in V` is projective.  Since `e->c` and `tau(c)=b`, exact incidence
also gives `b->e`, so the projective wall inequality again gives

```text
f(e)>f(b).                                                (3.2)
```

Consequently `(1.7)` implies

```text
f(a)+f(c)>(h-2+u+v)f(b).                                 (3.3)
```

Combining `(2.4)` and `(3.3)` yields the integer constraint

```text
h>(h-1)(h-2+u+v).                                        (3.4)
```

For `h>=4`, even `u=v=0` contradicts `(3.4)`, since
`(h-1)(h-2)>=h`.  For `h=3`, `(3.4)` reads

```text
3>2(1+u+v),
```

so `u=v=0`.

It remains to treat `h=2` carefully; `(3.4)` says only `u+v<2`.
Equation `(1.7)` now says

```text
sum_U f+sum_V f=f(a)+f(c).                               (3.5)
```

If `u=v=0`, positivity already contradicts `(3.5)`.  Thus there is exactly
one unmatched arm.

Suppose first `U={e}` and `V=empty`.  Then `(3.5)` gives

```text
f(e)=f(a)+f(c).
```

The first branch equality in `(1.6)` gives

```text
sum_X f=f(a)+f(b)-f(e)=f(b)-f(c).
```

The first rail inequality in `(2.1)` is `sum_X f>f(a)`, hence

```text
f(b)>f(a)+f(c)=f(e).
```

This contradicts `(3.1)`, which says `f(e)>f(b)`.  If instead
`V={e}` and `U=empty`, the second branch equality and the dual half of
`(2.1)` give

```text
sum_Y f=f(b)-f(a)>f(c),
```

again forcing `f(b)>f(e)` contrary to `(3.2)`.  Thus `h=2` is impossible.

Only `h=1` and the stated `h=3,U=V=empty` case remain, proving the theorem.

## 4. The precise one-through residue

When `h=1`, write the unique matched rail as

```text
a -> x -> b -> y -> c,
tau(b)=a,       tau(y)=x,       tau(c)=b.                 (4.1)
```

Because both meshes are branching, `U` and `V` are nonempty.  The remaining
arms are exactly

```text
a -> e -> b       (e in U subset I),
b -> g -> c       (g in V subset P).                      (4.2)
```

They split into four boundary types:

```text
U=(U cap P cap I) disjoint_union (U cap (I-P)),
V=(V cap P cap I) disjoint_union (V cap (P-I)).           (4.3)
```

The adjacent two-fan theorem `2026-07-13-0815` covers the minimally
wall-completed case in which the arms in `U,V` are PI, with arbitrary legal
wall flags on the matched rail.  Its `h=1` specialization contains Theorem
ST1.

The genuinely unproved adjacent algebraic boundary is therefore

```text
h=1 with an I-only arm in U or a P-only arm in V,          (4.4)
```

together with any ordinary singleton sigma tails needed to reach the old
walls.  A5 gives two useful status restrictions.  If `e in U-P`, its
singleton mesh gives `f(e)<f(a)`, while injectivity gives `f(e)>f(b)`;
hence `f(a)>f(b)`.  If `x` were projective, `a->x` would give
`f(x)>f(a)` while `(1.4)` gives `f(x)<f(b)`, a contradiction.  Therefore

```text
U-P nonempty  =>  x is nonprojective.                     (4.5)
```

Dually,

```text
V-I nonempty  =>  y is noninjective.                      (4.6)
```

These implications do not prove that the one-sided arms are absent.  In
particular the present theorem does **not** enlarge the PI-stub scope of ATF
by assertion.  It isolates `(4.4)` as the next exact transfer calculation.

If `h=0`, no nonlinear sigma rail joins the two fans; this is the Boolean
wall-supported/separated region rather than the adjacent flux problem, and
is not part of the theorem's `h>=1` statement.

## 5. HS diagnostics on the minimally wall-completed packets

The A5 theorem is independent of H-simple.  It is nevertheless useful to
compare it with the simple-column test of
`2026-07-13-0910-claude-tqop-hs-reduction.md`.

For the minimally wall-completed parallel packet `Delta_h(L,R)`, let `L`
mark rails whose inner arm is nonprojective with one projective predecessor,
and `R` rails whose outer arm is noninjective with one injective successor.
A direct mesh-column calculation gives:

```text
h=2:  H-simple+dual holds for every L,R, but full coverage fails;
h=3:  H-simple+dual  iff L union R=J,
      full Q/S coverage iff L cap R=empty;
h>=4: H-simple already fails on the Q side.                (5.1)
```

Here is the proof at the only surviving value `h=3`.  Over the projective
basis consisting of `a`, the predecessor roots `p_j` for `j in L`, and the
projective inner arms `x_j` for `j notin L`, the `delta_a` column occurs at

```text
a                 if |L|=0,
x_j               if L={j},
y_j               if J-L={j},
z                 if |L|=3.                              (5.2)
```

Every predecessor root `p_j` is already its own delta column.  For a
projective inner arm `x_j`, `j notin L`, its delta column occurs at its
immediate successor precisely when `j in R`; no other packet vertex has
that column.  Thus Q-H-simple is equivalent to `J-L subset R`.  The reverse
calculation is `J-R subset L`; both conditions are simply
`L union R=J`.

For full Q coverage, a selected successor on rail `j in L cap R` deletes its
matched outer arm and leaves coefficient one on the nonprojective `x_j`,
after which the `a` terms cancel.  Hence it is uncovered.  If
`L cap R=empty`, that coefficient instead lands on a projective `x_j`, and
the complete clauses show that every vertex reaches a wall.  The reverse
test is identical.  This proves the `h=3` line of `(5.1)`.  At `h=2`, the
full endpoint layers are `y_1+y_2,b,0`.  For `h>=4`, if some `x_j` is
projective its simple column cannot occur: every later column containing
its coordinate has a positive `a` coordinate, and its immediate-successor
coefficient is at least `h-2`.  If all `x_j` are nonprojective, the
`delta_a` column is absent; the endpoint's `a` coordinate is
`h^2-3h+1>1`.  This proves the other two lines.

Combining the `h=3` conditions in `(5.1)`, the full HS packets are exactly

```text
L disjoint_union R=J.                                    (5.3)
```

These are the eight orientations of the hereditary `D_4` packet.  Thus the
HS test and the A5 theorem agree at the only nonlinear three-rail locus.

There is an important locality warning.  The bare reciprocal packet
`Omega(C,L,R)` and the bare ST1 core `Xi_(c,d)` fail H-simple: in each, a
projective simple column lives beyond the truncated wall decoration.  This
does **not** exclude reciprocal or ST1 topology from an actual AR quiver;
adding the forced singleton boundary strings can supply the missing simple
columns.  H-simple must be tested on the complete marked TQ, not on a
contracted packet in isolation.  The A5 inequalities above are insensitive
to that truncation and are the reason the pruning theorem is safe.

## 6. Relation to the Euler program

The two-branch moment hierarchy in the pure TQ category remains correct:
the endpoint uses moments through order three and an immediate successor
can detect the fourth moment.  The present theorem says that actual AR
realizability changes which part of that hierarchy is load-bearing:

```text
abstract exact TQ:       h arbitrary, fourth moment genuinely occurs;
A5 / actual-AR locus:    h=3 with no stubs, or h=1;
new algebraic residue:   one-through, one-sided boundary arms only.       (6.1)
```

Thus the next efficient proof move is not a fifth-moment calculation.  It is
to extend the `h=1` ST1/ATF factorization from PI stubs to the two one-sided
arm types `(4.3)`, using their forced status implications `(4.5)`--`(4.6)`.

## Proposed ledger changes

None without owner instruction.  If later recorded, the A5
adjacent-pruning theorem and its actual-AR corollary are `proved/agent`.
General two-branch OP and general OP remain open; the exact remaining
adjacent algebraic packet is `(4.4)`.
