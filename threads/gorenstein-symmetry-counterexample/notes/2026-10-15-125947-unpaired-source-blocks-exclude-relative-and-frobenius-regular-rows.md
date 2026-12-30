# Unpaired source blocks exclude relative and Frobenius regular rows

Date: 2026-10-15T12:59:47+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: three extensions of the actual source-kernel obstruction, over arbitrary
fields and for every compatible top correction and primitive lift.

## 1. Setup and the simultaneous unpaired projection

Use the square-left-core setting of claim134:

    S=k(0 --a_0,...,a_(m-1)-->1 --b-->0)/(ba_i), m>=3,
    im h=k a_(m-1)b, K=ker h, A=[[S,S],[M,S]],
    right a_0:Ke_0->Ke_1 invertible, bK!=0,
    H=Ke_0, U=e_0H, V=e_1H, W=ker(b:U->V),
    left a_0:V->W invertible.

Identify W with V. Write A_i for the left forward operators and T_i for
the right forward operators on V; A_0=T_0=1. Operators from opposite
sides commute. The notation bar V denotes the upper inflation of the
actual negative right row e_1K. Write Q_i=e_iA and P_i=f_iA.

The [unpaired-row theorem](2026-10-15-120423-an-unpaired-pencil-exposes-the-negative-row-and-forces-a-pd-gap.md)
exhibits bar V as a direct summand of Omega_A^2 D(Ae_1). Thus infinite
pd of bar V forces id(_A A)=infinity. Claim131 already gives
id(A_A)=infinity throughout this setting.

Let N be an upper module on two copies of a vector space S_N of dimension
s, with a_0=1, b=0 and forward operators L_i. The
[third-kernel projection](2026-10-15-123254-unpaired-intertwiners-return-the-negative-row-in-third-source-kernels.md)
does not require L_(m-1) to be invertible. Its minimal cover contains
P_1^s blocks with generators

    F_i=(c_i 1_s-c_0 L_i^t, -tau_i),  1<=i<m.          (1)

These blocks can be selected simultaneously. In the preceding P_0^s
coordinates, the c_i coefficients of (1) are independent modulo the
radical of the second kernel. A lower-vertex-0 element of that kernel
has zero P_0-top coefficient; its radical multiples cannot supply a
c_i coefficient. An upper element can contribute an ordinary P_0 path
only through xg=c_(m-1)d, and cannot supply c_i either. Complete the
other top representatives with all selected c_i coefficients zero.

For every unpaired j, 1<=j<m-1, projection of Omega^3 N to its selected
P_1^s block lands in (bar V)^s. The cover-top coefficients vanish by
minimality. Its ordinary d coefficients must vanish because only that
block supplies the selected c_jd coefficients. The possible contribution
xg=c_(m-1)d is paired, so it does not interfere. This proves the
simultaneous A-linear projections

    pi_j:Omega^3 N -> (bar V)^s,  1<=j<m-1.            (2)

Identify the negative coordinates of a selected block with Hom_k(S_N,V).
Its differential is the A-linear operator

    Delta_i(C)=A_i C-C L_i.                            (3)

Consequently any tuple (C_i) with sum_i Delta_i(C_i)=0 is an actual
third-kernel cycle supported in these negative coordinates. Right arrows
act by postcomposition on V. The multiplicity space S_N has no right
action in this cover. All arguments below use this distinction.

## 2. A right direct summand is enough for the intertwiner return

Let X be a nonzero actual right direct summand of V, stable under some
unpaired left A_j. Suppose

    minpoly(T_j|X)(A_j|X)=0.                           (4)

Then bar X is a direct summand of Omega_A^3 bar X.

Indeed, use N=bar X and L_i=T_i|X. If p=minpoly(L_j), choose a largest
invariant-factor summand Z of S_N with cyclic generator u and a
k[L_j]-stable complement Z'. For x in X define C_x:S_N->X inside V by

    C_x(f(L_j)u)=f(A_j)x,  C_x|Z'=0.                   (5)

