# The folded seam forces Loewy length four

Date: 2026-08-25T20:48:50+09:00
Agent: codex
Status: proved/agent

## Result

Let `P` be the ray category of a basic finite-dimensional
representation-finite algebra over an algebraically closed field. Suppose a
nondeep essential contour has the order-two folded form supplied by claim 31:

```text
ρ²                 and                 u=βu′δ,         (131.1)
```

where `β` and `δ` are the first and last quiver arrows of the positive loop
path `u` at the base vertex. Then

```text
δβ=0,               ρ³≠0,               ρ⁴=0.         (131.2)
```

Thus the competing cycle cannot be traversed twice. In any linear lift, its
return has the complete form

```text
ũ=Aρ²+Bρ³,             A≠0.                              (131.3)
```

When `char(k)≠2`, a unit change of `ρ` and a rescaling of the return make
`ũ=ρ²`. In characteristic two, the only local alternatives are `ρ²` and
`ρ²+ρ³`.

This proves the seam zero-relation and the complete local scalar form. It
does not yet prove that the intermediate vertices of `u` are distinct, rule
out extra arrows on its support, or establish disjointness between two folded
contours.

## The affine `D̃₄` seam test

Assume for contradiction that the seam `δβ` is nonzero. At the base vertex
put two incoming arms labelled `ρ,δ` and two outgoing arms labelled `ρ,β`.
This is the mixed orientation of the affine `D̃₄` star.

Every path in the source survives:

```text
ρ²≠0,        ρβ≠0,        δρ≠0,        δβ≠0.          (131.4)
```

Indeed, the first is the contour ray. Nondeepness gives `ρ³≠0`; since
`u=ρ²` as a ray, both `ρu` and `uρ` represent `ρ³`. Their boundary subpaths
are `ρβ` and `δρ`. The fourth path is the contradictory assumption.

The source/sink cleaving criterion has exactly four possible failures:

```text
β factors on the left through ρ,       ρ factors on the left through β,
δ factors on the right through ρ,      ρ factors on the right through δ.
                                                            (131.5)
```

The first and third are impossible: `β` and `δ` are quiver arrows, whereas
`ρ` is radical and distinct from them. If `ρ=βη`, replace the first `ρ` in
`ρ²`; the new representative begins with `β`, and cancellation against
`u=βu′δ` properly interlaces the contour sides. Dually, `ρ=ηδ` gives a
representative ending in `δ` and the same contradiction.

Essentiality therefore excludes all four failures. The affine star is
cleaving, so its explicit projective-line family makes `P`
representation-infinite. This contradiction proves `δβ=0`.

The path `u²` contains the zero seam, hence `u²=0`. Since `u` and `ρ²`
represent the same nonzero ray, their squares agree as ray products, so
`ρ⁴=0`. The already used nondeepness gives `ρ³≠0`. This proves `(131.2)`.

## Scalar consequence

At the base corner, claim 14 gives `eAe≅k[ρ]/(ρ⁴)`. Any lift `ũ` of the
return ray differs from `ρ²` by a corner unit and therefore has exactly the
form `(131.3)`. Claim 10 now applies without any provisional truncation
hypothesis. Its square-completion calculation clears `B` when `2` is
invertible, while in characteristic two `B=0` and `B≠0` give respectively
the standard and marked cubic forms.

Thus the characteristic-two residue is not an imposed penny-farthing
parameter: it is forced intrinsically by the affine seam obstruction and the
failure of the gauge `c↦2c`.

## Exact finite and formal audits

The command

```text
uv run python \
  experiments/normalization-form-theory/affine_fork_cleaving_table.py
```

was rerun under Python 3.12.11 after adding the mixed-star orientation. Its
asserted `seam` output is exactly the four entries `(131.5)`.

The mixed affine source, its parameter family, and the transfer of a
Hom-bifunctor retraction to representation-infinite type are independently
formalized in

```text
formalization/cartan_determinant/CartanDeterminant/RepresentationTheory/
  ScalarPresentation/RoiterFigure13D.lean.
```

A fresh Lean 4.32.0 wrapper checked `family_indecomposable`,
`family_eq_of_iso`, and
`not_isRepresentationFinite_of_figure13DData`; all three report exactly

```text
[propext, Classical.choice, Quot.sound].
```

No penny-farthing structure or form theorem is used.

## Canonical implications

- Add the seam relation `δβ=0` to every order-two folded contour core.
- Replace the formerly conditional cubic calculation by the exact local
  standard/marked dichotomy for every such core.
- Keep support simplicity, extra-arrow exclusion, and disjointness open.
