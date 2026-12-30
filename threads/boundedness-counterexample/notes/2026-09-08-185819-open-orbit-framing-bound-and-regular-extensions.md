# Open-orbit framing bounds and regular one-point extensions

Date: 2026-09-08T18:58:19+09:00
Agent: codex /root; open-orbit and local framing proofs by /root, independently audited by /root/gsc_n2; nonlocal and higher-degree extension and quantum classification by /root/phantom_presilting, audited by /root; regular transpose by /root/boundedness_construction, audited by /root and /root/phantom_presilting
Status: proved/agent

The summand bound below applies to one-point extensions of self-injective
algebras under a stable duality condition on the old restriction. It yields
Boundedness for all one-point extensions of symmetric periodic complex
algebras, and for all regular one-point extensions of quantum-exterior
complex algebras. These are proper algebra classes. The classical
Boundedness Conjecture remains open, and novelty has not been checked.

## Statement over C

Let A be any finite-dimensional self-injective C-algebra, let R be any
finite-dimensional right A-module, and let B=A[R] be the split one-point
extension with new-source projective (C,R,id). Put n=|A|, the number of
isomorphism classes of simple A-modules. Write a finite B-module as

    X=(V,N,f),   f:V tensor_C R -> N,   d=dim_C V,
    N=Q direct-sum N0,

where Q is projective and N0 has no projective summands.

If tau N0 is stably isomorphic to N0 and

    Ext_B^1(X,X)=Ext_B^2(X,X)=0,

then |X|<=n+1. Locality of A is unnecessary. No periodicity, rigidity,
self-Ext, or tau hypothesis is imposed on R, and R may have projective
summands.

More generally, let m>=1 and put F_m=tau Omega^{m-1}, an autoequivalence
of the stable category of A. The same conclusion follows from

    F_m N0 ~= N0 stably,
    Ext_B^1(X,X)=Ext_B^m(X,X)=Ext_B^{m+1}(X,X)=0.

The preceding statement is the case m=1. Here |X| counts distinct
indecomposable direct-summand types, without multiplicity.

## Stable splitting and type partition

The triangular long exact sequence gives an isomorphism

    f0^*:Ext_A^m(N0,N0) -> Ext_A^m(R^d,N0),

where f0 is the N0 component of f. The projective/injective summand Q
contributes no positive Ext in either variable. Auslander--Reiten
duality, with dimension shifting in the first variable, gives naturally

    D Ext_A^m(U,W) ~= underline Hom_A(W,F_m U).

Thus postcomposition with F_m f0 is surjective from
underline Hom(N0,F_m(R^d)) to underline Hom(N0,F_m N0).
Lift a stable isomorphism N0->F_m N0. This gives a stable right inverse
of F_m f0 and hence of f0. A map N0->N0 factoring through a projective
belongs to rad End_A(N0), since N0 has no projective direct summand.
Therefore a stable right inverse becomes an actual right inverse after
multiplication by a unit of End_A(N0). We obtain

    R^d ~= N0 direct-sum K,

with f0 the split projection. The displayed Ext isomorphism implies
Ext_A^m(K,N0)=0.

This last equality forces disjoint indecomposable type supports, without
any assumption on the types in R. Indeed,

    D Ext_A^m(K,N0)
      ~= underline Hom_A(N0,F_m K)
      ~= underline Hom_A(F_m^{-1}N0,K)
      ~= underline Hom_A(N0,K).

A common nonprojective indecomposable summand of N0 and K would give a
nonzero stable identity in the last space. This is impossible. Projective
types can occur only in K, because N0 has no projective summands.

Write R as the direct sum of its isotypic components, and let J be the
set of types occurring in N0. Then

    R=R_J direct-sum R_L,
    N0 ~= R_J^d,   K ~= R_L^d.

In particular every type with multiplicity r in R has multiplicity either
d*r or zero in N0. The multiplicities remain uniform in the nonlocal case.
This is a Krull--Schmidt consequence, independent of the number of simple
A-modules. Notice that no claim that each individual summand is fixed by
F_m, or has nonzero m-th self-Ext, was needed: the stable-Hom argument
handles permutations of the summands as well.

## Normal form and the endomorphism-ring bound

