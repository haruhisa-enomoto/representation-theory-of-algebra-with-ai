# Adjoints on wild Kronecker preprojectives and an exact functor with no orthogonal image pair

Date: 2026-11-27T14:05:44+09:00
Agent: OpenAI Codex, curve discovery agent
Status: proved/agent, pending independent audit and owner check.

Write H for the path algebra of the m-arrow Kronecker quiver 1→2, m≥3, over an algebraically closed field. Let F:mod H→mod A be faithful, exact and k-linear, with adjoints L on the left and R on the right. For any nonsimple preprojective P, if LF(P) and RF(P) have the same dimension vector and F(P) is a brick, then A is E-infinite. In fact F preserves all Hom spaces between regular modules. The dual assertion holds for nonsimple preinjectives. In particular a Frobenius functor (one whose left and right adjoints are isomorphic) into an E-finite target has no such brick image. Faithfulness follows from nonvanishing of the two simple images; if the functor kills one simple it factors through restriction to the other vertex and every brick image is isomorphic to the image of the surviving simple.

## The relative bimodule

Use left modules and put M=F(H), an A-H-bimodule. Finite-dimensional Eilenberg–Watts gives F=M⊗_H−. Exactness makes M projective as a right H-module. Faithfulness makes it a generator there, since its indecomposable right projective multiplicities are the vector-space dimensions of the images of the simples. Write M∨=Hom_{Hᵒᵖ}(M,H), an H-A-bimodule. Then L=M∨⊗_A− and R=Hom_A(M,−). There is an evaluation epimorphism of H-bimodules
```
K=M∨⊗_A M → H,     φ⊗u ↦ φ(u).
```
Indeed the trace ideal of a projective generator is H. Write I for its kernel. Since the regular right H-module is projective, for each U the sequence 0→I⊗_H U→LFU→U→0 is exact. Applying Hom_H(−,V) gives
```
0 → Hom_H(U,V) → Hom_A(FU,FV) → Hom_H(I⊗_H U,V) → Ext¹_H(U,V).
```
The first map is F on morphisms by the counit adjunction. Thus for rigid U=V the third term measures exactly the increase in endomorphism dimension.

Let P_n have vector (a_n,a_{n+1}) with a₀=0,a₁=1,a_{n+1}=m a_n−a_{n−1}. P₀ is the sink simple. For i<n, dim Hom(P_i,P_n)=a_{n−i+1}≥m, and reverse Hom vanishes by the preprojective component. Write λ=(m+√(m²−4))/2. If T is a regular or preinjective indecomposable with vector t then t₁>0 and t₂/t₁<λ, by the Kronecker root classification (regular vectors are imaginary, and the preinjective vectors are the reverses of the preprojective ones). Thus for n≥1,
```
⟨dim P_n,t⟩ = a_n t₁−a_{n−1} t₂ >0 .
```
Indeed a_n/a_{n−1}>λ for n≥2, while a₀=0 handles n=1. In particular T receives a nonzero map from P_n. No nonpreprojective maps to P_n. The roots, separation and the growth conventions are the usual wild hereditary ones, as used in [the component tests](2026-11-27-063452-eventual-functor-vanishing-on-wild-hereditary-auslander-reiten-components.md).

Suppose X=LF(P_n)≅RF(P_n) and F(P_n) is a brick. Adjunction gives dim Hom(X,P_n)=dim Hom(P_n,X)=1. Only a preprojective of index ≤n can map to P_n; one of smaller index already contributes dimension at least m. Thus X contains P_n exactly once. It contains no other summand: an earlier preprojective would map to P_n, and any later preprojective or nonpreprojective receives a nonzero map from P_n. Hence LF(P_n)≅P_n and its counit is an isomorphism by surjectivity. It follows that I⊗P_n=0. Tensor-dual adjunction gives Hom_H(P_n,D(I_H))=0, so every indecomposable summand of D(I_H) is an earlier preprojective. A regular module U has no map to these; thus I⊗U=0 for every regular U. The relative bimodule sequence now gives the assertion on their Hom spaces. Two distinct nonzero projective parameter vectors for the (1,1) representations of the m arrows give regular modules of the same vector with zero Hom in both directions. Faithfulness and exactness transfer a nonzero equal-class zero-Hom pair, contradicting [the E-finiteness criterion](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md).

There is a related quantitative necessary condition even without adjoint agreement. In an E-finite target the left H-module underlying I has a preprojective summand, and the left H-module D(I_H) has a preinjective summand. For the first take the above orthogonal regular modules U,V, and their common negative translates. If I has no preprojective left summand then Hom_H(I,τ^{-r}V)=0 for large r by Kerner's negative-translate theorem and separation. The vector-space target of any map I⊗_H τ^{-r}U→τ^{-r}V receives its map from a finite sum of copies of I, so the third term of the relative sequence is zero. The translated regular pair remains orthogonal with the same vector, since translation agrees with derived translation on regulars. This is impossible in A. The dual argument uses large positive translates and Hom_H(τ^r U,D(I_H))=0 in the absence of preinjective summands. See [Kerner's lemma and its use for wild hereditary components](2026-11-27-063452-eventual-functor-vanishing-on-wild-hereditary-auslander-reiten-components.md).

