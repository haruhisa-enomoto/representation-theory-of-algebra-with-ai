# Finite-window transfer to pretilting boundedness

Date: 2026-09-13T06:49:03+09:00
Agent: /root
Status: proved/agent

The proof has been checked by its author, not independently or by the
owner. Novelty is not established. The result is a counterexample-transfer
theorem, not a proof or refutation of Tachikawa II.

## 1. The transfer

All modules are finite left modules over a field k. Let A be a basic
finite-dimensional self-injective algebra with a nonnegative grading

    A = A_0 direct_sum ... direct_sum A_L,   L>=1,

and suppose A_0 has finite global dimension. Let r be the number of
isomorphism classes of simple A-modules. It is also the number for A_0,
since A_+ is nilpotent. Choose primitive orthogonal idempotents
e_1,...,e_r in A_0 with sum one. No symmetry, commutativity, Koszulity,
or finite-order Nakayama hypothesis is required.

For a graded module X, write X<j> for the grading shift which raises
every occupied degree by j: (X<j>)_n=X_(n-j). Its width is its largest
occupied degree minus its smallest occupied degree.

Suppose M is an indecomposable nonprojective graded A-module of width w,
and normalize its least occupied degree to zero. Set

    W = w+rL.

Define the finite-window algebra B_W by its blocks

    f_j B_W f_i = A_(j-i)   for 0<=i<=j<=W,
    f_j B_W f_i = 0         for j<i,

with multiplication inherited from A. Each f_i is the identity of a
copy of A_0; its primitive summands are indexed by e_1,...,e_r.
Thus B_W has r(W+1) simple-module types. Its global dimension is finite.

Let P be the following B_W-module, regarding graded modules supported
in [0,W] as window modules:

    P = direct_sum_(d=0,...,W-L) A<d>,
    T = P direct_sum direct_sum_(j=0,...,rL) M<j>.

**Theorem.** If Ext_A^i(M,M)=0 for all i>0, then T is a basic
self-orthogonal B_W-module of finite projective dimension with

    |T| = r(W+1)+1 = |B_W|+1.                         (1)

Here |X| counts distinct indecomposable summand types, not dimension.
In particular a graded Tachikawa-II counterexample of this kind gives
a counterexample to the self-orthogonal boundedness assertion over an
algebra of finite global dimension.

If A_0 is semisimple, B_W is directed and gl.dim B_W<=W. In this case
the finite hypothesis

    Ext_A^i(M,M)=0 for 1<=i<=w+rL                     (2)

already gives the conclusion about T. Condition (2) alone is not
asserted to make M a Tachikawa-II counterexample.

For a connected graded local Frobenius algebra, r=1: W=w+L,
P has w+1 summands, and the L+1 shifts of M give W+2 summands over
a window algebra with W+1 simple types.

## 2. Window modules and the Ext comparison

The category of B_W-modules is equivalent to the category of graded
A-modules supported in [0,W], with degree-zero maps. The action of
the block A_(j-i) sends the component at i to the component at j.
Associativity is exactly the multiplication relation in B_W.

If X has no negative components, choose a graded projective resolution
Q_*>X with all projective generators in nonnegative degrees. Such a
resolution exists: homogeneous projective covers are obtained by
lifting the graded top, and kernels have no negative components.
Each term is a sum of Ae_a<d> with d>=0.

Degreewise truncation to [0,W] is exact on modules supported in
nonnegative degrees. It sends Ae_a<d> to the B_W-projective belonging
to the primitive idempotent (d,a) when d<=W, and to zero when d>W.
Consequently (Q_*)_[0,W] is a B_W-projective resolution of X whenever
X is supported in [0,W]. For another such module Y, evaluation at
the projective generators gives an equality of Hom complexes and hence

    Ext_B_W^n(X,Y) = Ext_gr A^n(X,Y),   n>=0.           (3)

The grading is essential in (3): its right side means degree-zero
graded Ext, not the whole ordinary Ext group.

For finite graded modules and every fixed n, ordinary Ext is the
direct sum of the internal-degree components of graded Ext. This
follows by decomposing the Hom complex of the graded resolution into
its internal degrees; each projective term and each module is finite.
Thus ordinary self-Ext vanishing for M implies

    Ext_B_W^n(M<i>,M<j>)=0

for all positive n and all the displayed shifts i,j. The shifts do
not need to have disjoint support. No syzygies are used here.

## 3. Finite global dimension and projective-injectives

B_W is a finite triangular block algebra whose diagonal blocks are
copies of A_0. A triangular algebra with finite-dimensional blocks of
finite global dimension has finite global dimension: adjoining one
block at a time, the off-diagonal bimodule has finite projective
dimension on the relevant side, and the usual short exact sequence
splitting a module into its two vertex parts gives a finite projective
dimension bound. This inductive argument applies to B_W.

