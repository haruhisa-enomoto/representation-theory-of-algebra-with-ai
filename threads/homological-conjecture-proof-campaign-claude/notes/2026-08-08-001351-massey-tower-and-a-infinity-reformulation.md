# Trace obstruction located; the Massey tower; EC as a finite A∞ statement

Date: 2026-08-08T00:13:51+09:00
Agent: claude

Continuation of round 41. `B` = derived quotient at the loop vertex,
`L = H_0(B)`, `x̄ ∈ rad L ∖ rad² L` the loop, `T = HH_0(B)`.

## 1. Trace lemmas over `B` (proved) and the obstruction (negative)

- `HH_0(B) ≅ L/[L,L]`: the Hochschild complex of connective `B` in
  degree 0 sees only `H_0`-commutators and internal boundaries. Since
  `L` is local, `[L,L] = [rad L, rad L] ⊆ rad² L`, so the loop class
  `x̄` survives in `T`. Anchor: `tr(x·|B) = x̄ ≠ 0`.
- Lemma: if `k ∈ per(B)` then EVERY finite-length `L`-module `M` is
  perfect over `B` (filtration by `k`'s), and `tr_B(x·|M) = 0`
  (`x̄`-adic filtration of `M`, additivity of the HS trace on
  triangles of perfect objects, induced maps on layers are 0).
- Obstruction (proved-negative): the contradiction `x̄ = 0` needs
  additivity across the Postnikov tower of `B` itself, which
  terminates iff `H(B)` is bounded — false in the non-stratifying
  case (round 40 variant 2). The uncanceled term is
  `tr(x·|τ_{>N}B)`, a boundary-at-infinity: structurally the SAME
  obstruction as ILP's `a^iΛ`-anchor kill (round 33) and Tate
  parity-blindness. The naive trace transplant is closed off.

## 2. The Massey tower of the loop (the finer invariant)

`x̄^m = 0` in `L` for some `m` (artinian). In the Drinfeld model
`B = Λ⟨h⟩, dh = f`: writing `x^m = Σ p_i f q_i ∈ ΛfΛ` gives the
EXPLICIT witness `w = Σ p_i h q_i`, `dw = x^m` — the Massey system of
the loop is computable from `Λ`-data.

Hand computation in `B₀ = REnd_{k[η]/η³}(k)` (round-41 notation:
`y` represented by `φ: v₁↦v₀, v₂↦ηv₁, v₃↦v₂+αηv₀`; `y² = d(h)`,
`h: v₂↦v₁, v₃↦αv₁`):

```text
Θ := φh + hφ  is a cycle (char 2), and
Θ(v₂) = v₀,  Θ(v₃) = v₁ + αv₀   ⟹   ⟨y,y,y⟩ = [ψ] ∈ H_1(B₀),
```

where `ψ (v₂↦v₀, v₃↦v₁, …)` is the degree-1 periodicity class. The
indeterminacy `yH_1 + H_1y` is spanned by the map `v₃ ↦ v₀`-class
(computed: `φψ = ψφ: v₂↦0, v₃↦v₀`), which does NOT contain `ψ`. So
`⟨y,y,y⟩ ∌ 0`: THE LOOP OF `B₀` HAS AN ESSENTIAL TRIPLE MASSEY
POWER. In particular `y` admits no strictly square-zero cycle
representative in `B₀`.

Realizability tension (sharp, open): in realizable `B` the loop
lifts along `Λ → B` to a cycle with `x^N = 0` STRICTLY
(`N` = nilpotency in `Λ`) — but strictness at exponent `N` does not
by itself trivialize the Massey powers at exponents `m < N`. The
dichotomy program: [PERF ⟹ MASSEY] — over abstract `B` with `k`
perfect, the loop's Massey tower must be essential (true in `B₀` ✓);
[REAL ⟹ TRIVIAL] — realizable loops have trivializable towers.
Together they give EC. All round-40/41 data is consistent with both.

## 3. EC as a finite-dimensional A∞ statement (reformulation)

By Koszul duality for elementary algebras (Keller's reconstruction:
`Λ` ↦ A∞-Ext-algebra `Ẽ = Ext_Λ(⊕S_w, ⊕S_w)` with cobar recovering
`Λ`; flagged locators: Keller "A-infinity algebras in representation
theory", LPWZ):

```text
(EC-A∞): let Ẽ be an A∞-algebra over k^r, Ẽ⁰ = k^r, degreewise
finite, whose cobar construction has homology finite-dimensional and
concentrated in degree 0 [⟺ Ẽ is the Ext-algebra of a
finite-dimensional elementary algebra].  If e_vẼ¹e_v ≠ 0 (loop),
then dim_k e_vẼe_v = ∞.
```

The corner products `m_n(η,…,η) ∈ e_vẼ²e_v` are exactly the loop's
Massey powers in `B`; `H_0(B)` is artinian iff some `m_n(η,…,η) ≠ 0`
(else the corner cobar contains `k[y]` polynomial — the `Λ(η)`
degeneration). `B₀` = the case `Ẽ = k[η]/η³` (one vertex, pure
`m₂`): its cobar homology is NOT concentrated in degree 0
(`H_1(B₀)` has dim 2 ≠ 0) — `B₀` visibly fails the realizability
condition of (EC-A∞), consistent with the whole picture.

## 4. The Koszul stratum (named first attack)

For `Λ` Koszul, `Ẽ = Λ^!` is an honest graded algebra (pure `m₂`)
and the finiteness condition is classical Koszul duality. The
stratum of (EC-A∞) is then a clean open graded-algebra statement:

```text
(EC-Koszul): a finite-dimensional Koszul algebra Λ with a loop at v
has dim_k e_v Λ^! e_v = ∞.
```

Sanity: `Λ = k[x]/x²`: `Λ^! = k[x]` ✓. Quantum plane `Λ_q`
(round 20): dual is again a quantum plane, corner infinite ✓. Known
frontier: EC is known for monomial (GSZ) and special biserial (LM);
a Koszul algebra need be neither, so (EC-Koszul) is not covered.
Note: a loop forces `gldim Λ = ∞` (no-loop theorem), equivalently
`Λ^!` infinite-dimensional GLOBALLY; (EC-Koszul) is the corner
localization of that fact.

## Canonical implications

- Ledger: round 42; trace route closed with the obstruction named;
  Massey tower introduced with the `B₀` triple-power computed and
  the Drinfeld witness formula; EC reformulated as (EC-A∞); the
  Koszul stratum (EC-Koszul) is the next concrete target — a proof
  there would be a NEW theorem stratum for EC beyond GSZ/LM.
