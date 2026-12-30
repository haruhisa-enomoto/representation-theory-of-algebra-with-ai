# The finite simple modules visible from one infinite brick

Date: 2026-12-22T09:14:45+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional E-finite algebra over any field.
Let I=[u,s] be maximal avoiding functorially finite classes,
W=s∩u^⊥ in finite modules, and F the [lower operator algebra](2026-12-22-091138-one-infinite-brick-determines-a-ring-epimorphism-and-two-semibricks.md).
Write h_u,h_s for the small tilted hearts in degrees −1,0,
and H_u,H_s for their Ind-categories. The W-simples X give
all small simples X[1] at u and X at s.

## A symmetry between the endpoints

For each W-simple X the following are equivalent.

1. X occurs in the finite-dimensional part of F-Mod, i.e.
   admits an F-action extending A, necessarily unique.
2. X[1] is a subquotient in H_u of the countable power of
   **one** infinite simple shift there. One can instead use
   any infinite product of infinite simple shifts.
3. X[1] has unbounded multiplicity in h_u.
4. X has unbounded multiplicity in h_s.
5. X embeds in arbitrarily large positive labels of u.
6. X is a quotient of arbitrarily large negative labels of s.

Here unbounded multiplicity means that some **fixed** small
object has finite filtrations with arbitrarily many factors
of that type. In particular the two endpoint multiplicities
are simultaneously bounded or simultaneously unbounded in
this sense, without any assumption on where the least wide
support meets I. If that support is all of mod A, every
W-simple passes the tests.

## Proof

The two equivalences 3⇔5 and 4⇔6, and the last assertion,
are the [ordinary multiplicity tests](2026-12-22-073844-annihilator-ideals-of-infinite-labels-and-corank-under-algebra-quotients.md#unbounded-multiplicity-measured-by-ordinary-quotients)
and the full-support argument there.

In either 5 or 6 the simple X is a module over B=A/J_I.
For each finite [stage](2026-12-22-090839-finite-algebras-acting-on-both-lists-at-a-maximal-interval.md) use a sufficiently long
label as in the condition. The stage action on this label
makes X a submodule in 5 since X∈s and a quotient in 6
since X∈u^⊥. The actions on X are unique, hence compatible,
giving 1. A finite simple F-module on restriction belongs
to W and all finite F-modules do. Thus an F-lift of X is
itself simple.

For 1⇒2 take an epimorphism F→X over F and shift it. The
regular F-module shifted embeds in any product as in 2.
Indeed [Claim 256](2026-12-22-084907-countably-generated-subobjects-of-products-modulo-the-socle.md) gives the embedding of
the pointed quotient at A, now identified with F[1].
Conversely 2 implies 1 by product and subquotient closure.

If 3 fails, X[1] has a projective cover Q∈h_u by the
[projective cover criterion](2026-12-22-063043-wide-intervals-and-multiplicities-of-simples-in-the-tilted-heart.md).
It is projective also in H_u. To lift a map against an
epimorphism take the pullback over Q and a finite sum of
finitely presented generators mapping onto Q through that
pullback, then split the epimorphism in h_u. Every proper
subobject of Q in H_u is contained in the kernel of its
cover map: it is the union of its finitely presented
subobjects by local coherence and each of these is already
so contained. Hence Q has no maps to any infinite simple,
and none to products of them. By projectivity X[1] cannot
be a subquotient, contradicting 2. This proves 1⇒3.
Use the same result for the opposite algebra and DX.
The [opposite identification](2026-12-22-090950-the-operator-algebra-at-an-infinite-label-and-its-finite-quotient.md) sends the
F-action to the action of the lower algebra for the opposite
interval, giving 1⇒4 by 5 for that interval.

## The finite quotient

For clarity the finite-dimensional modules form the finite
module category of F/K with K the least nonzero ideal.
Their restrictions give a full subcategory of W closed
under W-subobjects and quotients, by the stability argument
above or by subquotient closure in H_u. In a finite algebra
model of W this is exactly the category of modules killed
by one two-sided ideal: take a finite sum with the common
annihilator, embed the corresponding quotient regular
module in a finite sum of copies and take finite sums and
quotients. These assertions concern subquotients. We do not
assert extension closure inside W.

In particular the following conditions are equivalent:

* F is simple.
* No W-simple satisfies the six tests.
* Every small simple at u has a small projective cover.
* Every small simple at s has a small injective envelope.

When they hold the wide coatom I has a least wide support
of rank equal to its corank d. Indeed at u omit every
small simple point from the finite space of classes of
injectives. Each omission individually gives an open set
by bounded multiplicity, so their intersection does also,
leaving just the one infinite class. Its [rank](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md)
is d. The corresponding wide interval through u has
functorially finite endpoints: otherwise if it contained
no functorially finite member it would be inside I by
maximality and uniqueness at u, and could not contain
that infinite class. Once it contains a functorially
finite member its endpoints are functorially finite by
the interval correspondence for a length heart, or the
[component description](2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md).
Its wide subcategory contains the least wide support by
the [support theorem](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md).
The same theorem gives the reverse rank bound d.
