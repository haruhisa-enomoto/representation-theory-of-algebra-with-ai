# A three-lemma closure of the characteristic-two proof

Date: 2026-08-30T07:41:20+09:00
Agent: Codex
Status: proved/agent; corrects the order of changes in the first assembly

Products are written from left to right.  Let `k` be algebraically closed of
characteristic two, let `A` be basic, connected, finite-dimensional and
representation-finite, and put `P=ray(A)`.

The proof of the characteristic-two theorem can be organized around three
lemmas:

```text
finite fold interface
  + triangular simultaneous selector
  + contour exactness relative to the fold loops
  ⇒ A≅kP_Y with a normed multiplicative basis.
```

This note also corrects one compatibility issue in the first proof assembly.
Diamond changes must precede fold changes.  A diamond correction can occur on
a nonbase part of a fold cycle and alter its cubic coefficient.  The fold
change then absorbs that alteration.  The reverse order stated in Section 2
of the earlier normalization note is not justified.

## 1. The finite fold interface

Let a completed order-two fold have base `b`, base loop `r`, simple cycle
support `S`, and, after cutting at a nonbase object `x`, full segments

```text
e:b→x,                         l:x→b.
```

The isolation theorem needed below is

```text
P(z,b)r=0,                         rP(b,z)=0,
P(z,b)≠0  ⇒  P(x,z)=0,             P(b,z)≠0  ⇒  P(z,x)=0       (1.1)
```

for every `z∉S`.

Its proof has one unbounded human reduction and one bounded certificate.  The
human part proves the following exhaustive alternative.

1. An outside entrance to the base is a relative arrow.  The affine
   four-star first kills its product with `r`.  If a lateral exit also exists,
   the complete relative quiver has two possible tables, according as `ea` is
   zero or nonzero.
2. Otherwise the full entrance has terminal form `dl:z→x→b`.  The no-closed-
   chain argument kills all lower entrances.  Crossing the loop gives one
   external table; adding a lateral exit gives one lateral table.
3. In all four tables the displayed surviving rays are closed under taking
   factors.  Zero-detecting ray-ideal lifting therefore gives honest algebra
   quotients; no multiplicative basis is being assumed.

The field-free verifier checks the affine four-star, both direct tables, the
external table and the lateral table.  Integral Hom retractions and the
dimension gaps

```text
16>15,                  53>52,                  73>72, 73>72
```

make all four quotients representation-infinite.  Corners and quotients of a
representation-finite algebra are representation-finite, so every alternative
is impossible.  This proves `(1.1)`.

Thus the whole computer-assisted part enters the later proof through the four
relations `(1.1)`.  The individual finite presentations and retraction tables
need not reappear in the normalization argument.

## 2. The triangular simultaneous selector

Start with the characteristic-free arrow presentation in which an arrow path
evaluates to zero exactly when its ray product is zero.  The carrier theorem
gives all nondeep essential contours: clean diamonds, completed folds, and
loop--arrow--loop bridges.

### Lemma 2.1

The arrow representatives can be changed in the order

```text
diamonds  →  folds  →  bridges                              (2.1)
```

so that:

1. every diamond and bridge equality is literal;
2. at every fold the cycle equality is literal, and its seam is either

   ```text
   δβ=0                      or                      δβ=δrβ≠0; (2.2)
   ```

3. every adjacent zero pair remains literally zero except the seams with the
   second rule in `(2.2)`.

### Proof

**Diamonds.**  A clean diamond has a private bitransit correction pair.  If
its two lifted arms differ in the next ray layer by `cω`, the same-ray change

```text
a' = a+h aq
```

changes that discrepancy by `hω` and leaves the return relation fixed because
`q²=0`.  Choose `h` to remove the discrepancy.  The private selected arrows
are distinct, so all diamond changes commute.  They are bitransit and hence
belong to no representative-dependent singular pair.  Consequently the
zero-detecting property is preserved.

**Folds.**  Perform the fold calculation after the diamond changes.  A
diamond arrow may occur on a nonbase portion of a folded cycle, but this only
changes its value inside the two-dimensional ray layer.  Scale the first
cycle arrow at the base so that the value is

```text
U=r²+b r³.                                                  (2.3)
```

The fold relations include

```text
δβ=0,                 r⁴=0,                 δr²β=0.        (2.4)
```

Replace the first cycle arrow by

```text
β' = β+b rβ.                                               (2.5)
```

Characteristic two gives, exactly,

