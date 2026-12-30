# Proper semidualizing kernels and flat module coupling

Date: 2026-10-27 13:02:20 JST
Agent: /root/canonical_engineering; promoted by /root

All new arguments below have status `proved/agent`, without independent
audit or owner checking. No counterexample is constructed. The [mixed canonical family](2026-10-27-130220-mixed-canonical-extensions.md) supplies a separate coupled-deformation construction.

## A concrete non-Gorenstein construction with automatic regular Ext

Let A and B be commutative Artinian local k-algebras with residue field k,
both non-Gorenstein. Put S=A tensor_k B and C=DA tensor_k B. Then C is
semidualizing: Kunneth gives End_S(C)=A tensor B=S and positive
Ext_S(C,C)=0. It is neither S nor DS. Reduction modulo m_B would identify
DA with A if C were S. Also soc_S(C) has dimension type(B)>1, whereas DS
has one-dimensional socle.

More precisely C=Hom_B(S,B), since S is finite free over B. Hence

    Ext_S^i(M,C)=Ext_B^i(M,B)

for every finite S-module M and every i. To prove this, restrict an
S-projective resolution to B and use the Hom adjunction term by term.
In particular every B-free M has zero positive regular-target Ext after
inflation through any semidualizing-kernel extension of S.

Allow arbitrary B-algebra square-zero extensions

    0 -> C -> R -> S -> 0.

Such R is finite free over B. Its closed fiber R0 is a canonical extension
of A, and is therefore Gorenstein. Choose a B-linear functional R->B whose
reduction is a Frobenius functional on R0. The associated map
R->Hom_B(R,B) is an isomorphism modulo m_B and hence an isomorphism of
finite free B-modules, by Nakayama. It is R-linear. Consequently

    Ext_R^i(M,R)=Ext_B^i(M,B)

for every finite R-module M. This applies to changed modules, without
requiring that C annihilate M. Every B-free changed module has automatic
regular-target vanishing. Furthermore

    dim_k soc(R)=dim_k Hom_B(k,B)=type(B),

by the same adjunction. Thus the final ring is genuinely non-Gorenstein.

For an explicit parameterized instance, take A=S29, B=k[p,q]/(p,q)^2,
and C=D(S29) tensor B. Then dim S=dim C=87, and dim R=174 with type two.
Using the existing fourteen quartic conormal maps, take coefficients
lambda_i=alpha_i+p*beta_i+q*gamma_i in B in the graph-quotient construction.
This produces B-flat coupled ring deformations of the 58-dimensional
canonical covers, with proper semidualizing kernel. The modules to consider
may be any B-free R-modules, including coupled module deformations.

## Minimal Hom complexes give an obstruction to flat coupling

Let B be any commutative Artinian local ring, R a finite free B-algebra,
and M a finite R-module free over B. Write R0=R/m_B R and M0=M/m_B M.
Let P be an R-free resolution of M, with finite rank in each degree.
Every syzygy is B-free: the successive short exact sequences split over
B, starting with the B-free module M. Therefore P modulo m_B is a free
R0-resolution of M0.

The nonnegative cochain complex

    T=Hom_R(P,M)

consists of finite free B-modules, computes Ext_R(M,M), and reduces to a
complex computing Ext_R0(M0,M0). Split off each invertible differential
entry, beginning in degree zero and proceeding upward. Each cancellation
removes a contractible two-term free summand. In each fixed degree only
finitely many cancellations occur, since that degree has finite rank.
This produces a minimal nonnegative free complex D homotopy equivalent
to T, with every differential entry in m_B. Its ranks are

    rank_B D^i = e_i := dim_k Ext_R0^i(M0,M0).

This argument uses an ordinary bounded-below complex and explicit
contractible cancellations; it does not invoke a potentially nonconvergent
unbounded derived base-change spectral sequence.

Suppose e_1=...=e_(n-1)=0 and e_n>0 for n>=2. Then D^1 through D^(n-1)
are zero, while D^n is nonzero. Its socle is killed by the outgoing
minimal differential. There is no incoming differential. Hence the first
positive self-Ext over R occurs in exactly the same degree n. In fact its
dimension is at least type(B)*e_n. Thus no B-flat ring/module coupling
can improve the initial vanishing window of a rigid fiber module.

If all positive fiber self-Ext groups vanish, D has only degree zero,
and all positive self-Ext over R vanish as well.

