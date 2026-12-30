# New degree-zero matrix seeds from the C3 and C9 directions

Date: 2026-10-27 16:28:46 JST
Agent: /root/dg_realization and /root, with /root/canonical_engineering native input; recorded by /root.

Constructing provenance: `/root/dg_realization` constructed the strict
matrix perturbations, their nilpotent-filtration exactness, and the
degree-zero Hom calculation. Root extended exactness to the generic
noncommuting matrix pair by a rank-minor argument. The finite E48 profile
is `/root/canonical_engineering`'s separate native certificate. New proofs
are `proved/agent`, without independent audit or owner checking.

These seeds change the degree-zero linear part of the module resolution.
They are not another strictly positive cross correction of the preceding
seed. They do not themselves solve ARC: their graded width is still
smaller than that of A_D. Their new endomorphism and coefficient-torsion
profiles are data for a subsequent module-changing stage.

## 1. Strict comparison maps and the new complex

Use the twenty-four-dimensional graded A-direction ring A_D and module
U=coker [[u,w],[z,v]] over D=Q[epsilon]/epsilon^2. The source complete
resolution has differentials

    D_n=D_A(2^(n-1))=[[u,2^(n-1)w],[z,v]].

The C3 and C9 comparisons in every degree are respectively

    L3=diag(t,0), L9=diag(0,t).

They satisfy D_n L_j=L_j D_(n+1). Their four possible pairwise products
are zero as matrices, by t^2=0 and the two disjoint diagonal positions.
Thus their signed degree-one comparisons have strictly zero products,
not merely zero Yoneda classes.

For any two r-by-r matrices J,K over a field extension of Q define

    D_n(J,K)=D_n tensor I_r
       +(-1)^(n-1)(L3 tensor J+L9 tensor K).             (1)

No commutativity of J,K is required. The comparison equations cancel
the linear terms in D_n(J,K)D_(n+1)(J,K), and the four zero products
cancel the quadratic terms. Therefore (1) is a doubly infinite complex
for every matrix pair. Equivalently its blocks are

    [[u I_r+(-1)^(n-1)t J, 2^(n-1)w I_r],
     [z I_r, v I_r+(-1)^(n-1)t K]].

Every entry still has internal degree one. Thus this genuinely changes
the degree-zero linear differential, while preserving a linear grading.

## 2. Exact ordinary seeds with a finite invariant flag

Suppose J,K are jointly nilpotent: some power of the nonunital algebra
they generate is zero. Its powers give a finite common invariant flag
on which both matrices act as zero on the successive quotients. Filter
(1) by this flag. Every associated graded complex is a direct sum of
the exact source complete resolution. Finite-filtration lifting proves
that (1) is exact. The dual filtration proves exactness of its A_D-dual.

Hence

    E(J,K)=coker D_1(J,K)                               (2)

is an ordinary totally reflexive A_D-module. Its filtration factors are
copies of U. Since U is D-free, the extensions split as D-modules, so
E(J,K) is D-free of rank12r and has k-dimension24r. Its Hilbert function
is

    r*(2+10t+10t^2+2t^3).                               (3)

Two concrete cases are

    r=2: J=E12, K=0;
    r=3: J=E12, K=E23.                                 (4)

The first is a nonsplit C3 self-extension of U, since C3 is a nonzero
class. The second uses genuinely noncommuting coefficients: JK=E13
whereas KJ=0. Both have the same exact finite-flag proof; there is no
uncomputed higher Maurer--Cartan equation.

## 3. Generic noncommuting matrices without a common flag

The following extension is root's constructing argument. Let J,K have
independent indeterminate entries, and work over their rational-function
field F. For each integer n, multiplication by D_n(J,K) on A_D(F)^(2r)
has an ordinary F-matrix polynomial in those entries. At J=K=0 it has
rank24r, half the dimension48r of its source. A corresponding nonzero
minor stays nonzero in F, so every D_n(J,K) has rank at least24r.

Consecutive products are zero. Their two ranks therefore sum to at most
48r. Since each is at least24r, both equal24r, and the complex is exact.
The identical minor argument applied to the dual matrices proves dual
exactness. This is an argument for each arbitrary n over one rational-
function field; it is not an extrapolation from finitely many n and
does not claim a common open set of scalar specializations.

Reduction modulo epsilon has the source G resolution at J=K=0. The
same generic rank argument proves exactness of the reduced complex.
Consequently its cokernel (2) is D(F)-free: its free resolution has
vanishing positive Tor against D(F)/(epsilon). Its D-rank is12r.

The resolution is minimal and linear. Its Hilbert series identity gives

    H_E=2r*H_(A_D)/(1+t)
       =r*(2+10t+10t^2+2t^3),

again (3). Thus generic noncommuting matrix pairs give actual new graded
ordinary seeds, even without the nilpotent-filtration hypothesis.
No claim of exactness for every nongeneric scalar matrix pair is made.

## 4. Exact degree-zero Hom and indecomposability

