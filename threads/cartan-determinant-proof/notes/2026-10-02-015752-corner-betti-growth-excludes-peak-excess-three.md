# Corner Betti growth excludes peak excess three

Date: 2026-10-02T01:57:52+09:00
Agent: /root
Status: proved/agent; uses a source-checked literature theorem and an exact
finite computational lemma; not independently audited or owner-checked

## Statement

Let k be algebraically closed, and retain the negative-determinant,
three-simple, global-dimension-at-most-three setup of proof Claim 65.
For distinct left and right projective Loewy maxima l,r, let s be the
third vertex and put

    E=C^(-T), m=E_ll, n=E_rr, Delta=C_ss,
    h=dim Ext^1(S_r,S_l), d=dim Ext^3(S_l,S_r).

In the branch m,n>=2, the terminal excess satisfies

    hd-Delta >= 4.                                    (1)

The preceding note reduced excess three to a singular seven-dimensional
ordinary quotient and a local corner with HH_0 dimension four. We exclude
that final possibility here. The argument has no bound on dim A.

The new mechanism compares two growth rates. The retained resolutions
force a module over the deleted corner to have Betti growth at least

    rho_Delta=(1+sqrt(4Delta+9))/2.

The corner's small commutator quotient instead forces strictly smaller
growth. The latter assertion reduces, by a literature dimension theorem
and a bar-complex filtration, to 71 small monomial algebras. Exact
syzygy decompositions certify their growth bounds in all homological
degrees, rather than checking a finite resolution prefix.

Neither entire target, (2,4) or (3,3), is resolved. Larger excess and the
peak-unit-minor branch remain open.

## 1. The remaining excess-three data

Suppose, for a contradiction, that hd-Delta=3. By
[the seven-dimensional-quotient reduction](2026-10-02-012520-excess-three-forces-a-singular-seven-dimensional-quotient.md),
after passing to the opposite algebra and using right-module Ext labels,

    (m,n,a,h,c,delta)=(2,2,2,1,1,0), d=Delta+3,
    B=A/AeA=k(x,y:p->q,z:q->p)/(xz,zy,yzx),
    R=eAe, e=e_s,
    E_pair=[[2,-Delta-4],[-1,2]],
    C_B=[[2,2],[1,2]].                                (2)

Here p=l,q=r, and the right-projective-row convention is
C_A(i,j)=dim e_iAe_j, so E_A=C_A^(-1). The corner satisfies

    dim HH_0(R)=4,    J_R^2!=0,                       (3)

where HH_0(R)=R/[R,R] and J_R=rad(R). In particular Delta=dim R>=4.

For a left B-module W, write

    T(W)=Tor_2^A(B,W),       F(W)=Tor_3^A(B,W).

The final retained bimodule map is

    theta:(Be_p tensor_k e_qB)^d -> Omega^3_(B^e)(B).

It computes T and F after tensoring with W. Section 7 of the preceding
note identifies the q-component of its target with (e_qB)^2. Put eta=zx;
then eta^2=0. The same note proves that its q-component has columns

    (nu_i eta, beta_i eta)^T.                        (4)

In particular its image on W is contained in (eta e_qW)^2. If w_q is
the dimension of e_qW, its rank is at most

    2 rank(eta|e_qW) <= w_q.

The target has dimension 2w_q. Consequently

    dim T(W)_q >= w_q.                               (5)

The Euler identity for that complex is

    C_B E_pair w=w+dim T(W)-dim F(W),
    C_B E_pair=[[2,-2Delta-4],[0,-Delta]].             (6)

Its q-coordinate gives a second useful identity:

    dim F(W)_q=(Delta+1)w_q+dim T(W)_q.               (7)

These are statements about every actual B-module W. No realization of
the necessary matrices is being assumed in the reverse direction.

## 2. A hyper-Tor recurrence at the deleted vertex

Take a minimal free resolution P_* of the simple left R-module k, and
form the complex of left A-projectives

    X_*=Ae tensor_R P_*.

Every term is a direct sum of Ae. Therefore

    B tensor_A^L X_*=0.

Put L_i=H_i(X_*)=Tor_i^R(Ae,k). For i>=1, applying e gives
Tor_i^R(R,k)=0. Hence L_i is a left B-module. The degree-zero module
need not be a B-module and will not enter the recurrence below.

The hyperhomology spectral sequence has

    E^2_(p,q)=Tor_p^A(B,L_q)  =>  0,
    d_r:E^r_(p,q) -> E^r_(p-r,q+r-1).                (8)