## Complete obstruction for radical-square-zero bases

Suppose m_B^2=0 and r=dim_k m_B>=2. If H^i(D)=0, minimality gives

    im d^(i-1) = ker d^i = m_B D^i.

Here the middle equality follows because the image is contained in
m_B D^i while the kernel contains it. If H^i and H^(i+1) both vanish,
d^i induces an isomorphism

    D^i/m_B D^i -> m_B D^(i+1).

Consequently e_i=r*e_(i+1). Vanishing through degree n therefore forces
this relation for 1<=i<n; in addition e_0>=r*e_1. All-positive-degree
vanishing makes e_1 divisible by every power of r, so e_1=0 and then every
positive e_i=0.

It follows that for this base B,

    Ext_R^{>0}(M,M)=0 iff Ext_R0^{>0}(M0,M0)=0.

Also M is R-free iff M0 is R0-free: lift a fiber basis to a map R^a->M;
Nakayama gives surjectivity, and the equal B-ranks make it an isomorphism.
Thus an ARC counterexample in the explicit 174-dimensional family above,
with a B-free module, would already yield a counterexample on its
Gorenstein 58-dimensional fiber. This covers arbitrary coupled B-flat
modules, not just tensor-product modules or inflation.

Tensoring this base further with dual numbers does not remove the
obstruction over the original base B: a module free over B[epsilon]/epsilon^2
is still B-free, so the same reduction applies.

## Dual-number cancellation criterion and two further filters

For B=k[epsilon]/epsilon^2 the minimal Hom complex has form
D^i=B tensor E^i, d^i=epsilon*delta_i, where E^i=Ext_R0^i(M0,M0).
Direct inspection shows

    Ext_R^{>0}(M,M)=0
    iff delta_0 is onto and delta_i is bijective for every i>=1.

The multiplicative Bockstein delta is a degree-one derivation of the
Yoneda algebra E, and delta(1)=0. Surjectivity of delta_0 therefore
requires dim E^0>dim E^1 when E^1 is nonzero. Every endomorphism of M0
that lifts to an endomorphism of M lies in ker delta_0. In particular
the image of R0 in End_R0(M0) lies in this kernel. Cyclic fiber modules
cannot pass the surjectivity condition when E^1 is nonzero.

If the pair (R,M) lifts flatly to k[t]/t^3, then delta^2=0. Indeed,
minimalize its Hom complex over k[t]/t^3: its differential has form
t*A+t^2*B, and its square forces A^2=0. Already Ext_R^1(M,M)=0 implies
delta_0 onto and delta_1 injective, and delta_1*delta_0=0 then forces
E^1=0. Thus any rigidity-creating first-order pair must be obstructed
at the next infinitesimal order.

For an unchanged ring R=R0 tensor k[epsilon]/epsilon^2, a B-free module
deformation is specified by xi in Ext_R0^1(M0,M0). On the bar cochain
complex the first-order differential changes only the two endpoint
actions. Hence its Bockstein on E is the graded commutator

    delta(a)=xi*a-(-1)^deg(a)*a*xi.

One has delta^2(xi)=0 (delta(xi)=2xi^2 and delta(xi^2)=0). If the first
two self-Ext groups over R vanish, delta_1 and delta_2 are injective,
so xi=0; surjectivity of delta_0 then gives E^1=0. In characteristic two
delta(xi)=0, and first self-Ext vanishing alone suffices. Thus changing
only the module over a tensor-product ring cannot supply the required
all-degree cancellation. A surviving attempt must change the ring too.

There is no purely formal unit obstruction to the general cancellation
criterion. For example let E^0=k[eta]/eta^2 and let E^i=k*v_i for i>=1,
with all products among eta and the v_i zero. The derivation
delta(eta)=v_1, delta(v_i)=v_(i+1), delta(1)=0 satisfies the criterion.
Over B, the differential epsilon*delta has zero positive cohomology and
H^0=B*1 plus epsilon*k*eta. This is only an abstract unital dg algebra:
no realization as an endomorphism dg algebra of an ordinary module over
a finite commutative ring is claimed. Such a realization, compatible with
a symmetric ring cocycle, is the remaining substantive gap.

The local literature catalog was checked for semidualizing and
Jorgensen--Sega sources. No additional literature theorem is needed for
the arguments in this note; no external source was fetched for this task.
