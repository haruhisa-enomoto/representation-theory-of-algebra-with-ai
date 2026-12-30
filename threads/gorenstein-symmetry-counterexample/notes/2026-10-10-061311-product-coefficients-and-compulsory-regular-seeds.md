# Product coefficients cannot supply a derived finite-side return

Date: 2026-10-10T06:13:11+09:00
Agent: /root (recording)
Constructing agent: /root/adjoint_construction
Status: proved/agent; not independently audited or owner-checked.
The Kronecker choice was proposed jointly with /root; all proofs below
are constructing-agent developments. No computation is used.

## 1. Scope and conclusion

Take the [ordinary nonsplit A2 attachment](2026-10-10-060119-nonsplit-a2-attachment-and-complete-forward-seeds.md)
with input A,B0,M0,L0,g.
Its actual return is K=(DkL0⊗_(B0)M0)[2]. The complete forward
seed theorem says that finite right regular injective dimension
is equivalent to K-mortality of

    E_L=Cone(DkL0⊗_(B0)L0→DkA),
    E_mid=DkL0⊗_(B0)Cone(M0⊗_A DkL0→DkB0),
    E_g=DkCone(g),

where the middle map is g followed by the actual evaluation.
All columns are retained; these are not just numerical tests.

Suppose now

    B0=A⊗Lambda,             L0=A⊗DkV,                (1)

where Lambda is a split finite-dimensional finite-global-dimension
algebra and V is an ordinary finite right Lambda-module. The ordinary
(B0,A)-bimodule M0 and map g:M0→L0 are arbitrary. They need not
be tensor products.

If K is nonnilpotent and the right regular dimension is finite,
then V is a projective exceptional module. In particular its
derived tensor does not retain a multi-term coefficient complex.
For a basic Lambda, V=eLambda with e primitive and eLambda e=k,
and

    K=DkA⊗_A(eM0)[2].                                (2)

Here eM0 is an ordinary A-bimodule. A nonzero return of form (2)
cannot induce zero on K0(Perf A). Therefore the product class (1)
has no nonnilpotent zero-K0 return with finite right dimension.

This does not exclude non-product L0, does not classify the ordinary
bimodule returns (2), and does not assert that the P1 selector has
globally zero K0 action. Its cataloged zero Euler computation is
only on its encoded witness ray.

## 2. The upper seed forces exceptionality

Write U=DkL0⊗_(B0)−. Tensor factorization gives

    U L0=DkA⊗(V⊗_Lambda DkV),
    E_L=DkA⊗Cone(V⊗_Lambda DkV→k).                   (3)

The scalar map is dual to the actual unit
k→RHom_Lambda(V,V), under

    V⊗_Lambda DkV=Dk RHom_Lambda(V,V).

A nonzero bounded scalar complex contains a shifted k summand.
Thus, if the scalar cone in (3) is nonzero, E_L generates Perf(A).
Its mortality would force K nilpotent. For the branch in Section1,
the cone must vanish, so V is exceptional via its actual unit.
In particular V is nonzero and indecomposable.

## 3. Higher Serre cohomology supplies a compulsory middle seed

Assume V exceptional, so the actual identification U L0≅DkA
from (3) is available. The map defining E_mid factors through

    U M0⊗_A DkL0
      --U(g)⊗1--> U L0⊗_A DkL0
      --U(evaluation)--> U(DkB0).                     (4)

Under (1) and exceptionality, the second arrow has the form

    nu_A²(A)⊗t_V : nu_A²(A)⊗V
                    →nu_A²(A)⊗nu_Lambda(V),          (5)

for the actual scalar evaluation map t_V:V→nu_Lambda(V).
Here nu_Lambda is the right Serre functor V⊗_Lambda DkLambda.
Only the fact that this is a scalar map out of the ordinary V
is needed below; no choice of its cone or replacement by an Euler
class is being made.

Restrict (4)--(5) to any right Lambda vertex j. This restriction
is exact. In D(k), the ordinary vector space Ve_j is concentrated
in degree0. Every component of its map to a cohomology summand
of (nu_Lambda V)e_j in a different degree is zero. Splitting the
bounded scalar target complex over k, all such target summands
therefore split off the cone of the COMPOSITE (4), irrespective
of the first map or of g.

Consequently, if H^q(nu_Lambda V)e_j≠0 for any q≠0, the middle
seed contains a nonzero shifted copy of nu_A²(A) as a direct
summand. Its mortality forces K nilpotent. Thus the nonnilpotent
finite-right branch requires

    H^q(nu_Lambda V)=0 for every q≠0.                 (6)

For an ordinary right module V over a finite-global-dimension
algebra,

    nu_Lambda V = Dk RHom_Lambda(V,Lambda).

If pd V=d>0, then Ext^d(V,Lambda)≠0. For completeness, let
P_d→P_(d-1) be the last nonzero differential of a minimal
projective resolution. If its Hom into Lambda were surjective,
every component of an embedding P_d→Lambda^m would extend through
P_(d-1). Taking the direct sum and then a retraction Lambda^m→P_d
would make this last differential split injective. That contradicts
minimality. Hence the top Ext is nonzero.

