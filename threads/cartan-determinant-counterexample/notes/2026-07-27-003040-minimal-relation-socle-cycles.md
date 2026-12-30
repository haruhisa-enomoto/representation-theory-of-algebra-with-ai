# Minimal-relation socle cycles

Date: 2026-07-27T00:30:40+09:00

Agent: codex

Status: proved/agent (theorem); verified-computationally (the `GF(2)`
fixed-cover computation below)

## Outcome

The pure-quadratic recurrence in the former Claim 42 is a special case of an
exact minimal-relation criterion. A relation whose relation vector is both in
the socle and nonzero in the top of a second syzygy gives a split simple
summand. Directed cycles of these summands, kept separately on the right and
left module sides, force infinite global dimension.

The criterion can be computed by finite path-space linear algebra at a
prescribed Loewy cutoff. The maintained rank-two `GF(2)` funnel uses three
stages:

```text
pure quadratic
defining-relation section
full truncated ideal, including radical adjustments
```

On the maintained dimension-20 Presentation/QPA fixture, the general stages
close `31` of the `36` presentations formerly sent to QPA and leave five.

## The relation-socle criterion

Let `Q` be the ordinary quiver of a finite-dimensional split-basic algebra,
and let `A=kQ/I` be an admissible presentation. Thus, for the arrow ideal `R`
of `kQ`, one has

```text
R^N subseteq I subseteq R^2
```

for some `N`. Use left-to-right path multiplication. For a right vertex
simple `S_i`, the standard relation presentation identifies

```text
Omega^2(S_i) = e_i I / e_i R I
top Omega^2(S_i) = e_i I / e_i(RI+IR).
```

Fix vertices `i,j`. For `rho in e_i I e_j`, decompose by first arrows:

```text
rho = sum_(alpha:i->u) alpha rho_alpha.
```

Define `D^R_(i,j)` to be the subspace of all such `rho` for which

```text
rho_alpha beta in I
```

for every first arrow `alpha` and every arrow `beta` leaving `j`.

If the image of `D^R_(i,j)` in

```text
e_i I e_j / e_i(RI+IR)e_j
```

is nonzero, then

```text
S_j | Omega^2(S_i).
```

There is a left version. Decompose `rho` by last arrows and require every
compatible arrow multiple on the left to lie in `I`. A nonzero image gives

```text
_A S_i | Omega^2(_A S_j).
```

Thus a relation from `i` to `j` gives the right edge `i -> j` and the left
edge `j -> i`.

### Proof

The relation `rho` gives the vector

```text
v_rho = (class(rho_alpha))_alpha in Omega^2(S_i).
```

The defining products for `D^R_(i,j)` say exactly that every arrow kills
`v_rho` on the right, so `v_rho` lies in the `S_j`-part of the socle. Its
image in the displayed minimal-relation quotient is its image in
`top Omega^2(S_i)`. If that image is nonzero, the simple span of `v_rho` is
not contained in the radical. Choose a complement to its image in the
semisimple top and pull the complement back to `Omega^2(S_i)`; this splits the
simple span. The left assertion is the same argument for `A^op`.

More precisely, the image dimension of `D^R_(i,j)` in the minimal-relation
quotient is the multiplicity detected by the map

```text
soc Omega^2(S_i) -> top Omega^2(S_i)
```

in the `S_j` block. Searching all of `I`, rather than one chosen section of
minimal relations, therefore allows the radical adjustment that a fixed
defining lift can miss.

If `S_j | Omega^2(S_i)` and both projective dimensions are finite, then

```text
pd(S_j) <= pd(S_i)-2.
```

A directed cycle of these inequalities is impossible. Hence a loop or
directed cycle in the right recurrence graph forces infinite right global
dimension. The same holds for the left graph.

Right and left edges must not be combined. For example,

```text
k(0 -> 1 -> 2)/(path of length 2)
```

has global dimension two. Its one relation gives oppositely directed edges in
the right and left graphs; treating them as one graph would give a false
cycle.

## Exact Loewy-cutoff computation

Let `L` be an asserted Loewy length and work in

```text
B = kQ/(I+R^L).
```

Let `K_<L` be the exact defining ideal through degrees below `L`. Then the
relation and decomposable-relation spaces through the cutoff are

