# Double-Ext literature audit

Date: 2026-08-05T18:25:26+09:00
Agent: Codex (GPT-5)

## Result

The standard double-Ext characterization of pure modules does not provide a
noncircular proof of the campaign conjecture.  Its proof uses the Auslander
condition at exactly the step needed to turn a terminal double-Ext term into a
higher-grade submodule.  A related converse theorem of Ajitabh--Smith--Zhang
also does not apply: it assumes purity on both sides and exactness of a
dimension function, whereas the campaign hypothesis is one-sided grade
purity.

## Exact Björk source and proof dependency

Gottesman--Klász--Kleinau--Marczinzik cite J.-E. Björk, *Analytic
D-Modules and Applications* (Kluwer, 1993), Appendix IV, Proposition 2.6.
The same result, with its proof, appears as Proposition 1.9 in:

> J.-E. Björk, “The Auslander condition on noetherian rings,” *Séminaire
> Dubreil-Malliavin 1987--88*, Lecture Notes in Mathematics 1404, Springer
> (1989), 137--173, at printed pages 143--144.

For an Auslander--Gorenstein ring, Proposition 1.9 says that a finitely
generated module `M` is pure iff

```text
Ext_{A^op}^v(Ext_A^v(M,A),A)=0
```

for every `v != grade M`.  The forward implication is not formal from purity.
It uses two Auslander-condition consequences established immediately before
it:

1. the diagonal grade identity
   `grade Ext_A^{grade M}(M,A)=grade M`;
2. grade bounds on the filtration pieces of the bidualizing spectral sequence.

Those bounds force an off-grade diagonal double-Ext term simultaneously to
have grade at least `v+2` and, if nonzero, grade exactly `v`.  Without the
Auslander condition this contradiction is unavailable.  Finite global
dimension guarantees convergence of the bounded bidualizing spectral
sequence, but not these grade bounds.

This validates the campaign ledger's circularity caution more precisely: one
may use the raw spectral sequence, but not Björk's vanishing conclusion.

## Closest converse in Ajitabh--Smith--Zhang

The targeted Benson source is:

> K. Ajitabh, S. P. Smith, and J. J. Zhang, “Auslander-Gorenstein rings,”
> *Communications in Algebra* 26 (1998), 2159--2180.

Their Theorem 4.4, at printed pages 2171--2172, proves that a noetherian ring
of finite injective dimension is Auslander--Gorenstein when both the left and
right regular modules have essentially pure injective resolutions with
respect to an exact dimension function and the canonical dimension is exact.
The proof is again a double-Ext spectral-sequence induction.  It does not
specialize to the campaign hypothesis for two independent reasons:

- only the right regular coresolution is assumed pure here;
- grade need not be exact in short exact sequences before the Auslander
  condition is known.

The finite-dimensional setting removes convergence and noetherianity issues,
but neither of these two logical gaps.

## Consequence for the current route

Let `I` be the minimal obstruction, pure of grade `g` with `pd I=d>g`.  In the
bidualizing spectral sequence the corner

```text
Ext_{A^op}^d(Ext_A^d(I,A),A)
```

is the correct candidate for the forbidden higher-grade submodule.  The
remaining noncircular lemma must show, using regular-coresolution purity, that
a nonzero grade-`d` piece survives to the spectral filtration of `I`.
Convergence alone does not show this: incoming differentials to the terminal
corner are the exact place where the Auslander condition enters Björk's
proof.

## Source preparation

Reusable page-delimited derivatives were prepared from the owner's Benson
`maths-papers` archive for Björk's 1989 paper and the two
Ajitabh--Smith--Zhang papers.  The reference catalog was refreshed and audited.

## Canonical implications

- Björk's pure-module criterion remains unavailable before Auslander
  regularity; the precise missing input is control of incoming spectral
  differentials by grade bounds.
- The closest published converse requires two-sided purity and exact canonical
  dimension, so it does not subsume the one-sided GKKM question.