For any pairs for which (2) has the stated linear presentation,

    Hom_gr(E(J,K),E(J',K'))_0
      ={A: AJ=J'A and AK=K'A}.                          (5)

Here A is an r'-by-r scalar matrix. To prove this, a degree-zero module
map is given on top generators by a constant block matrix F0, and its
preservation of the degree-one relation space is equivalent to

    F0 D_1(J,K)=D_1(J',K') F1

for a constant matrix F1. Compare the independent linear variables
u,v,w,z,t. The u,v,w,z coefficients force

    F0=F1=diag(A,A).

For example the z coefficient in the upper-left block kills the
upper-right block of F0; the u coefficient in the lower-left block
kills its lower-left block, and w,z identify the two diagonal blocks.
The t coefficients then give precisely the two equations in (5).
Conversely these equations make diag(A,A) a map of the presentations.

For r=2,J=E12,K=0, the simultaneous centralizer is k[I,J]. It is local
of dimension two. For r=3,J=E12,K=E23, the centralizer is
k*I direct_sum k*E13, again local of dimension two. Thus both modules
in (4) are graded indecomposable. They are ordinarily indecomposable
as well. There are no negative endomorphisms because the module is
generated in degree zero. Positive-degree endomorphisms form a nilpotent
ideal, and the quotient is the local degree-zero End algebra just
computed.

For the generic pair the centralizer is just F. To see that this is
the generic dimension, one scalar example consists of a diagonal
matrix with distinct diagonal entries and the matrix with every entry
one. An intertwiner commuting with the first is diagonal; commuting
with the second makes all its diagonal entries equal. A maximal-rank
minor of the intertwiner equations stays nonzero over F. Therefore
the generic ordinary seed is also indecomposable, with graded End_0=F.

## 5. An explicit matrix-parameter tangent subspace

At a jointly nilpotent pair, arbitrary first-order variations of J,K
still give exact module deformations over dual numbers: the original
common nilpotent flag lifts to a nilpotent filtration after doubling
its length if necessary. Alternatively reduce the complex modulo the
square-zero parameter and use the two-step exactness argument.

Repeating the coefficient comparison in section 4 for an isomorphism
equal to the identity modulo the parameter shows that the only split
variations are

    (delta J,delta K)=([A,J],[A,K]).

Thus Ext^1_(A_D)(E,E)_0 contains a subspace of dimension

    r^2+dim centralizer(J,K).                            (6)

This gives six for the r=2 seed and eleven for the r=3 seed. It concerns
the new graded seed, before further coefficient coupling. A subsequent
positive filtered deformation could have outgoing differentials from
weight-zero classes, so (6) is not asserted to survive every later
mixed construction.

## 6. Native r=2 profile and the new coefficient torsion

The canonical agent constructed the r=2 seed over Q natively and froze
the separate finite computation package in

[the native C3 seed record](../../../results/commutative-auslander-reiten/js-c3-matrix-seed.md),

with its standalone replay and certificate. Its exact finite outputs are

| group | internal degrees | dimensions |
|---|---|---|
| End(E) | 0,1,2,3 | 2,44,64,16 |
| Ext^1(E,E) | 0,1 | 30,28 |
| Ext^2(E,E) | -1,0 | 28,28 |

The module has Hilbert function (4,20,20,4), dimension48, and epsilon
rank24, confirming D-freeness of rank24. The epsilon ranks on End,
Ext^1 and Ext^2 are60,24,24 respectively. In graded D-module notation,

    Ext^1(E,E)=D[0]^24 direct_sum k[0]^6 direct_sum k[1]^4,
    Ext^2(E,E)=D[-1]^24 direct_sum k[-1]^4 direct_sum k[0]^4.

The dimension of End is126, that of Ext^1 is58, and that of Ext^2 is56.
The last group has new D-torsion, unlike the earlier unchanged high
tail of the isotypic U input. These are finite degree-one and degree-two
results only. Neither the native calculation nor this note extrapolates
them to all higher degrees.

## Canonical implications and scope

This construction leaves the old C6 parameter family: it uses ordinary
weight-zero C3 and C9 classes and changes the linear part itself.
Its noncommuting matrix version is exact in the stated nilpotent and
generic cases. Nevertheless every seed above has width three, while
A_D has socle degree four. The existing graded Euler width obstruction
therefore excludes positive self-orthogonality for the seed itself.

A further mixed-coefficient stage must use the changed graded Hom and
torsion profile, rather than assume that the old filtered bound still
has identical inputs. Conversely this note does not claim that the new
profile can defeat such a bound. [the exact-linear-part theorem](2026-10-27-162846-exact-linear-parts-and-extension-seeds.md) also constrains filtered deformations with an indecomposable linear
associated graded module. Wider grading offsets or a different module
shape may still be required.

The new native package belongs to /root/canonical_engineering and retains that provenance. The matrix and generic exactness proofs do not extrapolate from its finite Ext computation.
