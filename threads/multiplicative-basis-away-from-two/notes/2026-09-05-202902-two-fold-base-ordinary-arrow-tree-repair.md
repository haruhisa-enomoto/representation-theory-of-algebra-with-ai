# Two fold bases: an ordinary-arrow tree repairs the occurrence

Date: 2026-09-05T20:29:02+09:00
Agent: Codex
Status: proved/agent — human proof; this occurrence has not yet been Lean checked

## Statement and replacement

In the manuscript setting, a component of the nondeep bridge graph contains
at most one completed-fold base. This repairs Proposition `prop:6-3`, Step 4,
frozen `body.tex:3942–4011`, at the precise boundary in the
[formalization handoff](2026-09-05-201711-two-fold-base-tree-occurrence-handoff.md).
The earlier reverse-fold and bridge two-class repairs are not reopened.

The replacement uses the **first and last ordinary arrows** of each endpoint
fold cycle, not its two full return segments. The endpoint loops are already
the first edges of the long arms. All source arrows are therefore ordinary
arrows, so their occurrence follows directly from irreducibility.

The target is the ordinary algebra `A`, viewed as its category of primitive
objects. No quotient is taken. In particular, neither finite type of `k ray(A)`
nor a multiplicative ray transversal is assumed.

The proof needs only the previously established ordinary-arrow conclusions
for bridges and the following part of the completed-fold input: its other
side is a simple ordinary-quiver cycle of length at least two, and its
nonbase vertices have no ordinary loops. Fullness of proper segments,
disjointness of different fold supports, and the stronger no-loop assertion
for interlaced paths are not needed here. There is no characteristic
restriction. The infinite-field hypothesis used by the source dimension
criterion is available in the manuscript setting.

## 1. The ordinary arrows to retain

Suppose two completed-fold bases are joined by a directed bridge path

```text
x₀ ─g₀→ x₁ ─g₁→ ··· ─g_(m−1)→ x_m,       m ≥ 1.
```

The vertices `x₀,…,x_m` are distinct, and each has an ordinary loop `r_i`.
Each `g_i` is an ordinary arrow. These facts follow from the already
established bridge normalization and path-component results. Minimality
among pairs of fold bases is unnecessary.

For `j=0,m`, let the first and last arrows of the simple fold cycle at `x_j`
be

```text
α_j : x_j → u_j,             β_j : v_j → x_j.
```

These are ordinary arrows, not the full segments obtained from a chosen cut.
The cycle has length at least two because its completed-fold data include a
nonbase cut. Simplicity implies `u_j ≠ x_j` and `v_j ≠ x_j`: otherwise its
first or last arrow would be a proper closed subpath. Both `u_j` and `v_j`
are internal vertices of the cycle, so neither supports an ordinary loop.
Consequently

```text
u_j ≠ x_i and v_j ≠ x_i     for every 0 ≤ i ≤ m and j ∈ {0,m}.       (1)
```

This is the entire separation input. We allow `u_j=v_j`, as occurs for a
two-arrow cycle. No distinctness between the four objects `u₀,v₀,u_m,v_m`
is required.

## 2. All occurrence vertices and arrow values

Let `Q_m` have the following distinct formal vertices:

```text
X_i⁺, X_i⁻  (0 ≤ i ≤ m),       U₀⁻, V₀⁺, U_m⁻, V_m⁺.
```

The occurrence-object map forgets the sign and capitalization:
`F(X_i⁺)=F(X_i⁻)=x_i`, `F(U_j⁻)=u_j`, and `F(V_j⁺)=v_j`.
Even when two image objects coincide, the listed source vertices remain
distinct. Its complete arrow list and values are:

| Source arrow | Range | Ordinary arrow value |
| --- | --- | --- |
| `X_i⁺ → X_i⁻` | `0 ≤ i ≤ m` | `r_i` |
| `X_i⁺ → X_(i+1)⁻` | `0 ≤ i < m` | `g_i` |
| `X₀⁺ → U₀⁻` | | `α₀` |
| `V₀⁺ → X₀⁻` | | `β₀` |
| `X_m⁺ → U_m⁻` | | `α_m` |
| `V_m⁺ → X_m⁻` | | `β_m` |

Every arrow goes from a plus vertex to a minus vertex. There are no
composable arrows, no parallel arrows, and no relations to impose. The
source is the path category `kQ_m`; its only nonzero paths are identities
and single arrows.

Its underlying graph consists of the separated loop–bridge spine

```text
X₀⁻ — X₀⁺ — X₁⁻ — X₁⁺ — ··· — X_m⁻ — X_m⁺
```

with the four extra leaves specified in the table. In particular its two
trivalent vertices are `X₀⁺` and `X_m⁻`, not the outer endpoints of the
displayed spine. The path between the trivalent vertices is

```text
X₀⁺ — X₁⁻ — X₁⁺ — ··· — X_(m−1)⁺ — X_m⁻.                  (2)
```

