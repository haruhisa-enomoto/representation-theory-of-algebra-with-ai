Date: 2026-07-11 16:20 JST
Agent: codex
Type: proof

# Q10 audit: selected abstract convex-geometry structure theorems

## Overall verdict

**Pass with one scope repair.**  The three selected blocks independently
reconstruct for arbitrary finite convex geometries:

1. supersolvability/dependency and the left-modular criterion;
2. deletion-kernel quotients, forcing, and the closed forcing formula;
3. the Boolean and semidistributive dichotomies and canonical join
   representations.

The repair concerns only a bundled LM corollary.  A dependency cycle proves
that no maximal chain consists entirely of left-modular elements.  The
recorded proof does **not** show in general that some whole rank has no
left-modular element.  Such a rank gap is certified for the lollipop example,
not as an abstract theorem.

Tutte identities, flip connectivity, critical-cone refinements beyond the
small forcing corollary below, and novelty claims are outside Q10.

## I. Supersolvability and dependency

Let `Gamma` have an edge `s -> r` when `s` is a stem of a rooted circuit with
root `r`.  Armstrong's min-augmentation axiom for a total order says that for
feasible `A,B`, with `B` not contained in `A`, the least point of `B-A` can be
adjoined to `A` feasibly.

### Acyclicity gives min-augmentation

Choose a topological order of `Gamma`.  Let `x=min(B-A)`.  If `A+x` were not
feasible, then in the closed complement `E-A` the point `x` would not be
extreme, so there would be a rooted circuit `(S,x)` with
`S subset (E-A)-x`.  Every stem precedes `x`; minimality of `x` makes every
stem avoid `B-A`.  Since the stems also avoid `A`, they lie in the closed set
`E-B`, which would contain `x`, contradicting `x in B`.

### Min-augmentation forbids descending circuits

First, for every circuit `(S,x)` in a min-augmentation order,

```text
x in cl({z in cl(S): z<x}).                         (closure descent)
```

Otherwise take the feasible complements of `cl(S)` and of the closure of its
below-`x` part.  Their least difference is `x`, and augmentation says
`cl(S)-x` is closed, contradicting `x in cl(S)` with `S subset cl(S)-x`.

Now choose a circuit `(S,r)` with a stem `w>r` and with `r` minimal among such
roots.  Put `Z={z in cl(S):z<r}`.  Closure descent gives `r in cl(Z)`.  If
`Z subset cl(S-w)`, circuit minimality fails.  Otherwise choose
`z_0 in Z-cl(S-w)`.  Then `z_0 notin S`, and any minimal `K subset S` with
`z_0 in cl(K)` contains `w`.  Thus `(K,z_0)` is a descending circuit with
root `z_0<r`, a contradiction.

Hence every dependency edge ascends in every min-augmentation order.  The
min-augmentation orders are exactly the topological orders of `Gamma`, and

```text
closed-set lattice supersolvable
  <=> a min-augmentation order exists
  <=> Gamma is acyclic.
```

The first equivalence is exact-source matched to Armstrong below.

## II. Left-modular elements

A closed set `w` is left-modular exactly when no circuit `(S,t)` straddles it,
meaning `t notin w` but `S intersect w` is nonempty.

If no circuit straddles `w`, take closed `u<=v` and
`t in cl(u union w) intersect v`.  A minimal generating circuit for `t` either
has all stems in `u`, has root `t in w intersect v`, or straddles `w`.  The
last case is excluded, and the first two put `t` in
`cl(u union (w intersect v))`.  This is the left-modular identity.

Conversely, from a straddling `(S,t)` put

```text
u=cl(S-w),                    v=cl(u union {t}).
```

Then `t` lies in `(u join w) meet v`.  If it lay in
`cl(u union (w intersect v))`, choose a minimal nonempty
`T subset w intersect v` generating `t` over `u`, and `s in T`.  Both `s,t`
lie outside `cl(u union (T-s))`; anti-exchange applied to generation of `t`
by `s` says `s` is outside the closure after adjoining `t`, contradicting
`s in v=cl(u union t)`.  Thus the left-modular identity fails.