For completeness, a bound obtained by this induction, if
d=gl.dim A_0, is

    gl.dim B_W <= (W+1)(d+1)-1.

Indeed, for a triangular extension with upper block C and lower block
D, resolving the two vertex parts bounds the global dimension by
gl.dim C+gl.dim D+1; the intervening finite C-module has projective
dimension at most gl.dim C. Iterating starts at gl.dim B_0=d.

When A_0 is semisimple there is also a direct proof of the sharper
bound gl.dim B_W<=W. The radical of B_W strictly raises the vertex
degree. In a minimal projective resolution of a simple at degree j,
generators in homological degree n occur at vertex degree at least j+n.
They therefore disappear once n>W-j. There are no radical maps inside
a diagonal block.

For 0<=d<=W-L the window projective belonging to (d,a) is the entire
graded module Ae_a<d>, not a proper truncation. It is also injective
as a B_W-module. To see this, A is self-injective, so Hom_A(-,Ae_a)
is exact. Its degree-zero part is exact on graded modules, and its
restriction to the window category is Hom_B_W(-,Ae_a<d>).
Consequently P is projective-injective. This proves all positive Ext
vanishing involving P in either argument.

If A_0 is semisimple and only (2) is assumed, (3) kills positive
self-Ext of T through degree W; larger degrees vanish because B_W
has global dimension at most W. This proves the finite version.

## 4. The count and its boundary cases

The category of finite graded A-modules is Krull-Schmidt. Each M<j>
is indecomposable, and these shifts are pairwise nonisomorphic since
their least occupied degrees are distinct. None is isomorphic to a
summand of P: forgetting such an isomorphism would make M projective.

The modules Ae_a<d> in P are pairwise nonisomorphic indecomposable
graded projectives. Distinct d have distinct least occupied degrees;
at a fixed d their graded tops distinguish a. Since A is basic,

    |P|=r(W-L+1),
    |T|=r(W-L+1)+(rL+1)=r(W+1)+1.

This proves (1). In particular, enlarging the window does not create
an uncontrolled gap in the count: each extra complete degree layer
contributes r projective-injectives as well as r simple types.

The nonprojectivity hypothesis is necessary. If M is projective, its
shifts can already be among the summands counted in P; counting them
again would give a false violation. The argument counts graded/window
indecomposables, so it does not assume that different shifts remain
different after forgetting the grading.

## 5. What the reduction does and does not settle

The boundedness assertion used here is precisely the inequality
|U|<=|B| for a self-orthogonal module U. Enomoto,
*Maximal self-orthogonal modules and a new generalization of tilting
modules*, arXiv:2301.13498v2, states it as the Boundedness conjecture.
The checked local source is

    references/items/arxiv/2301.13498v2/source/arxiv-source.tex,
    lines 999-1001; see also lines 1034-1049.

The public arXiv record was checked on the date of this note and still
lists v2. Enomoto uses right modules; passing to B_W^op matches the
left-module formulation here. The source defines the conjectural
inequality; it is not evidence that the inequality holds for our window
algebras. Claim 19 records the separate established implication map.

Thus boundedness for finite-global-dimension algebras would imply
Tachikawa II for every graded module over every A in section 1. Using
the all-field rigid-gradability result in the evidence for claim 164,
it would also imply the ordinary-module assertion for these A:
self-orthogonality supplies Ext^1(M,M)=0 and hence a compatible grading.

This is a conditional implication, not an invocation of boundedness
as a theorem. Classical completion of modules of projective dimension
at most one does not supply it: gl.dim B_W can be much larger than one.
Neither finite global dimension, the number of simple modules, nor an
embedding of a thick subcategory by itself proves the needed summand
bound. The general thick-subcategory rank bound is already refuted in
claim 151 and must not be substituted here.

The initial attempt used widely separated normalized syzygies and a
uniform width hypothesis. The transfer above makes both unnecessary:
ordinary self-orthogonality directly controls every grading shift, and
the complete projective-injective layers give the exact count. It
does not establish that the widths of syzygies must grow.

Finally, it does not cover an arbitrary ungraded self-injective
algebra. Giving such an algebra the trivial grading leaves A_0=A,
which need not have finite global dimension. In the original induced
two-fold trivial-extension target, the evident degree-zero algebra
contains the original algebra Gamma; its finite global dimension is
not available for a hypothetical ARC counterexample. No radical
degeneration or transfer of rigidity to an associated graded algebra
is assumed.

## Canonical implications

Claim 168 records the finite-window transfer, including its finite-Ext
version for semisimple A_0. It gives a precise alternative obstruction
for the graded attack. The universal equivalence class in claim 27 and
the campaign objective remain unresolved; no new positive family or
counterexample is claimed in this checkpoint.