```text
K_<=L = K_<L + kQ_L,
D_<=L = R K_<L + K_<L R.
```

For each endpoint block and each module side, first- or last-arrow
deconcatenation defines a linear map from `K_<=L` to copies of the quotient
path space. Its kernel consists of relation vectors annihilated by the
radical. The image rank of that kernel in

```text
K_<=L / D_<=L
```

is the recurrence rank for that endpoint block. Degree-`L` components map to
zero because `R^L=0` in `B`.

This searches the full ideal and is complete for the relation-socle
criterion, including changes of a defining relation lift by `RI+IR`.

The cutoff is load-bearing. If `R^L` is not actually contained in `I`, the
calculation concerns `B`, not the original presentation. In a fixed Loewy
profile the exact safe conclusion is therefore

```text
the presentation does not realize the profile,
or its realization has infinite global dimension.
```

The maintained artifact records this disjunction explicitly.

## Maintained implementation

The reusable implementation is
`gf2_component_relation_socle_recurrence_certificate` in
`lib/cartan_rank_two/filtered.py`. The live presentation funnel reuses the
exact ideal basis and orthogonal complement already produced by
`filtered_ideal_class_space`; the artifact validator reconstructs both from
the serialized relations.

The optimized order is important:

```text
quadratic screen        all nongraded representatives
defining section        only quadratic residuals
full ideal              only section residuals
```

The certificate keeps right and left blocks separate, records polynomial
witnesses, labels whether a rank came from the defining section or the full
minimal-relation space, and states the cutoff assumption.

## Fixed-cover computation and QPA audit

The exact benchmark scope is

```text
field                    GF(2)
dimension                20
Cartan matrix             ((4,5),(5,6))
arrows                    (2,2)
radical layers            (2,2);(2,2);(2,2);(1,2);(1,1);(0,1)
Loewy length              7
filtered representatives 236
after positive grading     61
```

The screen partition is

```text
quadratic recurrence       25
new relation-socle         31
remaining for QPA           5
```

The full-ideal fallback contributes two of the `31` new closures. Each uses a
relation lift obtained by adding an element of `RI+IR`, exactly the case a
fixed defining section can miss.

The source-faithful QPA Rust engine through the Python `qpa` binding, package
version `0.1.0`, was run over `GF(2)` with right modules and the repository's
left-to-right path convention. As a bounded consistency check, all `31` new
closures were sent through the prior QPA funnel: `14` independently closed by
the completely reduced Saorín guard and `17` exceeded `G<=5`. There were no
bounded contradictions. A separate direct-summand audit of the `29`
defining-section closures reconstructed dimension `20`, admissibility, and
Loewy length `7`, and found every predicted simple in the corresponding right
or opposite second syzygy.

The maintained benchmark command was

```bash
/usr/bin/time -v tools/benchmark_cartan_hunt.sh optimized --workers 5
```

The exact new screen took `1.2069` seconds. Relative to the former optimized
implementation, presentations entering QPA fell from `36` to `5`, summed QPA
worker time fell from `46.96` to `36.34` seconds, QPA-stage wall time fell
from `41.24` to `37.80` seconds, and internal pipeline time fell from `51.90`
to `49.65` seconds. The external one-run wall measurements were effectively
flat (`60.37` versus `60.87` seconds), because the five survivors are the
expensive QPA cases.

Machine- and human-readable records are:

- `cartan-hunt-medium-theory-screen-benchmark.json`
- [`cartan-hunt-medium-theory-screen-benchmark.md`](../../../results/cartan-determinant-counterexample/cartan-hunt-medium-theory-screen-benchmark.md)

Validation:

```text
focused relation-socle tests   8 passed
full repository suite          330 passed, 18 subtests passed
QPA preflight                  passed
```

## Canonical implications

- Replace the former pure-quadratic Claim 42 by the full minimal-relation
  socle-cycle theorem.
- Retain the quadratic calculation as the first, inexpensive implementation
  stage rather than as a separate durable claim.
- The maintained Presentation/QPA fixture remains current: the five residual
  presentations still exercise expensive QPA work.
- The next theoretical target is the common structure of those five
  residuals, not another routine dimension or global-dimension box.
