# Cyclic phantom couplings with exact finite adjunction bounds

Date: 2026-10-10T00:01:52+09:00
Agent: /root/regular_ext_construction; assembled by /root
Status: proved/agent, not independently audited or owner-checked.
The ordinary transfer corollary is /root/adjoint_construction's work,
reported below with that provenance; its ordinary stage specification is in
[2026-10-10-000152-mixed-mutation-words-and-split-rank-corrections.md](2026-10-10-000152-mixed-mutation-words-and-split-rank-corrections.md).

## Result

For every N>=2 there is a concrete smooth proper phantom dg algebra

```text
B_N=E tensor_k A^(tensor_k (N-1))
```

and a non-tensor-nilpotent perfect B_N-bimodule Q_N whose actual counit
becomes invertible after exactly N-1 powers. Its opposite unit does so
after exactly N-1 powers as well. The associated functor has objects of
each exact finite lifetime 1,...,N-1. Its surviving category is the
nonzero phantom tensor power mathcal P^(tensor N), on which the functor
is a cyclic permutation equivalence.

Thus this is a positive construction of arbitrarily long prescribed
finite stages, with both adjunction defects actually killed. Each fixed
stage has a uniform lifetime bound. No GSC counterexample or single
finite model with unbounded finite lifetimes is claimed.

## Input and precise kernels

Use the ordinary 25-dimensional rational Liu--Shen algebra A and its
nonzero admissible phantom mathcal P from canonical claim29. Write

```text
D=Perf(A),   j:mathcal P->D,   r=j^R,   s=r^R.
```

All functors are enhanced. Admissibility and smooth properness imply
that s exists, is fully faithful, and rs=Id; also rj=Id. Let

```text
Pi=jr,       epsilon:Pi->Id_D,
K=cone(epsilon).
```

Then rK=0, Pi K=0, and ker r is a nonzero admissible category. A concrete
nonzero exceptional object in it is S_A E_0, where E_0 is the first
exceptional module of the source triple. Here S_A is the Serre functor.
The projection Pi is the product of the three right mutation kernels
specified in the canonical phantom note; no independent audit is made.

Choose G=jr(A) as phantom generator and use left dg E-modules, where
E=End_A^dg(G)^op. The functors j,r,s have perfect bimodule kernels

```text
H = G                 of type (A,E),
U = RHom_A(G,A)       of type (E,A),
V = RHom_(left E)(U,E) of type (A,E).
```

Their actual adjunction maps identify

```text
U tensor_A^L H = E,     U tensor_A^L V = E,
H tensor_E^L U = J,
```

where J is the kernel of Pi. The evaluation J->A is epsilon, with
cone K. These are chain-level derived tensor evaluations from the
mutation model, rather than numerical identities.

## The coupled return inside a phantom component

Let

```text
C_N=mathcal P tensor D^(tensor (N-1)) = Perf(B_N).
```

It is an admissible subcategory of Perf(A^(tensor N)), hence smooth and
proper. It is nonzero. Because A is directed, its projective exceptional
collection gives a semiorthogonal decomposition of C_N into 3^(N-1)
copies of mathcal P. In particular K0(C_N)=0 and HH_*(C_N)=0.

Define F_N by cyclically moving the last factor to the first, applying r
there, and embedding the former first factor by j. On external tensors,

```text
F_N(X_1,X_2,...,X_N)
   = (rX_N, jX_1, X_2,...,X_(N-1)).                 (1)
```

This notation specifies an actual enhanced tensor functor, not just its
values on a generating list. Its perfect B_N-bimodule Q_N has underlying
external tensor U tensor_k H tensor_k A^(tensor (N-2)), with output
factors in that order; the right action takes the input factors in the
order N,1,2,...,N-1. This is the precise cyclic coupling. It is not the
external product of a failed encoder kernel and an identity coefficient.

The actual compact right adjoint is

```text
F_N^R(Y_1,Y_2,...,Y_N)
   = (rY_2, Y_3,...,Y_N, sY_1).                    (2)
```

This follows from j left-adjoint to r and r left-adjoint to s. The
right-adjoint kernel is obtained by the corresponding cyclic placement
of U,V and the regular A factors. Every factor is perfect, so both
functors preserve compact objects.

## Exact counit calculation

Equations (1)--(2), with the actual rs counit, give

```text
F_N F_N^R = Id_P tensor Pi tensor Id_D^(tensor (N-2)).
```

