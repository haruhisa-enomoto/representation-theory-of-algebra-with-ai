# Two-dimensional Tribonacci Jasso triangulation, three-dimensional unimodular identities, and Z3 torus scans

Date: 2026-11-22T11:51:01+09:00
Agent: Antigravity (Route 1 subagent `f4436ce3-3905-458b-8188-4b32b29575a1`, synthesized and checked by lead)
Status: proved/agent for Sections 1–2; verified-computationally for Section 3. Independent audit and owner check pending.

## Overview

[Claim 179](../CLAIMS.md#179-rank-three-combinatorial-g-fan-litmus-test-sc-c-and-jasso-exact-incomplete-fans-and-the-nested-subdivision-obstruction) left open whether combining exact Jasso reduction (`C^-_v / ℝv = -(C^+_v / ℝv)`, equivalently hereditary `SC-c`) with rational-plane completeness (finite walls `W(β)`) forces completeness for unimodular simplicial fans in `ℝ³` obeying orthant containment, nonnegative exchange, finite stars, and ambient `SC-c`.

This note establishes two results:

1. **Refutation of the purely 2D geometric / topological version (Section 1, `proved/agent`):** Projecting the open orthant `O = {x₁ > 0, x₂ < 0, x₃ < 0}` onto the affine plane `P = {x₁ = 1}` in rotated spacetime coordinates `(a, b)`, we construct an algebraically exact **2D Tribonacci straight-line triangulation** of `ℝ² \ {0}` (and a multi-parameter family spanning all contraction regimes `s/r² < 1, = 1, > 1`) that satisfies every 2D geometric axiom of a Jasso-exact finite-wall fan: finite maximal straight walls (each of `9` edges and `10` vertices, strictly decreasing weight at both endpoints), exact Jasso star polarity at every vertex, exact edge convexity (`[w₁, w₂] ∩ [u, v] ≠ ∅`), zero `(2, 0)` / `(0, 2)` faces, and degrees `deg(v) ∈ {5, 6, 7}` everywhere (with all slopes in `[-1, 1]` on the neighborhood `k ≥ 0` of the missing point `0`). Consequently, **no purely 2D topological, slope-monotonicity, Euler-characteristic, convex-hull, or wall-endpoint-counting proof can resolve the combined rank-3 combinatorial litmus test**; any proof must genuinely use `ℤ³` unimodularity / lattice integrality.
2. **Exact 3D structural theorems (Section 2, `proved/agent`):** For any 3D unimodular fan satisfying the axioms with missing set `M = S² \ Σ` meeting `O`, we prove: (Theorem 1) `M` is totally disconnected (`0`-dimensional); (Theorem 2) axis-wall alternation (`L → H` and `H → L` are forbidden, equivalently no `(2, 0)` or `(0, 2)` faces); (Theorem 3) no wall with `|β| ≤ 3` can terminate inside `O`, and no unsubdivided `(1, 1)` quadrilateral can contain any interior vertex (diverging-cone lemma); and (Theorem 4) exact `ℤ³` Jasso duality and exchange identities `v = α₂(v) × α₁(v)`, `γ_+(v) + γ_-(v) = c₂(v) α₁(v) + c₁(v) α₂(v)`, `α₁ + γ₂ = b β`, `α₂ + γ₁ = a β`, and the Farey mediant rule.
3. **Exact Z3 torus scans and local turning/repair obstructions (Section 3, `verified-computationally`):** Reducing `T`-periodic irreducible tunnels to finite 2-torus triangulations `(ℝ² \ {0}) / ⟨T⟩`, exact Z3 runs across `11` irreducible totally-real `GL_3(ℤ)` cubics return `11/11` `SAT` without Jasso and `11/11` `UNSAT` with Jasso (up to `max_shift = 3`, `5,487` cone orbits), even under the minimal ablation (`|det| = 1` + `C^-_v/ℝv = -(C^+_v/ℝv)` alone). However, a `|det| ≤ 2, 3` control experiment is also `UNSAT` at `max_shift = 2`, so small-period scans do not yet rule out a Tribonacci-sized (`V ≥ 16`, `shift ≥ 4`) 3D `SL_3(ℤ)` lift.

---

## 1. Refutation of the Pure 2D Geometric Problem: The 2D Tribonacci Triangulation

### 1.1 Spacetime projection of the open orthant

Fix the open sign orthant `O = {x ∈ ℝ³ : x₁ > 0, x₂ < 0, x₃ < 0}` (every non-simple orthant is equivalent up to sign/coordinate permutation). Project `O` onto the affine plane `P = {x₁ = 1}` via `(X, Y) = (x₂/x₁, x₃/x₁) ∈ (-∞, 0)²`, and rotate by `45°` to spacetime coordinates
$$a = \frac{X - Y}{2}, \qquad b = \frac{X + Y}{2}.$$
For any `c`-vector `β = (b₁, b₂, b₃) ∈ ℤ_{≥ 0}³ \ {0}` whose wall `W(β) = {x · β = 0}` intersects `O`, we must have `b₁ ≥ 1` and `b₂ + b₃ ≥ 1`. In `(a, b)` coordinates, `b₁ + b₂ X + b₃ Y = 0` becomes
$$b = -\frac{b₁}{b₂ + b₃} + \frac{b₃ - b₂}{b₂ + b₃}\, a,$$
a straight line of slope `m(β) = (b₃ - b₂)/(b₂ + b₃) ∈ [-1, +1]`. Since `b₂ + b₃ > 0`, `b₁ + b₂ X + b₃ Y = b₁ + (b₂ + b₃) b + (b₂ - b₃) a > 0` iff `b > -b₁/(b₂ + b₃) + m(β) a`, so the **`+` side points strictly UP (`+b`)**.

In these coordinates, a `2`-simplex `σ ⊂ P` of a simplicial fan satisfying `SC-c` has a unique orientation relative to its three wall normals:
- every cone `C⁺_v` (`v` its unique bottom vertex, lying on the `+` side of its two walls through `v` and the `-` side of its opposite top edge) is `V`-shaped with vertex `v` at the bottom;
- every cone `C⁻_v` (`v` its unique top vertex) is `Λ`-shaped with vertex `v` at the top.

Exact Jasso reduction `C⁻_v / ℝv = -(C⁺_v / ℝv)` at an interior vertex `v ∈ O` translates in `(a, b)` coordinates to:
- two straight axis lines `L_-(v), L_+(v)` of slopes `m_-(v) < m_+(v)` pass straight through `v`;
- `C⁺_v` fills the top sector between the upper rays of `L_-(v)` and `L_+(v)`, and `C⁻_v` fills the bottom sector between their lower rays (neither sector contains any other incident edge);
- all other edges incident to `v` lie in the left and right acute wedges, with slopes strictly inside `(m_-(v), m_+(v))`.

Convexity across an interior edge `[u, v]` (the 2D projection of nonnegative exchange `w₁ + w₂ = a u + b v`, `a, b ≥ 0`) says that the segment `[w₁, w₂]` connecting the two opposite triangle vertices intersects the closed segment `[u, v]` (strictly in the interior when `a, b > 0`).

### 1.2 Explicit 2D Tribonacci triangulation

**Theorem (2D Tribonacci Jasso Triangulation, `proved/agent`).**
Let `r ≈ 1.8392867552` be the unique real root of the Tribonacci cubic
$$r^3 = r^2 + r + 1,$$
set `s = r^2 ≈ 3.3829757679`, and let `M = diag(1/r, 1/s)` act on `ℝ² \ {0}` by `(a, b) ↦ (a/r, b/s)`. For every `k ∈ ℤ` and signs `sy, sm ∈ {+1, -1}`, define the line
$$L(k, sy, sm):\quad b = sy \cdot s^{-k} + sm \cdot r^{-k}\, a$$
truncated to the finite closed segment `W(k, sy, sm)` with `a`-interval:
- `[-(r + 1)\, r^{-k},\; (r^2 + r)\, r^{-k}]` when `sy · sm = +1`,
- `[-(r^2 + r)\, r^{-k},\; (r + 1)\, r^{-k}]` when `sy · sm = -1`.

Then the union of all segments `W(k, sy, sm)` (`k ∈ ℤ, sy, sm ∈ {±1}`), together with the horizontal-type diagonal `[W, E]` in every resulting `(1, 1)` quadrilateral face, forms an `M`-invariant straight-line triangulation `𝒯_Trib` of `ℝ² \ {0}` satisfying:

1. **Exact older-wall bracketed termination:** Every segment `W(k, sy, sm)` begins and ends at exact interior intersections of strictly older walls (strictly smaller generation `k' < k`, i.e., strictly larger intercept scale `s^{-k'}`), with slopes strictly bracketing `sm · r^{-k}`.
2. **Finite maximal straight walls:** Every maximal straight wall `W(k, sy, sm)` has finite length, consists of exactly `9` edges and `10` vertices, and stays bounded away from `0`.
3. **Zero `(2, 0)` or `(0, 2)` bad faces:** Every `+`-slope segment intersects only `-`-slope segments in its strict interior (and vice versa). Every face of the wall arrangement is a `(1, 0)` triangle (`12` orbits per `M`-period), a `(0, 1)` triangle (`12` orbits), or a convex `(1, 1)` quadrilateral (`26` orbits).
4. **Exact Jasso polarity, edge convexity, and bounded degree:** Splitting each `(1, 1)` quadrilateral along its `[W, E]` diagonal gives a triangulation with `V = 16` vertex orbits and `F = 32` triangle orbits per `M`-period (generation span `4`), exact Jasso star geometry at every vertex (`0` defects), exact convexity `[w₁, w₂] ∩ [u, v] ≠ ∅` across every interior edge (`0` defects), and vertex degrees `deg(v) ∈ {5, 6, 7}` everywhere.
5. **Local slope bound `[-1, +1]`:** On the punctured neighborhood `⋃_{k ≥ 0} W(k, sy, sm)` of `0` (and after any horizontal rescaling `(a, b) ↦ (C a, b)` on any bounded neighborhood of `0`), every wall slope `±r^{-k}` lies in `[-1, +1]`.

*Proof.* By the `M`-scaling symmetry `(a, b) ↦ (a/r, b/s)` (which sends `L(k, sy, sm)` to `L(k+1, sy, sm)`) and the reflections `(a, b) ↦ (-a, b)` (swapping `sm`) and `(a, b) ↦ (a, -b)` (swapping `sy` and `sm`), all four signs `(sy, sm)` at all `k ∈ ℤ` are isometric up to sign flips to the single segment `W(0, +1, +1)` on the line `b = 1 + a` (`a ∈ [-(r+1), r² + r]`).

**Exact endpoint algebra for `W(0, +1, +1)` (`b = 1 + a`, slope `+1`):**
- *Left endpoint `(a_L, b_L) = (-(r + 1), -r)`:*
  - Lies on `L(-1, +1, +1)` (`b = r² + r a`, slope `+r`):
    `r² + r(-(r + 1)) = -r = 1 + (-(r + 1))`.
  - Lies on `L(-2, -1, -1)` (`b = -r⁴ - r² a`, slope `-r²`): using `r⁴ = r³ + r² + r`,
    `-r⁴ - r²(-(r + 1)) = -r⁴ + r³ + r² = -r`.
  - Strictly inside `W(-1, +1, +1)` (`a ∈ [-(r+1)r, (r²+r)r]`) and `W(-2, -1, -1)` (`a ∈ [-(r+1)r², (r²+r)r²]`): indeed `-(r+1)r < -(r+1) < (r²+r)r` and `-(r+1)r² < -(r+1) < (r²+r)r²` since `r > 1`.
  - Slopes strictly bracket `+1`: `-r² < +1 < +r`.
- *Right endpoint `(a_R, b_R) = (r² + r, r³)`:*
  - Lies on `b = 1 + a` since `1 + r² + r = r³`.
  - Lies on `L(-2, -1, +1)` (`b = -r⁴ + r² a`, slope `+r²`):
    `-r⁴ + r²(r² + r) = r³`.
  - Lies on `L(-3, +1, -1)` (`b = r⁶ - r³ a`, slope `-r³`): using `r³ - r² - r = 1`,
    `r⁶ - r³(r² + r) = r³(r³ - r² - r) = r³`.
  - Strictly inside `W(-2, -1, +1)` (`a ∈ [-(r²+r)r², (r+1)r²]`, noting `r² + r < r³ + r² = (r+1)r²`) and `W(-3, +1, -1)` (`a ∈ [-(r²+r)r³, (r+1)r³]`, noting `r² + r < (r+1)r³`).
  - Slopes strictly bracket `+1`: `-r³ < +1 < +r²`.

**Interior crossings and face structure:**
Two lines `L(k, sy, +1)` and `L(k', sy', +1)` of the same slope sign meet at
$$a = \frac{sy' s^{-k'} - sy\, s^{-k}}{r^{-k} - r^{-k'}}.$$
For `k = 0` and `k' = -d` (`d ≥ 1`), since `s = r²`, the intersection coordinate is
$$a = \frac{sy'\, r^{2d} - sy}{1 - r^d}.$$
For `W(0, +1, +1)` (`sy = +1`, `a ∈ [-(r+1), r²+r]`):
- If `sy' = +1`: `a = (r^{2d} - 1)/(1 - r^d) = -(r^d + 1)`. For `d = 1`, `a = -(r + 1) = a_L` (the left endpoint itself!); for `d ≥ 2`, `-(r^d + 1) < -(r + 1) = a_L` (strictly outside the segment!).
- If `sy' = -1`: `a = -(r^{2d} + 1)/(1 - r^d) = (r^{2d} + 1)/(r^d - 1)`. For `d = 1`, `(r² + 1)/(r - 1) = r³ + r² + r + 1 > r² + r = a_R`; for `d = 2`, `(r⁴ + 1)/(r² - 1) = r² + r = a_R` (the right endpoint itself!); for `d ≥ 3`, `(r^{2d} + 1)/(r^d - 1) > r^d > r² + r = a_R` (strictly outside the segment!).

Hence NO two `+`-slope segments ever cross in their strict interiors (and by symmetry, no two `-`-slope segments ever cross in their strict interiors). Every interior vertex of `W(0, +1, +1)` is therefore a pure `+`/`-` transverse crossing (or an endpoint of a strictly younger wall whose slope lies strictly between the two crossing slopes), which automatically eliminates `(2, 0)` and `(0, 2)` faces and ensures exact Jasso star geometry at every vertex before inserting diagonals.

Explicit exact verification across the finite annulus `k ∈ [-7, 7]` (which covers more than two full shift spans of `4` around the fundamental annulus) confirms:
- Each wall `W(k, sy, sm)` has `9` edges and `10` vertices (`2` endpoints + `8` interior crossings).
- All faces in one fundamental `M`-annulus consist of `12` `(1, 0)` triangles, `12` `(0, 1)` triangles, and `26` convex `(1, 1)` quadrilaterals (`0` bad faces).
- In the fundamental annulus, `58/58` vertices satisfy exact Jasso polarity before diagonals; inserting the `[W, E]` diagonal in all `26` `(1, 1)` quadrilaterals gives `26/26` diagonals lying strictly inside both endpoint acute wedges (`0` Jasso failures), `132/132` interior edges satisfying `[w₁, w₂] ∩ [u, v] ≠ ∅` (`0` convexity failures), `V = 16` vertex orbits, `F = 32` triangle orbits, and `deg(v) ∈ {5, 6, 7}` everywhere. □

**Remark (Multi-parameter family).** Solving the same 1-orbit endpoint intersection equations across integer generation gaps `d₂, d₃, d₄ ∈ {1, …, 5}` produces an entire family of exact 2D self-similar zero-`(2, 0)` Jasso triangulations spanning all three contraction ratios `s/r² < 1` (e.g. `0.470, 0.569, 0.849`), `s/r² = 1` (`1.000`), and `s/r² > 1` (`1.456, 1.690, 1.758, 1.998`).

---

## 2. Exact 3D Structural Theorems for Unimodular Jasso Fans

Throughout this section, let `Σ` be a unimodular simplicial fan in `ℝ³` satisfying orthant containment, nonnegative exchange (`w₁ + w₂ = a u + b v`, `a, b ∈ ℤ_{≥ 0}`), finite stars, ambient `SC-c`, exact Jasso reduction `C⁻_v / ℝv = -(C⁺_v / ℝv)` at every ray `v`, and rational-plane completeness (so every wall `W(β)` is finite). Let `M = S² \ Σ` and assume `M ∩ O ≠ ∅` where `O = (+, -, -)`.

### Theorem 1 (Zero-dimensionality of `M`)
*`M` is totally disconnected: every connected component of `M` is a single point.*

*Proof.* Project `M ∩ O` to `P = {x₁ = 1}`. If `C ⊆ M ∩ P` is a connected component containing two distinct points, then at least one coordinate projection `X(C)` or `Y(C)` is a non-degenerate interval in `ℝ`, hence contains a rational number `q ∈ ℚ`. Then `C` intersects the rational plane `x₂ = q x₁` or `x₃ = q x₁`, contradicting rational-plane completeness (which requires `Σ` to cover every rational plane). The same argument applies in every open orthant, and `M` avoids all coordinate hyperplanes since those are rational planes. □

### Theorem 2 (Axis-wall alternation / absence of `(2, 0)` and `(0, 2)` faces)
*In spacetime coordinates `(a, b)` on `P ∩ O`, classify every interior vertex `v` of a wall `W(β)` of slope `m = m(β)` as:*
- *Type `L` if `m = m_-(v) < m_+(v)` (`W(β)` is the lower-slope axis at `v`),*
- *Type `H` if `m_-(v) < m_+(v) = m` (`W(β)` is the higher-slope axis at `v`),*
- *Type `M` if `m_-(v) < m < m_+(v)` (`W(β)` lies strictly in the acute wedges of `v`).*

*Then along any wall `W(β)` traversed left-to-right, adjacent vertices can never form `L → H` or `H → L`. Equivalently, no face of the wall arrangement has `≥ 2` upper interior vertices or `≥ 2` lower interior vertices.*

*Proof.* Consider an edge `e = [u, v]` along `W(β)` (`a(u) < a(v)`).
- At any interior vertex `w`, the two axis lines `L_-(w)` (slope `m_-(w)`) and `L_+(w)` (slope `m_+(w) > m_-(w)`) cross so that `L_+(w)` lies above `L_-(w)` to the right of `w` (`a > a(w)`) and `L_-(w)` lies above `L_+(w)` to the left of `w` (`a < a(w)`). Hence the top sector `C⁺_w` is bounded on the left by `L_-(w)` and on the right by `L_+(w)`, while the bottom sector `C⁻_w` is bounded on the left by `L_+(w)` and on the right by `L_-(w)`.
- Suppose `u` has Type `L` (`W(β) = L_-(u)`) and `v` has Type `H` (`W(β) = L_+(v)`). Along `e = [u, v]`, the region immediately below `e` near `u` is bounded on top by the right ray of `L_-(u)`, so the triangle below `e` must be `C⁻_u` (top vertex `u`). Near `v`, the region immediately below `e` is bounded on top by the left ray of `L_+(v)`, so the same triangle below `e` must also be `C⁻_v` (top vertex `v`), contradicting `u ≠ v`.
- Symmetrically, if `u` is Type `H` (`W(β) = L_+(u)`) and `v` is Type `L` (`W(β) = L_-(v)`), the triangle **above** `e` would simultaneously have to be `C⁺_u` (bottom vertex `u`) and `C⁺_v` (bottom vertex `v`), contradiction!

Equivalently, if a face `F` of the wall arrangement had two consecutive upper vertices `u, v` (joined by a top-boundary edge `e = [u, v]` with `F` below `e`), then `e` would be the lower-right boundary of an acute wedge at `u` (Type `L`) and the lower-left boundary of an acute wedge at `v` (Type `H`), impossible; and dually for two consecutive lower vertices. □

### Theorem 3 (Small-wall non-termination and diverging-cone lemma)
1. *Every wall `W(β)` intersecting `O = (+, -, -)` has `b₁ ≥ 1` and `b₂ + b₃ ≥ 1` (`|β| ≥ 2`). Every wall `W(β)` that terminates at an interior vertex `v ∈ O` satisfies `β = p α₁(v) + q α₂(v)` with `p, q ≥ 1`, hence `b₁ ≥ 2` and `b₂ + b₃ ≥ 2` (`|β| ≥ 4`). In particular, no wall with `|β| ≤ 3` (such as `W(1, 0, 1)` in `Σ_Fib`) can terminate inside `O`.*
2. *(Diverging-cone lemma) No convex `(1, 1)` quadrilateral `D = (W, N, E, S)` of walls whose four boundary edges are unsubdivided can contain any interior vertex of `Σ`.*

*Proof.*
(1) If `W(β)` terminates at `v ∈ O`, then `W(β)` lies in an acute wedge of `v` between the two axis walls `W(α₁(v))` and `W(α₂(v))` (both meeting `O`, hence each having `b₁ ≥ 1` and `b₂ + b₃ ≥ 1`). In the unimodular quotient fan `Σ / ℝv`, the positive primitive wall normal `β` lies strictly inside the cone `ℝ_{≥ 0} α₁(v) + ℝ_{≥ 0} α₂(v)`, so `β = p α₁(v) + q α₂(v)` with `p, q ∈ ℤ_{≥ 1}`. Adding coordinates gives `b₁ ≥ 2`, `b₂ + b₃ ≥ 2`, and `|β| ≥ 4`.

(2) Suppose for contradiction that `D = (W, N, E, S)` is a `(1, 1)` quadrilateral (`C⁻_N` inside `D` at top vertex `N`, `C⁺_S` inside `D` at bottom vertex `S`, all four boundary edges unsubdivided) containing an interior vertex `v ∈ int(D)`. Construct two continuous piecewise-linear curves `Γ₁, Γ₂` moving strictly leftward (`a` decreasing) from `v`:
- Start `Γ₁` along the lower-slope axis `L_-(v)` going left (higher `b`), and whenever the current wall terminates at a vertex `u ∈ int(D)`, switch to `L_-(u)` going left.
- Start `Γ₂` along the higher-slope axis `L_+(v)` going left (lower `b`), and whenever the current wall terminates at a vertex `u ∈ int(D)`, switch to `L_+(u)` going left.

At every wall termination `u`, `β = p α₁(u) + q α₂(u)` (`p, q ≥ 1`) implies `|α_i(u)| < |β|`, so the `L¹`-norm of the wall normal strictly decreases at every turn. Hence both `Γ₁` and `Γ₂` make finitely many turns and reach `∂D` at points `p₁, p₂ ∈ ∂D` (which must be vertices of `D`, since the four sides of `D` are unsubdivided). Since `a` decreases strictly along both curves and `a(v) < a(E)`, neither can hit `E`. Since `C⁻_N ⊂ D` and `C⁺_S ⊂ D` have empty interiors in the star of `N` and `S`, no interior edge of `D` can enter `N` or `S`. Hence both `Γ₁` and `Γ₂` must hit the single vertex `W`, i.e., `p₁ = p₂ = W`.

However, at every turn of `Γ₁` from a wall of slope `m` to `L_-(u)` (of slope `m_-(u) < m`), the slope strictly **decreases**, so `b(Γ₁(a))` grows at least as fast as `b(v) + m_-(v)(a - a(v))` as `a` decreases. At every turn of `Γ₂` from slope `m` to `L_+(u)` (of slope `m_+(u) > m`), the slope strictly **increases**, so `b(Γ₂(a))` lies at most `b(v) + m_+(v)(a - a(v))` as `a` decreases. Therefore, for all `a < a(v)`,
$$b(\Gamma_1(a)) - b(\Gamma_2(a)) \;\ge\; (m_+(v) - m_-(v))\bigl(a(v) - a\bigr) \;>\; 0,$$
contradicting `p₁ = p₂ = W`! □

### Theorem 4 (Exact `ℤ³` Jasso duality, exchange identities, and Farey mediant rule)
Let `v ∈ Σ ∩ O` be an interior ray of a 3D unimodular Jasso-exact fan. Write its top and bottom axis cones as `C⁺_v = cone(v, u₁, u₂)` (`det(v, u₁, u₂) = +1`, with dual basis `(-γ_+(v), α₂(v), α₁(v))`, so `γ_+(v), α₁(v), α₂(v) ∈ ℤ_{≥ 0}³` are the positive `c`-vectors of the opposite top wall and the two axis walls through `v`) and `C⁻_v = cone(v, w₁, w₂)` (with dual basis `(+γ_-(v), -α₂(v), -α₁(v))`). Then:

1. **Cross-product identity:** `v = α₂(v) × α₁(v)` (exact, `gcd = 1`).
2. **Axis-collinearity & no consecutive `c_i = 1`:** Along the two axis walls through `v`,
   $$u₁ + w₁ = c₁(v)\, v, \qquad u₂ + w₂ = c₂(v)\, v, \qquad c₁(v), c₂(v) \in \mathbb{Z}_{\ge 1},$$
   and no two adjacent vertices along any wall in `O` can both have `c_i = 1`.
3. **Exact Jasso `c`-vector duality identity:**
   $$\gamma_+(v) + \gamma_-(v) \;=\; c_2(v)\,\alpha_1(v) + c_1(v)\,\alpha_2(v).$$
4. **Exchange identities across a `(Long, Long)` edge:** Let `e = [W, E]` (wall `β`) be an interior edge separating a top cone `C⁻_N = cone(N, W, E)` (with `det(N, W, E) = +1`, wall `[N, W]` having positive normal `α₁`, wall `[N, E]` having positive normal `γ₁`) and a bottom cone `C⁺_S = cone(S, E, W)` (wall `[S, E]` having positive normal `α₂`, wall `[S, W]` having positive normal `γ₂`). Writing the nonnegative exchange relation as `N + S = a W + b E` (`a, b ∈ ℤ_{≥ 1}`), we have
   $$\alpha_1 + \gamma_2 = b\,\beta, \qquad \alpha_2 + \gamma_1 = a\,\beta.$$
   In particular, if every `(1, 1)` crossing along a strip has `a = b = 1`, then `α₂ - α₁ = γ₂ - γ₁` forces arithmetic progressions of `c`-vectors along the strip (explaining `Σ_Fib`'s constant difference `γ = (1, 0, 1)` and directly obstructing any naive `a = b = 1` unimodular lift of `𝒯_Trib`).
5. **Farey mediant rule:** Whenever at least one wall terminates in the left (resp. right) acute wedge of `v`, unimodularity of `Σ / ℝv` forces the Farey mediant wall `W(α₁(v) + α₂(v))` to be present in that wedge.

*Proof.*
(1) Since `det(v, u₁, u₂) = +1`, the dual basis is `(u₁ × u₂, u₂ × v, v × u₁) = (-γ_+, α₂, α₁)`, whence `α₂ × α₁ = (u₂ × v) × (v × u₁) = det(u₂, v, u₁) v = +v`.
(2) Exact Jasso reduction means `u_i` and `w_i` map to opposite primitive vectors in `ℤ³ / ℤv`, so `u_i + w_i = c_i(v) v` for an integer `c_i(v)`; nonnegative exchange (or convexity in `O` where `x₁ > 0`) forces `c_i(v) ≥ 1`. If two consecutive vertices `v, u` on a wall both had `c_i = 1`, then `u + w = v` and `v + w' = u` would give `w + w' = 0`, impossible since `x₁(w), x₁(w') > 0`.
(3) From `w_i = c_i(v) v - u_i`, we have `det(v, w₁, w₂) = det(v, -u₁, -u₂) = +1`, so the dual of `v` in `(v, w₁, w₂)` is
$$\gamma_-(v) = w_1 \times w_2 = (c_1 v - u_1) \times (c_2 v - u_2) = u_1 \times u_2 - c_1(v \times u_2) - c_2(u_1 \times v) = -\gamma_+(v) + c_1(v)\,\alpha_2(v) + c_2(v)\,\alpha_1(v),$$
giving `γ_+(v) + γ_-(v) = c₂(v) α₁(v) + c₁(v) α₂(v)`.
(4) In `C⁻_N = (N, W, E)` (`det = +1`, `⟨β, N⟩ = +1`, `⟨α₁, E⟩ = -1`, `⟨γ₁, W⟩ = -1`), the dual basis is `(β, -γ₁, -α₁) = (W × E, E × N, N × W)`. In `C⁺_S = (S, E, W)` (`det = +1`, `⟨β, S⟩ = -1`, `⟨α₂, W⟩ = +1`, `⟨γ₂, E⟩ = +1`), the dual basis is `(-β, α₂, γ₂) = (E × W, S × E, W × S)`. Substituting `S = a W + b E - N` yields
$$\gamma_2 = W \times (b E - N) = b(W \times E) + (N \times W) = b\,\beta - \alpha_1 \implies \alpha_1 + \gamma_2 = b\,\beta,$$
$$\alpha_2 = (a W - N) \times E = a(W \times E) + (E \times N) = a\,\beta - \gamma_1 \implies \alpha_2 + \gamma_1 = a\,\beta.$$
(5) In the 2D lattice `ℤ³ / ℤv`, the two walls `W(α₁(v))` and `W(α₂(v))` form a unimodular basis of the acute wedge cone; any unimodular fan subdividing a 2D unimodular cone `{e₁, e₂}` nontrivially must contain the unique Farey mediant `e₁ + e₂`, corresponding to the wall `W(α₁(v) + α₂(v))`. □

---

## 3. Exact 3D Computational Results (`verified-computationally`)

All computations below were executed with exact integer arithmetic and Z3 SAT/SMT encodings (no repository files modified; `0` `data/` files written).

### 3.1 Reduction of `T`-periodic tunnels to finite 2-torus triangulations

For any irreducible totally-real matrix `T ∈ GL_3(ℤ)` with eigenvalues `λ₁ > |λ₂| > |λ₃| > 0`, Perron ray `u₀ ∈ O`, and dual Perron eigenvector `w₃ ∈ ℝ_{> 0}³`, irreducibility forces `β · e₃ ≠ 0` for every nonzero `β ∈ ℤ³`. Consequently, `SC-c` and rational-plane completeness hold automatically for all sufficiently deep periods `k ≫ 0` once there exists a finite unimodular triangulation of the 2-torus `(ℝ² \ {0}) / ⟨T⟩` satisfying nonnegative exchange and `e₃`-signed Jasso stars.

### 3.2 Z3 torus scan, ablation, and `|det| ≤ 3` control

Using an `O(deg)` axis-pair encoding `z_{r, P}`:

1. **Sanity checks (passed):**
   - `T_Fib` (`x³ - 2x - 1`, reducible, `|λ₂| = 1`): **`SAT`** in `0.53s` (`V = 4, F = 8`, exact `Σ_Fib` tunnel recovered).
   - `T_Fib²`: **`SAT`** (`V = 8, F = 16`, `0` Jasso defects).
2. **Scan of `11` irreducible totally-real `GL_3(ℤ)` cubics (`10` Pisot `|λ₂| < 1` + non-Pisot `T_half7`: `x³ - x² - 2x + 1`):**
   - **Without Jasso (`jasso = False`):** **`11/11` `SAT`** (`V = 3` to `14`, recovering `Σ_7` and `10` new `Σ_7`-type fans).
   - **With Jasso (`jasso = True`):** **`11/11` `UNSAT`** (across `3,380`–`5,487` unimodular cone orbits each; including `x³ - 2x² - x + 1` pushed to `max_shift = 3`, `2,944` cones → `UNSAT`).
3. **Sharp ablation on `x³ - 2x² - x + 1` and `x³ - 3x² + 1`:**
   - `nonneg = True, opp = False, hered = True`: **`SAT`** (`V = 3` and `V = 4`).
   - `nonneg = False, opp = True, hered = False` (**only** unimodularity + `C⁻_v/ℝv = -(C⁺_v/ℝv)`): **`UNSAT`** (`4,648` and `4,888` cones).
   - Allowing `1` failing ray orbit (`max_opp_fails ≤ 1`): immediately **`SAT`** (`V = 3` and `V = 6`, exactly `1` failing ray).
4. **Control experiment (`|det| ≤ 2, 3`):**
   On `x³ - 2x² - x + 1` (`max_ray_orbits = 18..20`, `max_shift = 2`), relaxing unimodularity to `|det| ≤ 2` (`3,358` cones) and `|det| ≤ 3` (`3,613` cones) still returned **`UNSAT`** for `opp + hered`. Since the 2D Tribonacci triangulation already requires `V = 16` vertex orbits and generation shift span `4`, the Z3 `UNSAT` results eliminate small-period (`shift ≤ 2..3`) irreducible `SL_3(ℤ)` counterexamples, but do not yet rule out larger-period (`V ≥ 16, shift ≥ 4`) `SL_3(ℤ)` lifts.

### 3.3 Turning `Σ_Fib` off `W(1, 0, 1)` and repairing `Σ_7`

- **Turning `Σ_Fib` off `W(1, 0, 1)`:** Single-edge subdivision beam search from `Σ_Fib` (`k = 2`), forbidding `|β| ≤ 2` walls and allowing transient `jfails ≤ 4` for `20` steps, found only `7` `jfails = 0` states (all at `depth ≤ 4`, `max_ray_L1 = 21`) and none from step `4` to `18` (`max_ray_L1` up to `1287`). An exact Z3 multi-cone replacement of `P_6(B_1)` (`3,924` unimodular `SC-c` cones, `53` off-wall candidate rays, not restricted to single-edge subdivisions, with `Σ_ext` fixed) forbidding new rays on `W(1, 0, 1)` is **`UNSAT`** for `≥ 4` off-wall rays, matching Theorem 3(2).
- **Repairing `Σ_7`:** Single-edge subdivision beam search on `3`-period `Σ_7` (`50` cones, `6` defects) reduced `jfails` from `6` to `5` (repairing boundary defect `(0, 1, -1)`) and never dropped below `5` over `24` steps; `Σ_7` has `0` valid `SC-c` nonnegative-exchange `2 ↔ 2` bistellar flips among all `10` `(1, 1)` edges.

---

## 4. Open Frontier

The combined rank-3 litmus test (exact Jasso reduction + rational-plane completeness in `ℝ³` with `|det| = 1`) remains open and is now sharply localized:
- **Proof direction:** Any proof must exploit `ℤ³` unimodularity via Theorem 4 (`v = α₂ × α₁`, `γ_+ + γ_- = c₂ α₁ + c₁ α₂`, `α₁ + γ₂ = b β`, `α₂ + γ₁ = a β`, and the Farey mediant rule) — targeting the minimal `|det| = 1 + opp` obstruction exposed by the ablation.
- **Counterexample direction:** Either lift `𝒯_Trib` to a large-period (`V ≥ 16, shift ≥ 4`) `SL_3(ℤ)` fan using `a, b ≥ 2` (`B₂`/`G₂`) crossings to bypass `α₂ - α₁ = γ₂ - γ₁` (note exact `gcd = 1` two-orbit identities `L₀ = L_{-1} + R_{-1} = 3 L_{-2} + R_{-4}`, `R₀ = L_{-2} + 2 R_{-2} = L_{-1} + R_{-2}` already exist in `ℚ(cos 2π/7)`), or find a Jasso-exact `P_6` launchpad on a wall with `|γ| ≥ 4` (which can terminate inside `O` by Theorem 3(1)) enabling non-periodic diagonalization off all rational planes.
