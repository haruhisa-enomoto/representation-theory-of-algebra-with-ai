# Exact linear parts, offset strands, and one-way extension seeds

Date: 2026-10-27 16:28:46 JST
Agent: /root and /root/structural_route.

Constructing provenance: /root supplied the exact-linear-part lemma and its
one-way extension application. /root/structural_route developed the
offset Hilbert formula, the arbitrary-multiplicity extension description,
and the explicit absolutely indecomposable families below.
Status: proved/agent; not independently audited or owner-checked.
No new numerical computation is used.

## 1. The two linear modules

Retain R=R_A tensor_D B from [the filtered mixed calculation](2026-10-27-162644-positive-filtered-mixed-obstruction.md). Give every ring variable degree
one, put C(t)=1+4t+t^2, and write

    A=U tensor_D B,
    V=U tensor_D L.

The established Hilbert polynomials are

    H_R=(1+t)^2(1+3t)C(t),                         max degree 5,
    H_A=2C(t)(1+t)(1+3t),                         max degree 4,
    H_V=4C(t)(1+3t),                              max degree 3. (1)

Both modules are generated in degree zero and have exact linear minimal
resolutions. Their Betti numbers are respectively 2 and 4(i+1) in
homological degree i. Their dimension is 96 in both cases, but their
top dimensions are two and four, so A and V are not isomorphic.

The recorded tensor-complex calculation in [the filtered mixed calculation](2026-10-27-162644-positive-filtered-mixed-obstruction.md)
gives

    End_gr(A)=End_gr(V)=k,
    Hom_gr(V,A)=0,        dim Hom_gr(A,V)=2,
    dim Ext_gr^1(A,V)=18.                              (2)

Here the subscript gr means internal degree zero. There are no negative
endomorphism degrees for A or V, since both are generated in degree zero.
Thus their ordinary endomorphism algebras have the positive-degree ideal
as a nilpotent ideal and quotient k. Both A and V are ordinary
indecomposable, and remain so after field extension. This is a direct
consequence of the existing End profiles, not a new native calculation.

## 2. Root's exact-linear-part lemma

The following constructing result was supplied by /root, and is used
and packaged with that provenance rather than independently audited.

Let R be a fixed finite standard graded algebra over k, with R_0=k. The linear part of a minimal free resolution means its matrices with only the degree-one terms retained, assigning the generators in homological degree i radical degree i. Minimal resolutions are unique up to free isomorphisms, whose constant terms identify these linear parts. Suppose M has a minimal
resolution whose exact linear part resolves an indecomposable module N,
and suppose M is gradable. Then M is isomorphic to N up to shifting
the grading.

Here is the supplied mechanism. Choose a minimal graded resolution of
M. Assign each free generator the offset

    its internal degree minus its homological index.

Every linear matrix entry preserves the offset. Hence the linear part
splits into offset strands. Exactness makes the zeroth homology of each
strand a direct summand of N. A strand with zero zeroth homology must
be zero: a nonzero first nonvanishing free term cannot be the image of
a minimal differential, by Nakayama. Indecomposability of N therefore
leaves only one offset. In a graded differential between generators of
that same offset, every coefficient has degree one. The entire graded
resolution is its linear part, and its cokernel is N up to shift.

For the campaign application, self-orthogonality implies rigidity, and
the existing rigidity-to-gradability theorem may be applied after
algebraic closure. Thus an absolutely indecomposable linear seed N can
be used in this argument over Q and its extensions. If N is only
indecomposable over the initial field, the conclusion must instead be
conditional on gradability over that field, or stated over an
algebraically closed field; indecomposability after extension must not
be assumed.

## 3. Offset Hilbert series for a decomposable linear part

There is a useful extension of the offset argument when the exact
linear part resolves A^p direct_sum V^q. Suppose M is gradable and
choose the graded minimal resolution as in Section 2. Let N_d be the
zeroth homology of its offset-d strand, with the common generator
degree reset to zero. Then

    direct_sum_d N_d = A^p direct_sum V^q.               (3)