There are only columns p=0,1,2,3, since gl.dim A<=3. In each positive
row q, column one vanishes: Tor_1^A(B,W)=0 for an inflated B-module W
because I=AeA satisfies I^2=I. Columns zero, two and three are L_q,
T(L_q),F(L_q), respectively.

For q>=1 the only possible differential out of column two is

    d_2:T(L_q) -> L_(q+1).

It has no incoming differential and must be injective, since the
spectral sequence converges to zero. Column three survives d_2, because
its target in column one is zero. Its d_3 then identifies F(L_q) with
the quotient of L_(q+2) by the displayed image of T(L_(q+1)). Thus

    0 -> T(L_(i+1)) -> L_(i+2) -> F(L_i) -> 0
    for every i>=1.                                 (9)

Convergence here is ordinary bounded-column convergence; although P_*
may be infinite, it is bounded below in homological degree and the
right A-projective resolution of B has length at most three.

Let

    b_i=dim e_qL_i=dim Tor_i^R(e_qAe,k).

Combining (5), (7) and (9) gives

    b_(i+2) >= b_(i+1)+(Delta+2)b_i   for i>=1.       (10)

The right R-module e_qAe cannot be free. Otherwise C_qs would be
divisible by Delta, and the principal Cartan minor on q,s would be
divisible by Delta. That minor is -2, since det C_A=-1 and E_pp=2.
This contradicts Delta>=4.

A nonprojective module over a finite-dimensional local algebra has
infinite projective dimension. Indeed, in a minimal finite free
resolution its last differential would have radical entries and be
injective. Multiplying a basis vector by a nonzero element annihilated
on the left by J_R contradicts that injectivity. Thus all b_i are
positive. The elementary positive recurrence in (10) now implies

    liminf_i b_i^(1/i) >= rho_Delta,
    rho_Delta^2-rho_Delta=Delta+2.                   (11)

For any finite right R-module M, a composition series and the long
exact Tor sequences give

    dim Tor_i^R(M,k) <= (dim M) dim Tor_i^R(k,k).

Writing

    gamma(R)=limsup_i (dim Tor_i^R(k,k))^(1/i),

we therefore obtain the necessary corner inequality

    gamma(R) >= rho_Delta.                           (12)

This is the new obstruction. Its proof uses the actual terminal map
(4), not merely the Euler matrix (6).

## 3. The literature bound on the corner dimension

Status of the ingredient in this section: proved/literature.

Chlebowitz's theorem, stated in the appendix of Koshitani--Sakurai,
asserts that a finite-dimensional local algebra over an algebraically
closed field with dim R/[R,R]=4 has dimension at most ten. Hence

    Delta <= 10.                                    (13)

