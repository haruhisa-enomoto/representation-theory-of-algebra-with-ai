# Contour functions are exact

Date: 2026-08-27T08:30:08+09:00
Agent: codex
Status: proved/agent

## Statement

Let `P` be the mild ray category occurring after Claim 34 in the
minimal-counterexample argument.  Thus every proper nonzero ray quotient has
standard representation-finite linearization by Claim 23.  Let `Z` be any
abelian group.

A `Z`-valued **contour function** assigns an element `c(p,q)` to every pair
of parallel stable paths with the same nonzero ray, subject to

```text
c(p,q)+c(q,r)=c(p,r),                                    (0.1)
c(sp,sq)=c(p,q)=c(pt,qt)                                 (0.2)
```

whenever the displayed common contexts are nonzero.  Values on interlaced
pairs are obtained by successive use of `(0.1)`--`(0.2)`; it is enough to
specify the values on essential contours.

For a function `a` on the ordinary-quiver arrows, put

```text
(δa)(p,q)=Σ_(α in p) a(α) − Σ_(β in q) a(β),             (0.3)
```

with literal occurrence multiplicity.  Then every contour function is
exact:

```text
c=δa                                                        (0.4)
```

for some arrow function `a`.

Equivalently, the contour-function form of `H²(P,Z)` vanishes.  This theorem
is characteristic-free and is proved here from Claims 23 and 42 and the
join and tackle lemmas in Claims 71--73;
no cohomology or efficient-tackle theorem is imported.

## 1. The finite local bounds

At every object at most three arrows start and at most three stop.  Indeed,
four outgoing or incoming arrows give a degree-four vertex in the separated
graph of the radical-square-zero quotient, excluded by Claim 3.  The same
argument applies in every proper representation-finite ray quotient.

There is no infinite low alternating chain by Claim 42.  Proper ray
quotients are standard representation-finite by Claim 23, so they contain
no crown at all and in particular no infinite low zigzag.

Two paths in different interlacing classes for one ray have different first
arrows and different last arrows: a common boundary arrow itself gives a
proper common context.  Hence the number of interlacing classes is at most
three.

## 2. Clinging and the source step

Say that `c` **clings** to a nonzero ray `μ` if one can choose one path from
each interlacing class over `μ` so that all pairwise `c`-values between the
chosen paths are zero.  If there is only one class, every contour function
clings automatically.

We prove the following source step.

> For an object `y`, there is an arrow function `a_y` such that
> `c−δa_y` continues to cling to every ray to which `c` already clings and
> also clings to every nonzero ray starting at `y`.

It is enough to prove this when `P` is connected.  Use the low tackles and
efficiency of Claim 73.  Induct on the finite number of pairs `(T,ν)` where
`T` is a low tackle rooted at `y` and `ν` is a nonzero ray factoring through
the last arrow of `T`.  If this number is zero, every arrow starting at `y`
is profound.  Such an arrow belongs to no essential contour: another path
with the same ray would give it a nonzero neighboring multiplication, while
a different one-arrow path cannot have the same irreducible ray.  Every ray
starting at `y` therefore has one interlacing class, and there is nothing to
correct.

Choose an efficient low tackle, and first suppose it ends in a hook `τ`.
Take
an arrow path `p` of maximal length among nonzero paths through `τ`, and put
`μ=ray(p)`.  Maximality has the useful consequence

```text
⟨μ⟩={0,μ}:                                                (2.1)
```

if `λμκ≠0`, any nonidentity `λ` or `κ` would extend the chosen path through
`τ`.  Thus `μ` is profound and killing it removes exactly one nonzero ray.
Because `τ` is low, `μ≠τ`; hence the quotient is proper and `τ` survives.

Pass to the proper residue `P̄=P/⟨μ⟩`.  Its linearization is standard and
representation-finite by Claim 23.  The induction hypothesis applies to the
restriction of `c` there, because the number of tackle--ray pairs strictly
drops.  No new low tackle is created.  Every nonzero factorization between
two surviving displayed rays lifts to the same factorization in `P`.
Conversely, any factorization between those rays in `P` still has one of
the displayed surviving rays as its value and therefore survives the
quotient.  A nonzero multiplication witnessing lowness in the quotient also
lifts.  Thus every quotient tackle lifts to a low tackle in `P`.  The
selected pair `(T,μ)` disappears because `μ` is killed, so the
finite measure decreases strictly.  Lift the resulting arrow function to
`P`; all arrows survive because `μ` is a nonirreducible profound ray.  After
this preliminary correction, call the
new contour function `c'`.  It clings to every previously protected ray and
to every ray starting at `y` except possibly `μ`.  Moreover any further
correction whose coboundary vanishes on `P̄` preserves all that work.

It remains to correct the paths over `μ`.  Let `N` be their number of
interlacing classes.  Section 1 gives `N≤3`.  If `N>1`, a representative in
a second class makes an essential contour with the chosen maximal path;
Claim 73 then forces the occurrence of `τ` in that path to be its first
arrow.  Thus `μ` starts at the root `y`, exactly as required by the source
step.  If `N=1`, no correction of `μ` is needed.

## 3. The three local corrections

### 3.1 One class

If `N=1`, `c'` already clings to `μ`; make no further change.

### 3.2 Two classes, with an invisible hook

