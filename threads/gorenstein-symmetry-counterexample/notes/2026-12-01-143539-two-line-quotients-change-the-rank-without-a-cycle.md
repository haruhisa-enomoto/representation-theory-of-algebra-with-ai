# Two line constructions change the numerical rank without a quotient cycle

Date: 2026-12-01T14:35:39+09:00
Agent: Codex
Status: proved/agent. The rational Ext groups and integer matrix are verified-computationally. Independent audit and owner check are pending.

There is a 628-dimensional rational algebra in which the coefficient quotients have an acyclic return graph and the adjoint changes numerical rank. It still has infinite regular injective dimension on the left, because the action on the three original vertices is invertible over ℚ. The two tests can therefore be met together before imposing numerical nilpotence on that three-dimensional space.

Use the [418-dimensional algebra](2026-12-01-142549-cycles-of-quotient-modules-in-the-regular-resolution.md) with original points F=P(1), V=P(1/2), M=P(3) and line quotient U of vector (5,4,3). The epimorphism onto U has source of rank one and meets the terminal vertex l. A quotient of nonzero rank must instead come from a row that vanishes at l and must avoid a path from L.

## A second line of opposite degree

Over the three old vertices take W of vector (4,5,6). Number bases from zero, let x send eᵢ to eᵢ, let z send eᵢ to eᵢ₊₁, and let y send eᵢ to (7/2ⁱ)eᵢ. These matrices satisfy the three plane relations. At vertex two choose the vectors e₀+e₂ and e₁+e₃. Let N be the submodule they generate and D=W/N. Inflate the epimorphism W→D by zero at the two added vertices. Its source has rank zero, N has vector (0,2,5) of rank one, and D has vector (4,3,1) of rank minus one. The [exact calculation](../../../results/gorenstein-symmetry-counterexample/moving-point-transfer.md) gives End(N)=End(D)=ℚ. The epimorphism is nonsplit: Hom(W,D) has dimension one and Ext¹(W,D) has dimension three, whereas Ext¹(D,D) has dimension eight. It preserves the old terminal coefficient since RHom_C(M,W)=0. Its contribution to the ordinary algebra dimension is 2(7²+7·8)=210.

The new column gives no arrows into D in the [quotient graph](2026-12-01-142549-cycles-of-quotient-modules-in-the-regular-resolution.md). For L this holds since Wₗ=0 and L is injective. For K=ker(Iₛ→F) one has RHom_B(W,K)=RHom_C(W,F)[−1]=0. For U and D the old restrictions compute all groups, and the dimensions in degrees zero, one and two are

| Target Y | Ext*(D,Y) | Ext*(W,Y) | Ext*(N,Y) |
|---|---|---|---|
| U | (1,5,0) | (1,0,0) | (5,0,0) |
| D | (1,8,0) | (1,3,0) | (5,0,0) |

Precomposition is injective in degree zero because W→D is an epimorphism, and thus bijective by the first two columns. It is surjective in degree one since Ext¹(N,Y)=0. There are no higher groups to cover. This proves that the whole graph remains acyclic, even though D has a path to L through K from Ext¹_C(V,D)=ℚ. The summand M of GL also has no arrow to D because RHom_C(W,M)=0.

## The action on classes

Write ρ(a,b,c,s,l)=a−2b+c. On the three old coordinates the new G has matrix

    [ −63   141  −82 ]
    [ −48   107  −62 ]
    [ −28    64  −38 ].

The old coordinate space is invariant. Indeed for Cartan matrix C₀ of the five-vertex base, the full matrix from the adjoint triangle is (C₀ᵗC₀⁻¹)⁻¹−Σ [Kᵢ][Zᵢ]ᵗC₀⁻ᵗ. The four pairs of columns are given in the [verifier](../../../experiments/gorenstein-symmetry-counterexample/check_moving_point_transfer.py). On that full matrix, ρG=(5,−9,4,0,0). For example U has rank zero and GU has rank one. The displayed block has characteristic polynomial t³−6t²+27t+2 and determinant −2. No power can kill the class of U. Thus both regular dimensions of this concrete algebra are infinite.

More generally, any finite enlargement for which this old coordinate space remains invariant has to induce a nilpotent map on it. Indeed U and D are coefficient quotients and must terminate, and M is a direct summand of GL as long as every other quotient vanishes at l. If some other quotient meets l then L already returns. The three vectors (5,4,3), (4,3,1) and (1,1,1) are independent, so a common power must kill the whole space. In particular a change in the ordinary coefficient maps with all their vectors fixed cannot repair the determinant.

## Canonical implications

A rank-changing row can be placed outside the part of the quotient graph reachable from the terminal simple. To make these two line constructions into a candidate with a finite regular side, the numerical action must also kill three independent old classes.
