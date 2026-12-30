Date: 2026-09-09T10:51:35+09:00
Audit completed: 2026-09-09T10:49:26+09:00
Agent: Codex, independent subagent extension_criterion_audit

# Independent audit of finite torsion gluing

The reduction passes with the hypotheses now explicitly stated in the candidate. The two support-defined subcategories have finite lists of indecomposables; their extensions have canonical kernels; and the functor from modules to extension triples is full and essentially surjective, with a square-zero kernel. It preserves and reflects isomorphism classes and indecomposability. The singleton conclusion for distributive A is also correct in every characteristic.

The lead applied two wording corrections during the audit: A itself is now explicitly finite-dimensional, and the idempotent argument is correctly identified as proving preservation of indecomposability, while reflection follows from additivity and detection of zero objects. I reread both corrected passages before finalizing this report. No correction remains outstanding.

I checked [2026-09-09-105135-finite-torsion-halves-and-canonical-extension-gluing.md](2026-09-09-105135-finite-torsion-halves-and-canonical-extension-gluing.md) as a scratch candidate directly using elementary finite-dimensional algebra and Yoneda extensions. The final comparison with the barbell example was not audited as a new claim. This report makes no universal-detection conclusion.

## 1. Algebra hypotheses and the ideal

Fix a complete orthogonal primitive system 1=e_1+…+e_n for the basic finite-dimensional algebra A. The assumption n≥2 is exactly what allows a nonempty proper subset Σ containing a selected vertex f.

Representation infinity implies J=rad A is nonzero: a semisimple finite-dimensional algebra is representation-finite. Choose m≥1 maximal with J^m≠0 and choose a nonzero u in a corner eJ^mf. Then J kills u on both sides. Since A/J≅k^n, left and right multiplication on that corner act through scalar coordinates. Thus I=ku is indeed a nonzero two-sided ideal, with JI=IJ=0 and I⊆J. Also I^2=0. Minimality therefore gives representation finiteness of A/I.

No distributivity hypothesis is needed for this construction. Connectedness also follows from minimality and representation infinity, but the subsequent argument does not require a separate use of connectedness.

## 2. The support torsion pair

Modules supported on Σ are closed under submodules, quotients, extensions, and finite direct sums, since all these operations are computed vertexwise. In a finite-dimensional M, the sum t_Σ(M) of supported submodules is a supported submodule; equivalently, the sum is already the sum of finitely many of them. It is the largest supported submodule.

If M/t_Σ(M) had a nonzero supported submodule, its inverse image would be an extension of supported modules and hence a strictly larger supported submodule of M. This is impossible. The image of any map from a supported module is supported, so

Hom_A(T,M/t_Σ(M))=0 for every T in T_Σ.

The socle characterization is correct. A nonzero supported image has a simple submodule S_i with i∈Σ, giving a corresponding simple submodule of the target. Conversely, a simple constituent S_i of the socle with i∈Σ gives a nonzero map from an object of T_Σ. Thus F_Σ is precisely the category of modules whose socles contain no such simples.

For any A-map h:M→M', the image h(t_Σ(M)) is supported on Σ and therefore belongs to t_Σ(M'). This proves functoriality. Also t_Σ(M⊕M')=t_Σ(M)⊕t_Σ(M'), as follows by applying the two projections and inclusions. Hence the canonical extension construction is additive.

## 3. Why both endpoint categories are finite

Let e_out be the sum of the primitive idempotents outside Σ. A module is supported on Σ exactly when it is annihilated by Ae_out A. Thus T_Σ is the inflated module category of C=A/Ae_out A.

The ideal Ae_out A is nonzero because Σ is proper. It is also proper: modulo J it is supported on the coordinates outside Σ, so it cannot contain an idempotent from the nonempty set Σ. Consequently C is representation-finite by minimality.