It follows that (6) forces V projective. This proves the main
claim, for every ordinary M0,g and without a hereditary hypothesis.

The mechanism is stronger than an outside-support condition:
even when V and its Serre image have full vertex support, the
wrong cohomological degrees in the scalar Serre image supply a
complete regular seed which the map (4) cannot reach.

## 4. Projective coefficients and the zero-K0 boundary

For basic Lambda, a projective exceptional V is eLambda for a
primitive idempotent e with eLambda e=k. Then

    U=DkA⊗_A e(-),

which gives (2). If K induces the zero map on K0(Perf A),
invertibility of the Serre matrix implies that every ordinary
left A-module (eM0)e_i has class zero. Its composition-factor
multiplicities are nonnegative, so it is zero. This gives eM0=0
and K=0. Positivity is used only for these ordinary modules,
not for arbitrary perfect complexes.

There is an additional support restriction, if desired. The scalar
map t_V:eLambda→Dk(Lambda e) in (5) has image the simple S_e.
Indeed at vertex e it is the nonzero pairing on eLambda e=k;
at another vertex j the pairing multiplies eLambda e_j with
e_jLambda e into the radical of eLambda e, which is zero.
Any nonzero component of the injective Dk(Lambda e) outside e
would consequently be a further direct target summand after
vertex restriction, and force K nilpotent. Thus the nonnilpotent
finite-right branch also requires Lambda e=ke: e is a source
vertex in the ordinary bound-quiver convention. This refinement
is not needed for (2) or the zero-K0 conclusion.

## 5. Explicit Kronecker matrices and their actual homotopy

The smallest changed coefficient considered was the right
injective V of dimension(2,1) over the two-arrow Kronecker
algebra Lambda. In traversal order its arrows a,b go0→1.
Their actions on V are the two coordinate functionals.

Its right-projective resolution is

    0→P1³ --d_V--> P0²→V→0,

where, after tensoring with a left module M0 having components
T at0 and Z at1 and arrow maps a,b:Z→T, the differential is

    d_V(z1,z2,z3)=(b z2+a z3, a z1−b z3).            (7)

This convention is compatible with traversal-order right modules;
the arrows of a left representation act from1 to0.
Here L0=A⊗DkV has components A²,A with arrows the two inclusions.
An actual bimodule map g:M0→L0 is exactly maps

    g0=(p,q):T→A²,             g1:Z→A,

satisfying

    pa=g1,     qa=0,     pb=0,     qb=g1.             (8)

In the right sink column, the scalar Serre complex is k³[1].
The map defining E_mid, before cancelling (7), is

    [Z³ --d_V--> T²] → A³[1]

given in degree -1 by g1³. It is actually null-homotopic:

    h(t1,t2)=(p t2,q t1,p t1),
    h d_V=(g1 z1,g1 z2,g1 z3),                       (9)

using (8). After restoring the two A-Serre tensor factors, this
column of E_mid splits off nu_A²(A)³[1], a generator. Thus this
full-support nonprojective exceptional coefficient is excluded
for EVERY M0,g by an actual homotopy, not by its dimension vector.

## 6. A positive two-term encoder retained from the closed coefficient

The same matrices give a concrete reusable encoding. For any
ordinary A-bimodule map d:X→Y set

    Z=X⊕Y,         T=X⊕Y⊕Y,
    a(x,y)=(x,y,0),
    b(x,y)=(0,dx,y).                                  (10)

In (7), the identity blocks cancel and the single remaining
differential is d:X→Y. In detail, the remaining source is the
X component of z2, and the remaining target is the Y component
in the first T factor. The other five components are paired by
identity maps. Hence

    U M0=nu_A Cone(d),
    K=nu_A Cone(d)[2].                                (11)

The actual g equations reduce to a bimodule map q:Y→A with qd=0:

    g1(x,y)=q y,
    g0(x,y,z)=(q y,q z).                              (12)

Thus (10) realizes any two-term complex with its differential,
and (12) identifies the extra endpoint-map datum needed by the
ordinary attachment. Nevertheless (9) applies, so the construction
has a finite right regular side only when K is nilpotent.

This positive map-level encoding is retained as an ingredient;
it is not an open GSC candidate. To remove the proved obstruction,
the next coefficient must have genuinely coupled B0 and A actions
on L0, so that U L0 and the middle evaluation no longer reduce
to a scalar exceptional endomorphism complex and scalar Serre map.

## Canonical implications

All ordinary product coefficients with nonprojective V are excluded
from a nonnilpotent finite right side. Only source-projective V can
remain; those give a Serre twist of an ordinary bimodule and cannot
produce a nonzero zero-K0 return. This does not classify every remaining
ordinary bimodule, or assert global zero K0 action for P1. Genuinely
coupled B0 and A actions on L0 remain outside the obstruction.
