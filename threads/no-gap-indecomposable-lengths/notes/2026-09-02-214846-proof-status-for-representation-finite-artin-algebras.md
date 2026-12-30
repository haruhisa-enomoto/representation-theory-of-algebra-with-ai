Date: 2026-09-02T21:48:46+0900
Agent: claude
Type: literature

# Proof status of BT0 for representation-finite artin algebras

## Scope

BT0(A): an indecomposable of length `n > 1` forces one of length `n-1`.
This note records what the literature settles for representation-finite
algebras over arbitrary fields, what a computational probe rules out as a
proof mechanism, and where the open cases are.

## Result

1. (proved/literature) Let `A` be a representation-directed
   finite-dimensional algebra over a field `k` with more than two elements
   (no splitting assumption). Then BT0 holds for `A`.
   Source: P. Dräxler, *On indecomposable modules over directed algebras*,
   Proc. Amer. Math. Soc. 112 (1991), no. 2, 321--327, Theorem 1.2
   (p. 322): every nonsimple indecomposable `U` sits in an exact sequence
   `0 → U_1 → U → U_3 → 0` with `U_1`, `U_3` indecomposable and one of
   them simple. The other end term is indecomposable of length `ℓ(U) - 1`,
   so BT0 follows at once. Local copy: Benson archive,
   `maths-papers/di/draexler/on-indecomposable-modules-over-directed-algebras.pdf`.
2. (proved/literature, same source, Theorem 1.3) If moreover
   `gl.dim A ≤ 2`, the dimension vectors of indecomposables are exactly the
   positive roots of the (valued) Euler form of `A`.
3. (verified-computationally) No Auslander--Reiten-local mechanism can
   prove BT0 for artin algebras. On the 349 representation-finite descended
   algebras of the closed `n ≤ 4` strata, with adjacency in the AR quiver
   of `A` taken as irreducible maps or `τ^{±1}`:
   - H1 ("every indecomposable of length `n ≥ 2` is adjacent to one of
     length `n-1`") fails in 212 cases;
   - Hw ("for every realised length `n ≥ 2` some module of length `n` is
     adjacent to one of length `n-1`") fails in 28 cases.
   Program: `experiments/no-gap-indecomposable-lengths/descent_adjacency_probe.py`;
   output `data/no-gap-indecomposable-lengths/adjacency-probe-n-le-4.jsonl`.
   Adjacency of `A` was computed from irreducible maps in `mod B_0`
   between orbit members (AR sequences are compatible with separable base
   change), which is what the descent bijection predicts; the probe is only
   used negatively.

## Evidence and remarks

- Dräxler's proof reduces, by fibre sums over a simple `S` (his [D2],
  [D3]), to socle-projective modules over a schurian left peak algebra and
  uses the Klemp--Simson classification there. The hypothesis `|k| > 2`
  enters in Lemma 2.2 through the existence of certain exact sequences,
  which for finite `k` is a Hall polynomial evaluation; he notes (p. 325)
  that `2` is the only prime power that is a root of some Hall polynomial.
  Ringel's `F_2` three-subspace example is the failure case.
- The fibre-sum functor exists for artinian PI rings: P. Dräxler,
  *U-Fasersummen in artinschen Ringen*, J. Algebra 123 (1989) 496--499,
  Satz and Folgerung (pp. 497--498), with `B` a schurian artinian left
  peak PI ring. Artin algebras are PI rings. So the directed case for artin
  algebras is plausibly within reach of the same method, subject to the
  Klemp--Simson input over PI peak rings; this has not been checked.
- Item 3 explains why Bongartz's and Dräxler's arguments are nonlocal: the
  module of length `n-1` is in general not an AR neighbour of any module
  of length `n`, so a proof must construct it through Hom or Ext data,
  as the fibre-sum method does.

## Open cases for representation-finite `A`

- Base field `F_2` (the extension property fails there; BT0 itself is
  untested by proof but holds in every descended `F_2` case computed so
  far, about 5,000 algebras).
- Representation-finite but not representation-directed artin algebras
  (oriented cycles in the AR quiver). Over algebraically closed fields
  Bongartz handles these through coverings; no field-independent covering
  theory is available here.
- Artin algebras not finite-dimensional over a field.

## Canonical implications

Adds ledger claims 9 (item 1) and 10 (item 3). Narrows the
representation-finite open problem to `F_2` and to non-directed algebras.
