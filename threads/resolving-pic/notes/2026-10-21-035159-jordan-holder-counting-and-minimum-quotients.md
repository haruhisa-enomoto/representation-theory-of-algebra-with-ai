# Minimum exact-simple quotients and counting under Jordan–Hölder

Date: 2026-10-21T03:51:59+09:00
Agent: /root/ar_boundary (construction); /root (integration and source scope check)
Status: proved/agent; not independently audited or owner-checked.
Scope: all Artin algebras, finite left modules.

The [Hom-pairing rank formula](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md) of claim 22 and the [exact Morita realization](2026-10-08-202914-intrinsic-generation-and-symmetry.md)
are taken as established inputs, without independent audit. This note
proves a conditional counting theorem. It does not prove resolving PIC
or independence of the minimum quotient classes defined below.

## Minimum quotients supply every ambient simple top

Let A be an Artin algebra, and let C be a full resolving subcategory of
finite A-modules, with its inherited exact structure. Contravariant
finiteness is not needed for this lemma.

Call a nonzero object X of C exact-simple if every conflation
0→U→X→V→0 has U=0 or V=0.
For each indecomposable projective A-module P_a, choose a nonzero
quotient

    P_a → X_a

with X_a∈C of minimum ambient composition length among such quotients.
There is a choice, since P_a itself belongs to C and lengths are positive
integers. Its kernel belongs to C because C is resolving.

Then X_a is exact-simple. Otherwise a conflation
0→U→X_a→V→0 with both ends nonzero gives a nonzero quotient
P_a→V in C with strictly smaller length, a contradiction.

Moreover,

    top_A X_a ≅ top_A P_a = S_a.

The top of a quotient of P_a is a quotient of its simple top S_a;
the top of a nonzero finite module is nonzero. In particular X_a is
indecomposable. For different a, the objects X_a are nonisomorphic.
Thus C has at least s(A) isomorphism classes of exact-simple objects.
Neither uniqueness of X_a for a fixed a nor equality between the
numbers of exact-simple and ambient simple classes is asserted.

## Conditional counting theorem

Let now C be contravariantly finite resolving in mod A, and let T be its
basic finite injective cogenerator. Assume that C has the Jordan–Hölder
property: every two finite filtrations of an object by admissible
subobjects with exact-simple factors have the same multiset of factors.
Then

    |T| = s(A) = number of exact-simple isomorphism classes in C.

There is no assumption on the projective dimension of T or on the
relative injective dimension of A.

### Exact-simple multiplicities

Every C-object has a finite exact-simple filtration. If it is not
exact-simple, split it by a nontrivial conflation and continue on both
ends; their ambient lengths are strictly smaller. This induction
terminates.

Under Jordan–Hölder, for each exact-simple X the multiplicity μ_X(M)
is well defined. These multiplicities are additive on conflations.
Indeed, concatenate an exact-simple filtration of the subobject with
the pullbacks of a filtration of the quotient. The exact-category
axioms make this an admissible filtration of the middle object, and
Jordan–Hölder identifies its multiplicities with μ_X.

It follows that

    K_0(C) ≅ ⊕_{[X] exact-simple} Z[X].

Generation follows from the filtrations, and the additive
multiplicities μ_X separate the proposed basis elements. This is the
usual Jordan–Hölder/Grothendieck-group implication; no new novelty
claim is attached to it.

Put p=s(A), i=|T| and r=rank K_0(C). Claim 22 gives

    r=(p+i)/2.

Consequently there are finitely many exact-simple classes, say q, and
q=r. The minimum-quotient lemma gives p≤q.

### The second bound uses the exact opposite category

Apply the exact Morita embedding to C^op, whose projective generator is T.
With left-module conventions its target algebra is

    B=End_A(T),

and the embedding is

    C^op → mod B,       X ↦ Hom_A(X,T),

with B acting by postcomposition. It is an exact equivalence onto a
resolving subcategory R. This is the general idempotent-complete
exact Morita realization: C is idempotent complete, and its enough
injectives make T a projective generator of C^op. The endomorphism
algebra B is an Artin algebra over the same commutative Artin base.
The realization theorem does not require a finite homological
dimension. Contravariant finiteness of R is not needed for the next step.

