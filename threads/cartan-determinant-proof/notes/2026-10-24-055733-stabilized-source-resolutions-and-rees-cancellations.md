# Stabilized source resolutions and the exact cancellations of a graded repair

Date: 2026-10-24T05:57:33+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

Let A be a split basic finite-dimensional algebra over any field k, with
primitive idempotents e_1,...,e_n, semisimple quotient E=k^n, and finite
global dimension. Fix an idempotent-compatible multiplicative finite
filtration F with F^0 A=A, F^1 A=rad A, and write B=gr_F A and R=Rees_F A.
All complexes below are augmented projective resolutions of left simples.
A disk D^r(Q), r>=1, is Q --id--> Q in degrees r,r-1.

## 1. Why source resolutions must be allowed to grow

For each simple S_i choose its ordinary minimal A-projective resolution
P(i). A finite projective resolution C(i) of S_i is isomorphic, as an
augmented complex, to

    P(i) direct_sum direct_sum_(r>=1) D^r(Q_(i,r)),                 (1)

with finitely many nonzero finite projectives Q_(i,r).

Here is the elementary decomposition used in (1). If a differential of a
bounded projective complex is not radical, its matrix between
indecomposable summands contains an invertible component. Row and column
operations make that component an identity with zero other entries in its
row and column. The equations d^2=0 force adjacent differentials to have
zero components on the same pair. It therefore splits off a disk. Repeat;
the total number of indecomposable summands decreases at each step. The
remaining radical complex is the minimal resolution of the augmentation.
This procedure respects the augmentation: any cancelled component in
degree zero maps to zero in S_i. Minimal resolutions of S_i are isomorphic
by projective-cover uniqueness at each successive kernel.

Call (1), together with its actual A-linear term isomorphisms, a stabilized
source resolution. Applying the [fixed-basis weight/minor criterion](2026-10-24-055733-source-minors-certify-strict-weighted-degeneration.md) of /root/graded_realization to such complexes gives a finite sufficient
certificate for a Cartan-preserving positive graded algebra of finite
global dimension. Unlike the criterion on P(i) alone, it allows larger
special-fibre Betti multiplicities and a longer resolution.

## 2. Completeness at a fixed filtration

For this fixed F, the following are equivalent:

(a) B has finite global dimension.
(b) For every i, some finite stabilization (1), after A-linear changes of
    projective coordinates, admits shifted canonical F-filtrations on its
    projective terms such that every differential and the augmentation
    are filtered and the associated graded augmented complex is exact.

Proof of (b)=>(a): the associated graded terms are sums of shifted B e_j,
so the displayed finite exact complexes resolve all B-simples.

Proof of (a)=>(b): lift each finite minimal graded B-resolution strictly
through F. The [filtered lifting theorem](2026-10-24-042301-filtered-projective-lifts-and-the-rees-obstruction.md) supplies shifted canonical
A-projectives and strict exact differentials. At the terminal step the
next associated graded kernel is zero, hence the kernel itself is zero
because the filtration is finite and separated. Forgetting filtrations
gives a finite A-projective resolution. Apply (1), retaining the actual
term isomorphisms and the canonical filtered decomposition before that
change of coordinates. An F-adapted Peirce basis of A and these projective
coordinates express the maps by finitely many scalar matrices, each
retaining its ordinary rank after grading. Thus the minor test accepts.

This is a completeness assertion for finite certificates at a specified
filtration. It does not construct a good F, bound stabilization sizes in
terms of source data, or decide whether all candidate filtrations fail.

## 3. Exact consecutive cancellation multiplicities

Suppose B has finite global dimension and use its minimal graded
resolutions in the preceding lifting construction. Let beta^A_(i,r) and
beta^B_(i,r) be the vectors of multiplicities of the indecomposable
projectives in the minimal resolutions of S_i; forget internal shifts.
Let gamma_(i,r) be the multiplicity vector of Q_(i,r) in (1), and put
gamma_(i,0)=0. Then

    beta^B_(i,r)=beta^A_(i,r)+gamma_(i,r)+gamma_(i,r+1).             (2)

Every gamma is entrywise nonnegative and only finitely many are nonzero.
The zeroth terms are A e_i and B e_i, respectively, so their multiplicity
vectors agree and gamma_(i,1)=0. The multiplicities are uniquely determined by the two
Betti tables through

    gamma_(i,r+1)=beta^B_(i,r)-beta^A_(i,r)-gamma_(i,r).             (3)

Thus a repair may introduce projective summands only in adjacent
homological pairs when compared with the generic minimal resolution.
Each pair has zero projective Euler class, so this conclusion does not
orient the Cartan determinant.

The [source of Claim 74](2026-10-24-042301-full-dimension-caps-raise-global-dimension-from-two-to-three.md) has global dimension two, but every recorded full
cap N>=8 gives a corner B_N of global dimension three. For its simple S_d,
beta^A_(d,3)=0 and beta^B_(d,3) is nonzero. Since both resolutions end by
degree three, (2) forces

    gamma_(d,3)=beta^B_(d,3) != 0.

Every certificate for that fixed good filtration therefore needs a
nonzero disk in degrees three and two. The minimal source complex alone
cannot certify these corners. This does not exclude a different good
filtration having the original Betti table.

## 4. The disks are measured by actual Rees torsion

Fix one i and let P_R be the finite strict lift of its minimal graded
B-resolution. Form the bounded complex

    T = E[t] tensor_R P_R

of finite free graded E[t]-modules, using the canonical right augmentation
R->E[t]. Its differential is zero modulo t because the B-resolution is
minimal. After t is inverted, its homology has multiplicity vectors
beta^A_(i,r), since it computes Tor^A(E,S_i) over k(t).

At each vertex E[t] is k[t]. A bounded complex of finite free modules over
this PID decomposes into single free modules and two-term complexes

    k[t]<u> --t^a--> k[t]<v>,       a>=1,                        (4)

where the terms of (4) are in adjacent homological degrees. This can be
proved directly: take a nonzero differential, put it in Smith normal
form, and use the domain property and d^2=0 to separate each diagonal
pair from the adjacent maps; iterate. The graded Smith operations may be
chosen homogeneous. Each nonzero invariant factor is a scalar times a
power of t because the map is homogeneous between graded free modules.
The scalar is absorbed into a basis vector. The exponent is positive
since all original differential entries are divisible by t, a property
preserved by invertible changes of k[t]-bases.

The single free summands in degree r have multiplicity beta^A_(i,r).
The number of pairs with upper degree r is gamma_(i,r), by (2) and its
uniqueness. Their lower-degree homology is k[t]/(t^a), in the indicated
internal shift. In particular gamma_(i,r) counts the cyclic t-torsion
summands of Tor^R_(r-1)(E[t],S_i[t]), vertex by vertex. This provides an
intrinsic torsion interpretation of the necessary stabilization sizes,
without confusing t-torsion length with the number of summands.

No additional contractible pairs with exponent zero occur: they would
make the special-fibre differential nonzero, contrary to minimality.
The disk decomposition in Section 1 occurs over A after setting t=1;
(4) records exactly how that generic cancellation disappears at t=0.

## Scope

A finite collection of these data is checkable entirely through finite
source complexes and their minors. The existence of some good filtration
and some finite stabilization for arbitrary A remains the unresolved
construction. Unbounded torsion corrections cannot be declared finite
from the ordinary source global-dimension bound.

The [fixed 48-dimensional repair](../../../results/cartan-determinant-proof/source-repair-betti.md) has all cancellation multiplicities zero over GF(2). Its actual filtered coordinate changes are not part of that computation.
