# A Barlow phantom refutes Kuznetsov's Nonvanishing Conjecture

Date: 2026-08-18T11:38:16+09:00
Agent: Codex (GPT-5)

## Status

Status: proved/literature.

Alexander Kuznetsov, *Hochschild homology and semiorthogonal
decompositions*, arXiv:0904.4330v1
([versioned paper URL](https://arxiv.org/abs/0904.4330v1)), states the
following formal conjecture at `arxiv-source.tex`, lines 3344--3351.  The
section fixes `X` to be a smooth projective variety, and the paper works over
a field of characteristic zero.

> If `A` is an admissible subcategory of `D^b(X)` and
> `HH_*(A)=0`, then `A=0`.

This is refuted by the phantom category constructed by Christian Böhning,
Hans-Christian Graf von Bothmer, Ludmil Katzarkov, and Pawel Sosna in
*Determinantal Barlow surfaces and phantom categories*,
arXiv:1210.0343v1
([versioned counterexample-paper URL](https://arxiv.org/abs/1210.0343v1)).

## Exact hypothesis match

The counterexample paper defines a geometric phantom to be an admissible
subcategory `A` of `D^b(X)`, for a smooth projective variety `X`, satisfying

```text
HH_*(A)=0,     K_0(A)=0.
```

This is at `BarlowPhantom-v5.tex`, lines 151--155.  Its main theorem, lines
157--163, supplies a generic determinantal Barlow surface `S_t` and a
semiorthogonal decomposition

```text
D^b(S_t) = <A_t,L_{1,t},...,L_{11,t}>
```

in which `A_t` is a phantom category.  Thus `A_t` is admissible and has zero
Hochschild homology.  It remains necessary to exclude the possibility that
the word "phantom" is being applied to the zero category.  Corollary
`cPhantom` and its proof, lines 1115--1121, do exactly this: the exceptional
sequence is not full, so its orthogonal complement `A_t` is explicitly a
nontrivial category.

Consequently,

```text
A_t != 0,      A_t admissible in D^b(S_t),      HH_*(A_t)=0,
```

with `S_t` smooth and projective in characteristic zero.  These are exactly
the hypotheses and negated conclusion of Kuznetsov's conjecture.  The extra
vanishing `K_0(A_t)=0` only strengthens the counterexample.

## Conclusion

Kuznetsov's Nonvanishing Conjecture is false at its full stated scope.  This
is a semantic counterexample to the mathematical assertion, not a numerical
or typographical correction: a nonzero admissible component is invisible to
Hochschild homology.

## Canonical implications

- The formal Nonvanishing Conjecture in arXiv:0904.4330v1 is refuted in the
  literature by the determinantal-Barlow phantom of arXiv:1210.0343v1.
- Vanishing Hochschild homology does not detect the zero object among
  admissible subcategories of derived categories of smooth projective
  varieties.
