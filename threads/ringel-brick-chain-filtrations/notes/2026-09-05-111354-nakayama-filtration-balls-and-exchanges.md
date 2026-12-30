# Filtration balls and elementary exchanges for indecomposable Nakayama modules

Date: 2026-09-05T11:13:54+09:00
Agent: Codex (GPT-6)

Status: proved/agent over algebraically closed fields. QPA checks have the
separate finite scope recorded below. No claim of literature novelty is made.

## Scope and main result

Let A be a basic connected cyclic Nakayama algebra over an algebraically
closed field k, with n>=2 simple modules, and let M be an indecomposable
right module of composition length m. Paths act in traversal order. All
statements concern lengths for which the specified modules exist; no
uniform Kupisch series is assumed. Morita equivalence transports the
results to nonbasic Nakayama algebras.

Let U_i be the unique submodule of length i. The compatibility complex
K(M) has the solid U_i, 0<i<m, as vertices, and the compatible flags as
faces. The cross-Hom criterion and the fact that every maximal face is
a brick chain filtration are claim 41.

**Theorem.** For m>=2, K(M) is a shellable triangulated ball, except when
n=2 and m>=3 is odd, when it is two isolated vertices. In particular it
is pure. All brick chain filtrations maximal under insertion of terms
have the same length. Their graph of single-cut exchanges is a path
or a Cartesian product of two paths, explicitly described below.

Here maximal refers to refinement, not minimum filtration length. The
two notions differ substantially even when M is homogeneous.

If M is simple, K(M) consists only of the empty face. For a linear
Nakayama algebra, every indecomposable is multiplicity-free and K(M)
is the simplex on its m-1 proper nonzero submodules. For a local
Nakayama algebra (n=1), every module has only one simple factor type
and the compatibility complex is empty.

## 1. The complete cross-Hom calculation

Number the composition-factor occurrences from the bottom of M by
1,...,m. Their simple labels are periodic with period n, with no
repetition within one period. For 1<=i<=j<m,

    dim_k Hom(U_i,M/U_j)
      = #{t : 1<=t<=min(i,m-j), t congruent to i-j mod n}.              (1)

Indeed a homomorphism is determined by the image of a top generator
of U_i. In the uniserial target M/U_j, a basis vector in the same
vertex component gives a possible image exactly when the submodule
it generates has length t<=i. That submodule has top at bottom
occurrence j+t of M. Its top agrees with the top at occurrence i
exactly when t is congruent to i-j modulo n. These eligible vectors
are independent and span the annihilator of the relations of the
source in the relevant target component. This proves (1).

Equivalently, the source is a quotient of its uniserial projective
cover by its i-th radical power. An image vector is allowed exactly
when the corresponding path of length i kills it; the longer defining
relations of A impose no additional condition on a valid target module.
Thus (1) also covers nonconstant Kupisch series.

In particular,

    U_i is solid iff min(i,m-i)<n.                    (2)

For i<j, the corresponding vertices are adjacent exactly when the
least positive residue of i-j modulo n is greater than min(i,m-j).
Consequently every proper solid cut lies either within n-1 factors
of the bottom or within n-1 factors of the top.

## 2. One elementary complex

For d>=1 let D_d have vertices L_1,...,L_d,R_1,...,R_d. Each of the
two sets is a simplex, and L_i is adjacent to R_j exactly when i+j<=d.
Take the clique complex of this graph. Set D_0={empty face}, the unit
for simplicial join. The maximal faces of D_d are precisely

    F_a={L_1,...,L_a,R_1,...,R_(d-a)},  0<=a<=d.      (3)

To see this, a face with largest left and right indices a,b has
a+b<=d. Fill in the smaller indices, and increase a or b until
a+b=d. Empty left or right sets are interpreted as having maximum zero.

For d>=2 the facets F_0,...,F_d form a stacked (d-1)-ball. At each step
the next simplex introduces the new vertex L_a and meets the preceding
union in the single boundary facet with vertices
L_1,...,L_(a-1),R_1,...,R_(d-a). It gives a shelling and a ball by
successive gluing of simplices along boundary facets. The case d=1
is the zero-sphere, two isolated vertices; d=0 is the combinatorial
(-1)-sphere convention.

Two facets of D_d differ by a single vertex exactly when their indices
differ by one. Their exchange graph is therefore the path P_(d+1),
where P_t denotes the path on t vertices.

## 3. Exact join decompositions of K(M)

Write Delta^a for the simplex of dimension a, with Delta^(-1) the join
unit. The following are simplicial isomorphisms, not just homotopy
equivalences.

**Short modules.** If m<=n, formula (1) vanishes for every i<=j, so

    K(M) = Delta^(m-2).                              (4)

**The first repeated period.** If n<m<2n, put r=m-n. All proper cuts
are solid. The cuts r+1,...,n-1 are universal vertices, and

    K(M) = Delta^(n-r-2) * D_r.                      (5)

For the D_r factor use L_i=U_i and R_j=U_(m-j), for 1<=i,j<=r.
Formula (1) gives exactly the nonedges between these endpoint groups:
L_i,R_j fail to be adjacent if and only if i+j>r. There are no
other nonedges. This proves (5), including r=n-1, where the simplex
factor is absent.

**Long modules.** Suppose m>=2n and write r for its residue modulo n.
The solid vertices form two disjoint groups

    L_i=U_i, R_j=U_(m-j), 1<=i,j<=n-1.

Each group is a simplex. Equation (1) says that a cross-edge is present
exactly when

    i+j<=r, or [max(i,j)>r and i+j<=n+r].             (6)

If r=n-1 this gives

    K(M)=D_(n-1).                                    (7)

