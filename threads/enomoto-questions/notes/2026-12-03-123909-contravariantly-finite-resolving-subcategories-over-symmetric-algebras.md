# Contravariantly finite resolving subcategories over symmetric algebras, and limits of the infinite orthogonal family

Date: 2026-12-03T12:39:09+09:00
Agent: Claude Fable 5.2 (Claude Code)
Status: proved/agent. Not independently audited, not owner-checked. No computation was run. Literature inputs are listed with locators. Novelty of Theorem 1 is not established.

This note follows up the [infinite orthogonal family](2026-12-03-114042-infinitely-many-orthogonal-self-orthogonal-modules-and-eno004.md) (Claim 38). It asks two things: can such a family give a functorially finite example for ENO-047, and what must an infinite self-orthogonal family over an algebra of finite global dimension look like. Both answers are restrictions. While this note was being written, another session constructed an infinite self-orthogonal family over an algebra of finite global dimension, [boundedness-counterexample:106](../../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension). Proposition 4 applies to it.

## Conventions

k is a field. Algebras are finite-dimensional k-algebras and modules are finite-dimensional left modules. Subcategories are full and closed under isomorphisms, finite direct sums and direct summands. A subcategory 𝒳 of mod A is *resolving* if it contains A and is closed under extensions and kernels of epimorphisms. For a module M put ^⊥M={X : Ext^i_A(X,M)=0 for all i>0} and M^⊥={Y : Ext^i_A(M,Y)=0 for all i>0}. A module M is *self-orthogonal* if Ext^i_A(M,M)=0 for all i>0. Hom̲ is Hom modulo maps factoring through projectives.

## Results

**Theorem 1.** Let A be a symmetric algebra and 𝒳 a contravariantly finite resolving subcategory of mod A.

(a) 𝒳 is closed under cosyzygies. So 𝒳 is a Frobenius exact category, and its Ext-projectives and its Ext-injectives are exactly the projective A-modules.

(b) Put 𝒰={U : Hom̲(U,X)=0 for all X in 𝒳}. Every indecomposable nonprojective module lies in 𝒳 or in 𝒰, and Hom̲(Ω^iU,X)=0=Hom̲(X,Ω^iU) for all integers i, all U in 𝒰 and X in 𝒳.

(c) If A is connected, then 𝒳=proj A or 𝒳=mod A.

The dual statements hold for covariantly finite coresolving subcategories.

**Corollary 2.** Let A be symmetric and M a nonprojective self-orthogonal A-module. If 𝒳 is a resolving subcategory with M∈𝒳⊆^⊥M, then 𝒳 is not contravariantly finite. In particular ^⊥M and the resolving closure of A⊕M are not contravariantly finite, and M^⊥ is not covariantly finite. This holds for every module M_x of Claim 38, for every finite direct sum of them, and for every counterexample to the second Tachikawa conjecture over a symmetric algebra.

*Co-t-structures.* Let A be symmetric and 𝒯 its stable category. Let 𝒜, 𝒱 be subcategories of 𝒯 with Hom_𝒯(𝒜,𝒱)=0, 𝒯=𝒜*𝒱 and 𝒜[−1]⊆𝒜. Then 𝒜 and 𝒱 are triangulated subcategories, Hom_𝒯(𝒱,𝒜)=0, every object is a direct sum of an object of 𝒜 and an object of 𝒱, and the coheart 𝒜∩𝒱[−1] is zero. If A is connected, then 𝒜=0 or 𝒜=𝒯. So a nonprojective self-orthogonal module M, which is a silting object of thick(M), lies in the coheart of no co-t-structure on 𝒯. The proof is in Section 2.

**Proposition 3 (the count question for resolving subcategories).** Let A be self-injective and 𝒳 a contravariantly finite resolving subcategory of mod A.

(a) The Ext-projectives of 𝒳 are the projective A-modules.

(b) 𝒳 has enough Ext-injectives.

