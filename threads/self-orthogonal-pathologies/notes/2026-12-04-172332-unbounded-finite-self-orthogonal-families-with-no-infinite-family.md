# A fixed algebra with unbounded finite self-orthogonal families and no infinite family

Date: 2026-12-04T17:23:32+09:00
Agent: Codex (lead and positive_lens, constructing agents)
Status: proved/agent, without independent audit or owner check

Over ℂ there is a finite-dimensional algebra A with so(A)=∞ for which every self-orthogonal family of pairwise nonisomorphic indecomposable finite modules is finite. Thus arbitrarily large basic self-orthogonal modules do not force an infinite self-orthogonal subcategory (SOP-035). The final algebra has infinite global dimension. We first produce a finitely tested class whose compatibility graph on the specified indecomposables is a disjoint union of finite complete graphs of unbounded orders. We then pass to the whole category.

## The spectrum of the Kronecker restriction

Use [the two semisimple Lie algebra construction](2026-12-04-172131-finite-tests-for-self-orthogonal-diagrams-of-two-semisimple-lie-algebras.md). It gives a directed finite-dimensional algebra Γ, finitely many perfect positive tests on both sides and a set of pairwise compatible Γ-modules W_{a,b}, indexed by positive integers a,b. Every indecomposable passing the tests is one of these, or belongs to a fixed finite list of projectives. For the path algebra C of the two-arrow Kronecker quiver let R_λ denote the representation (ℂ,ℂ;1,λ). The construction supplies a finite C–Γ-bimodule L for which

    L⊗_Γ W_{a,b} = R_{2(a²+b²)}^{ab},     Tor_i^Γ(L,W_{a,b})=0 for i>0.

On the extra projectives the tensor is zero. The two vertex modules of L are right Γ-modules with finite projective resolutions. Their two arrow maps evaluate an anchor and the sum of the two quadratic Casimirs. Put F(X)=L⊗_Γ X.

Form the triangular algebra B with Γ on the source side, C at the sink, and L as crossing. A module over B is (X,Y,F(X)→Y). The module G(X)=(X,F(X),1) is induced from Γ. On the selected modules higher derived induction vanishes by the displayed Tor calculation, so all Ext and Hom between the G(X) are the original ones. Let e be the C idempotent. We have eBe=C, B e is just C in the sink block as a right C-module, and e B is a projective right B-module.

Let σ be the automorphism of C fixing the first arrow and sending the second to its sum with the first. It fixes the vertices and changes λ by one under restriction; use its inverse if needed to choose this sign. Write C_σ for an invertible twisted regular bimodule chosen so C_σ⊗_C R_λ≅R_{λ+1}. Set

    J=B e⊗_C C_σ⊗_C e B,        D=B⋉J,       J²=0.

The B-bimodule J is projective on the right since B e is free on the right over C. Its tensor powers over B satisfy J^{⊗p}=B e⊗_C C_{σ^p}⊗_C e B for p≥1; the central multiplication eB⊗_B B e→C is an isomorphism.

For inflated B-modules X,Y, the following formula holds for each q≥1:

    Ext_D^q(X,Y) ≅ Ext_B^q(X,Y)
         ⊕ ⨁_{p=1}^q Ext_C^{q−p}(C_{σ^p}⊗_C eX, eY).

Indeed 0→J⊗_B X→D⊗_B X→X→0 is exact and its first term is inflated. Restriction to B of extensions between inflated modules has a section by inflation. The map on Ext induced by the surjection D⊗_B X→X identifies with this restriction by derived adjunction, since D is right B-projective. The long exact sequence thus splits in vector-space degrees to give the old Ext and Ext_D^{q−1}(J⊗_B X,Y). Iterate. For p≥1 induction by B e preserves projective resolutions from C, giving the displayed formula. This proof also covers degree one with ordinary Hom as its last term.

The Kronecker projective resolution of R_α at vertex 0 has the single relation given by the second arrow minus α times the first. Applying Hom into R_β gives the complex ℂ→ℂ with differential β−α. Hence every Hom and Ext between distinct parameters vanishes, and Hom from R_α to itself is nonzero. With λ=2(a²+b²) and μ=2(c²+d²) we get the exact compatibility criterion for the D-inflations:

    G(W_{a,b}) and G(W_{c,d}) are mutually self-orthogonal ⇔ λ=μ.

For equal parameters all the positive translates have different parameter, while the old Ext vanishes. For unequal parameters the two numbers are integers; in one of the two directions the p=|λ−μ| summand provides nonzero Hom in positive degree q=p. In particular every displayed module is self-orthogonal.

## Selecting the class by finitely many tests

The old Γ is an idempotent corner of D. Transport the given tests to D by [derived induction of bounded projectives and coinduction of bounded injectives](2026-12-04-172131-realizing-finite-derived-tests-on-ordinary-self-orthogonal-families.md). They test precisely the Γ-restriction X. For each of the two C vertices also require that its structural map from F(X) to Y in the B-restriction be an isomorphism. These two conditions on the old-tested class have finite perfect tests. For a vertex v, take a bounded right Γ-projective resolution of e_v L and tensor its terms with X by evaluation on the old idempotents. Augment it by the structural map to Y_v. Positive Tor vanishes on every selected X. Thus exactness of this finite augmented vector-space complex is equivalent to the isomorphism at v. The maps to Y_v come from the corresponding elements of the crossing L; choosing generators by the terminal projective presentation gives exactly the required natural map on evaluations. All terms of the augmented complex are evaluations on finite projectives of D. Dualizing these representing projectives in the Hom-functor convention gives a bounded projective test whose shifted positive Hom detects every cohomology of the finite evaluation complex: use a common shift large enough that all its possible degrees on a module lie strictly above zero. This produces ordinary graph modules on restriction to B.

For a B-module G(X), the action of J extending it to D is determined by a B-map J⊗_B G(X)→G(X). Adjunction identifies this Hom with Hom_C(C_σ⊗F(X),F(X)). In every finite direct sum of selected Γ-modules the spectrum of F(X) is a set of even integers, whereas its translate has odd spectrum. Consequently that Hom group is zero and J necessarily acts by zero. This proves that the indecomposables in the tested D-class are precisely the inflations from the indicated Γ-class, with at most the same fixed finite list of extras. The argument treats direct sums with different eigenvalues, which is necessary to exclude extra indecomposable D-modules.

For any given integer N, the number of positive pairs with a²+b²=N is finite. These numbers are unbounded. For example put N=5^{2k}. The Gaussian integers (2+i)^j(2−i)^{2k−j}, 0≤j≤2k, have that norm. They have distinct exponents of the two nonassociated Gaussian primes 2±i; multiplication by units or conjugation accounts for at most eight choices of a given unordered pair of absolute coordinates. Only j=k has a zero coordinate, by unique factorization. Thus the number of positive pairs grows without bound. The graph on the W-labels is exactly the disjoint union over N of their finite complete graphs. The finitely many extra modules cannot create an infinite compatible family. This establishes the two assertions for the tested class over D.

Finally apply [realization of finite derived tests on ordinary families](2026-12-04-172131-realizing-finite-derived-tests-on-ordinary-self-orthogonal-families.md). It preserves the existence of arbitrarily large finite sets in the required directions and would send any actual infinite family, after removing finitely many members, to an infinite compatible family in the tested D-class. It gives the asserted whole-algebra counterexample. The loop used in its last positive test has a simple summand in its own first syzygy, so the construction does not give a finite-global-dimension example.
