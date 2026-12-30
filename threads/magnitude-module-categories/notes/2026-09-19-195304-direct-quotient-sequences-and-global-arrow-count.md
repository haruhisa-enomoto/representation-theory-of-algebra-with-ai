# Direct quotient sequences and a global arrow count

Date: 2026-09-19T19:53:04+09:00
Agent: Codex (GPT-6)
Status: proved/agent; independent mathematical audit pending

## Replacements

Two further steps in the directed magnitude proof admit direct arguments.

* The weak kernel and weak cokernel properties in the primitive quotient
  follow by adjusting maps using the ambient almost split sequence. This
  replaces the application of Iyama II's general quotient tau-category
  theorem to this particular quotient.
* Summing grade changes over all arrows proves
  a(D)=2N-L-2 directly. The separate counts between consecutive grades and
  their recurrence are unnecessary.

Together with the [direct boundary proof](2026-09-19-191454-ambient-boundary-and-irreducible-ext-simplification.md)
and [direct poset realization](2026-09-19-194413-direct-poset-realization-by-generated-relations.md),
the first replacement removes both the general realization theorem and the
general quotient tau-category theorem as inputs to the directed proof.
The terminology of tau-sequences can still be used for the explicitly
constructed sequences. Mesh grading, relative almost split sequences over
B, and the global standard-form input remain.

Use finite-dimensional right modules over a basic, representation-finite,
representation-directed algebra A over an algebraically closed field k.
Fix a primitive e and set

    B=A/AeA,        D=(mod A)/[mod B],        F(X)=Xe.

Write a bar for passage to D. Evaluation is faithful on D: if f_e=0,
then f kills XeA and factors through the B-module X/XeA. Surviving
indecomposables remain distinct and have endomorphism ring k. These facts
use only directedness and the elementary additive-quotient argument.

## 1. Adjusting a factorization to obtain a weak kernel

Let Y be an indecomposable A-module with Ye nonzero. First suppose Y is
nonprojective and write its ambient almost split sequence as

    0 -> L --f--> V --g--> Y -> 0.                       (1.1)

We claim that bar(f) is a weak kernel of bar(g). Take h:Z -> V whose
class satisfies bar(g) bar(h)=0. Thus gh factors through a B-module:

    gh=v u,             Z --u--> C --v--> Y,     C in mod B.

The map v is not a retraction, since Y is not a B-module. Right almost
splitness gives v=gt for some t:C -> V. Now

    g(h-tu)=0.

Ordinary exactness of (1.1) gives h-tu=fs for some s:Z -> L. Since tu
factors through C, passage to D gives bar(h)=bar(f) bar(s). This proves
the weak kernel property, including the case Le=0, when its representing
object becomes zero.

If Y is projective, use its right almost split map rad Y -> Y. The same
adjustment applies; the adjusted map is zero because this inclusion has
zero kernel. Thus the corresponding weak kernel in D is zero.

## 2. The dual adjustment and the resulting sequences

For (1.1), now suppose Le is nonzero. Given h:V -> Z with
bar(h) bar(f)=0, write

    hf=u v,             L --v--> C --u--> Z,     C in mod B.

The map v is not a section, so left almost splitness gives v=tf for some
t:V -> C. Then (h-ut)f=0, and ordinary exactness gives h-ut=sg for a map
s:Y -> Z. Hence bar(h)=bar(s) bar(g). Thus bar(g) is a weak cokernel of
bar(f). The dual argument at an ambient injective has zero weak cokernel.

Here are the additional properties needed to identify these as the
quotient tau-sequences, all without the general quotient theorem.

**Almost split factorization.** Every non-retraction in D ending at
bar(Y) lifts to a non-retraction ending at Y: a retraction upstairs would
remain a retraction downstairs. Its factorization through g descends.
The left almost split property is dual when L survives.

**Arrows and minimality.** For surviving indecomposables X,Y, any map
factoring through a B-module lies in rad_A^2(X,Y), since its two factors
through each indecomposable B-summand are radical. Consequently

    Irr_D(bar(X),bar(Y)) = Irr_A(X,Y).                   (2.1)

Indeed radicals descend, their products lift, and products through killed
objects are zero in the quotient. After deleting the B-summands of V, the
components of bar(g) therefore remain a basis of incoming irreducibles;
the dual statement holds for bar(f) when L survives. This also proves
minimality: an endomorphism fixing the almost split map is the identity
on each multiplicity block modulo the radical, and is thus invertible.

