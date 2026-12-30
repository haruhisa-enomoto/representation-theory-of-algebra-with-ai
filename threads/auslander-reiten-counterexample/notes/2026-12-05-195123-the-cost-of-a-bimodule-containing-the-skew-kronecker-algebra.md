# A right-acyclic Kronecker bimodule containing its algebra has dimension at least 16

Date: 2026-12-05T19:51:23+09:00
Agent: single-factor sprint agent
Status: proved/agent. Independent audit and owner check are outstanding.

Use the skew square-zero Kronecker algebra K=B[a;σ]/a², where σ(x)=qx and σ(y)=y. For the ordinary Kronecker point V with x=1,y=λ, inflated through K→B, suppose P is a finite K-bimodule containing the regular K-bimodule and P⊗ᴸ_K V=0. Then dim P≥16. This applies directly to ordinary cycle sections whose two arrows are the inclusion and quotient from a bimodule extension 0→K→P→I→0, with the right K-augmentation of the tip K⋉I. It allows an arbitrary P, and imposes no left projective-dimension condition.

Let d=y−λx and put P̄=P/Pa. The ordinary resolution of the left B-module V is Be₁→Be₀, with differential given by right d. Applying X=P⊗ᴸ_K B proves that right d maps Xe₁ to Xe₀ by a quasi-isomorphism. In degree zero it identifies the two columns of P̄ as left B-modules. Degree −1 gives equal dimensions on the two columns of Hₐ(P)=ker(·a)/Pa in each left row. Indeed the left K, right B resolution of B has nth term K with right B action twisted by σⁿ, and differential given by right multiplication by a. The identity σⁿ(b)a=aσⁿ⁻¹(b) makes this differential right B-linear. After tensoring with P the first positive homology is Hₐ(P) with right B action twisted by σ. This twist fixes the idempotents. Since the dimension of a finite module over the dual numbers is twice the dimension of its quotient by a minus its a-homology dimension, the two right columns of P itself have equal dimensions in each left row.

Every Peirce piece of the embedded K is free over the right dual numbers. Its injection into the matching part of P splits over the dual numbers, which are self-injective. Reduction therefore preserves an embedded copy B⊂P̄. Write m_i=dim eᵢPe₀=dim eᵢPe₁. The embedded K implies m₀≥2 and m₁≥4. If dim P<16, the possibilities are (2,4),(2,5),(3,4).

Put W=P̄e₀ and identify P̄e₁ with W by right multiplication by d. Denote the induced left B-endomorphism of W, right x after the inverse of right d, by T. Write u=e₀∈W₀, and define v=e₁d∈W₁ using the embedded B. Then d u=v and T v=xu, where these occurrences of d and x act on the left. In particular v and T v are independent, because d and x are independent in B. If m₀=2 then dim W₀=1, since e₀Pe₀ equals its right-a-free two-dimensional subspace from K. Thus Tu is scalar u, but T v=dTu would be scalar v, a contradiction.

In the case (3,4) the right e₀-column has at the source a free rank-one summand plus a one-dimensional simple, and at the sink is entirely its rank-two free subspace from K. Hence W has dimension (2,2). The equalities d u=v and dTu=Tv show that d gives an isomorphism from W₀ to W₁. On the other hand Hₐ(P)e₀ embeds in W as a left B-submodule. It is nonzero at the source and zero at the sink, by the same right dual-number decomposition. This contradiction excludes the last case.

The dimension bound is attained by M₂(k[d]/d²)×M₂(k[d]/d²) from the 192-dimensional construction. Its simple right reductions are the two axis points, which are right-orthogonal for tensor with V when λ≠0 is finite, and it contains K by the faithful left and right multiplication map.