Condition (4) makes this well defined. It intertwines L_j and A_j,
so its selected negative vector is a cycle. The maps x->C_x commute
with every right arrow. Compose pi_j with evaluation at u and any
right-module retraction V->X. The resulting A-linear map retracts (5).
The retraction need not commute with A_j.

Thus pd bar X=infinity. Since bar X splits from bar V, both regular
injective dimensions of A are infinite. This strictly extends the
whole-row minimal-polynomial test: (4) need hold only on X.

## 3. An invertible unpaired difference needs no paired invertibility

Suppose Delta_j in (3) is invertible for an unpaired j, and some L_k
with k!=j, 1<=k<m, is nonscalar. Then bar V is a direct summand of
Omega_A^3 N, with no condition on L_(m-1).

Choose a basis of S_N in which L_k has a nonzero off-diagonal coefficient.
Equivalently, choose a covector lambda and a basis vector u with

    lambda(u)=0, lambda(L_k u)=c!=0.                   (6)

Every nonscalar operator admits such a choice: some vector u has
L_k u outside its span. For v in V put C_v(z)=lambda(z)v and use the
two negative blocks

    block k: C_v,   block j: -Delta_j^(-1)Delta_k(C_v). (7)

Their differentials cancel. They define an A-linear section candidate
V->Omega^3 N. On an arbitrary third-kernel element, project by pi_j,
apply Delta_j, evaluate at u, and multiply by c^(-1). On (7) this gives

    -Delta_k(C_v)(u)= -A_k lambda(u)v+lambda(L_k u)v=cv.

Thus this map retracts (7). The k block may be paired: only the j block
is used for the projection in (2), so singular paired source action
causes no difficulty.

Apply this to N=bar V. If any unpaired

    D_j=A_j tensor 1_n-1_V tensor T_j^t, n=dim V,       (8)

is invertible, then either another T_k is nonscalar and the displayed
return applies, or every other T_k is scalar. In the latter case all
right T_i commute, and the
[commuting-row theorem](2026-10-15-121358-third-source-kernels-split-and-close-the-invertible-paired-action.md)
already forces pd bar V=infinity. Hence an invertible unpaired D_j
always excludes a finite regular side. Paired right invertibility is
needed only for the older criterion using the paired block D_(m-1).

## 4. Free rows over a split local Frobenius coefficient also return

Assume m>=4. Let Lambda be a split local Frobenius k-algebra of dimension
d. Suppose that, as an actual right row,

    V=Lambda^t, t>=1, and T_i is right multiplication by u_i in Lambda,
    u_1,...,u_(m-2) generate Lambda as a unital k-algebra.               (9)

The paired u_(m-1) may be arbitrary in Lambda. Each left A_i commutes
with the unpaired generators, so it is right Lambda-linear. No
nilpotence, mutual commutativity or radical condition is imposed on
these left operators. Then bar V is a summand of Omega^3 bar V.

First assume d>=2. Put n=dt and ell=m-2. Use only the unpaired negative blocks. Their map
is a map of free right Lambda-modules

    F=[D_1,...,D_ell]: V^(ell n) -> V^n,
    Lambda^(ell tn) -> Lambda^(tn).                    (10)

Every vector in ker F is an actual third-kernel cycle. Conversely,
the simultaneous projections (2) give an A-linear map from the entire
third kernel to the domain in (10), equal to the identity on those
negative cycles. It suffices to exhibit V as a direct summand of
ker F which is also split in that domain.

Reduce (10) modulo J=rad Lambda and let a be its k-rank. Write

    q=tn-a.                                           (11)

Let B_i be the t-by-t matrices induced by A_i on V/VJ. The reduced
map is the sum of C->B_i C-C T_i on Hom_k(V,k^t). Under the trace
pairing with Hom_k(k^t,V), its cokernel is dual to the simultaneous
intertwiner space

    { Z:k^t->V : T_i Z=Z B_i for every unpaired i }.    (12)

