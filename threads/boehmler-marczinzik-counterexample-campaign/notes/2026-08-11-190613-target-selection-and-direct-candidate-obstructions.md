# Target selection and the two direct candidate obstructions

Date: 2026-08-11T19:06:13+09:00
Agent: codex

## Selected target

The first exact campaign target is Marczinzik--Owens, *Cluster tilting
modules for local algebras*, arXiv:2505.12915v1, Conjecture 2.1 in the
published numbering.  In the paper's standing convention, algebras are
finite-dimensional over a field, modules are finitely generated right
modules, and a local algebra is split (`A/rad(A) = K`); see TeX lines
171--173 and 197--200.  The conjecture itself is at TeX lines 351--353:

> If a local commutative algebra `A` has an `n`-cluster tilting module, then
> `n=1` and `A` is isomorphic to `K[x]/(x^m)` for some `m>=1`.

The paper defines `n`-cluster tilting at lines 172--173 and records the
higher Auslander correspondence, in the generator-cogenerator form needed
below, at lines 179--187.

### Current-status audit

The local catalog contained arXiv:2505.12915v1 before discovery began.  On
2026-08-11, exact-statement and conceptual searches for commutative local
algebras with nontrivial cluster-tilting modules found no proof or
counterexample.  The June 2026 open-access journal version is
Marczinzik--Owens, *Journal of Computational Algebra* **18** (2026), 100046,
DOI 10.1016/j.jaca.2026.100046; its current landing page still describes the
paper as discussing conjectures and reports no citing article.  René
Marczinzik's current publication list likewise lists this paper but no
resolution of the commutative-local conjecture.  Thus the campaign records
the target as `open` as of 2026-08-11.  This is a current-status audit, not a
priority claim.

## Why the new preprint gives two immediate candidates

For a generator-cogenerator `G` over a non-semisimple ring-indecomposable
algebra `R`, the higher Auslander correspondence says that `G` is
`n`-cluster tilting when

```text
gldim End_R(G) <= n+1 <= domdim End_R(G).
```

The two checked constructions from Böhmler--Marczinzik,
arXiv:2608.09701v1, therefore give natural finite tests.

1. For the Section 2 commutative non-Gorenstein local algebra over `GF(101)`,
   put `G_2=R+DR`.  The imported computation
   `Ext_R^1(DR,R)=0`, together with projectivity of `R` and injectivity of
   `DR`, makes every degree-one self-Ext between the summands vanish.  Hence
   Müller's formula gives `domdim End_R(G_2)>=3`; global dimension at most
   three would make `G_2` 2-cluster tilting.
2. For the Section 3 commutative local symmetric algebra over `GF(2)`, put
   `G_3=R+M`.  The imported dimensions
   `Ext_R^1(M,M)=Ext_R^2(M,M)=0` and
   `dim Ext_R^3(M,M)=404` give
   `domdim End_R(G_3)=4`; global dimension four would make `G_3`
   3-cluster tilting.

Both algebras are split local, and the stated sums contain the unique
indecomposable projective and unique indecomposable injective, so they are
generator-cogenerators.

## Exact QPA computations

The `qpa` preflight passed before these computations.  The engine was the
Python `qpa` package version 0.1.0, with right modules and the paper's exact
v1 presentations (TeX SHA-256
`f392d335883016ee8ea07323a5ad867167f03fca82b3fc4454c313baf8e4ee3f`).

### Section 3 candidate

Over `GF(2)`, QPA returned

```text
dim R = 30,              dim M = 31,
(dim Ext^1,Ext^2,Ext^3)(M,M) = (0,0,404),
dim End_R(R+M) = 139.
```

The exact basic endomorphism-quiver conversion closed its relation search at
path length four.  Its quiver has 42 arrows: 6 loops at the `R` vertex, 30
loops at the `M` vertex, 2 arrows `R -> M`, and 4 arrows `M -> R`.

A loop is a nonzero `Ext^1_B(S,S)` for the corresponding simple `B`-module.
Han, arXiv:1309.0304v3, TeX lines 904--910, proves for a finite-dimensional
elementary algebra that finite-dimensionality of the Yoneda algebra of a
simple forces its first self-Ext to vanish.  Therefore a loop forces that
simple to have infinite projective dimension.  It follows that

```text
gldim End_R(R+M) = infinity.
```

Thus `G_3` is not 3-cluster tilting.

### Section 2 candidate

Over `GF(101)`, QPA returned

```text
dim R = dim DR = 48,     R is not self-injective,
dim Ext_R^1(DR,R) = 0,   dim End_R(R+DR) = 193.
```

With the summands ordered `(R,DR)`, the four exact Hom-space dimensions give
the Cartan matrix

```text
C = [[48,48],
     [49,48]],            det(C) = -48.
```

If a finite-dimensional algebra has finite global dimension, every simple
has a finite projective resolution.  The simple classes are then integral
linear combinations of the indecomposable-projective classes in `K_0`, so
its Cartan matrix is invertible over the integers and has determinant `+1`
or `-1`.  Since `-48` is not a unit,

```text
gldim End_R(R+DR) = infinity.
```

Thus `G_2` is not 2-cluster tilting.  An additional exact QPA computation of
the endomorphism quiver found 12 arrows, all crossing between the two
vertices (2 one way and 10 the other), and no loops.  This shows why the
Cartan test, rather than the no-loop test, is decisive here.

## Consequence and next construction

The two most direct candidates from arXiv:2608.09701v1 are closed, so this
note is not a counterexample and does not resolve the campaign.  The Section
2 candidate remains structurally promising: unlike Section 3 its
endomorphism quiver has no loop, and the obstruction is specifically the
large Cartan determinant.  The next paper-derived construction is therefore
to imitate Marczinzik--Owens' successful recipe and close the orbit of `DR`
under `tau_2 = tau Omega`, adding the intermediate translates before testing
the resulting generator-cogenerator.

## Reproduction

The durable program is
[`probe_cluster_candidates.py`](../../../experiments/boehmler-marczinzik-counterexample-campaign/probe_cluster_candidates.py).
From the repository root, the direct tests are regenerated by

```text
uv run python experiments/boehmler-marczinzik-counterexample-campaign/probe_cluster_candidates.py section2-direct --output data/boehmler-marczinzik-counterexample-campaign/section2-direct.json
uv run python experiments/boehmler-marczinzik-counterexample-campaign/probe_cluster_candidates.py section3-direct --output data/boehmler-marczinzik-counterexample-campaign/section3-direct.json
```

The computations are deterministic and use no random seed.  The Section 3
quiver conversion computes the exact radical/radical-square quotient before
its deliberately bounded relation search; completeness of relations is not
used by the loop obstruction.

## Canonical implications

- The Marczinzik--Owens commutative-local cluster-tilting conjecture is the
  first exact target of the active campaign, with open status audited through
  2026-08-11.
- Neither bare sum `R+DR` from Section 2 nor bare sum `R+M` from Section 3 of
  arXiv:2608.09701v1 is cluster tilting.
- Further work on this target should add orbit or approximation summands; it
  should not repeat either two-summand endomorphism-algebra test.