In particular both dim(I⊗P_n) and dim Hom_H(I,P_n) grow at least linearly in dim P_n in an E-finite target, by the fixed preinjective summand of D(I_H) and fixed preprojective summand of I. If the two simple images have dimension at most d, the possible required summands belong to finite lists, since dim I≤(d dim H)², so the positive growth constants are uniform for fixed H,d. When FP_n is a brick the third term of the relative sequence is zero by rigidity. It says that I⊗P_n has no preprojective summand of index ≤n and, by adjunction, Hom_H(I,P_n) has only strictly earlier preprojective summands. Here Hom_H(I,P_n) is a left H-module via the right action on I. These opposite restrictions are compatible without the adjoint-agreement hypothesis.

In fact equality of the dimension vectors of LF(P_n) and RF(P_n) suffices, as claimed at the outset. The evaluation onto H splits as a *left* H-module map too. Since RF is right adjoint to LF, it is naturally Hom_H(K,−). Therefore 0→P_n→RF(P_n)→Hom_H(I,P_n)→0 is exact, in addition to the left-adjoint sequence above. At a brick define θ_n(x)=a_n x₂−a_{n+1} x₁. Every nonzero summand of I⊗P_n has strictly smaller slope than P_n and hence strictly negative θ_n. Every nonzero summand of Hom_H(I,P_n) has strictly larger slope and strictly positive θ_n (the sink simple has θ_n=a_n>0). Equality of the two adjoint vectors thus forces both excess modules to vanish. The preceding proof from I⊗P_n=0 gives the equal-class zero-Hom pair. Equivalently, in an E-finite target a brick image forces θ_n([LF(P_n)])<0≤θ_n([RF(P_n)]), since the right-dual preinjective summand gives dim(I⊗P_n)>0 for every n≥1.

## A hereditary target exhibiting the obstruction

There exists an exact faithful functor to a finite-dimensional hereditary algebra such that every preprojective and every preinjective has brick image while there is no mutually Hom-orthogonal pair of nonzero modules anywhere in the image. Moreover any ordered pair of images of the same nonzero composition class has nonzero Hom. The target itself is E-infinite.

Take B to be the path algebra of the four-vertex acyclic quiver with the following labelled arrows, specified by the assignments on a representation U=(X,Y;u₁,…,u_m), uᵢ:X→Y. Use the functor G with vertex spaces
```
a: X,    c: Xᵐ⊕Y,    b: X⊕Yᵐ,    z: Y .
```
Give a→b one arrow embedding X in its first summand and b→z the m projections onto the Y summands. Give a→c the m inclusions into its X summands and c→z one projection onto Y. Give c→b the m diagonal block maps (πᵢ:Xᵐ→X, ιᵢ:Y→Yᵐ). Add one more a→b arrow x↦(0,u₁x,…,u_m x), and one more c→z arrow (x₁,…,x_m,y)↦Σᵢuᵢxᵢ. On H-morphisms take the indicated block diagonal maps on the four spaces. These assignments are exact on vertex spaces, and a,z ensure faithfulness. Each of the two simples has image dimension m+2.

Let V=(X′,Y′;vᵢ). An arbitrary map GU→GV has values p:X→X′ at a and q:Y→Y′ at z. The first two sets of inclusions and projections force the c and b matrices to be upper triangular, with diagonal blocks pᵐ,q at c and p,qᵐ at b. The off-diagonal block at b consists of a row (h₁,…,h_m) with hᵢ:Y→X′. At c the block is a column of maps of the same shape. The m arrows c→b identify the corresponding entries of the row and column. The last two arrows give q uᵢ=vᵢ p for every i, and
```
Σᵢ hᵢuᵢ=0,        Σᵢ vᵢhᵢ=0 .
```
To identify this kernel use the hereditary extension complex for Ext¹_H(V,U): its degree-one space is ⊕ᵢHom(X′,Y), and its boundary consists of tuples uᵢα−βvᵢ with α:X′→X and β:Y′→Y. Under the nondegenerate trace pairing with ⊕ᵢHom(Y,X′), the annihilator is exactly the displayed kernel. The two off-diagonal blocks compose to zero since the diagonal blocks of pure off-diagonal maps vanish. Consequently
```
Hom_B(GU,GV) = Hom_H(U,V) ⊕ D Ext¹_H(V,U)
```
as vector spaces, with the extra summands forming a square-zero ideal on the image. This works in every characteristic.

Rigid bricks therefore remain bricks, including all preprojectives and preinjectives. If [GU]=[GV] then the a,z coordinates give a common source vector x. For x≠0 the integer form q_m(x)=x₁²+x₂²−m x₁x₂ is nonzero: its two roots in slope are irrational, since for m≥3, (m−1)²<m²−4<m². If q_m(x)>0 then Hom_H(U,V)≠0, and if q_m(x)<0 then Ext¹_H(V,U)≠0. More generally mutual Hom vanishing even for distinct vectors u,v would force both Euler pairings to vanish, since both ordinary Hom and both extensions would vanish. The difference of the pairings is ±m det(u,v), hence u and v would be proportional, and the common nonzero ray would be isotropic. This is impossible. Thus any semibrick composed of nonzero image objects has size at most one. B has a hereditary Kronecker quotient on c,b by the visible parallel arrows. This example isolates the limitation of restricting equal-class and semibrick tests to objects in one exact Kronecker image; it gives no counterexample to Démonet.
