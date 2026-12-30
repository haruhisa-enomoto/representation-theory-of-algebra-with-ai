# Complete finite delegation and the repaired zero-product source

Date: 2026-08-29T09:24:39+09:00
Agent: Codex

## Status

The corrected zero-product occurrence below is `proved/agent`.  The complete
bounded diagram certificate is `verified-computationally` for the exact scope
listed below.  The arbitrary-target reductions and the nine terminal
nonfactorization types remain human mathematics.

This note corrects a genuine flaw in the current manuscript.  The old
zero-product source in Lemma 4.2 used two occurrence arrows with the same image
`mu:b->c` and the same target occurrence.  The ambient identity of `b` then
violates naturality of coefficient projection.  Repeated occurrence objects
are allowed, but that particular branch cannot be omitted as functorial.

## Repaired source for Lemma 4.2

Use the following seven occurrence objects and six arrows, with products read
from left to right:

```text
u -nu-> up,  u -t-> c,  l -mu-> c,
c -nu-> r,   c -t-> d,  ld -mu-> d.
```

The objects `u,c,d` map to the ambient object `c`; `up,r` map to `a`; and
`l,ld` map to `b`.  Impose only the relation on

```text
l -mu-> c -nu-> r,
```

whose image is the literal equality `mu nu=0`.

Assume, as in the zero-product part of Lemma 4.2, that `mu` and `nu` are full
Hom generators, only the target controls `mu`, only the source controls `nu`,
and

```text
mu t^2 != 0 != t^2 nu,    mu nu=0.
```

Then `mu t`, `t^2`, and `t nu` are nonzero, so every source path not killed by
the displayed relation has nonzero image.  The source has 16 Hom-basis paths,
including identities, and each source Hom-space has dimension at most one.

The maximal-branch criterion gives ten occurrence-directed tests, grouped
into the following eight target-label types:

```text
left:  nu through t,  t through nu,  t nu through nu,  t^2 through nu;
right: mu through t,  mu t through mu, t through mu,    t^2 through mu.
```

None compares a ray with an identical target label.  The two full-ray tests
`nu through t` and `mu through t` are impossible because they would put a full
generator in a proper layer.  The endpoint inclusions already proved in the
lemma give

```text
rad End(b) mu  subset mu t^2 End(c),
nu rad End(a)  subset End(c) t^2 nu.
```

After `mu nu` has been made literally zero, associativity strengthens the two
reverse-Hom inclusions to

```text
A(c,b) mu subset (t^3),
nu A(a,c) subset (t^3).
```

The first pair excludes `mu t through mu` and `t nu through nu`; the second
pair excludes the four tests with subject `t` or `t^2`.  Thus the coefficient
projection is a natural two-variable Hom retraction.

Give `c` dimension 3, give `u,d` dimension 2, and give the four leaves
dimension 1.  The six arrow matrices have total dimension 22.  The one
relation is a scalar equation, hence the representation variety has dimension
at least 21.  The base-change group has dimension 21 and common scalars act
trivially, so every orbit has dimension at most 20.  There are infinitely many
orbits of this dimension vector.  The source is representation-infinite, and
the Hom retraction contradicts representation-finiteness of the target.  This
repairs the zero-product part of Lemma 4.2.

## Complete finite diagram certificate

The tracked program is

[local-obstruction-certificate](../../../experiments/multiplicative-basis-away-from-two/local-obstruction-certificate/README.md).
It checks the full bounded diagram-exhaustion layer identified in Sections 4,
6, and 7:

- 26 fixed tree occurrences;
- 182 occurrence-directed branch tests and 175 target-label signatures;
- 22 retained conclusion alternatives and 160 terminal-hypothesis
  occurrences, partitioned into nine conceptual types;
- 24 hereditary affine null roots and two relation-bearing source path/orbit
  calculations;
- all 92 directions in ten fixed crowns or separated cycles, including 84
  typed rewrite/cancellation proof DAGs and eight direct graph directions;
- all six fold-supplement pairs and all sixteen diamond-endpoint supplements;
- all paths and branch tests in the final eight-object source; and
- the existing four-object presentation, supplementary-arrow, long-arm,
  overlap, and 210 third-diamond checks.

The calculation uses standard Python only: finite words and graphs, exact
integer or rational arithmetic, and zero/one coefficient equations.  It has no
coefficient field, QPA call, floating-point calculation, or coverage cutoff.

## Human/computer boundary

The program completely delegates finite exhaustion, not arbitrary-target
structure.  The human proof must still establish:

1. reduction from an arbitrary contour to a fixed occurrence;
2. survival of the displayed paths in the chosen quotient;
3. the terminal instances of relative-arrow splitting, proper endpoint
   layers, interlacing, endpoint valuation, forbidden endpoint factorization,
   zero or nilpotence, excluded extra arrows, prior local exclusions, and
   singular/contour cross-factorization; and
4. the two genuinely unbounded uniform families (directed bridge cycles and a
   bridge path joining two fold bases).

Given these human inputs, every local branch, crown comparison, supplementary
edge, and finite overlap in the declared scope is generated and checked.  No
uncounted finite diagram case remains behind prose such as "the remaining
possibilities are".

## Reproducibility

The successful run used Python 3.12.11:

```text
uv run python experiments/multiplicative-basis-away-from-two/local-obstruction-certificate/certificate.py
```

Its final line is

```text
complete_finite_local_delegation PASS
```

The complete summary is recorded in
[the computation result](../../../results/multiplicative-basis-away-from-two/local-obstruction-certificate-2026-08-29.md).

## Canonical implications

- The old zero-product occurrence in the manuscript must not be used.  It is
  replaced by the seven-object source proved above.
- The normed multiplicative-basis theorem remains `proved/agent`: the gap has
  a replacement proof, but the manuscript is not paper-ready until that
  replacement and the enlarged certificate boundary are integrated.
- The bounded local diagram layer is no longer a pilot or feasibility claim;
  it has a complete tracked certificate with an explicit human/computer
  interface.
