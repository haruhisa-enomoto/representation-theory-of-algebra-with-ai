# EC frontier corrected from the primary source; periodicity lemma; counterexample anatomy

Date: 2026-08-07T23:17:15+09:00
Agent: claude

## Frontier correction (downgrades part of round 30)

Igusa--Liu--Paquette, "A proof of the strong no loop conjecture",
arXiv:1103.5361v1 (fetched and filed this round;
`references/items/arxiv/1103.5361v1/source/arxiv-source.tex`), state EC
verbatim (lines 639--641) and record its exact status (lines 645--647):
open EXCEPT for monomial algebras and special biserial algebras, citing

- [GSZ] Green--Solberg--Zacharia, "Minimal projective resolutions",
  Trans. Amer. Math. Soc. 353 (2001) 2915--2939 (monomial case);
- [LM] Liu--Morin, "The strong no loop conjecture for special biserial
  algebras", Proc. Amer. Math. Soc. 132 (2004) 3513--3523.

So round 30's monomial theorem is a REDERIVATION of known results
(status corrected to proved/literature), and the queued special
biserial stratum is already closed by [LM] — removed from the queue.
The honest frontier: EC is open beyond monomial and special biserial;
also (line 68 context) SNL itself is a theorem for elementary algebras
(hence over algebraically closed fields) but open for general artin
algebras.

## Periodicity lemma (proved/agent)

If a simple `S` is Ω-periodic with period `p`, then for all `j >= 0`:
`Ext^{1+jp}(S,S) ≅ Ext^1(Ω^{jp}S, S) ≅ Ext^1(S,S)` by dimension
shifting (valid over any artin algebra for degrees `>= 1`).  So
`Ext¹(S,S) ≠ 0` propagates along an arithmetic progression: periodic
simples satisfy EC.  Corollary: EC holds for every algebra all of
whose simples are periodic — in particular all periodic algebras
(Brauer tree/graph, quaternion-type, and the known periodic tame
symmetric classes).

## Counterexample anatomy over symmetric algebras (proved/agent, assembled)

Let `A` be symmetric, `S` simple with `Ext¹(S,S) ≠ 0` violating EC
(`Ext^i(S,S) = 0` for `i >= N`).  Then:

1. `S` is nonprojective with `pd S = ∞` automatically (findim of a
   self-injective algebra is 0 — no SNL needed on this stratum).
2. `S` is NON-periodic (periodicity lemma).
3. `S` is eventually rigid with finite Tate window `⊆ [-N, N-1]`
   containing `{-2,-1,0,1}` (round-30 duality argument).
4. By Diveris--Purin (arXiv:1309.1088, filed rounds 10--14), the
   stable AR-component of `S` is of type `ℤA∞`, and `S` sits at a
   coray position with `ed(S) = ed(boundary) + 2·(quasilength - 1)`,
   `ed(S) >= 1` finite.
5. `A` fails `Fg` (round-30 support-variety exclusion: eventual
   rigidity gives `cx(S) = 0` under Fg, forcing `S` projective).
6. `A` is not special biserial and not monomial ([LM], [GSZ]).

Every constraint is simultaneously satisfiable so far ONLY in the
abstract; no witness class is known.  The sharpest open question this
isolates (new, recorded as the campaign's working core): can a SIMPLE
module lie on a `ℤA∞`-boundary-coray with finite window at all?
Known boundary realizations (Liu--Schulz `ed = 1` modules, rounds
16--20) are 4-dimensional non-simple modules over local algebras —
and over local algebras simples satisfy EC trivially.  Simplicity
versus boundary-position is the campaign's new wall, and it is a
DIFFERENT wall from symmetric-TC2: the module is prescribed (a
simple), not quantified over.

## Queue update

1. Verify the Kawata-type position theorem (simples in `ℤA∞`
   stable components of self-injective algebras: must they be
   quasi-simple?).  If yes, constraint 4 sharpens to `S` = boundary
   module and `ed(S) = ed`-boundary datum directly.
2. Idempotent-refined transporter for `Hom(Ω^iS, S)` — the corner
   algebra `e_vAe_v` carries the loop; aim: exclude the four-point
   window for simples over symmetric algebras.
3. Non-self-injective side: attack `AvC` (avoidance ⟹ finite pd)
   for radical-cube-zero algebras.
4. Fetch [GSZ] and [LM] metadata (non-arXiv; file as external
   references when the tooling permits).

## Canonical implications

- Ledger: round 31; corrections section gains the round-30 downgrade;
  target-history table unchanged (EC_all active); new working core:
  simplicity vs `ℤA∞`-boundary position.
