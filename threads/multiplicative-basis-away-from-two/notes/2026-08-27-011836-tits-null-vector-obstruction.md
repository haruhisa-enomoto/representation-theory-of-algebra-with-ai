# Integral Tits vectors certify infinite hereditary sources

Date: 2026-08-27T01:18:36+09:00
Agent: codex

## Statement

Let `Q` be a finite connected acyclic quiver and let `d=(d_x)` be a nonzero
dimension vector with every `d_x≥0` and connected positive support.  Put

```text
q_Q(d)=Σ_x d_x² - Σ_{a:x→y} d_x d_y.                    (1.1)
```

If `q_Q(d)≤0`, then the path algebra `kQ` is
representation-infinite.  The pair `(Q,d)` is therefore a short exact
certificate that an acyclic source category used in a Hom-retraction
argument is representation-infinite.

This criterion does not classify finite-type quivers and does not appeal to
the Dynkin or affine lists.  For a displayed affine tree, one merely records
its familiar positive integral null vector and checks the one equality
`q_Q(d)=0`.

## Proof

The affine space of representations of `Q` of dimension vector `d` is

```text
Rep(Q,d)=∏_{a:x→y} Mat_{d_y×d_x}(k),
```

so

```text
dim Rep(Q,d)=Σ_{a:x→y}d_xd_y.                            (2.1)
```

The base-change group

```text
G_d=∏_x GL_{d_x}(k)
```

has dimension `Σ_xd_x²`, and its orbits are exactly the isomorphism classes
of representations of dimension `d`.  The simultaneous scalar matrices on
the connected positive support fix every representation.  Hence every orbit
has dimension at most

```text
Σ_xd_x²-1.                                              (2.2)
```

We use only the following elementary affine-dimension fact: a finite union
of constructible subsets, each of dimension at most `m`, has dimension at
most `m`.  It follows, for example, by taking Zariski closures and using that
the coordinate ring of an irreducible affine space has transcendence degree
equal to its dimension.

If there were only finitely many isomorphism classes of representations of
dimension `d`, then `Rep(Q,d)` would be a finite union of orbits.  Equations
`(2.1)` and `(2.2)` would give

```text
Σ_a d_s(a)d_t(a) ≤ Σ_x d_x²-1,
```

or `q_Q(d)≥1`, contrary to the hypothesis.  Thus there are infinitely many
isomorphism classes of representations of dimension `d`.

Finally, if `kQ` had only finitely many indecomposable modules, a fixed
dimension vector could be written as a sum of their dimension vectors in
only finitely many ways, with bounded multiplicities.  Krull--Schmidt would
then give only finitely many modules of dimension `d`, a contradiction. ∎

## Certificate use

For a finite occurrence `F:kQ→A`, the complete infinite-type certificate now
has two independent parts:

```text
1. an integral vector d with q_Q(d)≤0;
2. a natural two-variable Hom retraction for F.
```

Claim 4 transfers the contradiction.  The second part remains the genuinely
representation-theoretic local check; this note removes any need to cite an
affine-quiver classification or to write a separate module family for each
orientation.

The old cycle and four-star witnesses of Claim 3 remain useful because they
are even more explicit.  The present criterion additionally handles the
trivalent affine trees which occur in transit and contour carriers.

## Canonical implications

- Any later acyclic occurrence may certify its infinite source by one
  integral Tits-vector calculation.
- Trivalent affine-tree sources no longer require a classification theorem
  or a bespoke one-parameter module construction.
- The only local work left for such a source is the Hom-retraction or
  equivalent split-transfer certificate.
