# Could homological conjectures be independent of ZFC?

Yes, this is logically possible. But a conjecture remaining open for decades
is not evidence of independence, and the Whitehead problem has an important
difference from the usual conjectures about finite-dimensional algebras.
The initial investigation found a concrete restriction on the analogy:
forcing cannot change the truth of several of these finite-dimensional
conjectures. That restriction still leaves possible unprovability in ZFC open.

Only basic familiarity with modules, projectivity and Ext is needed below.

ZFC means Zermelo–Fraenkel set theory with the axiom of choice. It is the
usual collection of foundational axioms in which ordinary algebra is carried
out. A statement is **independent of ZFC** if neither it nor its negation has
a proof from those axioms. This is stronger than saying that nobody has
found a proof. It also does not mean that mathematical reasoning about the
statement must stop: additional axioms can settle it.

Gödel's incompleteness theorem, strengthened by Rosser, guarantees that,
assuming ZFC is consistent, some statements about natural numbers are
independent of it. It does not identify Auslander–Reiten, finitistic
dimension, or any particular familiar conjecture as one of them.
See [Avigad's notes, Sections 4.4–4.7](https://www.andrew.cmu.edu/user/avigad/Teaching/candi_notes.pdf).

Whitehead's question is an especially striking example because its statement
already looks homological:

```text
For every abelian group G, does Ext¹_Z(G,Z)=0 imply that G is free?
```

The vanishing says that every short exact sequence
`0 → Z → E → G → 0` splits. Shelah showed that the answer for arbitrary
groups is independent of ZFC, assuming ZFC is consistent. For **countable**
groups the answer is already yes in ZFC; the independence concerns
uncountable groups. See [Shelah (1974), introduction and Conclusion 3.6](https://shelah.logic.at/papers/44/)
and [Shelah (1975), Theorem 0.1](https://shelah.logic.at/papers/52/).

There are even examples involving a numerical homological invariant. Put
`R = ∏_(n∈N) F₂`, the ring of all infinite sequences of zeros and ones,
with coordinatewise operations. Osofsky's theorem gives

```text
global dimension of R = 2  ⇔  the continuum hypothesis holds.
```

The continuum hypothesis says that no cardinality lies strictly between the
natural numbers and the real numbers. The ring R is infinite-dimensional,
and its global dimension concerns arbitrary modules. This example shows
that independence can occur inside homological algebra, while keeping its
scope distinct from finite-dimensional algebra.
See [Osofsky (1970), Section 3.3](https://www.ams.org/journals/tran/1970-151-02/S0002-9947-1970-0265411-1/S0002-9947-1970-0265411-1.pdf).

For Auslander–Reiten, the version considered here says that, for every
finite-dimensional algebra A and finitely generated left module M,

```text
Extⁱ_A(M, M ⊕ A)=0 for every i>0  ⇒  M is projective.
```

Over a finite field, A and M are finite tables of coefficients. Projectivity
and any one Ext group can be checked by finite linear algebra. However,
the condition involves **every positive degree**. Checking the first
million degrees does not check them all. Thus a finite description of a
putative counterexample need not come with a finite computation certifying
that it is a counterexample.

Here is where forcing enters. Very roughly, forcing builds a larger
universe of sets while preserving the foundational axioms. It can add new
subsets of the natural numbers and change statements about uncountable
objects. It does not add new natural numbers or change ordinary arithmetic.
Consequently, it cannot change the truth of the finite-field version of
Auslander–Reiten. The same conclusion holds for finitistic dimension,
Gorenstein symmetry, and Cartan determinant over a fixed finite field.

The accompanying argument goes further for Auslander–Reiten, little
finitistic dimension, and Gorenstein symmetry: their universal
finite-dimensional versions over arbitrary fields, over algebraically
closed fields, and over C are also invariant under forcing. The reason is
that failures can be described over countable fields with sufficiently
simple logical conditions. The algebraic reduction is recorded as
**proved/agent**, using a standard absoluteness theorem from logic; it has
not received an independent audit. See the [claim catalog](CLAIMS.md) for
the exact scope and proof links.

**Invariance under forcing does not imply provability in ZFC.** Even a
statement purely about integers may be unprovable. The distinction is
between changing which infinite sets are available and the limitations of
a system of proof. An independence proof for an arithmetic statement cannot
simply consist of forcing its truth to change.

My present assessment is that independence is a legitimate possibility,
but there is no positive evidence for it in this initial investigation of
Auslander–Reiten, little finitistic dimension, Gorenstein symmetry, and
Cartan determinant. The checked sources and targeted searches yielded no
independence theorem for those conjectures. I would continue the algebraic
attacks. A useful role for logic is to clarify precisely what would count
as a counterexample and which methods could establish unprovability.

The [thread ledger](LEDGER.md) links the technical arguments and source
checks. **Update (December 2026):** three of the four conjectures above —
Auslander–Reiten (`hexagon:2612.03817v1`, `PALOMAR-2026-12-24-000158`),
Gorenstein symmetry (`hexagon:2612.01488v1`, `PALOMAR-2026-12-23-000024`),
and little finitistic dimension (`hexagon:2612.01488v1` Cor. B) — have since
been refuted in ZFC over every field (hence are false in ZFC, not
independent). Among the four, only the Cartan determinant conjecture remains
open.
