# The two long-arm diamond overlaps have short exact certificates

Date: 2026-08-26T01:02:26+09:00
Agent: codex
Status: proved/agent for the two explicit residues; structural extraction from
an arbitrary simple-side contour remains open

## Purpose

Once a simple-side contour has the same four-object local window at every
pair of interior points, only one question remains: can either of its two arms
have more than one interior vertex?  The classical proof answers this with
two hand-checked cleaving diagrams.  Here both diagrams are replaced by exact
finite certificates and a short human explanation.

The result proved in this note is deliberately separated from the still-open
window theorem.  It proves that the two explicit overlap residues are
representation-infinite and therefore cannot occur in a representation-finite
category.  It does not yet prove that every simple-side contour supplies one
of these residues.

All products are written left-to-right.

## 1. A directed arm of length at least three

Define `K₁` on objects `t,y,x,z₁,z₂` with arrows

```text
t ⇄ y ⇄ x,             t --g→ z₁ --r→ z₂ --d→ x,
```

where the returning arrows are `k:y→t` and `l:x→y`, and relations

```text
ab=0,          grd=0,          lk=0,          bl=ka.             (147.1)
```

The completed integral rewrite system adds `aka=0` and `kak=0`; it has 25
normal paths.

Let `C₁` be the eight-occurrence category

```text
                         y₀
                       ↗     ↖
                     a         l
                   t₀           x₀
                    ↑           ↑
                    k           b
                     \         /
                          m

                   t₀ --g→ z₁ˡ --r→ z₂ˡ
                   z₁ʳ --r→ z₂ʳ --d→ x₀,
```

with the single commutativity relation `bl=ka` from `m` to `y₀`.  The evident
functor `C₁→K₁` maps the two copies of each `zᵢ` to `zᵢ`.

The integral coefficient calculation constructs a two-sided retraction of

```text
Hom(C₁) → Hom(K₁)(F−,F−).
```

It checks all 120 one-arrow left and right naturality equations.  Thus the
functor is cleaving.

There is also a one-line proof that `C₁` is representation-infinite.  On the
vertices

```text
(m,t₀,y₀,x₀,z₁ˡ,z₂ˡ,z₁ʳ,z₂ʳ)
```

take dimension vector

```text
(2,3,2,3,2,1,1,2).                                      (147.2)
```

The base-change group has dimension 36.  The eight arrow matrices have total
dimension 40, and the one matrix commutativity relation contributes at most
`2·2=4` scalar equations.  Therefore the representation variety has dimension
at least 36, while every orbit has dimension at most 35 because scalar
automorphisms stabilize every point.  Over an algebraically closed field it
has infinitely many orbits.  Hence `C₁`, and therefore `K₁`, is
representation-infinite.

## 2. A returning arm of length at least three

Define `K₂` on objects `t,y₁,y₂,x,z` with arrows

```text
t --a→ y₁ --r→ y₂ --b→ x,       t --g→ z --d→ x,
y₂ --k→ t,                       x --l→ y₁,
```

and relations

```text
gd=0,          arb=0,          bl=ka,          lrk=0.             (147.3)
```

Its completed integral rewrite system adds `blrb=0` and `lrbl=0` and has 28
normal paths.

The six-occurrence source has arrows

```text
             y₁ˡ --r→ y₂ --b→ x --l→ y₁ʳ
                         |       ↑
                        kg       d
                         ↓       |
                       zᵒᵘᵗ     zⁱⁿ.
```

Its underlying graph is affine `D̃₅`: the two central vertices `y₂,x` have
null-root weight two and the four leaves have weight one.  Every proper
principal Cartan submatrix is positive definite.  The same integral
coefficient construction checks all 73 one-arrow naturality equations and
gives a Hom-bifunctor retraction into `K₂`.  Hence `K₂` is
representation-infinite.

## Exact computation and scope

The reusable checker is

```text
experiments/normalization-form-theory/simple_side_long_arm_obstructions.py
```

and the exact command is

```text
uv run python experiments/normalization-form-theory/simple_side_long_arm_obstructions.py
```

It reports

```text
QPA {'field': 'GF(5)', 'dimensions': [25, 28]}
directed-long-arm {
  'target_dimension': 25,
  'source_hom_dimension': 23,
  'naturality_equations': 120,
  'group_dimension': 36,
  'representation_variety_lower_bound': 36,
  'orbit_dimension_upper_bound': 35}
returning-long-arm {
  'target_dimension': 28,
  'source_hom_dimension': 16,
  'naturality_equations': 73,
  'affine_vertices': 6}
```

QPA's Python binding was smoke-tested first by

```text
uv run python tools/research_preflight.py --profile qpa
```

using the source-faithful Rust port at commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  The coefficient field for the
QPA presentation sanity check is `GF(5)` and products are left-to-right.  The
load-bearing normal-form, Cartan, dimension, and Hom-retraction calculations
are integral; the finite-field QPA run independently confirms the two target
dimensions.

## Human completeness boundary

Suppose a simple contour has two internally disjoint arms and every
four-object cross-section is the clean diamond window

```text
0=lk=ab-gd=bl-ka.
```

The returning arm is consistent across overlapping windows: once its two
reverse relative arrows occur, the exact four-object window at the next
interior point cannot switch arms without acquiring extra arrows.  Two
successive vertices on the directed arm then yield `(147.1)`, while two
successive vertices on the returning arm yield `(147.3)`.  The certificates
above exclude both.  Consequently, under the clean-window theorem, both arms
have length two.

Thus the remaining simple-side frontier has been sharply localized:

```text
arbitrary simple-side contour
        ⇒ two simple disjoint arms
        ⇒ clean four-object diamond window.                         (147.4)
```

Once `(147.4)` is proved, no further long-arm case analysis is needed.

## Canonical implications

- The two explicit long-arm overlap residues `K₁,K₂` are certified
  representation-infinite.
- The future four-object window theorem automatically forces both contour
  arms to have length two by this note.
- Do not yet record the full diamond classification: the two implications in
  `(147.4)` remain open.

