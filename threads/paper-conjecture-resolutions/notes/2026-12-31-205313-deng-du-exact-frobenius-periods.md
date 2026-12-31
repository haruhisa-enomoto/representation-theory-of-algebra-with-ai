Date: 2026-12-31T20:53:13+09:00
Agent: Codex, constructing subagent coxeter, source comparison
Status: proved/literature. No independent audit or owner check.

# Exact Frobenius periods settle the Deng–Du conjecture

The final conjecture of Deng–Du, *Frobenius morphisms and
representations of algebras*, [arXiv:math/0307256v1](https://arxiv.org/abs/math/0307256v1),
TeX lines 2690–2694 (published Conjecture 10.5), follows from
Jiarui Fei, *Arithmetic Kac Theory for Ramified Species*,
[arXiv:2611.07549v2](https://arxiv.org/abs/2611.07549v2), Theorem E.
The announcement comment mentions v3, but the December 28 **v2** source
already contains Theorem E in arithmetic_kac_theory.tex, lines 516–542,
and includes exact_periods_appendix.tex at lines 4600–4601.

Let \(Q\) be any finite acyclic quiver and let \(\sigma\) be an
automorphism of its vertices and arrows such that no arrow joins
vertices in one orbit. For any positive root \(\alpha\), let \(s\)
be its least positive period under \(\sigma\). Over the algebraic
closure of the field of \(q\) elements, let \(F\) act by coefficientwise
\(q\)-power and permutation by \(\sigma\).

Fei's theorem gives **all** exact periods of isomorphism classes of
indecomposables of dimension \(\alpha\). For real roots the only period
is \(s\). For imaginary roots every positive multiple \(sm\) occurs.
In the latter case the count for \(m=1\) is at least \(q^s-1>0\).
Taking this least period answers Deng–Du over every finite field.

The conventions agree directly. Deng–Du define admissibility and the
action on paths at lines 976–1001, and the module twist at lines
1034–1053. In a basis, using coordinatewise Frobenius on the total
vector space, this twist moves the space at vertex \(i\) to vertex
\(\sigma i\), with matrix at \(\sigma b\) given by the \(q\)-power of
the matrix at arrow \(b\). The period is the first return up to
isomorphism, by lines 1230–1235. These are precisely the conventions
of Fei's appendix, lines 1–13. The appendix applies to arbitrary
admissible automorphisms. Lines 26–45 explain the reduction to the
invariant imaginary case by replacing \((\sigma,q)\) with
\((\sigma^s,q^s)\). This controls each specified geometric dimension,
including the twisted imaginary-root case left open in the September
checkpoint.
