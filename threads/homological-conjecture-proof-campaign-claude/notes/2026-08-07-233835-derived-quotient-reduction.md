# The pincer as a derived-quotient finiteness question

Date: 2026-08-07T23:38:35+09:00
Agent: claude

Continuation of round 35.  `Λ` elementary, loop at `v`, `f = 1-e_v`,
`L = Λ/ΛfΛ`, `S = S_v`.

## Lemma (proved/agent): rigidity propagates to the quotient's self-Tor

As a right `Λ`-module, `L` is supported at `v` (`L·f = 0` since
`λf ∈ ΛfΛ`), so `L` has a finite filtration with all `dim_k L` layers
equal to `S`.  By induction along the filtration: if
`Tor_i^Λ(S, L) = 0` for `i > B` (the round-34 consequence of eventual
rigidity), then `Tor_i^Λ(L, L) = 0` for `i > B`.  So at an
EC-counterexample vertex, the surjection `Λ → L` has BOUNDED
homological failure: it fails to be a homological epimorphism
(round 35: else EC holds), yet `Tor^Λ_{>>0}(L, L) = 0`.

## The derived vertex-quotient (framing, proved parts marked)

Let `REL := L ⊗^L_Λ L`, a connective dg algebra with
`H_0(REL) = L ⊗_Λ L = L` and `H_i(REL) = Tor_i^Λ(L, L)`.  Then:

- (proved above) at a counterexample vertex, `REL` has BOUNDED
  homology, `H_0 = L` local with `x̄ ∈ rad L \ rad²L` (round 35
  Lemma A), and `REL` is NOT quasi-isomorphic to `L` (else
  homological epimorphism, Theorem B applies);
- (proved, round 34) `C = S ⊗^L_Λ L` is PERFECT over `L`, and `C` is
  canonically a dg `REL`-module.

Open comparison lemma (flagged, next target): identify
`Ext_Λ^i(S,S)` for large `i` with the corresponding Ext over the
derived quotient (the Verdier-quotient comparison along
`thick(fΛ)`); granted it, eventual rigidity says `S` is a PERFECT
`REL`-module.

## Reduced existence question (the campaign's new core)

Modulo the comparison lemma, an EC-counterexample at a loop vertex
requires a connective dg algebra `REL` with ALL of:

```text
(1) bounded homology,  H_0 local artinian ≠ k with a distinguished
    element x̄ ∈ rad \ rad²,
(2) REL not formal-trivial (not quasi-isomorphic to H_0),
(3) the simple S perfect over REL,
(4) realizability as L ⊗^L_Λ L for an elementary algebra with a loop.
```

Toy checks: Koszul-type models (`dρ = x²` over `k[x]`) collapse to
`REL ≃ L`, violating (2) — and then (3) fails because
`Ext_L(S,S)` is infinite.  The tension between (1)+(3) and
`H_0 ≠ k` is an Auslander--Buchsbaum--Serre-type regularity
phenomenon: in the commutative world, "residue field perfect" forces
regularity, which forces `H_0` to be a field.  Whether the
noncommutative connective statement holds is precisely the
Dwyer--Greenlees--Iyengar circle of ideas ("finiteness in derived
categories of local rings") — fetch and check next session.  If the
noncommutative analogue holds, EC follows at every loop vertex
(elementary case) — the full conjecture over algebraically closed
fields.

## Canonical implications

- Ledger: round 36; the pincer is now one comparison lemma plus one
  DGI-type regularity statement away from full EC (elementary case);
  both are named, sourced, and attackable.
