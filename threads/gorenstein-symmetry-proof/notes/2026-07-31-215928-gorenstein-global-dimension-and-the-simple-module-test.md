# Stratum P-48: the Omega-mho quiver, Gorenstein global dimension, and the simple-module test

Date: 2026-07-31T21:59:28+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Closes the standing frontier item of P-43 (read Ringel--Zhang section 4
and cross it with the campaign) and turns the reading into a new
reduction of the kernel: at `id(_AA) = n < ∞`, GSC is equivalent to
finiteness of the Gorenstein global dimension, whose finitely generated
shadow is a test on the finitely many simple modules.

## 1. The `Ω℧`-quiver: both half-lines

Source: Ringel--Zhang, arXiv:1808.01809v2, local TeX
`references/items/arxiv/1808.01809v2/source/arxiv-source.tex`.
Locators: 4.1 definition 640-665 (arrow `[Z] → [ΩZ]` exists iff
`0 → ΩZ → P → Z → 0` is an `Ω℧`-sequence; at most one arrow starts and
one ends at each vertex, 662-665); component classification 672-676;
the remark "`A` is left weakly Gorenstein provided that there is no
`Ω℧`-component of the form `-ℕ`" 677-679; 4.2 (`A`-dual of an
`Ω℧`-sequence) 686-760; 4.3 (paths vs. approximation sequences)
761-878; 4.4 (Proposition and Lemma `K(℧^{i-1}M) ≅ Ext^i(Tr M, A)`)
881-975; 4.5 Summary 977-1042.

Convention: a subset `I ⊆ Z` is a quiver with an arrow `z → z-1`.
Components are `A_n`, `Ã_n`, `-ℕ`, `ℕ`, `Z`. Vertices are the
isomorphism classes of indecomposable non-projective modules. Read out
of 4.5:

```text
starts an infinite path            ⟺  semi-Gorenstein-projective
ends an infinite path              ⟺  ∞-torsionfree (Tr M semi-GP)
both                               ⟺  Gorenstein-projective
starts a path of length exactly t  ⟺  Ext^i(M,A) = 0 for i ≤ t, ≠ 0 at t+1
ends a path of length t            ⟺  M is t-torsionfree
```

In `-ℕ` every vertex starts an infinite path and none ends one; in `ℕ`
every vertex ends an infinite path and none starts one; in `Z` and
`Ã_n` every vertex does both; in `A_n` neither.

**Lemma P48-1.** `A` is left weakly Gorenstein `⟺` its `Ω℧`-quiver has
no component of type `-ℕ`.

Proof. Semi-Gorenstein-projectivity and Gorenstein-projectivity are
both closed under summands, so it is enough to test indecomposables. A
semi-Gorenstein-projective non-Gorenstein-projective indecomposable
starts an infinite path and does not end one, so its component is
`-ℕ` by the table; conversely every vertex of a `-ℕ` component is such
a module. ∎ (RZ state the "if" half at line 677.)

**Corollary P48-2.** `A` is right weakly Gorenstein `⟺` its
`Ω℧`-quiver has no component of type `ℕ`.

Proof. Right weak Gorensteinness of `A` is left weak Gorensteinness of
`A^op`, i.e. no `-ℕ` component over `A^op` (P48-1), i.e. no `ℕ`
component over `A` by the `A`-duality bijection 4.5(5). ∎

So both sides live on one quiver, and 4.5(4)/(5) say `A`-duality
matches `A_n` with `A_n` and swaps `ℕ` with `-ℕ`.

**Theorem P48-3 (quiver form of the kernel).** Let `id(_AA) = n < ∞`.
Then the `Ω℧`-quiver of `A` has no component of type `ℕ` (free, claim
48(a) mirrored). GSC for `A` `⟺` it has no component of type `-ℕ`
(claim 48(b)(2)) `⟺` every component is of type `A_n`, `Ã_n` or `Z`.