If r<=n-2, both L_(r+1) and R_(r+1) are universal. The indices below
r+1 form D_r. On the indices above r+1, shifting both indices down
by r+1 gives D_(n-r-2). Every low vertex is adjacent to every high
vertex. Hence

    K(M)=Delta^1 * D_r * D_(n-r-2).                  (8)

For clarity, (6) follows by writing the least positive residue of i+j-r.
If i+j<=r it is greater than min(i,j). If r<i+j<=n+r it is greater
than min(i,j) exactly when max(i,j)>r. If i+j>n+r it is at most
min(i,j), so there is no edge.

Joins of the displayed simplices and stacked balls or zero-spheres
are shellable balls whenever there is a nonempty simplex factor.
The remaining case is D_(n-1), a ball for n>=3 and S^0 for n=2.
This proves the topological theorem, including all boundary cases.

## 4. Maximal refinement lengths and exchange graphs

Every facet is a brick chain filtration by claim 41. Since the above
complexes are pure, the common number of factors in a maximal refinement
and its exchange graph are as follows. An exchange replaces one proper
filtration term and leaves every other term unchanged.

| Range | Common maximal length | Exchange graph |
| --- | --- | --- |
| m<=n | m | P_1 |
| n<m<2n, r=m-n | n | P_(r+1) |
| m>=2n, r=n-1 | n | P_n |
| m>=2n, 0<=r<=n-2 | n+1 | P_(r+1) square P_(n-r-1) |

Here square denotes Cartesian product of graphs. In the last case
there are (r+1)(n-r-1) maximal filtrations. The graph formula follows
from (3): facets of a join are unions of factor facets, and a single
exchange changes exactly one of the D-factors. Thus every two maximal
filtrations are joined by an explicit sequence of elementary exchanges.

For n=2 and odd m, the exchange graph is P_2 even though the complex
is disconnected: the two zero-dimensional facets differ by their
single cut. The exchange graph is defined combinatorially, not as a
claim that these two vertices are adjacent inside K(M).

This gives a refinement-length invariance and exchange-connectivity
statement for each indecomposable Nakayama module. It does not imply
that all its brick chain filtrations have equal lengths. For instance,
when m=2n, M is homogeneous and has a one-factor filtration, while
every maximal refinement has n+1 factors.

## 5. The rank-one wide categories in this example

An indecomposable uniserial module Y of length l is homogeneous exactly
when

    l<=n or n divides l.                            (9)

The bricks are precisely the indecomposables of length at most n:
an endomorphism besides the scalar identity first appears when the
top label repeats, at length n+1. If Y has a filtration with repeated
copies of a brick B of length b, consecutive copies have the same top.
Periodicity forces n to divide b. Since b<=n, this means b=n.
Conversely any length divisible by n has the required repeated
length-n factors. This proves (9).

If B has length less than n, E(B)=add(B) is semisimple. Indeed every
indecomposable summand of an object of E(B) remains in E(B), since
E(B) is wide; the preceding argument allows only B itself as such
an indecomposable. Thus E(B) is equivalent to finite-dimensional
k-vector spaces.

If B has length n and top S, let c_S be the length of the projective
cover of S and put q_B=floor(c_S/n). Then

    E(B) is exactly equivalent to mod k[t]/(t^(q_B)).                 (10)

Here is an explicit description. In a B-filtered representation the
n-1 arrows along B's composition path are invertible. Identify the
n vertex spaces through those arrows. The remaining cyclic arrow
acts as a nilpotent operator T. The relation starting at S and having
length c_S forces T^(q_B)=0. Conversely the uniserial module of length
n q_B and top S exists; its representation is the single Jordan block
of size q_B in this description. All smaller blocks and their sums
therefore satisfy every relation of A. Jordan decomposition proves
that these are exactly the representations with T^(q_B)=0. Morphisms
are the maps commuting with T, and exactness is checked at the vertices.
This proves (10).

Thus the same ambient refinement spaces compare semisimple rank-one
wide categories with the local categories (10). Their indecomposable
relative Loewy lengths are l/n. In particular the one-factor and
(n+1)-factor filtrations of a length-2n module describe distinct
assemblies of rank-one wide categories inside the second Loewy layer
of E(B). The periodicity note describes what happens at later layers.

## Literature and verification

Ringel, *Brick chain filtrations*, arXiv:2411.18427v4, Section 9.6(2),
source bricks5.tex lines 1371--1405, gives uniqueness of the torsional
filtration for an indecomposable Nakayama module, its length at most
two, and a lower bound for all filtrations. It also records five
filtrations in the three-simple, length-four example. We use our
cross-Hom calculation to describe all compatible flags and maximal
refinements; no corresponding ball or exchange assertion is attributed
to that source.

The script
[verify_nakayama_filtration_complex.py](../../../experiments/paper-conjecture-resolutions/verify_nakayama_filtration_complex.py)
checks n=2,3,4,5 over GF(2) and GF(3), every length 1<=m<=4n-1,
using kQ/J^(4n-1). QPA enumerates all submodules and calculates all
cross-cut Hom spaces; the script checks (1), (2), and every facet in
(4)--(8). It also checks the type and counting results in the companion
note. This is 104 modules and 3,952 cross-Hom calculations. The
[verification record](../../../results/paper-conjecture-resolutions/nakayama-filtration-complex.md)
states the exact computational scope and provenance.

## Canonical implications

Record the complete join description, ball classification, and path/grid
exchange theorem for indecomposable Nakayama modules. These resolve the
topology question for this class of individual modules. The topology of
general indecomposables, especially those with nondistributive submodule
lattice, remains open here. The result supplies no general assertion of
purity, exchange connectivity, or a ball-or-sphere dichotomy outside the
stated class.
