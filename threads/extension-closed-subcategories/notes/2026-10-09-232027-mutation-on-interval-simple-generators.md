# Mutation directly on interval simple generators

Date: 2026-10-09T23:20:27+09:00
Agent: Codex /root
Status: proved/agent. Not independently audited or owner-checked.
Question: simple-input-mutation

## Scope and reason for the question

Let A=k(1→2→⋯→n)/I, with k algebraically closed as the main case.
The proof works over any field; no field variation is developed. We use
representations along the displayed arrows and write [i,j) for a valid
interval. Let p_i be the right endpoint of its indecomposable projective,
so validity is j≤p_i. Subcategories are additive and summand-closed.

The question asks for mutation from the old intrinsic simples without
first constructing all indecomposables of the lower category. A positive
answer would make the existing simple-family parametrization operational;
a negative answer would identify information carried only by nonsimples.
The following generator algorithm answers this in the linear Nakayama scope.
Its cover test still queries ambient intervals; it is not a constant-size
exchange rule or a solution for arbitrary representation-finite algebras.

The inputs are the valid intervals, their endpoint bounds, and a finite
family F of interval generators. In particular F may consist of the old
simple family B and one proposed added interval x. All the mathematics
uses the [input recognition theorem](2026-10-06-233708-intrinsic-cone-recognition-for-linear-nakayama.md),
including its interval extension formula and propagation from input pairs.

## 1. Repair crossing generators and remove redundant edges

Regard each [i,j) in F as an edge i→j on {1,…,n+1}. Write i R_F j
when a directed path exists. The following procedure maintains only edges:

1. Remove every edge having an alternative directed path. This is the
   transitive reduction of an increasing directed graph and preserves R_F.
2. For crossing current edges i→j and k→l with i<k<j<l≤p_i,
   add i→l if it is not reachable, and k→j if it is not reachable.
3. Reduce again and repeat until no addition is required.

The two new intervals are the union and intersection of a crossing pair.
They are valid: the union is tested, and the intersection is its subinterval.
An adjacent pair needs no repair; its concatenation is already a path.

**Theorem.** The final edge family is exactly simp(e(F)), where e includes
extension and summand closure. The result is independent of repair order.
Every nonempty repair round strictly enlarges the set of reachable valid
intervals, so there are at most n(n+1)/2 such rounds. In particular this
computes simp(e(C∪{x})) from B=simp(C) and x, without enumerating ind C.

**Proof.** For a valid interval, reachability is equivalent to a partition
into current edges. Successively concatenating that partition gives actual
extensions, since every intermediate interval is a subinterval of the valid
target. Thus transitive reduction preserves the generated subcategory.
Each added edge is a summand of the actual nonsplit crossing middle
[i,l)⊕[k,j), so repair also preserves the generated subcategory.

Reduction preserves reachability, while every repair inserts at least one
previously unreachable valid interval. This proves termination and the bound.
At a fixed point, every crossing pair of current generators has both its
middles reachable. Section 4 of the input recognition proof propagates this
condition to all pairs of reachable valid intervals. Adjacent pairs already
concatenate. Hence the additive category of reachable valid intervals is
extension-closed, by binary detection.

All original generators remain reachable, and every reachable valid interval
is built by actual concatenations of current generators. The fixed-point
category is therefore precisely e(F). Its intrinsic simples are its intervals
with no proper partition into reachable intervals, equivalently the edges
of the transitive reduction. This identifies the output and proves order
independence. We do not assume that an intermediate reduced family is already
the simple family of an extension-closed category. ∎

## 2. Exact cover recognition using generator queries

For an input simple family B and a valid interval x not reachable from B,
let T be the output on B∪{x}. For each valid interval y=[a,b) satisfying

    a R_T b,       not a R_B b,                             (1)

run the same generator procedure on B∪{y}, obtaining T_y. Then

    e(B)⋖e(B∪{x})
      iff every edge of T is reachable from T_y for every y in (1).  (2)

Indeed (1) recognizes precisely the new indecomposables, using only graph
queries. Each e(B∪{y}) lies between the two categories. The cover theorem
says that all these intermediate categories equal the upper one exactly
when it is a cover. Testing reachability of the generators T suffices for
that equality. Thus (2) is executable from the simple generators and
ambient interval list; neither full lower support nor full upper support
is needed as stored input or an intermediate list.

This is a direct implementation of the established cover characterization,
not a new characterization for arbitrary closure systems. It may run many
generator completions. In particular it does not claim that inspecting just
x and one crossing pair certifies a cover.

## 3. One input can produce several new upper simples

Already for the path algebra of 1→2→3→4, take

    B={ [1,3), [2,3), [1,5), [2,5) },       x=[2,4).

Every interval contains vertex 2 and no right endpoint is a left endpoint.
Thus the endpoint graph has no composable edges. The only required crossing
completion of B is already present, so C=add B is extension-closed and
simp(C)=B. Repair after adjoining x adds y=[1,4), and nothing else:

    T=B∪{x,y}.

Conversely y crossing [2,5) forces x. Either new interval therefore generates
the same upper category D, proving C⋖D. No interval in D has a proper
partition into D-intervals, so all six are intrinsic simples. There are two
added upper simples, although x is the unique shortest added interval.
This raises the next question: is the number of new upper simples bounded,
even in hereditary linear type A? The example makes a one-new-simple
interpretation of generator mutation untenable.

## Implementation evidence

The [finite report](../../../results/extension-closed-subcategories/interval-generator-mutation.md)
checks the algorithm on every input family in all 22 quotient interval
systems with one through four vertices, including non-admissible quotients
that delete arrows. This is exact implication-table postprocessing using
the proved formula, not a new module backend or a field extrapolation.

## Canonical implications

Add the generator mutation theorem and its cover-query boundary as claim 29.
Retire simple-input-mutation as answered in its requested linear Nakayama
test scope, retaining the explicit limitation beyond intervals. Open
new-simple-size, prompted by the two-new-simple cover above. The older
binary-ar-simplicity and split-anti-exchange questions remain live.
