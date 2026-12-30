# Small wild quotients in every primitive corner

Date: 2026-09-09T04:28:03+09:00
Agent: codex
Status: proved/agent, using the checked Ringel classification

## Statement

Let k be algebraically closed, of arbitrary characteristic. Suppose Lambda
is an infinite-dimensional prime k-algebra, complete for its Jacobson
radical J, with finite-dimensional radical quotients and Lambda/J basic.
Assume every nonzero closed two-sided ideal of Lambda has finite
codimension and Lambda satisfies no polynomial identity.

For every nonzero primitive idempotent e of Lambda, the local corner
C=e Lambda e is infinite-dimensional and has a continuous quotient
isomorphic to one of the following wild algebras. Products in the table
are ordinary algebra products.

| Ringel type | Algebra | Dimension |
|---|---|---|
| (a) | k<x,y,z>/(x,y,z)^2 | 4 |
| (b) | k<x,y>/(x^2,xy,y^2 x,y^3) | 5 |
| (b^op) | k<x,y>/(x^2,yx,xy^2,y^3) | 5 |
| (c) | k<x,y>/(x^2,xy-a yx,y^2 x,y^3), a!=0 | 5 |
| (d) | k<x,y>/(x^2-y^2,yx) | 5 |

Every displayed radical has cube zero. Thus these are quotients already
of C/closure(J(C)^3). Each quotient factors through

    e(Lambda/J^n)e

for some finite n. The corner initially carries the topology induced
from Lambda; finite generation of this corner is not assumed.

Consequently, if an infinite complete basic algebra Gamma with finitely
many simples and finite radical quotients has no infinite continuous PI
quotient, it has an infinite prime quotient Lambda with the stated
property at every surviving primitive idempotent. This applies to the
complete ordinary wide model W_L and the complete finite-length heart
model of any Asai counterexample, by Claim 118.

The bound four or five concerns the local quotient algebra. It does not
bound n or the dimension of an associated ordinary A-module.

## What the absence of the five quotients implies locally

We use the following form of the local calculation in
[the tame proof](2026-09-09-032455-asai-for-all-tame-algebras.md).

**Local lemma.** An infinite prime complete local k-algebra with finite
radical quotients that has none of the five displayed quotient types
has a nonzero central radical element.

Although the earlier lemma was stated with a tameness assumption on all
finite quotients, its proof uses that assumption only to exclude these
five types. Ringel's Theorem (1.4) then places the algebra among the
quotients of his nine complete local presentations or among the two
finite characteristic-two exceptions. The latter are impossible here.
The case calculations in the linked proof apply to every prime complete
quotient of those nine presentations: types 3, 4, 7 and 8 are finite;
types 1 and 2 become commutative; types 5 and 6 have the nonzero central
element x^3; and type 9 has the nonzero central element xy+yx. In the
last three cases, setting that central element to zero makes the
complete quotient finite. No additional tameness condition is used in
those calculations. This proves the stated local lemma.

## A corner and its finite module

Fix e and put

    C=e Lambda e,       r=eJe,       M=Lambda e.

The induced topology makes C linearly compact and local, with radical r.
The powers r^n tend to zero, since r^n is contained in eJ^n e. We first
record two properties that do not require C to be finitely generated.

Every nonzero closed ideal K of C has finite codimension. Indeed,
I=closure(Lambda K Lambda) is a nonzero closed ideal of Lambda and
therefore cofinite, and eIe=K. For the equality, project the closure to
the corner and use e(Lambda K Lambda)e=CKC=K and closedness of K.

Also M is finitely generated as a right C-module. The nonzero ideal
I_e=closure(Lambda e Lambda) is cofinite, so J^h is contained in I_e
for some h. Continuity of multiplication gives

    J^(h+1)e subset closure(Mr).

Choose a finite-dimensional subspace V of M mapping onto
M/closure(Mr). Repeated substitution in M=V+closure(Mr) gives

    M subset VC+closure(Mr^n)       for every n.

The submodule VC is closed: it is the continuous linear image of the
linearly compact space C^(dim V). Since Mr^n is contained in J^n e,
separation gives M=VC. This is a topological Nakayama argument for the
induced topology, not an invocation of finite generation of r.

Left multiplication gives an injection

    Lambda -> End_C(M).

If a Lambda e=0, primeness and e!=0 force a=0. Consequently C cannot
be finite-dimensional, since that would make M and then Lambda finite.
The corner C is prime as well.

