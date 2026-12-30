# Simple-side endpoint powers collapse to two affine residues

Date: 2026-08-26T01:44:37+09:00
Agent: codex
Status: proved/agent

## Result

Let `P=ray(A)` for a basic finite-dimensional representation-finite algebra
over an algebraically closed field.  Consider a nondeep essential contour
between distinct objects `t` and `x`.  Suppose one side is BGRS-simple and
the other side, after proper contextual interlacement and orientation at its
controlling endpoint, has the form

```text
gρʳ,                         r≥1,                    (148.1)
```

where `g:t→x` is the full Hom generator, `ρ` generates the radical of the
corner at `x`, and `g` allows transit.  Then `(148.1)` is impossible.

Consequently every distinct-endpoint contour in the simple-side locus has
**two** simple sides.  After the bridge and folded alternatives have been
separated, this proves the first implication left open in `(147.4)`.  The
remaining local problem is now only the clean four-object window.

No BGRS contour-structure, diamond, or multiplicative-basis theorem is used.
The proof uses the independently reconstructed path-level endpoint reduction,
the common-cut theorem, and two explicit affine occurrence certificates.
All products below are written left-to-right.

## 1. Why a nonsimple second side has form `(148.1)`

The path-level theorem underlying claim 29 says that every nonempty nonzero
path which is neither simple nor deep is properly interlaced with a full Hom
generator carrying a positive radical-parameter power at one endpoint.  The
formal statement is

```text
CartanDeterminant.SplitBasicIdempotents.
  nonsimple_notDeep_interlaced_generatorPower.
```

A contour side of a nondeep essential contour is itself nondeep.  Hence, if
one side is simple and the other is not, the latter has the endpoint-power
form.  Choose the controlling endpoint supplied by the one-port theorem and
pass to the opposite category if necessary.  This gives `(148.1)` with `g`
transit.  Equal endpoints are the folded alternative, so the
distinct-endpoint simple-side problem is reduced exactly to `(148.1)`.

Write the simple side as

```text
u=aβ,
```

where `β:y→x` is its last quiver arrow and `a:t→y` is the preceding segment.
Here `y` is distinct from `t,x` by simplicity and essentiality.  Work in the
full three-object corner `M=P{t,y,x}`.  The full ray `g:t→x` is a relative
arrow: if it factored through `y`, the two contour sides would have the common
internal object `y`, contrary to claim 41.  The arrow `β` remains irreducible.
The segment `a` need not be one relative arrow.  Choose a stable
relative-quiver path for it; its intermediate occurrences merely subdivide
one linear arm in the affine diagrams below.  Such a path cannot pass through
`x`, again by claim 41.  Repeated labels cause no identification because an
occurrence diagram keeps its vertices distinct.

The contour relation in `M` is

```text
aβ=gρʳ.                                             (148.2)
```

Nondeepness and transit of `g` say that the next target layer survives:

```text
gρʳ⁺¹≠0.                                            (148.3)
```

In particular `ρ²≠0`.  Moreover `ρ` cannot factor through `y`: such a
representative would make both sides pass internally through `y`, again
contradicting claim 41.  There are now only two possibilities inside the
three-object corner: `ρ` factors through `t`, or it does not.

## 2. If `ρ` does not factor through `t`: affine `D̃₄`

In this case `ρ` is a relative loop in `M`.  The products

```text
ρ²,                 gρ,                 βρ
```

are all nonzero.  The first two follow from `(148.3)`, while

```text
aβρ=gρʳ⁺¹≠0
```

forces `βρ≠0`.

Kill `ρ³`, `gρ²`, `βρ²`, and all rays which are not factors of the retained
paths.  After contracting linear factor chains, the selected coefficient
skeleton has arrows

```text
a:t→y,       β:y→x,       g:t→x,       ρ:x→x
```

and one of the two presentations

```text
r=1:   aβ=gρ,       ρ³=gρ²=βρ²=0,
r≥2:   aβ=0,        ρ³=gρ²=βρ²=0.       (148.4)
```