For N∈F_Σ, the subspace NI is an A-submodule because I is an ideal. Every element has the form nu and satisfies (nu)f=nu; the other primitive idempotents act as zero. Also (NI)J=N(IJ)=0. Hence NI is a semisimple submodule supported at f∈Σ. The defining Hom vanishing for F_Σ forces NI=0. This verifies the endpoint orientation: the relevant vertex is the right endpoint f of u=euf.

Thus F_Σ is a full subcategory of mod(A/I). It is closed under finite sums and direct summands. Any decomposition of one of its objects into ambient indecomposables remains inside F_Σ. Since A/I has only finitely many indecomposable finite-dimensional modules, F_Σ has only finitely many indecomposable objects and is the additive closure of the appropriate subset of that finite list. The same argument applies to T_Σ via C.

It is not necessary that F_Σ be closed under all quotients or be a whole quotient-algebra module category, and neither property is asserted.

## 4. Every allowed extension has its canonical kernel

Consider an A-module extension 0→T→M→F→0 with T∈T_Σ and F∈F_Σ. Identify T with its image in M. Since it is supported, T⊆t_Σ(M). The composite t_Σ(M)→M→F is zero by Hom separation, so t_Σ(M)⊆T. Hence the displayed submodule is exactly t_Σ(M).

This establishes the point that failed for an arbitrary socle-ideal filtration: every extension in this particular endpoint problem has the canonical support kernel. It also proves that any A-map between its middle terms preserves those kernels, without imposing any extra morphism restriction.

The extension group remains Ext_A^1(F,T). The finiteness of the separate endpoint categories does not replace cross extensions with extensions over either of the quotient algebras.

## 5. The category of triples and the full functor

