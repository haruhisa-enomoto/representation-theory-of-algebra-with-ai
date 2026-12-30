# Durable claims: cartan-determinant-counterexample

### 1. Necessary source-checked envelope for a split elementary counterexample

Status: proved/literature

Statement: Let `A` be a split elementary finite-dimensional algebra of finite
global dimension with `det C(A) != 1`.  Then

```text
det C(A) = -1,
gldim(A) >= 3,
J(A)^3 != 0,
```

the ordinary quiver of `A` has no loops, and `A` admits neither the positive
grading covered by Wilson nor the strongly adequate aperiodic commutative
monoid grading covered by Saorín.  For every admissible presentation and path
order to which the Green--Hille--Schroll associated-monomial theorem applies,
the associated monomial algebra has infinite global dimension.

Evidence:

- Eilenberg, Proposition 21,
  `references/derived/text/eilenberg-cohomologically-finite-dimension.txt`,
  lines 546--576; modern Artin-algebra formulation in Chen--Xi,
  `references/items/arxiv/2603.20643v2/source/arx-02606.tex`, lines 1146--1153.
- Zacharia, Theorem A,
  `references/derived/text/zacharia-cartan-gldim-two.txt`, lines 99--115.
- Fuller--Huisgen-Zimmermann, Theorem B and corollary,
  `references/derived/text/fuller-huisgen-zimmermann-gnc-cartan-1986.txt`,
  lines 580--603.
- Igusa--Liu--Paquette, strong no-loop theorem,
  `references/items/arxiv/1103.5361v1/source/arxiv-source.tex`, lines 509--530.
- Wilson, grading hypotheses and Corollary 2.3,
  `references/derived/text/wilson-cartan-graded-modules.txt`, lines 194--200
  and 545--569; Saorín, Theorem 1.8 and Corollary 1.9,
  `references/derived/text/saorin-monoid-gradings-cartan.txt`, lines 227--256.
- Green--Hille--Schroll, fixed-tip theorem,
  `references/items/arxiv/1707.07877v2/source/arxiv-source.tex`, lines 716--745.

Dependencies: none.

### 2. Split-basic finite-global-dimension algebras specialize to finite fields

Status: proved/agent

Statement: Let `A` be a finite-dimensional split-basic algebra over an
arbitrary field. If `gldim(A)<infinity`, there is a finite field `F` and a
split-basic `F`-algebra `A_F` having the same dimension, number of simples,
Cartan matrix, left and right minimal-simple Betti tables, and exact global
dimension as `A`. Thus every split-basic Cartan-determinant counterexample
over any field specializes to one over a finite field. The specialization can
be chosen in the same positive characteristic; in characteristic zero it
exists over a finite extension of `GF(p)` for every sufficiently large prime
`p`.

Evidence:

- [`2026-07-26-111930-finite-field-specialization.md`](notes/2026-07-26-111930-finite-field-specialization.md)

Dependencies: none.

### 3. Binary rank-two exclusion through dimension 35 at global dimension at most five

Status: verified-computationally (GF(2), two simples, algebra dimension ≤35, global-dimension bound five).

Statement: Over GF(2), every split-basic algebra with two simple modules, dimension at most 35 and Cartan determinant −1 has global dimension greater than five.

Evidence:

- [`2026-07-29-172959-filtered-minimality-correction.md`](notes/2026-07-29-172959-filtered-minimality-correction.md)
- [`2026-07-30-073618-corrected-binary-frontier-through-d35.md`](notes/2026-07-30-073618-corrected-binary-frontier-through-d35.md)
- [`rank-two-gf2-gldim5-through-dimension35-corrected.md`](../../results/cartan-determinant-counterexample/rank-two-gf2-gldim5-through-dimension35-corrected.md)

Dependencies: none.

### 4. An E8 trivial extension refutes the precluster Cartan criterion

Status: proved/agent

Statement: Over every field, let `H=kQ` for a bipartite orientation of the
Dynkin graph `E8`, let `A=T(H)` be its trivial extension, and let `M={}_A A`.
Then `M` is a precluster tilting module and

`det C(End_A(M))=1`,

but `M` is not cluster tilting. Therefore the Cartan-determinant criterion
asked by Marczinzik--Owens, arXiv:2505.12915v1, TeX lines 356--364, is false
in its stated generality. This does not refute the Cartan determinant
conjecture because `End_A(M)=A^op` is nonsemisimple self-injective and has
infinite global dimension.

Evidence:

- [`2026-08-06-090952-e8-trivial-extension-precluster-counterexample.md`](notes/2026-08-06-090952-e8-trivial-extension-precluster-counterexample.md)
- [`e8-trivial-extension-precluster-qpa.md`](../../results/cartan-determinant-counterexample/e8-trivial-extension-precluster-qpa.md)

Dependencies: none.

### 5. Quadratic descent splits the Cartan determinant into two sectors

Status: proved/agent

Statement: Let `L/k` be quadratic separable and let a semilinear involution
`tau` act freely on the primitive idempotents of a split basic
finite-dimensional `L`-algebra `A`.  In orbit-representative order write

```text
C(A)=[P Q; Q P].
```

For `B=A^tau` one has

```text
C(B)=P+Q,
det C(A)=det(P+Q) det(P-Q),
gldim(B)=gldim(A).
```

Thus sectors with `det(P+Q)=det(P-Q)=-1` would turn a determinant-one split
cover of finite global dimension into a nonsplit counterexample.

Evidence:

- [`2026-08-10-020209-quadratic-descent-and-first-filtered-obstruction.md`](notes/2026-08-10-020209-quadratic-descent-and-first-filtered-obstruction.md)
- Saorin, *Monoid gradings on algebras and the Cartan determinant
  conjecture*, Theorem 1.8 and Corollary 1.9
- Burgess--Fuller--Green--Zacharia, *Left monomial rings---a generalization
  of monomial algebras*, Corollary 2.4(iv)

Dependencies: none.

### 6. Finite-global-dimension corners of Artin algebras of global dimension at most two

Status: proved/agent; not independently audited or owner-checked

Statement: Let R be an Artin algebra with gldim R≤2. Every nonzero idempotent corner eRe of finite global dimension has determinant one. Also, if B is an Artin algebra, M a finite B-module and either Sub(M) or Fac(M) has finitely many indecomposables up to isomorphism, then finite global dimension of End_B(M) implies det C(End_B(M))=1. This includes every nonzero finite module over a representation-finite Artin algebra.

Evidence:

- [`2026-11-19-092434-gldim-two-corners-close-partial-generators-and-graded-semilinear-boundaries.md`](notes/2026-11-19-092434-gldim-two-corners-close-partial-generators-and-graded-semilinear-boundaries.md)
- Q. Tang, *A note of the Cartan determinant conjecture*, `hexagon:2610.00537v1` (2026)
- Q. Tang, *Cartan determinants for almost laura, quasi-laura, semilinear clannish and piecewise Bäckström algebras*, `hexagon:2611.00062v1` (2026)

Dependencies: none.

### 7. A gap longer than the homology amplitude detects finite total simple Tor

Status: proved/agent; not independently audited or owner-checked

Statement: Let K be a proper connective dg algebra with a section of its split basic top E, and H_i(K)=0 for i>h. Vanishing of Tor^K(E,E) in degrees n through n+h for n≥0 implies vanishing in every degree ≥n. In a degreewise finite locally free strictly augmented nonnegative family with fixed such top and uniform h, finite total simple Tor is open.

Evidence:

- [The Tor window, openness and lifts of hereditary data](notes/2026-11-19-154111-a-finite-tor-window-and-specialization.md)

Dependencies: none.

### 8. An ordinary realization of every split basic proper connective source

Status: proved/agent, unaudited.

Statement: Over a field k, a proper connective dg category with n generating objects whose degree-zero algebra is split basic on these objects and whose Hom cohomology is concentrated in [−r,0] admits an ordinary split basic realization with n+r simples. Its Cartan determinant equals the original signed Euler determinant, and it has finite global dimension exactly when the source is smooth. It preserves Ext between the original simples and the reduced mixed complex.

Evidence:

- [One scalar vertex per cohomological degree and the square-zero examples](notes/2026-11-20-013506-one-scalar-vertex-per-degree-for-every-proper-connective-source.md)
- [Composition determinants over separable residue fields](notes/2026-11-20-021648-transitive-top-socles-and-ordinary-realization-over-separable-residues.md)

Dependencies: none.

### 9. A smooth proper negative-definite perpendicular to one exceptional module

Status: proved/agent (unaudited).

Statement: Over ℚ the right perpendicular to a three-term exceptional complex over a 14-dimensional directed algebra of global dimension two is smooth and proper with Euler matrix −I₂ in an integral basis. It has no tilting generator. Two projected arrow cones jointly generate it, and a contravariant involution exchanges them up to shift.

Evidence:

- [The exceptional complex, duality and two primitive objects](notes/2026-11-20-021648-a-smooth-negative-definite-perpendicular-and-its-duality.md)
- [Universal extensions, three hereditary slices and the mixed-degree family](notes/2026-11-20-022004-hereditary-slices-and-universal-extensions-in-the-negative-perpendicular.md)
- [The obstruction to reflection by exceptional mutations and tensor permutations](notes/2026-11-20-022004-mutation-and-tensor-attempts-to-realize-the-axis-exchange.md)
- [Finite certificate](../../results/cartan-determinant-counterexample/2026-11-20-negative-definite-perpendicular.md)
- [Joint generation, graded morphisms and the obstruction for all two-projective representatives](notes/2026-11-20-030631-primitive-generators-of-the-negative-perpendicular.md)
- [Three-term rigidity and the two remaining endpoint shapes](notes/2026-11-20-030631-three-term-presilting-complexes-require-a-mixed-endpoint.md)
- [Rational Hom and module certificates](../../results/cartan-determinant-counterexample/2026-11-20-projected-axis-generators.md)

Dependencies: none.

### 10. Ordinary modular fixed matrix algebras realize the full positive-characteristic problem

Status: proved/agent, unaudited.

Statement: For any finite-dimensional basic algebra B over any field of characteristic p, one can construct a Loewy-length-two module V of (C_p)³ such that End(V⊕k) over the group algebra has one additional split simple, the same Cartan determinant and, for finite d=gldim B, global dimension max(2,d+1). Infinite global dimension is preserved. B itself is an ordinary fixed subalgebra of a matrix algebra for a group of order 2p³ for odd p or 192 for p=2.

Evidence:

- [Three square-zero operators, the heredity ideal and the exact dimension shift](notes/2026-11-20-033249-a-modular-matrix-centralizer-with-one-added-simple.md)
- [The cyclic dg action and the untwisted skew product](notes/2026-11-20-033839-strict-modular-invariants-and-the-untwisted-skew-product.md)

Dependencies: none.

### 11. A four-vertex smooth algebra with no geometric nonnegative grading

Status: proved/agent, unaudited.

Statement: In every characteristic an eight-parameter socle deformation of the four-vertex 2,503-dimensional algebra has constant simple Betti matrices and global dimension nine and isomorphic exchanged leaf corners. With all parameters nonzero, every geometric nonnegative grading is trivial. Its ordinary Cartan determinant is +1 and numerical orbit determinant is −1.

Evidence:

- [A single socle relation excluding positive gradings](notes/2026-11-20-062805-one-socle-product-excluding-positive-gradings-on-four-vertices.md)
- [All geometric nonnegative gradings and the rank-four maximal torus](notes/2026-11-20-062805-a-smooth-four-vertex-algebra-with-only-trivial-geometric-nonnegative-gradings.md)
- [The transferred differential over the parameter ring](notes/2026-11-20-065334-simple-tor-and-filtration-obstructions-for-the-ordered-deformations.md)
- [The obstruction on the second radical layer](notes/2026-11-20-062805-the-ideal-size-needed-to-symmetrize-the-second-radical-layer.md)