For the weak kernel's own minimality, if L survives then f_e is injective
and nonzero. Hence bar(f) is nonzero, and End_D(bar(L))=k shows that
bar(f)b=bar(f) forces b=1. If L is killed, the zero weak kernel is already
minimal. Weak cokernel minimality is dual, using the nonzero surjection
g_e when Y survives.
For (1.1), faithfulness of evaluation also makes bar(f) monic and bar(g)
epic when the respective endpoints survive. Thus the Hom exact sequences
used later follow directly from these weak (co)kernel calculations.

**No missing middle term.** Evaluation at e is exact on A-modules, so
(1.1) gives

    dim Ve = dim Le + dim Ye.

Thus V cannot vanish in D if either endpoint survives. The exceptional
case of a vanished middle term in the general quotient theorem does not
arise for ambient almost split sequences here. At projectives or
injectives the zero-middle boundary sequence is allowed as usual.

We have therefore constructed the right sequence at every surviving
indecomposable X:

    bar(tau_A X) -> bar(theta_A X) -> bar(X)

for nonprojective X, and

    0 -> bar(rad X) -> bar(X)

for projective X, together with the dual left sequences. All maps are
radical, and the preceding arguments verify their almost split
factorization and minimal weak (co)kernel properties. In particular D is
a tau-category directly from the definition, and

    X tau-projective in D
      iff X is A-projective or (tau_A X)e=0.             (2.2)

The dual statement identifies its tau-injectives. Whenever both endpoints
of an ambient almost split sequence survive, its image is simultaneously
the right sequence at Y and the left sequence at L. The partial
translation is the restriction of tau_A, so its injectivity, inverse, and
matching of middle summands follow from ordinary AR translation.

This supplies exactly the quotient structure used by the direct poset
realization and mesh grading. It does not assert that every short exact
sequence remains exact in the additive quotient.

## 3. Counting arrows by their total grade change

Retain the established pure grading h on D. Let N be its number of
indecomposables and a its number of arrows, with multiplicities. Write
Pset and Iset for the tau-projectives and tau-injectives. Translation is a
bijection between their complements, so both sets have the same size p.
The unique source P has h(P)=0, and the unique sink I has h(I)=L.

Let r(X) and s(X) be the incoming and outgoing arrow counts. Boundary
multiplicity one and the elementary additive equations give

    r(Q)=1 for Q in Pset minus {P},       r(P)=0,
    s(J)=1 for J in Iset minus {I},       s(I)=0.         (3.1)

For example, at a tau-projective Q distinct from P, the equation
d_Q=d_(theta Q) and d_Q=1 force exactly one middle summand of
multiplicity one. The outgoing statement is dual.

Put H_P=sum_(Q in Pset) h(Q) and H_I=sum_(J in Iset) h(J).
Since h(X)-h(tau X)=2, summing over the N-p translated pairs gives

    H_I-H_P=2(N-p).                                     (3.2)

Each arrow raises h by one. Thus summing its target grade minus its source
grade gives

    a = sum_X h(X)(r(X)-s(X)).                          (3.3)

For X outside Pset, the matched middle summands give
r(X)=s(tau X). Change variables Y=tau X in the incoming part of (3.3),
and use (3.1). The result is

    a = 2 sum_(Y outside Iset) s(Y) + H_P-H_I+L
      = 2(a-p+1) - 2(N-p) + L.

Rearrangement proves

    a=2N-L-2,
    epsilon(D)=2N-a-p-1=L-(p-1)=L-|T|.                 (3.4)

This also covers L=0 without a separate case. It uses only the same
grading, translation, and boundary data as the manuscript's slice count;
no new structural input replaces the recurrence.

## Canonical implications

These are proof-internal replacements for Claim 3 and its use in Claims 9
and 21. No statement or evidence status changes, and no new catalog entry
is needed. The first replacement makes manuscript Proposition
`prop:tau-factor` unnecessary as an imported general theorem. The second
replaces the proof of Lemma `lem:slices` by the calculation (3.1)--(3.4).

The direct poset note's dependence on the quotient theorem is now supplied
by Sections 1--2 above. Both replacements preserve the mesh grading and
the equality argument. They do not simplify the separate restriction of
almost split sequences to mod B, or remove the general proof's
standard-form input.

The comparison manuscript is `paper/magnitude-conjecture/main.tex`, source
blob `b8bae236f92b9bdf02568ed76c01cfe2dbef4bf8`. The live manuscript,
frozen F1, and Lean source are not edited. Independent mathematical audit
is pending. No data output is produced.
