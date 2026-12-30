# The kernel in all its equivalent forms

Date: 2026-08-01T00:37:38+09:00 (OS clock)
Thread: gorenstein-symmetry-proof, stratum P-60
Status: proved/agent. Forms (E1)–(E3) are linked here with proofs;
the rest are pointers to existing claims, listed so that no future
agent re-derives one of them and books it as new. This thread has now
rediscovered its own kernel twice (claims 63, 66); this note exists to
stop the third time.

Standing hypothesis: `A` artin algebra, `id(_AA) = n < ∞`. `GSC(A)` is
then `id(A_A) ≤ n` (claim 53).

## The list

Each of the following is equivalent to `GSC(A)`.

**(E1)** Every semi-Gorenstein-projective LEFT module is torsionless.
Finite hypothesis: `⊥A = {G : Ext^i(G,A) = 0, 1 ≤ i ≤ n}`.
[claim 66(d), readable form; = claim 41(3) = claim 4]

**(E2)** Every TORSIONLESS semi-Gorenstein-projective left module is
reflexive. [new here, §1]

**(E3)** For every semi-Gorenstein-projective left `G`, the syzygy
`ΩG` is reflexive. [new here, §1]

**(E4)** Every semi-Gorenstein-projective left module is
Gorenstein-projective — `A` is left weakly Gorenstein.
[claim 48, the kernel identity]

**(E5)** Every `∞`-torsionfree RIGHT module is Gorenstein-projective;
equivalently every `n`-torsionfree right `V` has `Ext^1_A(V,A) = 0`.
[claim 66(d)]

**(E6)** For each of the finitely many simple left modules `S`,
`Tr(Ω^{e(S)}S)` is semi-Gorenstein-projective over `A^op`.
[claim 65(i); the finite form]

**(E7)** The sequence `pd Σ^i(A_A)` of cosyzygy projective dimensions
is bounded. [claim 63(f) = claim 13]

**(E8)** Every acyclic complex of projective right modules is totally
acyclic; `A` is right Gorenstein regular. [claim 53]

**(E9)** `A_A ∈ thick(T_R)`, i.e. the minimal projective resolution of
`T_R = D(A)_A` is silting. [normal form C, boot note]

## 1. (E1) ⟺ (E2) ⟺ (E3)

**Lemma P60-1.** For every semi-Gorenstein-projective left module `G`
with projective cover `P → G`,

```text
ker φ_G ≅ coker φ_{ΩG} .
```

*Proof.* Dualize `0 → ΩG → P → G → 0`. Since `Ext^1(G,A) = 0`,
`0 → G^* → P^* → (ΩG)^* → 0` is exact. Dualize again; `Ext^1(P^*,A) = 0`,
so

```text
0 → (ΩG)^{**} → P → G^{**} → Ext^1_{A^op}((ΩG)^*, A) → 0
```

is exact, with `(ΩG)^{**} → P` extending `ΩG ⊆ P`. Hence
`(ΩG)^{**}/ΩG` maps isomorphically onto `ker(P/ΩG → G^{**}) = ker φ_G`.
∎

(The same diagram gives `coker φ_G ≅ Ext^1_{A^op}((ΩG)^*, A)`, the
`j = 1` companion of claim 64(a). Note claim 64(a) itself starts at
`j ≥ 2` precisely because it needs `M` torsionless at the bottom; here
semi-Gorenstein-projectivity replaces that.)

**Proposition P60-2.** (E1) `⟺` (E2) `⟺` (E3).

*Proof.* (E1) ⟹ (E2): let `N` be torsionless and semi-GP. Then the
minimal left `add(A)`-approximation is injective, `℧N` is semi-GP
(claim 68(l) with `K = 0`), and `coker φ_N ≅ ker φ_{℧N}` (claim 61(a)).
By (E1) `℧N` is torsionless, so `coker φ_N = 0` and `N` is reflexive.

(E2) ⟹ (E3): `ΩG` is a syzygy, hence torsionless, and semi-GP because
`Ext^i(ΩG,A) = Ext^{i+1}(G,A) = 0`. Apply (E2).

(E3) ⟹ (E1): `ker φ_G ≅ coker φ_{ΩG} = 0` by Lemma P60-1. ∎

So the kernel may be moved one step along the syzygy: instead of
proving torsionlessness of an arbitrary member of `⊥A`, it suffices to
prove reflexivity of the members of `⊥A` that are already torsionless.
That is the smallest gap the thread has: ONE degree of torsionfreeness,
on modules that already have the previous one.

## 2. A conditional form, for the record

**(E10)** SNC holds on the left AND `⊥A` is closed under `G ↦ im φ_G`.

This implies `GSC(A)` but is not known to be implied by it in the
stated shape. Proof of the implication: for `G` semi-GP with
`K = ker φ_G`, `G/K = im φ_G` semi-GP forces `K^* = Ext^1(G/K,A) = 0`
and `Ext^j(K,A) = Ext^{j+1}(G/K,A) = 0`, so `K` is totally
`A`-orthogonal, so `K = 0` by SNC. Recorded because claim 68(d) buys
SNC on the left outright when the Euler vector is nonvanishing, which
turns (E10) into a single closure property of `⊥A`.

## 3. What this note is for

Three of the forms above were derived twice in this thread from
different directions before the duplication was noticed (claims 13 and
63; claims 41 and 66). The cost each time was a full stratum. Before
opening a new reduction, check it against this list.