Dependencies: none.

### 12. At most four simples, radical fourth power zero and global dimension at most three

Status: proved/agent, unaudited.

Statement: Every split-basic finite-dimensional algebra A over an arbitrary field k with at most four simple modules (n≤4), J(A)⁴=0, and gldim(A)≤3 satisfies det C(A)=+1.

Evidence:

- [Unconditional positive Cartan determinant for rank-four Loewy-four algebras of global dimension at most three](notes/2026-11-21-220819-rank-four-loewy-four-gldim-three-positivity.md)

Dependencies: none.

### 13. Universal Sylow-2 classification of finite-group smash-product Cartan determinants

Status: proved/agent, unaudited.

Statement: Let M be an invertible matrix over ℤ[G] for a finite group G, and take the determinant in the regular representation. It is +1 if a Sylow 2-subgroup is noncyclic. For odd |G| it equals the determinant in the trivial character. For a nontrivial cyclic Sylow 2-subgroup it equals the product of the determinants in the trivial and unique quadratic characters. This applies to the graded Cartan unit of a split-basic finite-global-dimension G-graded algebra with homogeneous radical and primitive idempotents of degree 1_G.

Evidence:

- [Universal Sylow-2 classification of finite-group smash-product Cartan determinants](notes/2026-11-21-224030-universal-sylow-two-classification-of-smash-product-cartan-determinants.md)

Dependencies: none.

### 14. Finite-global-dimension endomorphism algebras over tame hereditary algebras

Status: proved/agent, unaudited.

Statement: Let H be a finite-dimensional tame hereditary algebra over any field, and let M be a finite H-module. If End_H(M) has finite global dimension, its Cartan determinant is one. The same conclusion holds for products of representation-finite and tame hereditary algebras.

Evidence:

- [Cartan determinant one for all finite-global-dimension endomorphism algebras over tame hereditary, tame concealed, domestic/tubular canonical, and tubular algebras](notes/2026-11-21-230600-tame-hereditary-and-tubular-endomorphism-positivity.md)

Dependencies: 6.

### 15. Codimension-1 finite-global-dimension corner rigidity and homological-ideal equivalence

Status: proved/agent, unaudited.

Statement: Let R be basic finite-dimensional of finite global dimension over any field and delete one simple type v, retaining the nonzero corner B=eRe. Then B has finite global dimension if and only if Extʳ_R(Sᵥ,Sᵥ)=0 for every r>0, equivalently R/ReR is the residue division algebra at v and Re⊗ᴸ_B eR→ReR is a quasi-isomorphism. In this case det C(B)=det C(R) and (C(R)⁻¹)ᵥᵥ=1.

Evidence:

