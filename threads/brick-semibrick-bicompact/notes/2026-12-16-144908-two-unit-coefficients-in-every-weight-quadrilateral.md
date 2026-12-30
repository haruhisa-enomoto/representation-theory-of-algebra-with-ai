# Two unit coefficients in every weight quadrilateral

Date: 2026-12-16T14:49:08+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Take an E-finite algebra of rank three over an algebraically closed
field, a non-functorially finite torsion pair (t,f), and its strict
separator θ. Write p for absolute θ-value on either side. Use
positive labels (t-relative simples) and negative labels (f-relative
simples). Retain all labels with p≤r, for sufficiently small r>0.
Take the positive generators with no proper retained positive label
quotient and the negative generators with no proper retained negative
sublabel.

**Theorem.** If there are four generators, one can name them U,V
negative and P,Q positive so that

    [U]+[P] = c[V]+d[Q],                 c,d positive integers,     (1)
    Hom(U,P) = 0,                     dim Ext¹(P,U) = 1.

The nonsplit middle of P by U is a retained label filtered by
V,Q. In particular the two unit coefficients occur on the same
side, and on a Hom-orthogonal pair. We prove the result also when
there is just one orthogonal pair across the signs. We do not
require the other pair V,Q to be orthogonal.

## Cutoff facts in this setting