Intersections of unstraddled closed sets are unstraddled, so left-modular
elements form a meet-subsemilattice.  The splitting-pair corollary also
passes: a straddling circuit would give a nonzero map from its torsion-side
stem to its torsion-free-side root.  What does not follow is the general
rank-gap wording noted in the verdict.

## III. Quotients by deletion kernels

Every cover adds one point; call its label that point.

### Label uniqueness

Comparable `x`-covers `(B,B+x)` and `(C,C+x)`, `B subset C`, generate the
same congruence: join the first pair with `C`, and meet the second with
`B+x`.  Arbitrary `x`-covers connect through their intersection, because

```text
(C intersect D)+x=(C+x) intersect (D+x)
```

is again a closed `x`-cover.  Thus all `x`-covers generate one congruence
`theta_x`.

### Classification

For a congruence `theta`, let `A(theta)` be the labels it collapses.  If
`C theta D`, meet down to `C intersect D` and use maximal chains: every label
in the differences is collapsed, so the two sets have equal traces outside
`A(theta)`.  Conversely, equal traces reduce by the same meet-and-chain
argument to covers whose labels lie in `A(theta)`, all collapsed by label
uniqueness.  Therefore

```text
C theta D  <=>  C-A(theta)=D-A(theta).
```

Call `A` stable when this trace kernel is a congruence.  The assignments
`theta <-> A(theta)` identify `Con(L)` with the stable subsets; meets become
intersections.  The quotient is the closed-set lattice of the trace convex
geometry on `E-A(theta)`.  This independently proves that lattice quotients
of finite convex geometries are convex geometries.

## IV. Forcing

For distinct `a,z`, define `a |-1 z` when a circuit `(T,z)` has `a in T` and
there is a closed context `W` containing `T-a` but avoiding `a,z`, with a
closed `a`-launchpad below `W`.

Stable sets are closed under unions: the join of the deletion kernels for
`A,B` is the deletion kernel for `A union B`.  One inclusion follows because
each generating step preserves the outside trace.  For the other, reduce an
equal-trace pair to a comparable maximal chain; every label lies in `A union
B`, so each cover is collapsed by one generating kernel.

A subset is stable exactly when it is `|-1`-closed.  Necessity comes from
joining a collapsed launchpad cover `(X,X+a)` with the witness context `W`:
the resulting traces differ at `z`.  For sufficiency, it is enough to join
an `a`-cover with an arbitrary closed context.  Every newly generated
`z != a` has a minimal circuit through `a`, with the other stems in the
context and with the original cover as launchpad, hence `a |-1 z`; closure
of `A` under forcing keeps all trace differences inside `A`.

Consequently `Con(L)` is the downset lattice of the transitive forcing
preorder (with the appropriate orientation).  Singleton circuits cannot
force: every launchpad for `a` already contains a singleton root generated
by `a`.

### Closed forcing formula

Put `da=cl(a)-a`.  Cone extremality makes `da` closed.  Every launchpad of
`a` contains `da`, and `da` itself is the least launchpad.  Therefore

```text
a |-1 z
  <=> some circuit (T,z), a in T, satisfies
      z notin cl((T-a) union da).
```

If the displayed closure contained `a`, it would contain all of `T` and hence
`z`, so it automatically supplies a valid context avoiding both points.

For a critical junction `(S,r)`, criticality makes
`cl(S)-{r,a}` closed for every stem `a`; it contains `(S-a) union da` and
misses `r`.  Thus every stem forces the root.  This small corollary passes,
although the broader critical-cone package is outside Q10.

## V. Boolean dichotomy

No junctions means every closure is the union of singleton cones, hence closed
sets are downsets of the cone partial order and `L` is distributive.  Conversely,
a junction `(T,z)` would put the join-irreducible cone `cl(z)` below
`join_{t in T} cl(t)` without putting it below any one joinand, impossible in
a distributive lattice.