At the left end its direct leaf is `U₀⁻`, and its two-edge arm is
`X₀⁺ — X₀⁻ — V₀⁺`, with arrow values `r₀,β₀`.
At the right end its direct leaf is `V_m⁺`, and its two-edge arm is
`X_m⁻ — X_m⁺ — U_m⁻`, with arrow values `r_m,α_m`.
Each two-edge arm is an undirected arm, not a directed length-two path.

This is a tree with `2m+6` vertices and `2m+5` edges. It has only four
vertices beyond the full loop–bridge spine. The six vertices outside the
shorter central path (2) include the two outer spine vertices.

## 3. Exhaustive common-endpoint separation

Here are all source vertices at which two or more arrows meet. The last
column lists the image objects at their other endpoints.

| Occurrence vertex | Incident values | Other image objects |
| --- | --- | --- |
| `X₀⁺`, common source | `r₀,g₀,α₀` | `x₀,x₁,u₀` |
| `X_i⁺`, common source, `1 ≤ i < m` | `r_i,g_i` | `x_i,x_(i+1)` |
| `X_m⁺`, common source | `r_m,α_m` | `x_m,u_m` |
| `X₀⁻`, common target | `r₀,β₀` | `x₀,v₀` |
| `X_i⁻`, common target, `1 ≤ i < m` | `r_i,g_(i−1)` | `x_i,x_(i−1)` |
| `X_m⁻`, common target | `r_m,g_(m−1),β_m` | `x_m,x_(m−1),v_m` |

Every row has pairwise distinct other image objects, by path-vertex
distinctness and (1). The four remaining vertices are leaves, so there
are no additional pairs. These assertions also cover `m=1`, when the two
internal ranges are empty.

Choose actual representatives of all the displayed ordinary arrows in `A`.
Each belongs to `J \ J²`, where `J=rad A`. Thus none can factor through two
radical morphisms. In particular, for distinct arrows with a common source,
a factorization of either value through the other would have a nonidentity
first factor and a residual morphism between distinct primitive objects.
Both factors would be radical, which is impossible. The common-target
argument is the same with the factors reversed.

This checks both directions for every common-endpoint pair, including pairs
involving a loop. No base loop is duplicated at a common source or target.

## 4. Ordinary-algebra occurrence and all naturality squares

The arrow assignments define a functor `F:kQ_m→A`: there are no directed
paths of length two and hence no compatibility equations among their
images. All nonzero source paths survive. Identities map to identities,
and every source arrow maps to a nonzero element of `J \ J²`.

For completeness, the required natural Hom retraction can be checked using
only radical layers. This also avoids invoking the ray-linearization tree
criterion with the wrong target.

For a source identity Hom-space, project the ambient endomorphism ring to
its scalar residue `k`. For the one-dimensional source Hom-space generated
by an arrow `a`, choose an ambient linear functional `ℓ_a` with

```text
ℓ_a(F(a)) = 1,       ℓ_a(J²) = 0,
```

and also `ℓ_a(1)=0` when its two image objects coincide. Such a functional
exists because `F(a)∈J \ J²`. Projection to that Hom-space is
`h ↦ ℓ_a(h)a`. For a zero source Hom-space use the zero map. These
projections retract `F` on every source Hom-space.

It remains to check naturality under pre- and postcomposition by a source
arrow. Identity compositions require no check. Consider precomposition by
`a:i→j`, with ambient `h:F(j)→F(k)`, and use left-to-right product order.
Only the following nonzero output Hom-spaces are possible:

- If the output is the identity at `i`, then `k=i`. The product `F(a)h`
  lies in `J`, so its identity coefficient is zero. The corresponding
  source product is zero, since the source has no path from `j` to `i`.
- If the output is an arrow `b:i→k` and `b=a`, then `k=j` and
  `h=λ1+r` with `r∈J`. Consequently
  `F(a)h = λF(a) modulo J²`. Its `a` coefficient is precisely the scalar
  residue `λ` selected in the middle identity Hom-space.
- If the output is an arrow `b:i→k` distinct from `a`, Section 3 gives
  `F(j)≠F(k)`. Hence `h∈J` and `F(a)h∈J²`, so its `b` coefficient is
  zero. The middle source Hom-space is zero because `j` is a sink and
  `j≠k`.

Postcomposition has the same three cases. In its distinct-arrow case,
the common-target row of Section 3 makes the ambient middle morphism
radical, so again the product lies in `J²`. Zero output Hom-spaces cause
no further conditions: both sides of the naturality equation land in zero.
This exhausts all generating naturality squares, and therefore proves
two-variable naturality.

Thus `F` is a cleaving diagram into the ordinary algebra. The established
Hom-retraction transfer lemma makes `kQ_m` representation-finite whenever
`A` is representation-finite. This argument uses no quotient, ray-product
survival assertion, proper-factor-survival lemma, or simultaneous choice of
multiplicative representatives.

