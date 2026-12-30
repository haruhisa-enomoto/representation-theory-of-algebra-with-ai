# The two smooth paired deletions over an arbitrary field

Date: 2026-11-20T05:53:19+09:00
Agent: /root/dg with the deletion calculation of /root/transport
Status: proved/agent, unaudited, using integral certificates for all projective terms.

Let T denote the smooth sixteen-vertex W-host over a field k. Write W₂ for the two-axis quotient supported on x₁,x₂ (called W in the integral manifest), and W₁=gW₂. Among the 29 two-vertex deletions that meet this exchanged pair, exactly {B,W₂} and {gB,W₁} leave finite global dimension, and their common global dimension is eight. The characteristic-two statement, numerical screening and the choice of the three cases are due to /root/transport. The integral lift uses /root/endomorphism's all-field resolutions and /root/dg's two-sided return argument.

For the two negative decisions let e select the retained vertices and f the two omitted vertices. The return cone D satisfies H_{q+1}(D)=Tor_q^{eTe}(fTe,eTf) for q≥1, by the bar triangle Te⊗ᴸ_{eTe}eT→T→T//e. The completed bar dual of the minimal Ext algebra of the two omitted simples computes D, as in the all-characteristic corner argument. For the obstruction alone it suffices that, if the corner were smooth, D would be proper and its regular module would belong to thick of its finite sum of simples, giving this double-dual identification. A dual generator for an Ext class of cohomological degree j has homological degree j−1. The integral minimal resolutions of the full W-host give the following inputs over every field.

* Omit T₃,W₂. There is no positive Ext from W₂ to T₃. The only positive self-Ext at W₂ consists of single classes in degrees 3 and 5. A reduced operation on those classes has output degree at least six, and no such diagonal target exists. Every path that starts and ends at W₂ uses this vertex throughout. Thus the W₂ diagonal of the bar dual contains the free algebra on generators of homological degrees 2,4. In particular it is unbounded.
* Omit K,W₂. There is no Ext¹ between any omitted simples. The diagonal at K has two Ext³ classes, no Ext⁶, and pd_T S_K=7. Both degree-two dual generators are closed: a product landing in Ext³ would need an Ext¹ input. Projecting the bar dual to their free algebra gives a chain map. A pure pair of Ext³ inputs would need Ext⁶(K,K); a pure triple would need Ext⁸(K,K), already above pd_T S_K; longer words have higher degree. The free generators are cycles, yielding at least 2^n classes in degree 2n and hence unbounded relative Tor.

Now omit B,W₂. Put F=Hom(M′,−) for the fourteen retained summands. The two restricted projectives have pd F(B)=5 and pd F(W₂)=1 universally. In the B resolution the successive approximation kernels have dimensions 9,15,11,8,9,0. In the W₂ resolution they have dimensions 7,0. Every retained projective restricts to its representable. Since the full T is smooth, inducing any corner module to T, resolving, and restricting back now proves finite global dimension of the corner.

The exact value follows by applying the same integral checker to the fourteen simples of this one corner. In the order T₂,T₃,T₄,L,gL,A,gA,gB,C,gC,D,gD,K,W₁ their projective dimensions are

    2, 7, 6, 5, 8, 8, 8, 6, 6, 6, 3, 3, 7, 7.

In each case the rational QPA approximation differentials are cleared integrally. Each differential is represented on every retained summand by an integer matrix with all nonzero Smith factors one. The two consecutive ranks add to the dimension of the middle Hom term, which is field independent by the integral Hom certificate. The same-summand entries of the positive differentials kill the top over the integers, so the specialized simple resolutions stay minimal. This is the same unit-rank proof as the full-host integral resolution checker.

For clarity, of the 29 physical pairs, six are the three named cases and their distinct translates. The other 23 are arithmetic exclusions. The two negative decisions above account for four more physical pairs. The remaining two are the displayed smooth pair and its translate.

The [integral replay and manifest](../../../results/cartan-determinant-counterexample/2026-11-20-smooth-halfturn-generators.md) give all fourteen minimal resolutions and both restricted-projective resolutions.