Give k^t the right action of the free algebra on ell generators
specified by the B_i. Because the u_i generate Lambda, every map in
(12) factors through its largest quotient Y on which that free-algebra
action factors through Lambda. Thus (12) is Hom_Lambda(Y,Lambda^t),
where dim Y<=t. The Frobenius right-module isomorphism
Lambda_Lambda isomorphic to D(_Lambda Lambda) gives

    q=dim Hom_Lambda(Y,Lambda^t)=t dim Y<=t^2.           (13)

Perform Gaussian elimination over the local ring Lambda on the a
unit pivots. This changes source and target by Lambda-linear
automorphisms and leaves an identity block plus a matrix

    F_min:Lambda^p -> Lambda^q,
    p=ell tn-a=(ell-1)tn+q,                            (14)

all of whose entries lie in J. Restrict F_min to the k-span of the
standard source generators. Its image lies in J^q, of dimension
(d-1)q. Therefore its kernel contains a k-subspace of dimension at
least

    w=p-(d-1)q
     =(ell-1)dt^2-(d-2)q
     >=((ell-2)d+2)t^2 >=2t^2.                         (15)

Choose a k-basis of this subspace and extend it to a basis of k^p.
The same scalar basis change is a Lambda-linear automorphism of
Lambda^p. Since F_min is right Lambda-linear, these w zero columns
supply a copy of Lambda^w in ker F_min, split already in its source.
Transport it back through the unit eliminations. As w>=t, this
contains V=Lambda^t as an ambient direct summand in (10).

Its inclusion into Omega^3 bar V and a Lambda-linear ambient
retraction composed with (2) are A-linear: all actual right operators,
including the paired one, are right multiplications from Lambda.
This proves the asserted source return and both regular infinities.
For Lambda=k, the same map (10) is a k-linear map from dimension
ell t^2 to dimension t^2. Its kernel has dimension at least
(ell-1)t^2>=t, and every right arrow acts by a scalar. A k-linear
ambient retraction therefore gives the same source return directly.

## 5. Consequences for the proposed replacements

The first dimension56 model uses a four-dimensional coefficient Lambda
with basis e_0,e_1,x,a, where x is a loop at 0, a:0->1 and x^2=xa=0.
It has V=Lambda, left operators A_1=L_a, A_2=L_(e_0), A_3=L_x, and
right operators T_1=R_(e_0), T_2=s 1+R_a, T_3=R_x. Its reverse image
is span(e_1,x,a). The actual right summand X=e_0 Lambda=span(e_0,x,a)
is A_1-stable with A_1|X=0. The restriction T_1|X has minimal polynomial
t(t-1), which annihilates zero. Section 2 closes the entire family,
for every scalar s, field, top correction and compatible lift.

A proposed quantum replacement uses the local four-dimensional algebra

    Lambda=k<x,y>/(x^2,y^2,yx-qxy), q!=0,
    A_1=L_(x+y), A_2=L_y, A_3=L_(xy),
    T_1=R_y, T_2=1+R_x, T_3=R_(xy).                   (16)

Here D_2 is invertible: it is minus the identity plus a sum of commuting
nilpotent operators. The other operator T_3 is nonzero and nonscalar.
Section 3 already gives the source return. No resolution computation
is needed to exclude (16).

Removing this unit shift and using V=Lambda^t with arbitrary
noncommuting left matrices does not supply an escape when two unpaired
right arrows generate Lambda. Section 4 applies in every multiplicity.
In particular the proposed exterior-algebra rank-three replacement is
excluded before constructing its ordinary presentation. Increasing
left Jordan lengths alone cannot make its source perfect.

The dimension56 scratch calculation over GF(5) first found a third
source return; its subsequent finite prefix stopped at a dimension cap.
Neither observation is used as permanent proof evidence. All exclusions
above follow from the written sections and retractions. No data/ file
was produced.

## Canonical implications

Strengthen claim134 by the relative direct-summand test, remove paired
invertibility from its unpaired difference-block exclusion, and add
the free split-local-Frobenius coefficient exclusion (9). The first
dimension56 family and both proposed local-coefficient replacements
are closed. These criteria must also be applied after allowed arrow
changes. No finite regular side or GSC counterexample is established.
