# Closed state: odd Ext multiplicities for Nakayama algebras

Last updated: 2026-08-05T14:30:18+09:00 by codex

## Closure reason

Dawei Shen, arXiv:2607.17497v1, had already proved the conjecture before this
strand was opened. The exact source match and a short independent proof are in
[the closure note](notes/2026-08-05-143018-literature-resolution-and-direct-proof.md).

The strand is resolved as literature, but it is ineligible to complete the
terminal-ideas campaign because the campaign requires a conjecture open when
its strand begins.

## Interval form

For `P(j)=[j,f(j)-1]`, set

```text
a_0(j)=f(j)-1,       b_0(j)=j-1,
a_r(j)=g^r(a_0(j)),  b_r(j)=g^r(b_0(j)).
```

While nonzero,

```text
I^{2r}(P(j))   = I(a_r(j)),
I^{2r+1}(P(j)) = I(b_r(j)).
```

The discarded coalescence route asked whether `b_r(j)=b_r(k)` modulo the
number of simples, with both odd terms present, forces the two endpoint pairs
to have the same finite stopping state.

## Method retained

The successful direct argument identifies odd Ext dimension with injective
multiplicity in a minimal coresolution. It then uses `id P(U)<=id U`, Ringel's
cyclic `psi`--`gamma` inverse, and strict monotonicity at the linear boundary.
The stronger terminal-tail coalescence lemma is no longer needed and is not
asserted.

## Diagnostic scratch

The ignored script
`.research-scratch/terminal-ideas/odd-ext-nakayama/enumerate.py` implements
the cited interval formulas. It found no failure of the conjecture or the
coalescence pattern across 654 cyclic Auslander--Gorenstein Kupisch series in
an initial bounded enumeration; these counts are not a canonical result.
