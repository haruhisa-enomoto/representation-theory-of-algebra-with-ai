# Nakayama delooping and entry into periodic syzygies

Date: 2026-09-10T10:00:27+09:00
Agent: /root
Status: proved/agent; authoring-agent audit, not owner-checked

## Result and campaign scope

Let B be a nonzero split finite-dimensional Nakayama algebra over a field k.
For every positive integer q,

    q-dell B = q-ddell B = dell B = Findim B^op.

Here modules used to define delooping are finite right modules, whereas
Findim B^op concerns arbitrary left B-modules of finite projective
dimension. Ringel's theorem supplies the ordinary equality with Findim.
The argument below proves the uniform assertion in q by identifying the
ordinary algebra delooping level with a stopping time of simple syzygies.

Consequently Guo's tensor-product equality holds when the second factor
B is split Nakayama: if A is a nonzero split finite-dimensional algebra and

    q-dell A = Findim A^op = m < infinity for every q >= 1,

then, with n=Findim B^op,

    ddell(A tensor_k B) = Findim((A tensor_k B)^op) = m+n.

This is partial progress on existing union allocation 33. Its target
allows any split B satisfying ddell B=Findim B^op, not just Nakayama B.
The owner requested a new full-resolution goal after the serial-gap
resolution. That goal remains active; this subclass theorem adds neither
an allocation nor a resolution. All parallel classical-pool exclusions
remain in force.

## Definitions

Write Z_t(B) for the modules which are direct summands of an object
Omega^t X direct-sum P, with X finite and P projective. Thus Z_0 is the
whole finite module category, and all Z_t contain projectives. The
definition is

    q-dell M = inf {d >= 0 : Omega^d M belongs to Z_(d+q)}.

A periodic module U satisfies Omega^e U isomorphic to U for some e>0.
It belongs to every Z_t. For a simple S, let p(S) be the first degree
at which its minimal syzygy is projective or periodic. The zero module
counts as projective. There are finitely many indecomposable modules
over a Nakayama algebra, and syzygies of indecomposables are zero or
indecomposable. Hence p(S) is finite.

We prove the stronger identity

    dell B = max {p(S) : S simple}.                         (1)

It is an identity of maxima; it does not assert dell S=p(S) separately
for every simple S.

## Intervals for a cyclic Nakayama algebra

First suppose B is basic, connected and cyclic. Number the vertices
modulo N in the direction of the arrows. Let c_i>=2 be the length of the
indecomposable right projective at i, extended periodically to integers.
Set

    f(i)=i+c_i,        f(i+N)=f(i)+N.

The admissibility condition c_(i+1)>=c_i-1 says exactly that f is
nondecreasing. In particular f(i)>=i+2. An indecomposable module is
the interval [a,b), with top a modulo N and composition length b-a,
where a<b<=f(a). Two simultaneous translates of the endpoints by N
give the same module. It is projective exactly when b=f(a). For a
nonprojective interval,

    Omega[a,b) = [b,f(a)).                                (2)

These facts follow directly by taking the kernel of its projective
cover. Over a split cyclic Nakayama algebra the interval list is complete
over every field. An admissible ideal on an oriented cycle can be
replaced by the minimal zero path at each vertex: a relation with that
initial path is the path multiplied by a unit of the form 1 plus a
nilpotent combination of longer cycles. Thus the usual Kupisch
presentation covers this split scope.

Let I_r=f^r(Z). These are N-periodic subsets of Z, with I_0=Z and
I_(r+1) contained in I_r.

**Syzygy criterion.** For a nonprojective interval U=[a,b),

    U in Z_(2r)     iff a,b in I_r,
    U in Z_(2r+1)   iff a in I_r and b in I_(r+1).          (3)

The even formula includes r=0. Projectives belong to every Z_t and
are kept separate from these tests.

To prove the criterion, observe first that U occurs as the syzygy of
[x,a) precisely when f(x)=b. Every such x is less than a: otherwise
monotonicity would give f(x)>=f(a)>b. Also a<f(x), so [x,a) is a
valid nonprojective interval. Since syzygies of indecomposables remain
indecomposable or become zero, direct sums and stable projective
summands introduce no other nonprojective possibilities. It follows
inductively that

    U in Z_(t+1) iff some x in f^(-1)(b) has [x,a) in Z_t.

