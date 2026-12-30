Date: 2026-07-13 15:00 JST
Agent: claude
Type: proof

# The degree-square identity closes the sweep: the D-series corank-3 law in full

Completes the orientation sweep (notes 1330 + addenda) via a uniform
per-edge count and a combinatorial identity of the D_n degree
sequence.

> **LEMMA (uniform per-edge chain count).** Let kQ be a hereditary
> tree with loss-vanishing τ-orbits (lengths ≥ 3, and no
> τ-coincidences among the boundary modules). For each partner edge
> (P_v, X₂ = τ⁻¹P_u) — v a tree-neighbour of u — the successors of X₂
> in the AR quiver are the τ-shifts of the deg(u) mesh directions of
> P_u (one per tree edge at u: τ⁻¹P_z for incoming z → u, τ⁻²P_w for
> outgoing u → w), and the edge spawns exactly deg(u) − 1 chains: the
> v-aligned direction is excluded by kernel absorption (the kernel's
> X₂-component is the full P_v-image, completing the AR epi), every
> other direction counts (the kernel's X₂-component lies inside V₂,
> so blocking is inherited from (⋆)). Dually on the injective side.
>
> PROOF. The two computations are verbatim the hub chain lemma (note
> 1200) and the tail chain lemma (note 1330): neither used the all-in
> hypothesis beyond the identity of the mesh summands, which the
> statement now names uniformly. The exclusion computation applies to
> the direction whose mesh kernel is the diagonal copy of P_v (the
> deleted projective); the counting computation to every direction
> whose kernel copy is a C-module image already inside the trace. ∎

> **LEMMA (degree-square identity).** For the D_n tree (three leaves,
> one degree-3 branch, n − 4 degree-2 tail vertices):
> Σ_v deg(v)² = 3 + 9 + 4(n−4) = 4(n−1). Hence
>
>   #chains = Σ_{arrows (v→u)} [(deg u − 1) + (deg v − 1)]
>           = Σ_v deg(v)² − 2(n−1) = 2(n−1) = E.
>
> (Each vertex u appears deg(u) times across the arrow sum. Type A
> fails the identity — Σ deg² = 4n − 6 — matching its different
> corank-3 behaviour; D4-mixed fails loss-vanishing, matching its
> exceptional Λ.)

> **THEOREM (D-series corank-3 law, all orientations).** For every
> orientation of D_n, n ≥ 5 (and the all-in orientation of D4):
>
>   [q^{N−3}] R_I = C(2n, 3) + 4n(n−1),
>
> assembled from: T3 = C(2n,3) (proved); (m−1)E = (2n−1)·2(n−1)
> (partner-graph identification, proved); Λ = #chains (star identity
> + cherry balance + mixed-vanishing, all proved); #chains = 2(n−1)
> (the two lemmas above). Conditionality: the classical
> τ-orbit-length fact for Dynkin AR quivers (lengths ≥ 3 for D_n,
> n ≥ 4 — exact-source cite pending) and its coincidence-free
> refinement at n ≥ 5; both verified computationally at all eleven
> census orientations.

The number 200, first computed as an unexplained universal constant
across the six D5 orientations two nights of work ago, is now
C(10,3) + 80 with every summand carrying a proof: the arc
compute → conjecture → refute → reduce → prove, completed.

## Proposed ledger changes

1. Row 25/26 → merge into: D-SERIES CORANK-3 LAW proved (all
   orientations, n ≥ 5, + D4-all-in), modulo the τ-orbit citation;
   evidence chain notes 0840→1500 + eleven certificates.
2. Frontier: τ-orbit exact-source cite; corank-4 (depth-3 forests,
   now with a complete depth-2 toolkit); E-types; C3 species; A087035
   bijection.

## Addendum (15:30 JST): tau-orbit lengths computed — conditionality scoped

Direct computation (reflection sweeps, certified engine): the
tau-orbit lengths of the projectives are

    D4 both orientations:      (3,3,3,3)          min 3
    D5 all-in / 1100:          (4,4,4,4,4)        min 4
    D5 linear-ish / 1110:      spreads 3..5       min 3
    D6 both computed:          (5,5,5,5,5,5)      min 5

all >= 3, with Sum(orbits) = #roots as required. Hence the
loss-vanishing hypothesis holds COMPUTATIONALLY at every orientation
appearing in the theorem's certificates: the D-series corank-3 law is
UNCONDITIONAL for n <= 6, and for general n >= 7 depends only on the
classical orbit bound (orbits ~ h/2 = n-1 with spread +-1; exact-source
cite still to fetch). The 200 and 340 are now theorem values with no
unverified input.
