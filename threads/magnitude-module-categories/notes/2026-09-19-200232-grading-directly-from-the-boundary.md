# Grading directly from the boundary and translation

Date: 2026-09-19T20:02:32+09:00
Agent: Codex (GPT-6)
Status: proved/agent; independent mathematical audit pending

## Replacement

The grading needed in the directed magnitude proof follows by a short
induction on its quotient quiver. This removes the local mesh-presentation
lemma and the argument proving purity by lifting degree projections through
the poset equivalence. The grading and radical-depth conclusions themselves
are retained.

The key observation is to use boundary multiplicity one before constructing
the grading. It forces every tau-projective other than the source to have
exactly one incoming arrow. Translation then makes all predecessors of
every remaining vertex have the same height.

This is a local replacement for the primitive quotient. It does not remove
the standard-form theorem or its mesh grading from the finite graded
assembly of the general, nondirected proof.

## 1. Inputs before any grading or poset realization

Use finite-dimensional right modules over a basic, representation-finite,
representation-directed algebra A over an algebraically closed field k.
Fix a primitive e and its simple E, and put

    B=A/AeA,        D=(mod A)/[mod B],
    P=eA,          I=I_A(E),          d_X=dim_k Xe.

The [direct quotient-sequence proof](2026-09-19-195304-direct-quotient-sequences-and-global-arrow-count.md)
supplies the right sequences tau X -> theta X -> X and their duals.
In particular, when tau X is nonzero, each arrow Y -> X is paired with
an arrow tau X -> Y, with the same middle-summand multiplicity. The
category D is finite and directed, its indecomposable endomorphism rings
are k, and P and I are its unique source and sink. Evaluation gives

    D(P,X) ~= Xe,             D(X,I) ~= D_k(Xe),          (1.1)

so both Hom spaces are nonzero for each surviving indecomposable X.

The elementary dimension identities are

    d_X-d_(theta X)+d_(tau X) = [X=P],

and their left analogues. These follow directly by evaluating ambient
almost split sequences and projective radical sequences at e. The
[direct boundary proof](2026-09-19-191454-ambient-boundary-and-irreducible-ext-simplification.md),
Sections 1--2, gives d_Q=1 for every tau-projective Q.

Consequently, if Q is tau-projective and Q is not P, then

    d_(theta Q)=d_Q=1.

All surviving indecomposables have positive integral d-values. Hence
theta Q has exactly one indecomposable summand, with multiplicity one:

    every tau-projective Q other than P
    has exactly one incoming arrow.                     (1.2)

At P there are no incoming arrows. No grading or poset realization has
been used to establish these facts.

## 2. Construct the height in topological order

Order the vertices of the finite acyclic quiver of D so that all arrows
point forward. Set h(P)=0. Process the remaining vertices X in this
order, maintaining h(Y)=h(Z)+1 for every arrow Z -> Y already processed.

If X is tau-projective, let Y -> X be its unique incoming arrow from
(1.2), and set h(X)=h(Y)+1.

If X is not tau-projective, put Z=tau X. For every incoming arrow Y -> X,
the paired arrow Z -> Y has already been processed. Thus all such Y
satisfy h(Y)=h(Z)+1. Define h(X)=h(Z)+2. This makes h(X)=h(Y)+1 for every
incoming arrow, independently of Y. The middle term is nonzero, since
d_(theta X)=d_X+d_Z>0, so this step always has a predecessor.

The induction constructs a nonnegative integer height on every vertex,
with

    h(Y)-h(X)=1       for every arrow X -> Y,
    h(X)-h(tau X)=2   whenever tau X is nonzero.          (2.1)

In particular, every path of arrows from X to Y has length h(Y)-h(X).
This conclusion concerns the underlying quiver and does not require
choosing compatible arrow representatives or identifying any relations.

## 3. Recover all the Hom and radical-depth conclusions

Let R be the radical ideal of D and N its number of indecomposables.
Directedness and End_D(X)=k imply R^N=0: a product of N radical maps
between indecomposable summands would require a repeated vertex and hence
a directed cycle, or a zero component. Choose arbitrary representatives
of bases of the irreducible spaces R/R^2. Expanding maps modulo R^2 and
iterating until R^N=0 shows that these representatives generate every
radical map as a linear combination of paths. More generally R^q is
spanned by paths of length at least q.

Fix distinct indecomposables X,Y with D(X,Y) nonzero. There is a nonzero
linear combination of arrow paths from X to Y. By (2.1), every such path
has the same length ell=h(Y)-h(X), necessarily positive. Therefore

    D(X,Y)=R^ell(X,Y),        R^(ell+1)(X,Y)=0.          (3.1)

Every nonzero map X -> Y has radical depth exactly ell. In particular,
distinct objects of the same height have no nonzero maps between them,
and every nonzero map between objects whose heights differ by one is
irreducible.

One can now grade the category simply by placing D(X,Y) in degree
h(Y)-h(X), with scalar endomorphisms in degree zero, and extending over
direct sums. Composition respects degrees. All arrow representatives have
degree one; relations among paths with fixed endpoints are automatically
homogeneous because their lengths are equal. No presentation of the
relation ideal is needed. In this grading

    F(X)=D(P,X) is concentrated in degree h(X).          (3.2)

Thus the manuscript's purity conclusion follows from the height already
constructed, without the poset functor or an idempotent-lifting argument.

By (1.1), there are nonzero maps P -> X and X -> I. Put L=h(I).
Equation (3.1) gives

    0 <= h(X) <= L,
    h(X)=0 iff X=P,        h(X)=L iff X=I.               (3.3)

These recover all three conclusions of manuscript Proposition
`prop:purity`. The height agrees with the former grade: both start at P
with value zero and increase by one along every arrow, and every vertex
is reachable from P.

## 4. Consequences for the proof order

The [global arrow count](2026-09-19-195304-direct-quotient-sequences-and-global-arrow-count.md),
Section 3, now applies immediately and gives

    a(D)=2N-L-2,        epsilon(D)=L-(p-1),

where p is the number of tau-projectives. Both the height and this count
can precede the poset realization. The poset construction indexes the
tau-projectives other than P by T, so p-1=|T|. Its equivalence supplies
the one-dimensional objects K_U needed for the later inequality.

The [commutative-square equality argument](2026-09-19-192755-poset-equality-from-commutative-squares.md)
also applies unchanged using its weak-kernel proof: a nonzero map from X
to tau Y between equal-height objects forces their isomorphism by (3.1).
Its alternative explanation through quadratic mesh relations can be
omitted. The earlier radical-depth formulas retain the same depths by
(3.1).

## Canonical implications

This is a proof-internal replacement for the grading input to Claims 3, 9,
and 21. It permits omitting manuscript Lemma `lem:mesh-presentation` from
the directed proof and replacing the proof of Proposition `prop:purity`
by Sections 1--3 above. It neither refutes nor reproves the general mesh
presentation statement; that stronger statement is unnecessary here.

The quotient-sequence and boundary proofs remain independent inputs. The
poset construction and equality argument are retained with fewer
dependencies. Relative almost split sequences over B and the general
proof's standard-form input remain. No new catalog claim is needed, and
the existing claims retain status proved/agent.

The comparison manuscript is `paper/magnitude-conjecture/main.tex`, source
blob `b8bae236f92b9bdf02568ed76c01cfe2dbef4bf8`. The live manuscript,
frozen F1, and Lean source are not edited. Independent mathematical audit
is pending. No data output is produced.
