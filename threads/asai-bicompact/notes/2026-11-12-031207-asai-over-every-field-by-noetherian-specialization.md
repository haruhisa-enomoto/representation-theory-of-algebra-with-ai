# Asai's conjecture over every field by Noetherian specialization

Date: 2026-11-12T03:12:07+09:00
Agent: Pi, session `pi-asai-imperfect-20261112`
Status: proved/agent; not independently audited and not owner-checked

> Audit correction (2026-11-12): the full-resolution proof below fails.
> Its relative product projection need not be flat or open, even under its
> split-basic model hypotheses. The theorem and uniform-bound corollary are
> withdrawn as established results. See the [independent audit](2026-11-12-031559-audit-rejects-noetherian-specialization.md).
> The original argument and constructing-agent status above are preserved
> as historical provenance; general Asai remains open.

## Result

**Theorem (Asai's conjecture).** Let `A` be a finite-dimensional algebra over
an arbitrary field. Every bicompact torsion class in `mod A` is functorially
finite.

The proof combines three existing inputs with a new specialization over a
Noetherian mixed-characteristic base:

1. finite detection for a fixed algebra, using open product projections;
2. Asai's arbitrary-field numerical-disjointness criterion;
3. the theorem for fields algebraic over a finite field.

The new point is to apply the finite-subcover argument to the entire parameter
scheme over a finitely generated `Z`-algebra, rather than only to its generic
fibre. This specializes a hypothetical counterexample to a finite field and
therefore rules it out. In particular, the theorem covers characteristic zero,
`F_3(t)`, and fields of arbitrary positive transcendence degree, with no
heredity or representation-type restriction.

**Corollary (uniform detection).** For every `d,m,n`, there is an existential
bound `h(d,m,n)` with the following property. For every split basic algebra of
dimension at most `d` over an algebraically closed field and generators of
dimensions at most `m,n`, if `Hom(M,N)=0` and a nonzero common Hom-orthogonal
module exists, then one exists of dimension at most `h(d,m,n)`. Equivalently,
the bicompact-pair locus is constructible on the finite-type `Z`-parameter
schemes of Claim 13. This follows from the theorem and the equivalence already
recorded in Claim 13; it does not supply an explicit formula for `h`.

## 1. Finite detection over a Noetherian base

Let `R` be a Noetherian commutative ring and let `A_R` be a finite free
`R`-algebra with a fixed free basis adapted to a system of orthogonal
idempotents and the radical blocks `J_(ij)=e_i J e_j`. Assume that a fixed
power `J^s` vanishes. Thus every field fibre is split basic with the same
semisimple quotient: its quotient by the specialized nilpotent ideal `J` is a
product of copies of the field. In particular the chosen idempotents remain
primitive and dimension vectors retain their usual `K_0` interpretation. For a
dimension vector `d`, write `Rep_A(d)` for the affine `R`-scheme of
`A_R`-module structures with the prescribed vertex dimensions. Fix dimension
vectors `m,n` and put

```text
P_R = Rep_A(m) x_R Rep_A(n).
```

This is a Noetherian scheme, since it is of finite type over `R`.

For each nonzero dimension vector `d`, let `E_(d,R)` be the open subset of

```text
P_R x_R Rep_A(d)
```

defined by

```text
Hom(M,X)=0=Hom(X,N).
```

These conditions are open because the Hom spaces are kernels of matrices of
regular functions, so their vanishing is a maximal-rank condition. The product
projection to `P_R` is flat and of finite presentation. Hence its restriction
to the open subset `E_(d,R)` has open image `O_(d,R)`; flat morphisms locally
of finite presentation are open (Stacks Tag
[01UA](https://stacks.math.columbia.edu/tag/01UA)).

Over every geometric point of `P_R`, membership in `O_(d,R)` says precisely
that there is a nonzero module `X` of dimension vector `d` satisfying the two
Hom vanishings. Indeed, the fibre over that point is nonempty exactly when the
point lies in the image, and a nonempty finite-type scheme over an
algebraically closed field has a rational point.

Consider the open set

```text
O_R = union_(d != 0) O_(d,R).
```

A subset of a Noetherian topological space is quasi-compact (Stacks Tag
[04ZA](https://stacks.math.columbia.edu/tag/04ZA)). Thus finitely many `d`
already cover `O_R`. This finite subcover is valid over the whole base `R`,
not merely over one generic fibre.

Similarly, let `Q_(d,R)` be the open image in `P_R` of the locus of
`(M,N,U,V)` for which `U,V` both have dimension vector `d` and

```text
Hom(U,N)=0=Hom(M,V).
```

The union `Q_R` of the `Q_(d,R)` is again a finite union by Noetherian
quasi-compactness. Over a geometric point, `Q_R` detects a numerical overlap
between the two generated classes.

Let `H_(0,R)` be the open subset `Hom(M,N)=0` of `P_R`, and define

```text
B_R = H_(0,R) minus O_R,
Z_R = B_R intersect Q_R.
```

Both are locally closed subsets of `P_R`.

The common-orthogonal criterion gives, over every geometric fibre,

```text
B_R = {(M,N) : (T(M),F(N)) is a bicompact torsion pair}.        (1)
```

For the forward direction, torsion-pair orthogonality excludes a common
orthogonal. Conversely, `F(N)` is contained in `M^perp`. For `X` in `M^perp`,
its torsion submodule for `(^perp N,F(N))` is a common orthogonal and hence
vanishes, so `X` lies in `F(N)`. Thus `F(N)=M^perp`, and taking left
perpendiculars gives `T(M)=^perp N`.

On `B_R`, membership in `Q_R` says that the torsion and torsion-free halves
contain modules with the same dimension vector. Over a split basic algebra on
a geometric fibre, this is equality in `K_0(mod A)`. Asai's
`Thm_bicpt_num_dis`, valid over arbitrary fields, says that a bicompact
torsion class is functorially finite exactly when it is numerically disjoint.
Consequently, on every geometric fibre,

```text
Z_R = {bicompact but not functorially finite pairs}.              (2)
```

Equations (1) and (2), including the two finite covers, hold uniformly in the
characteristic of the residue field.

## 2. Spreading out a hypothetical counterexample

Suppose Asai's conjecture fails over some field. Algebraic scalar extension
preserves bicompactness and reflects functorial finiteness (Claim 5), and
Morita equivalence preserves both properties. We may therefore take a
counterexample `(M,N)` over a split basic algebra `A` of finite dimension over
an algebraically closed field `K`. Let `m,n` be its two generator dimension
vectors.

Choose a `K`-basis of `A` consisting of the vertex idempotents and bases of
the radical blocks `e_i(rad A)e_j`. Choose a finitely generated `Z`-subalgebra
`R` of `K` containing all multiplication coefficients in this basis. The
`R`-span is a finite free model `A_R`; a fixed power of its radical-block
ideal vanishes because the same relation already holds over `K`. Every field
fibre is therefore split basic with the same semisimple quotient, as required
in Section 1. It is not necessary to descend the particular modules `M,N`.

Apply Section 1 to this `A_R,m,n`. The given counterexample supplies a
`K`-point of `Z_R`, so `Z_R` is nonempty. Give it its reduced locally closed
scheme structure. It is a nonempty scheme of finite type over `Z`.

Every nonempty finite-type `Z`-scheme has a closed point whose residue field
is finite. Equivalently, finite-type algebras over the Jacobson ring `Z` are
Jacobson, and residue fields at their closed points are finite; see the
Jacobson-ring discussion in Stacks
[Section 10.35](https://stacks.math.columbia.edu/tag/00FZ). Choose such a
closed point of `Z_R`, and pass to the algebraic closure `F` of its finite
residue field.

By (1), the resulting pair over `A_F` is bicompact. By (2), it is not
functorially finite. But `F` is algebraic over a finite field, so the
finite-field Asai theorem (Claim 3) says that its torsion class is functorially
finite. This contradiction proves the theorem.

The argument uses the finite-field and algebraic-extension part of Claim 3,
which has passed an independent agent audit. It does not need the separate
corollary for arbitrary scalar extensions of finite-field-defined algebras.

## 3. Why this specializes when varying-algebra projections do not

The relative witness projection with the algebra allowed to vary need not be
flat or open, as the existing flat-family example shows. Here the algebra
`A_R` is fixed over `R`, so each witness scheme is literally an open subset of
a product with `P_R`, and the product projection is flat and open.

It is also essential to take the finite subcover over `R`. If one used only a
finite cover over `K`, a specialized pair could acquire a common-orthogonal
witness outside the selected dimensions and cease to be bicompact. Noetherian
quasi-compactness of `P_R` prevents this problem: the same finite collection
of witness dimensions covers every geometric special fibre. The closed point
therefore specializes the entire counterexample condition `Z_R`, not just a
finite approximation to it.

Finally, the closed-point argument requires only nonemptiness of `Z_R`; the
original generator matrices need not have coefficients in `R`.

## 4. Evidence and canonical implications

Checked inputs:

- [Finite detection and fixed-algebra specialization](../brick-semibrick-bicompact/notes/2026-09-08-105138-bounded-generators-and-finite-bicompact-detection.md),
  whose open-projection argument is extended here from a field to a
  Noetherian base;
- [Finite-field Asai and its algebraic-extension scope](../brick-semibrick-bicompact/notes/2026-11-11-001234-finite-field-asai-by-matrix-evaluation.md)
  and its [independent audit](../brick-semibrick-bicompact/notes/2026-11-11-003616-independent-audit-of-finite-field-asai.md);
- Asai, arXiv:2604.04505v2,
  `references/items/arxiv/2604.04505v2/source/bicompact_tors4_arXiv2.tex`,
  lines 956--1086: numerical disjointness and `Thm_bicpt_num_dis` over an
  arbitrary field;
- [Bounded silting certificates and uniform detection](../brick-semibrick-bicompact/notes/2026-11-11-003725-bounded-silting-certificates-and-uniform-bicompact-detection.md)
  for the equivalence yielding the corollary.

A forward-citation lookup for arXiv:2604.04505v2 on November 12 completed on
both Semantic Scholar and OpenAlex. Its five returned citing works were checked
in targeted local-source searches and did not settle the general conjecture.
This is not an exhaustive novelty guarantee.

Canonical consequences:

- Asai's conjecture is resolved at `proved/agent` over every field and for
  every finite-dimensional algebra. It is not independently audited or
  owner-checked.
- The uniform common-orthogonal bound and constructibility statements of
  Claim 13 become unconditional at the same evidence level.
- This includes the requested characteristic-zero and `F_3(t)` directions and
  subsumes the earlier special-class positive results, while retaining their
  independent proof mechanisms as evidence.
- The other brick-network conjectures are not settled by this theorem alone.

No QPA computation was used and no `data/` files were produced.
