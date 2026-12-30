# Stratum P-42: the free Auslander-type half, and GSC as collapse of the right syzygy tower

Date: 2026-07-31T20:48:08+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

P-41 named the kernel (GSC ⟺ left weak Gorensteinness at finite left
`id`). This stratum audits the two recent papers that bear on that
kernel, corrects the attribution of the free half, and extracts what
is genuinely free at `id(_AA) < ∞`. The payoff is a new equivalent
form of GSC that is not about `⊥A` at all: at finite left `id`, GSC is
exactly the collapse of the RIGHT infinite-syzygy tower onto
Gorenstein-projectives.

Conventions as in the campaign: `A` an Artin algebra, `id(_AA)` the
left and `id(A_A)` the right self-injective dimension,
`⊥M = {X : Ext^{≥1}(X, M) = 0}`, `gp(-)` Gorenstein-projectives,
`Ω^∞(mod A) = ∩_k Ω^k(mod A)` the infinite-syzygy category,
`T(mod A)` the `∞`-torsionfree modules (`Tr M ∈ ⊥(A_A)`),
`⊥_{≥m+1}M = {X : Ext^{≥m+1}(X, M) = 0}`.
Huang's `id_R R` is our `id(_AA)`; his `id_{R^op} R` is our `id(A_A)`.

## 1. Sources audited (line locators)

`references/items/arxiv/2408.05468v1/source/arxiv-source.tex`
(Z. Huang, *Auslander-type conditions and weakly Gorenstein
algebras*):

- Definition 2.4 (module `G_∞(m)`: `fd_R E^i(M) ≤ i + m` for all
  `i ≥ 0`; `G_∞(0)` = Auslander condition), lines 430-434.
- [H5, Example 4.2(3)] quoted at lines 444-446: `id_{R^op}R ≤ m`
  implies every left module is `G_∞(m)`.
- Lemma 4.1 with full proof (horseshoe + splitting), lines 671-712;
  Remark 4.2 (same proof for arbitrary rings), 714-719.
- Definition of left/right weakly Gorenstein (Ringel--Zhang),
  lines 721-724.
- Proposition 4.3 (1)(2), lines 726-751.
- Lemma 4.4 (finitely many indecomposable injectives ⟹ uniform `pd`
  bound), lines 753-767.
- Theorem 4.6 (`_RR ∈ G_∞(m)` + `id_R R < ∞` ⟺ `_RR ∈ G_∞(m)` +
  Gorenstein), lines 773-811; `(2) ⟹ (1)` is cited to the symmetric
  version of [H1, Corollary 3] = Huang, *Selforthogonal modules with
  finite injective dimension II*, J. Algebra **264** (2003) 262-268.
- Proposition 4.7 (`id_R R < ∞ ⟹ R right weakly Gorenstein`, plus two
  converses), lines 813-838.
- Corollary 4.8 (WGSC ⟹ GSC, short proof), lines 840-852.
- Theorem 4.9 (two-sided Auslander-type ⟹ GSC + WGSC), lines 854-877.
- Theorem 4.10 (left quasi Auslander `_RR ∈ G_∞(1)` ⟹ GSC),
  lines 879-905.
- Ultimately closed injective coresolutions, the list of ultimately
  closed and torsionless-finite families, and the note that
  one-sided ultimately closedness gives weak Gorensteinness on the
  other side: lines 938-971.
- Corollary 4.12 (Auslander condition ⟹ Gorenstein ⟺ left or right
  weakly Gorenstein), lines 972-990.

`references/items/arxiv/2602.00932v2/source/V11-long.tex`
(V. Becerril, precovers/Gorenstein categories): `\gorro = ∧`,
`\cogorro = ∨` at lines 174-176; strongly FP-injective definition at
line 307; Theorem `GlobalP` and Proposition `CorSpli` at lines
406-425; Theorem `Global-Inj` and Proposition `CorSilp` at lines
500-522.

## 2. Attribution correction: the free half is literature