- [The finite-length heart argument and Klapproth's primitive-idempotent result](notes/2026-12-02-221831-ext-degrees-at-a-two-vertex-deletion.md)
- [Why vertex deletion uses a basic representative](notes/2026-11-26-005236-single-vertex-deletion-and-basic-representatives.md)

Dependencies: cartan-determinant-proof:12.

### 16. Odd-order skew group algebras preserve the Cartan determinant

Status: proved/agent, unaudited.

Statement: Let A be a finite-dimensional algebra of finite global dimension over an algebraically closed field k. Let a finite group G of odd order prime to char(k) act by k-algebra automorphisms preserving a complete set of primitive orthogonal idempotents. Then det C(A*G)=det C(A). If the action is free on these idempotents, the fixed algebra also has the same Cartan determinant.

Evidence:

- [Exact skew-group Lefschetz determinant formula, odd-order sign invariance, and Burnside 2-group reduction](notes/2026-11-21-235200-exact-skew-group-lefschetz-determinant-and-odd-order-invariance.md)

Dependencies: none.

### 17. Two-simple negative algebras at global dimension at most four

Status: proved/agent, unaudited.

Statement: Over every field a split-basic algebra with two simples, global dimension at most four and determinant −1 must have global dimension exactly four and even Loewy length L≥6. After ordering the primitive idempotents, the last nonzero radical layer has e₀J^(L−1)e₁≠0 and e₁J^(L−1)e₀=0.

Evidence:

- [Unconditional closure of all odd Loewy lengths for rank-two global-dimension-four algebras and arbitrary-rank diagonal Loewy-peak positivity](notes/2026-11-21-235800-rank-two-gldim-four-odd-loewy-closure.md)
- [`2026-07-24-152612-rank-two-gldim3-maximal-loewy-obstruction.md`](notes/2026-07-24-152612-rank-two-gldim3-maximal-loewy-obstruction.md)

Dependencies: none.

### 18. Endomorphism determinants over short radical filtrations

Status: proved/agent, unaudited.

Statement: Let Λ be finite dimensional with separable semisimple quotient S and radical J. Suppose J²=0, or Λ is self-injective with J³=0. If the separated hereditary algebra [[S,0],[J/J²,S]] is a product of representation-finite and tame hereditary algebras, every finite module M with End_Λ(M) of finite global dimension has det C(End_Λ(M))=1.

Evidence:

- [Universal endomorphism Cartan reduction for radical-cube-zero self-injective algebras (including all bipartite trivial extensions T(H)) to separated hereditary algebras](notes/2026-11-22-000500-radical-cube-zero-self-injective-endomorphism-reduction.md)

Dependencies: 14.

### 19. Deleting an exceptional simple preserves finiteness and determinant

Status: proved/agent, unaudited.

Statement: Let A be a basic finite-dimensional algebra over a field, with gldim A=d. If a simple Sᵥ has no positive self-extension and e=1−eᵥ≠0, then gldim(eAe)≤d+max(0,pd_A(Sᵥ)−1). Every simple of a counterexample of minimal rank over its field has a nonzero self-extension in some degree at least two.

Evidence:

- [Arbitrary residue rings and the correction for a projective simple](notes/2026-12-02-221831-ext-degrees-at-a-two-vertex-deletion.md)
- [Universal exceptional-simple deletion, arbitrary-Loewy-length gldim <= 3 peak deletion, and rank-two gldim = 4 radical-filtration closures](notes/2026-11-22-012000-exceptional-simple-deletion-arbitrary-loewy-gldim-three-and-n2-gldim-four-bounds.md)

Dependencies: 15.

### 20. The degree-zero part of a graded homotopy pushout controls its determinant

Status: proved/agent (unaudited).

Statement: Let C→A and C→B be weight-preserving maps of nonnegatively weight-graded finite-dimensional algebras of finite global dimension. Their derived free product P=A *_C^L B has weight-zero part P₀ equivalent to A₀ *_(C₀)^L B₀. If P is proper, its Euler determinant equals that of P₀.

Evidence:

- [Core-weight-0 homotopy pushout obstruction, same-side C-projective amalgamated free product rigidity, rank-1 X^2=2X unification, and flat A!=B / both-injective pushout scans](notes/2026-11-22-014000-core-weight-zero-same-side-projective-and-rank-one-pushout-obstructions.md)

Dependencies: none.

### 21. Rigid modules over gentle algebras

Status: proved/agent (unaudited).

Statement: Let Λ be a finite-dimensional gentle algebra over any field and M a finite Λ-module with Ext¹_Λ(M,M)=0. Its endomorphism algebra is Morita equivalent to a split-basic algebra that becomes gentle over the algebraic closure. If End_Λ(M) has finite global dimension, it has Cartan determinant one.

Evidence:

- [Arbitrary-gldim gentle Ext^1-rigid/tau-rigid arrow-subdivision theorem, universal symmetric 2-term presilting & Brauer-graph rigidity, and all-characteristic skewed-gentle positivity](notes/2026-11-22-020000-arbitrary-gldim-gentle-symmetric-brauer-and-skewed-gentle-positivity.md)

Dependencies: none.

### 22. Presilting endomorphism algebras over hereditary and piecewise hereditary algebras

Status: proved/agent, unaudited.

Statement: For any finite-dimensional hereditary algebra H over any field and any presilting complex X in Dᵇ(mod H), finite global dimension of End(X) implies det C(End(X))=1. The same holds for piecewise hereditary algebras over an algebraically closed field and for their presilting complexes over a perfect field when End(X) is split basic. Here presilting means Hom(X,X[m])=0 for every m>0.

Evidence:

- [Universal presilting and self-orthogonal Cartan positivity over arbitrary wild hereditary, piecewise hereditary, quasi-tilted, and arbitrary-genus curve categories](notes/2026-11-22-061500-wild-hereditary-piecewise-hereditary-and-curve-presilting-positivity.md)

Dependencies: 6.

### 23. Ext degrees required for a sign change on deleting two simples

Status: proved/agent, unaudited.

Statement: Let R be basic finite-dimensional over any field, and let R and the nonzero corner obtained by deleting two vertices have finite global dimension and opposite Cartan signs. Both cross-Ext degree sets of the omitted simples are nonempty. Write w₁₂,w₂₁ for their widths (largest minus least degree), and a₁,a₂ for the respective highest self-Ext degrees. Then a₁,a₂≥2 and either min(w₁₂,w₂₁)≥min(a₁,a₂) or max(w₁₂,w₂₁)≥max(a₁,a₂).

Evidence:

- [Ext degrees and the shifted hearts](notes/2026-12-02-221831-ext-degrees-at-a-two-vertex-deletion.md)

Dependencies: 15.

### 24. Properness of derived amalgams with mutual bimodule comparisons

Status: proved/agent, unaudited.

Statement: Let C→A, C→B be maps of finite-dimensional algebras over a field, with C of finite global dimension. Assume each map extends across the other along a C-bimodule map. For Eᵢ=cofib(C→i), the derived amalgam is proper exactly when A⊗ᴸ_C(E_B⊗ᴸ_C E_A)^{⊗ᴸn} vanishes for some n. For split-basic finite-global-dimension inputs of determinant one with matched primitive idempotents, a negative determinant of C(A)⁻¹+C(B)⁻¹−C(C)⁻¹ forces exponential growth of the total homology dimensions of the even alternating summands.

Evidence:

- [Alternating derived tensors, including arbitrary diagonal doubles](notes/2026-12-02-222717-derived-amalgams-with-mutual-bimodule-comparisons.md)

Dependencies: none.

### 25. Binary Cartan matrices through five simples

Status: proved/agent using a finite support lemma verified-computationally, unaudited.

Statement: If a finite-dimensional algebra over any field has finite global dimension, at most five simple types, and every composition-multiplicity Cartan entry is zero or one, its Cartan determinant is one. No splitness or Loewy-length assumption is needed.

Evidence:

- [Path reduction and proof](notes/2026-12-02-222717-five-simple-algebras-with-binary-cartan-matrix.md)
- [Exact five-vertex support calculation](../../results/cartan-determinant-counterexample/five-simple-binary-cartan.md)

Dependencies: none.

### 26. Endomorphisms of thin modules on trees and unicyclic quivers

Status: proved/agent, unaudited.

Statement: Let Q be a connected finite acyclic quiver of undirected cycle rank at most one. Take a finite sum M of pushdowns of finite connected thin representations of the universal covering tree and of indecomposable local systems extended by zero from connected supports containing the unique cycle. This includes sums of thin indecomposable Q-modules. If End(M) has finite global dimension, det C(End(M))=1. On a tree the conclusion for thin summands holds without the global-dimension hypothesis.

Evidence:

- [Ordering subtrees, deck displacements and local systems](notes/2026-12-02-222717-thin-modules-over-tree-and-unicyclic-hereditary-hosts.md)

Dependencies: none.

### 27. Positive Cartan sectors for three thin conjugate pairs

Status: proved/agent using the arrow-weight lemma verified-computationally, unaudited.

Statement: Let a semilinear involution over a separable quadratic field extension act freely on the six primitive vertex idempotents of a split basic algebra of finite global dimension. Suppose diagonal corners have dimension one and all corners between distinct vertex orbits have dimension at most one. Both Cartan determinants on the invariant and anti-invariant rational spaces equal one, with arbitrary dimensions allowed between mates.

Evidence:

- [Positive grading, the asymmetric obstruction and four-pair examples](notes/2026-12-02-222717-cartan-sectors-for-three-thin-conjugate-pairs.md)
- [Arrow weights on all 729 graphs](../../results/cartan-determinant-counterexample/six-vertex-arrow-weights.md)

Dependencies: 5.

### 28. Determinant comparison at a corner in global dimension three

Status: proved/agent, unaudited.

Statement: Let R be a basic finite-dimensional algebra over any field with gldim R≤3 and let B=eRe be a nonzero proper corner of finite global dimension. Assume pd(Re_B), pd(_B eR)≤1 and Torᵢᴮ(Re,eR)=0 for i>0. Then H=R/ReR has global dimension at most seven and det C(R)=det C(B)det C(H). If H has exactly two simples then det C(R)=det C(B). In particular a three-simple algebra with one diagonal Cartan entry one satisfies CDC at global dimension at most three.

Evidence:

- [Multiplication kernel and the two-simple argument](notes/2026-12-02-225352-square-zero-derived-tensor-at-a-scalar-corner.md)

Dependencies: none.

### 29. Reduction of the binary Cartan conjecture to rational algebras

Status: proved/agent, unaudited.

Statement: CDC for finite-dimensional algebras over all fields whose composition Cartan matrices have only zero and one entries is equivalent to CDC for such algebras over Q. For sufficiency one may restrict to strongly connected basic algebras with a common number-field residue at all vertices. A negative block can be transferred with the same matrix and without increasing its global dimension.

Evidence:

- [Characteristic-zero lift, splitting of division rings and number-field specialization](notes/2026-12-02-230601-number-field-transfer-for-binary-cartan-matrices.md)

Dependencies: none.

### 30. Cartan signs for two-term silting complexes over low-dimensional hosts

Status: proved/agent, unaudited.

Statement: Over any field, for any basic two-term silting complex T over a finite-dimensional algebra A with gldim A≤2, the Cartan determinant of End(T) is one. For gldim A≤3 the signs of End(T) and A agree if the matrix of the spaces Hom(Tᵢ,Tⱼ[−1]) has rational rank at most one. This includes a single irreducible left or right silting mutation of the regular generator.

Evidence:

- [Rank-one determinant identity and silting heart](notes/2026-12-02-230658-rank-one-kernels-at-tor-dimension-four.md)
- [Comparison at Tor dimension three](notes/2026-12-02-225352-square-zero-derived-tensor-at-a-scalar-corner.md)

Dependencies: 6.

### 31. Tensor powers and the ordinary determinant at Tor dimension four

Status: proved/agent, unaudited.

Statement: Let Q be a proper connective dg algebra over a field, with homology only H=H₀ and K=H₁, split basic H, and all simple right–left Tor over Q vanishing above degree four. If every derived tensor power of K over Q is concentrated in degree zero, H has finite global dimension exactly when some power is zero. In this case det C(H) equals the signed Euler determinant of Q. For a sum of external bimodules K=⊕Lᵢ⊗ₖRᵢ the equivalent criterion is acyclicity of the graph with arrows j→i when Rᵢ⊗_H Lⱼ≠0.

Evidence:

- [Discrete powers, the acyclicity criterion and the silting example](notes/2026-12-02-231049-discrete-tensor-powers-at-tor-dimension-four.md)

Dependencies: none.

### 32. Trace bounds at an idempotent corner

Status: proved/agent, unaudited.

Statement: Let A be a finite-dimensional algebra of finite global dimension, O=eAe and H=A/AeA. If O surjects onto k[x]/(xᵐ), then dim HH₁(H)≥ceil(m/2)−1, sharply over every field. For split basic A, m≤3 whenever H admits a monomial presentation or all diagonal components of (rad H)² vanish. More generally if H=B/U for a finite-dimensional split monomial algebra and a radical ideal, the kernel of U/[B,U]→HH₀(B) has dimension at least the number of positive j≤m/4 nonzero in k. For any representation-finite quotient R of O with split indecomposable endomorphism residues, HH₁(H) surjects onto HH₁ of its stable Auslander algebra when A is split basic. In characteristic p the span of radical p-th powers in the cocenter of O has dimension at most dim HH₁(H). For split basic A the span of the p²-th powers is bounded by the nullity of the Connes map HH₁(H)→HH₂(H), whose injectivity implies m≤2p.

Evidence:

- [Stable maps and the sharp length-three bound](notes/2026-12-03-040740-opposite-stable-maps-and-a-fourth-power-corner-quotient.md)
- [Monomial complements and vanishing diagonal products](notes/2026-12-03-040900-monomial-complements-and-the-cartan-sign-of-a-conjugate-cycle.md)
- [Socle binomials and the rank test for arbitrary monomial covers](notes/2026-12-03-041114-socle-binomial-covers-and-truncated-trace-coefficients.md)
- [Transfer to stable Auslander algebras](notes/2026-12-03-040956-hochschild-homology-transfer-to-stable-auslander-algebras.md)
- [Marked Hochschild chains and the multiplication kernel](notes/2026-12-03-041114-marked-hochschild-chains-of-a-complementary-quotient.md)
- [The Connes differential and the ideal trace](notes/2026-12-03-035412-connes-differentials-at-a-truncated-corner.md)
- [Powers in the corner cocenter](notes/2026-12-03-014731-powers-in-the-cocenter-of-an-idempotent-corner.md)
- [Ideal trace, sharpness, and the restriction on two-vertex quotients](notes/2026-12-02-233859-a-truncated-polynomial-quotient-of-an-idempotent-corner.md)

Dependencies: 15.

### 33. Hereditary coefficient actions at Tor dimension four

Status: proved/agent, unaudited.

Statement: Let Q be a proper connective dg algebra with homology only H=H₀ and K=H₁, split basic H, and all simple right–left Tor vanishing above degree four. If the left or right H-action on K factors through a hereditary quotient of H and H has finite global dimension, the signed Euler determinant of Q equals det C(H). In particular simultaneous mutation of projectives over a split basic host of global dimension at most three preserves the sign at finite global dimension if deleting the unmutated vertices gives a hereditary quotient.

Evidence:

- [Hereditary quotient and the application to simultaneous mutation](notes/2026-12-02-234610-hereditary-quotients-and-tor-dimension-four.md)
- [Eight-vertex negative endomorphism algebras at infinite global dimension](notes/2026-12-02-234610-simultaneous-mutations-with-negative-ordinary-determinant.md)

Dependencies: none.

### 34. A uniserial diagonal corner in a two-simple algebra

Status: proved/agent, unaudited.

Statement: Let A be basic and finite dimensional of finite global dimension over k, with two simples. If one diagonal corner is uniserial and A is split, det C(A)=1. With separable residues it suffices that the complementary residue be central, or that the uniserial residue be central and deleting its vertex give a semisimple quotient. A nonsemisimple uniserial corner under these hypotheses has length two and forces both residues to be central. In the split case each crossing module has exactly one simple summand over the dual numbers, all its other summands being free. With both corners uniserial the split algebra has global dimension at most three.

Evidence:

- [Basic presentations when both corners are uniserial](notes/2026-12-02-233859-a-truncated-polynomial-quotient-of-an-idempotent-corner.md)
- [Corrected scope for a nonsplit complementary residue](notes/2026-12-03-023952-the-complementary-quotient-in-the-nonsplit-two-simple-results.md)
- [Multiplication kernel, crossing modules and the fourth radical layer](notes/2026-12-03-001414-one-uniserial-corner-and-the-hochschild-kernel.md)
- [Geometric cycles and the determinant congruence with division residues](notes/2026-12-03-001526-skew-uniserial-corners-with-one-split-residue.md)

Dependencies: 15, 32, 35.

### 35. Multiplication kernels at a split semisimple idempotent quotient

Status: proved/agent, unaudited.

Statement: Let A be split basic of finite global dimension, O=eAe for a sum e of m primitive idempotents, and A/AeA split semisimple. For complementary primitive fᵢ let Kᵢⱼ be the kernel of multiplication fᵢAe ⊗_O eAfⱼ → fᵢAfⱼ. Then Σᵢ dim Kᵢᵢ = dim HH₀(O)−m. When O is the dual numbers, acyclicity of the off-diagonal support of (dim Kᵢⱼ) suffices for det C(A)=1 in arbitrary rank.

Evidence:

- [Hochschild localization and the Cartan formula](notes/2026-12-03-001414-one-uniserial-corner-and-the-hochschild-kernel.md)

Dependencies: none.

### 36. Descent for geometrically piecewise hereditary algebras

Status: proved/agent, unaudited.

Statement: Let k be perfect and A a finite-dimensional k-algebra which becomes piecewise hereditary over an algebraic closure. Then det C(A)=1. For a weighted projective line of any weight type, the Euler form restricted to the common fixed subspace of any finite group of real Euler isometries has positive determinant.

Evidence:

- [Invariant Euler forms for canonical and hereditary types](notes/2026-12-03-001620-fixed-euler-forms-of-geometrically-piecewise-hereditary-algebras.md)

Dependencies: none.

### 37. Two simples with a square-zero diagonal corner

Status: proved/agent, unaudited.

Statement: Let A be split basic of finite global dimension over any field with two simples. If one diagonal corner has square-zero radical of dimension at most three, det C(A)=1.

Evidence:

- [Square relations and a bound on cyclic cubic tensors](notes/2026-12-03-003133-square-zero-corners-of-dimension-at-most-four.md)
- [Hochschild dimension and the determinant formula](notes/2026-12-03-002850-cubic-hochschild-classes-at-a-square-zero-corner.md)
- [The extremal quadratic case in arbitrary rank](notes/2026-12-03-014850-maximal-symmetric-quadratic-relations-at-a-square-zero-corner.md)

Dependencies: 34–35.

### 38. Two simples and a diagonal Cartan entry at most four

Status: proved/agent, unaudited.

Statement: Every split basic two-simple algebra of finite global dimension over any field has Cartan determinant one if either diagonal Cartan entry is at most four. A four-dimensional Frobenius local corner with radical layers (1,2,1) cannot occur at either sign in this finite-global-dimension class. For the corner k⟨x,y⟩/(x²,y²,yx), positive sign requires dim Tor₁ between the crossing modules over the corner to be three.

Evidence:

- [The monomial corner and the complete dimension-four reduction](notes/2026-12-03-005042-two-simple-cartan-entries-through-four.md)
- [Traces of regular modules over Frobenius corners](notes/2026-12-03-004554-traces-of-regular-modules-at-a-four-dimensional-frobenius-corner.md)
- [Nonrealizability of the characteristic-two exterior plane](notes/2026-12-03-005223-the-characteristic-two-exterior-plane-as-a-two-simple-corner.md)

Dependencies: 32, 34–35, 37.

### 39. Generator endomorphisms over a hereditary trivial extension

Status: proved/agent, unaudited.

Statement: For any hereditary finite-dimensional H and generator G over T(H)=H⋉DH, finite global dimension of End(G) implies its Cartan determinant is a product of the Cartan determinants of two finite-global-dimension H-module endomorphism algebras. In particular the sign is positive for representation-finite and tame hereditary H. For any finite-dimensional H and inflated X, finite global dimension of End_T(T⊕X) forces H and End_H(X) to have finite global dimension, and its determinant is the product of theirs. For H=kQ with Q connected acyclic, adjoining a single inflated vertex projective Pᵢ to T(H) gives finite-global-dimension endomorphisms exactly for a path rooted at an endpoint i.

Evidence:

- [The two hereditary factors](notes/2026-12-03-010538-generator-endomorphisms-over-hereditary-trivial-extensions.md)
- [Marked vertex classification and the affine E₈ negative construction](notes/2026-12-03-011746-a-marked-projective-over-a-hereditary-trivial-extension.md)

Dependencies: 14.

### 40. The center action on stable endomorphisms

Status: proved/agent, unaudited.

Statement: For a split basic symmetric O and basic projective-free U, suppose A=End_O(O⊕U) is split basic of finite global dimension, and put H=End_O(U) modulo morphisms through projectives. The natural map Z(O)/soc O→Z(H) has kernel dimension dim HH₁(H) and cokernel dimension at most dim HH₂(H). In particular it is an isomorphism if H has finite global dimension. When O is local and H is split directed, the only nonsemisimple possibility is the Auslander algebra of the dual numbers.

Evidence:

- [Tensor duality, localization and the center map](notes/2026-12-03-010802-centers-of-stable-endomorphism-algebras-over-symmetric-hosts.md)

Dependencies: none.

### 41. Factoring nonzero radical products

Status: proved/agent, unaudited.

Statement: Let A be split basic with a Peirce basis of the radical whose nonzero products belong to the basis up to scalar. Suppose a composable basis word is nonzero whenever all its adjacent pairs multiply nontrivially. Then det C(A)=1 at finite global dimension. More precisely finite global dimension is equivalent to acyclicity of the zero-product transitions on those basis elements with nonzero homology of their normalized factorization complexes. If a group of symmetries permutes the basis lines, the determinant is +1 on each real isotypic summand of the vertex representation.

Evidence:

- [Equivariant factorization and the deletion of zero-product vertices](notes/2026-12-03-022529-exchanged-line-configurations-on-a-wild-star.md)
- [Bar factorization, scalar twists and applications to wild subspace quivers](notes/2026-12-03-011220-factorizations-of-radical-morphisms-and-wild-star-endomorphisms.md)

Dependencies: none.

### 42. Geometric gradings over arbitrary fields

Status: proved/agent, unaudited.

Statement: Let A be a finite-dimensional algebra of finite global dimension over any field. Its Cartan determinant is one if a geometric basic representative can reach an algebra with acyclic support between distinct vertices by repeatedly taking the degree-zero algebra of a nonnegative grading. Under this hypothesis every complex multiplicity determinant of the normalized geometric Cartan is one for every group of realizable linear or semilinear label permutations. The assertion allows arbitrary inseparable residue extensions.

Evidence:

- [Successive degree-zero algebras, descent and a two-step example](notes/2026-12-03-055235-successive-degree-zero-algebras-and-cartan-determinants.md)
- [The geometric commutator ideal, graded filtrations and determinant identity](notes/2026-12-03-014000-geometric-gradings-and-the-commutator-ideal.md)

Dependencies: none.

### 43. Global dimension and label actions of field forms

Status: proved/agent, unaudited.

Statement: Among field forms of a fixed geometric basic algebra admitting one finite-global-dimension form, finite global dimension is equivalent to absolute Cartan determinant one, and its finite value is the same for all forms. Geometric simple Betti numbers have polynomial growth. Every subgroup of the permutation group generated by geometric linear symmetries and the original Galois action occurs as the label action of a finite-global-dimension form over a finitely generated ground-field extension. For algebras geometrically derived equivalent to a fixed finite-global-dimension algebra over an algebraically closed constant field F, every Cartan sign over any extension of F occurs over F(t), with the same geometric basic algebra and label group.

Evidence:

- [The local degree formula and geometric syzygies](notes/2026-12-03-014457-global-dimension-of-forms-and-growth-of-geometric-syzygies.md)
- [Tilting complexes over algebraically closed constants and forms over F(t)](notes/2026-12-03-045129-isotrivial-tilting-forms-over-a-rational-function-field.md)
- [Generic forms realizing prescribed permutation subgroups](notes/2026-12-03-015157-realizing-geometric-vertex-permutations-by-generic-forms.md)
- [Split subalgebras for the normalized Cartan matrix](notes/2026-12-03-014756-split-subalgebras-realizing-the-normalized-cartan-matrix.md)

Dependencies: 42.

### 44. Infinitesimal field forms and split realization

Status: proved/agent, unaudited.

Statement: For the field form defined by a vertex-fixing p-nilpotent derivation δ on a split basic algebra and uᵖ=t, the corresponding algebra of differential operators with Pᵖ=s has the same global dimension and Cartan determinant, with the split and radicial residue labels exchanged. A negative determinant in finite global dimension yields an ordinary split counterexample if either the fixed corner or the twisted moving corner has finite global dimension, or if p is odd and δ has degree −1 for a ℤ/p grading with the vertices in degree zero. For p=2 and this grading the same conclusion holds if either signed determinant is positive: the difference of even and odd Peirce dimensions on the fixed corner, or on the derivation constants of the moving corner.

Evidence:

- [Vertex thickenings and reduction at a finite-global-dimension corner](notes/2026-12-03-011220-infinitesimal-field-forms-and-vertex-module-resolutions.md)
- [Two split covers and their signed corner determinants in characteristic two](notes/2026-12-03-022529-complementary-split-covers-in-characteristic-two.md)
- [Transfer and cyclic separabilization](notes/2026-12-03-015314-differential-operators-and-cyclic-gradings-in-inseparable-descent.md)

Dependencies: 8.

### 45. Specialization to rational function fields

Status: proved/agent, unaudited.

Statement: In characteristic p put r=max(1,max dim Ω_(E/k)) over the simple residue centers E of a finite-dimensional k-algebra of finite global dimension. There is an algebra over 𝔽ₚ(t₁,…,tᵣ) with the same global dimension, number of simples and Cartan determinant. One variable suffices for all perfect fields. Every finite-global-dimension algebra over any extension of ℚ̄ has an algebra over ℂ(t) with the same three invariants. For separable residues in characteristic p every cyclic fixed determinant is realized over 𝔽ₚ with the same global dimension. A cyclic Galois sign from characteristic zero occurs over 𝔽ₚ for a positive-density set of primes.

Evidence:

- [Specializing cyclic permutations to finite-field Frobenius](notes/2026-12-03-023242-finite-field-realization-of-cyclic-label-signs.md)
- [Hilbert specialization preserving separable and inseparable degrees](notes/2026-12-03-015756-specialization-with-prescribed-inseparable-rank.md)

Dependencies: none.

### 46. Reduction from ℂ(t) to large prime characteristics

Status: proved/agent, unaudited.

Statement: A counterexample over ℂ(t) exists if and only if counterexamples of uniformly bounded dimension exist over 𝔽̄ₚ(t) for infinitely many primes p, equivalently over 𝔽ₚ(t) for every sufficiently large p. In reduction from ℂ(t) one can preserve the full composition Cartan matrix and the multiplicities in every minimal simple resolution.

Evidence:

- [Reduction of the center curves and bounded-dimension ultraproducts](notes/2026-12-03-022706-reduction-modulo-primes-over-the-complex-rational-function-field.md)

Dependencies: 45.

### 47. Minimal negative Galois groups and quadratic extensions

Status: proved/agent, unaudited.

Statement: CDC over all fields is equivalent to CDC over separably closed fields together with invariance of the Cartan determinant under all separable quadratic scalar extensions at finite global dimension. If a negative sign becomes positive over a separable closure, an intermediate field with negative sign can be chosen whose label group has a cyclic normal subgroup of odd order and nontrivial 2-power index, with positive sign for every proper subgroup. For a strict split action such an odd normal subgroup can be removed when its order is invertible and its conjugation powers occur in the cyclotomic Galois image of the coefficient field.

Evidence:

- [Brauer relations, odd-index normal subgroups and the two-orbit S₃ matrix](notes/2026-12-03-022951-minimal-galois-groups-for-a-negative-cartan-determinant.md)
- [Cyclotomic correction on a skew group algebra and the purely semilinear case](notes/2026-12-03-023637-cyclotomic-correction-for-an-odd-normal-subgroup.md)

Dependencies: 43.

### 48. Fixed Euler determinants of numerical symmetries of varieties

Status: proved/agent, unaudited.

Statement: Every finite group of numerical Euler isometries has positive fixed Euler determinant on a smooth connected complex projective variety of odd dimension. The same holds in even dimension when the canonical or anticanonical class is ample and rational cohomology is spanned by algebraic classes, in particular when the variety admits an ordinary tilting object.

Evidence:

- [Serre duality, primitive intersection forms and surface examples](notes/2026-12-03-022529-numerical-euler-isometries-and-fourier-transforms.md)

Dependencies: none.

### 49. A scalar orbit under a cyclic symmetry

Status: proved/agent, unaudited.

Statement: In a split basic finite-global-dimension algebra, let a strict cyclic action act freely and transitively on a set X of scalar-corner vertices and fix each other label. If the quotient deleting X is semisimple, the entire X-corner is semisimple. On the natural three-label and sign two-label orbits of S₃, no split finite-global-dimension algebra with these label symmetries has Cartan blocks 2J−I, 2J, 3J, 4J−I, where J is all ones in each block. The five-label exclusion also applies to Galois label actions on a split finite-global-dimension geometric algebra.

Evidence:

- [Corner traces, the complementary quotient and the five-simple exclusion](notes/2026-12-03-023820-the-five-simple-symmetric-group-candidate-and-its-scalar-corner.md)

Dependencies: 35.

### 50. Frobenius criteria in bounded algebra dimension

Status: proved/agent, unaudited.

Statement: For each dimension bound D the primes admitting a counterexample over 𝔽ₚ, and those admitting one over some field of characteristic p, are each determined outside finitely many primes by Frobenius conjugacy classes in a finite Galois extension of ℚ. The first set is infinite exactly when a characteristic-zero counterexample of dimension at most D has cyclic label image. The second has density one exactly when a counterexample of dimension at most D exists over an extension of ℚ̄.

Evidence:

- [Strata of radical laws, fixed labels and prime-field twists](notes/2026-12-03-031003-frobenius-tests-in-bounded-algebra-dimension.md)

Dependencies: none.

### 51. PAC ground fields for minimal negative groups

Status: proved/agent, unaudited.

Statement: Any counterexample yields one in the same characteristic over a countable pseudo-algebraically closed field whose absolute Galois group is (∏_{ℓ|m} ℤ_ℓ)⋊B for odd m and a finite-rank free pro-2 group B acting through a finite 2-group. In characteristic zero the field can be taken algebraic over ℚ. In characteristic p it can have finite imperfection degree. The residue division rings are fields.

Evidence:

- [Realizing the projective cover of a minimal negative label group](notes/2026-12-03-031201-pac-fields-with-minimal-galois-groups.md)

Dependencies: 45, 47.

### 52. Fixed points and Laurent series fields

Status: proved/agent, unaudited.

Statement: In bounded dimension, counterexamples over an r-fold iterated complex Laurent series field correspond to abelian label 2-groups on smooth strata of marked algebra structures with at most r generators, negative determinant on orbit sums and a fixed point on a smooth equivariant compactification. A negative algebra over ℂ(t) with normal cyclic Sylow 2-subgroup of its label group has negative determinant at some completion. For fixed D the existence of a counterexample of dimension at most D over ℂ((t)) is equivalent to existence over the maximal unramified extension of ℚₚ for infinitely many p, or for all sufficiently large p. For all sufficiently large p the test over 𝔽ₚ is equivalent in the same bound to existence over ℚₚ with cyclic label group.

Evidence:

- [Equivariant arcs, local-field transfer and ramification of the label cover](notes/2026-12-03-031627-laurent-series-fields-and-fixed-points.md)

Dependencies: none.

### 53. The two-primary tower of finite fields

Status: proved/agent, unaudited.

Statement: For K algebraic over 𝔽ₚ put a=sup{n : 𝔽_(p^(2ⁿ))⊆K}. CDC over K is equivalent to CDC over 𝔽_(p^(2ᵃ)) for finite a and over 𝔽̄ₚ for infinite a. A common dimension bound supplies counterexamples over every finite field of characteristic p if and only if a counterexample with separable residues and cyclic geometric label image exists over some extension of 𝔽̄ₚ.

Evidence:

- [Cyclic parity and negative signs at unbounded two-primary degrees](notes/2026-12-03-032519-the-two-primary-tower-of-finite-fields.md)

Dependencies: none.

### 54. A central uniserial corner opposite a conjugate cycle

Status: proved/agent, unaudited.

Statement: Suppose a finite-global-dimension algebra with separable semisimple residue has one retained geometric corner k[x]/(xˡ), l>1, and a single transitive complementary orbit of size r>1. A strict linear cyclic action of order r prime to the characteristic cannot rotate these labels while fixing the retained idempotent. Negative ground and positive geometric determinant cannot occur if the quotient quiver is a single oriented cycle with one arrow per step, or if the quotient is radical square zero on two exchanged vertices with a positive number of arrows in each direction. For a disconnected union of single-arrow oriented cycles and even r, a sign change requires a C₄ permutation action, l=3 and two disjoint radical-square-zero two-cycles, outside characteristic two. In this remaining case every geometric linear algebra automorphism fixing the retained label fixes all labels. Over a ground field containing algebraically closed constants the geometric derived class must vary, and the geometric algebra has nonzero second Hochschild cohomology. Over ℂ(t) every inertia-stable ordinary order in its geometric basic algebra has singular reduction at every branch on the minimal splitting cover.

Evidence:

- [Connected-cycle exclusion and the remaining disconnected shape](notes/2026-12-03-040900-monomial-complements-and-the-cartan-sign-of-a-conjugate-cycle.md)
- [The skew group obstruction to a linear half-turn](notes/2026-12-03-045003-the-four-site-cubic-algebra-has-no-linear-label-symmetry.md)
- [Bad reduction on the ramified label cover](notes/2026-12-03-051824-bad-reduction-at-every-branch-of-the-four-site-cover.md)
- [Derived forms over the constants](notes/2026-12-03-045129-isotrivial-tilting-forms-over-a-rational-function-field.md)
- [Higher Tor over the disconnected quotient](notes/2026-12-03-042352-higher-tor-on-two-disconnected-two-cycles.md)
- [The cubic two-cycle multiplication kernel](notes/2026-12-03-035924-the-multiplication-kernel-opposite-a-truncated-cycle.md)
- [Connes differentials and the multiple-arrow quotient](notes/2026-12-03-035412-connes-differentials-at-a-truncated-corner.md)
- [Truncation and length bounds](notes/2026-12-03-033310-dimension-bounds-opposite-a-conjugate-cycle.md)
- [Strict cyclic actions on a uniserial corner](notes/2026-12-03-032320-dual-numbers-opposite-a-truncated-cycle.md)

Dependencies: 32, 34.

### 55. Higher Auslander symmetries and negative Euler reflections

Status: proved/agent, unaudited.

Statement: On the type-A higher Auslander algebra A(n,d), 1≤d<n, an enhanced self-equivalence preserving the shifted distinguished higher cluster collection acts on K₀ by a signed Serre power. On A(12,6) an explicit integral Euler reflection permutes an integral basis and has negative fixed determinant. Over an algebraically closed field of any characteristic, no enhanced self-equivalence whose square is isomorphic to the identity induces any rank-one reflection in a negative Serre-fixed line on this lattice. Every finite-order linear lift is excluded in characteristic two and over characteristic-zero fields in which −1 is a nonsquare. For Galois descent in characteristic two with numerical image generated by such a reflection, the quadratic label extension must be the constant extension obtained by adjoining 𝔽₄. In every characteristic, a linear or semilinear lift cannot stabilize a tilting object connected to a categorical image of the standard projectives by two-term silting transitions.

Evidence:

- [Exterior powers, the Koszul equivalence and the cluster collection](notes/2026-12-03-033541-higher-auslander-symmetries-and-a-negative-euler-reflection.md)
- [Secondary trace, the middle Serre pairing and lifting the kernel](notes/2026-12-03-033541-secondary-trace-excludes-involutive-negative-reflections.md)
- [The Witt class and the obstruction to finite-order lifts](notes/2026-12-03-035924-the-witt-class-of-the-middle-serre-pairing.md)
- [Semilinear descent and exponential graph-homology growth](notes/2026-12-03-035924-semilinear-reflections-and-entropy-in-characteristic-two.md)
- [Tilting objects under mutation](notes/2026-12-03-035924-silting-mutation-and-stable-negative-reflections.md)
- [Integral reflection certificate](../../results/cartan-determinant-counterexample/higher-auslander-reflection.md)

Dependencies: none.

### 56. Cartan determinants in flat orders over complete discrete valuation rings

Status: proved/agent, unaudited.

Statement: For a finite free algebra over a complete discrete valuation ring with special fiber of finite global dimension g, the generic fiber has global dimension at most g and the same composition Cartan determinant. The two fibers have equally many simple classes, and the diagonal matrices of their residue division-ring dimensions have the same Smith invariants. Any characteristic-p counterexample admitting a flat mixed-characteristic lift, in particular one with vanishing third Hochschild cohomology over its ground field, yields a counterexample over ℚ.

Evidence:

- [Lattice resolutions, projective base change and mixed-characteristic obstructions](notes/2026-12-03-034936-cartan-signs-in-flat-orders-with-regular-special-fiber.md)
- [Mixed-characteristic transfer for forms of rigid tilting hosts](notes/2026-12-03-041827-mixed-characteristic-lifting-for-forms-of-a-rigid-tilting-host.md)
- [Characteristic-zero specialization and restriction of scalars](../cartan-determinant-proof/notes/2026-10-24-022210-field-specialization-and-frobenius-signs.md)

Dependencies: none.

### 57. Cartan determinants for forms of weighted projective planes

Status: proved/agent, unaudited.

Statement: Over every field, a finite-dimensional algebra geometrically derived equivalent to the standard 2-canonical algebra of a Geigle–Lenzing projective plane has Cartan determinant +1 for all weights and characteristics. For n≥4 lines the standard algebra has HH¹=0 and dim HH²=2n−8 over every field, and its flat deformations over local Artinian rings or complete discrete valuation rings are induced by lifting the line equations. On the Euler lattice of a Geigle–Lenzing projective plane with weights pᵢ and Σ(1−1/pᵢ)≠3, the Euler form on the common fixed space of every finite group of real Euler isometries has positive determinant, in any characteristic. If the sum equals three and the characteristic is zero or prime to all the weights, positivity holds for finite numerical groups induced by enhanced autoequivalences, including semilinear ones. The latter conclusion also holds for categories with the coherent cyclic Serre cover by a twisted projective K3 surface specified in the proof.

Evidence:

- [Ordinary deformations of the interval algebra and the ground sign in wild characteristic](notes/2026-12-03-042255-cartan-determinants-for-forms-of-weighted-projective-planes.md)
- [The tangent space to the line arrangement and formal versality](notes/2026-12-03-042146-hochschild-deformations-of-weighted-lines-in-a-plane.md)
- [The four-line algebra in arbitrary characteristic](notes/2026-12-03-042146-four-weighted-lines-in-arbitrary-characteristic.md)
- [Weighted projective planes, canonical covers and fixed Euler forms](notes/2026-12-03-041114-weighted-projective-planes-and-k3-covers.md)

Dependencies: 56.

### 58. Deleting simples with extensions through degree two

Status: proved/agent, unaudited.

Statement: If Λ and eΛe have finite global dimension over any field and Extⁿ between omitted simples vanishes for n≥3, there is a sequence of single-vertex deletions from Λ to eΛe through finite-global-dimension corners. In particular their Cartan determinants agree. Over a split algebra it suffices that the omitted simples admit shifts putting all positive extensions in degrees one and two. For a group of linear or semilinear symmetries preserving the omitted set, the omitted Euler block of a split algebra is connected to the identity through invertible real matrices commuting with the label permutations. Adjoining any collection of complete ordinary Auslander–Reiten sequences to a finite-global-dimension endomorphism algebra preserves finite global dimension and its Cartan sign.

Evidence:

- [The deletion sequence and the path of Euler matrices](notes/2026-12-03-050007-deleting-simples-with-extensions-through-degree-two.md)
- [Complete Auslander–Reiten sequences and the mesh determinant](notes/2026-12-03-045003-adjoining-complete-auslander-reiten-sequences.md)
- [Negative partial meshes in stable tubes and their singular corners](notes/2026-12-03-050441-negative-principal-mesh-minors-in-stable-tubes.md)

Dependencies: 15, 23.

### 59. Positive gradings of the extensions between omitted simples

Status: proved/agent, unaudited.

Statement: For a split finite-global-dimension algebra and a finite-global-dimension corner, the two Cartan determinants agree if every positive Ext between the omitted simples has degree in [δ,3δ−1] for some δ≥2. This also holds on the fixed space of every label action preserving the omitted set and the graded Ext dimensions. For a tensor product of split finite-global-dimension algebras it suffices that the omitted tuples have pairwise Hamming distance at least δ≥2 and the sum of the factor global dimensions is at most 3δ−1.

Evidence:

- [The graded bar argument and alternating classes in tensor powers](notes/2026-12-03-045233-separated-deletions-in-tensor-products.md)

Dependencies: 15.

### 60. Cartan signs in a tensor square with exchanged factors

Status: proved/agent, unaudited.

Statement: Let a finite group H act by automorphisms on a split finite-global-dimension algebra. For every irreducible real H-representation ρ of real Schur type in the vertex space, let mρ be its multiplicity and sρ the Cartan determinant sign on its multiplicity space. On the tensor square, the fixed sign under diagonal H and exchange of the two factors is the product of sρ to the powers mρ+1. A strictly positive integral unimodular 49-by-49 matrix with |H|=48 realizes a negative sign for the full group on the square and determinant +1 for every proper subgroup of the enlarged group. There is a basic 64-simple ordinary algebra over ℚ with determinant −1 over ℚ and +1 at every completion. The same holds over F(t) for every algebraically closed F and for a suitable finite F in each prime characteristic. These realizations have infinite global dimension. Every multiplication on the 49-vertex seed requires global dimension at least four or infinity. Two nonnegative 48-label variants have negative determinant on the 59 orbit sums of the exchanged tensor square. The 712-dimensional table forces infinite global dimension with its specified symmetry and the 900-dimensional table forces it for every multiplication.

Evidence:

- [The nonnegative 48-label lifts and directed extensions](notes/2026-12-03-055608-directed-extensions-and-two-nonnegative-48-vertex-cartan-tables.md)
- [Periodic simple in a six-vertex retract](notes/2026-12-03-054417-a-periodic-six-vertex-retract-in-the-sparse-tensor-square-construction.md) and [the common-neighbor obstruction](notes/2026-12-03-055608-a-total-order-at-a-common-scalar-reciprocal-neighbor.md)
- [Both full corners at the order-three subgroup are singular](notes/2026-12-03-061134-singular-fixed-and-moving-corners-for-the-quaternion-representation.md)
- [The Serre operator for any permutation lattice with this orientation](notes/2026-12-03-054555-a-three-adic-restriction-on-the-serre-operator-of-the-tensor-square-seed.md)
- [Wreath powers and the order-24 quotient group](notes/2026-12-03-055608-ordinary-wreath-cartans-and-reduction-by-the-central-involution.md)
- [The faithful corner and representation type](notes/2026-12-03-055608-faithful-corners-and-representation-type-on-the-49-vertex-table.md)
- [Integral matrix construction](notes/2026-12-03-051824-an-integral-cartan-matrix-with-negative-swapped-square.md) and [exact certificate](../../results/cartan-determinant-counterexample/integral-swap-detector.md)
- [Full subgroup signs and the ordinary algebras over ℚ and ℂ(t)](notes/2026-12-03-051931-a-negative-cartan-determinant-positive-at-every-completion.md)
- [A nongradable realization and its self-extensions](notes/2026-12-03-052315-a-nongradable-multiplication-on-the-49-vertex-matrix.md)
- [Necessary conditions in global dimension four](notes/2026-12-03-052437-the-49-vertex-cartan-matrix-in-global-dimension-four.md)
- [Symmetric invariant tensors, an order-48 group and the integral obstruction](notes/2026-12-03-045003-swapped-tensor-squares-and-real-multiplicity-spaces.md)

Dependencies: none.

### 61. Multiplication relations through a semisimple corner

Status: proved/agent, unaudited.

Statement: For a split basic algebra with radical J and a semisimple corner eAe, let Wᵢⱼ be the dimension of the image of the kernel of eᵢAe⊗_{eAe}eAeⱼ→eᵢAeⱼ on reducing both crossing factors modulo J², for vertices i,j outside e. Simple Tor in degree 2m has dimension matrix at least Wᵐ entrywise. Finite global dimension therefore requires the directed graph of W to be acyclic, also after passing to orbits of any symmetries preserving e. At a scalar vertex w, the nonscalar vertices with w as sole reciprocal neighbor must be totally ordered by their nonzero corners. A reciprocal neighbor has nonzero corners in both directions.

Evidence:

- [The total order, sharp crossing dimensions and examples](notes/2026-12-03-055608-a-total-order-at-a-common-scalar-reciprocal-neighbor.md)
- [Bar cycles from crossing relations and their primitive parts](notes/2026-12-03-052211-relations-through-a-semisimple-corner-in-the-simple-bar-complex.md)

Dependencies: none.

### 62. Ordinary stable endomorphism rings of surface hypersurfaces

Status: proved/agent, unaudited.

Statement: Over every field, a finite-global-dimension algebra has Cartan determinant one if its geometric basic algebra is the ordinary stable endomorphism algebra of a maximal Cohen–Macaulay collection at a completed simple elliptic surface hypersurface. For an even-dimensional complete equicharacteristic isolated hypersurface of finite Cohen–Macaulay type with residue coefficient field, every partial stable Hom matrix is positive semidefinite. For odd-dimensional isolated hypersurfaces with residue coefficient field, finite global dimension of such a stable endomorphism algebra forces semisimplicity.

Evidence:

- [Filtered deformations and ordinary module adjunctions on the 32-dimensional quartic table](notes/2026-12-03-064239-ordinary-deformations-and-module-adjunctions-on-the-elliptic-quartic.md)
- [Simple elliptic cones, weighted quartic and sextic examples, and arbitrary forms](notes/2026-12-03-055608-cartan-determinants-for-stable-endomorphism-algebras-on-simple-elliptic-cones.md)
- [Two explicit selections on the cubic](notes/2026-12-03-055608-negative-cartan-units-on-a-completed-cubic-cone.md)
- [Curve ideals on triangle cusps and a mixed example of determinant −4](notes/2026-12-03-061134-stable-endomorphisms-of-curve-ideals-on-triangle-cusps.md)
- [Auslander–Reiten triangles and the stable Hom matrix](notes/2026-12-03-055608-ordinary-stable-endomorphism-algebras-of-isolated-hypersurfaces.md)

Dependencies: 42.

### 63. Square-zero extensions with transitive return labels

Status: proved/agent, unaudited.

Statement: Let Γ be split of finite global dimension and let A be a square-zero extension by a sum of external bimodules Xᵢ⊗ₖYᵢ. If a transitive permutation group on the indices preserves all dimensions Tor⁽Γ⁾ₙ(Yᵢ,Xⱼ), then A has finite global dimension exactly when every Yᵢ⊗ᴸ_Γ Xⱼ vanishes. In that case the Cartan determinant is unchanged. Without transitivity a negative correction at finite global dimension requires a strongly connected component of the graph i→j defined by nonzero middle Tor in some degree which remains cyclic after deleting any one of its vertices. For any finite monoid M, finite global dimension of kM requires that the characteristic divide none of its maximal subgroup orders.

Evidence:

- [Exceptional projection, Schützenberger characters and the cycle condition](notes/2026-12-03-061134-exceptional-projection-and-high-degree-returns-in-monoid-algebras.md)
- [The top generator in the return algebra and the monoid cocenter](notes/2026-12-03-055608-finite-monoid-algebras-and-transitive-families-of-external-returns.md)

Dependencies: none.

### 64. Split realization of the Cartan sign of a linear involution

Status: proved/agent, unaudited.

Statement: For a split basic finite-global-dimension algebra over a field of characteristic different from two and a linear involution permuting primitive idempotents, its Cartan determinant on the invariant label space is the ordinary determinant of a split finite-global-dimension algebra over the same field. Over an algebraically closed field the same holds for any linear Morita self-equivalence whose square is isomorphic to the identity. For a linear lift with square in the connected automorphism group over an algebraically closed field of characteristic different from two, the label permutation has either a strict lift or an order-four lift reversing a torus grading and squaring to its parity. A quadratic semilinear label permutation need not have a linear lift, even in a connected family of global dimension three.

Evidence:

- [The two real eigenspaces on an even grading cover](notes/2026-12-03-064558-cartan-determinants-on-even-grading-covers.md)
- [Connected squares and the quaternion subgroup](notes/2026-12-03-064239-lifting-an-involution-with-square-in-the-connected-automorphism-group.md)
- [Scalar twists, tensor powers and the degree-five exclusion for the specified cyclic-four trace signs](notes/2026-12-03-064239-scalar-twists-and-tensor-permutations-of-a-cyclic-order-four-action.md)
- [The three split algebras and their determinant identity](notes/2026-12-03-060153-realizing-the-fixed-cartan-sign-of-a-linear-involution-by-split-algebras.md)
- [Inner squares, scalar anomalies and actions of order four](notes/2026-12-03-061134-outer-involutions-and-cyclic-order-four-actions.md)
- [Semilinear families and the projective fixed-law locus](notes/2026-12-03-061134-semilinear-label-permutations-and-fixed-points-of-algebra-laws.md)

Dependencies: 42, 60.

### 65. The orbit determinant for two exchanged pairs in a heredity order

Status: proved/agent, unaudited.

Statement: Let g permute the labels of a split basic algebra by at most two transpositions, fixing all other labels. If g commutes with the Cartan matrix and takes some complete heredity order to another complete heredity order of the same algebra, the Cartan determinant on orbit sums is +1. This includes any linear or semilinear symmetry with this label action on a split quasi-hereditary algebra. Six-vertex Cartan matrices of dimensions 59+16(h−1), h≥1, admit global-dimension-eight algebras over every field and have numerical orbit determinant −1. No quasi-hereditary multiplication on them admits the exchange, even semilinearly. Away from characteristic two the 59-dimensional table also admits a strictly symmetric multiplication with zero radical cocenter, no positive grading with semisimple degree zero, and infinite global dimension.

Evidence:

- [The strictly symmetric law and its 35-dimensional singular quotient](notes/2026-12-03-073428-a-symmetric-multiplication-on-the-six-vertex-table.md)
- [The two orders and the derived projections](notes/2026-12-12-222956-two-exchanged-pairs-and-arbitrarily-many-fixed-heredity-pivots.md)
- [Commuting a fixed heredity vertex past two moved pivots](notes/2026-12-03-064239-commuting-a-fixed-heredity-vertex-past-two-exchanged-pairs.md)
- [The algebras and their four possible numerical orders](notes/2026-12-03-064239-a-six-vertex-family-with-global-dimension-eight-and-negative-numerical-orbit-determinant.md)
- [Restrictions on arbitrary symmetric multiplications](notes/2026-12-03-064239-bar-cycles-and-primitive-arrows-on-the-six-vertex-family.md)
- [The double cover of the real linear group and positive-minor orders](notes/2026-12-03-064239-positive-leading-minors-along-heredity-orders.md) and [disconnected graphs of genuine heredity orders](notes/2026-12-03-064239-disconnected-heredity-orders-on-four-vertices-and-an-equivariant-example.md)

Dependencies: none.

### 66. Proper tensor dg categories with one loop generator at each of two vertices

Status: proved/agent, unaudited.

Statement: A minimal free tensor dg category over two split vertices, with finitely many generators in positive homological degrees, decomposable differential and one loop generator at each vertex, is proper exactly for the following models, up to opposite, relabeling and graded changes of generators. Take closed arrows p,q in one direction and y in the reverse direction, loops with differentials py and yq, and one crossing generator killing their overlap pyq. Its signed Euler determinant is +1.

Evidence:

- [The classification, its Koszul dual and the extension to higher multiplicities](notes/2026-12-03-064239-two-return-vertices-and-their-crossing-generators.md)

Dependencies: none.

### 67. Fixed generator summands on the four-vertex return algebra

Status: proved/agent, unaudited.

Statement: Let B have two pairs aᵢ,yᵢ, i modulo two, with two arrows uᵢₚ from yᵢ to aᵢ, two bᵢₚ in reverse and two tᵢₚ from yᵢ to y₁₋ᵢ. Its only nonzero quadratic products are uᵢₚbᵢq=tᵢₚt₁₋ᵢ,q, independently for each i,p,q, and its radical cube is zero. Adjoining any split indecomposables fixed up to isomorphism to its projective generator preserves Cartan determinant −1 on the difference space of the exchange. An 887-dimensional three-simple ordinary algebra over every finite field of odd characteristic has determinant −1, vanishing self-Ext¹ of every simple, and zero radical image in the cocenter. Its displayed multiplication has infinite global dimension. For the projective generator with any finite family of fixed split matrix-flagged M/N modules and exchanged rational pure crossing modules, finite global dimension forces difference determinant +1. The full and invariant determinants then equal the product of the ordinary Cartan determinants on the covered fixed line-and-shape blocks, each of finite global dimension. For a single covered M line with the three specified pure pairs, finiteness transfers both ways and the full determinant equals the fixed top determinant unconditionally. Over fields with five distinct nonzero squares those top algebras realize every split basic algebra. For the base B every module of finite projective dimension has projective dimension at most two.

Evidence:

- [Deletion of uncovered fixed modules and restriction to pure crossings](notes/2026-12-03-075450-the-difference-determinant-for-all-flagged-and-crossing-modules.md)
- [Full sign transfer, with a converse on a single M line](notes/2026-12-03-075450-full-cartan-sign-transfer-to-flagged-representations.md) and [the realization of arbitrary fixed top algebras](notes/2026-12-03-075450-five-transfer-eigenvalues-realize-arbitrary-algebras-on-the-fixed-tops.md)
- [A three-simple quadratic descent form over finite fields of odd characteristic](notes/2026-12-03-075450-a-three-simple-negative-form-by-heredity-deletions.md)
- [The two independent exchange-twisted crossing traces](notes/2026-12-03-073428-exchange-twisted-traces-of-the-two-private-arrow-coefficients.md)
- [A ten-simple ordinary algebra with all flags covered](notes/2026-12-03-073428-a-ten-simple-quadratic-form-with-zero-radical-cocenter.md)
- [Matrix flags and an ordinary trace for fixed-only adjunctions](notes/2026-12-03-073428-flags-on-the-private-module-generators-and-their-radical-traces.md)
- [The exact difference determinant for arbitrary split short modules](notes/2026-12-03-073428-cartan-determinants-after-adjoining-kronecker-modules.md)
- [Necessary conditions from deformations of the crossing simples](notes/2026-12-03-073428-traces-from-infinitesimal-deformations-of-the-crossing-modules.md)
- [The module presentations, Cartan formulas and obstruction for arbitrary finite selections](notes/2026-12-03-070122-four-families-of-fixed-modules-and-a-seven-simple-signed-endomorphism-algebra.md)
- [Syzygies and arithmetic constraints for arbitrary fixed indecomposables](notes/2026-12-03-070122-syzygies-and-fixed-modules-on-the-four-vertex-return-algebra.md)
- [Exact Hom table and the two loops over 𝔽₇](../../results/cartan-determinant-counterexample/mixed-diamond-generator-loops.md)

Dependencies: none.

### 68. Factoring the Hom matrix by indecomposable images

Status: proved/agent, unaudited.

Statement: For a finite list of pairwise nonisomorphic indecomposables, draw i→j when an individual map from i to j has an unlisted indecomposable image. Acyclicity gives composition Cartan determinant one over any algebraically closed or real closed field, including on each multiplicity space of a finite linear symmetry group. Over 𝔽_q the corresponding congruence is one modulo q−1, allowing semilinear symmetries and arbitrary residues. Image-closed lists of negative determinant exist over both 𝔽₂ and 𝔽₃. Over an algebraically closed field in characteristic zero, or with finitely many geometric image types, missing images fixed by a finite linear or semilinear group give determinant one on orbit differences. For finite linear actions in arbitrary characteristic a multiplicity-space determinant is one if the representation has no invariants under any missing image stabilizer. The finite-field analogues give one modulo q−1.

Evidence:

- [Euler characteristics of quotient and submodule varieties](notes/2026-12-03-073428-cartan-factorization-by-indecomposable-images-of-maps.md)
- [Finite-field counts with arbitrary residues and specialization in positive characteristic](notes/2026-12-03-082641-counting-rational-images-of-maps-and-the-cartan-sign.md)
- [Real, complex and quaternionic residues and acyclicity of the missing-image graph](notes/2026-12-03-090702-acyclicity-of-missing-images-over-real-closed-and-other-fields.md)
- [Negative image-closed examples over 𝔽₂ and 𝔽₃](notes/2026-12-03-090702-image-closed-negative-units-over-the-two-smallest-finite-fields.md)

Dependencies: none.

### 69. Proper derived categories over the four-vertex return algebra

Status: proved/agent, unaudited.

Statement: For the algebra B in Claim 67 and bounded complexes X,Y of finite-dimensional B-modules, RHom(X,Y) has finite total cohomology exactly when X is perfect or Y is a bounded complex of injectives up to quasi-isomorphism. The fixed Euler form is positive semidefinite on every exchange-stable proper full dg subcategory of the bounded derived category and on every equivariant proper dg Verdier quotient of Perf B. For any zero-differential graded algebra with hereditary graded module category, a finite collection of arbitrary dg modules with smooth proper connective endomorphism category and split primitive residues has positive Euler determinant, also on invariants of compatible degree-preserving algebra symmetries. This applies to the graded Leavitt model for B.

Evidence:

- [Ext-finite pairs and equivariant localizations](notes/2026-12-03-073428-proper-subcategories-and-quotients-of-the-four-vertex-return-algebra.md)
- [Hereditary graded modules and the internally graded endomorphism model](notes/2026-12-03-073428-connective-endomorphism-categories-over-a-graded-hereditary-algebra.md)

Dependencies: 67.

### 70. Hochschild obstructions at a corner with exchanged vertices

Status: proved/agent, unaudited.

Statement: Let A be split basic of finite global dimension over an algebraically closed field of characteristic different from two, with a strict involution g and a stable sum e of primitive idempotents. If the complementary labels are fixed and g acts by an inner automorphism on A/AeA, the kernel dimension of the inclusion on g-twisted HH₀ from eAe to A is at most the untwisted kernel dimension. With two exchanged scalar vertices and a radical-square-zero corner with positive crossing dimension, the quotient action must therefore be outer. In every characteristic, if the involution exchanges two scalar vertices with a positive crossing dimension in their radical-square-zero corner and fixes every complementary vertex idempotent, the quotient by this pair can be neither hereditary nor a finite-global-dimension two-simple Nakayama algebra. For either of the two explicit four-vertex flagged constructions every square-zero extension with the same degree-zero algebra and degree-one bimodule has infinite global dimension, even without a symmetry on the extension.

Evidence:

- [Comparison in Hochschild degrees one and two](notes/2026-12-03-075450-inner-symmetries-on-the-quotient-by-an-exchanged-corner.md)
- [Sharp eigenspace and characteristic-two rank bounds for a Kronecker quotient](notes/2026-12-03-075450-trace-bounds-on-a-kronecker-quotient-opposite-an-exchanged-pair.md)
- [The outer action on three quotient arrows](notes/2026-12-03-075450-a-nonscalar-exchange-on-the-three-kronecker-arrows.md) and [the tensor multiplication through the exchanged corner](notes/2026-12-03-075450-square-zero-deformations-of-the-two-flag-tables.md)
- [The coefficient complex with one positive-degree entry](notes/2026-12-03-082237-hereditary-quotients-opposite-two-exchanged-vertices.md)
- [Two-simple Nakayama algebras and a quadratic relation test](notes/2026-12-03-082641-two-simple-nakayama-quotients-and-the-quadratic-relation-map.md)

Dependencies: none.

### 71. Complementary products and diagonal radicals in quadratic descent

Status: proved/agent, unaudited.

Statement: In a split basic algebra of finite global dimension, let a linear or semilinear symmetry exchange two scalar vertices forming a radical-square-zero corner with equal positive crossing dimensions, and fix all other vertex idempotents. The ideal generated by the pair has nonzero intersection with the complementary corner. On the 887-dimensional four-vertex table of the linked construction, the quotient by that ideal must have a nonscalar diagonal corner. If this quotient is the dual-numbers Auslander algebra, the radical ranks per exchanged site of the two right and two left eAe-modules xᵢAe and eAxⱼ must be (0,1) and (2,0), respectively, with matched Kronecker blocks of layer sizes (2,1) and (1,2). Over any infinite field with a separable quadratic extension, and over every finite field of size at least five, this latter profile has a nonsplit realization of determinant −1 with infinite global dimension, zero crossing weights under every nonnegative geometric grading, and no linear lift of the exchange. The 33-dimensional five-vertex table of the thin construction has infinite global dimension under every multiplication admitting the exchange.

Evidence:

- [Nonzero complementary products, the 33-dimensional quadratic form and all laws on its table](notes/2026-12-03-082237-nonzero-products-through-an-exchanged-pair-and-a-33-dimensional-form.md)
- [Scalar diagonals on the 887-dimensional table](notes/2026-12-03-082237-scalar-complementary-diagonals-on-the-887-dimensional-table.md)
- [Arbitrary back products and multiplicities on the specified thin boundaries](notes/2026-12-03-082237-arbitrary-multiplicities-and-back-products-in-the-five-site-context.md)
- [Degree-three bounds and a socle obstruction on the 2,101-dimensional table](notes/2026-12-03-082237-hochschild-product-bounds-and-regular-arms-on-the-2101-dimensional-table.md)
- [The necessary matched arms for the dual-numbers Auslander quotient](notes/2026-12-03-084052-matched-kronecker-arms-are-necessary-over-the-auslander-quotient.md)
- [A nonsplit real realization with conjugate return pencils](notes/2026-12-03-084052-a-real-negative-form-with-nonsplit-complement-and-conjugate-return-pencils.md)
- [A nonsplit negative form across ground fields and its ordinary Hochschild obstruction](notes/2026-12-03-084555-a-quadratic-form-with-zero-crossing-weights-and-large-second-hochschild-homology.md)
- [Required ranks of the homology product in the remaining profile](notes/2026-12-03-084555-the-number-of-independent-products-required-in-the-matched-arm-case.md)
- [Constraints on the return pencil and the stronger obstruction for the explicit law](notes/2026-12-03-090702-the-stabilizer-of-the-return-pairing-in-the-matched-arm-case.md)
- [Exclusion of kernels on semisimple arms and a coupled embedding](notes/2026-12-03-090702-homology-products-for-external-and-coupled-arm-kernels.md)
- [Required nonzero return through the scalar second vertex and a central radical bound](notes/2026-12-03-092250-a-required-second-return-in-the-matched-kronecker-profile.md)

Dependencies: none.

### 72. Cartan determinants of fiber products over a common retract

Status: proved/agent, unaudited.

Statement: Let E be a fiber product of split basic finite-dimensional augmented D-algebras Aᵢ with sections and nilpotent kernels, where D is split basic. Suppose a finite group G of linear or semilinear symmetries preserves D and permutes the kernel summands. If E has finite global dimension, so do D and each Aᵢ. For any complex G-representation ρ, the ratio of the Cartan determinants of E and D on the multiplicity space of ρ equals the product over kernel orbits of the corresponding ratios for Aᵢ and D on the multiplicity space of ρ restricted to the orbit stabilizer.

Evidence:

- [Alternating tensor products of the augmentation kernels and the sector determinant formula](notes/2026-12-03-082237-cartan-determinants-of-conjugate-algebras-glued-over-a-common-retract.md)

Dependencies: none.

### 73. Finite kernel closure and symmetry sectors

Status: proved/agent, unaudited.

Statement: Suppose the smallest full additive summand-closed subcategory containing the projectives of a finite-dimensional algebra Γ and closed under kernels has finite representation type. If Γ has finite global dimension, its composition Cartan matrix has determinant one on every complex multiplicity space for linear or semilinear Morita symmetries. This applies to arbitrary symmetries of endomorphism algebras of generators or cogenerators of representation-finite hosts. It also applies to partial modules over such hosts when their endomorphism algebras have positive dominant dimension. Each application retains the finite-global-dimension hypothesis.

Evidence:

- [An intrinsic ambient algebra of global dimension at most two](notes/2026-12-03-082641-finite-kernel-closure-and-cartans-on-multiplicity-spaces.md)

Dependencies: 58.

### 74. Intrinsic inseparable residue exponents and differential comparison

Status: proved/agent, unaudited.

Statement: Let a connected basic algebra in characteristic p have purely inseparable residue fields Lᵢ and central residue F. Write m=max Cᵢⱼ for the normalized left Cartan matrix. Then (∩Lᵢ) raised to p^⌈log_p m⌉ lies in F. With strongly connected support, p>m forces one common field of exponent at most one over F. The degree can be unbounded at fixed Cartan matrix and global dimension two. For a common exponent-one residue over a separably closed central field, any vertex-fixing, radical-preserving lift of a toral derivation distinguishing the residue monomials gives a split algebra with identical Cartan matrix and simple Betti numbers. Such a lift can fail at global dimension three even in residue degree p>m.

Evidence:

- [Central scalar lifts, weighted distances in the support, and examples with unbounded degree](notes/2026-12-03-090702-cartan-bounds-for-intrinsic-inseparable-exponents.md)
- [Differential comparison and the four-line obstruction](notes/2026-12-03-090702-a-differential-comparison-at-a-common-inseparable-residue.md)

Dependencies: none.

### 75. Multiplications on the six-label finite-field image table

Status: proved/agent, unaudited.

Statement: On the six-label table in Claim 68, any split multiplication of finite global dimension requires a directed cycle of zero composites through the marked scalar vertex among the four length-two labels. Every such cycle has a nonprimitive incident arm. More generally, on the (n+2)-label star table with n≥2 leaves, all entries are one except PP=n, P⇄Qᵢ=2 and QᵢQᵢ=2. At finite global dimension a symmetric zero pattern is impossible if the complementary quotient admits an algebra section, and needs at least three entries even without a section. On the six-label table a section requires at least five entries. Every irreducible component through either the six- or the eighteen-label image-closed example consists exclusively of laws of infinite global dimension.

Evidence:

- [Open deformation conditions and linear variation of the return pairing](notes/2026-12-03-092250-the-deformation-components-of-the-small-finite-field-examples.md)
- [All symmetric zero patterns with a complementary section](notes/2026-12-03-092250-symmetric-return-ranks-on-the-six-label-cartan-table.md)
- [Leaf deletions allowing nonsplit quotients](notes/2026-12-03-092250-deleting-scalar-leaves-in-the-two-term-derived-quotient.md)
- [Cycles on the four labels, thin arms and the global-dimension lower bound](notes/2026-12-03-092250-cycles-of-missing-composites-on-the-full-six-label-table.md)
- [The ternary operation, its auxiliary grading and a nonformal realization](notes/2026-12-03-092250-the-ternary-product-of-a-nonsplit-extension-at-a-scalar-vertex.md)
- [Sparse asymmetric patterns and the independent component tests](notes/2026-12-03-092250-small-asymmetric-kernels-at-the-scalar-vertex.md)

Dependencies: 15, 68.

### 76. A loopless radical-square-zero corner with one vertex omitted

Status: proved/agent, unaudited.

Statement: Let A be split basic of finite global dimension over any field. If deleting one vertex gives a loopless radical-square-zero corner, A admits a grading in degrees zero through four with semisimple degree zero. Its Cartan determinant is one and its radical has fifth power zero. In particular two unit diagonals suffice for any three-simple split algebra. The sign holds also for algebras with separable semisimple quotient satisfying the corner hypothesis on a geometric basic representative.

Evidence:

- [Injectivity of the multiplication and the grading of the full algebra](notes/2026-12-03-093611-one-vertex-complement-of-a-loopless-radical-square-zero-corner.md)

Dependencies: 42.

### 77. First-return paths at a radical-square-zero corner

Status: proved/agent, unaudited.

Statement: Suppose A is split basic of finite global dimension, f is one vertex and R=(1−f)A(1−f) has square-zero radical. The support of each first projective-cover kernel of the two crossing R-modules meets every directed cycle of R. If either kernel is a simple at x, the derived quotient by 1−f is the free dg algebra, with zero differential, on the first-return paths to x in the quiver of R, each in its path-length degree. Then det C(A)=1. If the only closed paths are powers of a single loop, the same free-algebra description and sign hold for arbitrary crossing modules.

Evidence:

- [The simple crossing syzygy and the determinant identity](notes/2026-12-03-100228-simple-crossing-syzygies-and-first-return-paths.md)
- [Hochschild transfer and the supports of both syzygies](notes/2026-12-03-100228-hochschild-transfer-to-the-old-graded-path-category.md)
- [One loop and the shortest additional cycle](notes/2026-12-03-100228-the-first-additional-cycle-in-a-one-loop-corner.md)
- [A divisibility criterion when the derived quotient is formal](notes/2026-12-03-100228-the-hilbert-series-of-a-formal-one-vertex-quotient.md)
- [Making a relation homogeneous by changing the two arm splittings](notes/2026-12-03-100228-a-linear-criterion-for-a-homogeneous-loop-relation.md)

Dependencies: 76.

### 78. Three-simple Cartan matrices with a reciprocal pair

Status: proved/agent, unaudited.

Statement: Over any field, a split basic algebra of finite global dimension with three simples has Cartan determinant one if two vertices give the principal submatrix ((2,1),(1,1)). The same holds for ((2,1),(2,1)) or its transpose, for every multiplication on the indicated corner. The square-zero submatrix ((2,2),(2,1)) also suffices.

Evidence:

- [The kernel dimensions and the degree-two intersection](notes/2026-12-03-100228-three-simple-cartans-with-a-loop-and-reciprocal-arrows.md)
- [The nonzero reciprocal return](notes/2026-12-03-101212-a-nonzero-quadratic-return-on-a-three-simple-cartan-table.md)
- [Two arrows in each direction at a square-zero corner](notes/2026-12-03-101212-the-doubled-reciprocal-pair-at-a-square-zero-corner.md)
- [A nonzero action of the loop on a crossing arrow](notes/2026-12-03-101212-the-primitive-loop-on-a-three-simple-cartan-table.md)

Dependencies: 77.

### 79. Negative socle quotients with arbitrarily long initial Tor agreement

Status: proved/agent, unaudited.

Statement: Over every field and for every bound d there is a split basic algebra of determinant −1, with trivial geometric nonnegative gradings and one vertex outside a radical-square-zero corner R, whose crossing Tor groups over R have dimension one in degrees 1 through d. Every algebra on the two indicated crossing-module types with scalar complementary quotient and a one-dimensional multiplication kernel has a simple with unbounded self-extensions.

Evidence:

- [Odd-cycle family and unbounded self-extensions](notes/2026-12-03-100228-negative-socle-quotients-on-long-odd-cycles.md)
- [A three-simple example on a loop and a reciprocal pair](notes/2026-12-03-100228-a-negative-unit-of-dimension-35-with-no-positive-grading.md)

Dependencies: none.

### 80. A quadratic monomial corner with one forbidden cycle

Status: proved/agent, unaudited.

Statement: Suppose A is split basic of finite global dimension and deleting one primitive vertex gives a quadratic monomial corner R. If the relation quiver of R has precisely one directed simple cycle, of length d, the derived quotient by the old vertices is the free dg algebra on a degree-d generator with zero differential, and det C(A)=1. If every cyclic component of the relation quiver is a simple cycle, all such components must form a single directed chain, with an odd number of connecting paths between consecutive cycles after excluding internal cycle steps.

Evidence:

- [The Hochschild comparison and the ordinary determinant](notes/2026-12-03-101212-a-single-cycle-of-quadratic-zero-relations.md)
- [The Cartan cokernel and path counts between cycles](notes/2026-12-03-101212-the-order-of-the-cyclic-components-of-the-relation-quiver.md)

Dependencies: 77.

### 81. Two-dimensional return columns and a quadratic residue

Status: proved/agent, unaudited.

Statement: Let a split basic algebra of finite global dimension have two scalar vertices p,q fixed by an exchange of the other two vertices, and nonzero maps in both directions between p and q. In path order assume p has no maps to the exchanged pair and each space from an exchanged vertex to p or q has dimension at most two. Then the algebra is positively graded with radical fourth power zero, and both the split and quadratic ground determinants are one. With nonzero radical in the corner on the exchanged vertices there is a unique split multiplication up to isomorphism. It has dimension 21 and global dimension four and admits descent along any separable quadratic extension.

Evidence:

- [The grading, the split classification and the finite resolutions](notes/2026-12-03-101212-two-dimensional-return-columns-at-a-quadratic-last-residue.md)
- [A 41-dimensional singular form and the right-socle obstruction](notes/2026-12-03-100228-a-quadratic-last-residue-and-a-41-dimensional-negative-form.md)

Dependencies: none.

### 82. Growth of Hochschild homology and the roots of the graded Cartan determinant

Status: proved/agent, unaudited.

Statement: For a finite-dimensional positively graded algebra with split vertex degree zero in characteristic zero, subexponential Hochschild homology dimensions force the graded Cartan determinant to have no zero inside the complex unit disk. Over any field a square-zero extension of a split radical-square-zero d-cycle inducing an isomorphism on positive Hochschild homology and reduced cocenters admits a grading in which its Cartan determinant polynomial is 1−(−t)^d.

Evidence:

- [The relative cyclic Euler series and its inversion](notes/2026-12-03-101212-graded-cartan-roots-and-hochschild-growth.md)
- [Gradings and characteristic-zero lifts of the extensions](notes/2026-12-03-101212-square-zero-extensions-of-a-directed-cycle-and-cartans.md)
- [The one-vertex consequence when the cycle length is odd](notes/2026-12-03-101212-a-single-cycle-of-quadratic-zero-relations.md)

Dependencies: none.

### 83. An extension from a natural transformation to the identity

Status: proved/agent, unaudited.

Statement: Let E be split basic of global dimension d<∞ and F a
k-linear additive endofunctor of proj E with multiplicity matrix X.
Let c:F²→id be radical with Fc=cF. Suppose an F-stable full additive
summand-closed subcategory Y contains F^r(proj E) for some r≥0, and
composition with c_Q induces injections Hom(Z,F²Q)/rad→rad(Z,Q)/rad²
in Y for all Q,Z in Y. There is an ordinary split basic algebra of
global dimension at most d+r+3 and determinant det C(E) det(I+X).
For G→id satisfying the analogous assumptions with G in place of F²
and commuting with G, the two-copy construction gives determinant
det(I−[G]).

Evidence: [Construction, proof and two-copy variant](notes/2026-12-20-111455-constructing-an-extension-from-a-natural-transformation.md).

Dependencies: none.

### 84. Generators with prescribed simple tops

Status: proved/agent, unaudited.

Statement: Take A=kQ/R split basic with admissible relations and arrow
ideal J in kQ. Let the right modules T_i=e_i A/H_i with simple tops i
thickly generate D^b(mod A). Suppose each natural map
ker(e_i(kQ/JR)→T_i)→H_i factors in D^b(mod A) through a connective
object in thick(T_j | j<i) whose class is in the integral span of those
earlier generators. Then there is an ordinary split basic algebra of
finite global dimension with Cartan determinant det([T_i:S_j]).

Evidence: [Ordinary and differential graded constructions](notes/2026-12-20-111455-a-generator-family-with-prescribed-tops.md).

Dependencies: 8.

### 85. A bar test on an additive endofunctor

Status: proved/agent, unaudited.

Statement: For E split basic of finite global dimension and F a
k-linear additive endofunctor of right projectives, give F an
associative nilpotent multiplication F²→F. The split extension of
E by D=F(E) has determinant det C(E) det(I+[F]). It has finite global
dimension exactly when the complex of D tensor powers over E with
internal bar differential, tensored on the right over E with E/rad E,
has zero homology in one positive degree.

Evidence: [The test and its module version](notes/2026-12-20-111455-a-bar-test-for-an-additive-endofunctor.md).

Dependencies: none.

### 86. A rank criterion for local replacements of paths

Status: proved/agent, unaudited.

Statement: For finite arrow spaces P,F over a split vertex algebra, let
d on words sum the replacements of m consecutive F letters by m+1
P letters with fixed endpoint-preserving coefficients, signed by the
preceding length. Use finitely many arities m≥1. Put X=[P]+[F].
If det(I+X)=−1 and for some r≥1 the ranks of d on words of length r−1
are at least X^r(I+X)^{−1} entrywise, a finite-dimensional split basic
algebra of finite global dimension and determinant −1 exists. The
rank condition is equivalent to vanishing of cohomology at r, which
propagates to all larger degrees.

Evidence: [Transfer from a relative extension, higher arities, rank test and recurrence](notes/2026-12-20-111455-local-replacements-and-an-ordinary-algebra.md).

Dependencies: none.

### 87. Relative Ext degrees at a corner

Status: proved/agent, not owner-checked.

Statement: Let A be basic finite dimensional over a field, e a nonempty
proper sum of primitive labels, B=eAe, D=A/AeA. Suppose A and B have
finite global dimension, gldim D≤2 and D/rad D is separable. For the
sum S of omitted right simples assume Ext*_A(S,S)/Ext*_D(S,S) is
supported in [m+1,2m+1] for some integer m≥1, using restriction.
Then det C(A)=det C(B). For right projective columns, if L is the omitted
principal block of C(A)⁻¹ then C(D)L−I is nilpotent. The degree test
holds if gldim A≤2m+1 and Torᵢᴬ(D,D)=0 for 2≤i≤m, in particular
whenever gldim A≤3.

Evidence: [Relative grading and the integral inverse](notes/2026-12-21-202302-relative-ext-and-corner-deletion.md).

Dependencies: 6.
