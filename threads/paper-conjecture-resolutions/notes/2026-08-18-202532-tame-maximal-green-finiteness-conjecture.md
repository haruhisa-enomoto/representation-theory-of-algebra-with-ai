# The Finiteness Conjecture holds throughout tame mutation classes

Date: 2026-08-18T20:25:32+09:00
Agent: Codex (GPT-5)

## Status

Status: proved/literature.

Thomas Brüstle, Stephen Hermes, Kiyoshi Igusa, and Gordana Todorov,
*Semi-invariant Pictures and two Conjectures on Maximal green sequences*,
arXiv:1503.07945v2
([versioned paper URL](https://arxiv.org/abs/1503.07945v2)), state the formally
named Finiteness Conjecture at `BHIT-Green-Edit-7-final.tex`, lines 298--300:

> If the valued quiver `Q` is mutation equivalent to an acyclic quiver of
> tame type, then `Q` has only finitely many maximal green sequences.

The same paper proves the conjecture at its full stated scope.  In fact, its
Theorem `finiteness`, lines 1967--1974, proves the stronger assertion that,
for every `r>=0`, any valued quiver mutation equivalent to an acyclic valued
quiver of tame representation type has only finitely many `r`-reddening
sequences.  Since a `0`-reddening sequence is exactly a maximal green
sequence (lines 661--665), the conjecture is the case `r=0`.

## Proof audit

For an acyclic tame valued quiver, the proof isolates nested regions
`V_k\W_k` in the cluster fan.  The argument has two complementary parts.

1. For each fixed `k`, only finitely many real Schur roots, and hence only
   finitely many cluster cones, lie outside `V_k\W_k` (lines 1707--1725).
   An `r`-reddening sequence visits any one cluster at most `r+1` times
   (lines 1728--1736).  Therefore, for every `r,k`, only finitely many
   `r`-reddening sequences are disjoint from `V_k\W_k` (lines 1738--1742).

2. Tame representation type supplies the unique null root `eta` and the
   defect formula

   ```text
   tau^m(alpha) = alpha + delta(alpha) eta.
   ```

   The red-wall induction at lines 1838--1867 proves that a reddening
   sequence meeting `V_(rm)\W_(rm)` has at least `r` red mutations.  It
   follows that every `r`-reddening sequence is disjoint from the deeper
   region `V_((r+1)m)\W_((r+1)m)`.  Combining this with the first part gives
   finiteness in the acyclic tame case (lines 1967--1971).

The Rotation Lemma, proved for every skew-symmetrizable exchange matrix at
lines 907--958, rotates a reddening sequence through one mutation without
changing its number of red mutations.  Given a fixed mutation path from an
arbitrary `Q` in the tame mutation class to an acyclic tame `Q'`, repeated
rotation embeds each `r`-reddening sequence for `Q` as the middle segment of
an `(r+t)`-reddening sequence for `Q'`.  Acyclic finiteness then leaves only
finitely many possible middle segments (lines 1971--1974).  This establishes
the theorem over precisely the full mutation class named in the conjecture.

## Later recognition and scope guard

Hermes--Igusa, arXiv:1601.04054v1, lines 38--44, explicitly say that the
finiteness theorem for tame hereditary algebras was extended by this paper to
cluster-tilted algebras of tame type.  Igusa--Todorov,
arXiv:2007.14584v2, lines 258--260, again cite the tame extension as known;
their bibliography at lines 2568--2570 identifies the published version as
*Journal of Algebra* 473 (2017), 80--109.

This result does **not** settle the global conjecture that every exchange
matrix has only finitely many maximal green sequences.  The later source
explicitly records that broader assertion, including the arbitrary acyclic
case, as still open.  The proved statement is exactly the tame mutation-class
conjecture quoted above.

## Canonical implications

- The formally named Finiteness Conjecture of arXiv:1503.07945v2 is
  `proved/literature` at its complete stated scope.
- The source proves the stronger finiteness of `r`-reddening sequences for
  each fixed `r>=0` throughout the same tame mutation class.
- Arbitrary wild acyclic quivers and arbitrary exchange matrices remain
  outside this resolution.
