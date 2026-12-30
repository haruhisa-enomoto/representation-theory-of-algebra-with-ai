Date: 2026-08-25T02:19:16+09:00
Agent: codex
Type: theory

# A terminal repeated-occurrence fold is a power return

## Audit correction

The power-return lemma below is proved as stated.  The exclusion of `q>=3`
is also proved when the primitive return `rho` is an actual ray arrow, and
the subdivided affine source remains representation-infinite when `rho` is
composite.  For a composite `rho`, however, the assertion that the
subdivided source maps *cleavingly* into the residue still requires the open
cyclic-gluing/comparison-gate lemma.  See
[the assembly audit](2026-08-25-034100-core-wall-matching-and-assembly-audit.md).
The attempted closure through a singular branch did not survive audit: an
intervening return route may cross another critical wall and therefore need
not be a ray in the fixed Hom flag.  See
[the odd-branch audit](2026-08-25-042817-odd-branch-power-audit.md).  Thus the
final composite-return exclusion is conditional at precisely the cleaving
and multi-port reduction check.

## Setup

Use binary circuit stabilization and contract every unit factorization chord.
Consider a support-minimal relative component in which one correction label
`s` returns to itself `q>=2` times around a stable cyclic word `W`.  Choose a
cyclic starting point at one occurrence of `s`.  Then

```text
W = s u_1 s u_2 ... s u_q,                                 (1)
```

where each `u_i` is a stable return path from the target of `s` to its
source.  The occurrences may initially be circuit copies of the same path
subexpression; the equality constraints identifying the copies are part of
the folded component.

The component is called **terminal** here only if every proper comparison of
two occurrence contexts has already been inserted as a circuit gate and
pivoted.  Thus no strict factorization chord remains.

## Power-return lemma

### Lemma

In the terminal situation, the rays of all the return paths `u_i` are equal.
Consequently, after replacing equipollent stable paths by one chosen
representative `u`, the folded word is

```text
W ~ (s u)^q.                                                (2)
```

The repeated-occurrence Fox coefficient is therefore the genuine power
derivative `q`, not an accidental sum of unrelated occurrences.

### Proof

All `u_i` have the same source and target.  Nonzero rays in one Hom set of a
ray category are linearly ordered by factorization.  Suppose two return rays
`bar u_i` and `bar u_j` are distinct.  One is then a proper factor of the
other.  Insert the corresponding factorization as an auxiliary binary circuit
gate.  The unit entry of its defining equation gives a comparison chord
between the two occurrence contexts, and pivoting it separates the longer
return from the support-minimal cycle.  This contradicts terminality.

Thus all `bar u_i` coincide.  The paths `u_i` are equipollent and may be
replaced, through the stable path congruence, by one selected path `u`.
Formula (2) follows.  Differentiating the `q` occurrences of the same circuit
variable in `(su)^q` gives the usual Fox sum

```text
1+(su)+...+(su)^(q-1),
```

which becomes multiplication by `q` after the folded transport identifies
the occurrences.  This proves the last assertion.

Evidence status: **proved/agent**, using the uniserial Hom flag and the
previously proved unit circuit-stabilization lemma.

## The absorbing exponent causes no new terminal type

Let `rho=su` denote the primitive return morphism after circuit contraction.
Suppose the fold is attached to the critical wall

```text
nu gamma = nu theta gamma != 0,                             (3)
```

where `theta` may be a higher power of the chosen local radical generator.
The stable branch of the folded contour has the form

```text
gamma nu = rho^q.                                          (4)
```

Equations (3)--(4) are enough for both terminal calculations; it is not
necessary to prove that `theta` itself is the first radical generator.

For the exact normalization, changing one critical arm replaces the right
side of (4) by

```text
rho^q (1+h),                                               (5)
```

for a nilpotent local element `h` transported from `theta`.  If `q` is
invertible, the unique `q`-th root of `1+h` absorbs (5).  This is the same
finite truncated-root calculation as for an ordinary bicycle.

## Uniform exclusion for `q>=3`

Assume `q>=3`.  Since `rho^q!=0`, also `rho^2!=0`.  Introduce `rho` as an
auxiliary circuit morphism if it is composite; its defining path contributes
only unit stabilization.  Pass to the residue which retains

```text
rho, rho^2, nu, gamma
```

and kills `rho^3`, the critical product `nu theta gamma`, and the remaining
three-arrow cross products.  Relation (4) then gives `gamma nu=0`, whereas
`rho^2` survives.  The resulting two-object residue is the fixed category
`(E)` from the higher-bicycle note:

```text
rho^3 = gamma nu = nu gamma = nu rho^2
      = rho^2 gamma = nu rho gamma = 0,
```

with `rho^2!=0`.

If `rho` was introduced as a composite, subdivide its occurrences in the
universal-cover diagram by the chosen circuit path.  Subdivision only inserts
vertices of valency two.  The same seven-vertex convex source and dimension
vector from the higher-bicycle note remain after suppressing those valency-two
vertices.  A wrong-arm factorization would be precisely a proper comparison
between return contexts, already excluded by terminality.  Hence the source
is cleaving.  Its representation variety has dimension at least `21`, while
all base-change orbits have dimension at most `20`; the residue is
representation-infinite.

Therefore no terminal fold of order `q>=3` occurs in a
representation-finite category.  The only possible terminal repeated return
has `q=2`, and its exact equation is soluble whenever `2` is invertible.

Evidence status after audit: **proved/agent** for an arrow return; for a
composite return, the representation-infinite subdivision is proved but the
cleaving application is conditional on the open cyclic-gluing lemma.

## Remaining bridge

The fold classification itself is now complete once a support-minimal
relative component has been reduced to repeated occurrences of one correction
label.  What remains is the preceding saturation assertion:

> After stable marked-cover contractions and proper comparison chords, the
> relative map from stable primitives to critical-wall rows is signed-graphic
> unless one correction label returns to itself.

The marked-cover note proves exactness away from the relative zero-row
condition; the isolated critical-wall theorem makes every zero row binary.
The missing step is to show that their coupling cannot produce a higher
valency hyperedge after stable elimination without a comparison chord or an
affine cleaving fork.

## Canonical implications

- A terminal equal-label return is automatically a one-variable power fold;
  no list of contour shapes is needed.
- The absorption element may remain an arbitrary radical power.
- All terminal folds of order at least three have the fixed
  representation-infinite residue; the sole surviving fold is order two.
- The only unresolved assembly statement is now signed-graphicity of the
  relative critical-wall map before the first repeated return.
