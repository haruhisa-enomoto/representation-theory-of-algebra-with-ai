# Transfer principle for the repository homological conjectures

Date: 2026-08-11T22:17:52+09:00
Agent: codex

## Scope

This note evaluates the construction of arXiv:2608.09777v1 only as a source
of mechanisms for the ordinary finite-dimensional-algebra conjectures already
tracked in this repository.  It does not propose searching for further
pre-triangulated nontriangulated categories.

## What the construction actually contributes

The decisive innovation is not the preprojective algebra `Pi(A_5)` or the
particular module `M`.  It is a data-preserving coherence deformation:

1. choose a finite suspension orbit of indecomposables;
2. find an almost-vanishing radical endomorphism on that orbit;
3. extend it to a square-zero natural transformation `Delta` of the identity;
4. twist the Heller comparison by the unipotent unit `1+Delta`;
5. keep the additive category, suspension, and all `TR1--TR3` tests fixed;
6. detect the changed global coherence by one finite four-by-four boundary.

Thus the theorem separates local/additive data from the higher compatibility
that glues it.  The same underlying additive category and suspension support
both the genuine triangulation and the non-octahedral pre-triangulation; the
pathology is entirely in the chosen coherence.

## Direct-transfer obstruction

Every conjecture in the repository concerns an ordinary associative algebra
and its module, derived, or bimodule category.  The paper changes none of the
ordinary Hom or Ext groups of `Pi(A_5)`: it changes which exact periodic
sequences are declared distinguished on `proj Pi(A_5)`.  Consequently no
ordinary-algebra conjecture can be refuted merely by reusing the paper's
twisted Heller structure.

The missing step is an ordinary-algebra realization of the coherence twist.
That step is genuinely restrictive.  Stable module categories of
self-injective algebras and derived categories of ordinary algebras satisfy
the octahedral axiom, while the paper proves that its twisted structure does
not.  Hence the construction itself cannot be the stable or derived category
of the algebra needed for a repository counterexample.

An effective transfer must therefore deform the associative multiplication,
the minimal `A_infinity` structure, or the resolution-closing maps so that:

```text
the conjecture's low-order hypothesis is unchanged,
the global resolution/coherence conclusion changes,
and ordinary associativity still holds.
```

This is a blueprint, not yet a counterexample compiler.

## Ranking the repository targets

### 1. Periodicity Conjecture — closest match

For a twisted-periodic algebra,

```text
Omega^n_(A^e)(A) ~= _1 A_phi.
```

After a finite power, `phi` fixes the simple objects, but its outer class is
the monodromy preventing their periodicity operators from assembling into an
untwisted bimodule period.  This is the same local-versus-coherent separation
as in the Heller construction.

The precise counterexample target suggested by the paper is a
characteristic-zero self-injective algebra whose actual bimodule syzygy twist
is an infinite-order, preferably stably inner, unipotent automorphism.  Then
all simples—and in the stably inner case all stable modules—would be periodic,
while the algebra would not be periodic.  The paper supplies a categorical
model `1+Delta`, but not such a bimodule-syzygy realization.  In positive
characteristic the unipotent part has finite `p`-power order, so this exact
mechanism cannot evade the repository's positive-characteristic reduction.

### 2. Cartan determinant conjecture — concrete but failed first transfer

The analogous strategy is to preserve a determinant-`-1` Cartan matrix while
changing the relation or approximation maps that close a periodic relative
resolution.  The first exact test used the 31-dimensional negative
three-Kronecker atom.  All 128 binary switches of its seven closing binomials
remain flat with the same Cartan matrix, but every cell retains

```text
Omega^4(S) ~= Omega^2(S)^2.
```

Thus this lower-term deformation preserves rather than kills the defect.  See
the [exact computation record](../../../results/cartan-determinant-counterexample/three-kronecker-atom-relation-deformations-gf2.md).

### 3. Extension and tau-Hochschild conjectures — possible only after a new realization

An Extension counterexample would require a loop at a simple followed by a
finite final self-Ext return; a tau-Hochschild counterexample would require an
infinite simple-resolution tail invisible to every relevant Peirce component.
Both are global-tail phenomena that a higher-coherence deformation could in
principle change.

The paper's actual module package does not have either failure pattern.  Its
marked module is Ext-one-rigid but two-periodic, and the tested named-module
endomorphism generators have no required Hom-support gaps.  The Heller twist
does not change those facts.  A transfer would have to alter an ordinary
associative or `A_infinity` multiplication so that a resolution tail is
cancelled without merely moving the return to another module or Peirce block.

### 4. Boundedness and Yamagata dominant dimension — weak match

These targets need all-degree mutual Ext-orthogonality or arbitrarily long
rigidity at fixed rank.  The paper's finite two-periodic orbit gives neither:
the first return occurs immediately in degree two.  Orbit sums and added
kernels tested in the repository conserve the defect as cross-Ext, a new loop,
or an extra summand.  The construction offers no present rank-compression
mechanism.

## Working design rule

For a repository conjecture, the usable version of the paper's idea is:

```text
finite resolution orbit
  + nilpotent local deformation invisible to the hypothesis
  + an associative realization preserving the low-order invariant
  + a finite boundary certificate that the global tail changed.
```

The repeated obstruction is defect conservation: a local twist tends to move
the homological return into cross-Ext, a new kernel/simple, or another support
block.  A successful construction must make that defect contractible inside
the ordinary algebra, not merely relocate it.  This associative-realization
step is the main theoretical problem exposed by the attempted transfers.

## Canonical implications

- Treat Periodicity as the closest conceptual target for the unipotent orbit
  twist, with characteristic zero and actual bimodule-syzygy realization as
  the essential gates.
- Treat the paper as a higher-coherence design pattern, not as an ordinary
  algebra witness; its failure of `TR4` is precisely why direct transfer is
  unavailable.
- The first Cartan relation-deformation cube is closed negatively by an exact
  all-cell recurrence certificate.
