# Audit of the finitely spaced multiplicative-basis theorem

Date: 2026-08-25T11:54:40+09:00
Agent: codex

## Purpose

Claims 25–32 reconstruct the local part of the finitely spaced module theory
conceptually, but the proposed universal band proof of scalar normalization
still lacks a product-compatible selection theorem. This note records the
exact independent literature theorem that closes the module problem and
separates what has already been reproved here from the remaining classical
graph argument.

## Exact literature theorem

### Proposition 33

Let `k` be algebraically closed. If `M` is a faithful finitely spaced module
over a finite aggregate `𝒜`, then `(M,𝒜)` admits a multiplicative basis of
rank at most two. The basis constructed in the proof is reduced: the rank of
the action of a product is the sum of the ranks of the basis terms occurring
in its expansion.

Here “multiplicative” means that the chosen basis morphisms send module basis
vectors to zero or to module basis vectors, injectively on their nonzero
support. It is a theorem about the action of the aggregate on `M`; it does
not say that products of two basis morphisms are again basis morphisms.

**Status:** `proved/literature`.

**Source:** A. V. Roiter and V. V. Sergeichuk, *Existence of a
multiplicative basis for a finitely spaced module over an aggregate*,
Ukrainian Math. J. 46 (1994), no. 5, 567–579; English translation 604–617;
author source arXiv:0709.2455.

**Exact locator:** the definitions of spaces and finite spacing are at source
lines 88–91, and the theorem is stated at lines 93–97. The proof occupies
Sections 1–3. Its final scalar system and elimination are at lines 1188–1229.
Reducedness is defined at lines 127–134, a reduced basis is constructed in
Proposition 1 and its proof (lines 155–170 and Section 2), and the final
rescaling preserves it in Section 3.

The paper cites BGRS only in its historical introduction at source line 25.
No step of its proof invokes the BGRS algebra theorem.

## Proof architecture audit

The source proof has four layers.

1. Local dimensions satisfy `d(a)≤3`, and triangular bases exist (lines
   105–115).
2. Every morphism space has prime and double normal forms; a reduced
   scalarly multiplicative basis is selected. The number of double atoms in
   one step quotient is `0`, `1`, or `3`, with one omitted in the last case
   (lines 155–170 and the proof through Section 2).
3. The connected-arrow graph of a reduced basis has no nonzero integral
   weight function (Lemma 13, lines 1035–1173).
4. Rescaling the module basis gives a monomial system. A failed elimination
   would produce exactly such a weight function, so all parameters normalize
   to one (lines 1188–1229).

The present campaign has independently replaced most of layer 1 and the
local matrix-space content of layer 2:

- Claim 25 gives the `D̃₄` proof of `d(a)≤3`;
- Claims 26–28 classify the two- and three-layer local forms;
- Claims 29–31 prove staircase saturation and exclude rank-three ties by
  explicit cross-ratio families; and
- Claim 32 identifies the same integral exponent system intrinsically.

The unreplaced classical content is narrower than the full theorem: select a
product-compatible reduced set of essential ties and prove that its tied
graph has no nonzero weight. Roiter–Sergeichuk do this through their Lemmas
6–13, including a finite affine-`Ẽ₇` branching exclusion and an extremal
descent through the ordered three-layer vertices.

## Campaign status and permitted use

Proposition 33 is independent literature and is not a repackaging of the BGRS
algebra theorem. It may therefore be used as an audited module-theoretic
input while testing an algebra-extension architecture. It does not by itself
prove Aim I: one must still identify the relevant finitely spaced module,
transport its action basis to the algebra, and prove closure under algebra
composition and radical compatibility.

For the owner's human-readable-proof objective, the graph step is not
considered conceptually finished. The preferred replacement remains either:

1. a precise reduction to a bunch-of-chains cyclic word followed by the
   standard one-parameter band construction; or
2. a short affine-Dynkin exclusion plus an extremal graph descent, with any
   genuinely finite pattern check certified computationally.

Thus Proposition 33 is a rigorous waypoint and available input, not a claim
that the campaign's explanatory obligation has been discharged.