The two forbidden shapes are exchanged by `A`-duality; the free half
kills one orientation and the conjecture asks for the other.

**The counterexample tower is the missing component.** A `-ℕ`
component of `A` is `[X] → [ΩX] → [Ω²X] → ⋯` with `X`
semi-Gorenstein-projective and not torsionless. Applying `Tr` gives a
`ℕ` component of `A^op` with vertices `Tr(Ω^j X)`: the arrow
`[Tr(Ω^{j+1}X)] → [Tr(Ω^j X)]` is the identification
`Ω(Tr(Ω^{j+1}X)) = Tr(Ω^j X)`, which is the four-term sequence of P-46
section 4 with its obstruction `Ext^1(Ω^{j+1}X, A) = 0`. Vertex `j`
starts a path of length exactly `j`, i.e. `grade(Tr(Ω^j X)) = j+1`.
That is claim 48(d) verbatim, now with a structural reason: the tower
*is* a component, and the grades are its coordinate.

**P-47 in the quiver.** For `A = kQ/(α², βα)`: `S_1` is torsionless
(`S_1 ≅ span{α} ⊆ P(1)`) but not reflexive (`S_1^{**}` has dimension
2), and `Ext^1(S_1, A) ≠ 0`. So `[S_1]` ends a path of length exactly
1 and starts no arrow: a sink in a finite `A_m` component. Consistent
with `rad² = 0` being left weakly Gorenstein (claim 49(a)).

## 2. The `∞`-torsionfree form of the kernel

**Proposition P48-4.** For any artin algebra, `A` is left weakly
Gorenstein `⟺` every `∞`-torsionfree right `A`-module is
Gorenstein-projective.