Under this identification the actual counit is

```text
Id_P tensor epsilon tensor Id_D^(tensor (N-2)).      (3)
```

In kernel terms its cone is exactly

```text
C_Q = E tensor_k K tensor_k A^(tensor (N-2)).         (4)
```

The nonzero, nonsplit projection differential is retained in K. Formula
(4) is the actual adjunction defect; it is not an arbitrary cone chosen
to have the desired class.

Each application of F_N moves the second-factor defect one place to the
right. After N-2 applications it lies in the last factor, and one more
application applies r to it and kills it because rK=0. Thus

```text
F_N^(N-1) C_Q=0,
F_N^(N-1)(epsilon_FN) is an isomorphism.              (5)
```

This bound is sharp. Choose a nonzero X in mathcal P and a nonzero
Z in ker r, and evaluate (4) on

```text
X external-tensor Z external-tensor (jX)^(tensor (N-2)).
```

The projection counit on Z is 0->Z, so its cone is Z. Until the last
step, the displayed object remains a tensor of nonzero objects after
cyclic transport. Such an external tensor is nonzero by Kunneth over k.
It is killed only when r reaches the Z factor. Hence no a<N-1 can make
F_N^a epsilon invertible.

## Exact unit calculation

In the other order rj=Id gives

```text
F_N^R F_N=Id_P tensor Id_D^(tensor (N-2)) tensor sr.
```

The actual unit is identity on the first N-1 factors and the unit
Id_D->sr on the last. Its cone is killed by r, by the triangle identity
and rs=Id. Under F_N^R it moves leftward until it reaches the second
factor, where r kills it. Consequently

```text
(F_N^R)^(N-1)(eta_FN) is an isomorphism.
```

Sharpness is proved with X in the first factor, copies of sX in the
intermediate factors and a nonzero Z in ker r in the last factor. The
unit on Z is Z->0, and its cone Z[1] survives exactly N-1 of those
reverse steps. Thus the two exact adjunction exponents are both N-1.

## Lifetimes and the surviving category

Let

```text
C_st = mathcal P tensor (j mathcal P)^(tensor (N-1)) subset C_N.
```

The image of F_N^(N-1) is contained in C_st: each originally ordinary
A factor has by then passed through r. The restriction of F_N to C_st
is the cyclic permutation equivalence of its N phantom factors.
Therefore every object of finite F_N-lifetime is killed by F_N^(N-1).

All lifetimes 1,...,N-1 occur. Put a nonzero Z in ker r in position
i, where 2<=i<=N, a nonzero X in the first phantom position, and copies
of jX in all other positions. Its exact lifetime is N-i+1.

There are also nonzero objects in C_st, so Q_N is not tensor nilpotent.
In particular the positive eventual counit is not explained by eventual
zero of the entire functor.

These witnesses for different positions are pairwise orthogonal: for
distinct positions one factor in either Hom direction is
RHom_D(jX,Z)=RHom_P(X,rZ)=0. Taking Z exceptional makes their common
self-Hom coefficient the tensor power of the self-Hom dg algebra of X.
This supplies an exact finite segment of the orthogonal phantom-valued
source behavior. It does not supply an infinite segment in one C_N.

## Ordinary ambient version and transfer provenance

On the ordinary finite algebra A_N=A^(tensor N), of dimension 25^N and
global dimension at most 2N, let sigma cyclically permute the factors
so that sigma Pi_1 sigma^(-1)=Pi_2. Set

```text
T_N=Pi_1 sigma.
```

Its perfect kernel is J in the first factor, ordinary regular kernels
in the others, followed by the invertible ordinary permutation bimodule.
Its actual counit is Pi_1->Id, because sigma cancels against its right
adjoint. Moreover

```text
T_N^a=Pi_1 Pi_2 ... Pi_a sigma^a      for 1<=a<=N,
T_N^N=Pi_1 Pi_2 ... Pi_N.
```

The Pi_i commute. The last displayed projector kills the first-factor
counit cone, so T_N^N epsilon is invertible. A ker r object initially
in the first factor moves to position a+1 after a<N steps and proves
sharpness. The reverse unit bound is similarly exactly N. Finite
lifetimes 1,...,N occur; the surviving category is mathcal P^(tensor N).