Only finitely many strands occur: a nonzero strand must have nonzero
zeroth homology and hence a generator in homological degree zero.
Krull--Schmidt gives nonnegative integers p_d,q_d with

    N_d is ordinarily A^(p_d) direct_sum V^(q_d),
    sum p_d=p, sum q_d=q.

The Hilbert series is still determined without choosing that ordinary
decomposition compatibly with the grading. Each N_d is generated in
degree zero over a standard graded ring, so its degree filtration is
its radical filtration; its Hilbert coefficients are its ordinary
radical-layer dimensions. Consequently

    H_(N_d)=p_d*H_A+q_d*H_V.

Taking the alternating Hilbert series of the free resolution, strand
by strand, proves

    H_M=H_A P+H_V Q,
    P=sum p_d*t^d, Q=sum q_d*t^d.                       (4)

The Laurent polynomials P,Q have nonnegative integer coefficients and
P(1)=p, Q(1)=q. Finite-strand Euler summation is justified because the
set of offsets is finite and generator degrees then tend to infinity
with the homological index.

If, in addition, every positive self-Ext of M vanishes, write

    T(t)=(1+t)P(t)+2Q(t).

The existing graded Euler identity and (1),(4) give

    H_End(M)=4t^2 C(t)(1+3t)T(t)T(t^(-1))/(1+t)^2.      (5)

Since C(-1) and 1+3(-1) are both nonzero, Laurent-polynomiality forces
T to be divisible by 1+t. Put T=(1+t)S, where S is an integer Laurent
polynomial. Then

    Q(-1)=0, hence q is even,
    H_End(M)=4t C(t)(1+3t)S(t)S(t^(-1)).                (6)

The coefficients of the last expression must be nonnegative and its
degree-zero coefficient must be positive. In particular S cannot be a
monomial. No nonnegativity assertion about S itself is made.

This reproduces a parity constraint under the stated exact-linear-part
assumption. It is not promoted as a newly open branch closed: if the
normalized positive associated graded pair is literally (R,A^p plus
V^q), the stronger first-Ext bound in [the filtered mixed calculation](2026-10-27-162644-positive-filtered-mixed-obstruction.md) already rules out
rigidity for every p,q. The offset calculation is useful for identifying
which data a different linear-part construction must preserve.

## 4. A reusable extension mechanism

The graded Euler and rigidity inputs are the previously recorded [Euler theorem](2026-10-27-111719-graded-euler-bounds.md) and [rigidity-to-gradability source](2026-10-27-144638-graded-flat-descent-of-arc.md), at their existing statuses.

Root supplied the following next application of Section 2. Any nonzero
graded degree-zero extension

    0 -> V -> E -> A -> 0                               (7)

is an indecomposable linear seed of width at most four. Its degree-zero
endomorphisms preserve V because Hom_gr(V,A)=0. The induced scalars on
V and A must agree, since they preserve the nonzero extension class.
The kernel consists of Hom_gr(A,V), with square zero. Therefore
End_gr(E) is local, and E is ordinarily indecomposable because it is
generated in degree zero. A graded horseshoe resolution has all ith
generators in degree i, so it is minimal and linear.

This mechanism does not require scalar endomorphism algebras at the
endpoints. If X,Y have local degree-zero endomorphism algebras and
Hom_gr(Y,X)=0, every idempotent of End_gr(E) for a nonsplit extension
0->Y->E->X->0 induces idempotents on X,Y. Each is zero or one. Mixed
choices would make the extension class zero, so only (0,0) and (1,1)
occur. The kernel Hom_gr(X,Y) has square zero. Thus End_gr(E) has no
nontrivial idempotent and is local. When the endpoints are generated in
degree zero and linear, E has those properties as well. Absolute
indecomposability is needed if gradability is obtained only after field
extension.

The width exclusion is elementary: for a nonzero graded module generated
in degree zero, of maximum degree w smaller than the ring's maximum
degree s, the rational Euler expression

    H_E(t)H_E(t^(-1))/H_R(t^(-1))

has smallest exponent s-w>0. If all positive self-Ext vanished, this
would be H_End(E), contradicting its identity in degree zero. Thus
E in (7) cannot be self-orthogonal. Section 2 consequently excludes an
ARC witness among all modules having this indecomposable E as their
exact linear part, without calculating E's full Ext profile.

