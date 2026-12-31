# An integer mutation criterion for piecewise hereditary linear Nakayama algebras

Date: 2026-12-31T20:34:04+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

## Classification

Let A be the quotient of the path algebra of 1→2→⋯→n by any admissible ideal over a field k. Let cᵢ be the length of the i-th right projective. All ideals in question are specified by paths, since there is at most one path between two vertices. The same series thus defines an algebra over every field and a free finite-rank algebra over ℤ.

Write Pᵢ=eᵢA. Form the upper unitriangular matrix M in the order Pₙ,…,P₁. Its entry for Pᵢ followed by Pⱼ is 1 if j≤i<j+cⱼ and zero otherwise, including zero below the diagonal. This is the Euler matrix of the projectives in that order.

Use the following **finite list of starting matrices** for each n.

* Take any oriented tree on n vertices. Use the projectives of the path algebra in reverse topological order. Thus the entry for i followed by j counts paths from j to i, including identities.
* Take three directed paths of lengths p,q,r≥2 from the same source to the same sink, internally disjoint, with p+q+r−1=n. Use the same path counts except that the full source-to-sink entry is 2. This is the projective matrix of a canonical algebra with one relation between the three paths, with all coefficients nonzero. Normalize the third path to be the second minus the first.

Use all the specified orderings. A move on an ordered basis with current matrix D either negates one vector or replaces two adjacent vectors x,y by

    y − d x, x       or       y, x − d y,       d=⟨x,y⟩.

Here d is the current superdiagonal entry. Compute the new matrix by ordinary integral congruence Sᵗ D S with S the change of basis. The moves are reversible.

**Theorem.** The following conditions are equivalent.

1. A is piecewise hereditary over k, i.e. its bounded derived category is triangle equivalent to that of a hereditary abelian category.
2. M is reachable by these moves from one of the starting matrices.
3. The same Kupisch series gives a piecewise hereditary algebra over every field.

There is a terminating decision algorithm for (2), including a finite witness for a negative decision. Moreover any successful word gives a tilting complex already over the integral starting algebra, realizing the given integral linear Nakayama algebra as its endomorphism ring. The equivalence on perfect complexes works after any commutative base change.

