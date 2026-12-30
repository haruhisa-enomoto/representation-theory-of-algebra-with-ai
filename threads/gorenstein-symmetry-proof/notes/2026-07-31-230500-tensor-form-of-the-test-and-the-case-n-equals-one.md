# Stratum P-53: tensor form of the test, and the case n = 1

Date: 2026-07-31T23:05:00+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Three items: a duality dictionary turning the `Ext`-conditions of the
finite test into `Tor`-conditions against `D(A)`, two reflexivity
criteria that fall out of it, and the resulting sharp form of GSC at
`id(_AA) = 1`.

## 1. Duality dictionary

Write `DA = D(_AA)` for the right module and `AD = D(A_A)` for the left
module, so `pd(DA_A) = id(_AA)` and `pd(_A AD) = id(A_A)`.

**Lemma P53-1.** For every left module `M` and right module `Z`,

```text
Ext^j_A(M, A)      ≅ D Tor_j^A( DA, M ) ,
Ext^j_{A^op}(Z, A) ≅ D Tor_j^A( Z, AD ) .
```

Proof. `_AA = D(DA)` and `Hom_A(M, D(X)) ≅ D(X ⊗_A M)` for a right
module `X`; take `X = DA`. Both sides are exact in `D` and additive, so
resolving `M` projectively identifies the derived functors. Mirrored
for `Z`. ∎

The first identity re-proves `Ext^{>n}(-, A) = 0` at `id(_AA) = n` from
`pd DA = n`. The second is the one that matters: the unknown side of
GSC is exactly the `Tor`-vanishing of right modules against the left
module `AD`, whose projective dimension is `id(A_A)`.

## 2. Torsionlessness and reflexivity as one map

Auslander's four-term sequence: for `M` finitely generated with
minimal presentation `P_1 → P_0 → M → 0`, any left module `Y`, and the
natural map `ν_Y : M^* ⊗_A Y → Hom_A(M, Y)`,

```text
0 → Tor_2(Tr M, Y) → M^* ⊗_A Y →^{ν_Y} Hom_A(M,Y) → Tor_1(Tr M,Y) → 0 .
```

(Proof: split `Tr M` as `0 → B → P_1^* → Tr M → 0`,
`0 → M^* → P_0^* → B → 0`, use `P_i^* ⊗ Y ≅ Hom(P_i, Y)` and
`Hom(M,Y) = ker(Hom(P_0,Y) → Hom(P_1,Y))`.)

Take `Y = AD`, so `Hom_A(M, AD) ≅ D(M)`, and apply Lemma P53-1:

**Theorem P53-2.** For every finitely generated left module `M`, with
`ν : M^* ⊗_A D(A_A) → D(M)` the natural map,

```text
K(M) = ker φ_M   ≅ D coker ν ,      coker φ_M ≅ D ker ν .
```

Hence `M` is torsionless iff `ν` is onto, and reflexive iff `ν` is
bijective. (Check: `M = A` gives `ν : A ⊗ AD → D(A)`, an isomorphism.)

So the whole tower of claim 61 is a statement about one natural map
against the injective cogenerator, and the finite test of claim 60/61
becomes: for each simple `S` and `G = Ω^{e(S)}S`,

```text
G^* ⊗_A D(A_A) → D(G)   bijective,  and
Tor_j( G^*, D(A_A) ) = 0  for all j ≥ 1 .
```

**Corollary P53-3.** For every `M`, `coker φ_{M^*} ≅ (coker φ_M)^*`; in
particular `M^*` is reflexive iff `grade(coker φ_M) ≥ 1`, and `M`
reflexive implies `M^*` reflexive.

Proof. `(φ_M)^* ∘ φ_{M^*} = id_{M^*}`, so `φ_{M^*}` is a split
monomorphism and `coker φ_{M^*} ≅ ker((φ_M)^*)`. Factor `φ_M` as an
epimorphism onto its image followed by the inclusion of the image;
dualizing the epimorphism gives a monomorphism, and dualizing
`0 → im φ_M → M^{**} → coker φ_M → 0` gives
`ker((φ_M)^*) = (coker φ_M)^*`. ∎

## 3. `id(_AA) = 1`

**Theorem P53-4.** Let `id(_AA) = 1`. The following are equivalent:

```text
(1) A is Gorenstein (equivalently id(A_A) = 1);
(2) every torsionless left module is Gorenstein-projective;
(3) every torsionless left module is reflexive;
(4) every torsionless left module is 2-torsionfree;
(5) every right module W with Ext^1(W,A) = 0 has Ext^2(W,A) = 0.
```

Proof. `Ω^1(mod A)` is exactly the class of torsionless modules, so
(1) ⟺ (2) is claim 48(b)(13) at `n = 1`. Every torsionless `N` is
`Ω M` for some `M`, so `Ext^i(N,A) = Ext^{i+1}(M,A) = 0` for `i ≥ 1`:
torsionless modules are semi-Gorenstein-projective for free, and (2)
says they are `∞`-torsionfree. (3) ⟺ (4) is the definition. (3) ⟹ (2):
if `N` is torsionless then `K(℧N) = coker φ_N = 0` (claim 61(a)), so
`℧N` is torsionless, hence reflexive by (3), and inductively every
`℧^j N` is torsionless; so `N` is `∞`-torsionfree, and being semi-
Gorenstein-projective it is Gorenstein-projective. (2) ⟹ (3) since
Gorenstein-projective modules are reflexive.
(3) ⟺ (5): `N ↦ Tr N` is a bijection between torsionless left modules
without projective summands and right modules `W` with
`Ext^1(W,A) = 0` without projective summands (`Tr Tr = id`), and
`coker φ_N = Ext^2(Tr N, A)`. ∎

**Corollary P53-5 (claim 48(d) is an equivalence at `N = n`).** Let
`id(_AA) = n < ∞`. Then `A` is Gorenstein iff every right module `W`
with `Ext^i(W,A) = 0` for `1 ≤ i ≤ n` has `Ext^{n+1}(W,A) = 0`.

Proof. (⟸) is claim 48(d) with `N = n`. (⟹) if `A` is Gorenstein then
`id(A_A) = n`, so `Ext^{n+1}(W,A) = 0` for every right module `W`. ∎

So the "gap" hypothesis of claim 48(d) is not merely sufficient: at
`N = n` it is equivalent to GSC for that algebra. Its content is that
no right module can have its `Ext`-vanishing interrupted exactly at
`n + 1`.

## Canonical implications

- Claim 62 (new): Lemma P53-1, Theorem P53-2, Corollary P53-3,
  Theorem P53-4, Corollary P53-5.
- Claim 48(d): upgraded to an equivalence at `N = n`.
- Claim 61: the layers restate as `Tor_j(G^*, D(A_A)) = 0`.

## Frontier

1. `n = 1` is now a single clean question: is every torsionless left
   module over an algebra with `id(_AA) = 1` reflexive? Equivalently,
   can a right module have `Ext^1(W,A) = 0` and `Ext^2(W,A) ≠ 0` over
   such an algebra? Settling this is the smallest open case of GSC in
   this thread's coordinates.
2. The tensor form (Theorem P53-2) puts the test against `D(A_A)`,
   whose projective dimension is the unknown side. A bound on
   `Tor`-vanishing against `D(A_A)` from the known side would close
   the case.
