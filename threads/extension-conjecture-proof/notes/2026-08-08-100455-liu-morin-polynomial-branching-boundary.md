# The Liu--Morin polynomial-branching boundary

Date: 2026-08-08T10:04:55+09:00
Agent: codex

## Statement

Let `A=kQ/I` be a finite-dimensional split basic algebra, let `p` be a
vertex, let `S` be the simple left module at `p`, and let `alpha` be a loop
at `p`. If `Ext_A^n(S,S)` is zero for all sufficiently large `n`, then all
of the following are necessary.

1. For every `m>=2` such that `alpha^m` lies in `I`,

   ```text
   alpha^m in I Q_+ + Q_+ I.
   ```

   Thus no pure loop power represents a nonzero class in the minimal
   relation space `I/(I Q_+ + Q_+ I)`.

2. Some power of `alpha` is a component of a polynomial relation in the
   sense of Liu--Morin: it occurs with nonzero coefficient in a relation
   having at least two path components.

3. The convex support of `S` is not special biserial.

In particular, the unresolved Extension-Conjecture case is not the
classical isolated pure-power case. The loop must be tied to competing path
components, and those components must exhibit more branching than the
special-biserial string-syzygy mechanism permits.

## Evidence audit

Liu and Morin work with finite-dimensional right modules over a bound
quiver. Passing to the opposite algebra gives the left-module formulation
above. Reversal preserves loop powers, polynomial-relation components, the
sum `I Q_+ + Q_+ I`, and the special-biserial property.

Their Proposition 1.2 says that if

```text
alpha^m in I but alpha^m notin I Q_+ + Q_+ I,
```

then `Ext^i(S,S)` is nonzero for every `i>=1`. The proof is stronger than a
dimension count: it alternates the marked top kernel elements `alpha` and
`alpha^(m-1)` in successive syzygies. If the latter were radical in the
next kernel, its radical factorization would express `alpha^m` in
`Q_+ I + I Q_+`, a contradiction. This is Proposition 1.2 and its proof on
pp. 3514--3515 of:

Shiping Liu and Jean-Philippe Morin, *The strong no loop conjecture for
special biserial algebras*, Proceedings of the American Mathematical
Society **132** (2004), 3513--3523,
DOI `10.1090/S0002-9939-04-07512-4`; prepared derivative
`references/derived/text/liu-morin-strong-no-loop-special-biserial.txt`,
lines 90--153.

Their Corollary 1.3 states that if no power of the loop is a component of a
polynomial relation, the same nonvanishing holds in every positive degree;
loc. cit., p. 3515, derivative lines 155--168. Its contrapositive gives
item 2.

Their Theorem 2.7 states that a simple with a nonsplit self-extension has
nonzero self-Ext in every positive degree whenever its convex support is
special biserial; loc. cit., p. 3522, derivative lines 657--677. The proof
uses the alternating syzygy-string constructions of Lemmas 2.5--2.6. Its
contrapositive gives item 3.

The hypotheses match exactly: a loop is a nonsplit self-extension of the
corresponding vertex simple, and eventual vanishing contradicts
nonvanishing in every positive degree. No algebraic-closure or
characteristic hypothesis is used in these three source results.

## Relation to the current reduction

Claim 4 already forces every loop to occur with a pure-loop coefficient in
some minimal marked relation. The present literature boundary says what
that relation must look like under the bounded-counterexample hypothesis:
the pure-loop contribution cannot itself be an isolated minimal monomial
relation; it must be coupled to at least one excursion path.

Claim 11 concentrates the remaining infinite marked recurrence in the
terminal layer

```text
W=Aa^j/Aa^(j+1),             W a = 0.
```

The Liu--Morin proof explains why `W a=0` alone cannot be the missing
argument. A marked top element propagates automatically only when a
competing radical factorization would force an isolated pure-power minimal
relation. Polynomial excursions permit that factorization. Special
biseriality still controls it because each string has essentially one
continuation and the marked string summand alternates forever. In the
general case, several relation components can feed the same kernel, exactly
the finite cancellation/branching left open by claim 11.

## Canonical implications

- Any prospective counterexample must be polynomially branched at every
  loop direction: isolated minimal pure-loop powers are excluded.
- Special-biserial or deterministic-string arguments cannot be the final
  missing general step; their conclusion is already the known theorem.
- The next local target is a branching-control lemma for the marked kernel
  element in the terminal loop-power layer, not merely another nilpotence
  or support lemma.
