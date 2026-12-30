# Stratum P-49: GSC is a finite test on the simple modules

Date: 2026-07-31T22:06:34+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

P-48 left a dichotomy: a GSC counterexample either fails a finite test
on the simple modules, or is a non-Gorenstein artin algebra all of
whose finitely generated modules have finite `G`-dimension. The second
horn does not exist. The literature closes it, and the test becomes an
equivalence.

## 1. Audit

Xiao-Wu Chen, *Gorenstein homological algebra of artin algebras*,
arXiv:1712.04587v1, local TeX
`references/items/arxiv/1712.04587v1/source/arxiv-source.tex`.
Locators (all line numbers in that file):

```text
1653-1668   definition of Gorenstein artin algebra, G.dim A
1704-1718   Thm 3.x  A is d-Gorenstein ⟺ A-Gproj = Ω^d(A-mod)
1846-1862   Thm 3.y  A is d-Gorenstein ⟺ A-GProj = Ω^d(A-Mod),
                     plus GProj = {M : Ext^i(M,A)=0 ∀i≥1} and the two
                     cotorsion pairs
2333-2341   definition of GP.dim and gl.GP.dim (ALL modules)
2509-2532   Lemma (Auslander--Buchweitz) finite GP-coresolution
2547-2585   Prop: for M of FINITE GP.dim, GP.dim M ≤ n ⟺
                     Ext^i(M,A) = 0 for i ≥ n+1
2593-2601   Prop (Auslander--Buchweitz) two-out-of-three for finite
                     GP.dim, and closure under summands
2609-2618   Cor: GP.dim M ≤ max{GP.dim L, GP.dim N} for
                     0 → L → M → N → 0
2626-2655   Thm: GP.dim M ≤ n ⟺ any n-th kernel over
                     Gorenstein-projectives is Gorenstein-projective
2657-2670   Cor: A is Gorenstein ⟺ gl.GP.dim A < ∞, and then
                     G.dim A = gl.GP.dim A
2702-2717   Prop: gl.GP.dim A = sup{GP.dim M : M ∈ A-mod}, proved by
                     the radical filtration and reduced to the simples
```

Attributions given there: the Gorenstein criterion is implicit in
Auslander--Reiten, *Cohen-Macaulay and Gorenstein artin algebras*,
Progress in Math. 95 (1991) 221-245, Prop. 4.2, and is Beligiannis,
J. Algebra 288 (2005) 137-211, Prop. 3.10; the Auslander--Buchweitz
inputs are Mém. Soc. Math. France 38 (1989) 5-37.

The proof of the last Proposition is the point. `J = rad A` is
nilpotent, so **every** `A`-module, finitely generated or not, has the
finite filtration `M ⊇ JM ⊇ J²M ⊇ ⋯ ⊇ J^m M = 0` with semisimple
factors. `GP.dim` of an arbitrary direct sum is the supremum of the
summands' and `GP.dim` is subadditive on short exact sequences (2609),
so

```text
gl.GP.dim A = max{ GP.dim S : S simple }        (finitely many S)
```

This is exactly the step that fails for general rings and is why
Bennis--Mahdou (P-48 §3) had to quantify over big modules. Over an
artin algebra the gap is empty.

## 2. The finite test

**Theorem P49-1.** Let `A` be an artin algebra with
`id(_AA) = n < ∞`. The following are equivalent:

```text
(1) A is Gorenstein  (GSC holds for A, and then id(A_A) = n);
(2) every simple left A-module has finite Gorenstein-projective
    dimension;
(3) GP.dim(S) ≤ n for every simple left A-module S;
(4) Ω^n S is Gorenstein-projective for every simple left module S;
(5) Ω^n(A/J) is Gorenstein-projective.
```

Proof. (1) ⟺ (2): `gl.GP.dim A = max_S GP.dim(S)` (the Proposition at
2702) and `A` Gorenstein `⟺ gl.GP.dim A < ∞` (the Corollary at 2657).
(2) ⟹ (3): for `M` of finite `GP.dim`,
`GP.dim M = sup{i : Ext^i(M,A) ≠ 0}` (the Prop at 2547), and
`id(_AA) = n` forces `Ext^{>n}(S, A) = 0`. (3) ⟺ (4): the Theorem at
2626 with the projective resolution of `S`. (4) ⟺ (5): `A/J` is the
direct sum of the simples and `Ω` commutes with finite sums. ∎

So, per algebra, GSC is a **finite** test: `A` has finitely many
simple left modules, and one only has to decide Gorenstein-
projectivity of the finitely many modules `Ω^n S`.