The complement of the factor closure is an ideal: a morphism which does not
divide a retained path cannot be composed into one.  Linear factors which do
divide a retained path are not discarded; they subdivide an arm and are put
in the zero supplement of the coefficient projection below.

Now take five occurrence objects

```text
                         xᵗᵒᵖ
                           |
                           ρ
                           ↓
             t --g→      xᵐⁱᵈ      ←β-- y
                           |
                           ρ
                           ↓
                         xᵇᵒᵗ.
```

Their path category is an acyclic orientation of affine `D̃₄`.  Mapping the
four arrows as displayed gives a Hom-bifunctor split injection into either
coefficient skeleton `(148.4)`.  The exact coefficient projection is
integral.  It selects the twelve source Hom paths and satisfies all `65`
one-arrow left and right naturality equations in each of the two cases.

This projection extends over every uncontracted linear factor by zero.  The
source/sink criterion has exactly six checks: each of the three incoming
arms `g,β,ρ` must not factor through either of the other two.  They are
exhausted as follows.  The full ray `g` cannot factor through `ρ`, and a
factorization through `β` would pass through `y`; the quiver arrow `β` cannot
factor through either radical arm; `ρ` cannot factor through `β` by claim 41,
and factorization through `g` is precisely the second case below.  Thus the
actual factor-closed quotient, not merely its contracted skeleton, contains
the cleaving occurrence.  Subdividing a leaf arm of an affine tree also
leaves a representation-infinite tree, so no contraction is being used as a
representation-type inference.

Thus the quotient contains a cleaving affine `D̃₄` occurrence and is
representation-infinite, a contradiction.

## 3. If `ρ` factors through `t`: affine `D̃₅`

Choose a nonzero `c:x→t` in a factorization of `ρ`.  Since `ρ` is the first
corner-radical ray and `g` is the full `t→x` ray, endpoint-chain depth forces
the other factor to be `g`: transit writes it as `gρˢ`, while `cg=ρᵈ` for
some `d≥1`, and `ρ=cgρˢ` forces `1=d+s`.  After changing unit
representatives,

```text
ρ=cg.                                                (148.5)
```

Thus `d=1` and `s=0`; any positive endpoint factor on the `t→x` term would
put the product strictly below `ρ` in the corner chain.

Keep `a` as the actual preceding relative path, subdividing its occurrence
arm when necessary.  The five paths

```text
ca,            βc,            cg,            gc,            cgc
```

are nonzero.  Indeed,

```text
caβ=ρʳ⁺¹,
aβcg=gρʳ⁺¹,
cgcg=ρ²,
```

and `(148.3)` makes the right-hand sides nonzero.  Quotient by the ray `gcg`
and by all rays outside the factor closure of the five displayed paths.
Because `aβ=gρʳ` lies in the ideal generated by `gρ=gcg`, its contracted
coefficient skeleton has arrows

```text
a:t→y,       β:y→x,       g:t→x,       c:x→t
```

and relations

```text
aβ=0,                 gcg=0.              (148.6)
```

It has an occurrence functor from the path category

```text
       xˡᵉᶠᵗ --c→ tᵐⁱᵈ --a→ yˡᵉᶠᵗ
                       |
                       g
                       ↓
       yʳⁱᵍʰᵗ --β→ xᵐⁱᵈ --c→ tʳⁱᵍʰᵗ.
```

The underlying graph is affine `D̃₅`.  The five nonidentity composites in
the source map precisely to `ca,βc,cg,gc,cgc`, so none is killed.  Again an
integral coefficient projection gives a two-sided Hom-bifunctor retraction;
it selects the sixteen source Hom paths and satisfies all `116` one-arrow
naturality equations.

The source/sink criterion shows exactly what must be checked before this
projection is extended over uncontracted linear arms.  Its complete four
entries are

```text
a factors through g,           gc ∈ aM(y,t),
β factors through g,           cg ∈ M(x,y)β.          (148.7)
```

