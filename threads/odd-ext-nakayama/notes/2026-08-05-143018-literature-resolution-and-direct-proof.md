Date: 2026-08-05T14:30:18+09:00
Agent: codex
Type: literature correction + proof

# The odd-Ext conjecture was already resolved, with a short independent proof

## Status correction

Klász--Kleinau--Marczinzik conjecture that, for an Auslander--Gorenstein
Nakayama quiver algebra `A`, a simple right module `S`, and odd `i`,

```text
dim_K Ext_A^i(S,A) <= 1.
```

The exact statement is arXiv:2604.02146v1, `mainnew.tex` lines 1516--1527.

Dawei Shen's arXiv:2607.17497v1 was submitted on 2026-07-20, before this
campaign strand was opened. Its lines 1349--1364 restate the conjecture in the
stronger Artin-algebra form that `Ext_A^i(S,A)` is zero or simple as an
`A^op`-module. Lines 1404--1458 prove it by induction on the self-injective
dimension, using syzygy filtration to lower both the Ext degree and the
self-injective dimension by two. Lines 281--291 explicitly record that, over
a split algebra, this gives the conjectured dimension bound.

Thus the claim is `proved/literature`, but it is not an eligible resolution of
the terminal-ideas campaign: it was no longer open when the strand began.

## Independent resolution-layer proof in the split quiver case

The following proof is shorter than Shen's but has the original source's
split quiver-algebra scope. It is useful methodologically because it turns the
Ext bound into injective-term incidence and then proves that the relevant odd
term-label map is injective.

Let

```text
0 -> A -> I^0(A) -> I^1(A) -> ...
```

be a minimal injective coresolution. For every simple `S`, all differentials
in `Hom_A(S,I^*(A))` vanish. Indeed, the kernel of each differential is
essential in the corresponding injective term, so it contains every simple
submodule. Hence

```text
Ext_A^i(S,A) ~= Hom_A(S,I^i(A)).                 (1)
```

Write `A=direct-sum_j P(j)`. Cosyzygies of indecomposable Nakayama modules are
zero or indecomposable (Ringel, arXiv:2008.10044v4, TeX lines 461--465), so
each nonzero `I^i(P(j))` is an indecomposable injective. Since the quiver
algebra is split basic, (1) says that `dim_K Ext_A^i(S_s,A)` is exactly the
multiplicity of `I(s)` among the terms `I^i(P(j))`. It remains to prove that,
for odd `i`, distinct projectives which survive to degree `i` have distinct
injective labels there.

Put `i=2r+1`. For a simple `U`, Ringel writes

```text
e*(U)=min(id U, id P(U)).
```

Klász--Kleinau--Marczinzik record that an Auslander--Gorenstein Nakayama
algebra satisfies `id P(U)=e*(U)` (arXiv:2604.02146v1, lines 1491--1493; the
definition of `e*` is at lines 503--508). Consequently

```text
id P(U) <= id U.                                  (2)
```

### Cyclic Nakayama algebras

Suppose `I^(2r+1)(P(U))` is nonzero. Then `id P(U)>=2r+1`, and (2) gives
`id U>=2r+1`. The first cosyzygy of the uniserial projective `P(U)` has socle
`tau^- U`. Ringel's even-cosyzygy formula (arXiv:2008.10044v4, lines
494--499) therefore gives

```text
soc Sigma^(2r+1) P(U) = psi^r tau^- U,
I^(2r+1)(P(U))        = I(psi^r tau^- U).          (3)
```

For a cyclic Nakayama algebra, Ringel's `gamma`-path description says that a
simple of injective dimension at least `2r+1` lies in `Im gamma^r`: if its
maximum incoming `gamma`-path length is finite this follows from
`id U=2a'(U)-1`, and if it is infinite the simple lies in every iterated image
(lines 572--611). Appendix A.2 proves that

```text
psi^r tau^- : Im gamma^r -> Im psi^r
```

is the inverse of `gamma^r tau`, hence is injective (lines 3722--3742).
Thus the label in (3) determines `U`.

### Linear Nakayama algebras

Label the simples consecutively along the line and put

```text
g(t)=t-d_t,
```

where `d_t` is the length of `I(t)`. The map `g` is monotone, and the standard
interval coresolution formula gives

```text
I^(2r+1)(P(j)) = I(g^r(j-1))                     (4)
```

whenever this term is nonzero. These are the formulas at
arXiv:2604.02146v1, lines 748--789.

If `id S_j>=2r+1`, then

```text
g^r(j-1) < g^r(j).                               (5)
```

For `r=0` this is immediate. For `r>=1`, monotonicity gives the weak
inequality; equality would make the odd stopping condition in the same
coresolution formula hold by degree `2r-1`, contradicting the assumed
injective dimension.

Now take `j<k` for which the odd terms in (4) are nonzero. By (2),
`id S_j>=id P(j)>=2r+1` and similarly for `k`. Hence (5) and monotonicity give

```text
g^r(j-1) < g^r(j) <= g^r(k-1).
```

The labels in (4) are therefore distinct.

In both the cyclic and linear cases, every indecomposable injective can occur
at most once in the odd term `I^(2r+1)(A)`. Equation (1) proves the conjectured
dimension bound.

## Methodological implication

The direct proof confirms that the resolution-layer incidence idea was sound,
but terminal-tail coalescence was unnecessarily strong. The precise missing
observation was the Auslander--Gorenstein inequality `id P(U)<=id U`; after
that inequality, Ringel's cyclic partial inverse and linear monotonicity make
the odd label map injective immediately.

This is progress on the method, not a campaign completion, because Shen's
earlier preprint already resolved the named conjecture.

## Canonical implications

- Mark the odd-Ext conjecture `proved/literature` and close this strand as
  campaign-ineligible.
- Return campaign allocation to another conjecture strand.