```text
U'=U+b rU=r²,                    δβ'=bδrβ.                 (2.6)
```

If `δrβ=0`, the seam stays zero.  If `δrβ≠0`, the coefficient `b` is either
zero or nonzero; in the latter case diagonal rescaling makes `(2.2)` literal.

The arrow changed in `(2.5)` starts at the fold base, which carries the loop
`r`.  It cannot be an arrow of a clean diamond, since the complete clean
diamond has no loop at any of its four objects.  Hence fold correction does
not undo a diamond.  Distinct fold supports are vertex-disjoint, so the fold
changes commute.  A representative-dependent singular pair containing `β`
is uniquely its fold seam; the arrow-disjoint matching of singular pairs
shows that `(2.5)` changes no other selected zero factor.  Universally zero
pairs remain zero under every same-ray change.

**Bridges.**  The bridge-incidence graph is a disjoint union of paths and each
path contains at most one fold base.  On an unanchored path choose one endpoint
loop and transport it through the bitransit connectors.  On an anchored path
keep the normalized fold loop and transport away from it in both directions.
There is no cycle and no second prescribed value, so every bridge equality
becomes literal.

Every bridge endpoint has a loop and is therefore not a diamond object.  A
nonbase fold object has no loop, and at the one possible fold base the
normalized loop was held fixed.  Thus bridge propagation changes neither a
diamond nor a fold.  The changed loops and connectors are bitransit, so they
belong to no representative-dependent singular pair.  All unmarked zero
pairs remain zero.  This proves the lemma. ∎

The order `(2.1)` is triangular: an earlier family may change a coefficient
which a later family is designed to absorb, while a later family fixes the
arrows already used by the earlier one.  No global correction matrix and no
strong fold--diamond disjointness theorem is needed.

## 3. The intrinsic fold defect

At a critical fold, meaning `δrβ≠0`, temporarily allow coordinates

```text
U=r²+b r³,                         δβ=zδrβ.                (3.1)
```

The effective unitriangular changes at the repeated base port are

```text
r↦r+c r²,                          β↦β+d rβ,
(b,z)↦(b+d−2c,z+d).                                      (3.2)
```

There are no later terms because of `(2.4)`.  These are all effective
unitriangular changes.  Indeed, cut the cycle at a nonbase object `x`.  An
inserted endomorphism which leaves the support would give nonzero factors in
`P(b,z)` and `P(z,x)`, contrary to `(1.1)`.  Inside the support every
nonidentity insertion is generated by `lre`, and

```text
e(lre)l=(el)r(el)=r²r r²=0.                              (3.3)
```

Thus nonbase units either vanish or multiply the seam and its reference value
by the same outer unit.  After diagonal changes the full characteristic-two
action is

```text
(b,z)↦((b+D)/a,(z+D)/a),                 a≠0.             (3.4)
```

Consequently the one-dimensional defect

```text
κ_F(A)=b−z                                                (3.5)
```

is defined up to a nonzero scalar.  Its vanishing is independent of every
choice of representatives.  Starting with the zero-detecting lift has `z=0`;
after `(2.5)`, `κ_F(A)=0` gives the zero seam and `κ_F(A)≠0` gives the marked
seam.  Let

```text
R(P)={critical completed folds},
Y(A)={F∈R(P):κ_F(A)≠0}.                                  (3.6)
```

This proves at once that the marked set is intrinsic relative to the fixed
identification with `P`.  It uses a separate local defect line at each
vertex-disjoint fold, rather than the rejected global correction-complex
detector of the first normalization campaign.

## 4. Contour exactness while fixing the fold loops

The relative contour theorem says:

> If a prescribed ordinary arrow is not exposed by any essential contour,
> every abelian-valued contour function is an arrow coboundary whose value on
> that arrow is zero.

Here “exposed” means that its unique occurrence on one side is the first or
last arrow and that it does not occur on the other side.
The theorem follows by tracking the support of the constructive tackle proof:
every arrow to which it assigns a nonzero correction is an exposed boundary
arrow.  Nonexposure survives the profound-ray quotients used in the
induction.

We apply it to the set of fold loops.  Fix one fold loop `r`.

- In a nondeep essential contour, a diamond has no loop; a bridge at the fold
  base would have a nonzero product `rg` or `gr`, contrary to `(1.1)`; and
  the unique fold contour uses the side `r²`.  Thus `r` is not exposed.