## Producing the small quotient

If dim r/closure(r^2)>=3, choose three independent continuous linear
functionals on this linearly compact quotient. Together with the residue
map C->k, they define a continuous surjection from C to type (a).
This includes the case of infinite-dimensional cotangent space.

It remains to consider dim r/closure(r^2)<=2. Lift a basis of that
space. It induces a continuous map from the complete free algebra on
at most two generators to C. Its image is closed by linear compactness.
Modulo any open ideal, Nakayama's lemma for the resulting finite local
algebra makes that image surjective. Thus it is dense and hence all of C.
The powers of the free algebra's arrow ideal have closed images equal
to r^n. These images have finite codimension, so are open in the
induced topology. Conversely r^n subset eJ^n e. The radical-adic and
induced topologies therefore agree, and C has finite radical quotients.

Suppose C had none of the five listed quotients. The local lemma gives
0!=z in Z(C) intersect r. The principal ideal zC is closed, nonzero and
cofinite. The central-parameter argument in
[the PI reduction](2026-09-09-004110-polynomial-identities-force-finite-canonical-models.md)
therefore makes C finite free over a central k[[z]]; primeness supplies
regularity of z.

Since M is finite over C, it is finite over k[[z]]. The preceding
injection embeds Lambda into End_(k[[z]])(M), which is PI. One way to
see the last assertion is to present M by a finite free k[[z]]-module:
its endomorphism ring is a quotient of the subring of the matrix ring
that preserves the presentation kernel. The standard matrix identity
passes to that subring and quotient. This contradicts the hypothesis
on Lambda. Hence C has one of the listed quotients.

In the small-cotangent case, any algebraic map onto one of those finite
algebras kills r^3. The radical powers are open, so this quotient is
continuous. The type-(a) map was explicitly constructed continuously.
In either case the kernel contains eJ^n e for some n, establishing the
claimed finite factorization. The radical-cube assertion follows from
the presentations; in type (d), x^3=y^2 x=0 and y^3=y x^2=0, and the
other words of length three vanish as well.

## Applying the result to a canonical model

Let Gamma be an infinite complete basic algebra as in the statement,
with no infinite continuous PI quotient. The maximal-closed-ideal
construction in the PI reduction gives an infinite prime quotient
Lambda whose nonzero closed ideals are cofinite. It cannot be PI.
The preceding theorem applies at every primitive idempotent that
survives in Lambda.

For an Asai counterexample, Claim 118 excludes infinite PI quotients of
both relevant complete models. Claim 71 and its proof identify the
ordinary wide model as the model of the smallest wide category containing
the two finite canonical semibricks. Thus the new restriction applies
without an additional realization hypothesis.

This does not make every original corner of Gamma wild: some idempotents
can vanish in the prime quotient. Nor is the resulting corner necessarily
the model of the homogeneous extension category of one original simple;
its elements can follow paths through the other surviving vertices.
Induction from a corner of a finite algebra is fully faithful but need
not be exact. No exact embedding of one of these small module categories
into mod A is asserted.

In particular, these local algebras do not themselves supply an infinite
semibrick. Every brick over a finite-dimensional local algebra is its
unique simple: a nonsimple module has a nonzero noninvertible endomorphism
obtained by composing a simple quotient with a simple submodule. Wildness
here is a constraint on a complete model, not a resolution of any of the
four campaign conjectures.

## Checked source and canonical implications

Claus Michael Ringel, *The representation type of local algebras*,
Lecture Notes in Mathematics **488** (1975), 282--305,
[DOI 10.1007/BFb0081230](https://doi.org/10.1007/BFb0081230).
The five presentations and dimensions are in (1.1), printed page 283;
their wildness is Theorem (1.2), page 284; the complete local
classification is Theorem (1.4), page 285. The presentations, including
the opposite algebra and the parameter a!=0, were checked against
`references/derived/pages/the-representation-type-of-local-algebras_p2.png`.
The previously checked pages 284--285 and the source provenance are in
the tame proof. No source original was modified.

Claim 120 now records the explicit small local quotients forced in the
case without infinite PI quotients. Its tame conclusion remains valid:
if every finite radical quotient of Gamma were tame, all of its finite
corners would be tame, contradicting the displayed wild quotient. An
infinite such Gamma must therefore have an infinite PI quotient, and
the PI reduction supplies its prime central-finite refinement.

No computational algebra experiment or data output was used.