Claim 48(a) (`id(_AA) < ∞ ⟹ A right weakly Gorenstein`, mirrored) is
NOT new. It is Huang's Proposition 4.7, first assertion (line
815-817), proved there from the symmetric versions of [HT,
Lemma 3.4] (Huang--Tang, JPAA **161** (2001) 167-176) and [RZ,
Theorem 1.2]. The framing "GSC is the uncrossed half" is likewise
[RZ, p.33] plus Huang's Corollary 4.8, whose proof is line-for-line
the campaign's claim 4 + free-half argument. The campaign's
derivation stands as an independent re-proof; the status of claim
48(a) drops to `proved/literature`.

Huang's Proposition 4.7 also proves a genuinely stronger fact than
the campaign had: the coresolution hypothesis can be weakened from
`id(_AA) < ∞` to "`_AA` has an ultimately closed injective
coresolution" (lines 938-948). That is what makes §5(c) below work.

## 3. What is free at `id(_AA) = n < ∞`

**(F1)** `A` is right weakly Gorenstein:
`⊥(A_A) ∩ mod A^op = gp(A^op)` [Huang Prop 4.7].

**(F2)** Every indecomposable injective right module has projective
dimension `≤ n`; hence EVERY right module is `G_∞(n)^op`, in
particular `A_A ∈ G_∞(n)^op`.

Proof. The indecomposable injective right modules are exactly the
`D(_AP)` with `P` indecomposable projective left, and
`pd_{A^op} D(P) = id_A(P) ≤ id(_AA) = n` because `P | _AA`. Flat and
projective dimension agree for these (finitely generated over an
Artin algebra), so `fd_{A^op}E^i(M) ≤ n ≤ i + n` for every right `M`
and every `i`. ∎ (This is [H5, Example 4.2(3)] read on the other
side.)

**(F3)** `Ω^∞(mod A) = T(mod A)` (LEFT modules): infinite-syzygy =
`∞`-torsionfree. By [HI, Theorem 3.4] applied to (F2), as used in
Huang's proof of Prop 4.7 (line 833-836). Leaf [HI] not audited
locally.

**(F4)** `Ω^n(mod A) ⊆ ⊥(_AA) ∩ mod A`: every `n`-th syzygy left
module is semi-Gorenstein-projective, by dimension shift against
`id(_AA) ≤ n`.

Note the crossing pattern: everything free at finite LEFT `id` is a
statement about RIGHT modules (F1, F2) or about the left tower (F3,
F4); the missing piece is always the uncrossed one.

## 4. Theorem P42-1 (tower-collapse form of GSC)

Let `id(_AA) = n < ∞`. TFAE:

1. `id(A_A) < ∞` (then `= n`, so `A` is Gorenstein);
2. there is `m ≥ 0` with `Ω^∞(mod A^op) ⊆ ⊥_{≥m+1}(A_A)`, i.e.
   `Ext^{≥m+1}_{A^op}(M, A) = 0` for every infinite-syzygy right
   module `M`;
3. `Ω^∞(mod A^op) = gp(A^op)`;
4. `Ω^∞(mod A^op) ⊆ ⊥(A_A)`.

Moreover (2) gives the bound `id(A_A) ≤ n + m`.

Proof. (1) ⟹ (3): if `A` is Gorenstein with `id = n` on both sides
then `Gpd M ≤ n` for every right module [EJ, Theorem 12.3.1], and an
`n`-th syzygy of a module of `Gpd ≤ n` is Gorenstein-projective; so
`Ω^∞ ⊆ Ω^n ⊆ gp`, and `gp ⊆ Ω^∞` always.
(3) ⟺ (4): `gp(A^op) ⊆ ⊥(A_A)` always, and by (F1)
`⊥(A_A) ∩ mod A^op = gp(A^op)`.
(3) ⟹ (2): take `m = 0`.
(2) ⟹ (1): apply Huang's Lemma 4.1 over `A^op` to `M = A_A`. Its
first hypothesis is (2); its second hypothesis — a uniform `n'` with
`pd_{A^op}E^i(A_A) ≤ n'` for `i ≥ n' + m + 1` — is free by (F2) with
`n' = n`. Hence `id(A_A) ≤ n + m`. Zaks then forces equality with
`n`. ∎

So, at finite left `id`, GSC is exactly the statement that the right
infinite-syzygy tower has already stopped: `Ω^∞ = gp` on the right.
Equivalently, by (F1), the two right-hand categories `⊥(A_A)` and
`Ω^∞(mod A^op)` — which always sandwich `gp(A^op)` from above and
below respectively — must meet.