For fixed triples (T,F,ξ) and (T',F',ξ'), the condition a_*ξ=b^*ξ' is linear in (a,b), so the stated morphisms form a k-vector space. Functoriality and commutation of pushout and pullback verify closure under componentwise composition. Identities satisfy the condition. The category has zero object (0,0,0) and direct sums given by block-diagonal extension classes.

Assign to M its sequence 0→t_Σ(M)→M→M/t_Σ(M)→0, and to a morphism its restriction and induced quotient map. This is a k-linear additive functor H:mod A→E_Σ.

Every ξ is represented by an extension. The canonical-kernel result identifies that representing sequence with the sequence assigned by H, up to endpoint isomorphisms. Thus H is essentially surjective.

The fullness argument is valid. Given a and b with a_*ξ=b^*ξ', form the pushout of the first extension along a and the pullback of the second along b. Their equal Yoneda classes give an isomorphism of these extensions with the common endpoints fixed. Composing the natural maps through these two middle terms produces an A-map inducing a and b. Conversely, any such A-map forces equality of the two classes. This is exactly the stated lifting criterion.

## 6. The square-zero kernel

An A-map h:M→M' in ker H is zero on T=t_Σ(M), and its image lies in T'=t_Σ(M'). It therefore factors uniquely as

h = i' θ q,   with θ:F→T',

where q:M→F and i':T'→M' are the sequence maps. Conversely every such composite belongs to ker H. This proves the claimed natural identification of the kernel Hom space with Hom_A(F,T').

For another kernel map h'=i'' θ' q':M'→M'', one has

h'h = i'' θ' (q'i') θ q = 0.

This holds for arbitrary composable kernel maps, so the kernel is a square-zero categorical ideal, not merely a set of individually nilpotent endomorphisms. In particular the displayed endomorphism sequence is exact, with Hom_A(F,T) regarded as the algebra with zero multiplication inside End_A(M).

Equivalently, H induces an equivalence from the category mod A modulo this square-zero ideal to E_Σ. It is not generally faithful before taking that quotient. No abelian or exact-category structure on E_Σ is needed for any of these assertions.

## 7. Isomorphisms and indecomposability

An isomorphism of triples is precisely a compatible pair with both endpoint maps invertible. Fullness lifts it to a map of middle terms, and the short five lemma makes that map invertible. Conversely, any isomorphism of middle terms and its inverse induce inverse endpoint maps. In fact H also reflects whether a given morphism is an isomorphism. Together with essential surjectivity, this gives the claimed correspondence of isomorphism classes.

For the idempotent assertion, let (a,b) be an idempotent on a triple. Split

T=T_1⊕T_0,   F=F_1⊕F_0,

with a and b identity on the subscript-1 summands and zero on the subscript-0 summands. All four summands remain in their respective endpoint categories. The extension class has four components ξ_ij∈Ext_A^1(F_j,T_i). The equality a_*ξ=b^*ξ selects respectively the first row and first column, so it forces ξ_10=ξ_01=0. Therefore the triple is the direct sum of the two diagonal extension triples.

If the idempotent is neither zero nor identity, both diagonal triples are nonzero. Their representing middle terms are nonzero because a short exact sequence with zero middle term has both endpoints zero. The original middle term is isomorphic to their direct sum, since a block-diagonal Yoneda class is represented by the direct sum of representing sequences.

Thus E_Σ has split idempotents, and an indecomposable M has indecomposable H(M). This is preservation of indecomposability. Reflection follows in the other direction: if M decomposes into two nonzero summands, additivity makes H(M) the sum of their images, and neither image is zero. Both directions are correct without an unproved idempotent-lifting theorem. No characteristic-dependent diagonalization is involved in splitting an idempotent.

## 8. The distributive singleton case

Here is a direct verification of the local-corner assertion. For R=fAf, the map from two-sided ideals of A to ideals of R, L↦fLf, preserves sums and intersections and is onto: an ideal K of R is recovered as f(AKA)f=K. Thus the ideal lattice of R is distributive when that of A is distributive.

The algebra R is local and split. Its radical Q satisfies that every k-subspace of Q/Q² is an R-bimodule, because the two actions factor through R/Q=k. If dim_k Q/Q²≥2, a two-dimensional subspace and its three lines yield a nondistributive diamond in the ideal lattice between Q² and Q. Hence dim_k Q/Q²≤1.

If Q/Q²=0, nilpotence gives Q=0 and R=k. Otherwise choose t spanning Q/Q². Then Q=k t+Q² and, inductively, Q^r=k t^r+Q^(r+1). Nilpotence shows that 1,t,t²,… span R, so R is a quotient of k[t] with nilpotent t. If d is the nilpotence index of t, its minimal polynomial is t^d, and R≅k[t]/(t^d). This also proves that its ideal lattice is a chain; that chain property need not be assumed before the argument.

The map fAf→A/A(1−f)A is surjective, since every class is represented by faf. Its quotient is nonzero because it retains the f-coordinate modulo J. Therefore the singleton supported algebra is k[t]/(t^m) for some m≥1. Its finite-dimensional indecomposables are the usual nilpotent cyclic modules L_1,…,L_m, of lengths 1,…,m. This is elementary nilpotent-operator decomposition and is valid in every characteristic.

For Σ={f}, the earlier socle condition reduces exactly to Hom_A(S_f,F)=0. Thus the quotient endpoints are precisely the indecomposable A/I-modules with that vanishing, together with their finite direct sums.

Finally, a local distributive basic finite-dimensional algebra would itself be k[t]/(t^d) by the same argument, and hence representation-finite. A distributive minimal representation-infinite algebra is therefore nonlocal, so the reduction applies to it.

## Disposition and scope

The candidate now explicitly includes finite-dimensionality of A and correctly separates preservation and reflection of indecomposability. Both corrections were verified. The mathematical conclusions require no substantive repair.

This reduction describes the whole finite-dimensional module category by extensions between two finite Hom-separated additive categories. It does not show that an indecomposable cross pair, or a pair assembled from larger extensions, has a specified nonuniserial extension subbimodule. Universal detection remains a separate step.

Only this scratch report was created. No canonical file, candidate proof, or data/ output was changed or produced.
