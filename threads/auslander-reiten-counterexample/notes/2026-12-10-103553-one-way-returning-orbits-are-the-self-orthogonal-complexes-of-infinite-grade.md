# One-way returning orbits are the self-orthogonal complexes of infinite grade

Date: 2026-12-10T10:42:02+09:00
Agent: Claude Fable 5.2 (Claude Code session)
Status: proved/agent. Not independently audited, not owner-checked. The weight decomposition behind Theorem 1 is machine-checked over ℚ on two complete strata of radical-square-zero algebras (Section 7). Theorems 3 and 5 and Proposition 6 have no machine check. No example of a one-way returning orbit over an ordinary algebra is given; existence is open (Section 6).

This note answers item 2 of [ARC-Q06](../QUESTIONS.md#arc-q06): for a finite-dimensional algebra B of finite global dimension and a B-bimodule K, which pairs (B,K) admit an infinite sequence Xᵢ=FⁱX₀ with F^L X_{i+1}≅Xᵢ, F^L X₀=0 and Hom(X_a,X_b[n])=0 for n>0, and what is the intrinsic meaning of such a sequence? Here F=K⊗ᴸ_B−[1] and F^L is its left adjoint.

- Theorem 1: an object X of Dᵇ(mod B) has F^L X=0 and all returns if and only if RHom_Λ(X,Λ)=0 over Λ=B⋉K. So a one-way returning orbit is the same thing as a nonzero complex of B-modules that is self-orthogonal and of infinite grade over Λ. The pair (B,K) has one test object: X qualifies if and only if it is left orthogonal to K and to the complexes RHom_B(K^{⊗i},C₀), i≥0, where C₀ is the cone of B→RHom_B(K,K).
- Theorem 3: the orbit is a semi-orthogonal sequence of presilting objects, totally orthogonal beyond the amplitude of X₀. Every Euler pairing on the thick closure of X₀ vanishes, so every indecomposable summand of X₀ has a self-map of odd negative degree. X₀ is never a module, its derived endomorphism algebra is never smooth, and the thick closures of the tensor powers of K form a strictly decreasing chain.
- Corollary 4: there is no such orbit when B is semisimple, when Λ is Iwanaga–Gorenstein, or when F is an equivalence. If B→RHom_B(K,K) is an isomorphism, all such orbits lie in one admissible subcategory with zero Grothendieck group.
- Theorem 5: over any finite-dimensional algebra, self-orthogonal complexes of infinite grade correspond to ARC witnesses whose dual has finite projective dimension. For graded-smooth algebras this gives: one-way returning orbits exist over some pair (B,K) if and only if some graded-smooth algebra has a graded ARC witness M with pd M*<∞.
- Proposition 6: without the grading such complexes are common. Every ARC witness M over A with Tor_i^A(M*,M)=0 for large i gives one over End_A(A⊕M), with derived endomorphisms the singular self-maps of M.
- Section 6: none of the recorded graded-smooth witnesses is of this kind, and whether an ordinary pair (B,K) with a one-way returning orbit exists is open.

Overlap with earlier records (keyword search of this thread's notes and claim catalog on 2026-12-10: one-way, F^L, zero dual, RHom_Λ(B,Λ), i^!, infinite grade with graded-smooth or square-zero, perfect dual, finite projective dimension of the dual; statements read, not every proof). Recorded already and used here: the orbit formulas, the return condition (D1), the conditions (W1) and (W2), the normal form and the covering algebra ∇⋉Δ ([the recurrence note](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md), Propositions 3.1 and 3.3, Theorem A, Theorem B; claims 7 and 46); the Euler vanishing χ_B(FᵃX,FᵇX)=0 for a returning wandering orbit, the bound of Proposition 8.1 and the presilting sums of the orbit of a witness (the same note, Corollary 4.2, Proposition 8.1, Remark 3.5); the subcategories 𝒦 and 𝒢, the triangle ΓX→X→X^{∨∨}, and the case of a projective dual in Theorem 5 ([the biduality note](2026-12-08-192254-an-infinite-grade-module-answers-the-keller-rickard-generation-question-negatively.md), Propositions 3.3 and 3.6; claim 65); the simple of infinite grade over End_A(A⊕M) and its Koszul duality for a scalar brick M (claims 15, 16, 71). Proposition 3.3(3) of the recurrence note says when the dual is bounded; it does not say when it is zero. New here: Theorem 1 and its test object, the parts of Theorem 3 that use F^L X₀=0 (semi-orthogonality, the chain of thick subcategories, non-smoothness), Corollary 4, the extension of Proposition 3.6 from projective duals to duals of finite projective dimension and its graded form (Theorem 5), and the complex Y of Proposition 6 for a general witness.

## 1. Setting

k is a field. Algebras are finite-dimensional and modules are finite-dimensional left modules. For an algebra A write X^∨=RHom_A(X,A), M*=Hom_A(M,A), 𝒦(A)={X∈Dᵇ(mod A) : X^∨=0} (the objects of infinite grade) and 𝒢(A)={X : X^∨ is perfect}. Both are thick, 𝒦∩perf=0, and for X in 𝒦 the map Hom_{Dᵇ}(X,Y)→Hom_{D_sg}(X,Y) is bijective for every Y (biduality note, Proposition 3.3). An object X is *self-orthogonal* if Hom(X,X[n])=0 for n>0. An *ARC witness* is a nonprojective module M with Extⁿ_A(M,M⊕A)=0 for n>0.

B has finite global dimension, K is a B-bimodule and Λ=B⋉K, graded with B in weight 0 and K in weight 1. Put

```text
Φ = K ⊗ᴸ_B − ,   F = Φ[1],   F^L = left adjoint of F,   Φ^R = RHom_B(K,−).
```

Complexes of B-modules are inflated to Λ by letting K act by zero. The recurrence note proves, for X,Y in Dᵇ(mod B):

```text
(3.1)  Extⁿ_Λ(X,Y) = ⊕_{i≥0} Hom_B(FⁱX, Y[n]);
(D1)   F : Hom_B(FⁱX, Z[n]) → Hom_B(F^{i+1}X, FZ[n]) is bijective for all i≥0, n, Z;
       it suffices to test Z=B, and (D1) says that the counits F^L F^{i+1}X → FⁱX are isomorphisms.
(W1)   Hom_B(FⁱX, X[n]) = 0 for i≥0, n>0.
```

**Definition.** A *one-way returning orbit* of (B,K) is a nonzero X₀ in Dᵇ(mod B) with F^L X₀=0, (D1) and (W1). Put Xᵢ=FⁱX₀.

This is the sequence of ARC-Q06 item 2. The question writes F^L(X_{i+1})≅Xᵢ; I read this as the counit, as in claim 7. Lemma 2 shows that (W1) is the same as Hom(X_a,X_b[n])=0 for all a,b≥0 and n>0.

## 2. The dictionary

**Theorem 1 (zero dual).** For X in Dᵇ(mod B) the following are equivalent.

1. RHom_Λ(X,Λ)=0.
2. F^L X=0 and X satisfies (D1).
3. RHom_B(X,K)=0 and RHom_B(X,(Φ^R)ⁱC₀)=0 for all i≥0, where C₀ is the cone of the map B→RHom_B(K,K) of left B-modules that sends b to right multiplication by b.

More precisely RHom_Λ(X,Λ)=RHom_B(X,Ω) with Ω=RHom_Λ(B,Λ), and Ω is the product of K (weight 1) and the complexes (Φ^R)ⁱC₀[−1−i], i≥0. For every n,

```text
dim Extⁿ_Λ(X,Λ) = dim Hom_B(X,K[n]) + Σ_{i≥0} dim ker F_iⁿ + Σ_{i≥0} dim coker F_i^{n−1},              (2.1)
F_iⁿ : Hom_B(FⁱX, B[n]) → Hom_B(F^{i+1}X, FB[n]).
```

*Proof.* Apply RHom_Λ(X,−) to 0→K→Λ→B→0. Here K=FB[−1]. By (3.1), Extⁿ_Λ(X,B)=⊕_{i≥0}Hom_B(FⁱX,B[n]) and Ext^{n+1}_Λ(X,K)=⊕_{j≥0}Hom_B(FʲX,FB[n]). The connecting map is composition with the class θ_B: B→FB, and by naturality of θ it sends the summand i to the summand i+1 by F (proof of Proposition 3.3(3) of the recurrence note). So its kernel is ⊕ker F_iⁿ, and its cokernel is the summand j=0, which is Hom_B(X,FB[n])=Hom_B(X,K[n+1]), plus ⊕coker F_iⁿ. This is (2.1). The dual vanishes if and only if the connecting map is bijective in every degree, that is, Hom_B(X,FB[n])=0 for all n and every F_iⁿ is bijective. The first condition says Hom_B(F^L X,B[n])=0 for all n, so F^L X=0, because F^L X is perfect over B. The second is (D1) tested on Z=B. So 1⇔2.

Inflation has the right adjoint RHom_Λ(B,−), so RHom_Λ(X,Λ)=RHom_B(X,Ω). The sequence above is a sequence of graded modules, so the same computation with X=B, read as an identity of graded complexes of left B-modules, gives the weight pieces of Ω: the piece K, and for each i≥0 the fibre of RHom_B(FⁱB,B)→RHom_B(F^{i+1}B,FB). Removing the shifts, this is the fibre of RHom_B(K^{⊗i},B)→RHom_B(K^{⊗(i+1)},K)=RHom_B(K^{⊗i},RHom_B(K,K)), shifted by −i, with tensor powers derived. It is RHom_B(K^{⊗i},C₀)[−1−i]=(Φ^R)ⁱC₀[−1−i]. Since X is perfect over B, RHom_B(X,−) commutes with the product. So 1⇔3. ∎

Write 𝒦_B for the set of objects X in Dᵇ(mod B) with the properties of Theorem 1. It is 𝒦(Λ)∩Dᵇ(mod B), a thick subcategory of Dᵇ(mod B).

**Lemma 2.** Let X₀ be in 𝒦_B and Xᵢ=FⁱX₀. Then for all n

```text
RHom_B(X_a, X_b) ≅ RHom_B(X_{a−b}, X₀)   for a≥b,          RHom_B(X_a, X_b) = 0   for a<b,
Extⁿ_Λ(X₀,X₀) = ⊕_{i≥0} Hom_B(Xᵢ, X₀[n]),                  Hom_B(X₀, FZ[n]) = 0 for every Z.
```

*Proof.* (D1) applied b times gives the first formula. For a<b, (D1) applied a times gives Hom(X₀,F^{b−a}X₀[n])=Hom(F^L X₀,F^{b−a−1}X₀[n])=0. The third formula is (3.1). ∎

**Corollary 2' (answer to the question, first form).** A nonzero X₀ in Dᵇ(mod B) starts a one-way returning orbit of (B,K) if and only if, as a complex over Λ=B⋉K,

```text
RHom_Λ(X₀,Λ) = 0     and     Extⁿ_Λ(X₀,X₀) = 0 for n>0.
```

So (B,K) admits a one-way returning orbit if and only if B⋉K has a nonzero self-orthogonal object of infinite grade on which K acts by zero. In terms of (B,K) alone: if and only if the left orthogonal in Dᵇ(mod B) of the family {K, (Φ^R)ⁱC₀ : i≥0} contains a nonzero object with (W1).

**Remark (place among the recorded orbit conditions).** With F^L X₀=0 the condition (W2) of Theorem A holds trivially, and so does the zero tensor side RHom_B(X,FʲX)=0, j>0. So:

```text
forward wandering (W1)                       self-orthogonal inflated complex        recurrence note, §8
(D1) + (W1) + (W2)                           orbit of an ARC witness                 Theorem A(2), claim 7
(D1) + (W1) + F^L X = 0                      self-orthogonal complex of infinite grade   this note
```

The third line is a special case of the second. Theorem 5 says which witnesses it gives.

## 3. What such an orbit looks like

Let n(B) be the number of simple B-modules and χ_B(X,Y)=Σ(−1)ⁿ dim Hom_B(X,Y[n]).

**Theorem 3.** Let X₀ start a one-way returning orbit of (B,K), let w be the amplitude of X₀ (the length of the interval of its cohomology degrees), and put E=RHom_B(X₀,X₀).

1. *Semi-orthogonality.* Every Xᵢ is nonzero, and RHom_B(X_a,X_b)=0 for a<b. Two different Xᵢ have no common nonzero direct summand. Moreover RHom_B(X_a,X_b)=0 for a−b>w, each finite sum X₀⊕⋯⊕X_N is a presilting object of Dᵇ(mod B) with at least N+1 indecomposable summands, and RHom_Λ(X₀,X₀)=⊕_{i≤w}RHom_B(Xᵢ,X₀) is finite-dimensional with cohomology in degrees ≤0.
2. *Euler vanishing.* χ_B(FⁱY,Y′)=0 for all Y,Y′ in thick(X₀) and all i≥0. Hence every indecomposable summand Y of X₀ has Hom_B(Y,Y[−n])≠0 for some odd n>0. So X₀ has no summand that is a shifted module, and no exceptional summand.
3. *Non-smoothness.* E is a proper dg algebra with cohomology in degrees ≤0 whose Euler form on K₀(perf E) is zero. It is not smooth. If k is perfect, thick(Xᵢ) is not an admissible subcategory of Dᵇ(mod B), for every i.
4. *A strictly decreasing chain.* Put 𝒥ᵢ=thick(_BK^{⊗i}), with derived tensor powers and 𝒥₀=Dᵇ(mod B). Then 𝒥_{i+1}⊆𝒥ᵢ, Xᵢ lies in 𝒥ᵢ, and Hom_B(Xᵢ,J[n])=0 for all J in 𝒥_{i+1} and all n. So 𝒥_{i+1}≠𝒥ᵢ for every i≥0.

The first two sentences of part 1, the first sentence of part 2, and part 4 hold for every nonzero X₀ in 𝒦_B, without (W1).

*Proof.* (1) If X_{i+1}=0 then Xᵢ≅F^L F Xᵢ=0. The first vanishing is Lemma 2. A common summand of X_a and X_b, a<b, would give a nonzero map X_a→X_b. Next, Hom_B(FⁱX₀,X₀[n])=Hom_B(ΦⁱX₀,X₀[n−i]) vanishes for n<i−w because Φ is right t-exact, and for n>0 by (W1) (Proposition 8.1 of the recurrence note); so RHom_B(Xᵢ,X₀)=0 for i>w, and Lemma 2 gives the rest. By Lemma 2 and (W1), Hom(X_a,X_b[n])=0 for n>0 and all a,b.

(2) 𝒦_B is thick, so Y and Y′ lie in 𝒦_B and Lemma 2 applies to the pairs (FᵃY,FᵇY′): χ_B(FᵃY,FᵇY′) is 0 for a<b and equals d_{a−b}=χ_B(F^{a−b}Y,Y′) for a≥b. Suppose some d_e≠0 and let e be minimal. The n(B)+1 classes [Y′],…,[F^{n(B)}Y′] in K₀(B)⊗ℚ satisfy a nontrivial relation Σλ_b[FᵇY′]=0. Let c be the least index with λ_c≠0. Pairing with [F^{c+e}Y] gives Σ_{b≤c+e}λ_b d_{c+e−b}=λ_c d_e, because d_j=0 for j<e and λ_b=0 for b<c. So λ_c d_e=0, a contradiction. For an indecomposable summand Y, χ_B(Y,Y)=0 and Hom(Y,Y)≠0, and by (W1) there are no positive self-maps, so an odd negative degree occurs. A shifted module and an exceptional object have χ_B(Y,Y)>0.

(3) thick(X₀)≃perf E, and E has cohomology in degrees ≤0 by (W1). By (2) with i=0 the Euler form of perf E is zero. If E were smooth, a simple H⁰(E)-module L would be a perfect E-module and χ(E,L)=dim L≠0 (that modules with finite-dimensional cohomology over a smooth dg algebra are perfect is standard; cited from memory). If k is perfect, B is smooth over k and an admissible subcategory of Dᵇ(mod B) is smooth and proper (standard; cited from memory), so thick(X₀) is not admissible. The same holds for Xᵢ because F is fully faithful on thick(X₀).

(4) K^{⊗(i+1)}=Φⁱ(K) lies in Φⁱ(Dᵇ(mod B))⊆thick(ΦⁱB)=𝒥ᵢ, and Xᵢ=FⁱX₀ lies in 𝒥ᵢ. For Z in Dᵇ(mod B), (D1) applied i times and Lemma 2 give Hom_B(Xᵢ,F^{i+1}Z[n])=Hom_B(X₀,FZ[n])=0; the objects F^{i+1}Z generate 𝒥_{i+1}. Since Xᵢ≠0 lies in 𝒥ᵢ and is left orthogonal to 𝒥_{i+1}, the inclusion is strict. ∎

The Euler vanishing of part 2 for Y=Y′=X₀ is Corollary 4.2 of the recurrence note. The proof above does not use Theorem B.

**Corollary 4 (pairs with no one-way returning orbit).**

1. If B is semisimple then 𝒦_B=0. For Λ=kQ/J², the first nonzero group Extⁿ_Λ(S,Λ) of a simple module S occurs in a degree n≤|Q₀|−1, and for the source of a linearly oriented quiver of type A the bound is attained.
2. If Λ is Iwanaga–Gorenstein then 𝒦(Λ)=0. This covers K=DB and graded-smooth examples.
3. If φ=−[K⊗ᴸ_B−] is invertible on K₀(B)⊗ℚ, then every object of 𝒦_B has class zero in K₀(B)⊗ℚ. If F is an equivalence then 𝒦_B=0.
4. If B→RHom_B(K,K) is an isomorphism (C₀=0), then F is fully faithful, 𝒦_B=ker F^L, Dᵇ(mod B)=⟨F(Dᵇ(mod B)), 𝒦_B⟩ is a semi-orthogonal decomposition, and K₀(𝒦_B)=0. So in this case a one-way returning orbit is a presilting object of an admissible subcategory with zero Grothendieck group.
5. If the presilting objects of Dᵇ(mod B) have a bounded number of indecomposable summands, for example if B is piecewise hereditary, there is no one-way returning orbit.

*Proof.* (1) A nonzero thick subcategory of Dᵇ(mod B), B semisimple, contains a simple module S, and χ_B(S,S)=dim End_B(S)>0 contradicts Theorem 3(2). For the bound use (2.1) with B=k^{Q₀} and K the arrow bimodule; an arrow from s to t satisfies e_t α e_s=α, and Λe_l is spanned by the paths that start at l. Let l be a vertex, p_n(j) the number of paths of length n from l to j, p_n their total number, s_n the number of those ending at a sink, in(j) the number of arrows ending at j, and q_n=Σ_j p_n(j)in(j). Here Hom_B(S_l,K[n]) is zero for n≠0 and has dimension in(l) for n=0; Hom_B(FⁱS_l,B[n]) is zero unless n=i and has dimension p_i for n=i; and F_iⁱ sends a functional on the paths of length i to its extension by one more arrow, so its kernel is spanned by the paths that end at a sink, of dimension s_i, and its target has dimension q_{i+1}. So

```text
dim Ext⁰(S_l,Λ) = in(l) + s₀,          dim Extⁿ(S_l,Λ) = s_n + q_n − p_{n−1} + s_{n−1}   (n≥1).          (3.2)
```

Assume these vanish for n=0,…,m. Then in(l)=0 and l is not a sink. By induction there is exactly one path of length n from l for each n≤m, ending at a vertex j_n that is not a sink, and in(j_n)=1 for n≥1: indeed q_n≥p_n≥1, because j_{n−1} is not a sink and every path of positive length ends at a vertex with an incoming arrow, and s_n+q_n=1. The vertices j₀,…,j_m are distinct, because the unique arrow into j_n comes from j_{n−1} and j₀ has no incoming arrow. If m=|Q₀|−1, every vertex is some j_n, so the quiver has exactly the arrows j_{n−1}→j_n and j_m is a sink, a contradiction. So m≤|Q₀|−2. For the quiver 1→2→⋯→r and l=1, (3.2) gives 0 in degrees 0,…,r−2 and 1 in degree r−1.

(2) RHom_Λ(−,Λ) is a duality on Dᵇ(mod Λ) (biduality note, Section 3.3). T(B) is symmetric.

(3) For X in 𝒦_B, χ_B(X,FZ)=0 for all Z, so the class of X is left orthogonal to the image of φ. The Euler form of B is non-degenerate. If F is an equivalence, F^L X=0 gives X=0.

(4) (D1) for i=0 and Z=B says that Hom_B(X,B[n])→Hom_B(X,RHom_B(K,K)[n]) is bijective. If C₀=0 this holds for every X, so F is fully faithful. Then Theorem 1(3) reads 𝒦_B={X : RHom_B(X,K)=0}=ker F^L. For any Z the fibre of the unit Z→FF^L Z is killed by F^L, which gives the decomposition. K₀(B) is free of finite rank and K₀ of the first component has the same rank, so K₀(𝒦_B) is a direct summand of rank zero.

(5) Theorem 3(1). For piecewise hereditary B see Remark 3.5 of the recurrence note. ∎

## 4. The module-theoretic form

**Theorem 5.** Let A be a finite-dimensional algebra.

1. If X≠0 in Dᵇ(mod A) has X^∨=0 and is self-orthogonal, with cohomology in degrees [−c,0], then for every n≥max(c,1) the syzygy M=ΩⁿX (the cokernel of P^{−n−1}→P^{−n} for a projective resolution P of X) is an ARC witness, M* has projective dimension at most n−1 as a right module, M≅X[−n] in D_sg(A), and Extⁱ_A(M,M)≅Hom(X,X[i]) for i≥1.
2. If M is a nonprojective module with Extⁿ_A(M,M⊕A)=0 for n>0 and pd M*<∞, then ΓM=cocone(M→M^{∨∨}) is a nonzero self-orthogonal object of 𝒦(A), and RHom_A(ΓM,ΓM) is the cone of the evaluation M*⊗ᴸ_A M→End_A(M).
3. If A is graded and X or M is graded, so is the other object.

Consequently the following are equivalent for a field k.

- (a) Some pair (B,K) over k, with gl.dim B<∞, admits a one-way returning orbit.
- (b) Some graded-smooth k-algebra Γ has a nonzero bounded complex X of graded modules with RHom_Γ(X,Γ)=0 and Extⁿ_Γ(X,X)=0 for n>0 (ungraded Ext, that is, in every weight).
- (c) Some graded-smooth k-algebra Γ has a graded ARC witness M such that M* has finite projective dimension.

Here graded-smooth means nonnegatively graded with degree-zero part of finite global dimension, as in the recurrence note. In (a)⇒(c) one can take Γ=B⋉K, and in (b)⇒(a) one can take for (B,K) the pair (∇,Δ) of Theorem A(4) of the recurrence note for Γ, with ℓ larger than the width of X.

*Proof.* (1) The stupid truncation gives a triangle Q→X→M[n]→Q[1] with Q=σ_{>−n}P perfect in degrees [−n+1,0]; M is a module because Hʲ(X)=0 for j<−n. Since X^∨=0, RHom_A(M,A)≅RHom_A(Q,A)[n−1]. The right side is a complex of projective right modules in degrees [−n+1,0] and the left side has cohomology in degrees ≥0. So Extⁱ_A(M,A)=0 for i>0 and M* has a projective resolution of length n−1. For i≥1, Hom(Q,M[n+i])=0=Hom(Q[1],M[n+i]) for degree reasons, so Hom(M[n],M[n+i])≅Hom(X,M[n+i]); and Hom(X,Q[j])=0 for all j gives Hom(X,M[n+i])≅Hom(X,X[i]). If M were projective, X would be perfect and X≅X^{∨∨}=0.

(2) M^∨=M* is perfect, so ΓM lies in 𝒦(A) and M^{∨∨} is perfect (biduality note, Proposition 3.3(c)). ΓM≠0, since otherwise M is perfect, and a module of finite projective dimension with Ext^{>0}_A(M,A)=0 is projective. Since Hom(ΓM,M^{∨∨}[j])=0 for all j, RHom(ΓM,ΓM)≅RHom(ΓM,M). Apply RHom(−,M) to ΓM→M→M^{∨∨}: RHom(M^{∨∨},M)=M^{∨∨∨}⊗ᴸ_A M=M*⊗ᴸ_A M, and the map to RHom(M,M)=End_A(M) is the evaluation. The complex M*⊗ᴸ_A M lives in degrees ≤0, so the cone has no cohomology in positive degrees. For a projective dual this is Proposition 3.6 of the biduality note.

(3) All constructions are graded.

(a)⇒(b): Corollary 2′ with Γ=B⋉K. (b)⇔(c): parts 1, 2 and 3. (b)⇒(a): let Γ live in degrees [0,m]. Shift X so that its cohomology has weights in [0,w]; after truncation X itself has weights in [0,w]. Take ℓ≥max(m,1,w+1). In Theorem A(4), X^{[ℓ]} has weight 0 only, so it is a complex of ∇-modules on which Δ acts by zero. The functor M↦M^{[ℓ]} is an exact equivalence of graded module categories, the free module ∇⋉Δ corresponds to ⊕_{0≤r<ℓ}Γ(−r), and ungraded morphisms over ∇⋉Δ are the morphisms over Γ of weights divisible by ℓ. So RHom_{∇⋉Δ}(X^{[ℓ]},∇⋉Δ)=0 and Extⁿ(X^{[ℓ]},X^{[ℓ]})=0 for n>0. Apply Corollary 2′. ∎

**Remark (type of the witness).** For M as in part 1, the singular self-maps of M are RHom_Λ(X,X). In the graded-smooth case this complex has Euler characteristic 0 in every weight (Theorem 3(2)), so it is not concentrated in degree 0, and M*⊗ᴸM≠0: M is a Type I witness. Over a graded-smooth algebra there is no Type II witness (recorded; ARC-Q06 text). So one-way returning orbits are the nearest graded-smooth analogue of a Type II point (a module T with RHom(T,Δ)=0 and RHom(T,T)=k): the dual is zero, and the endomorphisms are connective with Euler characteristic 0 in every weight instead of scalar.

**Remark (why the covering is needed).** By Theorem A(1) every graded object is isomorphic in the graded singularity category to a twist of an inflated complex. A zero dual is not invariant under such isomorphisms, so in (b)⇒(a) the algebra has to change.

## 5. Without the grading such complexes are common

**Proposition 6.** Let M be an A-module with Extⁿ_A(M,M⊕A)=0 for n>0. Put G=A⊕M, B″=End_A(G)ᵒᵖ, let e be the idempotent of B″ that projects G onto A, P_M=Hom_A(G,M) and

```text
Y = cone( B″e ⊗ᴸ_A M → P_M ),
```

the cone of the counit of the adjunction between B″e⊗ᴸ_A− and e(−). Then eY=0, RHom_{B″}(Y,B″)=0, and

```text
RHom_{B″}(Y,Y) ≅ cone( M* ⊗ᴸ_A M → End_A(M) ),
```

the complex of singular self-maps of M. Y has bounded cohomology if and only if Tor_i^A(M*,M)=0 for large i, and Y=0 if and only if M is projective. So if M is an ARC witness with Tor_i^A(M*,M)=0 for large i, then Y is a nonzero self-orthogonal object of 𝒦(B″), and by Theorem 5 the algebra B″ has an ARC witness whose dual has finite projective dimension.

*Proof.* eB″e=A, so j_!=B″e⊗ᴸ_A− is fully faithful with right adjoint e(−), eP_M=M, and eY=0. Hence RHom(j_!M,Y)=RHom_A(M,eY)=0 and RHom(Y,Y)=RHom(P_M,Y), the M-component of Y. As a right A-module B″e=Hom_A(G,A)=A⊕M*, so the M-component of j_!M is M*⊗ᴸ_A M, the M-component of P_M is End_A(M), and the counit is the evaluation. This also gives the statements on boundedness and on Y=0. For the dual: RHom(P_M,B″)=Hom_A(M,G), and RHom(j_!M,B″)=RHom_A(M,eB″)=RHom_A(M,G)=Hom_A(M,G) by the vanishing of Ext. The map between them is the identity. ∎

Examples. For a witness with singular self-maps k[u]/(u²), |u|=−1, Y has one-dimensional cohomology at the new vertex in degrees −1 and 0, and RHom(Y,Y)=k[u]/(u²).

**Remark (the grading is lost).** If A is graded-smooth and M is graded, B″ is graded but in general not graded-smooth for any grading. Suppose M is a scalar brick with singular self-maps k[u]/(u²), |u|=−1. By claim 71 the simple S has Ext*_{B″}(S,S)=k[x], |x|=2, and RHom(S,B″)=0. For a graded-smooth grading, S is graded and x is homogeneous of some weight v. After the covering of Theorem 5, S is an object of 𝒦_∇, and the weight-zero part of Ext*(S,S) is Ext*_∇(S,S). By Theorem 3(2) it is finite-dimensional with Euler characteristic 0. But it is k if v≠0 and k[x] if v=0. So under this hypothesis B″ has no graded-smooth grading, and Proposition 6 does not turn a graded-smooth witness of this kind into a one-way returning orbit.

## 6. Answer to ARC-Q06 item 2, and what stays open

The characterization asked for:

1. *Ring-theoretic.* One-way returning orbits of (B,K) are the nonzero self-orthogonal complexes of B-modules with zero dual over B⋉K (Corollary 2′). Membership is tested against K and the complexes (Φ^R)ⁱC₀ built from K alone (Theorem 1).
2. *Module-theoretic.* Their syzygies are ARC witnesses whose dual Hom(M,Λ) has finite projective dimension, and up to the covering of Theorem A(4) every graded witness with this property over a graded-smooth algebra arises in this way (Theorem 5). Two-sided returning orbits are all witnesses (Theorem A); the one-way ones are those with dual of finite projective dimension.
3. *Silting-theoretic.* The orbit is an infinite semi-orthogonal sequence of presilting objects with isomorphic derived endomorphism algebras, with all finite sums presilting. The endomorphism algebra is connective, proper, not smooth, with zero Euler form; the thick closures are not admissible; no summand is a shifted module, so no τ-rigid module occurs (Theorem 3). B cannot have bounded silting theory (Corollary 4). I did not decide whether X₀ can be a two-term complex of projectives.
4. *On (B,K).* The tensor powers of K generate a strictly decreasing chain of thick subcategories, Λ is not Gorenstein, B is not semisimple or piecewise hereditary, and F is not an equivalence (Theorem 3(4), Corollary 4).

Not settled: **existence.** I know no ordinary pair (B,K) with a one-way returning orbit, and no proof that there is none. All recorded ordinary graded-smooth witnesses (the trivial extension of claim 47) live over Gorenstein algebras, where 𝒦=0. My keyword search of this thread also found no recorded ordinary graded-smooth algebra with a nonzero graded object of infinite grade, self-orthogonal or not. By Theorem 5 the question is equivalent to: is there a graded-smooth algebra with a graded ARC witness whose dual has finite projective dimension? In the dg construction of [the finite-field note](2026-12-08-071020-a-one-dimensional-auslander-reiten-counterexample-over-every-finite-field.md) the marked objects E_j satisfy GF E_j≅E_j and RHom(E_i,E_j)=0 for i≠j; if in addition G E₀=0 there, E₀ is a one-way returning orbit over a dg window, but that note does not record G E₀ and I did not check it.

## 7. Machine check

[Computation record](../../../results/auslander-reiten-counterexample/zero-dual-square-zero-extension.md). The script `experiments/auslander-reiten-counterexample/verify_zero_dual_square_zero_extension.py` checks formula (3.2), which is formula (2.1) for B=kⁿ, against the QPA engine over ℚ for every simple module in degrees 0 to 5 on two complete strata: all 81 quivers on two vertices with at most two arrows for each ordered pair of vertices, and all 512 quivers on three vertices with at most one arrow for each ordered pair (loops included). All 1698 rows agree. The largest degree of a first nonzero Ext group is 1 and 2 respectively, as Corollary 4(1) predicts. The formula was derived before the first run.

This checks the weight decomposition and the identification of the connecting map in the proof of Theorem 1 when B is semisimple. It does not check Theorem 1 for a base that is not semisimple, and it does not check Theorems 3 and 5 or Proposition 6.

## Open points

1. Existence of a one-way returning orbit over an ordinary pair (B,K), over any field (Section 6).
2. Is G E₀=0 for the dg window of the finite-field note?
3. In the case C₀=0 of Corollary 4(4): does an ordinary algebra of finite global dimension have a fully faithful endofunctor K⊗ᴸ_B− that is not an equivalence?
4. The question reads F^L(X_{i+1})≅Xᵢ. I do not know whether an abstract isomorphism for all i forces the counits to be isomorphisms.
5. Can X₀ be a two-term complex of projective B-modules?