The first would make the relative path for `a` pass through `x`, contrary to
claim 41.  The third is impossible because `β` is a quiver arrow.  The fourth
makes the parameter path pass through `y`, again contradicting claim 41.  For
the second, write `gc=aη`.  Then

```text
g(cg)ʳ=(gc)ʳg
```

has a representative beginning with `a`; cancellation against the simple
side `aβ` and restoration of the common nonidentity prefix properly
interlaces the contour.  This contradicts essentiality.  The dual checks are
the same two statements read backwards.  Hence the projection extends and
the actual quotient contains a cleaving affine `D̃₅` occurrence.  It is
representation-infinite, another contradiction.

The two cases exhaust whether the first corner parameter factors through the
only remaining object `t`; factorization through `y` was already excluded by
the common-cut theorem.  This proves the endpoint-power exclusion.

## 4. Why the affine sources are infinite

No representation-type list is used.  For either acyclic affine tree put
weight two at its branching vertex or vertices and weight one at the four
leaves.  This is its positive null root `d`, so

```text
Σ_{arrows i→j} dᵢdⱼ = Σᵢ dᵢ².
```

The representation space at `d` therefore has the same dimension as its
base-change group, while every orbit has dimension at most one less because
common scalars stabilize every representation.  There are infinitely many
orbits over an algebraically closed field.  If there were only finitely many
indecomposables, there would be only finitely many direct-sum types at the
fixed vector `d`, a contradiction.

The Hom-bifunctor retractions transfer this infinite family by the split-unit
cleaving construction already used in claims 28, 31, 40, and 47.

## 5. Exact computation and formal audit

The reusable certificate is

```text
experiments/normalization-form-theory/simple_side_power_obstructions.py
```

and the exact command is

```text
uv run python \
  experiments/normalization-form-theory/simple_side_power_obstructions.py
```

It reports

```text
QPA {'field': 'GF(5)', 'dimensions': [10, 10, 18]}
loop-r=1 {'commutative_residue': True, 'target_dimension': 10,
          'source_hom_dimension': 12,
          'naturality_equations': 65, 'affine_vertices': 5,
          'cleaving_factorization_checks': 6}
loop-r>=2 {'commutative_residue': False, 'target_dimension': 10,
           'source_hom_dimension': 12,
           'naturality_equations': 65, 'affine_vertices': 5,
           'cleaving_factorization_checks': 6}
two-cycle {'target_dimension': 18, 'source_hom_dimension': 16,
           'naturality_equations': 116, 'affine_vertices': 6,
           'cleaving_factorization_checks': 4}
```

The normal-form, Cartan, and Hom-retraction calculations are integral and
therefore characteristic-free.  QPA over `GF(5)` independently checks the
three target dimensions.  Its Python binding passed the repository smoke
test using the source-faithful port at commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.

For the endpoint reduction, the command

```text
lake build \
  CartanDeterminant.RepresentationTheory.ScalarPresentation.BGRSLemma26
```

completed `3,466` jobs.  A scratch `#print axioms` audit of both the
path-level theorem and its contour-side specialization reported exactly

```text
[propext, Classical.choice, Quot.sound].
```

## Literature comparison

Bongartz's later paper *On mild contours in ray categories* explicitly
recasts the contour structure theorem as the failure of one obvious affine
`D̃₅` diagram and its descendants, rather than a finite-type list; see the
versioned arXiv source `1201.1434v2`, lines 220--267.  That observation
suggested the occurrence-first organization above.  No theorem from that
paper is an input: the two residues, their completeness in the present
three-object corner, and both Hom retractions are proved here.

## Canonical implications

- Admit the simple-side endpoint-power exclusion.
- Every distinct-endpoint simple-side contour has two simple, internally
  disjoint arms (disjointness is claim 41).
- The only remaining implication in `(147.4)` is the clean four-object
  diamond window; claim 47 will then force both arms to have length two.