The split epimorphism f0 restricted to the original R_J^d summand is an
isomorphism: reduce in the additive category add(R) modulo its radical,
where all cross-type maps vanish and each J block is a square surjective
matrix. Normalize this isomorphism by a target automorphism of N0.
A further target automorphism of Q direct-sum N0 kills the Q component
of f on R_J^d. We reach the normal form

    f|R_J^d=(0,id),    f|R_L^d=(g,h),
    g:R_L^d->Q,        h:R_L^d->R_J^d.

This step does not use an arbitrary automorphism of the domain R^d:
such an automorphism need not come from GL(V).

Put B_L=A[R_L], Y=(V,Q,g), E=End_{B_L}(Y), and

    M=Hom_A(R_L^d,R_J^d) / {a g : a:Q->R_J^d}.

An element of E is a pair (alpha,b), with
bg=g(alpha tensor 1). Its left action on M uses alpha on R_J^d and
its right action uses alpha on R_L^d. Both preserve the quotient. Let
[h] be the class of h and let delta:E->M be its commutator map.

The normal-form block calculation gives

    0 -> coker(delta) -> Ext_B^1(X,X)
      -> Ext_{B_L}^1(Y,Y) -> 0.

For clarity, after eliminating the Hom blocks on R_J^d, the map whose
cokernel is Ext_B^1(X,X) is

    (alpha,b,a) |->
      (b g-g alpha_L, a g+alpha_J h-h alpha_L).

That it computes all of Ext_B^1 follows because f0 splits, making
Ext_A^1(N,N)->Ext_A^1(R^d,N) injective. The same block calculation gives
a surjection

    End_B(X) -> ker(delta)

with square-zero kernel {a:Q->R_J^d : a g=0}. Therefore |X| equals the
number of simple factors of ker(delta). Rigidity of X makes delta
surjective and makes Y rigid. The open-orbit character lemma proved below yields

    |X| <= number of simple factors of E = |Y|.

No step in this block argument uses locality of A or a condition on R_L.

## The old projective part finishes the bound

The module Q is injective because A is self-injective. Therefore

    I(Q)=(Hom_A(R_L,Q),Q,eval)

is an injective B_L-module. The natural map Y->I(Q) has old component
id_Q and new component the adjoint of g. Its kernel is supported on the
new vertex and is a sum of copies of the injective new simple, so it
splits off Y. The remaining summand embeds into I(Q), with cokernel also
supported on the new vertex and hence injective. Thus id_{B_L}Y<=1.

Dual Bongartz completion for a rigid module of injective dimension at
most one gives |Y|<=|B_L|=n+1. This proves the asserted bound on |X|.
If d=0, the stable-splitting step directly forces N0=0 and |X|<=n.
The zero module N0 causes no exception, and R=0 is also allowed.

## Exact form when the old projective part is zero

If Q=0 and d>0, the argument gives more than the rank bound. In this
case E=End_C(V), M=Hom_A(R_L^d,R_J^d), and delta is a commutator map.
Its identity is in the kernel. If Hom_A(R_L,R_J) were nonzero, then

    dim M=d^2 dim Hom_A(R_L,R_J)>=d^2,

whereas the image of delta has dimension at most d^2-1. Rigidity rules
this out. Therefore Hom_A(R_L,R_J)=0, h=0, and

    X ~= (C,R_J,projection R->R_J)^d.

Thus even over a nonlocal base, such a module with no old projective
summand is isotypic. What fails outside the local case is the conclusion
that J must be all or empty: proper Hom-orthogonal type partitions may
exist. Over a local algebra every two nonzero modules have a nonzero
map, recovering precisely the earlier P^d-or-S^d conclusion.

For the pure framed module X_J=(C,R_J,projection), the triangular
sequence also gives

    Ext_B^1(X_J,X_J) ~= Hom_A(R_L,R_J),
    Ext_B^{r+1}(X_J,X_J) ~= Ext_A^r(R_L,R_J), r>=1.

Consequently X_J is self-orthogonal exactly when
Ext_A^r(R_L,R_J)=0 for all r>=0. This characterizes the remaining
nonlocal pure-framing possibility without a classification of A.

## Symmetric periodic corollary

If A is symmetric, then tau=Omega^2 in its stable category. Hence
F_m=Omega^{m+1}. If the nonprojective old restriction N0 is Omega-periodic
of finite period p, choose m>=1 with p dividing m+1. Every self-orthogonal
X then meets the theorem's hypotheses and satisfies |X|<=|A|+1,
for arbitrary R.

