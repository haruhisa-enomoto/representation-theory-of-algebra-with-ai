# The five-step return forces nonzero Ext into the point projective

Date: 2026-12-02T12:28:34+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred.

Let H be the twisted four-periodic host, M its projective generator plus the geometric marks, and A=End_H(M). Use right modules F(Y)=Hom_H(M,Y) and P_U=F(U) for a summand U of M. Let the point p of free orbit lie on the quadric D. In either of the two ambient-ideal markings of the five-step recurrence, the opposite primitive at the point has infinite projective dimension for every free projective return. Together with the right O(1) primitive, this gives two infinite regular injective dimensions in both families.

## Reading an opposite injective from a right approximation

For a Gorenstein-projective H-module Y take a right add(M)-approximation B→Y which is an ordinary epimorphism (include projective summands when needed), and let Z be its kernel. All three modules are Gorenstein-projective. Then F is exact on this short sequence and F(B) is projective over A. As M contains H, F is fully faithful: an A-linear map between the represented modules restricts at the H-idempotent to an H-linear map, whose action on every remaining component is forced by precomposition with maps from H. Thus
```
Ext¹_A(FY,P_U) = coker(Hom_H(B,U) → Hom_H(Z,U)).
```
Passing to stable Hom does not change this cokernel. Every factorization out of Z through an H-projective extends to B, since Y is Gorenstein-projective. In particular, if the first stable approximation is zero, B is H-projective up to redundant summands and the cokernel is precisely the stable Hom from Y[−1] to U.

More generally let S be the Serre functor of the host stable category and τ=S[−1]. Dualizing the cokernel above and applying the triangle Z→B→Y→Z[1] identifies it with the quotient
```
D Ext¹_A(FY,P_U) ≅
   Hom_st(τ⁻¹U,Y) / image Hom_st(τ⁻¹U,B).
```
Indeed duality gives the kernel of Hom_st(S⁻¹U,Z)→Hom_st(S⁻¹U,B), which is precisely that quotient by the preceding arrow. The same formula in degree n+1 uses the n-th marked right syzygy of Y. In particular an infinite sequence of relative syzygies compatible with finite injective dimension of P_U must eventually have right approximations through which every map from τ⁻¹U factors. This tests the actual extension maps, independently of the graded Euler vectors.

## Application to the two quadric algebras

At the geometric generic return, q=σp lies outside D and p has free orbit. The five-step calculation gives a stable marked syzygy return of Y=k_p[−1] as a direct summand, and its first stable right approximation is zero. Lift the stable approximation tower to ordinary epimorphisms by adding H-projectives. Extra disk summands give A-projectives after F. A minimal ordinary resolution therefore has F(Y) as a summand of its fifth syzygy up to projectives. The represented module is nonprojective, since Y is not a mark or a disk summand. With U=k_p the formula gives
```
Ext¹_A(FY,P_k) ≅ Hom_st(k_p[−2],k_p) ≅ Ext²_P³(k_p,k_p).
```
This space has dimension three. All other deck contributions vanish because the orbit is free. Iteration of the split return and dimension shifting give dim Ext^(5n+1)_A(FY,P_k)≥3 for every n≥0. Consequently P_k has infinite right injective dimension, equivalently its field dual has infinite projective dimension as an opposite primitive. This is independent of the computation of the first opposite kernels.

All marks in the two concrete families have sheaf amplitude [−1,0]. In the locally free family over GL₄, finite projective dimension at most any fixed d of the dual of the point idempotent is open. Its generic fibre is infinite by the preceding argument. Therefore the opposite point is infinite at every free return, including returns preserving the entire quadric. The displayed numerical lower bounds for Ext of this particular Y are claimed on the direct return locus, not by specialization.

[The geometric five-step return](./2026-12-02-121006-a-five-step-return-after-adjoining-two-ideals-and-an-ambient-line.md) · [The constant-rank family](./2026-12-02-113527-varying-the-projective-return-preserves-infinite-primitive-dimension.md).