## 5. Arbitrary multiplicities and the 18-arrow matrix description

Choose a basis xi_1,...,xi_18 of Ext_gr^1(A,V). A graded extension

    0 -> V^q -> E_X -> A^p -> 0                         (8)

is specified by matrices X_i:k^p->k^q, one for each basis vector.
Regard (X_1,...,X_18) as a representation of the quiver with two
vertices and eighteen parallel arrows from the p-space to the q-space.

Every degree-zero endomorphism of E_X preserves V^q, again because
Hom_gr(V^q,A^p)=0. Its induced matrices a on k^p and b on k^q satisfy

    b X_i=X_i a for i=1,...,18.                         (9)

Conversely a pair (a,b) satisfying (9) lifts to an endomorphism of the
extension: equality of its pushout and pullback extension classes is
exactly the lifting condition. The resulting exact sequence of algebras is

    0 -> Hom_gr(A^p,V^q) -> End_gr(E_X)
      -> End(X_1,...,X_18) -> 0,                       (10)

and the first ideal has square zero. Its dimension is 2pq. Thus an
indecomposable quiver representation gives local End_gr(E_X), and hence
an ordinary indecomposable E_X. An absolutely indecomposable quiver
representation gives absolute indecomposability here.

Every E_X is generated in degree zero, has a linear resolution, and has
Hilbert polynomial pH_A+qH_V. Its maximum degree is at most four,
strictly smaller than the ring degree five. The mechanism in Section 4
therefore excludes ARC for every module with exact linear part E_X
whenever the representation is absolutely indecomposable. This covers
arbitrary multiplicities and matrices satisfying the stated
indecomposability condition, without a finite-size bound.

The eighteen basis classes can be made concrete using the existing nine
classes C_1,...,C_9 over R_A and the two top maps B->L, 1->e_j:

    xi_(i,j)=C_i tensor e_j,  1<=i<=9, 1<=j<=2.

Their independence follows from the exact cross-Ext formula in
[the filtered mixed calculation](2026-10-27-162644-positive-filtered-mixed-obstruction.md): the eight D-free first-Ext classes contribute sixteen
top classes, while the torsion block contributes the remaining two.
These representatives retain the existing C_i formulas; no new chain
comparison calculation is needed to form the extensions by pushout.

For an explicit family over Q of every size n>=1, set p=q=n. Give three
of the eighteen arrows the matrices

    I_n, J_n, diag(1,2,...,n),

where J_n is a single nilpotent Jordan block, and set the remaining
arrows to zero. The identity arrow makes a=b in (9); commuting with the
diagonal matrix makes a diagonal, and commuting with J_n makes all its
diagonal entries equal. Thus the representation endomorphism algebra
is k and remains so after every characteristic-zero field extension.

For these choices E_n has

    dim E_n=192n,
    dim top E_n=6n,
    beta_i(E_n)=(4i+6)n,
    End_gr(E_n)/(its square-zero ideal)=k,
    dim of that ideal=2n^2.

These are exact linear, absolutely indecomposable seeds, constructed
from genuine degree-zero cross extensions. Every ARC candidate whose
exact linear part is one of them is excluded by the supplied root
lemma and the width argument. They are not counterexamples or merely
formal matrix solutions: extension (8) is an ordinary module obtained
from the specified Ext class, and the horseshoe construction gives its
exact linear resolution in every degree.

## Canonical implications and scope

The original shifted A^p plus V^q family was already excluded under
positive filtration by the earlier first-Ext bounds. The new reusable
mechanism handles changed, indecomposable linear associated graded
modules, including the genuine degree-zero extensions (8). Its
indecomposability and width replace a fresh Ext calculation for each
new seed.

It does not cover arbitrary bidirectional degree-zero couplings, an
inexact linear part, or an associated graded module whose support reaches
the ring's full degree. Nor does it classify arbitrary graded modules
over R. For a positive conclusion about arbitrary filtered deformations,
one must retain the exact-linear-part hypothesis stated in Section 2;
it is not inferred merely from having similar dimensions or a partial
linear resolution.
