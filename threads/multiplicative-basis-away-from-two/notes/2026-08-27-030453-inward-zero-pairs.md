# Inward zero pairs have literal zero representatives

Date: 2026-08-27T03:04:53+09:00
Agent: codex

## Statement

Let `A` be a basic representation-finite algebra over an algebraically closed
field, and write products from left to right.  Let

```text
f:x→y,                 g:y→z
```

be nonzero morphisms.  Say that the pair of rays `(ray(f),ray(g))` is
**singular** if its ray product is zero but some representatives of the two
rays have nonzero ordinary product.

Then:

1. a singular pair is necessarily an inward pair: the target `y` controls
   `f` but its source does not, while the source `y` controls `g` but its
   target does not;
2. every zero ray product has representatives with literal product zero;
3. if `f,g` are ordinary-quiver arrow representatives, the zero
   representatives can be chosen in their unchanged classes modulo
   `rad² A`; and
4. any family of pairwise arrow-disjoint zero ray pairs can be killed
   simultaneously by choosing the arrow representatives.

Thus the representative adjustment for an individual singular pair is an
elementary unit calculation.  The remaining zero-detection problem is to
show that every longer zero path contains such a binary pair and that the
singular pairs are arrow-disjoint.

## 1. Only an inward pair can be singular

Recall the port terminology of Claim 11.  The source controls `f` when

```text
U(f)=End_A(x)f,
```

and the target controls `g` when

```text
U(g)=g End_A(z).
```

Suppose first that the source controls `f`.  Every unit `u∈End_A(y)`
inserted between `f` and `g` can then be moved through `f`:

```text
fu=vf
```

for a unit `v∈End_A(x)`.  Indeed, source control gives such an equality
for some `v`; because `fu` is in the same ray as `f`, its coefficient in the
effective local source corner has nonzero residue and therefore lifts to a
unit.  Consequently `fug` vanishes exactly when `fg` vanishes.

Dually, if the target controls `g`, then

```text
ug=gw
```

for a unit `w∈End_A(z)`, so again insertion of a middle unit cannot change
zero versus nonzero.

Changing representatives of the two rays changes their product, up to outer
units, only by inserting one middle unit.  Hence representative-dependent
vanishing is possible only if the source does not control `f` and the target
does not control `g`.  Claim 1 says that at least one endpoint controls every
nonzero Hom layer.  Therefore the target controls `f` and the source controls
`g`.  Moreover neither morphism is bitransit.  The two unique port directions
point inward at `y`, as asserted.

## 2. The inward unit calculation

Assume now only that the target controls `f`, the source controls `g`, and

```text
ray(f) ray(g)=0.                                          (2.1)
```

If `fg=0`, there is nothing to prove.  Otherwise the definition of ray
composition in Claim 9 says

```text
fg ∈ D(f,g)
   = End_A(x) f rad End_A(y) g End_A(z).                  (2.2)
```

Write `(2.2)` as a finite sum

```text
fg=Σ_i a_i f r_i g b_i,

a_i∈End_A(x),  r_i∈rad End_A(y),  b_i∈End_A(z). (2.3)
```

Target control of `f` and source control of `g` give elements
`a_i',b_i'∈End_A(y)` with

```text
a_i f=f a_i',                g b_i=b_i' g.
```

Since the corner radical is a two-sided ideal, the element

```text
r=Σ_i a_i' r_i b_i'
```

belongs to `rad End_A(y)`.  Equation `(2.3)` becomes simply

```text
fg=f r g.
```

Therefore

```text
f(1-r)g=0.                                                (2.4)
```

The element `1-r` is a unit, so `f(1-r)` lies in the same ray as `f` and is
nonzero.  This proves the existence of literal zero representatives for an
inward zero ray product.  Together with Section 1 it proves the assertion for
every zero ray product: a nonsingular pair is already zero for every choice,
while a singular pair is inward and is handled by `(2.4)`.

Conversely, if some representatives have literal product zero, their ray
product is zero by the representative independence in Claim 9.  Thus the
calculation gives an exact binary criterion, not merely a one-way repair.

## 3. Arrow classes and simultaneous repair

Suppose `f` and `g` represent arrows of the ordinary quiver.  Since
`r∈rad End_A(y)⊆rad A`,

```text
f(1-r)-f=-fr∈rad² A.
```

Hence `(2.4)` changes neither arrow class in `rad A/rad² A` nor the
presentation quiver.

Now let a family of zero ray pairs be pairwise arrow-disjoint.  A nonsingular
pair needs no adjustment.  For every singular pair, apply `(2.4)` to its
first arrow.  No arrow is changed twice, and the product of another singular
pair is unaffected because it shares no arrow.  A nonsingular pair remains
zero under arbitrary same-ray changes by definition.  All displayed pairs
are therefore killed simultaneously.

No assumption on the characteristic was used.

## Canonical implications

- Individual singular-pair annihilation requires neither the Roiter transit
  lemma nor a two-object classification.
- Simultaneous zero detection reduces to two structural statements: every
  ray-zero path contains a ray-zero adjacent pair, and distinct singular
  adjacent pairs share no arrow.
- Once those statements are proved, the zero-detecting presentation required
  by Claim 23 follows by one independent unit change per singular pair.

