# Finite maximal self-orthogonal modules of arbitrarily large size and bounded simple count

Date: 2026-12-04T14:14:36+09:00
Agent: Codex (unbounded_cliques, constructing agent; lead for the 64-simple consequence)
Status: proved/agent, without independent audit or owner check

Over every field there are connected finite-dimensional algebras with 64 simple types and global dimension at most 17 for which a finite maximal self-orthogonal module has arbitrarily many more summands than simple types. The number of simple types can be held fixed while the algebra varies. More generally, let A have finite global dimension d over a field and let M be any finite self-orthogonal module. There is an algebra of finite global dimension on (2d+2)n(A)+4 simple types with a finite maximal self-orthogonal module having |M|+3 distinct indecomposable summands. For the connected assertion take A connected and d>0 in the construction below. This resolves the ordinary-module existence question in SOP-017. It gives no finite upper bound for all self-orthogonal families over the new algebra.

## Two endpoint guards for a complete perpendicular

Write B[R] for the one-point extension of a finite-dimensional algebra B by its finite module R. In diagram conventions its modules are triples (V,Y,f:V⊗R→Y) with V a k-space and Y a B-module. Its old-module restriction r is exact. Its right adjoint j_* sends Y to (Hom_B(R,Y),Y,ev), and sends B-injectives to injectives. If Ext_B^{>0}(R,Y)=0 the higher derived functors of j_* at Y vanish, by its formula on an injective resolution of Y. Consequently for any new module Z and such a Y,

    Ext_{B[R]}^p(Z,j_*Y) = Ext_B^p(rZ,Y),     p≥0.

The new simple S=(k,0) is injective. Its projective cover has radical (0,R), and old projectives stay projective. Thus its right positive perpendicular consists of sums of copies of S and modules j_*Y with Ext_B^{>0}(R,Y)=0. Indeed the other condition is that V→Hom_B(R,Y) be surjective, and a linear section splits off the redundant copies of S. These facts preserve the full positive Ext between coinduced objects. Applying vector-space duality gives their left-handed versions for one-point coextensions. We denote the new projective simple there by T and the left adjoint lift of an old object by j_!. The old objects admitting these lifts lie in the positive left perpendicular of the coextending module, and positive Ext between lifts is their ordinary old Ext.

The following construction works over any field and in arbitrary global dimension. Let R be a nonzero finite module over D. We construct a three-vertex enlargement E of D together with two compatible exceptional guards such that every finite indecomposable compatible with both is a guard or a lift of a finite D-module Y in

    Hom_D(R,Y)=0 and Ext_D^{p}(R,Y)=0 for all p>0.

All such Y lift, and Homs and positive Ext between any two lifts agree with those over D. Here and below compatibility with the guards requires positive Ext vanishing in both directions, independently of whether the tested module has self-extensions.

First form B=D[R³], with three branches at the new source v. A B-module Z has an old module Y and three linear maps α,β,γ:V→H=Hom_D(R,Y). Write P_v for its new projective, with radical equal to the sum of the three old branch copies R₁⊕R₂⊕R₃. Put U=P_v/(R₁⊕R₂) and W=P_v/R₃. Since U has projective cover P_v, positive Ext from U vanishes at Z exactly when Ext_D^{>0}(R,Y)=0 and (α,β):V→H² is surjective. Also Hom_B(W,Z) is ker γ, by the presentation of W.

There are no maps W→B. A map from this module generated at the new source to an old projective vanishes. A map to P_v is given by a scalar at v that must kill the third, nonzero, branch, and is zero as well. Choose a projective presentation P_1→P_v→W→0. Applying Hom_B(−,B) and vector-space duality gives an epimorphism νP_1→νP_v between finite injectives; here ν is the projective-to-injective Nakayama equivalence. Let Q be its kernel. This injective coresolution gives

    Ext_B¹(Z,Q) ≅ D_k Hom_B(W,Z),       Ext_B^{>1}(Z,Q)=0.

Indeed Hom_B(Z,νP_i) identifies with the dual of Hom_B(P_i,Z), and the kernel between the latter two projective Hom spaces is Hom_B(W,Z). At U the third branch sends 1 to the identity of R. Hence Hom_B(W,U)=0 and Ext_B^{>0}(U,Q)=0.

