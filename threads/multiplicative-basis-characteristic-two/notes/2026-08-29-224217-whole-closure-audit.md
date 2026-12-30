# Whole-closure audit of the characteristic-two basis theorem

Date: 2026-08-29T22:42:17+09:00
Agent: Codex
Status: corrected; closure retained at `proved/agent`

## Correction notice

This audit did not detect that the first assembly used the correction order
folds, diamonds, bridges.  A diamond change can alter the nonbase portion of a
fold cycle.  The repaired triangular order and a fresh closure proof are in
[the three-lemma refactored closure](2026-08-30-074120-three-lemma-refactored-closure.md).
The theorem and the isolation certificate remain valid; this note is no longer
the final audit surface.

## Verdict

Claims 1--5 prove every required conclusion of the narrowed campaign.  The
proof gives the normed multiplicative basis of the given representation-finite
algebra, identifies its intrinsic marked-fold set, proves the ordinary
ray-standardness criterion, and transports the basis through split Morita
equivalence.  It does not use any deferred all-marking, mesh, or module-category
comparison theorem.

The closure is

```text
characteristic-free ray and carrier structure
             │
             ├── exact finite fold obstructions ──→ completed-fold isolation
             │
             └── AR radical grades + Iyama realization ──→ kP finite
                                                               │
                         isolation + exact fold block + mild contour exactness
                                                               │
                                      A ≅ kP_Y and a normed ray basis
                                                               │
                                                  matrix-unit transport.
```

## 1. Contract coverage

For `k` algebraically closed of characteristic two and `A` basic, connected,
finite-dimensional and representation-finite, put `P=ray(A)`.

1. Claim 4 constructs one element for every nonzero ray and the primitive
   identities.  Its products are zero or exactly one basis element.  Endpoint
   uniseriality gives the asserted bases of all radical powers.
2. The carrier theorem gives the intrinsic critical completed-fold set
   `R(P)`.  The exact local invariant `κ=b−z` gives a unique zero/nonzero
   value at every member of `R(P)`, hence the subset `Y` of the given algebra.
3. The only changed primitive rule at a member of `Y` is
   `δβ=δrβ`; full isolation determines all nonzero contexts of that rule.
4. The complete local coordinate action sends `κ` to a nonzero scalar
   multiple of itself.  Hence `Y` is invariant under a fixed ray
   identification.  It is empty exactly when the multiplication table is the
   ordinary table of `P`, so `A≅kP` exactly when `Y=∅`.
5. Claim 5 decorates rectangular matrix units by the basic basis and proves
   the same statement for arbitrary algebras in the split Morita scope.

## 2. The two possible circularities do not occur

### Isolation is earlier than the basis

The completed-fold isolation proof uses the zero-detecting arrow lift, not a
multiplicative basis.  Every finite target algebra is obtained from a
divisor-closed ray set by the ray-ideal lifting theorem.  Its multiplication
table is proved by factor closure and a dimension equality.  Thus the finite
obstructions do not assume the conclusion which they are used to prove.

### Finite type of `kP` is earlier than normalization

Claim 3 does not identify `A` with `kP`.  It filters the projective corner of
`mod-A` by the full AR radical, proves that its associated graded corner is a
scalar twist of `kP`, removes that scalar by characteristic-free contour
exactness, and invokes the allowed finite Iyama realization.  Its induction
uses only smaller representation-finite algebra quotients and their ordinary
ray linearizations.  No characteristic-two normalization statement enters.

Consequently Claim 3 may be used to make `P` mild before scalar normalization
of the given algebra.

## 3. Local completeness and global independence

The fold calculation is local and exact.  For

```text
U=r²+b r³,                 δβ=zδrβ,
```

the effective base changes give

```text
(b,z) ↦ (b+d−2c,z+d).
```

Nonbase unit insertions into the complete return vanish: outside insertions
are killed by lateral isolation, while an internal inserted return gives
`r²rr²=0`.  After diagonal changes, in characteristic two the full coordinate
action is

```text
(b,z) ↦ ((b+D)/a,(z+D)/a),       a≠0.
```

Thus the zero/nonzero value of `κ=b−z` is intrinsic.  This argument is not the
global detector from the failed Claims 18--25 of the older normalization
thread.  It neither asserts nor needs exactness of that correction complex.

Global independence is supplied instead by geometry.  Completed fold
supports are disjoint.  Full isolation kills every external context of the
inserted loop.  The singular pairs are an arrow-disjoint matching: fold
changes alter only the selected seam, diamond corrections use private
bitransit arrows, and bridge corrections propagate through a path with at
most one fixed fold loop.  These three correction stages therefore preserve
one another.

## 4. Rewriting and scalar removal

After the three local stages, every ordinary nondeep carrier is literal and
all ray-zero adjacent pairs remain zero except the marked seams.  Every marked
rewrite inserts one loop.  Fold isolation confines a nonzero rewrite to one
fold support, and `δr²β=0` kills a second effective insertion.  Hence the
rewrite is terminating and determines the multiplication table of the given
algebra.

The remaining nonzero path ratios form a `k×`-valued contour function on the
ordinary ray category `P`.  The base loop of a completed fold is never an
exposed once-occurring arrow of an essential contour.  This remains true in
every quotient used by the constructive contour-exactness induction: a
surviving ray retains all of its factors and interlacing contexts.  The
coboundary may therefore be chosen with weight one on every fold loop.
Rescaling removes all path ratios without changing `δβ=δrβ`.  This yields the
normed ray basis and the isomorphism `A≅kP_Y`.

## 5. Exact computation boundary

The combined field-free certificate was rerun successfully with

```text
uv run python \
  experiments/multiplicative-basis-characteristic-two/\
  fold_isolation_certificate.py
```

It returned `fold_isolation_certificate PASS`.  The certified finite scope is:

```text
direct entrance, ea≠0:   target 11, 154 naturality equations, 16>15;
direct entrance, ea=0:   target 11, 225 naturality equations, 53>52;
terminal outside entry:  target 12, 222 naturality equations, 73>72;
lateral entry:           target 12, 237 naturality equations, 73>72;
the two affine four-star factor tables.
```

All word reductions, retractions, ranks, and dimension inequalities are over
the integers or Boolean finite data.  No coefficient field, QPA computation,
floating-point calculation, or search cutoff is part of the proof.  Claim 2
contains the human last-entrance and factor-closure argument proving that this
finite list is exhaustive.

## 6. Exclusions and deferred scope

No BGRS multiplicative-basis, normalization, penny-farthing isolation, or
form theorem is used.  The proof also avoids covering theory, Gabriel
openness, the Bongartz missing-length theorem, and the disputed
Bautista--Salmerón common-socle toggle.

The following remain deliberately unproved here:

- representation-finiteness of every abstract `kP_Z`;
- classification of all forms or `Aut(P)`-orbits;
- comparison of AR quivers or mesh categories;
- a deformed-mesh description in characteristic two.

None is a dependency of Claims 1--5.

## Canonical implications

- The narrowed characteristic-two campaign is complete at `proved/agent`.
- The result is ready to be reorganized for a paper addition; it is not yet
  `proved/owner-checked`.
- The parked all-support and mesh questions require new owner direction.