Every junction produces forcing.  Choose a junction stem `m` minimal in the
cone order.  If `m` did not force its root `z`, the closed forcing formula
would give

```text
z in cl((T-m) union dm).
```

A minimal circuit for `z` inside that set must meet `dm`; it cannot be a
singleton, since then `z in cl(m)`, contradicting minimality of the original
junction.  It is therefore a junction with a stem strictly cone-below `m`, a
contradiction.  Thus

```text
Con(L) Boolean  <=>  L distributive  <=>  no junction exists.
```

## VI. Canonical joins and semidistributivity

### Stem--cone lemma

No circuit stem lies in the root's cone.  For `(U,r)` and `d in U`, put
`X=cl(U-d)`.  Circuit minimality puts both `r,d` outside `X`; anti-exchange
turns `r in cl(X+d)` into `d notin cl(X+r)`, contradicting
`d in cl(r)`.

### Canonical join representation

For every closed `C`,

```text
C = join_{x in ex(C)} cl(x)
```

is canonical.  Krein--Milman gives equality.  Omitting `cl(x)` lands inside
`cl(C-x)`, which misses the extreme point `x`, so the representation is
irredundant.  If `C=join_i B_i`, every extreme `x` belongs to some `B_i`;
otherwise their union lies in `C-x` and cannot generate `x`.  Hence
`cl(x)<=B_i`, so this representation refines every join representation.

The cones are join-irreducible: `cl(x)-x` is their unique lower cover.  The
canonical refinement property directly implies join-semidistributivity.

### Meet-semidistributivity

Suppose a junction `(S,r)` exists, write `S={s} union S'`, and set

```text
X=cl(r), Y_0=cl(s), Z_0=cl(S').
Y_{n+1}=Y_n join (X meet Z_n),
Z_{n+1}=Z_n join (X meet Y_n).
```

The root `r` never enters either sequence.  If it first entered, a minimal
circuit for `r` would have a stem in `X=cl(r)`, contradicting the stem--cone
lemma.  At the finite fixed point,

```text
X meet Y*=X meet Z*,
```

while `X meet (Y* join Z*)` contains `r`, since the join contains `cl(S)`.
The meet-semidistributive law fails.  Without junctions the lattice is
distributive.  Since every convex geometry is join-semidistributive,

```text
meet-SD <=> semidistributive <=> distributive.
```

By the dual canonical-representation criterion, canonical meet
representations exist for every element exactly in this distributive case.

The canonical join *complex* and its flag criterion are not part of this Q10
verdict, even though they share the source row with CJR.

## Exact Armstrong source audit

Drew Armstrong, *The Sorting Order on a Coxeter Group*, Journal of
Combinatorial Theory, Series A 116 (2009), no. 8, 1285--1305,
DOI 10.1016/j.jcta.2009.03.009.  Local source:
`references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/sorting_JCTA.tex`.

The exact input matches:

- lines 74--86 define antimatroids and the min-augmentation condition;
- lines 205--211 identify feasible-set lattices as join-distributive;
- lines 219--246 fix supersolvability and its `S_n` EL characterization;
- lines 250--272 state the equivalence between a min-augmentation order and a
  supersolvable join-distributive feasible-set lattice;
- lines 274--286 prove that equivalence.

Taking complements dualizes feasible and closed-set lattices; supersolvability
and maximal-chain existence are preserved.  The hypotheses match finite convex
geometries exactly.  The dependency-graph criterion itself is not stated by
Armstrong and was independently proved above.

No literature novelty conclusion is made for the new abstract criteria.

## Proposed ledger changes

- Record Q10 as **pass with one scope repair** and advance to Q11.
- Add independent Q10 provenance to `two-geometries` rows 19--20, 28--29,
  31, 35, 37, and 42, marking row 35 as SC/CJR-only.
- In `trace-top-peck` row 1, record the independently audited
  supersolvability criterion and exact Armstrong input; leave the copoint half
  unverified pending Q11.
