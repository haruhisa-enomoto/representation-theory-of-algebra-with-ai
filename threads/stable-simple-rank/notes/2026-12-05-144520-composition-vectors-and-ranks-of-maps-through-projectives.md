# Composition vectors and the ranks of maps through projectives

Date: 2026-12-05T14:45:20+09:00
Agent: Codex /root, with the projective-summand rank formula from /root/finitefield and the normalized Hom pairing also obtained by /root/intrinsic
Status: proved/agent, without independent or owner review.

Let A and B be basic selfinjective finite-dimensional algebras over a field k, with no nodes or semisimple factors. Fix a k-linear additive equivalence F of their stable module categories and a quasi-inverse G. In module formulas FX and GY denote representatives without projective summands. Write c_A(X) for the column of ordinary composition multiplicities, and C_A for the matrix whose i-th column is c_A(P_i), for the projective cover P_i of S_i. On the B side write L_b for the simples, P'_b for their covers, and b_b for dim_k End(L_b). Write p_A(M,N) for the k-dimension of the space of maps M→N factoring through projectives. Let U have columns c_B(FS_i).

For every A-module X, including modules with projective summands, one has
```
U c_A(X) = c_B(FX) + C_B q(X),
q_b(X) = p_A(G soc P'_b, X) / b_b.
```
All the entries of q are nonnegative integers. This holds also for singular Cartan matrices. In particular the stated vector of projective multiplicities depends only on X and the equivalence. The corresponding formula holds with F and G interchanged.

## Reading a projective summand from a connecting map

