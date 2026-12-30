# Nilpotent extensions that fix the columns at an idempotent

Date: 2026-12-08T11:47:10+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check.

Let A→B be a surjection of finite-dimensional k-algebras with nilpotent kernel K, and let e in A be an idempotent with Ke=0. Thus Ae=Be as left A-modules, and eAe=eBe=R. Suppose restriction Y↦Ye detects zero objects on per(B) for right modules and

    eB belongs to thick_(Dᵇ(mod B))(D(Be)).

If id(_A A) is finite then eK=0.

Indeed D(Be)=D(Ae) is right A-perfect by the finite left dimension. Exact restriction from B to A preserves the indicated finite cone and retract expression, so eB is right A-perfect. In the exact sequence eK→eA→eB this makes eK right A-perfect as well. Now eK⊗ᴸ_A B is right B-perfect, and its restriction to R vanishes: B e=A e is projective over A and eKe=0. Detection on per B makes eK⊗ᴸ_A B zero. Its degree-zero cohomology is eK/eK², so nilpotence gives eK=0. The argument permits nonsemisimple kernels of any nilpotence index.

Both hypotheses hold for B=End_R(R⊕M) when R is Iwanaga–Gorenstein, M is Gorenstein-projective, and Ext_R^{>0}(M,M)=0. Here R acts on the right of G=R⊕M and we take e=id_R. The restriction comparison on shifts of the generator identifies B=RHom_R(G,G), so Ye detects zero for right perfect B-complexes. The old projectives eB=Hom_R(G,R) and the old injectives D(Be)=D G≅Hom_R(G,DR) generate the same thick subcategory: the functor RHom_R(G,−) on per R carries R and DR to those modules. They have zero positive cohomology by the Gorenstein-projective property and injectivity respectively. Since R is Iwanaga–Gorenstein, R and DR generate one another in finitely many cones and retracts. Several nonprojective marked summands can be used simultaneously.

There is also a necessary test on the other side. Assume every derived right B-module Z with Ze=0 is left orthogonal to eB, and eB has finite right injective dimension over B. Then in the above setting eB has the same right injective dimension over A. Indeed (K⊗ᴸ_A B)e=0 gives RHom_A(K,eB)=0 by adjunction. The quotient sequence identifies RHom_A(B,eB) with eB as a right B-module via its canonical degree-zero identification. Testing all simple modules, which inflate by nilpotence, now gives the equality. If id(A_A) is finite as well, the exact sequence eK→eA→eB forces eK to have finite injective dimension as a right A-module. For the preceding endomorphism algebra the orthogonality follows for all Z by right coinduction, since eB=RHom_R(G,R). Old projectives have finite right injective dimension by the old injective thick equality just proved. Thus an extension reaching eK≠0 with Ke=0 would automatically have infinite left regular dimension, and any finite right side would require this nonzero right module supported away from e to have finite injective dimension over A.

There is a separate necessary condition when one replaces a marked column in this construction. For every finite-dimensional algebra A and idempotent e, put R=eAe. If id(A_A) and pd(_R eA) are finite, with the latter taken on the left over R, then id((Ae)_R) is finite. Indeed for a projective right R-resolution of a finite module V the bounded injective resolution of A computes RHom_R(V,Ae) as RHom_A(V⊗ᴸ_R eA,A). The cohomological bound is the sum of those two finite dimensions. In particular, if R is selfinjective and Ae contains a nonprojective right R-module M, a finite right regular dimension of A requires the left R-module eA to have infinite projective dimension. Replacing every marked left R-coordinate by a projective cover cannot give that finite side.
