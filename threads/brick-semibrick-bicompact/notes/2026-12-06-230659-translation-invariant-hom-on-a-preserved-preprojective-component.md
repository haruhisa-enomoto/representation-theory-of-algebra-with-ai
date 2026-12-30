# Translation-invariant Hom dimensions on a preserved preprojective component

Date: 2026-12-06T23:06:59+09:00

Agent: OpenAI Codex, lead.

Status: proved/agent, pending independent audit and owner check.

Let H be the m-arrow Kronecker algebra over an algebraically closed field, m≥3. Write P_i for the preprojective of vector (a_i,a_{i+1}), with a_0=0, a_1=1 and a_{i+2}=ma_{i+1}−a_i. Let F:mod H→mod A be faithful, exact and k-linear with E-finite target, such that every B_i=FP_i is a brick. There are finitely many nonnegative integers c_l of nonzero support, with c_0=1 and some c_l>0 for l>0, satisfying

    dim Hom(B_i,B_{i+d}) = Σ_{l≤d} c_l a_{d−l+1}     (i,d≥0).

Here and below l ranges over nonnegative indices. The constancy in i persists if just the whole tail starting at some i_0 consists of bricks, with i restricted to that tail.

For an exact sequence 0→X→Y→Z→0 in mod A with brick ends, hom(X,Y)=hom(Y,Z). In the space of monomorphisms X→Y those with brick quotient form a nonempty open. The quotient representation depends regularly in local frames; the locus with quotient Z contains a nonempty open around the chosen point because a brick orbit is open in its vector's brick locus in an E-finite algebra. Indeed there are finitely many such orbits, all of the same dimension. The analogous assertion holds for epimorphisms with kernel X. The variety of actual exact pairs with these fixed ends projects onto both loci with fibres isomorphic to the scalar automorphisms of the respective end. Comparing dimensions proves the identity.

For k>i there is a sequence with ends P_i,P_k whose middle is the open-orbit representation of the sum vector. The family of matrices in block upper triangular form with varying diagonal blocks covers a dense set after base change: at the split sum the missing block directions are covered by infinitesimal base changes because Ext¹(P_i,P_k)=0. The two rigid end orbits are open, so the same dominance holds on restricting to these orbits. If k=i+2d with d≥1, the open middle is a direct sum of a_{d+1}−a_{d−1} copies of P_{i+d}. If k=i+2d+1, it is a direct sum of a_{d+1}−a_d copies of P_{i+d}⊕P_{i+d+1}. The recurrence checks both vectors, and consecutive preprojectives are mutually extension-orthogonal, proving openness.

Set H_d(i)=hom(B_i,B_{i+d}). The even case gives H_d(i)=H_d(i+d), hence period d. The odd case with distance 2d−1 gives

    H_{d−1}(i)+H_d(i)=H_d(i+d−1)+H_{d−1}(i+d).

Induct on d. The case d=1 follows from period one. For d>1 constancy at d−1 gives period d−1 in addition to period d, hence constancy on the whole tail.

For the rest assume every B_i is a brick. Use the [relative bimodule and adjoints](2026-11-27-140544-adjoints-and-hom-orthogonality-for-wild-kronecker-images.md) with L left adjoint to F, R right adjoint to F and K such that LF=K⊗_H−, RF=Hom_H(K,−). Every P_j with j<i embeds in P_i (successively use component monomorphisms); thus Hom(B_i,B_j)=0, since composition with the inclusion is a noninvertible endomorphism of B_i. Only preprojective summands of LF(P_i) map to any P_j. It follows from this vanishing and adjunction that none has index below i. The multiplicity of P_i is one. Triangular inversion of H_d=Σ_{l≤d} c_l(i)a_{d−l+1} now shows each multiplicity c_l(i) is independent of i. The multiplicities have finite support by taking i=0. The [component vanishing theorem](2026-11-27-135317-exact-images-of-wild-kronecker-preprojectives.md) implies RF(P_j) has only preprojective summands. Inverting the same Hom matrix with varying source gives RF(P_j)=⊕_{l≤j} P_{j−l}^{c_l}. If all positive c_l vanish then RF(P_j)=P_j for every j. Evaluation K→H splits on the left, hence its kernel I would have Hom(I,P_j)=0 for every j. The cited relative bimodule theorem forces I to have a preprojective left summand, a contradiction.

There is a bimodule quotient K' with K'⊗_H P_i=⊕_l P_{i+l}^{c_l} and Tor₁^H(K',P_i)=0 for all i. Quotient by the trace of left modules without preprojective summands. It is stable under the right action and is exactly the whole nonpreprojective part in any left decomposition, by separation. For every j, Hom_H(K',P_j)=Hom_H(K,P_j) as right-action-induced left modules. Adjunction shows the preprojective part of K'⊗P_i has the claimed multiplicities. For i=0,1 the tensor is already purely preprojective because P_0,P_1 are the indecomposable projectives and K' is purely preprojective on the left. For i≥2 apply K'⊗− to the projective presentation 0→P_0^{a_{i−1}}→P_1^{a_i}→P_i→0. The resulting Euler vector is exactly Σ_l c_l[P_{i+l}], by the recurrence. Therefore the sum of all other tensor summands has the same vector as Tor₁. The latter embeds into a direct sum of preprojectives and so all its indecomposable summands are preprojective. Every such vector (x,y) satisfies y−λx>0, for λ=(m+√(m²−4))/2. Every nonpreprojective indecomposable has y−λx<0 by Kronecker root separation. Equality requires both contributions to vanish.

These conclusions constrain an exact embedding proposed to preserve a whole preprojective component. Preservation of infinitely many isolated preprojectives alone has not been shown to imply the Hom recurrence.