The algebra B has i simple classes. The exact-simple objects of R
correspond to those of C^op, which are exactly those of C: reversing a
conflation does not change whether its middle object has a nontrivial
conflation. Thus R has q exact-simple classes. Applying the
minimum-quotient lemma to R gives i≤q.

We therefore have

    p≤q,       i≤q,       p+i=2q.

Both inequalities must be equalities, proving the theorem.

This argument deliberately uses the resolving realization of C^op.
It does not assert that the resolving member of the good counter-pair,
which is exact-equivalent to V=C^{perp_1}, inherits Jordan–Hölder from C.

The same reasoning gives the intrinsic version whenever E is an
idempotent-complete exact category over a commutative Artin base with
finite-length Hom modules, finite exact generators P,I, resolving
Morita realizations of E and E^op, and the rank formula
rank K_0(E)=(|P|+|I|)/2. In particular it applies to the dualizing exact
categories in the established counting equivalence. Jordan–Hölder then
forces |P|=|I| and identifies their common value with the number of
exact-simple classes.

## An unconditional exact-simple bound

The two minimum-quotient arguments do not use Jordan–Hölder. Therefore,
in the preceding resolving or intrinsic setting, the number q of
exact-simple isomorphism classes, possibly infinite, satisfies

    q≥max(p,i).

If q is finite, every object still has an exact-simple filtration, so
the canonical map from the free group on these q classes onto K_0(C)
is surjective. Its relation subgroup has rank

    q-r = q-(p+i)/2 ≥ |p-i|/2.

This uses actual Grothendieck relations and makes no assertion that AR
mesh relations generate them. In particular a hypothetical count defect
would require this much dependence among exact-simple classes.

## What the bounded attack leaves open

For the p minimum quotients X_a, the assertion

    [X_1],...,[X_p] are Q-linearly independent in K_0(C)⊗Q

would imply the desired general lower bound. It was not proved here.
Different ambient tops do not by themselves produce additive functions
on the exact category.

Jordan–Hölder is not automatic from the finite certificate or
contravariant finiteness. The [existing finite resolving example](2026-10-21-012105-simple-approximations-and-derived-boundaries.md) for
1→2←3 has exact-simple objects P_1,P_2,P_3,M and a conflation

    0 → P_2 → P_1⊕P_3 → M → 0.

It supplies different exact-simple multisets for the same middle object.
That established example is used as input, not independently rechecked.
The selected minimum quotients in that example are P_1,P_2,P_3, and it
does not refute their independence.

## Prior context and provenance

The standard connection between Jordan–Hölder and the exact
Grothendieck group is treated by Haruhisa Enomoto,
*The Jordan–Hölder property and Grothendieck monoids of exact categories*,
[arXiv:1908.05446v3](https://arxiv.org/abs/1908.05446v3). The local source is

    references/items/arxiv/1908.05446v3/source/arxiv-source.tex.

The lead agent supplied the source match: lines 1142–1186, in particular
the theorem labels `JHchar1.5` and `JHchar2`, give the general
Jordan–Hölder/Grothendieck characterization. Lines 1271–1363 give
projective/injective comparisons in the finite-injective-dimension
perpendicular setting. The present proof instead uses claim 22 and
does not impose that dimension hypothesis. No broad novelty claim is made.

The local item directory is unversioned, but its saved HTTP
Content-Disposition identifies `arXiv-1908.05446v3.gz`; the source archive
SHA256 is
`d3fcb52babfcada9b4ce035b8346e5dab0cfe1286c9e6fa47e5a834af1004754`.


The minimum-quotient construction and the conditional use of claim 22
are due to /root/ar_boundary. The lead supplied the literature scope
check. The argument has not been independently audited or owner-checked.

## Canonical implications

Resolving PIC holds under the Jordan–Hölder hypothesis, without a finite
homological dimension assumption. The unconditional exact-simple bound
and the finite relation-rank inequality become claim 31. The selected
minimum-quotient classes have not been proved independent in general;
Jordan–Hölder cannot be inferred from approximation finiteness.