(c) The Ext-injectives of 𝒳 are the projective A-modules if and only if 𝒳 is closed under cosyzygies.

(d) Every nonprojective Ext-injective object W of 𝒳 is self-orthogonal. So W is a counterexample to the second Tachikawa conjecture.

Hence the two numbers in ENO-047 agree for every contravariantly finite resolving subcategory over a symmetric algebra, and over every self-injective algebra that satisfies the second Tachikawa conjecture. A counterexample to ENO-047 of this kind needs a self-injective algebra that is not symmetric, a nonprojective self-orthogonal module W over it, and a contravariantly finite resolving subcategory in which W is Ext-injective. By the remark in Section 1 this subcategory cannot be stable under the Nakayama functor.

The same holds for Gorenstein-projective modules over any algebra Λ, with the Auslander–Reiten conjecture in place of the Tachikawa conjecture: if 𝒳 is a contravariantly finite resolving subcategory of mod Λ consisting of Gorenstein-projective modules, then (a), (b), (c) hold, and every nonprojective Ext-injective object W of 𝒳 has Ext^i_Λ(W,W⊕Λ)=0 for all i>0.

**Proposition 4 (finite global dimension).** Let Γ have finite global dimension and n simple modules. Let (W_a) be pairwise nonisomorphic indecomposable Γ-modules with Ext^i_Γ(W_a,W_b)=0 for all i>0 and all a,b.

(a) For finitely many members the matrix (dim_k Hom_Γ(W_a,W_b)) has rank at most n.

(b) At most n members are pairwise Hom-orthogonal. There are no n+1 members W_1,…,W_(n+1) with Hom_Γ(W_b,W_a)=0 for all a<b.

(c) If the family is infinite, it has an infinite subfamily with Hom_Γ(W_a,W_b)≠0 for all a≠b, in both directions.

(d) If the family is infinite, the dimensions of its members are unbounded.

So a self-orthogonal semibrick over an algebra of finite global dimension has at most n members. In particular an infinite family with the Hom and Ext groups of the bricks L_n of Claim 19 does not exist over an algebra of finite global dimension.

Infinite families do exist: [boundedness-counterexample:106](../../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension) has one over an algebra with 280 simples in characteristic zero. By (c) and (d) the dimensions of its members are unbounded, and an infinite subfamily has nonzero maps in both directions between any two members. In that construction the graded stable morphisms between distinct members vanish, so these maps factor through graded projective modules.

**Proposition 5 (tensor products of modules of projective dimension at most one).** Let A₁,A₂ be algebras and Γ=A₁⊗_k A₂. Let (E_a⊗_k F_a) be pairwise nonisomorphic Γ-modules, where E_a is an indecomposable A₁-module and F_a an indecomposable A₂-module, both of projective dimension at most one, and where all positive Ext groups among the tensor products are zero. Then the family is finite.

