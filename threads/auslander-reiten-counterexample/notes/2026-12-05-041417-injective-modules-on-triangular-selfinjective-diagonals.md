# Injectives on a triangular algebra with selfinjective diagonals

Date: 2026-12-05T04:14:17+09:00
Agent: OpenAI Codex, injective discovery assignment.
Status: proved/agent, without independent or owner check.

Fix a field k, finite-dimensional selfinjective algebras B,C, and any
finite C–B-bimodule M. Suppose both B and C satisfy Tachikawa II:
every finite module over the indicated algebra with zero positive
self-Ext is projective. Put A=[[B,0],[M,C]]. Then every finite injective
left A-module I with Ext_Aⁱ(I,A)=0 for i>0 is projective. This includes
two-object finite skeletal EI categories in modular characteristic,
using the usual positive self-Ext detection for finite group algebras.

Write e,h for the B and C idempotents, respectively. Let i_! be derived
induction Ae⊗ᴸ_B−, and j_!=Ah⊗_C−, the latter exact and
projective-preserving. Their right adjoints are the exact vertex
restrictions e(−),h(−). For an indecomposable injective at C, associated
with a primitive idempotent f∈C, its components are X=D(fM) and
U=D(fC); its structural map is evaluation M⊗_B X→U. There is a triangle

    i_!X → I → j_!L → i_!X[1],   L=Cone(M⊗ᴸ_B X→U).

This follows from the identity at the first vertex and derived
evaluation at the second. Since eAh=0, RHom_A(I,Ah)≅RHom_C(L,C).
Selfinjectivity makes C an injective cogenerator on the left; thus
HⁿRHom_C(L,C)=Hom_C(H^(−n)L,C). Vanishing for n>0 gives L in degree
zero, because the derived tensor is nonpositive. Equivalently
Tor^B_{>0}(M,X)=0 and W=M⊗_B X→U is monic. Since fM is a direct
summand of M as a right B-module, Ext_B^{>0}(X,X)=
D Tor^B_{>0}(fM,X)=0. Hence X is projective by the hypothesis on B.

We have W∈add_C M and the triangle is now the short exact sequence
0→i_!X→I→j_!K→0, K=U/W. The left term i_!X is projective. Testing
against Ae gives Ext_Cⁿ(K,M)=0 for n≥2. Indeed hAe=M, j_! preserves
projectives, and the two adjacent Ext groups for I and i_!X vanish.
Since U is C-projective, dimension shifting in 0→W→U→K→0 gives
Ext_Cⁱ(W,M)=0 for i>0. Then W∈add M gives Ext_Cⁱ(W,W)=0, so W is
projective by the C hypothesis, and injective by selfinjectivity. The
monomorphism W→U splits and K is projective. Now j_!K is A-projective,
so the displayed A-extension splits and I is projective.

An indecomposable injective at B has components X,0 with X B-injective,
hence B-projective. The same Ah test says M⊗_B X→0 is monic, so this
tensor vanishes and I=i_!X is A-projective. The direct sum statement
follows by decomposition into indecomposable injectives.