The whole conjecture is now:

```text
GSC ⟺ for every artin algebra A with id(_AA) = n < ∞,
       Ω^n(A/rad A) is Gorenstein-projective.
```

## 3. What the test actually asks

Fix `id(_AA) = n < ∞` and a simple left module `S`, and put
`G = Ω^n S`.

- `G` is semi-Gorenstein-projective for free:
  `Ext^i(G, A) ≅ Ext^{i+n}(S, A) = 0` for `i ≥ 1`.
- So `G` is Gorenstein-projective `⟺` `G` is `∞`-torsionfree `⟺`
  `Tr G` is semi-Gorenstein-projective `⟺`
  `Ext^i_{A^op}(Tr G, A) = 0` for all `i ≥ 1`
  `⟺ ℧^{i-1}G` is torsionless for all `i ≥ 1` (Ringel--Zhang 4.4).
- The first layer is free: `G = Ω^n S` is a submodule of a projective,
  hence torsionless, so `Ext^1(Tr G, A) = 0` automatically (`n ≥ 1`;
  if `n = 0` the algebra is self-injective and there is nothing to
  prove). The first real condition is `Ext^2(Tr G, A) = 0`, i.e.
  **`Ω^n S` is reflexive**, then 3-torsionfree, and so on.

So the kernel, in its smallest known form:

```text
At id(_AA) = n < ∞, show that Ω^n S is m-torsionfree for every m
and every one of the finitely many simple left modules S.
```

By claim 48(a) mirrored the corresponding statement on the other side
is free, and by claim 57(a) failure means the `Ω℧`-quiver of `A` has a
`-ℕ` component; the new content is that the component may be taken to
contain some `Ω^n S`.

## 4. Counterexample anatomy, sharpened

A GSC counterexample `A` with `id(_AA) = n` now must have a **simple**
left module `S` with `Ω^n S` semi-Gorenstein-projective and not
Gorenstein-projective. Consequences.

- The witness `X` of claim 48(b)(3) can be taken inside the finite
  list `{Ω^n S_1, …, Ω^n S_r}`, up to walking to the source of its
  `-ℕ` component: `Ω^n S_i = Ω^k X` for some `k ≥ 0`.
- The obstruction tower of claim 48(d)/52 is then generated by a
  simple module: the `ℕ`-component of the `Ω℧`-quiver of `A^op` may
  be taken to contain `Tr(Ω^n S)`.
- For the sibling counterexample thread this is a complete finite
  recipe: compute `n = id(_AA)`, require it finite, compute `Ω^n S`
  for each simple `S`, and test `∞`-torsionfreeness. Any failure is a
  counterexample to GSC; success for all `S` proves the algebra
  Gorenstein.
- Special case: if `A` is CM-free (`gp(A) = proj A`) and
  `id(_AA) = n < ∞`, then `A` is Gorenstein `⟺ pd S ≤ n` for every
  simple `⟺ gl.dim A ≤ n`. So for CM-free algebras GSC says exactly
  that finite left self-injective dimension forces finite global
  dimension.

## 5. Effect on P-48

Claim 57(f)'s second horn is excluded: over an artin algebra
"every finitely generated module has finite `G`-dimension" already
implies Gorenstein, by §1. Claim 57(e)'s test is therefore not only
necessary but sufficient. Claim 57(c),(d) stay as recorded (they hold
over any ring), but for artin algebras Chen's Corollary at 2657 gives
the same conclusion without Bennis--Mahdou and without Holm's two
unaudited leaves — the preferred citation from now on.

## Canonical implications

- Claim 58 (new): Theorem P49-1, the shape of the test, the sharpened
  counterexample anatomy.
- Claim 57(e),(f): amended — the test is an equivalence, the second
  horn is empty.
- Claim 48(b): a new equivalent condition (14) `Ω^n(A/J) ∈ gp(A)`.

## Frontier

1. Main target, now finite: at `id(_AA) = n < ∞` show `Ω^n S` is
   `m`-torsionfree for all `m`, for the finitely many simple left
   modules `S`. First open layer: `Ω^n S` reflexive.
2. Cross with the periodic form: if `Ω^n S` is `Ω`-periodic the test
   is decided immediately (claim 55(a)), so a counterexample needs a
   non-periodic `Ω^n S`; combine with claim 54(c).
3. Sibling counterexample thread: implement the finite recipe of §4.
4. Look for classes of algebras where `Ω^n S` is forced to be
   reflexive — these become new known GSC classes.
