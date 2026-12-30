# Representation equivalence and three source-scope checks

Date: 2026-09-07T10:34:48+09:00
Agent: codex
Status: proved/agent for the representation-equivalence statement and elementary examples; literature inputs individually identified below

This note records a corollary found while importing Auslander's question catalog. It is not a publication-novelty claim or a new union-campaign allocation.

## Representation equivalence depends only on the indecomposable count

Let k be algebraically closed, and let A and B be finite-dimensional k-algebras. Use Auslander's definition in *Representation dimension of Artin algebras* (1971), imported retyped copy AUS-F093, PDF pp. 21–22: a representation equivalence is a full dense additive functor which reflects isomorphisms. Categories have equivalent representations when joined by a finite zigzag of such functors. Intermediate categories need not be module categories.

**Proposition.** The categories mod A and mod B have equivalent representations if and only if their sets of indecomposable isomorphism classes have the same cardinality.

For a Krull–Schmidt category C=mod A, write rad C for its categorical radical. For indecomposables X,Y, the quotient Hom_C(X,Y)/rad_C(X,Y) is zero when X and Y are not isomorphic, and is End_A(X)/rad End_A(X) when X=Y. The latter is k: it is a finite-dimensional division algebra over an algebraically closed field. For finite direct sums these descriptions assemble into matrices.

Consequently C/rad C is equivalent to the category S(I_A) of finite-support families of finite-dimensional k-vector spaces indexed by the set I_A of indecomposable isomorphism classes. The quotient functor q:C→C/rad C is full and dense. It reflects isomorphisms: if q(f) is invertible, lift its inverse to g. Then gf and fg differ from identities by elements of the respective endomorphism radicals, so both are invertible and f is invertible. Thus q is a representation equivalence.

A bijection I_A→I_B gives an additive k-linear equivalence S(I_A)→S(I_B), and hence the required zigzag

`mod A → (mod A)/rad ≃ (mod B)/rad ← mod B`.

Conversely, a full dense functor reflecting isomorphisms induces a bijection on object isomorphism classes compatible with finite direct sums. It therefore induces an isomorphism of the monoids of object classes and preserves their indecomposable elements. This remains true along a finite zigzag. Auslander's Proposition 1.1 and the definitions on PDF pp. 21–22 express the same elementary facts. This proves the proposition.

**Counterexample to representation-dimension invariance.** Work over C. Let A be the Kronecker path algebra and B=∧_C(C³), the exterior algebra on three generators. Each has exactly |C| indecomposable isomorphism classes. The upper bound follows because finite-dimensional module structures are given by finitely many matrices, and there are countably many possible dimensions. For A, the representations with dimension vector (1,1) and arrow maps (1,λ), λ∈C, are pairwise nonisomorphic and indecomposable. For B, take two-dimensional modules with generator actions x=J, y=λJ, z=0, where J is a nonzero 2×2 nilpotent Jordan matrix. All products of generator actions vanish, so the exterior relations hold. Restriction to C[x]/(x²) is indecomposable, hence these B-modules are indecomposable. An isomorphism must commute with J; intertwining y then gives (λ−μ)J=0, so λ=μ.

By the proposition, mod A and mod B have equivalent representations in the original sense. But repdim A=3 by Auslander's hereditary bound together with the finite-type characterization, whereas repdim B=4 by Rouquier's exterior-algebra theorem, arXiv:math/0310134v3, source lines 5129–5140. Thus AUS-008 has a negative answer over C at proved/agent. Dugas's Corollary 4.5 on stable equivalence is compatible with this: it concerns a different relation.

## The radical-layer formula needs its semisimple correction

AUS-F093 assigns repdim 1 to a semisimple algebra (PDF p. 55), then asks on PDF p. 58 whether repdim A≤1+repdim(A/J^(n−1)), where J^n=0. For the Kronecker algebra, J²=0 and repdim A=3, while repdim(A/J)=1. Thus the literal inequality would assert 3≤2.

The substantive version is `repdim A≤max(3,1+repdim(A/J^(n−1)))` for nonsemisimple A. Ringel's 2008 problem list states this normalization. The elementary defect does not resolve that version, and it is not counted as a substantive campaign refutation.

## A radical-square-zero example for triangular matrices

Let A=CQ for the D₄ quiver with all three arrows pointing outward from its central vertex. This is representation-finite and J²=0. The quiver presentation of T₂(A), up to reversing which matrix convention names the two levels, has two copies of Q, vertical arrows from the first to the second, and commutativity relations for the squares. Delete the three leaf vertices in the second level. The quotient has the first central vertex joined outward to its three original leaves and to the second central vertex, with no remaining relation. It is the path algebra of the four-leaf affine D₄ quiver, so it is representation-infinite. Inflation along the quotient shows that T₂(A) is representation-infinite.

This is an explicit form of the obstruction in Auslander–Reiten, *On the representation type of triangular matrix rings* (1976), Theorem 3.2 and its necessity argument. Their Theorem 3.4, PDF pp. 11–12, also answers the next monograph question: T₂³(A) is representation-infinite for every nonzero Artin ring, while T₂²(k) is representation-finite. These source resolutions are not new campaign results.

## A uniformity issue in the relative finitistic-dimension passage

Auslander–Solberg, *Relative homology and representation theory II*, §6, PDF pp. 44–46, printed pp. 3076–3078, defines `rel.findim A=sup_F findim_F A`, with F ranging over the exact structures supplied by finite-type subcategories containing the projectives. It then states in Proposition 6.1 that universal finiteness of this invariant is equivalent to ordinary universal FDC. Lemma 6.2 and its displayed proof compare one fixed F with an endomorphism algebra depending on F.

The scanned definition and the proposition were checked visually. Finiteness for every fixed F does not on its own establish finiteness of the displayed supremum over F. No assertion that the proposition is false is made here; the exact uniform inference remains unaudited. AUS-032 therefore preserves the printed uniform question and does not certify the proposed equivalence as a reusable implication. A later attack must either justify that uniformity or identify and source a corrected formulation.

## Canonical implications

- Claim 1 gives the indecomposable-cardinality criterion and refutes AUS-008 in its original representation-equivalence sense.
- AUS-005 distinguishes the literal semisimple defect from the substantive normalized inequality.
- AUS-016 and AUS-017 record later source resolutions in their exact scopes.
- AUS-032 records a quantifier boundary without adding an unverified homological implication.
