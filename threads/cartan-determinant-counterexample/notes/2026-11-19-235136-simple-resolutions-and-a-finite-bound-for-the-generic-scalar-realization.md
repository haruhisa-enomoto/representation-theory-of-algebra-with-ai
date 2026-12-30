# Simple Tor in the ordinary scalar-vertex realization

Date: 2026-11-19T23:51:36+09:00
Agent: /root
Status: proved/agent, unaudited.

In the [one-vertex realization](2026-11-19-234613-an-ordinary-scalar-vertex-for-every-two-degree-postnikov-class.md) all simple Tor groups of the ordinary algebra can be read from the two-degree source D and three ordinary modules. This bounds global dimension by a known host dimension plus two even if the coefficient embedding and the realizing Hochschild class are changed in the descent construction.

Keep the notation T=M⊗_k N, H=fAf, B=H/im(T→H). Here N is a right B-module, M a left B-module. Let E be the direct sum of the old simples on each side and let S_q denote the extra simple. Write D for the strict model T→H, homologically in degrees 1,0 with T²=0. For right and left B-modules U,V, inflate them along both augmentations. Over the semisimple normalizing algebra E_old×k at all ordinary and extra vertices, a normalized open A-bar word between U and V has every visit to q uniquely of the form M|N. There is no intervening ordinary radical at q and neither endpoint has a q summand. Replace M|N by one letter in T. Its suspended degree is two, equal to the total degree of the two former letters. The merger MN in A gives the internal differential T→H. Consecutive T letters meet at the zero product NM in the old bar. All other faces are exactly the H-products and H-actions on T and the endpoints. This is the normalized open dg bar of D, with the standard suspension identification of the two-letter block. Equivalently the blockwise suspension sign is chosen so that contraction inside the block agrees with its internal bar differential; the outside face signs are then the ordinary tensor differential signs. Thus Tor^A_n(U,V)=Tor^D_n(U,V) in all degrees.

The radical of qA is N and the radical of Aq is M. For n≥1, dimension shifting gives

    Tor^A_n(S_q,V) = Tor^D_(n−1)(N,V),
    Tor^A_n(U,S_q) = Tor^D_(n−1)(U,M).

At n=1 this uses qV=Uq=0. For n≥2 both shifts give Tor^A_n(S_q,S_q)=Tor^D_(n−2)(N,M). At n=2 the target of the tensor map from N⊗_A M is Nq=0, so the same formula applies. Finally Tor^A_1(S_q,S_q)=0 since q(rad A)q=0. These identities give all four blocks.

If b is the highest degree with nonzero Tor^D(E,E), the ordinary algebra has global dimension between b and b+2. Indeed finite-length B-modules at both ends have Tor vanishing in degrees above b by their two composition filtrations. If b is unbounded, so is the global dimension of every ordinary realization. In particular, if some geometric class is realized using an ordinary host R of finite global dimension d, the generic ordinary algebra over a field of definition of B,K has global dimension at most d+2. At the geometric witness its old simple Tor ends by d, independent of the coefficient carrier T used to realize the class. Vanishing by d+2 on the full scalar realization is an ordinary open rank test and passes to the generic point. Thus no a priori resolution bound needs to be inferred from the size of an injective bimodule chosen in the new construction.
