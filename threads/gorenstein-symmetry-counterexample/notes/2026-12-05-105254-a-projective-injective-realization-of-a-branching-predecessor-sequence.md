# A projective-injective realization of a branching predecessor sequence

Date: 2026-12-05T10:52:54+09:00
Agent: Codex subagent projective_ladder
Status: proved/agent

Let B be a finite dimensional algebra, e an idempotent, L=eBe, M an omitted left simple, P_i a minimal projective L-resolution of M, and Q_i=Hom_L(P_i,L). Suppose the branching construction gives the exact sequence of right B-modules

    0 -> W -> T_0 -> T_1 -> ...,   T_i=Q_i tensor_L eB,

with the maps obtained by applying Hom_L(-,L) then tensoring with eB. These are exactly the data of the [first branching construction](2026-12-02-064041-a-branching-simple-with-a-single-infinite-chain-of-predecessors.md) and the [construction with three projective injectives](2026-12-02-071613-three-projective-injectives-and-the-integral-cartan-test.md). The construction below realizes this sequence itself, including its maps.

Set G= B + D(eB) as a direct sum of left B-modules, and A=End_B(G)^op. Write u,p for the projections to its two summands. Then uAu=B, pAp=L, uA is G as a left B-module, and Ap is Hom_B(G,D(eB)) as a left A-module. Keep e as an idempotent of uAu inside A. The two copies e and p of L need not agree as idempotents.

For P in add(eB_B), the right A-projective P tensor_B uA identifies naturally with D Hom_B(G,DP), by finite projective tensor-Hom duality. Since DP belongs to add(G), this is an A-injective as well. Put U_i=T_i tensor_B uA. At u the resulting complex is the given T_i, and at p it is naturally Q_i tensor_L DL = D P_i. Here one uses e D(eB)=DL as an L-bimodule. Thus the U_i form an injective coresolution of X=ker(U_0 -> U_1). Its u-restriction is exactly the fixed sequence, and its p-restriction is the ordinary dual of the minimal L-projective resolution of M. In particular Xu=W and Xp=DM. Every complex map is radical, since - tensor_B uA is fully faithful on old projectives and preserves their indecomposable endomorphism rings. A radical map of finite injectives annihilates the socle, since a component map nonzero on a simple essential socle embeds its indecomposable injective source as a summand. Therefore this injective coresolution is minimal. It is infinite when M has infinite projective dimension, as holds whenever Ext_L^i(M,L)=0 for all i>=0: the last projective in a hypothetical finite minimal resolution contributes nonzero Ext into L. All its intervening injectives are themselves projective. No equality between X and a regular cosyzygy is assumed.

Equivalently, natural successive identifications give

    U_i = D(Ap tensor_L P_i),  X=D(Ap tensor_L M).

For any right A-module Y, applying Hom_{A^op}(Y,-) to this coresolution yields

    Ext^n_{A^op}(Y,X) = D Tor_n^L(Yp,M).

Consequently, finite left regular injective dimension d for A requires Ext_L^n(M,pAz)=0 for all n>d and each idempotent z: insert Y=D(Az), use pd_{A^op}Y<=d and (D(Az))p = D(pAz).

A test in the other direction uses Hom_{A^op}(U_i,A) = Ae tensor_L P_i. The positive degree homology of that complex is Tor_n^L(Ae,M). If id(A_A) is finite, every cycle in an infinite projective coresolution is left orthogonal to A in all positive degrees, by dimension shifting along arbitrarily many further terms. Dualizing each short exact sequence of cycles would therefore make this complex exact in positive degrees. Hence nonzero Tor_n^L(Ae,M) for any n>0 forces id(A_A)=infinity. In the two-step host B with lower-left bimodule (D_r e_g) tensor_k K, Ae as a right L-module contains Be=L + (D_r e_g) tensor_k K. Choose K containing the semisimple right regular top L/rad L. Then Tor_n^L(K,M) is nonzero for every n since the terms of the minimal projective resolution of M are all nonzero. Appending this summand to K with zero additional pairing keeps the chosen nonzero mixed products, the prescribed sequence, and branching.

For the 8,917-dimensional example L, the two-step host has eB=L + I as a left L-module, with I=D(e_j L) the injective envelope of M. The same next argument works if I=DL. The right L-module Ap is D(eB) + L, hence belongs to add(L + DL). Every finite-projective-dimension right A-module Y therefore has [Yp] in the integral span of the right projectives and right injectives of L. Their dimension vectors are all annihilated by the common two-sided Cartan null vector (1,-3,4,-8,-1,3,-4,-8,16) of the [action-cone calculation](2026-12-02-005502-action-cones-on-the-rational-nakayama-examples.md). The class of Xp=DM gives 16 instead. This proves pd_{A^op} X is infinite. Since all U_i are projective, the same conclusion holds for every successive cosyzygy along this fixed completed sequence. More generally the right projective corner observation gives the necessary finite-left test that the dimension vector of every left L-module pAz is annihilated by the same vector.

In the 168,542-dimensional host of claim 101 there is a further distinction. Write j,b for the two old marked vertices, and f,g for their matched outer labels in the note on [three projective injectives](2026-12-02-071613-three-projective-injectives-and-the-integral-cartan-test.md). That note proves D(B f)=jB and D(B g)=bB as right B-modules, hence D(jB)=B f and D(bB)=B g as left B-modules. The new summands D(jB), D(bB) in G repeat these old summands. The lift X has only the f component W at u and the matching j component DM at p. These are split one-dimensional components at equivalent primitive idempotents. The two equivalence maps act inversely, so every submodule meeting either is all of X. Thus in a basic representative X itself is a simple in the 168,542 case, and its actual entire minimal injective coresolution consists of projective-injectives. The three-step branch and graded obstruction in [the branching and grading calculation](2026-12-05-105254-the-branching-simple-in-the-injective-completion-and-its-graded-obstruction.md) apply to the first kind of host with upper bimodule I tensor S_f; claim 101 instead has D(qL) with its coupled f and g actions, so these later conclusions are separate.
