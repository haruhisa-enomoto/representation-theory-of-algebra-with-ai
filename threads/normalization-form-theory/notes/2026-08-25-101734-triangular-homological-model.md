# The triangular homological model

Date: 2026-08-25T10:17:34+09:00
Agent: codex

## Purpose

An independent Benson source confirms that the contour-kernel route already
gives a short proof of the complete triangular case. The proof removes a
source, uses a Mayer–Vietoris sequence to kill integral `H₂`, and then uses
the divisibility of `k×` to obtain a multiplicative basis.

This does not solve the campaign's cyclic case, but it changes the design of
the proposed proof. The correct generalization is not to reconstruct the
stronger all-coefficient contour induction. It is to find a block-deletion
step replacing source deletion when the quiver contains loops or oriented
cycles, with the local square class accounting for the penny block.

## Independent literature theorem

### Proposition 19

Every basic representation-finite triangular algebra over an algebraically
closed field has a normed multiplicative basis.

**Status:** `proved/literature`.

### Evidence and scope audit

I. Assem, D. Castonguay, E. N. Marcos, and S. Trepode,
*Strongly simply connected Schurian algebras and multiplicative bases*,
J. Algebra 283 (2005), 161–189, DOI
`10.1016/j.jalgebra.2004.08.020`.

Their Definition 6.1 requires identities, bases compatible with every radical
power, and products which are zero or basis elements; this is the normed-basis
convention of the present campaign. Lemma 6.2 and Theorem 6.3 prove the
homological multiplicative-basis theorem for the schurian triangular
no-quasi-crown setting. Corollary 6.5 states exactly that every
representation-finite triangular algebra admits such a basis. Checkable local
locator: `references/derived/text/assem-castonguay-marcos-trepode-strongly-simply-connected-schurian.txt`,
derivative pages 25–26, corresponding to published pages 185–186.

This theorem is independent of BGRS. The paper cites Bongartz,
*Zykellose Algebren sind nicht zügellos*, LNM 832 (1980), 97–102, for the
original triangular result, but also supplies a new homological proof.

## The proof mechanism

For a schurian triangular algebra without quasi-crowns, choose a source `s`
and let `B` be the full subcategory obtained by deleting it. The source
decomposition gives a Mayer–Vietoris segment

`H_n(B) → H_n(A) → H_{n-1}(L_s)`,

where `L_s` is an incidence-category link attached to the extension module at
`s`. Absence of quasi-crowns implies that `L_s` has no crowns. Its first
homology is zero, and the same hypotheses persist in `B`. Induction on the
number of objects gives `H_n(A)=0` for `n≥2`.

For `n=2`, the universal coefficient theorem with `k×` then gives
`H²(A;k×)=0`, since `k×` is divisible. The cocycle criterion yields the
multiplicative basis.

Claims 14–16 independently supply the last two steps in the language of this
campaign. Thus the genuinely structural input in the triangular proof is the
deletion lemma saying that the link has no first homology.

## Consequence for the full campaign

The acyclic case suggests the following replacement for the unresolved
reduced-walk lemma.

> **Block-deletion target.** Every representation-finite ray category has a
> nonempty local block `F` such that deleting `F` preserves the target class,
> the relative nonzero nerve has no integral homology in degree two, and `F`
> is either homologically ordinary or a single loop-square penny block.

If such blocks exist recursively, the long exact sequence proves `H₂=0`
without converting arbitrary cycles into chains. Simultaneously, local-unit
transport normalizes the ordinary blocks, while Proposition 12 classifies the
penny block.

The statement is presently open. In a triangular category one takes `F={s}`
for a source. In a cyclic category, a strongly connected component of the
ordinary quiver is the first candidate, but it is not yet proved that a
representation-finite component has the required local form or that its link
is one-acyclic.

This is a useful fork in the campaign:

1. **cycle-to-band route:** finish the reduced-walk lemma and exclude `H₂`
   directly;
2. **block-deletion route:** generalize the short triangular induction and
   absorb loop-square blocks locally.

Both routes use the same contour-kernel and square-class foundations. Neither
imports the BGRS normalization or form theorem.

