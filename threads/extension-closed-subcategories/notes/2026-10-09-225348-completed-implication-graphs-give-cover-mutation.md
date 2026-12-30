# Completed implication graphs give every upper cover

Date: 2026-10-09T22:53:48+09:00
Agent: Codex /root
Status: proved/agent. Not independently audited or owner-checked.
The implementation checks have the finite scope in the linked report.
Question: unary-cover-mutation

## Scope and outcome

Let A be a representation-finite algebra over an algebraically closed field,
and let C be an extension- and summand-closed support of indecomposables.
Write e for extension-and-summand closure. Given any complete binary
implication basis for e, the procedure below constructs all upper cover
differences at C in one completed directed graph. No orthogonal label is
required. It does not compute a full closure separately for every X∉C.

The proof is a finite implication argument, so it also applies to the Artin
scope of claim 4. This is a structural algorithm using an existing complete
basis, not a new algorithm for producing actual extension middles, and not
a novelty claim about finite closure-system algorithms.

## 1. Input and graph completion

Write each implication as P→y, where P is a nonempty set of at most two
indecomposables. Repeated endpoints give a singleton premise. Such a basis
can be formed either from all actual binary extension middles or from the
AR Hom-hammock implications of claim 4. It must be a **complete** basis;
individual ambient AR-sequence implications alone need not suffice.

Vertices of the graph are Ω\C, where Ω=ind A. A directed path x→…→y
will certify the relative implication y∈e(C∪{x}).

1. Start with all edges x→y from rules P→y for which P\C={x},
   ignoring conclusions in C. Reflexive paths are implicit.
2. Compute the strongly connected components of the current graph.
3. For every rule P→y with y∉C, if the nonempty set P\C lies in
   one current component K, add an edge r→y from a fixed representative
   r of K. Recompute components and repeat until no edge is added.
4. Output the vertex sets of the sink components: components with no
   edge to a different component. For each such K, output C∪K.

Closedness of C guarantees that no rule with P⊆C has a conclusion
outside C. The procedure also works at C=Ω, returning no covers.

## 2. Soundness of every inserted edge

The initial edges are valid relative implications by their defining rule.
Inductively assume every current edge x→y satisfies y∈e(C∪{x}).
The same holds for every directed path, using monotonicity and idempotence
of e. If P\C lies in one component K, its members are all reachable
from r∈K. Thus every member of P lies in e(C∪{r}); applying P→y
proves y∈e(C∪{r}). The newly inserted edge is valid.

Consequently every closed support D containing C is closed under all
edges at every stage: if x∈D\C and x→y, then y∈D\C. In particular
D\C is a union of components and contains every outgoing neighbour of
any of its components.

## 3. Sink components are exactly cover additions

Let K be a sink component at termination. For a rule P→y with
P⊆C∪K, either P⊆C and hence y∈C, or P\C is nonempty and lies
in K. In the latter case step 3 has supplied an edge from K to y unless
y∈C. Since K is a sink, y∈K. Therefore C∪K satisfies every basis
rule and is extension- and summand-closed.

For any x∈K, strong connectivity and edge soundness give

    K⊆e(C∪{x})⊆C∪K,

so equality holds after adjoining C. Every closed support strictly above C
inside C∪K contains some x∈K and therefore contains all of K. Thus
C⋖C∪K.

Conversely let C⋖D. By section 2, D\C is a nonempty successor-closed
union of final components. Its finite condensation graph contains a sink
component K, which is also a sink in the full graph because no edge leaves
D\C. The first half of the proof gives the closed support C∪K between
C and D. The cover condition forces D=C∪K. This proves completeness.

The final cover blocks are independent of representative choices or rule
order, since they are intrinsically the cover differences. Interior graph
edges are not asserted to be canonical.

## 4. Termination, certificates, and scope of efficiency

With m=|Ω\C|, at most m(m−1) nonreflexive edges can be added. Every
nonterminal sweep adds an edge, so termination and a polynomial bound follow.
For r single-conclusion binary rules, a straightforward implementation with
a linear-time SCC routine uses O((m²+1)(r+m²)) elementary operations,
once the basis is given. This is a coarse upper bound, not an improvement
claim over the method of computing m separate closures. The validation
program uses cubic reachability for its small graphs instead of an optimized
SCC routine.

An inserted edge can retain the rule and component that justified it.
Together with reachability, the final sink check is a certificate of each
mutation C↦C∪K. The construction of the input basis, which can require
bounded module-multiplicity enumeration in the AR method, is not covered
by this polynomial bound.

## 5. Why completion is the appropriate target

The raw one-new-object graph ignores a rule with two distinct new premises
until both have been made mutually reachable. The completion step is exactly
what turns that simultaneous activation into a relative one-object implication.
For a general implication system it is necessary: on {a,b,c}, the rules

    a→b, b→a, {a,b}→c, c→a

give the raw sink {a,b}, but the sole nonzero closed set is {a,b,c}.
Completion adds the missing edge and recovers the cover.

This is an abstract test fixture, not a claimed module-category example.
The preserved module tables also supply finite checks, documented in the
[implementation report](../../../results/extension-closed-subcategories/cover-mutation-scc.md).
Their field-dependent raw-graph behaviour is recorded there without being
developed or used to claim an algebraically closed-field counterexample.
The theorem in sections 1–3 is what establishes the main-case algorithm.

## Canonical implications

Add the complete mutation procedure as claim 28. Retire unary-cover-mutation
as superseded by this completed-graph construction; the raw-graph sufficiency
question over algebraically closed fields is not separately resolved.
The output is a support addition, not yet an update of the upper intrinsic
simple family. Open mutation-simple-update to determine that remaining step.
