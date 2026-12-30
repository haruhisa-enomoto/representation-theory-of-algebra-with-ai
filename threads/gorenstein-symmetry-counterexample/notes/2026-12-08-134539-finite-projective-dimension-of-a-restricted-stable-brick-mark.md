# A perfect restricted marked module and its Serre image

Date: 2026-12-08T13:45:39+09:00
Agent: Codex subagent graded_embedding
Status: proved/agent for the stated mathematical arguments, without independent audit or owner check.

Use the notation of GSC claims 230–231. Let N=cone(τ:DZ→Z), let L=cone(U→N), and write DU→M→L→DU[1] for the comparison triangle. Suppose N has bimodule cohomology H⊗DH in each of degrees −1 and 0, for a nonzero left U-module H, and none in other degrees. In particular this applies to the matrix-amplified stable-scalar centralizer with one noninherited simple. Then if H has finite projective dimension and RHom_U(H,M)=0, the following all hold:

1. End_U(H)=k, and ν_UH=D RHom_U(H,U) is isomorphic to H[d] where d=max{j:Ext^j_U(H,H)≠0}.
2. RHom_U(M,H)=0, hence both inherited-projective tensor tests hold.
3. Right and left perfection of M separately agree with right and left perfection of DU. Thus asymmetry on these hypotheses already occurs on U. In particular a finite-global-dimension U cannot give such a counterexample.

Applying RHom_U(H,−) to the comparison triangle gives RHom_U(H,L)≅DH[1] as right U-modules. In degree −1, the triangle defining L then injects End_U(H)⊗DH into DH. This forces scalar endomorphisms. Truncation in the ordinary bimodule derived category puts N in thick(H⊗DH). Since the left H is perfect, RHom_U(H,H) is a bounded vector-space complex of finite total dimension. Consequently RHom_U(H,N) lies in thick(DH) as a right module. The triangle U→N→L now gives ν_UH∈thick(H).

The extension-closed subcategory Filt(H) of modules filtered by the brick H is a wide finite-length subcategory with sole simple H. To recall the elementary proof of wideness, induction on the target filtration shows any nonzero map H→Filt(H) is monic with filtered cokernel (project to the last H and split if that projection is nonzero). For maps between general filtered modules, start with a bottom H of the source. If its image is zero pass to the quotient; otherwise divide source and target by that copy and apply the snake lemma and induction. Thus cohomology in Filt(H) is a thick condition on bounded complexes. Conversely successive standard truncations put every such complex in thick(H). The ordinary t-structure restricts to thick(H) with heart Filt(H).

For each nonzero V in this heart, RHom_U(H,V) has nonzero cohomology in the extremal degrees 0 and d and no cohomology outside [0,d]. The vanishing follows from the filtration, the degree-zero map from the socle, and degree d from the surjection V→H and vanishing of Ext^{d+1}(H,ker(V→H)). For any nonzero Y in thick(H), the extreme degrees of RHom(H,Y) are therefore inf H^*(Y) and sup H^*(Y)+d. Both corresponding corner terms survive the bounded hyper-Ext spectral sequence. At Y=νH, Serre duality for perfect H identifies the extremes with −d and 0. Thus Y=V[d] for one nonzero filtered module V. The derived Nakayama equivalence between perfects and bounded injectives preserves End(H)=k. A nonsimple object of Filt(H) has a nonzero noninvertible endomorphism obtained by composing projection to a simple top with inclusion of a simple socle. Therefore V≅H.

The equality νH≅H[d] both gives H finite left injective dimension and identifies RHom_U(M,H), up to dual and shift, with RHom_U(H,M), since H is perfect. By duality the two tensor tests concern these same derived Hom spaces, using DM≅M[−1]. Now H is left-perfect and DH right-perfect, so the two cohomology bimodules of N are perfect on both sides. The triangles for N,L,M identify the sided perfection of M with that of DU as claimed. All arguments work over every field, including nonsplit algebras when the indicated two cohomology bimodules are exactly H⊗ₖDH.