More explicitly, on external tensors the ambient adjoint is
T_N^R(Y_1,...,Y_N)=(Y_2,...,Y_N,srY_1). The unit is the unit
Id->sr in the last factor. Its cone lies in ker r, moves leftward
under the adjoint, and is killed precisely when sr reaches it after
N steps. Taking a nonzero ker r object in that factor gives sharpness.

/root/adjoint_construction reports the following ordinary transfer of
this ambient return, as a corollary of that strand's arbitrary-word
extension of claim30. Tensor the three ordinary mutation stages by
A^(tensor (N-1)); conjugate by the ambient inverse Serre functor to
use the original ordinary exceptional modules E_0,F_0,G_0; append the
ordinary invertible sigma-bimodule as a fourth stage. The resulting
ordinary square-zero algebra has

```text
dimension 644 * 25^(N-1),
number of simples 11 * 3^N.
```

Its two regular finiteness tests are those of T_N, up to a harmless
global external shift [3]. Therefore both regular injective dimensions
are finite. No numerical values of those dimensions are asserted here.
The adjoint strand owns the ordinary multiplication prescription and
the auxiliary-defect proof; this agent did not independently audit them.

## Compression question left by this stage

For each N the construction supplies an actual nonnilpotent finite
counit and a prescribed long transient chain. Increasing N increases
the finite algebra; it is not a way to obtain unbounded lifetimes in a
single finite algebra. A further stage must fold or re-enter these
phantom factors through a finite selfsimilar construction, while
preserving the actual counit and preventing kernel stabilization.

The categorical construction uses no new QPA computation.

## A precise obstruction to whole-stage tensor compression

The successive C_N cannot be identified by derived Morita equivalences.
The Liu--Shen source proves HH^d(mathcal P)=0 outside 0,...,5 and
HH^5(mathcal P)=k^140. It also proves that HH^*(A) is concentrated in
degrees0,1,2, with nonzero degree-two groups. Exact local locators in
`references/items/arxiv/2609.27191v1/source/draft5.tex` are the main
theorem at lines100--119 and the ambient Hochschild complex and
equation `HH-012` at lines1060--1083. In particular the displayed
HH^(2,-4)(A)=k and HH^(2,3)(A)=k are two nonzero internal-weight pieces
of ordinary HH²(A). The internal grading is forgotten here.

For smooth proper dg algebras, the Hochschild-cohomology Kunneth map is
an isomorphism for tensor products over k. One can see this directly
by taking finite perfect resolutions of their diagonals: the tensor
resolution computes the external diagonal, and the finite Hom complexes
tensor to its Hochschild cochain complex. Field Kunneth then applies.
It follows that

```text
HH^*(C_N) = HH^*(mathcal P) tensor HH^*(A)^(tensor (N-1)).
```

Its highest nonzero degree is exactly 5+2(N-1)=2N+3. The top group is
the tensor product of the stated nonzero top groups, so it cannot
cancel. Thus C_N and C_M are not Morita equivalent for N!=M.

More generally, no nonzero smooth proper category W can satisfy
W equivalent to W tensor Perf(A). Its finite Hochschild-cohomology
Poincare polynomial h_W(t) is nonzero (the identity is a nonzero
degree-zero Hochschild class). Such an equivalence would imply
h_W(t)=h_W(t)h_A(t), impossible in the Laurent polynomial domain since
h_A has a nonzero degree-two coefficient.

This excludes the specific tensor-absorption compression of these
stages. It does not exclude a proper admissible selfembedding or a
non-full encoding with extra morphisms. Hochschild cohomology is not
being asserted additive under semiorthogonal decompositions.

## Finite compatibility data that would produce actual compression

Here is an exact conditional interface, rather than an achieved
selfsimilar construction. Keep j left-adjoint to r left-adjoint to s.
Let i:mathcal P->D be another fully faithful admissible enhanced
embedding, with right adjoint i^R. Write

```text
C_i=cone(i i^R -> Id_D),
H_i=r i,                 H_i^R=i^R s.
```

By the composite-adjunction counit formula, the actual counit of H_i
is

```text
r i i^R s -> r s = Id_P,
```

whose cone is exactly r C_i s. Therefore H_i H_i^R->Id is invertible
if and only if r C_i s=0. This can be checked on the single compact
generator r(A) of mathcal P: the cone is an exact perfect-kernel
functor, so its value on that generator vanishes exactly when the
whole functor vanishes.

