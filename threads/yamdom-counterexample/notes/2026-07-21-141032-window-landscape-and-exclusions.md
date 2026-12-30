Date: 2026-07-21T14:10:32+09:00
Agent: claude
Type: mixed (proof, source check, computation summary)

# Two-simple window landscape: an exclusion proof, Hoshino's exact scope, and the sweep wall

## 1. Cyclic modules over commutative local self-injective algebras are never rigid

**Claim (proved/agent).**  Let `B` be a finite-dimensional commutative local
self-injective algebra over a field and `M = B/I` a nonprojective cyclic
module.  Then `Ext^1_B(M,M) != 0`.

**Proof.**  Since `M` is nonprojective and nonzero, `I` is an ideal with
`0 != I != B`, and `I` is contained in `rad B` because `B` is local.  Hence
`B -> B/I` is a minimal projective cover and `Omega M = I`.  Over the
self-injective algebra `B` the syzygy functor is an equivalence of the
stable category, so `Ext^1(M,M) = Hom-bar(Omega M, M) =
Hom-bar(Omega^2 M, Omega M) = Ext^1(Omega M, Omega M) = Ext^1(I, I)`.
A commutative local self-injective finite-dimensional algebra is symmetric
(take a linear functional whose kernel contains no nonzero ideal; the
associated form `(a,b) -> lambda(ab)` is associative and, by
commutativity, symmetric).  `I` is a nontrivial two-sided ideal, so
Marczinzik's ideal theorem applies: for a local symmetric algebra and a
nontrivial two-sided ideal `X != A`, `Ext^1(X,X) != 0`
(arXiv:1609.00588v1, TeX lines 385--409: the theorem needs
`Hom(X, A/X) != 0`, automatic for local `A` by the socle argument of the
corollary at lines 404--409).  Hence `Ext^1(I,I) != 0`.  QED.

Consequence for the campaign: in cell (a) with a commutative base
(e.g. the Gasharov--Peeva/Jorgensen--Sega algebras), rigid-module
candidates must have at least two generators.  This also explains the
sweep outcome below.  The argument does not cover noncommutative quantum
complete intersections (`uB` is then not two-sided), but the sweeps found
no rigid cyclic module there either.

## 2. Hoshino 1984, exact statements (source check)

Source: M. Hoshino, "Modules without self-extensions and Nakayama's
conjecture", Arch. Math. (Basel) 43 (1984) 493--500; local derivative
`references/derived/text/hoshino-modules-without-self-extensions-1984.txt`
(from the owner's Benson archive; load-bearing lines checked against the
page text).

- Theorem 3.1 (derivative lines 311--312): `A` **symmetric** artin algebra
  with radical cube zero, `X` with `Ext^n(X,X) = 0` for **all** `n >= 1`
  implies `X` projective.
- Theorem 3.4 (lines 379--380): `A` **local** self-injective artin algebra
  with radical cube zero, `X` with `Ext^1(X,X) = 0` implies `X`
  projective.
- Line 377 records that for a suitable local self-injective algebra there
  is a nonprojective indecomposable `X` with `Ext^n(X,X) = 0` for all
  `n >= 2` (the Schulz-type example; windows start at 2, never at 1).

**Gap this leaves open:** for self-injective algebras with **two or more
simples** and radical cube zero, nothing in Hoshino forces
`Ext^1(M,M) != 0` for a single degree; his non-local results need the
full all-degree hypothesis (plus symmetry) or AR-component analysis.
Together with Erdmann arXiv:1511.01418 (which classifies eventual
vanishing, not rigidity), the rigidity question over 2-simple
self-injective algebras appears genuinely open — this is the natural
`n = 3` cell of the campaign.

Asashiba's paper "The selfinjectivity of a local algebra A and the
condition Ext^1(DA,A)=0" (CMS Conf. Proc. 11, 1991, cited by
Marczinzik--Owens for the radical-cube-zero case of their Question 2.3)
is not on arXiv and not in the Benson archive; its exact content beyond
the cited case remains an exact-source obstruction.

## 3. The computational wall (session sweeps, Rust QPA port)

Cell (b), two loops (`W(A) = inf{i : Ext^i(D(A),A) != 0}`): families
mo-cubic (486), deep-b (2916), quad-class (~4000), dimten (~4000), mass2
(6606 shapes, GF(3), depth 3), random-broad (partial, char 0): ~2400
presentations reach `W = 2`; **none reach `W = 3`**.  All `W = 2` hits lie
in exactly two basins: dimension 6 (`dim Ext^2 = 4`, periodic
`D(A)`-resolution, Geuenich--Marczinzik type) and dimension 10
(`dim Ext^2 = 8`, growing Betti numbers; see the 13:51 note).  Three-loop
structured shapes (mass3, 1448 candidates): none reach even `W = 2`.

Cell (a) (`phi_M` over local self-injective bases): cyclic modules over
quantum complete intersections (five shape classes, six values of `q`,
char 0), Gasharov--Peeva pair modules over `A_alpha` (twist and
permutation variants), and 2x2-matrix pair modules over quantum complete
intersections (208 candidates): `phi = 1` throughout.  Incidental
observation: over `QCI(3,2, q=2)` (dimension 6, Loewy length 4) the pair
module `Im[[x, y],[y, x^2]]` has `Ext^1 = k` and `Ext^i(M,M) = 0` for
`2 <= i <= 6` — ext-finiteness behaviour beyond the radical-cube-zero
setting of Erdmann's classification.  Scope: the stated sweeps only.

Auslander--Bridger reformulation used for steering (standard; from the
exact sequence `0 -> Ext^1(Tr X, A) -> X -> X** -> Ext^2(Tr X, A) -> 0`
with `X = Tr D(A)`): `W(A) >= 2` iff `Tr D(A) = tau^{-1}(A)` is
torsionless, `W(A) >= 3` iff it is reflexive, `W >= k+1` iff it is
`k`-torsionfree.  The campaign's cell (b) asks how torsionfree the
inverse translate of the regular module can be.

## Canonical implications

- Cell (a) commutative-base cyclic search is closed by proof; cell (a)
  redirects to multi-generator modules and, more promisingly, to
  **non-local (2-simple) self-injective bases**, which no known theorem
  blocks at `Ext^1`.
- Cell (b) at two loops is empirically walled at `W = 2` with exactly two
  basins; a proof of `W <= 2` for two-loop local algebras is a plausible
  and valuable target (would answer Marczinzik--Owens Q-i negatively for
  two loops).
- The next experiment iteration needs general-quiver support (2-vertex
  self-injective bases).