Consequently, if A is a finite-dimensional symmetric C-algebra for which
every finite module is Omega-periodic in the stable category, every
one-point extension A[R] satisfies the Boundedness Conjecture, for every
finite R. In particular this applies if A is periodic as an A-bimodule:
a bimodule period induces a period of the stable syzygy functor.

The more general F_m condition alone already supplies the needed type
partition. One must not add an unnecessary hypothesis about positive
self-Ext of every individual summand of N0, nor infer that those summands
are individually F_m-fixed.


## Open-orbit character lemma

Let k be algebraically closed, E a finite-dimensional unital k-algebra,
C a finite-dimensional unital E-bimodule, and h in C. Put

    delta_h(a)=a h-h a, F=ker(delta_h).

Suppose delta_h:E->C is onto. Then the number s(F) of simple
F-modules is at most s(E).

### Proof

The group G=E^times acts on C by g.h=g h g^(-1). Its derivative at h
is delta_h, up to sign. Since G and C are smooth and the derivative
is onto, the orbit O=G.h is open in the affine space C. Its stabilizer
is exactly H=F^times. Indeed an E-invertible element commuting with h
has inverse commuting with h, so the group-theoretic stabilizer and
the unit group of F agree. H is smooth and connected, being a nonempty
open subset of the vector space F. Thus G->O is a smooth H-torsor;
there is no hidden inseparability assumption in positive characteristic.

Every line bundle on O is trivial. To see this without assuming O is
affine, represent the line bundle by a Cartier divisor on the regular
integral variety O. Take the closures of its finitely many codimension-one
components in C. This extends it to a Weil divisor on affine space,
which is principal because its coordinate ring is a UFD. Restriction
to O makes the original line bundle principal as well.

Let chi:H->G_m be an algebraic character. The associated line bundle
G times^H k_chi over O is therefore trivial. Pull a nowhere-vanishing
section back to G and express it in the natural trivialization there.
This gives an invertible regular function u on G satisfying

    u(g h')=chi(h')^(+/-1) u(g).

Every invertible regular function on G is a scalar times a character.
For a direct verification, choose vector-space coordinates splitting
E->E/rad E, and write

    E/rad E = product_i M_(n_i)(k).

The coordinate ring of G is the polynomial ring on E localized at the
product of the generic determinant polynomials on these matrix blocks.
The determinants are its distinct irreducible factors, so the units
are exactly constants times integral powers of those determinants.
Each determinant composed with E->E/rad E is multiplicative on G.

After normalization at 1, u or its inverse consequently supplies a
character of G restricting to chi. Thus restriction of character groups

    X(G) -> X(H)

is onto. These groups have ranks s(E) and s(F), respectively, by the
same determinant description. Hence s(F)<=s(E). QED.

The argument applies to any finite bimodule C, not only the one arising
in the one-point-extension calculation.