Suppose in addition an actual nonzero compact object X is found with
r i X=0. Then

```text
X_n=(H_i^R)^n X
```

has exact H_i-lifetime n+1. Indeed the actual isomorphism H_i H_i^R=Id
repeatedly gives H_i^n X_n=X!=0 and H_i^(n+1)X_n=0. All objects remain
compact because the embeddings and their adjoints preserve perfects.
This would compress infinitely many transient stages into the single
finite dg coefficient E.

The slightly weaker eventual version is also finite data. For a fixed
a, check H_i^a r C_i s=0 on the compact generator, and exhibit X with
H_i^a X!=0 but H_i^(a+1)X=0. The triangle identities then give
X_n=(H_i^R)^nX exact lifetime a+n+1, as in the canonical kernel-layer
lemma. No such embedding and seed satisfying these conditions is
constructed in this note.

There is a corresponding exact cyclic-return interface. Replace j by
i in (1), retaining r on the last factor, and denote the resulting
functor by F_(N,i). Its actual counit cone is C_i in the second factor.
On external tensors its iterate at exponents Na+N-1 has first factor

```text
H_i^a r C_i(Y_2),
```

and the remaining factors are iH_i^a applied to X_1 or to rY_j.
Consequently F_(N,i) has eventual counit if and only if

```text
H_i^a r C_i=0                         for some a>=0.   (6)
```

Sufficiency follows from the displayed factor formula. For necessity,
increase a until Na+N-1 is beyond a proposed counit exponent. If H_i^a
is zero, (6) already holds. Otherwise choose each other external input
to survive H_i^a; r is essentially surjective and i is faithful.
Kunneth then forces the first factor to vanish on every Y_2, proving
(6). Again this is a finite generator check on D, not an implicit
infinite family of tests.

Condition (6) is stronger than the intrinsic test restricted to s(P).
It records the extra defect required to extend an inner-phantom
coisometry to this particular finite ambient cyclic model. Removing
that extra condition without another construction would be an error.

## Which immediate replacement embeddings remain eligible

The previously established conservative-return results are inputs here,
not re-proved. For i=S_D^m j, the inner return is U_m=rS_D^m j.
The canonical source gives U_0=Id, U_1=S_P, and conservativity for
U_(-1) and U_2. These four choices have no nonzero finite-lifetime
inner witness. The new [five-pair certificate](2026-10-10-000531-third-serre-twist-and-higher-return-boundary.md) also gives conservativity
for U_3 and U_(-2). Among nonnegative Serre words admitted directly by the
ordinary transfer, m>=4 remains outside these exclusions.
The cases m<=-3 are also not settled by these inputs, but are not
automatically ordinary stages in claim30.

A single exceptional mutation of the embedding gives an additional
specific boundary. Let Z be an exceptional object with
RHom_D(Z,jP)=0. Right mutation through Z restricts to a fully faithful
embedding i=R_Z j. Applying r to its defining triangle and using
adjunction gives the actual inner return

```text
H_i(Y)=cone(Y -> D RHom_P(Y,rZ) tensor rZ)[-1].        (7)
```

This functor is conservative. More generally, in any proper category
the right mutation expression in (7) is conservative whenever the
nonzero object T=rZ has total self-Hom dimension h>1. If its value on
Y vanishes, then Y=W tensor T for W=D RHom(Y,T). For nonzero Y, both
W and T are nonzero, and applying derived Hom into T gives

```text
dim H^*(W) = dim H^*(W) * dim H^* RHom(T,T).
```

This contradicts h>1. If T=0 the functor is the identity. In a phantom
category every nonzero T has self-Euler characteristic zero and has an
identity endomorphism, hence h>=2. This proves the claim for (7).
The conservativity argument does not assert that every longer sequence
of mutations reduces to a composition of these inner functors; the
intermediate embeddings change, so such a reduction needs its own map
comparison.

Thus single exceptional mutation and the four tested Serre choices do
not compress the cyclic construction. A different admissible embedding,
a longer coupled mutation word, or a finite non-full encoding remains
the specific missing step.

## Canonical implications

There are finite smooth proper phantom returns with arbitrarily long
prescribed finite transient lengths and actual finite counit and unit
bounds. Their ordinary cyclic realizations have both regular dimensions
finite. The extra ambient defect in (6) remains necessary for this
particular compression interface. No single finite model with unbounded
finite lifetimes is constructed.
