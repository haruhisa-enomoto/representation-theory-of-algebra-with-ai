# Exactly which fields allow a shift on finitely many central parameters?

Date: 2026-12-25T00:23:42+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The failure in finite characteristic of the step t ↦ t+1 might
suggest using several parameters or a nonlinear automorphism.
There is a uniform obstruction. It applies even to finite modules
of unbounded dimensions, with arbitrary nilpotent parts in their
central actions.

## Statement

Consider the ordinary construction of [222](2026-12-25-001249-ordinary-localizations-and-morita-equivalence-suffice-for-arc.md)
in the following case. There is a finitely generated commutative
k-algebra C mapping into the center of R. The two charts S,T
invert multiplicative sets U,V in C, respectively. Under the
Morita equivalence the actions of C[1/U] and C[1/V] correspond
by a k-algebra isomorphism

    α : C[1/V] → C[1/U].

Explicitly, on Φ(M) any b in the source of α acts by the image
under Φ of the action of α(b) on M.

**Theorem.** Such data giving the ray and loss of 222 exist over
k exactly when k is not algebraic over a finite field. In the
negative direction we need only that M₀ be nonzero finite and
killed by extension to T. No hypotheses on relations or the
dimension growth are needed.

This includes all pairs of central localizations of a finitely
generated R with finitely generated center, taking C=Z(R).
Indeed an element r/s central in the localization commutes with
the finite list of algebra generators there. A common denominator
in the multiplicative set kills their commutators with r upstairs.
Multiplying numerator and denominator by it gives a central
numerator. Injectivity of the map from the localized center
follows directly by clearing denominators. Morita equivalence
identifies centers since these are the natural endomorphisms of
the identity on the module category, by evaluation on the regular
module and naturality on all maps from it.

## The reduction to points

For a finite module M use its finite set of central characters
over an algebraic closure K of k. Concretely take all k-algebra
maps C→K killing the kernel of the action on M. The image of C is
a finite-dimensional commutative algebra, so a nonzero M has a
nonempty finite set. An element acts invertibly just when it
is nonzero at every character. Indeed its inverse when invertible
is a polynomial in its action, and nonunits belong to a maximal
ideal.

Write D(U) for the characters avoiding zero on U, and likewise
for V. The correspondence α gives a bijection

    f : D(U) → D(V),        χ ↦ χ ∘ α

using the unique extension of χ to fractions, then restricting
back to C. If M is on the first chart, Φ(M) is finite since it
is obtained by tensor with a finitely generated projective right
S-module. Its character set is exactly the image by f of that
of M. Indeed faithfulness identifies the kernels of the two
localized actions via α. This also proves that for a given seed
one need only check the **forward orbits of its characters** to
decide whether all the steps exist. In particular there is no
assumption of absolute simplicity.

When T kills M₀, some element of V kills M₀, by taking a product
over a finite basis. Choose one initial character χ₀. It lies
outside D(V), while every later χ_i lies in D(V). No character
can repeat, since injectivity would pull a repetition back to
one at χ₀.

## The field obstruction and its converse

Suppose k is algebraic over a finite field. Fix m algebra generators
of C. On these coordinates f is given by m fractions in the
generators, with denominators nonzero on D(U). Their coefficients
and the m initial values lie together in a single finite subfield
of K, say of size q. Every defined iterate has coordinates in
that subfield. Thus the number of consecutive points, including
the seed, is at most q^m. This proves the obstruction. The argument
only uses finitely many fractions even if U or V is infinite.

In the other direction, take C=k[t] in the [moving Kronecker
reflection](2026-12-25-001333-a-doubled-kronecker-reflection-gives-the-origin-for-arc.md). There α sends t to s+s²t
and identifies the charts inverting t and 1+s t. In characteristic
zero take s=1. In positive characteristic a field not algebraic
over the prime field has a transcendental element, which has
infinite multiplicative order and can serve as s. The calculation
of 223 supplies all the hypotheses of 222.

The restriction to corresponding central parameters is essential
to the scope of this theorem. Even for a pair of central charts
the argument needs a finite list controlling the transition and
detecting loss. It says nothing against the [two orders on a
cycle](../../representation-at-infinity/notes/2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md) over finite fields, where the inverse
is defined by conditions on matrices.