Here are the inputs for using the [weight cutoff](2026-12-16-095556-ordinary-filtrations-of-the-entire-tail-at-a-weight-cutoff.md)
without a minimum-model hypothesis. The absolute weights tend
to zero on growing labels. Indeed along an infinite chain of
negative proper embeddings the successive cokernels in t have
p tending to zero, by subtraction. Filtering these by positive
labels gives arbitrarily small positive-label weights. The dual
argument gives arbitrarily small negative-label weights. Such
chains exist on both sides, and each fixed negative embeds into
all sufficiently long negatives, dually for positives, by
[Claim 69](2026-12-12-180544-the-order-on-relative-simples-and-filtrations-at-the-two-components.md).
This proves the limit. Bounded lengths contain only finitely many
labels. By [Claim 4](../CLAIMS.md#4-missing-directions-in-rank-three)
the coordinates of θ are rationally independent, so p distinguishes
all labels. Indeed equal class forces a nonzero map, necessarily
invertible between labels of the same length.

Thus the argument for [integral generation by any tail](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md#inputs-on-the-labels)
applies. In the cutoff proof take K to be the whole category.
All required equal-class tests hold everywhere and finite generation
of torsion classes gives functorial finiteness. Hence the ordinary
filtrations, image closure, extremality, integral generation and
the Hom and extension bounds there apply, with no use of stages.
In particular all retained labels are nonsimple, the two lists
are separately semibricks, and H, their ordinary filtration category,
is closed under images, torsion radicals and torsion-free quotients.
Any t- or f-object of p≤r belongs to H. For a nonzero map between
opposite generators the sum of their absolute weights is strictly
greater than r. This follows by taking a positive label quotient of
the cokernel or a negative sublabel of the kernel, necessarily omitted.

Suppose there are four generators. Write modules in place of their
classes in vector identities. By the
[transition calculation](2026-12-16-143237-changing-the-cutoff-one-label-at-a-time.md#four-generators)
we have, after naming the two lists,

    aU+bP = cV+dQ,                   a,b,c,d positive integers,     (2)
    Hom(V,P) ≠ 0,                    Hom(U,Q) ≠ 0.

The relation is primitive and spans all integral relations. This
uses only extremality, the signs, integral generation and equal class.

## A matrix test including one extended target

We need two exclusions.

* All four Hom spaces from U,V to P,Q cannot be nonzero.
* Suppose Hom(U,P)=0 and E is a positive label in a nonsplit sequence
  0→U→E→P→0, with Hom(E,Q)=0. Then all four Hom spaces from U,V to
  E,Q cannot be nonzero either.

Write T=P or E respectively. In the second case Hom(Q,E)=0
by the sequence. Suppose all four spaces are nonzero. Take a map

    z: U⊕V → T⊕Q

using one fixed nonzero map per entry times an arbitrary nonzero
scalar, using the specified inclusion U→E in the second case.

### Every such matrix is monic or epic

We give a filtration argument because the generators need not be
simples of one finite stage. Write |X| for ordinary composition
length. Suppose the image I has length strictly below both
|U|+|V| and |T|+|Q|. Put J=tI, L=I/J. Both belong to H.

First consider any object W with these same strict length bounds
admitting two different multiplicity vectors of H-filtrations.
By (2), for some positive multiple of that relation, the two
expressions of W are

    A U + B P + Z = C V + D Q + Z,

where A,B,C,D are positive integers and Z has nonnegative
coefficients. The bound by |U|+|V| precludes U or V in Z.
For T=P this situation is impossible since the first expression
requires |P|<|V| and the second |V|<|P|. For T=E the bound by
|U|+|P|+|Q| precludes Q in Z. Furthermore A=1. Indeed

    (A−1)|U|+B|P| < |V| < |U|+|P|.

Thus in the extended case W has class U+mP for some m≥1. Its
θ-value is positive since θ[E]>0.

If both U and V map nontrivially to L, they embed and generate L
as their sum. Their images intersect nontrivially by length.
The quotients by the two images belong to t since each is a
proper quotient of the other generator. They have p smaller
than that of the removed subobject since L∈f. They therefore
belong to H. This gives two different multiplicity vectors for
L, since a single vector containing both U and V would violate
the length bound. This is impossible even in the extended case
by θ[L]<0.

Consequently at least one whole column maps into J. Thus J has
nonzero projections to both T and Q, necessarily epic. The
kernel of each projection belongs to f since it is a proper
submodule of the other target. Its p is smaller than that of
the corresponding quotient T or Q since J∈t. Hence again we have
two H-filtrations, one containing T (refined to U,P if needed),
the other Q. The multiplicity vectors are different by length.
Only the extended case remains, with J of class U+mP. The kernel
of J→E now has class (m−1)P and belongs to f, so is zero.
This would give E≅J→Q nonzero. This proves the matrix assertion.
No z is invertible by the torsion signs.

### Lifting squares

For two such matrices z,z' the obstruction space

    { ξ ∈ Ext¹(T⊕Q,U⊕V) : z*ξ=0, z'_*ξ=0 }                      (3)

is zero. Use the [simultaneous self-extension trace test](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md#simultaneous-self-extension-traces),
valid here since each semibrick is left finite. The diagonal
blocks of z*ξ vanish. In each such block the summands have
independent trace spaces because each trace equals that of the
pushout to its target T or Q, and these two form a semibrick.
Thus every entry pulls back to zero along its chosen map, by
individual trace injectivity. Its pushout along that map also
vanishes by equality of traces. On original generator pairs this
annihilates the entry by (3) of the weight cutoff proof.

For E the entry in Ext¹(E,U) is already zero by pullback to U:
it would come from Ext¹(P,U), spanned by the defining extension.
Only the entry in Ext¹(E,V) can remain. The off-diagonal block of
z*ξ gives vanishing on U→E as well, so this entry comes from
Ext¹(P,V). Its pullback along V→E→P is zero. The composite is
nonzero since Hom(V,U)=0. Again pullback vanishing implies pushout
vanishing by the trace test, so the class in Ext¹(P,V) is zero.

Now vary the alternating cross ratio of the four scalars. All
matrices have the same orientation by length. A nonzero map
between the cokernels, or the kernels in the epic case, exists
by equal class. It lifts to a commutative square by (3), as in
the [matrix lifting argument](2026-12-15-214925-maps-between-signed-labels-and-between-simple-modules-of-a-stage.md#lifting-a-map).
This is impossible between two different cross ratios since the
vertical maps must be diagonal scalars. Both exclusions follow.

## Opposite orthogonality forces an extension

By the first exclusion some pair in (2) on one side of the
relation is orthogonal, say U,P. We show Ext¹(P,U)≠0.
Take the weight g stabilizing U and P simultaneously. Its
semistable simples are exactly these two. By the
[maximal-semibrick formulas](2026-12-12-175112-two-components-of-the-orthogonality-graph-at-a-rank-three-cut.md#numerical-bounds-and-the-first-tie),
the strict positive torsion class is the left Hom perpendicular
of the two, and the strict negative class their right perpendicular.
Thus Q is strictly positive and V strictly negative in these
torsion-pair senses.

Take a full chamber incident to g putting P on its positive
side and U on its negative side. Such a chamber exists by local
finiteness at g and the stability tests on proper quotients and
subobjects, perturbing g slightly towards θ. In its two-term
heart P,Q,U[1],V[1] all occur as objects. The weight g is
nonnegative on that heart. If Ext¹(P,U)=0, every ordinary
g-semistable module has a filtration by P's followed by U's,
by interchanging adjacent factors. Thus a heart object of
g-value zero is filtered there by P and U[1]. Indeed each
ordinary cohomology is g-semistable by the weak chamber signs
on quotients and submodules, and degree zero cannot have a
quotient U or degree −1 a submodule P. Consequently P and U[1]
are simple in the heart, by independence and nonnegativity.
But Q needs a positive simple subobject different from P and
V[1] a shifted simple quotient different from U[1], by the
two semibricks and the vanishing of maps from shifted modules
to ordinary modules. This would require four simples. This
proves the asserted extension. The argument only requires an
orthogonal pair and one same-side orthogonal partner for each
member.

Let E be the nonsplit middle of P by U, a retained label by
the cutoff proof. Suppose E is positive, the negative case
being dual. If E maps nontrivially to Q then E→Q is epic and
its kernel belongs to f with p smaller than p(Q). Thus E−Q
is a nonnegative integral combination of the four generators.
By (2) this requires a=b=1 and the combination is exactly
cV+(d−1)Q. In particular the filtration of the kernel followed
by Q is as claimed. Dually for negative E the same conclusion
holds if V maps nontrivially to E.

## The other possibility for a middle

Suppose E is positive but Hom(E,Q)=0. Then

    Hom(V,E) ≠ 0,          p(V)>p(U),          Hom(V,Q)=0.         (4)

For the first assertion use the two real coordinates λ of
[Claim 69](2026-12-12-180544-the-order-on-relative-simples-and-filtrations-at-the-two-components.md#two-real-coordinates)
with its dual convention on positives. If the component of U,P
has sign s, the positive coordinate λ_s(P) strictly exceeds
λ_s(Q) since P has an edge of that sign and is orthogonal to Q.
Now λ_s(E)≥λ_s(P) by E→P. If V,E were an edge, its sign would
be −s since U,V are orthogonal and the same-side vertices in
each component form a chain. Thus λ_(−s)(E)>λ_(−s)(Q) too.
This contradicts orthogonality of E,Q by the two-coordinate
test. Hence V maps nontrivially to E.

If the map is epic, its kernel is a proper submodule of V in f
and has p>r since V is a generator. If it is monic, the quotient
is in t and has p at least p(P). Indeed any positive label
quotient of this quotient with p≤r surjects onto P or Q and
the latter is impossible. Thus in either case

    p(V)+p(E) ≥ p(P),

which gives p(V)>p(U) by distinctness. The last assertion of (4)
now follows from the extended matrix exclusion.

## Completing the proof

It remains to consider (4). Apply the extension argument to V,Q
and call its nonsplit middle R. If R is positive and maps to P,
or negative and receives a map from U, we obtain the theorem
with sides exchanged. If R is positive and does not map to P,
(4) forces p(U)>p(V), impossible. Thus assume R negative with
Hom(U,R)=0.

There must be a map R→E. Otherwise the edge R,E cannot have
the sign of U,P by orthogonality of R,U, or that of V,Q by
orthogonality of E,Q. The signs of U,P and V,Q are opposite
because U,V are orthogonal. This contradicts the two-component
theorem. On the other hand

    p(E)+p(R) = p(P)+p(V)−p(U)−p(Q) < min(p(P),p(V))

since U→Q gives p(U)+p(Q)>r. A monomorphism R→E is therefore
impossible by taking a positive label quotient of its cokernel
as in (4). An epimorphism is impossible dually by Hom(U,R)=0.
These exhaust the possibilities and prove (1).

The proof constrains each quadrilateral separately. It does
not show that the decreasing-weight procedure ends.