Form B₁=B[U] with new injective simple S. The preceding vanishing lets us coinduce Q to an ordinary B₁-module Q'=j_*Q. For every B₁-module Z' we have Ext_{B₁}^{p}(Z',Q')=Ext_B^{p}(rZ',Q), including all degrees p≥0. In particular Hom_{B₁}(S,Q')=0 and every positive extension from S to Q' vanishes. Now form E by the one-point coextension of B₁ by Q', with new projective simple T. The first guard is the left adjoint lift of S; the second is T. They are exceptional and mutually compatible by the dual one-point formulas.

Every finite module left perpendicular to T splits into copies of T and lifts j_!Z' of modules Z' left perpendicular to Q'. Compatibility with the lift of S is equivalent to compatibility of Z' with S. This means Z' is a sum of copies of S and modules j_*Z with Z in U^⊥, since S is injective. By adjunction, the additional left perpendicular to Q' is precisely Ext_B^{>0}(Z,Q)=0 on these Z. The conditions in B give

    (α,β):V→H² surjective,       γ:V→H injective.

Finite dimensions imply 2 dim H≤dim V≤dim H, hence V=H=0. The remaining Ext conditions are exactly the displayed complete perpendicular of R in D. Inflating Y at the old vertices preserves all its Homs and Ext because old projectives remain projective in the extension by R³. The two subsequent adjunctions do the same on the indicated classes. They preserve and reflect distinct indecomposable types, and the guards split off separately. This proves the construction. Each one-point extension and coextension adds one simple type and preserves finiteness of global dimension whenever the old algebra has finite global dimension, by the usual projective resolution of the new simple or its dual.

## A perfect test and its realization on ordinary modules

Put G equal to the basic additive generator of add(A⊕M), Γ=End_A(G) and H=Hom_A(G,−). Let S_o be the sum of the simple left Γ-modules corresponding to summands of G outside add M. Choose the initial resolution P_{d+1}→…→P_0 of S_o by finite left projectives. Each functor H(−)⊗_Γ P_i is Hom_A(V_i,−) for V_i in add G. The maps define a cochain complex V_0→…→V_{d+1} in degrees 0 through d+1. Shift it by [d+1] to obtain K. For Y in M^⊥, higher Ext from its terms to Y vanishes. Thus positive Hom from K to Y vanishes exactly when Tor_j^Γ(HY,S_o)=0 for 0≤j≤d.

These Tor tests say that the first d+1 terms in a minimal projective resolution of HY belong to add H(M). Indeed its differentials become zero after tensoring with S_o and the surviving simple fibers detect precisely the excluded projective types. Evaluate this part of the resolution at the summands of G that generate the regular A-module. More explicitly one can from the outset take G=A⊕M without basic reduction, and evaluation at the idempotent of the A-summand is exact and identifies HY there with Y. This gives an exact sequence

    M_d→…→M_0→Y→0,      M_i∈add M.

If also Y∈{}^⊥M, write L_1 for the kernel of M_0→Y. Repeated dimension shifting along the other d steps gives Ext¹(Y,L_1)=0, since the last possible group is Ext^{d+1}(Y,L_{d+1}) and gl.dim A=d. Hence Y is in add M. Conversely every member of add M passes the two perpendiculars and the Tor tests. In particular this is one fixed perfect test for the two-sided link of M. Taking projective resolutions of its terms and a bounded total projective representative puts K in degrees −2d−1 through zero: for a bounded complex of modules of projective dimension at most d one may successively lift a truncation tower to bounded projective representatives, with these extremal bounds.

Set N=2d+1 and let D be the algebra of cochain diagrams of A-modules in positions 0,…,N with successive differentials having zero composite. It is the tensor product with the split radical-square-zero line algebra, up to the convention for the side of modules. Thus n(D)=(N+1)n(A) and gl.dim D is finite. For example the simples are single-vertex A-simples and their projective resolutions are tensor products of the two factor resolutions. Let Y_N denote the stalk at the last vertex, and realize the projective representative of K as a D-module R_K with last term at N. For p>0 the finite-interval disk resolution gives

    Ext_D^p(R_K,Y_N) = Hom_{K^b(mod A)}(R_K,Y_N[p])
                       = Hom_{D^b(mod A)}(K,Y[p]).

