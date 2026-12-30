# Cartan support restrictions and a nonmonomial syzygy return

Date: 2026-09-06T17:12:25+09:00
Agent: codex
Status: proved/agent for the support criterion, its consequences, and the
all-field example; verified-computationally for the stated Q and F_2 checks.
The universal tau-Happel and tau-Han questions remain open.

## Conventions and source

Let A=kQ/I be a finite-dimensional split basic algebra, with I admissible.
Use right modules and left-to-right path multiplication. Put

    P_i=e_i A,   S_i=P_i/rad P_i,
    C_ij=dim_k e_i A e_j,   R_ij=C_ij-delta_ij.

Thus C contains the dimension vectors of the right projectives as rows,
and R contains the composition multiplicities of their radicals. This is
an explicit choice of orientation, independent of whether a reference
prints the transpose as its Cartan matrix.

Write E_inf for the set of pairs (i,j) for which Ext_A^n(S_i,S_j) is nonzero
for infinitely many n. Since A is split basic,

    D Tor_n^A(S_i^r,S_j^l) = Ext_A^n(S_i,S_j).

The source criterion says that infinite tau-Hochschild cohomology is
equivalent to the existence of (i,j) in E_inf with C_ij>0. For homology
the corresponding requirement is C_ji>0. In particular, every diagonal
pair in E_inf witnesses both.

The source is Claude Cibils, Marcelo Lanzilotta, Eduardo N. Marcos, and
Andrea Solotar, *Happel's question, Han's conjecture and tau-Hochschild
(co)homology*, arXiv:2509.05135v2. Exact local source:
references/items/arxiv/2509.05135v2/source/CLMS_tau_Happel_Han_052026.tex,
lines 993--1023 (Tor/Peirce criteria), 408--442 (cokernel description),
and 701--739 (terms of the minimal bimodule resolution).
Only eventual vanishing is used from the source's threshold theorem.

## Two restrictions on persistent Ext pairs

For every (i,j) in E_inf there exist vertices h,l with

    R_ih>0 and (h,j) in E_inf,                         (1)
    R_lj>0 and (i,l) in E_inf.                         (2)

For (1), the sequence 0 -> rad P_i -> P_i -> S_i -> 0 gives dimension
shifting in all positive degrees. If Ext_A^n(S_h,S_j) eventually vanished
for every composition factor S_h of rad P_i, the long exact sequences of
a composition series would imply eventual vanishing for rad P_i, and
then for S_i. There are finitely many factors, so their vanishing bounds
have a common finite maximum. This contradicts (i,j) in E_inf.

For (2), let I_j=D(Ae_j) be the injective envelope of the right simple S_j.
Its composition multiplicity at S_l is C_lj. Apply the same argument in
the second variable to 0 -> S_j -> I_j -> I_j/S_j -> 0. The composition
multiplicities of I_j/S_j are R_lj.

These arguments concern infinitely many degrees, with no assumption
that nonzero groups occur in consecutive degrees. The two witnesses h,l
need not coincide.

## A finite sufficient test for both questions

For cohomology start with Z_0={(i,j): C_ij=0}. For homology instead start
with Z_0={(i,j): C_ji=0}. In either case define

    Z_(t+1) = {(i,j) in Z_t:
                 some h has R_ih>0 and (h,j) in Z_t,
                 some l has R_lj>0 and (i,l) in Z_t}.

Let Z_* be the stable set. This decreasing sequence stabilizes after at
most |Q_0|^2 strict deletions. If the appropriate tau-Hochschild groups
eventually vanish, the source criterion gives E_inf subset Z_0, and
(1)--(2) inductively give E_inf subset Z_t for every t. Therefore

    Z_* empty  =>  eventual tau-Hochschild vanishing implies gldim A finite.

Indeed, E_inf empty means that every pair of simples has eventually
vanishing Ext. Finiteness of the number of pairs supplies one bound for
all of them, and minimal simple resolutions then give finite global
dimension. The proof applies separately to either initialization.

The test is sufficient only. A nonempty stable set need not consist of
actual persistent Ext pairs and does not certify infinite global dimension.
The example below has a nonempty stable set for both tests while its
tau-Hochschild groups are nonzero in arbitrarily high degrees.

## Consequences in small rank

If C has exactly one zero entry C_ab, with a!=b, then the cohomology test
starts at {(a,b)} and the homology test at {(b,a)}. Either stable set is
nonempty exactly when C_aa>1 and C_bb>1. Consequently both questions have
positive answers whenever C has just one zero entry and at least one of
its two endpoint diagonal entries equals one.

More generally, suppose Q is strongly connected and has three vertices.
Every vertex has an incoming and an outgoing arrow from another vertex.
Admissibility and C_ii>=1 therefore imply that every row and every column
of C has at most one zero entry. If a pair (i,j) survives the cohomology
test, its column contains no other zero entry, so (1) forces R_ii>0.
Its row contains no other zero entry, so (2) forces R_jj>0. The homology
test has the same conclusion with the roles of rows and columns switched.

Thus a three-vertex strongly connected counterexample to either question
must have a zero Peirce component between two vertices with nontrivial
diagonal corners. In particular both questions hold if at most one vertex
has e_i A e_i different from k. Equivalently, at least two of the three
diagonal Cartan entries being one is sufficient. The case where all three
equal one permits arbitrary parallel arrows and admissible relations.

Combining this with the strongly connected reduction proves both questions
whenever each component has at most two vertices, or has three vertices
with at most one nontrivial diagonal corner. This is a proper algebra
class, not a resolution of the universal problem.