Thus the classification for general relations is by membership in explicit integer matrix orbits, independent of characteristic. The decision procedure below has no efficiency claim. The question is from Fosse–Oppermann–Stai, [arXiv:2310.08346v1](https://arxiv.org/abs/2310.08346v1), main.tex lines 221–231. Their obstruction patterns provide much faster negative tests where applicable.

## Exceptional pairs and products

First work in the bounded derived category of a hereditary abelian category over an algebraically closed field, with finite-dimensional Hom and Ext¹. A full exceptional sequence generates the category, each term has graded endomorphism space k concentrated in degree zero, and there are no graded morphisms backwards. We use cohomological shifts and the Euler form χ(E,F)=Σₐ(−1)ᵃ dim Hom(E,F[a]).

For an exceptional pair E,F, the total morphism space from E to F is concentrated in at most one degree. Here is a proof to make explicit why this also holds for pairs obtained by mutation. Indecomposables in a hereditary derived category are shifts of objects of the heart, by splitting successive truncation triangles. Shift the pair to the heart. Put H=Hom(E,F) and V=Ext¹(E,F). The evaluation cone

    H⊗E ⊕ V⊗E[−1] → F → L

is exceptional, as is the cone of the coevaluation

    E → H*⊗F ⊕ V*⊗F[1] → R.

Indeed Hom*(E,L)=0 by evaluation, so Hom*(L,L)≅Hom*(F,L)≅Hom*(F,F) using Hom*(F,E)=0. Dually for R. These triangles also give the adjacent mutations (L,E) and (F,R), preserving generation and the exterior semiorthogonality of a longer sequence. Their classes give the two displayed moves, up to signs. Here Hom* includes every shift and V* denotes the vector-space dual.

If V≠0 then H⁰(L) surjects onto V⊗E, so indecomposability forces H⁻¹(L)=0. Consequently H⊗E→F is monic. Likewise H⁻¹(R) contains V*⊗F, so H⁰(R)=0 and E→H*⊗F is epic. If H≠0 a basis map E→F must be both monic and epic, a contradiction. This proves concentration. In particular the absolute Euler entry gives the total dimension, and a zero entry implies total vanishing.

Suppose E,F,G is an exceptional triple with all three forward Euler entries equal to one. The evaluation cone L of the pair F,G forms an exceptional pair E,L and has χ(E,L)=0. Applying Hom*(E,−) to its triangle gives the isomorphism induced by composition

    Hom*(F,G) ⊗ Hom*(E,F) → Hom*(E,G).                           (1)

In particular a nonzero composite cannot disappear in one characteristic. This argument applies to any ordered subsequence of three terms.

## Sufficiency over algebraically closed fields

For a tree start use the hereditary path algebra. For a three-arm start use the derived category of coherent sheaves on the corresponding weighted projective line, via the canonical tilting object of Geigle–Lenzing. See Lenzing–de la Peña, [arXiv:math/0611532v1](https://arxiv.org/abs/math/0611532v1), source lines 472–491 and 521–528, for the presentation and equivalence. These are full exceptional sequences of projectives in the stated ordering. Apply the given mutations and shifts. The resulting sequence E₁,…,Eₙ has Euler matrix M.

All consecutive entries are 1, because the ideal is admissible. Shift the terms successively by even shifts so that each consecutive Hom is in degree zero. This is possible by concentration and the signs of the Euler entries. For i<j with Mᵢⱼ=1, every subinterval of [i,j] has entry 1 because all subpaths of a surviving path survive. Induct on j−i using (1) on i,j−1,j. The entire composite is nonzero, spans the prescribed space and has degree zero. All zero entries give total vanishing.

The direct sum is therefore a tilting complex. Sending each arrow to its consecutive generator yields the required endomorphism algebra, with exactly the paths prescribed by c surviving. We use right projectives, so maps go in reverse arrow order, and multiplication in the endomorphism ring is composition. By tilting equivalence, A is piecewise hereditary. Equivalently the dg endomorphism algebra is quasi-isomorphic via good truncation to its degree-zero cohomology, and the Yoneda equivalence on the thick closure gives the perfect derived equivalence. All the field algebras here have finite global dimension, as is also immediate by the topological ordering of their vertices.

## Necessity over algebraically closed fields

By Happel's classification in its derived form, the alternatives are an acyclic path algebra and a canonical algebra for a weighted projective line. See the formulation in Lenzing–Meltzer–Ruan, [arXiv:2112.15587v2](https://arxiv.org/abs/2112.15587v2), FuchsianNakayamaCategory.tex lines 202–209, and Chen–Ringel, [arXiv:1606.08279v1](https://arxiv.org/abs/1606.08279v1), source lines 688–691. We only require classification up to derived equivalence. The number of vertices is fixed by the rank of K₀.

Here the small list of starting algebras follows from HH¹(A)=HH²(A)=0. We give the details. Hochschild cohomology is invariant under derived equivalence of algebras over a field, by the derived Morita invariance theorem, for instance Herscovich–Solotar, [arXiv:math/0608444v1](https://arxiv.org/abs/math/0608444v1), source lines 932–944 and 993–1001. One can use two-sided tilting equivalence here since an equivalence of perfect categories sends the regular object to a tilting complex. It is enough to use the resulting equivalence on bimodules carrying the diagonal to the diagonal.

Compute with the normalized bar complex relative to the separable algebra of vertex idempotents S. In degree d the cochains are the S-bimodule maps from J^{⊗_S d} to A, with J the arrow ideal. For d=0 take the source S. In degree d a basis is indexed by strictly increasing strings i₀<⋯<i_d for which the entire path from first to last survives. If the whole path vanishes the corner in the target is zero. Each coordinate maps the tensor of subpaths to the whole path, so the differential is the ordinary simplicial coboundary. The complex of these faces contracts to a point. Delete vertices from the left, retracting the current first vertex onto its successor. Adjoining that successor to a face containing the first is allowed, since the endpoints stay the same except for a singleton and every arrow survives. Thus the retraction is contiguous to the identity.

For an acyclic connected path algebra, independent scalings of arrows give derivations, and those among them that are inner come from vertex scalars since the centralizer of S is S. Vanishing of HH¹ forces at most n−1 arrows, hence a tree.

For a canonical algebra with t≥4 arms, use the normalization wᵢ=w₂−λᵢw₁ for the complete paths i≥3. Deform λ₄ to λ₄+ε over the dual numbers with ε²=0, keeping the other parameters fixed. The path basis with w₁,w₂ at the long corner still gives a free module basis. This is a nontrivial first-order deformation. In fact a trivialization reducing to the identity can be chosen to fix the idempotents, by conjugating two complete orthogonal systems congruent modulo ε (the sum of corresponding products is an intertwining unit). It must scale each arrow, as its corner is free of rank one. The relation for arm three forces the scalings of w₁,w₂,w₃ equal. Arm four would then force ε=0 by comparison of the two independent coefficients. If HH² were zero such a trivialization would exist, since associativity makes the ε-coefficient of multiplication a Hochschild cocycle and a linear change of basis removes any coboundary. Thus t≤3. The cases with at most two weights are of hereditary path-algebra type, including the Kronecker case, and were covered above.

Finally the braid action is transitive on complete exceptional sequences in a hereditary module category over an algebraically closed field (Crawley-Boevey) and on a weighted projective line (Meltzer, with a further proof by Alvares–Marcos–Meltzer). See [arXiv:2102.04584v1](https://arxiv.org/abs/2102.04584v1), source lines 244–262, 299–307, 454–490 and 865ff. The same holds in the derived category allowing individual shifts. Indeed each object is a shifted heart object, and mutation in the heart is represented up to shift by the evaluation or coevaluation cone. For a nonzero Hom the cone gives the shifted kernel or the cokernel by indecomposability, and for nonzero Ext¹ it gives the universal extension up to shift. For total orthogonality one swaps the pair. Moving individual shifts through the operation only shifts the resulting terms. Thus the image of the ordered projectives of A under the equivalence is reached from the standard sequence. Taking Euler matrices proves necessity. This argument uses transitivity in the hereditary category alone.

## Fields and integral realizations

Here are details that avoid a perfectness assumption on k. First, for our line algebra A, piecewise heredity over k is equivalent to piecewise heredity over its algebraic closure K. We use the Chen–Ringel criterion in the above [source](https://arxiv.org/abs/1606.08279v1), lines 441–445 and 694–701. For a connected finite-dimensional algebra over any field, failure of piecewise heredity is equivalent to existence of a path from P[1] to P for a fixed indecomposable projective P. A path uses indecomposables with successive steps either a nonzero morphism or a forward shift by one. One may pass to opposites to use right modules. Here P remains indecomposable, and all objects are bounded projective complexes. Scalar extension commutes with Hom in the homotopy category by the finite Hom complex.

Suppose there is such a path over k. For each indecomposable X its scalar extension has a single orbit of indecomposable summand types under Aut(K/k). To see this, write the endomorphism ring modulo its radical as a finite-dimensional division algebra D over k. The extended radical is nilpotent. The center Z of D is a finite field extension of k, and the reduced quotient of Z⊗ₖK is a product of copies of K indexed by embeddings Z→K. These are permuted transitively, also when there is an inseparable part. Over each factor the central simple algebra splits. Thus the simple matrix blocks of the extended endomorphism ring modulo radical are transitive, as claimed. For each nonzero morphism a nonzero component survives. By conjugating it, one can start at any previously chosen summand type. Shift steps lift directly. This gives a path over K between the specified endpoints.

Conversely, a path over K can be realized over a finite Galois extension L/k. Indeed for the given finite projective multiplicities, shift positions and path shape its existence is a first-order statement with coefficients in the prime field. Differentials, chain maps, homotopies and compositions use the path basis. Indecomposability says that the identity is nonzero and every idempotent modulo homotopy is zero or the identity. Hence there is a path over the algebraic closure of the prime field by quantifier elimination for algebraically closed fields. Choose a finite Galois extension of the prime field containing the coefficients of the complexes and maps, and take the compositum with k inside K. Indecomposability and nonzero maps descend from K, with the same path data valid over K by elementary extension. This argument avoids needing any purely inseparable extension of k.

The restriction of each of these indecomposable L-complexes to k is isotypic. Its extension back to L is the sum of the Galois conjugates, so each nonzero k-summand extends with all those isomorphism types present. Two distinct indecomposable types over k cannot acquire a common summand after extending. The off-diagonal maps between them belong to the radical of the endomorphism ring of their sum, and the scalar extension of that ideal is nilpotent, ruling out a nonzero idempotent obtained by projecting onto a common summand. Restriction preserves nonzero maps, since extending them back gives the sum of their conjugates. Taking one representative of the unique type at each step therefore gives a path over k. This proves the field comparison. Together with the two preceding sections it proves (1)–(3).

For the integral assertion use the same word on bounded projectives over the starting ℤ-algebra. Mutate with the entire finite free Hom complex in the evaluation triangle and its ℤ-dual in the coevaluation triangle. The maps are evaluation and its tensor-dual adjoint. These operations commute with all field changes. Apply the final even shifts chosen in characteristic zero. The Hom complexes after the word are bounded finite free abelian complexes. For each pair the sum of the dimensions of their cohomology groups over any field is the same zero or one, by concentration and the final matrix. In particular no integral cohomology can have torsion, by the universal coefficient sequence. Thus the Hom complexes have cohomology free in degree zero alone or are acyclic. A product of consecutive generators at a surviving entry has coefficient a unit in ℤ, since it is nonzero over every prime field by (1) after extension to the algebraic closure. The integral endomorphism ring is the asserted path quotient. Every mutation preserves thick generation integrally by its triangle, since the tensor coefficients are perfect over ℤ and the other member of the pair is retained. This proves the tilting assertion. After arbitrary commutative base change the same argument applies by splitting the integral Hom complexes as free cohomology plus contractible summands.

## Decision algorithm

Run the following two finite searches at stage h=1,2,…, stopping at the first success.

* From the finite list of starting matrices apply at most h moves, retaining the words. Stop with a positive answer if M occurs.
* Over the two-element field list bounded projective complexes with degrees in [−h,h] and multiplicities at most h of each indecomposable projective in each term. Use differentials squared to zero. Retain the nonzero indecomposables by testing idempotents in their finite homotopy endomorphism rings. Add an edge for nonzero Hom or a forward shift up to isomorphism. Stop with a negative answer if P[1] reaches P, for P=Pₙ.

These are finite operations at each stage, using only integers and binary matrices specified by c. They are mutually exclusive by the theorem and Chen–Ringel. If the first search never succeeds then the algebra fails piecewise heredity even over the two-element field. Chen–Ringel gives a finite path in that field, and all its vertices occur at some common stage since global dimension is finite. Thus exactly one search succeeds. In particular no undecidable test of non-membership in an infinite matrix orbit is being used as a subroutine. Taking the maximum terminating stage among all admissible lengths on n vertices even gives a computable cutoff depending on n alone.

## Relation to the earlier map

A 31 December forward-citation check on arXiv:2310.08346v1 returned Pavon's CHZ paper and the global-dimension paper already in the [initial map](2026-09-13-205605-recent-trends-and-questions.md). Pavon [arXiv:2509.12983v2](https://arxiv.org/abs/2509.12983v2), source lines 1735–1762, uses a narrower module-type formulation there and proves acyclicity for two-term tilting. The present proof includes the weighted-projective-line case and makes no novelty claim.