The precise source used is Shigeo Koshitani and Taro Sakurai,
*On theorems of Brauer--Nesbitt and Brandt for characterizations of small
block algebras*, [arXiv:1803.00025v2](https://arxiv.org/abs/1803.00025v2),
Appendix, second assertion of the Chlebowitz theorem. The paper appeared
in *Archiv der Mathematik* 113 (2019), 1--10.

The downloaded source is
`references/items/arxiv/1803.00025v2/source/manuscript.tex`.
Its lines 120--133 define k(A) as the codimension of the commutator
subspace, and lines 693--709 give the exact local-algebra theorem.
The statement imposes neither symmetry nor a characteristic restriction.
It therefore applies to (3). Bibliographic identity is in lines 44--56.

The appendix attributes the result to Marlene Chlebowitz,
*Über Abschätzungen von Algebreninvarianten*, Augsburg dissertation,
1991. That dissertation's proof was not retrieved or independently
audited; the load-bearing source checked here is the explicit theorem
statement in the versioned Koshitani--Sakurai paper.

The bound (13) is a consequence of (3), not a bound imposed on the
campaign. The ambient three-simple algebra A remains unrestricted
in dimension.

## 4. Compare Betti numbers with a monomial algebra

We give the comparison needed for the finite lemma. Let R be any
split finite-dimensional local algebra. Its radical filtration gives

    dim Tor_i^R(k,k) <= dim Tor_i^(gr R)(k,k).         (14)

One way to see this is to filter the normalized bar complex by total
radical degree. Its associated graded complex is the normalized bar
complex of gr R; the filtration is finite in each chain degree. Taking
homology cannot increase the total dimension along its spectral sequence.

Choose degree-one generators for gr R and an admissible degree-compatible
word order in the free associative algebra. Let N be the quotient by
the leading monomial ideal of its homogeneous relation ideal. Then

    dim Tor_i^(gr R)(k,k) <= dim Tor_i^N(k,k),
    dim N=dim R,                                    (15)

and the two algebras have the same graded Hilbert function.

For completeness, (15) also has a bar-complex proof. Normal words form
a basis of gr R. In each fixed internal degree, order a bar-basis tensor
by the concatenation of its normal-word factors. Multiplying adjacent
factors either preserves that concatenated word, if their product is
normal, or replaces it by smaller words. The associated graded bar
complex is therefore the bar complex of N, with its direct sum over
concatenated words. The filtration is finite in each internal degree,
so the homology dimension inequality follows. Summing over internal
degrees gives (15). There are only finitely many such degrees in each
chain degree, because both algebras are finite-dimensional.

This uses a filtration of complexes. It does not assume that an arbitrary
noncommutative word order comes from rescaling the generators in a
one-parameter algebra degeneration.

Let g=dim J_R/J_R^2 and r=dim J_R^2/J_R^3. Since [R,R] is contained
in J_R^2 and its image in J_R^2/J_R^3 has dimension at most g(g-1)/2,
the hypothesis dim HH_0(R)=4 gives

    g<=3;
    g=2 implies r<=2;
    g=3 implies r<=3.                               (16)

The monomial algebra N in (15) has g normal words of length one and
r of length two. Its normal-word set is closed under contiguous factors.

## 5. Most quadratic continuation graphs have a uniform growth bound

For a monomial algebra N with g loop generators, form a directed graph
whose vertices are the g letters, and in which a->b is an edge precisely
when the quadratic word ab is normal. These graph vertices are letters
of a one-simple algebra, not additional simple modules.

If every vertex has outdegree at most one, then

    dim Tor_i^N(k,k) <= g^i,       gamma(N)<=g.        (17)

Here is a proof for all homological degrees. The radical is the direct
sum of the g cyclic right ideals generated by letters. For any nonzero
normal path w, the projective cover N->wN sends 1 to w. At most one
letter can extend w to a nonzero normal path. All other letters generate
summands of its annihilator. Along the one possibly surviving extension,
there is at most one first forbidden continuation, since subsequent
letters are uniquely determined by the graph. Thus the annihilator is
a direct sum of at most g cyclic path ideals. Their top dimensions are
one. Iterating this exact decomposition proves (17).

The same conclusion holds if every indegree is at most one: use the
opposite algebra. Reversal of the normalized bar complex identifies
the dimensions of Tor_i^N(k,k) and Tor_i^(N^op)(k,k).

If g=1, the local algebra R is a truncated polynomial algebra, with
gamma(R)=1. If g=2, (16) gives at most two continuation edges. Such
a graph must have either all outdegrees at most one or all indegrees
at most one: an outdegree of two and an indegree of two would require
at least three edges. Hence gamma(R)<=2 by (14)--(17), contradicting
(12), since Delta>=4 and rho_Delta>=3.

It remains to treat g=3. Since J_R^2!=0, we have r>=1 and Delta>=5.
If r<=2, or if the continuation graph has one of the two degree bounds,
then gamma(R)<=3<rho_Delta, again a contradiction.

The only remaining possibility is

    g=3, r=3,
    some outdegree>=2 and some indegree>=2.           (18)

With exactly three edges, this graph consists of an overlapping pair
of outgoing and incoming edges. Up to renaming letters and reversal
there are five graphs. By (13), its normal-word set has between seven
and ten elements. Section 6 closes exactly this finite remainder.

## 6. An exact finite growth lemma

Status of the finite calculation: verified-computationally over QQ for
the complete scope (18) and 7<=dim N<=10. The argument below explains
why its path-labelled decompositions and resulting bounds hold over
every field.

The calculation and its manifest are recorded in
[the computation summary](../../../results/cartan-determinant-proof/small-trace-corner-growth.md).
It finds the following exhaustive numbers of normal-word sets, modulo
letter permutations and reversal, and certifies the indicated bound c:

| dim N | Normal-word sets | c with gamma(N)<=c<rho_(dim N) |
| --- | --- | --- |
| 7 | 5 | 177/50 |
| 8 | 12 | 37/10 |
| 9 | 20 | 3853/1000 |
| 10 | 34 | 3999/1000 |

There are 71 cases altogether. Completeness is elementary. Start with
the identity, the three letters and one of the five quadratic graphs.
Add a word of length at least three only when both its immediate prefix
and immediate suffix are already present. This preserves closure under
all contiguous factors. Conversely, removing a longest word of length
at least three from any admissible normal-word set preserves that
closure. Induction on its cardinality proves that the construction
produces every case through cardinality ten. No relation, Loewy-length
or resolution-depth cutoff is added to this scope.

For each case the program constructs N over QQ using Python QPA. It
constructs the right regular module and, for every nonempty normal
word w, the map whose image is wN. QPA supplies its actual kernel.
The path labels proposed for its kernel are the normal words u with

    wu=0,       w times the immediate prefix of u !=0.

They are prefix-minimal and hence generate pairwise disjoint path
ideals. The program uses QPA to check that the direct sum of these
path ideals embeds in the regular module, is killed by multiplication
by w, and has the entire kernel dimension. Thus each recorded
transition is an exact syzygy decomposition. The simple module has
the analogous decomposition of its first syzygy into the three
letter ideals.

Let M be the resulting nonnegative integer transition matrix on the
states reachable from the simple module. Every state has simple top.
The Betti numbers are therefore exactly

    beta_i(k)=(M^i 1)_simple.                        (19)

This certifies the entire resolution through a finite collection of
reusable exact kernel decompositions.

For each matrix the output contains a positive rational column v
satisfying

    c v-Mv=1,
    c>1,       c^2-c<dim N+2.                        (20)

All these equalities and inequalities are checked over the rationals.
Since M is nonnegative, (20) gives gamma(N)<=c, while the second
inequality gives c<rho_(dim N). No floating-point eigenvalue is used.

Field independence does not follow just from running QPA over QQ.
It follows from the displayed path description: in a monomial algebra,
normal paths are a basis, multiplication concatenates or gives zero,
and the prefix-minimal annihilator summands above have disjoint path
bases. Those kernel decompositions are consequently exact over every
field, with the same integer matrix M. Thus (19)--(20) give the same
bound over the original field k.

## 7. Contradiction and scope

Equations (14)--(18) reduce every corner satisfying (3) either to
the direct bound (17), or to the complete list in Section 6. In every
case they give

    gamma(R) < rho_Delta.

This contradicts the necessary lower bound (12). Therefore the final
excess-three pattern is impossible. The preceding note had already
excluded the other patterns at that excess, and excess two was excluded
earlier. This proves (1).

The seven-dimensional quotient and the local-corner conditions in the
preceding note are now intermediate necessary conditions in an excluded
branch. They are not surviving possibilities in the current theory map.
The newly useful general mechanism is the hyper-Tor recurrence (9),
combined with an actual-module estimate such as (5).

At excess four the quotient and its retained degree-two and degree-three
maps must be analyzed anew; (4) has only been proved in the excluded
excess-three pattern. This note does not transfer it to larger excess.
The peak-unit-minor branch and the unrestricted two-simple,
global-dimension-four case remain unresolved as well.

## Canonical implications

- Strengthen proof Claim 65 to hd-Delta>=4 over algebraically closed
  fields when m,n>=2, while retaining its earlier split-field bound
  and independent cyclic-corner restrictions.
- Remove the excess-three quotient compatibility problem from ACTIVE.md
  and the ledger. Retain its evidence note as a prerequisite to this proof.
- Preserve the exact finite scope of the computational lemma separately
  from the dimension-unrestricted conclusion (1).
- Keep both whole-cell goals open and the persistent goal active.

## Evidence and dependencies

- [The seven-dimensional quotient](2026-10-02-012520-excess-three-forces-a-singular-seven-dimensional-quotient.md):
  (2)--(7), including the radical terminal map and exclusion of J_R^2=0.
- [The cyclic-corner obstruction](2026-10-02-004835-cyclic-corner-obstruction-excludes-peak-excess-two.md):
  exclusion of excess two and the earlier zero-slack branch.
- [Koshitani--Sakurai, arXiv:1803.00025v2](https://arxiv.org/abs/1803.00025v2):
  the precise Chlebowitz dimension theorem, checked in Section 3 above.
- [Finite computation manifest](../../../results/cartan-determinant-proof/small-trace-corner-growth.md)
  and [verification program](../../../experiments/cartan-determinant-proof/verify-small-trace-corner-growth.py).