Proof. `Tr` is an involution on indecomposable non-projective modules
exchanging the sides, `M` is `∞`-torsionfree `⟺` `Tr M` is semi-GP
(4.5(2')), and `M` is GP `⟺` `Tr M` is GP (4.5(1')+(2')+(3)). Now
transport. ∎

New condition for claim 48(b): with `id(_AA) = n < ∞`, add

```text
(11) every ∞-torsionfree right A-module is Gorenstein-projective.
```

`∞`-torsionfree `+` semi-Gorenstein-projective `=` totally reflexive
is the Auslander--Bridger decomposition; the implication
"`∞`-torsionfree `⟹` totally reflexive" is false in general
(Jorgensen--Şega; RZ 4.6 lines 1044-1060 and section 6). GSC at
`id(_AA) < ∞` is exactly that implication, on the side opposite to the
one where the hypothesis lives. The free half is the same sentence for
left modules.

## 3. Gorenstein global dimension: the main reduction

Write `Gpd` for Gorenstein projective dimension of arbitrary (not
necessarily finitely generated) modules and
`lGgldim(R) = sup{Gpd(M) : M ∈ Mod R}`.

Audited: D. Bennis, N. Mahdou, *Global Gorenstein dimensions*, Proc.
Amer. Math. Soc. 138 (2010) 461-465, arXiv:math/0611358v4, local TeX
`references/items/arxiv/math-0611358v4/source/arxiv-source.tex`.
Locators: Theorem 1.1 `sup{Gpd} = sup{Gid}` at 170-173 with proof
249-292; Lemma 2.1 at 199-207; strongly Gorenstein
projective/injective 213-234; Corollary 1.2 at 181-188 with proof
294-312; Remark 2.5 (`lGgldim = rGgldim` for Noetherian rings, citing
Enochs--Jenda Thm 12.3.1) 314-322; Corollary 2.7 (Iwanaga) 348-360.
The Noetherian case of Theorem 1.1 is [Enochs--Jenda, *Relative
homological algebra*, Thm 12.3.1] (line 166-167). Unaudited leaves
inside their proof: Holm, JPAA 189 (2004), Thms 2.18-2.25, and Holm,
PAMS 132 (2004), Thm 2.2 (neither on arXiv; PDF extraction
unavailable, `fitz` missing).

Two free facts at `id(_AA) = n < ∞`, for arbitrary modules:

(a) `id(Q) ≤ n` for every projective left module `Q`. Over a Noetherian
ring arbitrary direct sums of injectives are injective, so
`id(⊕_I A) ≤ n`, and `Q` is a summand of such a sum.

(b) Hence `Ext^{>n}(M, Q) = 0` for every left module `M` and projective
`Q`: **every `n`-th syzygy of every left module lies in `⊥(Proj)`.**

**Lemma P48-5.** If `Gid(M) ≤ n` for every left `R`-module `M`, then
`pd(E) ≤ n` for every injective left `R`-module `E`.

Proof. For `G` Gorenstein injective and `E` injective, `Ext^j(E,G) = 0`
for `j ≥ 1`: the right half of a complete injective resolution of `G`
is an injective coresolution, and `Hom(E,-)` leaves the whole complete
resolution exact, so the cohomology of `Hom(E, I^{≥0})` vanishes in
positive degrees. Now take any `N` and a coresolution
`0 → N → G^0 → ⋯ → G^n → 0` by Gorenstein injectives. Splitting it
into short exact sequences and shifting, `Ext^{n+1}(E, N) ≅
Ext^{n}(E, C^1) ≅ ⋯ ≅ Ext^1(E, G^n) = 0`. As `N` was arbitrary,
`pd(E) ≤ n`. ∎

**Lemma P48-6.** If `Gpd(M) ≤ n` for every left `R`-module `M`, then
`id(_RR) ≤ n`.

Proof. Dual to the first paragraph of P48-5: `Ext^j(G, Q) = 0` for `G`
Gorenstein projective, `Q` projective, `j ≥ 1`; shifting along
`0 → G_n → ⋯ → G_0 → M → 0` gives `Ext^{n+1}(M, Q) = 0` for every `M`,
and `Q = R` with Baer's criterion gives `id(_RR) ≤ n`. ∎

**Theorem P48-7.** For any ring `R` with `lGgldim(R) = n < ∞`:
`id(_RR) ≤ n` and `pd(E) ≤ n` for every injective left `R`-module `E`.
Consequently an artin algebra `A` is Gorenstein if and only if
`lGgldim(A) < ∞`, and then `lGgldim(A) = id(_AA) = id(A_A)`.

Proof. `id(_RR) ≤ n` is P48-6. Bennis--Mahdou Theorem 1.1 gives
`Gid(M) ≤ n` for every `M`, and P48-5 gives `pd(E) ≤ n`. For an artin
algebra take `E = D(A_A)`, so `id(A_A) = pd(_A D(A)) ≤ n`, and `A` is
Gorenstein. The converse and the equality are the classical
Iwanaga direction (`id(_AA), id(A_A) ≤ n ⟹ Gpd(M) ≤ n` for all `M`).
∎

**Corollary P48-8 (kernel, syzygy form).** Let `id(_AA) = n < ∞`.
TFAE:

```text
(1) A is Gorenstein (GSC holds for A);
(2) lGgldim(A) < ∞;
(3) lGgldim(A) ≤ n;
(4) Ω^n M is Gorenstein-projective for every left A-module M.
```

By free fact (b), the modules in (4) are already in `⊥(Proj)`, so (4)
is the restriction of claim 48(b)(2) to the class of `n`-th syzygies.
The trade is exact: the test family shrinks from all of `⊥A` to the
`n`-th syzygies, at the cost of allowing infinitely generated modules.

## 4. The finitely generated shadow: only the simples matter

**Lemma P48-9.** For an artin algebra,
`sup{G-dim(M) : M ∈ mod A} = sup{G-dim(S) : S simple} = G-dim(A/J)`.

Proof. `G-dim` is subadditive on short exact sequences whose outer
terms have finite `G`-dimension, so induction along a composition
series bounds `G-dim(M)` by the maximum over the simple composition
factors. ∎

**Corollary P48-10.** Let `id(_AA) = n < ∞`. TFAE:

```text
(a) every finitely generated left A-module has finite G-dimension;
(b) every simple left A-module has finite G-dimension;
(c) Ω^n S is Gorenstein-projective for every simple left module S.
```

and each is implied by GSC for `A`. (Finiteness upgrades to the bound
`n` by the Auslander--Bridger formula
`G-dim(M) = sup{i : Ext^i(M,A) ≠ 0} ≤ id(_AA)`, and `Gpd = G-dim` for
finitely generated modules over a Noetherian ring.)

So the conjecture has a **finite computable necessary condition**: at
`id(_AA) = n < ∞`, run over the finitely many simple left modules and
test `Ω^n S ∈ gp(A)`. By free fact (b) each `Ω^n S` is already
semi-Gorenstein-projective, so the test is exactly whether `Ω^n S` is
`∞`-torsionfree, i.e. `Ext^i(Tr(Ω^n S), A) = 0` for all `i ≥ 1`
(RZ 4.4). When `Ω^n S` happens to be `Ω`-periodic the test is finite
(Lemma P46-1 / RZ 2.3: periodic and semi-GP implies GP), which is how
the periodic filter of claim 54(c) enters.

**Dichotomy for a counterexample.** A GSC counterexample either

```text
(i)  has a simple left module S with Ω^n S not Gorenstein-projective
     — detected by the finite test above; or
(ii) is a non-Gorenstein artin algebra in which every finitely
     generated module has finite G-dimension.
```

Horn (ii) is exactly the gap between the finitely generated and the
arbitrary-module forms of Corollary P48-8. It is where
Bennis--Mahdou's argument genuinely needs big modules: their Lemma 2.1
and their use of Holm's PAMS Thm 2.2 both quantify over all modules,
and the finitely generated version of their Horseshoe argument is
circular (it needs `pd(E) ≤ n` for injective `E`, which is the
conclusion).

## 5. What is proved and what is not

Proved here: P48-1, P48-2, P48-3, P48-4, P48-5, P48-6, P48-9, P48-10,
and Theorem P48-7 modulo the cited Bennis--Mahdou Theorem 1.1
(published, audited at the level of its own proof; its leaves in Holm's
two papers are not audited).

Not proved: horn (ii) of the dichotomy, i.e. whether finite
`G`-dimension of all finitely generated modules forces Gorensteinness
over an artin algebra. Nothing in this stratum resolves GSC.

## Canonical implications

- Claim 48(b): new equivalent conditions (11) `∞`-torsionfree right
  modules are GP, (12) `lGgldim(A) < ∞`, (13) `Ω^n(Mod A) ⊆ GProj(A)`.
- Claim 48(d): the tower `Tr(Ω^j X)` is identified as a `ℕ`-component
  of the `Ω℧`-quiver of `A^op`; the grade sequence is its coordinate.
- Claim 57 (new): the quiver form, the Ggldim reduction, the simple
  module test and the dichotomy.

## Frontier

1. Horn (ii): decide whether an artin algebra all of whose finitely
   generated modules have finite `G`-dimension must be Gorenstein.
   Audit Holm, PAMS 132 (2004) Thm 2.2 (needs a non-arXiv lookup) and
   search for an artin-algebra statement.
2. Prove Corollary P48-8(4) directly for big modules: the free half
   plus direct-limit/cotorsion machinery (Šťovíček, Bazzoni) now has a
   concrete target, `Ω^n M ∈ GProj` for arbitrary `M`.
3. Sibling counterexample thread: for each candidate with
   `id(_AA) = n < ∞`, compute `Ω^n S` for the simple left modules and
   test Gorenstein-projectivity. This is the cheapest known necessary
   condition for a counterexample.
4. Unchanged main target (claim 55(d)): at `id(_AA) < ∞`, `Tr M`
   torsionless for every finitely generated `Ω`-periodic right `M`.