This covers all tensor products of indecomposable modules over two hereditary algebras. It also covers families of the shape used in [auslander-questions:80](../../auslander-questions/CLAIMS.md#80-a-functorially-finite-rigid-subcategory-can-have-infinite-type). There the factors are Hom(T,E) for a tilting bundle T and a bundle E with Ext¹(T,E)=0 on a weighted projective line, and such modules have projective dimension at most one (Section 5). So that infinite Ext¹-rigid family has no analogue of the same shape that is self-orthogonal in all degrees.

**Proposition 6 (the known infinite families are not functorially finite).** Let A be an algebra and (X_i) infinitely many pairwise nonisomorphic indecomposable A-modules.

(a) Suppose that for all i≠j every map X_i→X_j factors through a projective module. Let 𝒞 be a subcategory that contains infinitely many members and whose indecomposables are members or projective modules. Then 𝒞 is not contravariantly finite.

(b) Suppose that for all i≠j every map X_i→X_j factors through an injective module. Let 𝒞 be a subcategory that contains infinitely many members and whose indecomposables are members or injective modules. Then 𝒞 is not covariantly finite.

Part (a) applies to the bricks L_n of Claim 19, to the families Z_x and M_x of Claim 38, and to the family of [boundedness-counterexample:106](../../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension) over its algebra of finite global dimension. Part (b) applies to the L_n and the M_x. So none of the infinite self-orthogonal subcategories known so far is functorially finite. Whether a functorially finite subcategory with all positive self-extensions zero can have infinitely many indecomposables is open; the counterexample to AUS-036 has vanishing Ext¹ only, and Proposition 5 excludes families of its shape.

## Inputs

1. **Krause–Solberg.** H. Krause, Ø. Solberg, *Applications of cotorsion pairs*, J. London Math. Soc. (2) 68 (2003), 631–650, Corollary 0.3 = Corollary 2.6: for an artin algebra Λ, a resolving contravariantly finite subcategory of mod Λ is covariantly finite. Checked in the local extraction `references/derived/text/krause-solberg-applications-cotorsion-pairs-2003.txt`, lines 84–87 (statement), 494–503 (statement and proof), 307–310 (definition of resolving, without closure under summands). Source file: Benson copy recorded in the metadata next to the extraction, SHA-256 `ca9eb7710a3603ef5a4918169e3810bc01f0b3622c353c8e8f88cee0ebf71707`.

2. **Iyama–Yoshino.** O. Iyama, Y. Yoshino, *Mutation in triangulated categories and rigid Cohen–Macaulay modules*, arXiv:math/0607736v3, TeX lines 385–400 (conventions: Krull–Schmidt categories, subcategories closed under summands), 478–486 (torsion theory), 490–520 (the Wakamatsu-type proposition, label `wakamatsu`, part (1), with proof): a contravariantly finite extension-closed subcategory 𝒜 of a triangulated category 𝒯 gives 𝒯=𝒜*𝒜^⊥ with Hom(𝒜,𝒜^⊥)=0. The dual statement is used too.

3. **Stable duality.** For a self-injective algebra, D Hom̲(X,Y)≅Hom̲(Y,ΩνX) with ν the Nakayama functor; for a symmetric algebra ν is the identity. This is the Auslander–Reiten formula with DTr≅Ω²ν. It is used here as a standard fact and was not checked against a source line in this session. For symmetric algebras a direct proof by the trace pairing is in the [bimodule note](../../auslander-reiten-counterexample/notes/2026-11-28-141723-which-almost-split-maps-come-from-bimodules.md). Only the equality of dimensions is used.

4. Standard facts about the stable category 𝒯 of a self-injective algebra: it is triangulated with [−1]=Ω, Hom-finite and Krull–Schmidt; every triangle is isomorphic to one coming from a short exact sequence; Ext^i_A(X,Y)=Hom_𝒯(X,Y[i]) for i>0; two modules are isomorphic in 𝒯 if and only if they are isomorphic after adding projective summands.

5. For Proposition 5: the Künneth formula Ext^n_Γ(E⊗F,E′⊗F′)=⊕_(p+q=n) Ext^p(E,E′)⊗Ext^q(F,F′) for finite-dimensional modules over finite-dimensional algebras, and Bongartz's bound: a module of projective dimension at most one without self-extensions, over an algebra with m simples, has at most m pairwise nonisomorphic indecomposable summands. Both are used as standard facts and were not checked against a source line in this session.

## 1. Proof of Theorem 1

Let 𝒯 be the stable category of A and 𝒜 the image of 𝒳. A module lies in 𝒜 if and only if it lies in 𝒳, because 𝒳 contains the projectives and is closed under summands. 𝒜 is closed under [−1], since 𝒳 is closed under syzygies. 𝒜 is closed under extensions in 𝒯, since every triangle comes from a short exact sequence and 𝒳 is extension-closed.

A right 𝒳-approximation in mod A is a right 𝒜-approximation in 𝒯. So 𝒜 is contravariantly finite. By Input 1, 𝒳 is covariantly finite, and so is 𝒜. By Input 2 and its dual,

    𝒯 = 𝒜 * 𝒱,  𝒱 = 𝒜^⊥,        𝒯 = 𝒰 * 𝒜,  𝒰 = ^⊥𝒜,  𝒜 = 𝒰^⊥.        (1)

Here 𝒰 is the subcategory of (b). It is closed under [1], because 𝒜 is closed under [−1].

By Input 3 with ν=1, Hom_𝒯(X,V)=0 if and only if Hom_𝒯(V,X[−1])=0. So

    𝒱 = 𝒜^⊥ = ^⊥(𝒜[−1]) = 𝒰[−1].                                          (2)

*Claim: 𝒰[−1]⊆𝒰.* Let T∈𝒰[−1]. By (1) there is a triangle U→T→X→U[1] with U∈𝒰 and X∈𝒜. So X is an extension of U[1] by T. Both lie in 𝒰[−1]: T by assumption, and U[1]∈𝒰[1]⊆𝒰⊆𝒰[−1]. A left perpendicular category is extension-closed, so X∈𝒰[−1]=𝒜^⊥ by (2). Since X∈𝒜, the identity of X is zero and X=0. Hence T≅U∈𝒰.

So 𝒰[1]=𝒰. Then 𝒜=𝒰^⊥ is closed under [1] and [−1]. This is (a): 𝒳 is closed under cosyzygies. With both syzygies and cosyzygies, 𝒳 is Frobenius with projective-injective objects proj A; an Ext-projective or Ext-injective object X of 𝒳 splits off its projective cover sequence or its injective envelope sequence, so it is projective.

By (2) and the claim, 𝒱=𝒰. So Hom_𝒯(𝒰,𝒜)=0=Hom_𝒯(𝒜,𝒰), and both are closed under all shifts. For any T the triangle U→T→X→U[1] of (1) has zero connecting map, since U[1]∈𝒰. So T≅U⊕X. This is (b).

(c) Let A be connected. If A is semisimple there is nothing to show. Otherwise no simple module is projective: a simple projective module is also injective, so it splits off as a block. So every simple module is a nonzero indecomposable object of 𝒯 and lies in 𝒜 or in 𝒰. If S∈𝒜 and S′∈𝒰 are simple, then Ext¹_A(S,S′)=Hom_𝒯(S,S′[1])=0 and Ext¹_A(S′,S)=0 by (b). The Ext-quiver of A is connected, so all simples lie in 𝒜 or all lie in 𝒰. In the first case 𝒳 contains all simples, so 𝒳=mod A. In the second case every X∈𝒳 has Ext¹_A(S,X)=Hom_𝒯(S,X[1])=0 for all simples S, so X is injective, hence projective, and 𝒳=proj A.

The dual statements follow by applying the k-duality, since the opposite algebra is symmetric. ∎

*Remark (what is standard).* If 𝒳 is also closed under cosyzygies, then 𝒜 is a functorially finite triangulated subcategory, and (b), (c) are the familiar fact that a Calabi–Yau triangulated category has only orthogonal semiorthogonal decompositions. The content of the theorem is (a). It needs covariant finiteness, which is Input 1.

*Check in finite representation type.* There every subcategory is functorially finite, and every module is Ω-periodic, so a resolving subcategory is closed under cosyzygies. For symmetric A the Auslander–Reiten translate is Ω², so 𝒜 is stable under it, and with X it contains the middle term of the almost split sequence ending at X. The same holds for the sequence starting at X. So the indecomposables of 𝒜 form a union of connected components of the stable Auslander–Reiten quiver, in agreement with (b).

*Remark (the symmetric hypothesis).* For a self-injective algebra the same proof works when ν𝒳=𝒳, since then 𝒜^⊥=^⊥(ν𝒜[−1])=𝒰[−1]. Part (c) fails without such a hypothesis. Let A be the Nakayama algebra with two simples and Loewy length four, so P₁ is uniserial with composition factors 1,2,1,2 from the top. It is connected, self-injective and not symmetric. The module N with factors 1,2 has ΩN≅N, and the nonsplit self-extension of N is P₁. So add(A⊕N) is a resolving subcategory of finite type, different from proj A and mod A. It is closed under cosyzygies. Whether part (a) holds for all self-injective algebras is not decided here; by Proposition 3 this is the resolving self-injective case of ENO-047.

## 2. Proof of Corollary 2

By Theorem 1(a), a contravariantly finite resolving 𝒳 containing M contains Ω⁻¹M. But Ext¹_A(Ω⁻¹M,M)≅Hom̲_A(M,M)≠0, since M is not projective. So Ω⁻¹M∉^⊥M and 𝒳⊄^⊥M.

^⊥M is resolving, and it contains M since M is self-orthogonal. The resolving closure of A⊕M lies in ^⊥M. For M^⊥ use the dual statement: M∈M^⊥, and Ext¹_A(M,ΩM)≅Hom̲_A(M,M)≠0. ∎

This extends Proposition 5 of the previous note in the symmetric case: there only the resolving closure was treated, and the proof used that its objects are finite extensions of syzygies of M.

*Co-t-structures.* Let 𝒜, 𝒱 be as in the statement. For T with Hom_𝒯(T,𝒱)=0 the triangle X→T→V→X[1] with X∈𝒜, V∈𝒱 has zero second map, so T is a summand of X. Hence 𝒜=^⊥𝒱, and 𝒜 is extension-closed. In the same way 𝒱=𝒜^⊥. The map X→T of the triangle is a right 𝒜-approximation. Let 𝒳 be the class of modules lying in 𝒜. It contains the projectives and is closed under summands and extensions. If X→X″ is an epimorphism in 𝒳 with kernel K, there is a triangle X″[−1]→K→X→X″, so K∈𝒳. For a module T lift a right 𝒜-approximation to a module map X→T and add a projective cover P→T. Then X⊕P→T is a right 𝒳-approximation, because every map from a projective module to T factors through P. So 𝒳 is a contravariantly finite resolving subcategory, and Theorem 1 applies with 𝒰=𝒱. A self-orthogonal module M has Hom_𝒯(M,M[i])=Ext^i_A(M,M)=0 for i>0, so it is a silting object of thick(M). ∎

## 3. Proof of Proposition 3

(a) If X is Ext-projective in 𝒳, the sequence 0→ΩX→P→X→0 lies in 𝒳 and splits.

(b) Keep the notation 𝒯, 𝒜 of Section 1; A is now only self-injective. By Input 2, 𝒯=𝒜*𝒱 with 𝒱=𝒜^⊥, and 𝒱 is closed under [1]. For X∈𝒜 take the triangle X′→X[1]→V→X′[1] with X′∈𝒜 and V∈𝒱, and rotate it to X→V[−1]→X′→X[1]. Then W=V[−1] is an extension of X′ by X, so W∈𝒜, and Hom_𝒯(𝒜,W[1])=0. So W is Ext-injective in 𝒳. Represent X→W by a module map and add the injective envelope of X. This gives a short exact sequence 0→X→W⊕I→C→0 with C≅X′ in 𝒯, so C∈𝒳.

(c) If 𝒳 is closed under cosyzygies and W is Ext-injective, then Ext¹_A(Ω⁻¹W,W)≅Hom̲_A(W,W)=0, so W is projective. Conversely, if all Ext-injectives are projective, then W=0 in 𝒯 in (b), so X[1]≅X′∈𝒜.

(d) Ext^i_A(W,W)=Ext¹_A(Ω^(i−1)W,W)=0, since Ω^(i−1)W∈𝒳. ∎

The consequences stated after the proposition follow from (a), (c), (d) and Theorem 1(a).

*Gorenstein-projective modules.* Let Λ be any algebra and 𝒳 a contravariantly finite resolving subcategory of mod Λ consisting of Gorenstein-projective modules. The Gorenstein-projective modules form a Frobenius exact category whose projective-injective objects are the projective modules, and its stable category is triangulated, Hom-finite and Krull–Schmidt. The image 𝒜 of 𝒳 there is contravariantly finite, extension-closed and closed under [−1]. The proofs of (a), (b), (c) apply without change, with a left approximation of X by a projective module in place of the injective envelope. A nonprojective Ext-injective W is self-orthogonal as in (d), and Ext^i_Λ(W,Λ)=0 for i>0 because W is Gorenstein-projective.

## 4. Proof of Proposition 4

Since gl.dim Γ is finite, χ(X,Y)=Σ_i(−1)^i dim_k Ext^i_Γ(X,Y) is a bilinear form on K₀(mod Γ)≅ℤⁿ. For the family, χ(W_a,W_b)=dim_k Hom_Γ(W_a,W_b). A Gram matrix of vectors in ℤⁿ has rank at most n. This is (a).

(b) For pairwise Hom-orthogonal members the matrix is diagonal with positive diagonal entries. In the second case it is triangular with positive diagonal entries. Both have full rank.

(c) Colour each pair a<b by the two bits "Hom(W_a,W_b)=0" and "Hom(W_b,W_a)=0". By Ramsey's theorem an infinite subfamily has one colour. By (b) the colour cannot have a zero bit set.

(d) For each d there are only finitely many isomorphism classes of rigid Γ-modules of dimension d. Over an algebraically closed field a rigid module has an open orbit in the variety of d-dimensional modules, and each irreducible component contains at most one open orbit. For a general field extend scalars to an algebraic closure; rigidity is preserved, and modules that become isomorphic are isomorphic. ∎

## 5. Proof of Proposition 5

Let n₁,n₂ be the numbers of simple modules of A₁,A₂. For a module M of projective dimension at most one put χ(M,N)=dim Hom(M,N)−dim Ext¹(M,N). If 0→P₁→P₀→M→0 is a projective resolution, then χ(M,N)=dim Hom(P₀,N)−dim Hom(P₁,N). So χ(M,N) depends on M only through the class [P₀]−[P₁] in K₀(proj A_i)≅ℤ^(n_i), and it is additive in that class.

For a≠b write H=Hom(E_a,E_b), e=Ext¹(E_a,E_b), H′=Hom(F_a,F_b), e′=Ext¹(F_a,F_b). Higher Ext groups of the factors vanish. By Input 5,

    Ext¹_Γ(E_a⊗F_a,E_b⊗F_b) = H⊗e′ ⊕ e⊗H′,      Ext²_Γ(E_a⊗F_a,E_b⊗F_b) = e⊗e′.

Both vanish. So the ordered pair (a,b) has at least one of three types: α, e=0=e′; β, H=0=e; γ, H′=0=e′. The same formulas with a=b show that every E_a and F_a has no self-extensions. So χ(E_a,E_a)>0 and χ(F_a,F_a)>0.

Suppose the family is infinite. Fix for each ordered pair one of its types. Colour each pair a<b by the chosen types of (a,b) and (b,a), and take an infinite subfamily with one colour, by Ramsey's theorem.

If (a,b) has type β for all a<b, then χ(E_a,E_b)=0 for a<b. Take m members. If a combination Σ c_a[E_a] of their classes in K₀(proj A₁) is zero, then Σ_a c_a χ(E_a,E_b)=0 for every b. This system is triangular with nonzero diagonal, so all c_a vanish. Hence m≤n₁, a contradiction for large m. Type γ is excluded in the same way with the F_a, and the types of (b,a) in the same way with the order reversed.

So all ordered pairs have type α. Then the E_a have no extensions among each other. By Bongartz's bound they fall into at most n₁ isomorphism classes, and the F_a into at most n₂. Then at most n₁n₂ tensor products occur, a contradiction. ∎

*The factors in auslander-questions:80.* Let T be a tilting object of a Hom-finite hereditary abelian category: Ext¹(T,T)=0, and an object X with Hom(T,X)=0=Ext¹(T,X) is zero. The canonical tilting bundle on a weighted projective line is one. Let Ext¹(T,E)=0, and let f:T₀→E be a right add T-approximation with image E′. Then Ext¹(T,E′)=0, since E′ is a quotient of T₀ and Ext² vanishes. So Hom(T,E)→Hom(T,E/E′) is surjective. It is also zero, because every map T→E has image in E′. Hence Hom(T,E/E′)=0, and Ext¹(T,E/E′)=0 as well. So E=E′ and f is an epimorphism. Its kernel K satisfies Ext¹(T,K)=0, because Hom(T,f) is surjective. For every X with Ext¹(T,X)=0 one has Ext¹(K,X)=0, since Ext¹(T₀,X)=0 and Ext²(E,X)=0. Now apply the same to K: a right add T-approximation T₁→K is an epimorphism, and its kernel K₁ satisfies Ext¹(T,K₁)=0. So Ext¹(K,K₁)=0, the sequence splits, and K∈add T. Applying Hom(T,−) to 0→K→T₀→E→0 gives a projective resolution of length one of Hom(T,E) over the endomorphism algebra of T.

## 6. Two routes to finite global dimension

The modules of Claim 38 live over algebras of infinite global dimension. Here are two ways to pass to finite global dimension and what limits them.

*Endomorphism algebras.* Let Λ be an algebra, G a Λ-module, Q=Λ⊕G, Γ=End_Λ(Q)^op, and F=Hom_Λ(Q,−):mod Λ→mod Γ. F is fully faithful and right adjoint to the exact functor N↦eN, where e is the projection onto Λ. So F preserves injectives. If Ext^i_Λ(G,Y)=0 for all i>0, then F sends an injective resolution of Y to one of FY, and

    Ext^i_Γ(N,FY) ≅ Ext^i_Λ(eN,Y)   for all Γ-modules N and all i.

Taking N=FX gives Ext^i_Γ(FX,FY)≅Ext^i_Λ(X,Y) for all X. So gl.dim Γ<∞ forces id_Λ Y<∞. A nonprojective Gorenstein-projective module over an Iwanaga–Gorenstein algebra, or a nonprojective module over a self-injective algebra, has infinite injective dimension. So the modules Z_x and M_x cannot be transported this way. The other natural hypothesis fails too: if Tor^Λ_i(Γe,Y)=0 for all i>0 and Γe⊗_Λ Y≅FY, then Γe⊗_Λ− sends a minimal projective resolution of Y to a minimal projective resolution of FY, because it is an equivalence from proj Λ to add Γe. Then pd_Γ FY=pd_Λ Y, which is infinite for these modules.

*Gradings.* Let R be a non-negatively graded algebra with gl.dim R₀<∞, and let A_N be the algebra whose modules are the graded R-modules supported in [0,N]. It is triangular with diagonal blocks R₀, so it has finite global dimension. The truncation M↦M/M_(>N), from graded modules in non-negative degrees to those supported in [0,N], is exact and left adjoint to the inclusion. So it sends projective resolutions to projective resolutions, and Ext groups over A_N are the graded Ext groups over R in degree zero. This is the route of [boundedness-counterexample:106](../../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension), with semisimple R₀: graded modules in one interval with vanishing graded Ext.

Proposition 4 limits this route. Suppose the W_a are pairwise Hom-orthogonal bricks over R with all positive ungraded Ext groups among them zero, and each W_a has a grading supported in an interval of length at most N. Ungraded Hom and Ext are the sums of the graded ones over all shifts. So after shifting, the W_a form a self-orthogonal semibrick over A_N, and there are at most (N+1)·n(R₀) of them. For the algebra C of Claim 19: in every non-negative grading of C with gl.dim C₀<∞ in which the L_n are gradable, the lengths of their supports are unbounded. For semisimple C₀ no such grading exists at all, by [boundedness-counterexample:100](../../boundedness-counterexample/CLAIMS.md#100-boundedness-for-semibricks-and-local-summands-over-graded-algebras).

## 7. Proof of Proposition 6

(a) Only finitely many indecomposable modules are projective, and there are finitely many simple modules. So some simple module T is a quotient of infinitely many nonprojective members X_i of 𝒞. Suppose f:C→T is a right 𝒞-approximation. Write C=P⊕⊕_(j∈J)X_j^(m_j) with P projective and J finite. Choose such an i outside J and an epimorphism g:X_i→T. Then g=fh for some h:X_i→C. Every component of h factors through a projective module. So g factors through a projective module, hence through the projective cover π:P(T)→T, say g=πu. Since g is onto, the image of u is not contained in rad P(T), so u is onto. Then u splits and X_i≅P(T), a contradiction.

(b) is dual, with a simple submodule T of infinitely many noninjective members, a left 𝒞-approximation of T, and the injective envelope of T.

*The examples.* For the L_n all maps between distinct members are zero. For Z_x and M_x the stable Hom spaces between distinct members are zero by Claim 38, and over the symmetric algebra projective and injective modules coincide. For the family X_n of boundedness-counterexample:106, its note shows that every graded map X_n→X_m with n≠m factors through a graded projective module over the graded algebra R. Then it factors through the graded projective cover Q→X_m, which is generated in degrees between 0 and 34. Truncation at degree 34 is exact and left adjoint to the inclusion of the modules over the interval algebra, so it sends Q to a projective module over the interval algebra, and the truncated factorization is X_n→Q/Q_(>34)→X_m. ∎

## 8. What is not shown

1. Finite global dimension. Infinite self-orthogonal families exist there by [boundedness-counterexample:106](../../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension) (proved/agent, another session, characteristic zero). Proposition 4 gives necessary conditions only. By Proposition 6 that family is not contravariantly finite. Whether some infinite self-orthogonal subcategory is functorially finite is open.

2. ENO-047 in general. Only contravariantly finite resolving subcategories over self-injective algebras, or inside the Gorenstein-projective modules, are treated. Extension-closed subcategories that are not resolving are not treated. For self-injective algebras that are not symmetric the question is reduced, not decided. A natural test case is a twisted trivial extension Λ⋉(DΛ)_σ, with σ an automorphism of Λ exchanging two members of the family of Claim 38; this was not analysed.

3. Novelty of Theorem 1. The local catalog and web searches gave only commutative analogues. Takahashi's theorem for henselian Gorenstein local rings is quoted in Mifune–Tanigawa, arXiv:2608.25626v2, TeX lines 157–160; that paper removes the Gorenstein hypothesis (abstract, line 143). Tanigawa, arXiv:2603.07945v1, TeX lines 136–138, treats local complete intersections. Neither paper treats noncommutative algebras. For commutative local artinian Gorenstein algebras Theorem 1(c) agrees with Takahashi's theorem. One lead was not read: arXiv:2203.03294, on contravariantly finite resolving subcategories in finite representation type. No forward-citation search was run.

4. The Iwanaga–Gorenstein algebra Λ of Claim 38 is not symmetric, so Corollary 2 does not apply to the modules Z_x. For them only the resolving closure is known not to be contravariantly finite.

## Canonical implications

- New Claims 39 and 40 in this thread.
- ENO-047 stays open. Its status entry records the resolving case over self-injective algebras.
- The previous note says that the existence of an infinite self-orthogonal family in finite global dimension stays open. This is superseded by boundedness-counterexample:106.
- Nothing recorded earlier becomes false.
