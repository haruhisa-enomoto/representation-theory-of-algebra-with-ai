# Projective-injective reduction and gendo-quantum probes

Date: 2026-07-22T00:18:43+09:00
Agent: claude

## 1. The projective-injective reduction

**Lemma.** Let `A` be an Artin algebra and `Q` an indecomposable
projective-injective module.  For every basic self-orthogonal module `W`
with `Q ∉ add W`, the module `U = Q ⊕ W` is basic self-orthogonal with
`|U| = |W| + 1`.

*Proof.* `Ext^{>0}(Q, -) = 0` since `Q` is projective, and
`Ext^{>0}(-, Q) = 0` since `Q` is injective.  ∎

Consequently, over an algebra with `k` indecomposable projective-injectives
the boundedness conjecture reduces to finding a self-orthogonal module with
`|A| + 1 - k` summands avoiding them.  In particular:

> **Over a 2-simple algebra with an indecomposable projective-injective,
> any self-orthogonal pair of modules avoiding it — for instance any
> self-orthogonal pair of non-projective modules — is a witness.**

This re-weights all search data: over algebras of dominant dimension at
least 1, "pairs" are already witnesses, and the previously observed
plentiful pairs (sibling thread's 38, this thread's families) all live over
algebras *without* projective-injectives, which in retrospect explains
independently why those algebras made the problem look like a
"triangle problem".  For self-injective algebras (all projectives
injective) the reduction degenerates to the Tachikawa-protected statement;
the productive stratum is `1 <= k`, `A` not self-injective — dominant
dimension `>= 1` algebras, e.g. endomorphism algebras of generators
(Morita-Tachikawa correspondence): exactly the gendo world.

## 2. Gendo-quantum probes (GF(31), q = 2, ord(q) = 5)

Setting: `Λ_q = k<x,y>/(x^2, y^2, xy + q yx)` (4-dim self-injective
quantum exterior algebra), `k = GF(31)`, `q = 2` of multiplicative order 5,
chosen so that Ω-orbits of rank-1 `Λ_q`-modules are finite (certifiable)
while `±q^Z` is a proper subgroup (separation possible).  For a generator
`Λ_q ⊕ G`, the algebra `A_G = End(Λ_q ⊕ G)` is 2-simple with the
`Hom(-, Λ)`-projective indecomposable projective-injective, so the lemma
applies: a self-orthogonal pair of non-projectives over `A_G` refutes BC.

Machine results:

- `G = S` (7-dim gendo): the transfers of the rank-1 family `M_alpha`
  are `(2,1)`-modules with an explicit normal form; all are non-rigid
  (`Ext^1 != 0`), including every member of the 30-element parameter
  family that survives the torus action.
- `G = M_1` (rank-1 module; 10-dim gendo, quiver = loop + 2-cycle with
  q-twisted relations): the **complete** classification of `(2,1)`-modules
  (GL-normalized brute force over GF(31), all relation solutions) contains
  only non-rigid classes.
- `G = rad Λ` and `G = Λ/soc` (13-dim gendos): engine enumeration to
  module dimension 3 finds exactly one certified non-projective
  self-orthogonal module — the simple `S_1` at the `Λ`-vertex — and no
  compatible partner yet; the dimension-4 sweep is running.

The persistent phenomenon across all constructions of this session:
low-dimensional transfer modules inherit one-parameter families and are
never rigid; certified self-orthogonal modules are rare and so far always
partner-less.  The open needle: a partner for `S_1` over the
`rad`/`cosoc` gendos, higher-dimensional strata there, and other
generators (bigger `Λ_q`, three-generator quantum exterior algebras, or
non-quantum self-injective bases that are not Fg).

## Canonical implications

- The projective-injective reduction is recorded as claim 8 and shifts
  the campaign's algebra selection to dominant-dimension `>= 1` algebras.
- All future pair data should be collected over such algebras, where a
  pair is terminal, not intermediate.