## 5. The representation-infinite source

Put dimension `2` at every vertex of (2), and dimension `1` at the other
six vertices. The central path has `2m` vertices. Its contribution to the
Tits form is

```text
4(2m) − 4(2m−1) = 4.
```

At each end, the direct leaf contributes `1−2=−1`, and the two-edge arm
contributes `1+1−2−1=−1`. The total is therefore

```text
q(d) = 4 − 2 − 2 = 0.
```

Equivalently, the vertex-square sum and arrow-product sum are both
`8m+6`. The vector is nonzero. The already established dimension criterion
for a finite acyclic source over an infinite field makes `kQ_m`
representation-infinite. Section 4 contradicts finite type of `A`.

There cannot be two fold bases on a directed bridge path. Since bridge
components are already known to be directed paths, each component has at
most one completed-fold base.

## 6. Exact reuse of the existing formal source

No new abstract source theorem is necessary. The source just constructed is
the existing `BridgePathTwoFoldBases.Vertex n` at **`n=m−1`**, with its
central chain read from the other end. The existing constructor names
`loop` and `bridge` are combinatorial names; under this occurrence their
values are respectively bridge arrows and internal loops.

For `0 ≤ i ≤ n`, use the following vertex identification:

| Existing vertex | Vertex of `Q_m` | Image object |
| --- | --- | --- |
| `centralPlus i` | `X_(m−1−i)⁺` | `x_(m−1−i)` |
| `centralMinus i` | `X_(m−i)⁻` | `x_(m−i)` |
| `leftDirect` | `V_m⁺` | `v_m` |
| `leftInner` | `X_m⁺` | `x_m` |
| `leftOuter` | `U_m⁻` | `u_m` |
| `rightDirect` | `U₀⁻` | `u₀` |
| `rightInner` | `X₀⁻` | `x₀` |
| `rightOuter` | `V₀⁺` | `v₀` |

The arrow assignment is:

| Existing edge | Ordinary arrow value |
| --- | --- |
| `loop i`, `0 ≤ i ≤ n` | `g_(m−1−i)` |
| `bridge i`, `0 ≤ i < n` | `r_(m−1−i)` |
| `leftDirect` | `β_m` |
| `leftInner` | `r_m` |
| `leftOuter` | `α_m` |
| `rightDirect` | `α₀` |
| `rightInner` | `r₀` |
| `rightOuter` | `β₀` |

Substitution into `Edge.source` and `Edge.target` verifies every orientation.
For example, an abstract `bridge i` joins `centralPlus i` to
`centralMinus (i+1)`; both map to `x_(m−1−i)`, and its value is that
object's loop. An abstract `loop i` instead maps from `x_(m−1−i)` to
`x_(m−i)`, with value the corresponding ordinary bridge arrow. When `m=1`,
the source index is zero, its sole central edge is `g₀`, and its abstract
`bridge` edge family is empty.

Take `T` to be the finite set of primitive objects among
`x₀,…,x_m,u₀,v₀,u_m,v_m`. Each ordinary arrow representative is irreducible
in the full primitive category and hence a relative arrow in `T`.
The checked helper `arrowRepresentative_isIrreducible` supplies exactly
this passage from ordinary ray-quiver arrows. Section 3 gives both
object-injectivity fields of `RelativeData`. The formal project's
primitive-projective convention reverses ordinary-quiver arrows;
`RelativeData.arrow` already stores its arrow from `object Y` to
`object X` for a quiver arrow `X→Y`, so use that existing convention.

The existing `quiver_representationInfinite (m−1)` and
`RelativeData.false_of_isRepresentationFinite_algebra` then give the
contradiction. Their source dimension vector is exactly the vector in
Section 5. The old abstract tree calculation remains valid; the repair
changes the occurrence indexing and values, not that calculation.

## Canonical implications

- The two-fold-base occurrence handoff is repaired at `proved/agent` level.
  The one-base theorem again has a supplied human proof. This note does not
  claim a Lean check or completion of the remaining formalization campaign.
- The later manuscript revision must replace the full-segment attachment
  with the first/last-arrow table, move the trivalent vertices to `x₀⁺` and
  `x_m⁻`, and weight only the path between them by `2`. It must replace the
  unspecified quotient transfer with the direct ordinary-algebra
  occurrence above. The frozen source and live manuscript are unchanged.
- The dependency order is: ordinary bridge arrows and loops, directed path
  components, and completed-cycle simplicity/no-loop data; then this tree
  occurrence; then one fold base per component. Simultaneous fold–bridge
  normalization, mild quotient induction, and the final basis theorem are
  not inputs to the new occurrence proof.
- No new computation or `data/` artifact was produced. The finite-source
  arithmetic above is a uniform symbolic calculation, and the reuse map is
  checked against the existing source definitions without editing Lean.