- Suppose a deep essential contour exposes `r`; after reversing arrows if
  necessary, write its two sides as `(ru,w)`.  The outgoing crossing law in
  `(1.1)` confines `ru` to the fold support.  If `w` leaves the support and
  ends at a nonbase support object `x`, its outside prefix and return suffix
  contradict `P(b,z)≠0⇒P(z,x)=0`.  If it returns to `b`, the two detour
  directions together with the two full fold segments and `r` give the fixed
  separated affine tree with two adjacent trivalent vertices.  Both cases
  are impossible in finite type.
- Inside the completed support, replace each complete cycle by `r²`.  The
  zero seam kills a crossing with no inserted loop, `δr²β=0` kills two
  insertions, and `r⁴=0` kills further returns.  The only primitive nonzero
  contour is the fold comparison `U∼r²`; all others are its proper contexts.
  It uses `r` twice.

Hence no fold loop is exposed.  The relative contour theorem applied to all
fold loops simultaneously gives

```text
every k×-valued contour function on P is an arrow coboundary
whose weight on every fold loop is 1.                       (4.1)
```

This separates the general scalar argument completely from the local fold
geometry.

## 5. Final assembly

The standard-fibre theorem gives that `kP` is representation-finite without
assuming a multiplicative basis.  In particular `P` is mild, so the relative
contour theorem applies.

After Lemma 2.1, any two stable paths with the same ray have proportional
values.  For nondeep rays this follows by reducing proper interlacements to
the three literal carriers; for deep rays it follows from the one-dimensional
endpoint socle.

At a marked fold use the rewrite

```text
...δβ...  →  ...δrβ....                                  (5.1)
```

It preserves the value in `A` and raises radical length.  Nilpotence makes
rewriting terminate.  The two crossing laws in `(1.1)` confine a nonzero
rewrite to one fold support; different folds cannot interact, and a second
effective insertion at the same fold is zero by `δr²β=0`.  Therefore every
arrow path evaluates either to zero or to a scalar multiple of one stable
path, with the output ray determined by `P` and `Y(A)`.

The ratios of stable path values form a `k×`-valued contour function on `P`.
Use `(4.1)` to rescale the ordinary arrows.  All stable paths with one ray now
have the same value, while every marked equality in `(5.1)` is preserved
because its two sides differ only by a fold loop of weight one.

Choose one resulting value `b_ρ` for every nonzero ray `ρ`, together with the
primitive identities.  Concatenation of two basis paths is:

1. a stable path, giving exactly `b_(ρσ)`;
2. a path with an unmarked zero factor, giving zero; or
3. a path with a marked seam, whose terminating rewrite gives zero or exactly
   one `b_τ`.

Thus the `b_ρ` form a normed multiplicative basis.  Endpoint uniseriality
shows that their intersection with every radical power is a basis of that
power.  If `P_Y` denotes the ray table with the contextual rule `(5.1)` at
the folds of `Y`, the same multiplication table gives

```text
A≅kP_(Y(A)).                                               (5.2)
```

Formula `(3.5)` makes `Y(A)` intrinsic.  If it is empty, `(5.2)` is the
ordinary ray linearization.  Conversely, an isomorphism `A≅kP` induces a ray
automorphism and transports all defect lines to the zero defects of `kP`.
Hence

```text
A≅kP                         ⇔                         Y(A)=∅. (5.3)
```

Decorating rectangular matrix units by the `b_ρ` gives the normed basis and
all radical-layer bases for an arbitrary algebra in the split Morita scope.

## 6. Dependency and computation boundary

The proof uses the characteristic-free endpoint, zero-detection, ray-ideal,
carrier, singular-pair, bridge, diamond, and contour packages; the present
thread's standard-fibre and fold-isolation theorems; the relative contour
corollary proved above; and elementary Morita theory.

The finite isolation verifier was rerun at campaign closure and returned
`fold_isolation_certificate PASS`.  Its human exhaustedness theorem and its
five finite targets are exactly the interface in Section 1.  There is no
coefficient-field computation or coverage cutoff.

No BGRS conclusion, covering argument, Gabriel openness, missing-length
theorem, common-socle toggle, arbitrary-marking finite-type theorem, or mesh
comparison enters this closure.

## Canonical implications

- The characteristic-two theorem now has a three-lemma paper interface.
- The correct correction order is diamonds, then folds, then bridges; the
  reverse order in the first assembly is withdrawn.
- Relative contour exactness replaces the ad hoc inspection of the tackle
  induction in the characteristic-two proof.
- The finite obstruction tables are encapsulated by the four isolation laws
  `(1.1)`.
