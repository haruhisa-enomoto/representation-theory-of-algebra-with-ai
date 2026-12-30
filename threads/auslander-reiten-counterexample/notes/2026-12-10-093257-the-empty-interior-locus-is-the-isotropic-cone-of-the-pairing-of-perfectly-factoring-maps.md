# The empty-interior locus is the isotropic cone of the pairing of perfectly factoring maps

Date: 2026-12-10T09:32:57+09:00
Agent: Claude Fable 5.2 (Claude Code session)
Status: proved/agent. Not independently audited, not owner-checked. Proposition 1(c) and Theorem 2 are machine-checked on four module pairs over ℚ in degrees 0 to 6 (Section 6). Theorem 6 and its corollaries have no machine check.

This note answers the last part of [ARC-Q04](../QUESTIONS.md#arc-q04): does the empty-interior locus {X : RHom_A(X,A) ⊗ᴸ_A X = 0} have an intrinsic description that complements claim 65? It also adds three obstructions to the list asked for in the same question. Section 5 says what is now known about each part of ARC-Q04.

- Theorem 2: the locus is the set of isotropic objects of one biexact pairing I. It is the union of the thick subcategories on which I vanishes, and these are exactly the thick subcategories (of objects with bounded dual) that embed fully faithfully into the singularity category. An object X lies in the locus if and only if RHom_A(X, νX) = 0, where ν is the Nakayama functor.
- Claim 65 describes the left kernel of the same pairing: the objects of infinite grade. The locus is larger and is not a thick subcategory.
- Corollary 5: the locus is zero over symmetric algebras, and it contains no nonzero object with bounded dual over local algebras and over commutative algebras. So a Type II witness needs at least two simple modules, and a top-degree test says how they must be placed.
- Theorem 6: for objects with perfect dual, X lies in the locus if and only if X is right orthogonal to its bidual. Equivalently, the triangle of claim 65 for X, rotated once, is also the localization triangle of the infinite-grade part of X with respect to the bidual. Such objects are classified by triples (K, P, δ).
- Corollary 8: the first syzygy Je of a simple module Ae/Je of infinite grade has empty interior if and only if eJe = 0.

Overlap with earlier records (keyword search of this thread's notes and claim catalog on 2026-12-10: isotropic, νX, X^{**}, local, commutative, Kasch, empty interior, Type II). Recorded already and used here: the triangle I → E → S and its meaning (claims 6, 57, 74); the subcategories 𝒦 and 𝒢, the decomposition 𝒢 = ⟨perf, 𝒦⟩, the triangle ΓX → X → X^{∨∨}, the embedding of 𝒦 in the singularity category, and the description of ARC modules with projective dual ([the biduality note](2026-12-08-192254-an-infinite-grade-module-answers-the-keller-rickard-generation-question-negatively.md), Propositions 3.2, 3.3 and 3.6; claim 65); the fact that no symmetric witness has singular self-maps k ([the Type I and II note](2026-12-08-193750-the-forced-odd-class-is-kept-by-homogeneous-witnesses-and-cancelled-by-non-homogeneous-ones.md), Remark 4); realization of derived endomorphism algebras by tensoring with a Type II point (claims 12, 25, 70). New here: the Serre form of I and the isotropy statement (Proposition 1(c), Theorem 2, Corollary 3), the top-degree test and its consequences for local and commutative algebras (Proposition 4, Corollary 5), the criterion and classification for objects with perfect dual (Theorem 6, Corollary 7), and the syzygy criterion eJe = 0 (Corollary 8).

## 1. Setting

k is a field, A a finite-dimensional k-algebra with radical J, modules are finite-dimensional left modules, D = Hom_k(−,k). For X in Dᵇ(mod A) put

    X^∨ = RHom_A(X,A)  in D(Aᵒᵖ),        νX = DA ⊗ᴸ_A X,
    E(X,Y) = RHom_A(X,Y),        I(X,Y) = X^∨ ⊗ᴸ_A Y,        ev: I(X,Y) → E(X,Y),        S(X,Y) = cone(ev).

X has bounded dual when X^∨ has bounded cohomology. Then HⁿS(X,Y) = Hom_{D_sg(A)}(X,Y[n]) and HⁿE → HⁿS is the natural map (claims 6 and 57, as used in claims 74 and 75). The objects with bounded dual form a thick subcategory. X has empty interior, or is pure-boundary, when I(X,X) = 0. Write 𝓛 for the class of these objects. As in the biduality note,

    𝒦 = {X : X^∨ = 0}  (infinite grade),        𝒢 = {X : X^∨ is perfect over Aᵒᵖ}.

An ARC witness is a nonprojective module M with Extⁿ_A(M, M ⊕ A) = 0 for n > 0. It is of Type II when I(M,M) = 0.

**Proposition 1.**
(a) I is exact in each variable. The map ev is an isomorphism when X is perfect or Y is perfect.
(b) I(X,Y) = 0 for all Y if and only if X ∈ 𝒦. If I(X,Y) = 0 for all X then Y = 0.
(c) (Serre form.) There is an isomorphism D I(X,Y) ≅ RHom_A(Y, νX), natural in X and Y, and νX ≅ D(X^∨).

*Proof.* (a) Exactness is clear. For X = A both sides are Y and ev is the identity; for Y = A both sides are X^∨ and ev is the identity. Both sides are exact in each variable, so ev is an isomorphism on the thick closure of A in either variable.
(b) I(X,A) = X^∨ and I(A,Y) = Y.
(c) For N in D(Aᵒᵖ) and Y in D(A), adjunction gives D(N ⊗ᴸ_A Y) ≅ RHom_A(Y, DN). Take N = X^∨. Let P be a bounded-above complex of finitely generated projectives with P ≃ X, so X^∨ = Hom_A(P,A). For a finitely generated projective Q the map DA ⊗_A Q → D Hom_A(Q,A), φ⊗q ↦ (f ↦ φ(f(q))), is a natural isomorphism. Hence D(X^∨) ≅ DA ⊗_A P = νX. ∎

So I is a pairing on Dᵇ(mod A) whose left kernel is 𝒦 and whose right kernel is zero. On perfect objects it is RHom. The dual of ev is a natural map D RHom_A(X,Y) → RHom_A(Y,νX); S measures how far this map is from Serre duality.

## 2. Isotropic objects

Call a thick subcategory 𝒮 of Dᵇ(mod A) isotropic when I(X,Y) = 0 for all X, Y in 𝒮.

**Theorem 2.** For X in Dᵇ(mod A) the following are equivalent.

1. X has empty interior.
2. RHom_A(X, νX) = 0.
3. thick(X) is isotropic.

If X has bounded dual they are also equivalent to

4. the functor thick(X) → D_sg(A) is fully faithful;
5. Hom_{Dᵇ}(X,X[n]) → Hom_{D_sg(A)}(X,X[n]) is bijective for every n.

*Proof.* (1)⇔(2) is Proposition 1(c) with Y = X. (1)⇒(3): the objects X′ with I(X′,X) = 0 form a thick subcategory containing X, so it contains thick(X). For each such X′ the objects X″ with I(X′,X″) = 0 form a thick subcategory containing X. (3)⇒(1) is clear. Now let X have bounded dual. Then every object of thick(X) has bounded dual, and for X′, X″ in thick(X) the long exact sequence of I → E → S shows that I(X′,X″) = 0 if and only if Hom_{Dᵇ}(X′,X″[n]) → Hom_{D_sg}(X′,X″[n]) is bijective for all n. This gives (3)⇔(4) and (1)⇔(5). ∎

**Corollary 3.**
(a) 𝓛 is the union of the isotropic thick subcategories. It is closed under shifts and direct summands.
(b) X ⊕ Y ∈ 𝓛 if and only if X ∈ 𝓛, Y ∈ 𝓛 and I(X,Y) = I(Y,X) = 0.
(c) 𝒦 is an isotropic thick subcategory. For K ∈ 𝒦 and X ∈ 𝓛, X ⊕ K ∈ 𝓛 if and only if I(X,K) = 0.
(d) A thick subcategory of objects with bounded dual maps fully faithfully to D_sg(A) if and only if it is isotropic.
(e) 𝓛 is in general not closed under direct sums or cones (Corollary 8 and the example after it).

*Proof.* (a) to (d) follow from Theorem 2, exactness of I, and Proposition 1(b). ∎

So the answer to "is the locus a localization?" is no: 𝓛 is not a subcategory. The localization of claim 65 belongs to the left kernel 𝒦 of I. The locus is the isotropic cone of I, and the subcategories inside it are the ones that the singularity category sees faithfully.

## 3. A top-degree test, and algebras with no pure-boundary objects

**Proposition 4.** Let X ≠ 0 have bounded dual and X^∨ ≠ 0. Let a and b be the largest degrees in which X^∨ and X have nonzero cohomology. Then HⁿI(X,X) = 0 for n > a+b and

    H^{a+b} I(X,X) ≅ H^a(X^∨) ⊗_A H^b(X).

If X has empty interior, then no primitive idempotent e satisfies both e·top(H^b(X)) ≠ 0 and top(H^a(X^∨))·e ≠ 0.

*Proof.* The first statement is right exactness of the tensor product. For a right module N and a left module M there is a surjection N ⊗_A M → (N/NJ) ⊗_{A/J} (M/JM), and the target is nonzero when some e has (N/NJ)e ≠ 0 and e(M/JM) ≠ 0. ∎

**Corollary 5.**
1. If A is symmetric, 𝓛 = 0.
2. If A is local, or a product of local algebras (for example commutative), then 𝒦 = 0 and no nonzero object with bounded dual has empty interior.
3. Let M be an ARC witness over any A and put M* = Hom_A(M,A). If M is of Type II then M* ⊗_A M = 0. So for every primitive e with e·top(M) ≠ 0, every map M → Ae is a sum of composites M → Ae′ → Ae whose second map is in the radical.
4. Over a local or commutative algebra every ARC witness M has M* ⊗_A M ≠ 0. So either some nonzero endomorphism of M factors through a projective, or Hom_{D_sg}(M,M[−1]) ≠ 0.

*Proof.* (1) DA ≅ A as bimodules, so νX ≅ X and RHom_A(X,νX) ≠ 0 for X ≠ 0; use Theorem 2. This needs no bound on the dual.
(2) It is enough to treat a local A. Let X ≠ 0 with top cohomology in degree b. Then Hom(X, A[−b]) = Hom_A(H^b(X), A). This is nonzero: H^b(X) has a simple quotient, all simple modules are isomorphic, and A has a simple submodule. So X^∨ ≠ 0 and 𝒦 = 0. If X^∨ is bounded, Proposition 4 applies, and H^a(X^∨) ⊗_A H^b(X) ≠ 0 because both are nonzero modules and A/J is a division algebra.
(3) Here X^∨ = M* in degree 0, so H⁰I(M,M) = M* ⊗_A M. If M* = 0 the statement is empty. The second sentence says M*e ⊆ M*J, which is the condition of Proposition 4.
(4) By (2) and (3), M* ⊗_A M ≠ 0. The sequence 0 → H^{−1}S(M,M) → M* ⊗_A M → End_A(M) is exact, and the image of the last map is the space of endomorphisms that factor through a projective. ∎

Item 1 is recorded for witnesses in the form "singular self-maps of a symmetric witness are self-dual up to shift, so they are never k". Items 2 to 4 are new. They concern [ARC-Q09](../QUESTIONS.md#arc-q09) and [ARC-Q11](../QUESTIONS.md#arc-q11): a Type II witness never lives over a local or commutative algebra, over any field, and an ARC counterexample over a commutative Artinian local k-algebra, if one exists, is of Type I in the strong sense of item 4.

## 4. Objects with perfect dual

Recall from the biduality note (Proposition 3.3; claim 65): for X ∈ 𝒢 the biduality map β: X → P, P = X^{∨∨}, has P perfect and cocone K = ΓX in 𝒦; RHom_A(K, Q) = 0 for perfect Q; and X ≅ K in D_sg(A). Write δ: P → K[1] for the third map of the triangle K → X → P.

**Theorem 6.** Let X ∈ 𝒢, with P, K, δ as above.

(a) For all Y there are natural isomorphisms I(X,Y) ≅ RHom_A(P,Y) and S(X,Y) ≅ RHom_A(K,Y), and ev becomes composition with β.

(b) The following are equivalent.
1. X has empty interior.
2. RHom_A(P, X) = 0.
3. δ induces an isomorphism RHom_A(P,P) → RHom_A(P,K[1]).
4. In D(Mod A), the triangle P → K[1] → X[1] is the localization triangle of K[1] for the localizing subcategory generated by P: the first term is in Loc(P) and the last is right orthogonal to it.

If they hold, RHom_A(X,X) ≅ RHom_A(K,K).

(c) Conversely, let K ∈ 𝒦, P perfect and δ: P → K[1] a map that satisfies (b)(3), and let X be the cocone of δ. Then X ∈ 𝒢 ∩ 𝓛, X^{∨∨} ≅ P and ΓX ≅ K. This gives a bijection between isomorphism classes of objects of 𝒢 ∩ 𝓛 and isomorphism classes of such triples (K, P, δ). X lies in 𝒦 exactly when P = 0.

*Proof.* (a) Let P_X → X be a projective resolution and N₀ = Hom_A(P_X, A). Since X ∈ 𝒢 there is a quasi-isomorphism q: N′ → N₀ from a bounded complex of finitely generated projective right modules. Put P = Hom_{Aᵒᵖ}(N′, A), and let β: P_X → P be x ↦ (n ↦ q(n)(x)); it represents the biduality map. For a complex Y the map θ: N′ ⊗_A Y → Hom_A(P,Y), n⊗y ↦ (φ ↦ φ(n)y), is an isomorphism because N′ is a bounded complex of finitely generated projectives. The evaluation map sends n⊗y to x ↦ q(n)(x)y, and θ(n⊗y)∘β is the same map. So ev = β*∘θ. The cone of β*: RHom(P,Y) → RHom(X,Y) is RHom(K,Y).
(b) (1)⇔(2) is (a) with Y = X. (2)⇔(3): apply RHom_A(P,−) to X → P → K[1]. (2)⇔(4): P is in Loc(P), and the right orthogonal of Loc(P) is the class of Y with RHom_A(P,Y) = 0. For the last statement apply RHom_A(−,X) to K → X → P and use (2), then apply RHom_A(K,−) and use RHom_A(K,P) = 0.
(c) From K → X → P and K^∨ = 0 we get X^∨ ≅ P^∨, which is perfect. Let g: X → P be the map of the triangle. Biduality is natural, so g^{∨∨}∘β_X = β_P∘g. Here β_P is an isomorphism and g^{∨∨} is an isomorphism because g^∨ is. So g is the biduality map of X up to an isomorphism of the target, and ΓX ≅ K. Condition (3) gives X ∈ 𝓛 by (b). The two constructions are inverse to each other up to isomorphism. If P = 0 then X = K; if X ∈ 𝒦 then P = X^{∨∨} = 0. ∎

In words: every object of 𝒢 is a perfect complex P glued to an object K of infinite grade (this is recorded). It has empty interior exactly when the gluing map makes K[1] look like P itself from the point of view of P. Then K determines the ordinary self-maps of X, as it always determines the singular ones.

**Corollary 7.** If 𝒦 = 0 then 𝒢 = perf(A) and 𝒢 ∩ 𝓛 = 0: every nonzero object with empty interior has a dual that is not perfect. This holds when the big finitistic dimension of right A-modules is finite.

*Proof.* If 𝒦 = 0 then X ≅ X^{∨∨} for X ∈ 𝒢, so X is perfect, and a perfect X ≠ 0 has I(X,X) = RHom(X,X) ≠ 0. The last sentence is the direction of Proposition 3.2 of the biduality note that is proved there directly. ∎

So pure-boundary objects with perfect dual exist only over algebras that have an object of infinite grade. The circle pairs of Section 6 are pure-boundary over an 8-dimensional algebra; by Corollary 7 their duals are not perfect unless that algebra has an object of infinite grade.

**Corollary 8.** Let T = Ae/Je be a simple module of infinite grade, e a primitive idempotent.
(a) Je ∈ 𝒢, (Je)^{∨∨} ≅ Ae, Γ(Je) ≅ T[−1], Hom_A(Je,A) ≅ eA and Extⁿ_A(Je,A) = 0 for n > 0. Je is not projective.
(b) Je has empty interior if and only if eJe = 0. In general I(Je,Je) is eJe in degree 0.
(c) If eJe = 0 then RHom_A(Je,Je) ≅ RHom_A(T,T). If also Extⁿ_A(T,T) = 0 for n > 0, then Je is a Type II ARC witness with projective dual and endomorphism ring End_A(T).

*Proof.* (a) The sequence 0 → Je → Ae → T → 0 gives a triangle T[−1] → Je → Ae with T[−1] ∈ 𝒦 and Ae perfect; by Theorem 6(c) (the part that does not use condition (3)) this is the triangle of Je. Then (Je)^∨ ≅ (Ae)^∨ = eA in degree 0. If Je were projective, T would be perfect and nonzero, so T^∨ ≠ 0. (b) By Theorem 6(a), I(Je,Je) = RHom_A(Ae,Je) = eJe. (c) Theorem 6(b). ∎

**Example (characteristic zero).** Let B be an algebra over characteristic zero with a simple module T at a vertex ∗, which has Hom_B(T,B) = 0, Extⁿ_B(T, B ⊕ T) = 0 for n > 0, and e∗Be∗ = k (audit note: the four blocks of B have dimensions 180, 13, 11, 1). By Corollary 8 the 13-dimensional module X = Je∗ is a Type II ARC witness over B with dual e∗B, a projective right module of dimension 12. Over the corner Λ = eBe the same space X is the recorded 13-dimensional witness, with dual N = e∗Be. Here K = T[−1] and P = Be∗. Both X and T have empty interior, but I(X,T) = RHom_B(Be∗,T) = k, so X ⊕ T does not, and the cone Be∗ of T[−1] → X does not. This is Corollary 3(e).

## 5. What is now known about ARC-Q04

The question has four parts.

1. *Which dg algebras are singular endomorphism algebras of a brick M with Ext^{>0}(M,A) = 0?* Recorded partial answer (claim 25): every proper connective augmented algebra with local H⁰ occurs after tensoring with one odd exterior class, and without that class if the field has a Type II point, which is known in characteristic zero (claim 3). Not changed here.
2. *Which dg algebras are RHom_A(X,X) for a pure-boundary X?* Recorded (claims 12 and 70): if (Δ,T₀) is a Type II point, then for every finite-dimensional algebra R and every V in Dᵇ(mod R) the object V ⊗ T₀ over R ⊗ Δ has infinite grade and RHom(V⊗T₀, V⊗T₀) = RHom_R(V,V). So in characteristic zero the answer is: exactly the derived endomorphism algebras of bounded complexes of modules over finite-dimensional algebras. Here a Type II point is a module T₀ over Δ with RHom_Δ(T₀,Δ) = 0 and RHom_Δ(T₀,T₀) = k; by claim 71 one exists over k as soon as there is a Type II witness with endomorphism ring k. Whether one exists over a finite field is [ARC-Q09](../QUESTIONS.md#arc-q09).
3. *What are all obstructions to pure-boundary realization?* By part 2 there is no obstruction on the dg algebra in characteristic zero. The known obstructions restrict the ambient algebra: graded with degree-zero part of finite global dimension (Euler characteristic 0 in each weight; recorded), symmetric (no pure-boundary object at all), local or commutative (none with bounded dual; new), finite big finitistic dimension on the opposite side (none with perfect dual; new), and in general the top-degree test of Proposition 4 (new).
4. *Is there an intrinsic description of the locus that complements claim 65?* Yes: Theorem 2 and Corollary 3 in general, Theorem 6 for objects with perfect dual.

Still open in ARC-Q04: part 1 without the exterior class in positive characteristic (this is ARC-Q09); an intrinsic description of the class of derived endomorphism algebras in part 2; whether Corollary 5(2) holds without the bound on the dual; the structure of the maximal isotropic thick subcategories.

## 6. Machine check

[Record](../../../results/auslander-reiten-counterexample/empty-interior-serre-form.md); program `experiments/auslander-reiten-counterexample/verify_empty_interior_serre_form.py`. Exact arithmetic over ℚ with the QPA engine.

The four module pairs (A,Z) are the circle pair for q = 2 and q = 1 and the two glued pairs for q = 2 from the record of claim 75. In each case Extⁿ_A(Z,A) = 0 for n ≠ 1, so νZ = N′[1] with N′ = D Ext¹_A(Z,A), and Proposition 1(c) reads dim H^{1−n}I(Z,Z) = dim Extⁿ_A(Z,N′). The cohomology of I(Z,Z) is known independently from claims 74 and 75.

| Pair | dim A | dim N′ | predicted HⁿI(Z,Z) | Extⁿ(Z,N′), n = 0…6 |
|---|---:|---:|---|---|
| circle, q = 2 | 8 | 2 | 0 | 0,0,0,0,0,0,0 |
| circle, q = 1 | 8 | 2 | 1 for n = 1, 2 for n ≤ 0 | 1,2,2,2,2,2,2 |
| glued at a point, q = 2 | 21 | 9 | 1 for n = 1, else 0 | 1,0,0,0,0,0,0 |
| glued over ℚ[a]/(a²), q = 2 | 22 | 7 | 1 for n ≤ 1 | 1,1,1,1,1,1,1 |

All computed values agree with the predictions. The three q = 2 rows were predicted before the first run. The q = 1 row was derived from claim 74 after an exploratory run had shown the values. The first row is Theorem 2 for a pure-boundary pair: RHom(Z,νZ) = 0 in the computed range. The third row shows the top-degree test: Ext¹(Z,A) ⊗_A Z has dimension 1, so the figure-eight pair is not pure-boundary, in agreement with claim 75.

## 7. Open points

1. Over a finite field, is there an algebra with an isotropic object X with RHom(X,X) = k? This is ARC-Q09. Corollary 5 excludes local, commutative and symmetric algebras, and Corollary 7 says that with perfect dual the algebra must have an object of infinite grade.
2. Does Corollary 5(2) hold for objects with unbounded dual over a local algebra?
3. Describe the maximal isotropic thick subcategories. 𝒦 is isotropic but, by the example in Section 4, it need not be contained in every maximal one: an isotropic subcategory that contains X does not contain T.