Let `p,q` represent the two classes.  If `τ` occurs in no essential contour
of `P̄`, Claim 73 makes it the exposed first arrow of `p`.  Put

```text
a'(τ)=c'(p,q),                  a'(ξ)=0 for ξ≠τ.          (3.1)
```

The hook occurs once in `p` and not in `q`, so `(c'−δa')(p,q)=0`.
Since `τ` belongs to no surviving essential contour, `δa'` vanishes on
`P̄`.  Here uniqueness is also a consequence of Claim 73: a second
occurrence of `τ` would have a nonidentity prefix, and an occurrence in `q`
would force `q` to begin with the same arrow as `p`, interlacing the two
classes.

### 3.3 Two classes, with a surviving contour through the hook

Suppose `τ` does occur in a surviving essential contour.  By Claim 73 it is
an exposed initial arrow.  There are then exactly three relevant arrows at
its tail; call them

```text
β,                    γ=τ,                    δ.          (3.2)
```

The killed ray `μ` is `β∨γ` by Claim 72, while the surviving contour through
`γ` supplies one of the other joins.  Claims 71 and 73 give the following
dichotomy.  Only the two-join configuration and the configuration

```text
β∨γ=β∨δ  above  γ∨δ                                  (3.2a)
```

can occur.  A configuration with three distinct joins and a common upper
join would extend the maximal path `p` through `γ`; a configuration in which
all three joins agree would give three interlacing classes over `μ`, not two.

- If `β` is the hook of an efficient replacement tackle, the join geometry
  makes `β` absent from every surviving essential contour: its possible join
  with `γ` is the killed `μ`, while its join with `δ` is either absent or is
  also `μ` by `(3.2a)`.  Use `(3.1)` with `β` and the representative of
  `μ` starting in `β`.
- Otherwise `δ` is the efficient replacement.  Every surviving essential
  contour containing `γ` or `δ` is the join contour for that pair: the only
  other possible pairs have killed or nonexistent join by the preceding
  paragraph.  Thus no surviving essential contour contains exactly one of
  them.  Put the same value on both arrows:

  ```text
  a'(γ)=a'(δ)=c'(p,q),          a'(ξ)=0 otherwise,        (3.3)
  ```

  where `p` starts in `γ` and `q` starts in `β`.

In `(3.3)`, the killed pair sees `γ` once and `δ` zero times, so its
discrepancy is removed.  Every surviving contour sees either neither
selected arrow or one selected arrow on each side, so `δa'=0` on `P̄`.
Claim 73 applies to both efficient hooks and guarantees those occurrence
counts: either arrow, whenever present in an essential contour, is its
unique first arrow on that side.
  The equal signs in `(3.3)` are essential: the correction is an occurrence
  balance, not an inverse balance.  BGRS §8.6(c) prints opposite values on
  `γ,δ`, but its own Figures 58 and 60 leave the `γ∨δ` contour alive;
  opposite values give the generally nonzero difference `2c'(p,q)` on that
  contour.  Equal values are the sign-corrected assignment and work over
  every coefficient group.

### 3.4 Three classes

Choose representatives `p,q,r` beginning respectively in the three arrows
`γ,β,δ`.  Claim 72 says that all three pairwise joins equal the killed ray
`μ`.  Put

```text
a'(β)=c'(q,r),             a'(γ)=c'(p,r),
a'(ξ)=0 for every other arrow.                            (3.4)
```

The boundary lemma in Claim 73 makes these occurrences unique.  Equation
`(0.1)` gives

```text
c'(p,q)=c'(p,r)−c'(q,r),                                 (3.5)
```

so `(3.4)` kills all three pairwise discrepancies.  Any essential contour
of `P̄` containing one of the selected arrows would, by Claim 72, have one
of the killed pairwise joins as its common ray.  Claim 73 first makes the
selected occurrence unique and exposed, and the three-arrow bound leaves
only the other two boundary arrows.  Hence `δa'` vanishes on `P̄`.

These cases exhaust `N=1,2,3`.  Adding `a'` to the lifted residue correction
proves the source step in the hook orientation.  The cohook orientation is
the fixed-target dual furnished by Claim 73.

## 4. Global exactness

List the finitely many objects as `y₁,…,y_m`.  Starting with `c₀=c`, apply
the source step successively and write

```text
c_i=c_(i−1)−δa_i.
```

The preservation clause in the source step says that `c_i` clings to every
ray starting at `y₁,…,y_i`.  Thus `c_m` clings to every nonzero ray of `P`.
For an essential contour, choose the clinging representatives of its two
interlacing classes.  Whisker invariance `(0.2)` and transitivity `(0.1)`
identify its value with the value on those representatives, which is zero.
Therefore `c_m=0` on every essential contour and hence on every contour.

With

```text
a=a₁+⋯+a_m
```

we obtain `c=δa`.  All sums are finite.  This proves `(0.4)` for every
abelian coefficient group `Z`.

## Canonical implications

- The scalar `2`-cocycle remaining in Claim 22 is no longer an open input:
  its contour function is an arrow coboundary.
- The proof needs only the explicit closed-chain obstruction and the finite
  efficient-tackle geometry proved in this campaign.
- Claim 75 supplies the zero-preserving nondeep selector, so this exactness
  theorem removes its remaining scalar contour function in the final
  assembly.