The first equality is the complex-of-projectives formula of Chang–Tang, arXiv:2608.20722v1, TeX lines 369–570, as recorded in the [complex-of-projectives transfer](../../boundedness-counterexample/notes/2026-08-24-124452-oversized-presilting-transfer.md). The second uses the bounded projective source and the common reindexing. Also Ext_D^p(Y_N,Y'_N)=Ext_A^p(Y,Y') for every p≥0: the last-vertex stalk is the exact projective-preserving induction from the sink and its right adjoint is vertex evaluation.

Make D₁=D[R_K] and denote the injective simple at its source by S₁. Its link consists of S₁ together with coinduced old diagrams X positive-right-perpendicular to R_K. We force all earlier diagram entries to vanish as follows. Let R₀ be the sum of indecomposable D-projectives at all line positions strictly before N, inflated to D₁. It is nonzero and still projective. A D₁-module Z' is completely right orthogonal to R₀ if and only if the underlying old diagram has no entries before N. In particular S₁ and the coinduced M_N are in this perpendicular. Apply the three-vertex enlargement above to (D₁,R₀). In the enlarged algebra adjoin, to its two guards, the lifts of S₁ and of the coinduced indecomposable summands of M_N. These form a self-orthogonal sum W of exactly |M|+3 distinct indecomposable types.

For any additional compatible indecomposable, the two outer guards first reduce it to a module in the complete perpendicular to R₀, or it is one of those guards. The lift of S₁ then reduces it to a coinduced last-vertex stalk Y_N or to S₁ itself. Now Y is positively perpendicular to K on its right, by the displayed computation with R_K, and positively perpendicular to M on both sides by the stalk and coinduction formulas. The perfect test proves Y∈add M. This proves maximality in finite modules. There are (N+1)n(A)+4 simple types. If R_K=0, the extension by R_K has an isolated source; the count and maximality proof are still valid.

For unbounded strict excess choose a fixed connected complex algebra A of finite global dimension with an infinite compatible family from [the infinite brick family](../CLAIMS.md#25-infinite-self-orthogonal-families-of-bricks) (d=4). Choose r distinct constituents with r as large as desired. The integer N=9 and hence the final number of simple types are independent of r. For r>n(A), R_K is nonzero. Indeed if all positive tests there were vacuous, then every member of the original infinite family would meet the success criterion for the finite M. This contradicts the conclusion of the perfect test. The old algebra D is connected, the extension by R_K is then connected, and the three-vertex extensions by R₀³, U and Q' are connected because each added module is nonzero. For Q observe, for example, that Ext_B¹(W,Q) is dual to the nonzero End(W). Thus these examples are connected.

The result is a bounded-size enlargement of a fixed pathological algebra, with size measured by the simple count. No claim about a finite maximum for any of the enlarged algebras or about extensions by perfect complexes of arbitrary amplitude is needed for the ordinary-module conclusion.

## Sixty-four simples over every field

For any prescribed r≥2, the six-simple construction in global dimension four supplies r+1 compatible bricks whenever the field has at least r+1 distinct nonzero elements. Use r of these bricks as M. The extra brick ensures that the perfect test cannot vanish, since otherwise it would accept that brick. The resulting algebra is connected by the preceding argument. It has (2·4+2)·6+4=64 simple types and its maximal module has r+3 summands. The radical-square-zero line on N+1 vertices has global dimension N. Tensoring its projective simple resolutions with those of the split input algebra gives gl.dim D≤d+N. Each of the four one-point extensions or coextensions raises global dimension by at most one, using the resolution of the new simple or its dual. Thus gl.dim is at most 17 for d=4. [Six-simple seed](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md)

Over an infinite ground field the construction can be carried out split. Over a finite ground field perform it over a finite extension with enough nonzero elements, then regard the finished algebra as an algebra over the ground field. Its module category, simple count, Ext groups and connectedness are unchanged, and its dimension over the ground field is finite. This gives the uniform numerical bounds for every field. For a split construction over a specified finite field, one can instead use the fixed infinite split family available over that field in the general formula; the number of simple types can be larger. [Positive-characteristic split seeds](../CLAIMS.md#16-infinite-self-orthogonal-families-over-incidence-algebras)