### Corollary P42-2 (two new entries in the claim-48(b) list)

Let `id(_AA) = n < ∞`. Each of the following is equivalent to GSC for
`A`:

- (11) every `X ∈ ⊥(_AA)` is an infinite syzygy;
- (12) every `X ∈ ⊥(_AA)` is `∞`-torsionfree.

Proof. `T(mod A) ⊆ Ω^∞(mod A) ⊆ Ω^1(mod A) ⊆ {torsionless}`
[AB, Theorem 2.17], so (11) and (12) each imply claim 48(b)(3),
hence GSC. Conversely GSC gives `⊥(_AA) ∩ mod A = gp(A) ⊆ T(mod A)`. ∎

Reading: at finite left `id`, one step of torsionlessness for
semi-Gorenstein-projective modules already forces all of them. There
is no intermediate regime to search — the campaign's P-33 target
(`⊥A ⊆ Sub(_AA)`) cannot be attacked "one syzygy at a time".

## 5. Theorem P42-3 (Auslander-type criterion) and the visibility corollary

Let `id(_AA) < ∞`. TFAE:

1. `A` is Gorenstein;
2. `_AA ∈ G_∞(m)` for some `m ≥ 0`;
3. every indecomposable injective left module occurring in the
   minimal injective coresolution of `_AA` has finite projective
   dimension.

Proof. (2) ⟺ (3) by Lemma 4.4 and because the coresolution is finite
(`fd = pd` for these finitely generated modules). (1) ⟹ (2) is (F2)
read on the left: `id(A_A) < ∞` makes every left module `G_∞(m)`.
(2) ⟹ (1) is Huang's Theorem 4.6 `(2) ⟹ (1)`, whose engine is the
symmetric version of [H1, Corollary 3] (leaf not audited locally). ∎

**Visibility corollary.** A GSC counterexample with `id(_AA) = n`
carries an indecomposable injective left module of INFINITE
projective dimension that actually occurs in the minimal injective
coresolution `0 → _AA → E^0 → ⋯ → E^n → 0`. Dually (apply `D`): the
minimal projective resolution of the right module `D(_AA)`, which has
length exactly `n`, contains an indecomposable projective right
module of infinite injective dimension.

The dual form is the right-side companion of claim 2 (`X = Ω^n D(A)`
non-projective on the left). It localizes the failure to a finite,
explicitly computable list: the indecomposable summands of the `n + 1`
terms `E^i(_AA)`, equivalently the `P_i = D(E^i)` in the minimal
projective resolution of `D(_AA)_A`.

## 6. New known classes (imports)

Beyond claim 10 (`k`-Gorenstein for all `k` = Auslander condition):

(a) **Left quasi Auslander** (`_AA ∈ G_∞(1)`, i.e.
`fd_A E^i(_AA) ≤ i + 1` for all `i ≥ 0`): GSC holds
[Huang Theorem 4.10, engine [H1, Corollary 4]]. This is one-sided and
strictly weaker than the Auslander condition. WGSC is open here.

(b) **`_AA ∈ G_∞(m)` and `A_A ∈ G_∞(m')^op`** for some `m, m' ≥ 0`:
GSC and WGSC both hold, and Gorenstein ⟺ left weakly Gorenstein ⟺
right weakly Gorenstein [Huang Theorem 4.9].

(c) **Ultimately closed injective coresolutions.** If `A_A` has an
ultimately closed injective coresolution then `A` is left weakly
Gorenstein, so by claim 4 `id(_AA) < ∞ ⟹ A` Gorenstein; mirrored for
`_AA`. Hence GSC holds in full for every `A` such that both `_AA` and
`A_A` have ultimately closed injective coresolutions — in particular
for every algebra of ultimately closed type, since all the standard
families are left--right symmetric:

- finite global dimension;
- radical square zero;
- representation-finite;
- Loewy length `m` with `A/J^{m-1}` representation-finite
  [Tachikawa, LNM 351, p.110];
- torsionless-finite (Huang's argument at lines 954-963: torsionless-
  finite ⟹ ultimately closed type), hence all four families of
  claim 49(a).