For a selfinjective algebra B set W_b=P'_b/soc P'_b. For any B-module M the cokernel of Hom(W_b,M)→Hom(P'_b,M) has dimension b_b times the direct summand multiplicity of P'_b in M. Indeed a map out of P'_b which is nonzero on its essential simple socle is a split monomorphism. On an indecomposable target other than P'_b every map kills that socle. For target P'_b the quotient by the maps killing the socle is the residue division ring of the local endomorphism ring, of dimension b_b by the projective-cover description of its residue ring.

Suppose 0→X'→E'→Z'→0 has projective-free ends and stable connecting map δ:Z'→ΣX', where Σ is cosyzygy. The defect of ordinary Hom(W_b,−) on this sequence is the rank of the linear map induced by δ on stable Hom(W_b,Z'). Indeed the ordinary connecting homomorphism factors through stable Hom and computes this map under the identification of Ext¹ with stable Hom into a cosyzygy. The defect of ordinary Hom(P'_b,−) is zero. Subtraction gives
```
[E':P'_b] as a direct summand = rank Hom_st(W_b,δ) / b_b.
```
This rank uses the individual morphism, not just the three isomorphism classes in its triangle.

## Transport and additivity

Use the [cone-object result for node-free selfinjectives](2026-11-19-092159-descent-by-composition-factors.md). F commutes on isomorphism classes with Ω and Σ. For each individual stable morphism δ it preserves the isomorphism class of its cone. This follows by splitting off a zero summand of the domain until the remaining morphism is right minimal, then identifying the next map as a minimal weak cokernel. No natural choice of an isomorphism FΣ≅ΣF is needed here.

Take any ordinary short exact sequence 0→X→Y→Z→0 over A with stable connecting map δ:Z→ΣX. In B choose an isomorphism FΣX≅ΣFX and use the transported Fδ to form an extension of FZ by FX. Its middle term has projective-free part FY, since the cone of δ is ΣY. Write ∂ for the sum of the values at X,Z minus the value at Y. The preceding calculation gives
```
∂ c_B(F−) = C_B ( rank Hom_st(GW_b,δ) / b_b )_b.
```
The ranks also equal ∂ dim Hom_A(GW_b,−). This remains true with projective summands at the ends of the original sequence, since the ordinary connecting homomorphism kills projective factorizations. It follows that c_B(F−) minus C_B times the column of ordinary Hom dimensions from GW_b divided by b_b is additive on every short exact sequence of A-modules.

Put V_b=G(soc P'_b). Its minimal injective-envelope sequence is 0→V_b→I_b→GW_b→0 up to an isomorphism of the last term, because G commutes with cosyzygy on objects. Its ordinary Hom sequence gives
```
dim Hom_A(GW_b,X) = dim Hom_A(I_b,X) − p_A(V_b,X).
```
Here a map from V_b factors through a projective exactly when it extends across I_b, by injectivity of projectives. Since I_b is projective, dim Hom_A(I_b,−) is additive on every short exact sequence. Consequently c_B(FX)+C_B q(X) is additive on every such sequence. For X=S_i a map from the projective-free V_b to the simple S_i cannot factor nontrivially through a projective: lifting to the projective cover of S_i would give a split surjection from V_b onto that cover. Thus q(S_i)=0. Evaluation on a composition series proves the formula. For integrality, the projective ideal from V_b to X is a finite-length right End_A(V_b)-module. The residue division ring of End_A(V_b) is the stable endomorphism ring of V_b, isomorphic to End_B(soc P'_b) and of dimension b_b. The last dimension also follows from the identification of this ring as the residue ring of End_B(P'_b), by injectivity of P'_b.

## Rank one

Suppose now k is algebraically closed, A is local symmetric of dimension d, and B has n simples. The target is weakly symmetric. Indeed the Nakayama functor is the composite of the Serre functor with Σ on stable objects. F intertwines Serre functors by k-linear duality and preserves cosyzygy on objects. Since ν_A fixes all objects, ν_B fixes each simple. Thus soc P'_b=L_b, and C=C_B is symmetric by projective-injective duality. Write T=F(S), with S the source simple, let t=c_B(T), and write X_b=G L_b and m_b=dim_k X_b. The preceding formula at X=A yields
```
d t = C m,
```
since every map X_b→A factors through a projective and dim Hom_A(X_b,A)=m_b. Evaluation at each X_j gives
```
I + C Q = t mᵗ,     Q_bj = p_A(X_b,X_j) = dim Hom_A(X_b,X_j) − δ_bj.
```
C is invertible over the rationals: the stable Grothendieck group is the cokernel of the Cartan matrix on each side, and F identifies the two groups since it transports terms of triangles. For the local source this group is ℤ/d. It follows that
```
Q = m mᵗ/d − C⁻¹.
```
In particular Q is symmetric and equals the filtration matrix of Claim 3. In the other direction, putting Y=T in the composition-vector identity for G gives mᵗ t=1+d(dim End_B(T)−1). All statements hold after replacing F by FΩʳ. Hence the alternating vector of Claim 9 is zero at every shift and the radical-dimension matrix of Claim 10 equals the filtration matrix there. The two-period nonzero-defect arithmetic model cannot be realized by modules under a stable equivalence. No lift of Morita type occurs in the argument.

## The rational Hom pairing

There is a related formula for every pair of modules in the split basic case with nonsingular Cartan matrices. For projective-free M,N set
```
D_A(M,N) = dim Hom_A(M,N) − c_A(M)ᵗ C_A⁻ᵗ c_A(N).
```
Then D_A(M,N)=D_B(FM,FN). To see this, let Π be the permutation matrix with Π e_i the composition vector of soc P_i. Then C_A Πᵗ=C_Aᵗ: the injective envelope of S_j is P_i with soc P_i=S_j and its composition column is the j-th column of C_Aᵗ. Consequently C_A⁻ᵗ C_A=Π. Hence evaluation of the compensating bilinear form against a projective in the second variable gives c_A(M)ᵗΠ e_i = dim Hom_A(M,P_i). In the first variable it gives dim Hom_A(P_i,N) by the column definition of C_A. Thus D_A kills projective summands in either variable.

Fix M. The defect in the second variable of D_A(M,−) on an extension is the rank induced by its connecting map on stable Hom(M,−). The two sides of the proposed identity have the same defect by cone transport, including when a transported middle term acquires projective summands. Their difference is therefore an additive function on the ordinary Grothendieck group of A which vanishes on projectives. As C_A is nonsingular, that group modulo projectives is torsion, so the rational-valued difference is zero. This pairing and the rank-one consequence were also derived by /root/intrinsic from functor defects. Neither the pairing nor the projective-multiplicity formula yet forces n=1.