The associated-line-bundle step also follows from Borovoi and van Hamel,
*Extended equivariant Picard complexes and homogeneous spaces*,
[arXiv:1010.3414v3](https://arxiv.org/abs/1010.3414v3),
*Transformation Groups* 17 (2012), 51–86. The checked local source is
`references/items/arxiv/1010.3414v3/source/arxiv-source.tex`: lines
1952–1996 identify equivariant line bundles with stabilizer characters;
lines 2009–2039 identify the character complex when Pic(G)=0; line 798
identifies its first cohomology with Pic. The elementary special-case
argument above is the proof used here.

## Quantum-exterior regular extensions

Let A=C<x,y>/(x²,y²,xy+qyx), q nonzero, and let R be any finite
direct sum of regular indecomposable A-modules, of arbitrary parameters,
lengths and multiplicities. Then every self-orthogonal finite right
module over B=A[R] has at most two indecomposable types.

Fix right modules over A=C<x,y>/(x^2,y^2,xy+qyx), q nonzero. Its basis
is 1,x,y,xy. The coefficient-of-xy form is associative and nondegenerate,
so A is Frobenius. Its one-dimensional socle Cxy is essential in A_A.

If a nonprojective indecomposable M has mxy nonzero, the map A->M,
1->m, is injective: any nonzero kernel meets the essential socle and
would kill mxy. The injection splits because A is injective, contradicting
indecomposability/nonprojectivity. Thus every such M is annihilated by
rad(A)^2.

For a nonsimple indecomposable annihilated by rad(A)^2, rad M=soc M.
Indeed, a simple socle vector outside rad M splits off: choose a linear
complement containing rad M, which is a submodule since all actions land
in rad M. Choosing a vector-space complement to rad M identifies the
module with two linear maps from its top to its radical. Their common
kernel is zero and their images span the radical. Indecomposability is
exactly indecomposability of this reduced Kronecker representation.
The Kronecker classification therefore leaves the regular pairs (r,r),
the two nonregular pairs (r+1,r),(r,r+1) for r>=1, and the separate
simple module S.

Here is a precise version of the syzygy dimension calculation. Let M be
nonsimple indecomposable with top dimension a and socle dimension b.
The minimal projective cover A^a->M has kernel K of dimension3a-b.
The kernel is annihilated by rad(A)^2 and contains soc(A^a), because
soc(A)M=0. Consequently soc K=soc(A^a), of dimension a. Syzygy is an
autoequivalence on the stable category, and the kernel of a minimal cover
has no projective summand; thus K is indecomposable. If K is not simple,
rad K=soc K, so its top dimension is 2a-b. The unique exceptional
transition is a=1,b=2, where M=A/soc A and K=S.

Starting from Omega S=rad A, with pair (2,1), induction gives
Omega^t S with pair (t+1,t) for t>=1. Starting from
Omega^{-1}S=A/soc A gives the other sequence. Since each nonregular
Kronecker dimension vector has one indecomposable isomorphism class,
these exhaust the nonregular modules. A regular pair (r,r) remains
(r,r) under syzygy. Hence every syzygy of a fixed sum R of regular
modules has the same total vector-space dimension as R.

The minimal projective resolution of S has projective rank n+1 in
degree n. Applying Hom_A(-,S) kills all differentials, so

    dim Ext_A^n(S,S)=n+1, n>=1.

Stable syzygy invariance gives, for every integer t,

    Ext_A^n(Omega^t S,Omega^t S) ~= Ext_A^n(S,S).

For completeness, the triangular Ext sequence can be obtained directly
from the exact presentation for X=(V,N,f), d=dim V:

    0 -> (0,R^d) -> P^d direct-sum (0,N) -> X -> 0,

where P=(C,R,id). The old-vertex embedding preserves projective
resolutions, and Hom_B((0,U),X)=Hom_A(U,N). Hence if X is
self-orthogonal the resulting long exact sequence gives

    Ext_A^n(N,N) ~= Ext_A^n(R^d,N)  for every n>=1.

The right side has dimension at most d*dim(R)*dim(N), because it is a
quotient of Hom_A(Omega^n(R^d),N). If N contains an indecomposable
Omega^t S, its self-Ext is a direct summand of Ext_A^n(N,N), so the
left dimension is at least n+1. This contradiction for large n proves
that N has only projective and regular summands.


For this calculation write R=k<x,y>/(x²,y²,yx+qxy), with q nonzero.
This replaces the parameter in the preceding convention by its inverse.

### The transpose of a regular block

For any n×n matrix H over k, let C(H) have basis u_1,...,u_n,v_1,...,v_n,
with u_i y=v_i, u_i x=-∑_j H_ij v_j, and all v_i killed by x and y.
The surjection R^n→C(H), e_i↦u_i, has kernel generated by

```text
ρ_i=e_i x+∑_j H_ij e_j y.
```

These n generators and their products ρ_i y=e_i xy form a basis of the
kernel. Thus e_i↦ρ_i gives a minimal projective presentation R^n→R^n.
Let ε_i denote the standard basis of the left dual free module. Transposing
the presentation gives the left relations

```text
x ε_j+∑_i H_ij y ε_i=0.
```

Multiplication by y shows xy ε_j=0 because q≠0. Consequently Tr(C(H)) has
left basis a_j=ε̄_j,b_j=yε̄_j, with y a_j=b_j and
x a_j=-∑_i H_ij b_i. In the right dual basis b_i*,a_i*, these become

```text
b_i* y=a_i*,       b_i* x=-∑_j H_ij a_j*,
```

so DTr(C(H))≅C(H). Whenever C(H) is indecomposable, it is therefore fixed
by τ and the almost split generator-Hom obstruction of claim 66 applies.

In particular this covers H=J_n(c) for every n≥1 and c∈k, as well as
companion matrices of powers of irreducible polynomials over nonsplitting
fields. Indecomposability follows because End_R(C(H)) has a square-zero
ideal of top-to-socle maps and quotient the centralizer of H; for these
matrices that quotient is the local ring k[t]/(p(t)^m). Interchanging x and
y replaces q by q⁻¹ and gives the analogous blocks at infinity. Hence
higher regular length, extension of the scalar field, and a different
generator cannot evade this obstruction for regular indecomposable blocks.


Thus the nonprojective old restriction is τ-fixed. The framing theorem
with m=1 proves the asserted bound. No root-of-unity, separation or
module-dimension restriction occurs. The argument uses all positive
self-Ext groups in the growth step and has no computational cutoff.

## Stronger local conclusion when the old part has no projectives

Let A be a finite-dimensional local self-injective algebra over any field k.
Let R be a nonzero finite sum of nonprojective indecomposables R_i satisfying
tau R_i isomorphic to R_i individually. Let B be its split one-point extension,
P=(k,R,id) the new projective, S=(k,0,0) the new simple. A finite right B-module
is X=(V,N,f), f:V tensor R -> N.

Proposition: if N has no projective summand, tau N isomorphic to N, and
Ext_B^1(X,X)=Ext_B^2(X,X)=0, then X is P^d or S^d, d=dim V.
In particular it is self-orthogonal. No parameter separation is assumed.

1. The standard triangular Ext sequence gives injectivity of
f*:Ext_A^1(N,N)->Ext_A^1(R^d,N).
Auslander--Reiten duality over the self-injective algebra identifies its
dual with postcomposition by tau f:

    underline Hom_A(N,tau(R^d)) -> underline Hom_A(N,tau N).

Lift a fixed isomorphism N->tau N. It gives a stable right inverse of
tau f, hence one of f, since tau is an autoequivalence of the stable category.
Every map N->N factoring through a projective lies in rad End_A(N), because
N has no projective summand. Thus a stable section upgrades to an actual
section: if fg=1-r, then replace g by g(1-r)^(-1). Consequently f splits
epic and R^d is isomorphic to N direct-sum K with f the projection.

2. The same triangular sequence and Ext_B^2(X,X)=0 make the displayed
Ext^1 map surjective. Splitting f identifies its cokernel with
Ext_A^1(K,N), which is therefore zero. By AR duality,
Ext_A^1(R_i,R_i) is nonzero: its dual contains the stable identity under
tau R_i isomorphic to R_i. Hence N and K cannot share an indecomposable
type. Write the basic types in R with multiplicities r_i. For a subset J,

    N isomorphic to (direct-sum_{i in J} R_i^{r_i})^d,
    K isomorphic to (direct-sum_{i not in J} R_i^{r_i})^d.

3. If J is nonempty and proper, locality of A gives a nonzero map between
any two nonzero finite A-modules: quotient onto the unique simple followed
by its inclusion into a socle. In particular dim_k Hom_A(K,N)>=d^2.
The degree-zero part of the triangular comparison says that rigidity of X
requires surjectivity of

    End_k(V) direct-sum End_A(N) -> Hom_A(R^d,N).

Restrict to K. The End_A(N) term vanishes, so End_k(V) must surject onto
Hom_A(K,N), via a |-> f(a tensor 1_R)|K. Its identity lies in the kernel.
This contradicts the dimension bound, since dim End_k(V)=d^2.
Thus J is all or empty; X=P^d or S^d. The d=0 case gives N=0 already
from the stable-splitting argument; N=0 is covered directly by S^d.

P is projective, and every positive syzygy of S is old-vertex supported,
so Ext_B^{>0}(S,S)=0. This proves the converse.


## Canonical implications

This strengthens claim 67 beyond separated two-dimensional parameters.
The regular transpose calculation also extends the application in
claim 66 to every regular indecomposable. The independent open-orbit
lemma is recorded as claim 69. The reduction only proves |X|≤|Y|;
equality and removal of the cross map h are false, as the accompanying
explicit rigid-gluing note shows. No classical resolution is claimed.
