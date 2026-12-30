# Long labels generate each stage lattice and repair the rank comparison

Date: 2026-12-13T05:02:12+09:00
Agent: OpenAI Codex
Status: proved/agent for the repair, open for the one-sided comparison.
Pending independent audit and owner check.

Use the algebraically closed minimum model B of rank n, its strict
cut (t,f), and the finite stages in the germ algebra as defined
in the [simple target construction](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).

## Correction

After the presilting argument under “Rank and coverage at a finite
stage”, that construction says the number of summands cannot
increase. Extension of scalars can split an indecomposable. The
assertion does not follow just from the complex being silting.
For example extension from k to k×k takes the regular tilting object
to a sum of two different indecomposables. That example concerns
the inference alone. Here is a replacement proving the stated
rank theorem under the full stage hypotheses.

## Surjectivity on composition lattices

Recall that a stage A contains B in the germ algebra and satisfies

    A/B ∈ t,       D(A/B) ∈ f,

using respectively the left action and the dual of the right action.
At this point put no rank condition on A. Use the label and
faithfulness tests preceding the rank argument. In particular at
each stage its relative simples are exactly its modules restricting
to labels. Every sufficiently long label lifts uniquely. For any
two modules lifting to the stage, maps between them with source
in t or target in f are linear over the stage. There is also the
test when the source or target is a sufficiently long label.

**Every tail of the labels lifting to A generates the composition
lattice of A integrally.** Indeed take a sufficiently long cutoff
and use the argument for B inside A. Each shorter positive label
over A is the quotient of an arbitrarily long positive label by
a map linear over A. The kernel is in the restricted torsion-free
class and filtered over A by negative labels. Each has strictly
smaller absolute weight than the given shorter label. Dually each
shorter negative label over A embeds into an arbitrarily long
negative label, with positive filtration factors in the cokernel
of strictly smaller absolute weight. Induct on the finite set of
absolute values below the cutoff. This gives every label over A,
including every simple. We have used only the finite-stage tests
and the inputs on B-labels.

In particular, whenever A⊆C are stages, the map on composition
lattices by restriction is surjective. A common tail lifts to C and
restricts to the given lifts over A by uniqueness. Hence the ranks
are nondecreasing from n, and equality implies unimodularity.

## A single exhaustion

First run the construction of proper extensions **only for stages
already known to have rank n**, starting with B. At such an A
the lattice isomorphism has already been proved. The presilting
argument gives local coverage in full A-coordinates. For precision
one uses a full chamber of B sufficiently near the strict separator.
The induced complex generates since the original one does and the
regular module extends to the regular module. The n independent
classes of the induced summands span the projective lattice and give
a full cone contained in a silting cone, whether or not an individual
summand splits. The local coverage argument at other nearby rational
points needs only presilting. Thus the regular tests, strict
quadratic inequality and proper extension argument apply.

For the algebra S of natural operators on the resulting faithful
classical interval over A one has

    rank S ≤ rank A.

This is precisely the [interval rank bound](2026-12-12-203404-lifting-the-maximal-labels-of-a-length-cutoff-to-the-interval-algebra.md#3-the-interval-algebra),
through the end of §3. To recall the reason, use the tilting
generator at the upper end and its quotient Q by the lower
torsion radical. End(Q) is a quotient of the tilting endomorphism
algebra. As a module for this quotient on the evaluation side Q
is rigid of projective dimension at most one. Its endomorphism
algebra there is S, so the bound follows from the number of
indecomposable summands of a partial tilting module. The quotient
statement uses lifting along the lower torsion radical. No bound
on splitting by base change is needed.

The proper extension A' in the germ algebra is an algebra quotient
of S, so has rank at most n. By the preceding surjectivity its rank
is exactly n. Thus there is an infinite strictly increasing chain
of stages of rank n with unimodular transitions. Apply the
stationarity exclusion and simplicity proof of the simple target
construction to this chain. They use the rank condition only on
this chain. Its union F contains every stage, by the sum and
perpendicular argument there, which imposes no rank condition
on the extra stage.

Finally each stage lies in one term of this chain by finite
dimension. Surjectivity on composition lattices in both inclusions
now proves the full rank assertion for all stages. In particular
all the consequences of Claim 95 may use this argument. In
[the elementary tensor step](2026-12-12-191553-building-the-interval-limit-by-extensions-and-radical-quotients.md#the-rank-argument)
the endomorphism map is surjective by a separate tensor calculation.
The quotient of the endomorphism algebra there really does bound
the number of different summands.

## One-sided subalgebras

For the [one-sided algebra](2026-12-13-015418-images-of-tilting-modules-in-projectives-and-an-embedding-into-a-kronecker-category.md#a-finite-algebra-on-the-upper-side)
C=A_g, the proof only gives D(C/B)∈f. The claim there that C has
rank n by tilting and factorization on projective K₀ is unsupported.
Factorization gives rank at least n. The tilting module Y_g gives
equality with the rank of End(Y_g) but the same splitting issue
prevents using the number of summands over B before extension.
The two-sided proof does not apply without the other sign.

Retain the [transfer result](2026-12-13-035704-the-minimum-rank-hypotheses-at-finite-stages-and-on-images-of-tilting-modules.md)
at every genuine stage. For these one-sided algebras and the
endomorphism algebras of the images retain the two hypotheses on
the torsion classes, leaving equality of ranks open. The numerical
formulas and Kronecker functor in Claim 102 do not require the
one-sided rank equality.

## Canonical implications

Use the exhaustion proof for Claim 95. In Claim 105 the
minimum-rank conclusion for the images of tilting modules has
to be restricted as stated above.