Starting with Z_0 gives exactly (3), alternately replacing an endpoint
image set by its image under f. This also proves existence of every
interval witness in the criterion, not just a necessary endpoint test.

## Periodic endpoint sets

Suppose K is an N-periodic set on which f is strictly increasing and
f(K)=K. Let H_K be the finite set, modulo simultaneous translation by
N, of nonprojective intervals [a,b) with both endpoints in K.

Formula (2) preserves H_K: a<b<f(a), and strict increase on K gives
f(a)<f(b), so its syzygy is again nonzero and nonprojective. It is
injective on this finite set, because b and f(a) determine a uniquely
in K. Hence it permutes H_K. Every interval in H_K is therefore
periodic.

## An algebra-wide delooping bound forces periodic entry

Suppose dell B<=d. A bound at any earlier stage propagates by applying
syzygies, so Omega^d S belongs to Z_(d+1) for every simple S. We show
that each such syzygy is projective or periodic.

For S_i=[i,i+1), the formal endpoint expressions are

    Omega^(2r) S_i     = [f^r(i), f^r(i+1)),
    Omega^(2r+1) S_i   = [f^r(i+1), f^(r+1)(i)).           (4)

They agree with actual syzygies as long as these are nonzero and
nonprojective. If a projective is reached earlier, continuing the
formal rule alternates a zero interval and a projective interval.
In particular, a nonprojective nonzero formal interval in (4) is
always an actual syzygy. Monotonicity gives all the displayed interval
inequalities. This convention prevents a terminated resolution from
creating a spurious nonprojective witness.

### Even bound

Let d=2r. We claim I_r=I_(r+1). If b belonged to I_r minus I_(r+1),
choose the first integer j in its f^r-preimage. Such a first integer
exists because f^r(i+N)=f^r(i)+N. Then

    a=f^r(j-1) < b=f^r(j) <= f^(r+1)(j-1)=f(a).

The last inequality follows from j<=f(j-1). Equality b=f(a) would put
b in I_(r+1), so [a,b) is nonprojective. By (4) it is Omega^(2r) S_(j-1).
But (3) says membership in Z_(2r+1) requires b in I_(r+1), a
contradiction. This proves the claim, including r=0.

The map f on I_r is a permutation modulo N, since its image is I_r.
It is strictly increasing on the lifted set: equality at two distinct
points would contradict injectivity modulo N (or the degree-one
periodicity when their distance is at least N). Thus every nonprojective
Omega^(2r) S has both endpoints in the set K=I_r from the previous
section and is periodic.

### Odd bound

Let d=2r+1, J=I_r and K=I_(r+1)=f(J), so K is contained in J.
For each a' in J let a be its immediate predecessor in J. Define

    D = {a' in J : f(a') > f(a)}.

We claim D is contained in K. Suppose instead that a' lies in D
but not in K. Choose the first j with f^r(j)=a'. Then
f^r(j-1)=a, and

    a' <= f(a) < f(a').

