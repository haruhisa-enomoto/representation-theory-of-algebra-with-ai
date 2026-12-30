Date: 2026-07-13 (sequence ID 0035; wall clock 2026-07-12 ~21:20 JST)
Agent: claude
Type: proof

# R1 and R2 nearly closed: the mono-partner theorem, Lemma L with sharp locality, and Bautista–Brenner for the non-local bound

Continues the residue program of `2026-07-13-0005-claude-species-laws-consolidated.md`
§2. Conventions as there; `u` is a noninjective indecomposable summand of
`rad P`, internal targets `m` have an AR-arrow `u→m`, `m` nonprojective,
noninjective, `m ∤ rad P`; the "partner" of the arrow `u→m` is the mesh
component `g : τm → u`.

## 1. The mono-partner theorem (proved)

> **Theorem MP.** Let `u` be a LOCAL noninjective summand of `rad P` and
> `m` an internal target whose partner `g : τm → u` is mono. Then
> `τm` is a direct summand of `rad u`. Consequently the number of such
> targets is at most `#(summand classes of rad u) ≤ ℓ(top rad u)`.

Proof. `u` is local, so `rad u` is its unique maximal submodule and every
proper submodule lies in `rad u`; hence `im g ⊆ rad u` and `g` factors as
`τm → rad u ↪ u`. The inclusion `rad u ↪ u` is not a split epimorphism
(`u` is indecomposable and `rad u` proper), so irreducibility of `g`
forces the first factor `τm → rad u` to be a SPLIT MONO, i.e. `τm` is a
direct summand of `rad u`. Distinct targets `m` give distinct `τm`
(`τ` injective), so the count is bounded by the number of summand classes
of `rad u`, which is at most `ℓ(rad u / rad² u) = ℓ(top rad u)` by the
radical-summand bound (note 1910, Lemma 1, applied to `u`; `rad u` is
multiplicity-free by trivial valuation). ∎

For `u` PROJECTIVE the partner is literally the inclusion of a summand of
`rad u`, always mono — recovering the previously proved projective case.

## 2. Lemma L (the single R1 residue), with sharp locality

> **Lemma L (conjecture).** For LOCAL `u`, no internal target has BOTH
> components epi (`τm ↠ u` and `u ↠ m`).

Given Lemma L, every internal chain at local `u` either has mono partner
(Theorem MP: counted by branches, matched into `U_3` by the proved
W-injection) or has `u → m` MONO (the mono species, routed to R3). This
closes R1.

Status: verified on every stored mesh (10 algebras with length data; the
scan checks all mesh positions `len τm > len u > len m` — lengths
determine epi/mono for irreducible maps). The locality hypothesis is
SHARP: epi–epi positions at genuine internal chains DO occur, exactly
twice in the corpus, both at NON-local `u` (v2_bislack `(P₀, u=6, m=3)`
and comm_square_tail `(P₀, u=16, m=17)` — precisely the slack-carrying
summands). A general both-epi ban is false even away from chains
(15 mesh positions in the corpus, e.g. diamond3).

## 3. R2 via Bautista–Brenner (proved for ℓ ≥ 3; corner at ℓ = 2)

Internal targets at any `(P,u)` are summands of the middle `E′(u)` of the
AR sequence starting at `u`, and `P | E′(u)`. Two standard facts:
(i) an irreducible epi cannot have projective target (it would split), so
projective summands other than `P` are never internal targets and
injective summands are excluded by definition; (ii) Bautista–Brenner: for
a representation-finite algebra the middle of an AR sequence has at most
FOUR indecomposable summands, and if exactly four then one of them is
projective-injective [literature pointer to be exact-source-checked].

Hence `#internal targets ≤ #summands(E′(u)) − 1 ≤ 3`, and in the
4-summand case, if the projective-injective summand is NOT `P` it is also
excluded, giving `≤ 2`. Consequences for the non-local law
(`≤ ℓ(top u)`, weaker form `≤ 2(ℓ(top u)−1)` suffices for assembly):

- `ℓ(top u) ≥ 3`: `2(ℓ−1) ≥ 4 > 3` — the assembly bound is PROVED.
- `ℓ(top u) = 2`: need `≤ 2`; proved except the corner "E′(u) has exactly
  4 summands and its unique projective-injective summand IS `P`, with all
  three others internal". No corpus instance; the corner is the R2
  residue.

## 4. Updated assembly ledger

BH at level 3 for `v ≥ 3` now rests on: **Lemma L** (§2) + **the ℓ = 2
Bautista–Brenner corner** (§3) + **R3 booking** (mono species: degenerate
`j = x(P)` case of the Ext-forcing lemma, disjointness from Theorem PP's
in-pair usage, and mono chains at nonsimple local `u`). Everything else
is proved. `v = 1` proved; `v = 2` strict and open.

## Proposed ledger changes

None without owner instruction. If recorded: Theorem MP as
`proved/agent`; Lemma L as `open` (corpus-verified, sharp locality); the
R2 Bautista–Brenner reduction as `proved/agent modulo exact literature
source` with the ℓ = 2 corner `open`.