## A 24-dimensional algebra surviving both tests

Take the quiver

    a --x--> c --w--> b,
    a <--y-- c <--z-- b,

and impose xw=0, yxyx=wzwz, and all paths of length five equal to zero.
This presentation makes sense over every field. The following are bases
of its right projectives:

    P_a: e_a, x, xy, xyx, xyxy;
    P_b: e_b, z, zy, zw, zyx, zwz, zyxy, zwzy, zwzw;
    P_c: e_c, y, w, yx, wz, yxy, wzy, wzw, yxyx, wzyx.

To verify the bases, first discard paths containing xw and paths of length
at least five. Among the remaining paths the only identification in degrees
at most four is yxyx=wzwz; its endpoints are both c. Thus the displayed
representatives are independent and span, in every characteristic. In
particular dim A=24 and

             a  b  c
    C = a [  3  0  2 ]
        b [  3  3  3 ]
        c [  3  2  5 ].

The stable sets of the cohomology and homology tests are respectively
{(a,b)} and {(b,a)}. The quiver is strongly connected, has three vertices,
and has no loops. Its presentation has a genuine binomial relation.

Nevertheless the start of the minimal right resolution of S_a is

    P_b --f_w--> P_c --f_x--> P_a --> S_a --> 0,

where f_x(p)=xp and f_w(p)=wp. The image of f_x is rad P_a, with basis
x,xy,xyx,xyxy. Its kernel has basis

    w, wz, wzy, wzw, yxyx, wzyx.

This is exactly the image of f_w: the first four basis elements arise
from e_b,z,zy,zw, while zyx maps to wzyx and zwz maps to wzwz=yxyx.
All three displayed surjections onto the successive syzygies are projective
covers, since their kernels lie in the radicals of their domains. Finally

    ker f_w = span{zyxy, zwzy, zwzw} = 2 S_a direct-sum S_b.

These length-four paths are killed by the radical. Their endpoints are
a,a,b, respectively. We have proved, over every field,

    Omega^3(S_a) = 2 S_a direct-sum S_b.                 (3)

Additivity of minimal syzygies implies that Omega^(3m)(S_a) contains
2^m copies of S_a as direct summands for every m>=1. A minimal resolution
has zero differentials after applying Hom(-,S_a). Equivalently, every map
from the preceding projective to S_a vanishes on its radical, which contains
the syzygy. Hence

    dim_k Ext_A^(3m)(S_a,S_a) >= 2^m.

In particular gldim A is infinite and both tau-Hochschild groups are
nonzero in arbitrarily high degrees, by their diagonal witnesses.

There is also a degreewise cohomology bound. For the minimal bimodule
resolution P_* -> A, projection A -> A/rad A gives a surjection
Hom_(A-A)(P_n,A) -> Hom_(A-A)(P_n,A/rad A). Minimality puts every
coboundary in its kernel: a bimodule map to A sends
rad_(A^e)(P_(n-1)) into rad A. The cokernel description from the source
therefore gives

    dim HH_tau^n(A) >= sum_i dim Ext_A^n(S_i,S_i),   n>=1.

Here the minimal-bimodule term formula identifies the dimension on the
right with dim Hom_(A-A)(P_n,A/rad A). Thus this example satisfies
dim HH_tau^(3m)(A)>=2^m. We make no claim that homology is nonzero in
these exact same degrees solely from its eventual-vanishing criterion.

## Finite verification and its scope

The QPA Rust port, package qpa-rust 0.1.0 via Python, verified the dimension,
Cartan matrix, and first three syzygies of S_a over Q and F_2. In both fields
the syzygy dimension vectors in degrees 0,1,2,3 were

    (1,0,0), (2,0,2), (1,2,3), (2,1,0),

and their top dimension vectors were

    (1,0,0), (0,0,1), (0,1,0), (2,1,0).

The third syzygy has zero arrow actions and a single radical layer.
The exact invocation, module matrices, and finite scope are recorded in
[the computation manifest](../../../results/tau-hochschild/cartan-support-boundary.md).
These two finite checks support the basis calculation; equation (3) and
its all-field infinite consequence follow from the proof, not extrapolation.

## Remaining obstruction

The Cartan conditions use only composition factors. Surviving pairs may
persist indefinitely under both elimination conditions without being actual
Ext-infinite pairs. The 24-dimensional example exhibits precisely this
limitation, although its actual resolution supplies a diagonal witness.
For a general strongly connected algebra outside the positive class above,
no argument yet turns these support conditions into a required Peirce-nonzero
infinite Ext pair, or proves a recurrence such as (3).

The existing tau-Hochschild ledger already records why associated-monomial
support and arbitrary nonconvex-corner lifting cannot fill this gap. Those
obstructions remain in force. No publication novelty is asserted here and
no excluded-author result is used in these proofs. The separate explicitly
parked calculation on the Han counterexample was not resumed.

## Canonical implications

- Add the finite Cartan criterion and its small-rank consequence as
  tau-hochschild Claim 10. The example records the criterion's limitation;
  it is not a separate claim-catalog milestone.
- Consolidate the September 6 component proof with the already existing
  tau-hochschild Claim 7, adding the homology half, dimension bound, and
  small-component consequence. Remove the duplicate homological-implications
  entry and use the owning thread's claim in present-facing cross-references.
- The four-source union's twelfth target remains unresolved. The total stays
  eleven resolutions. The support test and explicit recurrence are new
  proved/agent progress within that target, not a twelfth resolution.