The first inequality again follows by applying f^r to j<=f(j-1).
It is strict because f(a) lies in K whereas a' does not. Consequently
[a',f(a)) is nonprojective and, by (4), is Omega^(2r+1) S_(j-1).
Criterion (3) requires its top a' to belong to K in order to be in
Z_(2r+2), contradicting dell B<=d. Hence D is contained in K.

There are equally many elements of D and K modulo N. Indeed, on the
ordered periodic set J the map f is constant on finite consecutive
fibres; the first point of each fibre is exactly an element of D,
and f maps these first points bijectively to its image K. This
description respects translation by N. Since D is contained in K,
the two periodic sets are equal.

It follows that f is strictly increasing on K. If u<v lie in K=D,
the predecessor a of v in J satisfies a>=u, and

    f(v)>f(a)>=f(u).

Moreover f(K) is contained in K, since K=f(J) and f(J) is contained
in J. Strict increase and degree-one periodicity imply injectivity
modulo N; finiteness then gives f(K)=K. Finally (3) already puts
both endpoints of every nonprojective Omega^(2r+1) S in K.
The periodic-endpoint argument proves that all these syzygies are
periodic.

We have proved max p(S)<=dell B. The reverse inequality follows from
the fact that projectives and periodic modules lie in every Z_t.
This proves (1) in the cyclic case.

## Other components and all positive degrees

For a connected linear Nakayama algebra, the quiver is acyclic and
global dimension is finite. All simple syzygies eventually become
projective, and max p(S)=gldim B. Ringel's ordinary equality
dell B=Findim B^op gives the same value. Semisimple components have
value zero. Finite products take maxima, and exact Morita equivalences
preserve the syzygy and stable-summand conditions. Thus (1) holds for
every split finite-dimensional Nakayama algebra.

Put d=dell B. At degree d, every simple has reached a projective or
periodic syzygy; reaching such a syzygy earlier preserves this property
at later degrees. Therefore q-dell B<=d for every q>=1. Conversely
q-dell B>=dell B, since Z_(d+q) is contained in Z_(d+1). This proves
q-dell B=dell B. The inequalities

    Findim B^op <= q-ddell B <= q-dell B

and Ringel's ordinary equality then give the asserted derived equality.

The exact Ringel input is *The finitistic dimension of a Nakayama
algebra*, arXiv:2008.10044v4, `source/arxiv-source.tex`: the big/little
and delooping equalities in Section 2.5, source lines 431–443, and the
Nakayama hypotheses establishing their applicability in Section 3.7,
lines 707–734. His modules are left modules; applying the statements
to the opposite algebra gives the convention used here. The interval
argument above is independent of that result; the result is used to
identify the numerical value with Findim and to include linear components.

## Tensor consequence and the remaining gap

The all-degree hypothesis on B now matches the two-factor theorem in
[Claim 71's proof](2026-09-07-084414-infinitely-deloopable-tensor-factors.md).
For simples S over A and T over B it gives

    ddell_(A tensor B)(S tensor T) <= m+n.

The split hypothesis identifies all simple modules of the tensor product
after basic Morita reduction. The opposite finitistic-dimension lower
bound and the comparison with ddell are the same as in that proof.
Equivalently one may use its already established conditional algebra
additivity corollary. Hence both tensor invariants equal m+n.

The exact source target remains Guo, *Symmetry of Derived Delooping
Level*, arXiv:2406.00253v2, `Submission_v3.tex`, final Question (2),
lines 590–596. The previous tensor corollaries are at lines 561–582.
The current proof closes the entire Nakayama second-factor case, not
the unrestricted question. For an arbitrary B, its given derived
certificate need not yield ordinary all-degree bounds. Tensor bounds
for its individual terms also do not by themselves produce compatible
maps for a single derived certificate of the required length. No such
compatibility assertion is made here.

## Computation and literature audit

The [QPA check](../../../results/homological-implications/nakayama-delooping-entry.md)
verifies (1) for all 1,542 cyclic Nakayama presentations with 5, 6 or 7
vertices and projective lengths between 2 and 8, modulo cyclic rotation,
over F_5. QPA constructs every indecomposable and computes its syzygy;
finite graph traversal then computes both sides of (1). The proof
does not depend on this finite scope. Earlier exploratory tests of 60
smaller presentations motivated the argument and are not part of that
durable verification run.

The local catalog was checked for Ringel, Sen and the Guo papers. Sen's
*Delooping level of Nakayama algebras*, arXiv:2009.08888v1, source lines
467–507, discusses periodic simple syzygies in the small-dimensional
cases used in his proof. Those observations are consistent with the
argument here; no novelty claim is made for its ingredients or for
the all-degree consequence.

The renewed forward-citation check for Guo's tensor source completed
OpenAlex and returned his serial-algebra paper, already read. Semantic
Scholar returned HTTP 429, so overall discovery coverage is incomplete.
The preserved report is
`data/homological-implications/nakayama-delooping-entry/guo-citations.json`.
Focused public searches for Nakayama delooping, positive-degree
delooping and periodicity found no matching settlement of the full
tensor target. This is a dated search outcome, not a novelty certificate.

The authoring-agent audit checked the projective exceptions in (3),
the termination convention in (4), both parity arguments, the periodic
fibre count in the odd case, the passage from maxima to all positive
degrees, module side, and the unrestricted-module meaning of Findim.

## Canonical implications

The uniform positive-degree equality and the periodic-entry identity
are reusable proved/agent claims. Guo's tensor question gains the
Nakayama second-factor case at every finite level. Allocation 33 and
the fresh union goal remain unresolved in general; resolution totals
remain 43 allocations and 32 resolutions.