So (c) strictly contains claim 49(a). New relative to the campaign's
boot list is the Loewy-length family: **a counterexample of Loewy
length `m` must have `A/J^{m-1}` representation-infinite.** At the
campaign's minimal open shape (two vertices, Loewy length 4,
non-monomial) this says `A/J^3` must be representation-infinite —
a hard restriction on a two-vertex algebra, and one the sibling
counterexample thread can test directly.

## 7. Audit verdict: Becerril, arXiv:2602.00932, does not close GSC

The paper states two GSC confirmations for Artin algebras
(Propositions `CorSpli`(ii), `CorSilp`(ii), announced at line 213).
Both are true but vacuous in the Artin case: each hypothesis already
implies the conclusion.

- `CorSpli` assumes `Proj(R) ⊆ SFI^∨` and `spli(R) = pd(Inj R) < ∞`.
  Over a noetherian ring, strongly FP-injective = FP-injective =
  injective (Baer: `Ext^1(R/I, E) = 0` for all finitely generated
  left ideals `I` already gives injectivity), so `SFI^∨` is the class
  of modules of finite injective dimension and the first hypothesis
  says `silp(R) = id(_RR) < ∞`. For an Artin algebra
  `spli(R) = pd(_R D(R)) = id(R_R)`. So both self-injective dimensions
  are finite by hypothesis.
- `CorSilp` assumes `Inj(R) ⊆ Flat(R)^∧` and `silp(R) < ∞`. The
  injective cogenerator `_R D(R_R)` is finitely generated, so finite
  flat dimension = finite projective dimension, i.e.
  `id(R_R) = pd(_R D(R)) < ∞`; again both sides are finite by
  hypothesis.

Over general rings the theorems (`silp = spli` under those
hypotheses) are genuine; only the Artin-algebra specialisation is
empty. Disposition: no action for this campaign, and no error to
report — unlike the Weiqing Li audit
([`gorenstein-symmetry-paper-review:R1--R2`](../../gorenstein-symmetry-paper-review/LEDGER.md)),
which found a false step.

## 8. Canonical implications

- Claim 48 status: (a) becomes `proved/literature` (Huang Prop 4.7);
  the list (b) gains conditions (11) and (12).
- Claim 50 (new): (F1)-(F4), Theorem P42-1, Corollary P42-2.
- Claim 51 (new): Theorem P42-3 with the visibility corollary, the
  three imported known classes, and the two audit verdicts.
- Attack map: the primary target moves from "`⊥A ⊆ Sub(_AA)`" to the
  equivalent but better-supplied "`Ω^∞(mod A^op) ⊆ ⊥(A_A)`", where
  the free half already supplies `⊥(A_A) ∩ mod A^op = gp(A^op)` and
  (F2) supplies the uniform `pd` bound that Lemma 4.1 needs.

## 9. Frontier

1. Prove `Ω^∞(mod A^op) ⊆ ⊥(A_A)` at `id(_AA) < ∞` — or its
   `m`-shifted form, which suffices and only asks for a UNIFORM grade
   bound on infinite-syzygy right modules. Compare claim 48(d): that
   gap form quantifies over all right modules; this one only over
   `Ω^∞`, and asks for tail vanishing rather than gap filling.
2. Prove `_AA ∈ G_∞(m)` at `id(_AA) < ∞` (Theorem P42-3(3)): the
   injectives visible in the coresolution of `_AA` have finite `pd`.
   This is a finite list per algebra; is there a Cartan/`χ`-type
   obstruction (claims 42-44) that detects infinite `pd` of an
   indecomposable injective summand of `E^i(_AA)`?
3. Audit the three unaudited leaves: [H1, Corollaries 3 and 4]
   (J. Algebra 264 (2003) 262-268), [HI, Theorem 3.4] (J. Algebra 318
   (2007) 93-110), [HT, Lemma 3.4 / Theorem 2.4] (JPAA 161 (2001)
   167-176). None is on arXiv as far as the catalog shows; without
   them, Theorem P42-3 and (F3) carry a literature dependency, while
   Theorem P42-1 does not (it needs only Huang's Lemma 4.1, whose
   proof is in the audited source).
4. Feed §6(c) to the sibling counterexample thread: at Loewy length
   `m`, require `A/J^{m-1}` representation-infinite.
