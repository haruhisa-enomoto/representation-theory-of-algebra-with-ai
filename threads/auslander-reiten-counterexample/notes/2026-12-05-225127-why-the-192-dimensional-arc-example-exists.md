# Why the 192-dimensional Auslander–Reiten counterexample exists

Date: 2026-12-05T22:51:27+09:00
Agent: Claude (Fable 5.2)
Status: expository account of existing `proved/agent` results ([claims 94 and 99–105](../CLAIMS.md)). The remarks in §9 are new and are marked individually as proved or heuristic. The tables are `verified-computationally` over ℚ in degrees one through six ([building-block tables](../../../results/auslander-reiten-counterexample/arc-192-building-blocks.md)). Nothing here is independently audited or owner-checked.

Reader: a representation theorist who knows quivers with relations, projective resolutions, Ext, and stable categories of self-injective algebras. No earlier counterexample is assumed. The first refutation of the conjecture (OpenAI, September 2026) used symmetric algebras and a different cancellation; nothing below depends on it.

A longer step-by-step guide to the same three steps is the [graduate guide](2026-12-05-224434-graduate-guide-to-the-arc-counterexample-mechanism.md). This note is shorter. It adds the comparison with the classical examples (§2), the reading through Atiyah classes and non-stratifying idempotents (§§3, 5, 9), and a separate exact check of each step.

Conventions: k is a field, algebras are finite-dimensional, modules are finite-dimensional left modules, D=Hom_k(−,k), and D_sg(Λ)=Dᵇ(mod Λ)/perf(Λ) is the singularity category. Hom_sg means Hom in D_sg(Λ).

## 0. The answer in short

The Auslander–Reiten conjecture (ARC) says: if Extⁱ_Λ(M, M⊕Λ)=0 for all i>0, then M is projective.

The 192-dimensional algebra Λ over ℚ has an 8-dimensional module N with End(N)=ℚ and Extⁱ(N,N)=0 for all i>0, and N keeps exactly these self-maps in the singularity category. So N has the self-maps of a one-dimensional vector space, both in Dᵇ(mod Λ) and in D_sg(Λ). But its minimal projective resolution is infinite, and the nth term has (n+1)²+1 indecomposable summands (2, 5, 10, 17, 26, 37, …). Since Extⁱ(N,Λ)=0 for i>2, the second syzygy M=Ω²N (dimension 120) satisfies the hypothesis of ARC and is not projective.

Three mechanisms make this possible.

1. **Drift.** The syzygy functor moves a point module along an infinite orbit λ, 2λ, 4λ, … on a projective line. Different points are Ext-orthogonal. So the resolution never meets the module again, and almost all self-extensions vanish. This part is classical (Schulz).
2. **Pinning.** Drift leaves one self-extension: the tangent direction of λ. Gluing two drifting points removes both tangent classes and leaves a single class in degree 3. This is the algebraic version of S¹ * S¹ = S³.
3. **Spending a Hochschild class.** The degree-3 class is the value on the module of a class in HH³ of the algebra. Such a class can be built into the multiplication of an algebra with one more vertex. Over the new algebra the class is killed, together with everything else, in characteristic zero.

The explicit algebra shows step 3 as one relation. Of its 80 relations, 79 are quadratic. If the quartic term of the remaining one is deleted, Extⁿ(N,N) has dimensions 0,1,1,1,1,1 for n=1,…,6. With the term, they are 0,0,0,0,0,0.

## 1. What a counterexample must look like

Two standard facts turn ARC into a question about the singularity category.

**Fact 1 (dimension shift).** If Extⁱ(M,Λ)=0 for all i>0, then for every module Y and every n≥1

```text
Extⁿ_Λ(M,Y)  ≅  stable Hom(ΩⁿM, Y)  ≅  Hom_sg(M, Y[n]).
```

A nonprojective such M has infinite projective dimension, so it is nonzero in D_sg(Λ). More generally, if Extⁱ(N,Λ)=0 for i>d, then M=ΩᵈN satisfies Extⁱ(M,Λ)=0 for i>0, and Extⁿ(M,M)≅Hom_sg(N,N[n]) for n≥1. Hence:

> ARC fails for Λ exactly when some module N is nonzero in D_sg(Λ), has Extⁱ(N,Λ)=0 for large i, and has Hom_sg(N,N[n])=0 for all n>0.

In Dᵇ(mod Λ) such objects are everywhere (projectives, exceptional modules, tilting modules). ARC says the singularity category has none.

**Fact 2 (Tate–Vogel triangle).** Let N^∨=RHom_Λ(N,Λ). For every module N there is an exact triangle

```text
N^∨ ⊗ᴸ_Λ N  →  RHom_Λ(N,N)  →  RHom_sg(N,N)  →
```

If P→N is a projective resolution, the middle term is all chain maps P→P[n] up to homotopy, and the left term is those with finite support. For Gorenstein algebras this is the long exact sequence relating Tor, Ext and Tate cohomology (Buchweitz). In general it is Vogel's model of the singularity category ([Chen–Wang, §§3–4](https://arxiv.org/abs/2312.12138v1); [Avramov–Veliche, §1](https://arxiv.org/abs/math/0508021v3)). The thread uses it in the [finite-support comparison](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md) and the [general syzygy criterion](2026-12-05-220522-conceptual-guide-and-general-syzygy-criterion-for-the-192-arc-example.md).

If N has finite projective dimension the first map is an isomorphism. The counterexample is at the other extreme:

```text
RHom_Λ(N,N) = k,      N^∨ ⊗ᴸ_Λ N = 0,      hence RHom_sg(N,N) = k.
```

Call such a module **doubly exceptional**: exceptional in the derived category and in the singularity category, with the same endomorphisms. A doubly exceptional module with Extⁱ(N,Λ)=0 for i>d gives the ARC counterexample ΩᵈN. So the question is how a module can be homologically a point while its projective resolution is infinite.

It is easy to get half of this. For a one-point extension [[R,V],[0,k]], the simple at the new vertex has no self-extensions, and it has infinite projective dimension when V does. But its singular self-extensions are those of V. The difficulty is to control both sides at once.

## 2. Why the conjecture looked safe

An infinite resolution was expected to map back to the module for one of two reasons.

**Recurrence.** If the resolution repeats, the repetition is a self-extension. For M as in Fact 1 with ΩᵖM≅M, the isomorphism gives a nonzero class in degree p. More generally, when Ext*(M,M) is finitely generated over a Noetherian ring of central operators (group algebras, complete intersections, algebras with the condition (Fg)), vanishing of self-extensions in high degrees forces finite projective dimension.

**Moduli.** A resolution can avoid repeating only if some parameter changes at every step. A continuous parameter is a modulus of the module, and a modulus gives a nonzero class in Ext¹(M,M).

The classical example for the second case is Schulz's module. Let R_q=k⟨x,y⟩/(x²,y²,yx−q·xy), a 4-dimensional local Frobenius algebra, and M(λ)=R_q/R_q(y−λx), of dimension 2. Then ΩM(λ)≅M(−qλ). Since R_q is self-injective, Extⁿ(M(λ),M(λ)) is the stable Hom from M((−q)ⁿλ) to M(λ). A short calculation gives its dimension: it is the number of the two equations (−q)ⁿ=1 and (−q)ⁿ=−q that hold. Computed dimensions of Extⁿ(M,M) for n=1,…,6:

| q | Extⁿ(M,M) | reason |
|---|---|---|
| −1 | 2,2,2,2,2,2 | the slope is fixed |
| 1 | 1,1,1,1,1,1 | the slope returns after two steps |
| 2 | 1,0,0,0,0,0 | the slope never returns |

So for q of infinite multiplicative order, M(λ) has an infinite resolution of bounded size and only one self-extension, in degree 1. In the stable category its graded endomorphism ring is k⊕k[−1] in all degrees, positive and negative. This has been known for about thirty years. It is one class away from a counterexample to Tachikawa's second conjecture, and that class is the modulus λ. The December construction is a way to remove it.

## 3. First ingredient: drift

The second coordinate of the example uses a variant of Schulz's algebra that is easier to see.

Let B be the Kronecker algebra, with arrows x,y from vertex 0 to vertex 1. Let σ be the automorphism x↦qx, y↦y. Put

```text
K_q = B[a;σ]/(a²):   adjoin a at both vertices with  a² = 0,  ax = q·xa,  ay = ya.
```

K_q has dimension 8. As a B-bimodule K_q=B⊕Ba, a skew version of B⊗k[a]/(a²). Let V(λ) be the Kronecker module k→k with x=1, y=λ, made a K_q-module with a=0. These are the points of ℙ¹ with λ≠0,∞.

The resolution of V(λ) over K_q is a staircase. The variable a contributes the dual-number resolution, and each step twists by σ. Step j is the two-term Kronecker resolution of the point qʲλ (or q⁻ʲλ, depending on the side convention). Therefore

```text
Extⁿ_{K_q}(V(λ),V(μ))  =  ⊕_{j≥0}  Ext^{n−j}_B(V(qʲλ), V(μ)).
```

Two points of ℙ¹ have Hom and Ext¹ equal to k if they coincide and zero otherwise. So if q has infinite order, only j=0 contributes to self-extensions:

```text
Ext*_{K_q}(V(λ),V(λ))  =  k ⊕ k[−1].
```

K_q is a Frobenius extension of the hereditary algebra B, so it is Gorenstein of dimension one, and Extⁱ(V(λ),K_q)=0 for i>1. A complete resolution is the same staircase continued to all j∈ℤ, and it gives the same answer. So ordinary and singular self-extensions agree in every degree:

```text
RHom_sg(V(λ),V(λ))  =  RHom(V(λ),V(λ))  =  k ⊕ k[−1]     (the cohomology of a circle).
```

Computed dimensions of Extⁿ(V(1),V(1)), n=1,…,6: for q=2 they are 1,0,0,0,0,0; for q=1 they are 2,2,2,2,2,2; for q=−1 they are 1,1,1,1,1,1.

The surviving class τ∈Ext¹(V(λ),V(λ)) moves λ. It has a second description that matters later. Let δ be the Euler derivation of K_q, defined by δ(x)=0, δ(y)=y, δ(a)=0. Its flow scales y, and σ is a finite step of this flow up to an inner automorphism. Both act on ℙ¹ through the same torus. Every derivation δ of an algebra R gives a class δ_V∈Ext¹_R(V,V) for every module V (the Atiyah class of δ). Here τ=δ_V. So the leftover class is the image of a class of HH¹(K_q). It belongs to the algebra as much as to the module.

General form ([claim 103](../CLAIMS.md)): if B has finite global dimension, σ∈Aut(B), and the σ-orbit of a B-module V is pairwise Ext-orthogonal, then over B[a;σ]/(a²) the module V has infinite projective dimension and its ordinary and singular self-extensions both equal Ext*_B(V,V). The Euler form of B must vanish on [V], so V cannot be exceptional over B. A point on a curve, with k⊕k[−1], is the smallest possible input.

## 4. Second ingredient: two points pin each other

Let V₁,V₂ be modules over algebras R₁,R₂. Let Aᵢ be the one-point extension of Rᵢ whose new vertex pᵢ has projective cover with radical Vᵢ. In A₁⊗A₂ the vertex (p₁,p₂) is a source. Remove it and call the remaining algebra T. Let

```text
X = radical of the projective of A₁⊗A₂ at (p₁,p₂),   a T-module.
```

T has three blocks, R₁, R₂ and R₁⊗R₂. The module X is V₁ on the first, V₂ on the second, and V₁⊗V₂ on the third. The two structure maps V₁⊗V₂→V₁⊗V₂, one induced from each side, are the identity.

**Join formula ([claim 100](../CLAIMS.md)).** Write Eᵢ=Ext*(Vᵢ,Vᵢ) and Ēᵢ=Eᵢ/k. Then

```text
Ext*_T(X,X)  =  k ⊕ (Ē₁ ⊗ Ē₂)[−1],
```

and the derived endomorphism algebra is formal. If ordinary and singular self-extensions agree for V₁ and V₂, they agree for X. The reason is a Mayer–Vietoris sequence. A self-map of X is a self-map of V₁ and a self-map of V₂ which agree on V₁⊗V₂:

```text
… → Extⁿ_T(X,X) → E₁ⁿ ⊕ E₂ⁿ → (E₁⊗E₂)ⁿ → Extⁿ⁺¹_T(X,X) → …,      (f,g) ↦ f⊗1 − 1⊗g.
```

Take two drifting points, Eᵢ=k⊕kτᵢ. In degree 1 the map sends (aτ₁,bτ₂) to aτ₁⊗1−b·1⊗τ₂, which is injective. So Ext¹(X,X)=0. In words: a deformation of X must move V₁⊗V₂ in the first direction only (to stay induced from V₁) and in the second direction only (to stay induced from V₂). So nothing moves. The two points pin each other. The only cokernel is τ₁⊗τ₂ in degree 2, which becomes a class c in degree 3:

```text
Ext*_T(X,X)  =  Hom*_sg(X,X)  =  k ⊕ k·c,     |c| = 3.
```

This is the Mayer–Vietoris sequence of the join of two circles, which is the 3-sphere.

Check with R₁=R₂=K_q and V₁=V₂=V(1): T has dimension 112 and eight vertices, X has dimension 8 and End(X)=k. Computed dimensions for n=1,…,6:

| (q₁,q₂) | Extⁿ(X,X) | Extⁿ(X,T) summed over the indecomposable projectives |
|---|---|---|
| (2,2) | 0,0,1,0,0,0 | 0,0,8,0,0,0 |
| (2,1) | 0,0,2,2,2,2 | 0,0,10,4,4,4 |
| (1,1) | 0,0,4,8,12,16 | 0,0,12,8,8,8 |

With drift in both coordinates, X is an 8-dimensional brick of infinite projective dimension with exactly one self-extension, in degree 3, in both the derived and the singularity category. The obstruction has moved from degree 1 to degree 3 but is still there. The join cannot remove it: reduced self-extensions multiply.

## 5. Third ingredient: a Hochschild class can be spent

**The class c is a characteristic class.** For any algebra T and module X there is a map HH*(T,T)→Ext*_T(X,X), η↦η_X. Support-variety theory uses this map to detect infinite projective dimension. Here it is used in the opposite way. Because τ₁ is the Atiyah class of the derivation δ, the class τ₁⊗τ₂, and then c, is η_X for an explicit η∈HH³(T,T) ([claim 99](../CLAIMS.md)).

**A class of HH³ is a possible ternary product.** A class η∈HH³(T,T) defines an A∞-algebra on T⊕Tε, where ε has degree −1 and ε²=0: the product is the usual one and m₃(a,b,c)=η(a,b,c)ε. Call it T_η. This is the standard meaning of HH³.

**T_η sits inside an ordinary algebra with one more vertex.** Let I=End_k(T), which contains T as left multiplications, and J=I/T. Inside I the cocycle η becomes a coboundary, η=δβ with β(a,b)(z)=−η(a,b,z). Reducing β modulo T gives a 2-cocycle with values in J, hence a square-zero extension T′ of T by J. Put

```text
L = [ T′   T  ]        T ⊗ DT = End_k(T) → J ⊂ T′,      DT ⊗ T → k  is zero.
    [ DT   k  ]
```

L is an ordinary algebra of dimension (dim T+1)², with one new vertex q, and L/LqL=T. The ideal LqL is not stratifying: the multiplication Lq⊗qL→LqL has kernel T. So the derived quotient of L by q is not T. It has cohomology T in degree 0 and Tε in degree −1, and it is the A∞-algebra T_η. Its derived category embeds fully faithfully in D(L). Therefore, for T-modules viewed as L-modules, Ext over L is Ext over T_η.

**Ext over T_η.** The element ε contributes a polynomial variable u of degree 2, as for the simple module of a 2-cycle with radical square zero. Without the twist (η=0) one gets Ext*_T(X,X)⊗k[u]. The twist adds the differential d(u)=η_X. For our X:

```text
Ext*_T(X,X) ⊗ k[u]  =  k[u] ⊕ c·k[u],        d(u) = c,       d(uʳ) = r·c·uʳ⁻¹.
```

In characteristic zero each map uʳ↦r·c·uʳ⁻¹ is an isomorphism for r≥1. Only the identity survives:

```text
Ext*_L(X,X) = k.
```

In topological terms this is the path fibration over S³, whose fibre has rational cohomology k[u] and whose total space is contractible.

**The other two conditions survive.** The same filtration shows that X^∨⊗ᴸX stays zero, so the singular self-maps of X over L are also k. And RHom_L(X,L) is built from RHom_T(X,T)[1] and RHom_T(X,T), so it is bounded. Hence X is doubly exceptional over L with bounded Ext to L, and a high syzygy is an ARC counterexample ([claim 99](../CLAIMS.md), proof in [removing a cubic](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md)).

## 6. The statement obtained

> **Theorem (claims 99, 100, 103; proved/agent).** Let k have characteristic zero. Let V be a module over a finite-dimensional algebra R such that
> 1. Ext*_R(V,V)=k⊕kτ with |τ|=1, and the comparison to singular self-maps is an isomorphism in every degree;
> 2. τ is the Atiyah class δ_V of a derivation δ of R;
> 3. Extⁱ_R(V,R)=0 for large i.
>
> Then some finite-dimensional k-algebra has an ARC counterexample. The pair R=K_q, V=V(λ) with q of infinite multiplicative order satisfies 1–3.

For R=K₂ this gives the unoptimized example: T of dimension 112, L of dimension 113²=12,769 with nine simple modules, and a syzygy of the 8-dimensional module X as witness. Its proof uses no computer calculation.

In one sentence: a circle in a singularity category whose fundamental class is an Atiyah class produces an ARC counterexample.

## 7. The 192-dimensional algebra

The six-vertex algebra is the same construction after compression. Its first coordinate is the ℤ/2-graded cover K₁ of Schulz's algebra with q=2 (dimension 8, Frobenius) with a point U. Its second coordinate is the skew Kronecker algebra K₂ with a point V. The compressions are as follows.

- **A small representation instead of End_k(T).** The construction needs a faithful representation of T in which η becomes a coboundary. The Euler derivation comes from the torus action y↦sy on ℙ¹, whose fixed points are 0 and ∞. On the two point modules at 0 and ∞ the derivation is inner (§9.1). At the tip, these two modules give a 16-dimensional ring in place of the endomorphism ring of the regular representation.
- **Deleting vertices the resolution never visits.** The module N and all terms of its resolution live on nonzero finite slopes. These are orthogonal to the points 0 and ∞. So the auxiliary projectives never occur in the minimal resolution of N, and their vertices can be deleted without changing any Ext group of N.
- **Sharing and folding.** Four mutually orthogonal copies of the module (two choices of sign in each coordinate) share one main block. A free action of C₂×C₂ permutes them. The orbit algebra has dimension 768/4=192 and 24/4=6 simple modules.
- **Stopping at the second syzygy.** See below.

**The presentation** ([certificate](../../../results/auslander-reiten-counterexample/arc-192-presentation.md)). Six vertices, 28 arrows, 80 relations, Loewy length 6, indecomposable projectives of dimensions 48,16,24,24,40,40. Vertices 4,5 carry K₂ and the point V (the "tip"). Vertices 2,3 carry the K₁ side with U. Vertices 0,1 carry the product block with U⊗V. The module N has dimension vector (2,2,1,1,1,1) and all its arrow matrices have entries 0,1,−1.

**One relation is the switch.** 79 relations are quadratic. The last one is

```text
a27·(a6 − a7)  =  a22·a20·a27·a6.
```

The left side says that the arm a27 from the tip enters the product block along the point of slope 1 of the first coordinate (a6 and a7 are the two quantum-plane loops, equal on N). The right side is the same arm after one trip around the 2-cycle a22·a20 at the tip. The arrow a22 lies in the square-zero ideal J of §5. It is what is left of the paths through the deleted auxiliary vertex. The quartic term is the cocycle of §5, and deleting it gives the untwisted algebra.

| Algebra | Extⁿ(N,N), n=1,…,6 | Extⁿ(N,Λ) summed over indecomposable projectives |
|---|---|---|
| with the quartic term | 0,0,0,0,0,0 | 2,10,0,0,0,0 |
| without it (quadratic algebra) | 0,1,1,1,1,1 | 2,10,0,0,0,0 |

Both algebras have dimension 192 and the same Cartan matrix, and N is a module over both. Over the quadratic algebra Ext*(N,N)=k[u]⊗Λ(c) with |u|=2, |c|=3, so no syzygy of N is a counterexample there. The quartic term turns on d(u)=c. More precisely ([claims 101, 104](../CLAIMS.md)): on the space of all filtered algebras with this associated graded algebra there is one regular function f, the module N lifts uniquely, and Ω²N is an ARC counterexample exactly where f≠0. Counterexamples form a dense open set of this family. The graded algebra, which is the one a person would write down first, is not among them.

**Why the second syzygy is enough.** Here Extⁱ(N,Λ)=0 for i>2. Fact 2 leaves one group to check:

```text
Ext¹(Ω²N, Ω²N)  ≅  Ext²(N,Λ) ⊗_Λ N  ≅  D Hom_Λ(N, D Ext²(N,Λ)).
```

Restrict both modules to a Kronecker subalgebra of Λ. Then N is a sum of points of slopes 1 and −1, and D Ext²(N,Λ) is a sum of points of slopes 1/2, −1/2 and −1/4. The factors 1/2 and 1/4 come from the twists ax=2xa and yx=2xy. Different points of ℙ¹ have no maps between them, so the group is zero ([Kronecker supports](2026-12-05-205146-kronecker-support-and-the-projective-resolution-of-the-arc-witness.md)). If the skew generator a is deleted, the slopes collide and one self-extension appears ([120-dimensional cut](2026-12-05-195511-the-single-positive-extension-in-the-120-dimensional-kronecker-cut.md)).

**Why N is not of finite projective dimension.** At vertex 4 every indecomposable projective has dimension 0 or 4, and N has dimension 1. So [N] is not an integer combination of projectives. It has order 4 in the cokernel of the Cartan matrix. Also End_sg(N)=ℚ is nonzero.

**The witness.** M=Ω²N has dimension vector (42,58,5,5,5,5), dim End(M)=57, and stable End(M)=ℚ. The nth projective in its minimal resolution has (n+3)²+1 indecomposable summands. Every simple module has nonzero Ext from M in every positive degree. Only M itself and Λ see nothing.

**Further facts.** Λ is not Iwanaga–Gorenstein. Its trivial extension Λ⋉DΛ is a 384-dimensional symmetric algebra with a self-orthogonal nonprojective module whose stable endomorphism ring is ℚ, a counterexample to Tachikawa's second conjecture ([claim 102](../CLAIMS.md)). The same statements hold over every field of characteristic zero by extension of scalars.

## 8. Why this was not seen earlier

This section is an assessment, not a theorem.

1. **The witness is not a natural module.** It has dimension 120 and a 57-dimensional endomorphism ring. The natural object is the 8-dimensional brick N, which is not a witness, because Ext¹(N,Λ) and Ext²(N,Λ) are nonzero. ARC is a statement about the singularity category, and the right object is "doubly exceptional", a notion without a standard name.
2. **The graded algebra obeys the conjecture.** Monomial, quadratic, Koszul and radical-square-zero algebras are the usual test cases. In this family the homogeneous algebra gives no counterexample from N, and one inhomogeneous term gives one.
3. **Arithmetic.** The drift needs a unit of infinite multiplicative order, and the cancellation d(uʳ)=r·c·uʳ⁻¹ needs characteristic zero. Over a finite field every orbit is periodic. Computer experiments are often run over small finite fields.
4. **The leftover class looked intrinsic.** Schulz-type examples were known to stop one class short, and that class is a genuine modulus. The new point is that it is a characteristic class of the algebra, and such a class is not an invariant of the module alone. Changing the algebra by one vertex removes it.
5. **The useful idempotent is a "bad" one.** Recollements of derived module categories are usually studied for stratifying ideals, where the quotient is an ordinary algebra and Ext does not change. Here the ideal is deliberately not stratifying, and the derived quotient is an A∞-algebra that carries the Hochschild class.
6. **Three conditions at once.** Vanishing of ordinary self-extensions, vanishing of singular self-extensions, and bounded Ext to Λ each have easy examples. The easy constructions lose one of the three.

## 9. Additional remarks

These remarks are new in this note.

### 9.1 The tangent class is an obstruction to a connection (proved)

Let δ be a derivation of R and V an R-module. The class δ_V∈Ext¹_R(V,V) is represented by V⊕V with action r(v,w)=(rv+δ(r)w, rw). It vanishes if and only if there is a k-linear map ∇:V→V with

```text
∇(rv) = r∇(v) + δ(r)v      for all r∈R, v∈V.
```

Indeed w↦(∇w,w) is R-linear exactly under this condition. Equivalently V extends to a module over the Ore extension R[t;δ].

For the Kronecker algebra with δ(x)=0, δ(y)=y, a map ∇ on a point module is a pair of scalars (n₀,n₁) with n₁x=xn₀ and n₁y=yn₀+y. For x=1,y=λ this gives λ=0. For x=0,y=1 it gives n₁=n₀+1. So the Atiyah class vanishes exactly at the two torus-fixed points 0 and ∞. This explains the compressed coefficient in §7: N is made of moving points, where the class is nonzero, and the auxiliary bimodule is made of the two fixed points, where δ is inner. Moving and fixed points are Ext-orthogonal, which is why the auxiliary vertices are invisible to N.

### 9.2 Why the class has to be moved to degree 3 (heuristic)

To kill a class of odd degree d one needs a polynomial generator u of degree d−1 with d(u)=c. In the construction of §5, u comes from an element ε of degree −(d−2). A derived quotient of an ordinary algebra by an idempotent has cohomology only in degrees ≤0, so the construction needs d≥3. For d=1 the corresponding object is the Ore extension R[t;δ] of §9.1, which is infinite-dimensional. This is why a single drifting point cannot be repaired directly, and why the join, which raises the degree from 1 to 3, is the right intermediate step. No impossibility theorem is claimed.

### 9.3 Two ways to cancel, and finite fields (heuristic)

A graded algebra with one generator can be made acyclic by one new generator in two ways:

```text
Λ(c) ⊗ k[u],  d(u) = c      (needs characteristic zero);
k[t] ⊗ Λ(v),  d(v) = t      (any characteristic).
```

The example uses the first. The second is "take the cone of t": if the singular self-extension algebra of an object is k[t], the cone of t has only one extra self-map, in negative degree. For a symmetric algebra this shape is forced: the stable category is (−1)-Calabi–Yau, so a self-orthogonal object with stable endomorphism ring k has stable graded endomorphisms k⊕k[1], as in the second pattern with |t|=2. The thread's finite-field notes show that a polynomial degree-two stable self-extension algebra over a finite field would give a counterexample there, and that its existence is open ([cone of a polynomial self-extension](2026-11-18-095710-the-cone-of-a-polynomial-self-extension.md)). The first pattern cannot work in characteristic p, since d(uᵖ)=0. Drift along a torus orbit cannot work over a finite field either. So the present mechanism says nothing about finite fields.

### 9.4 A short dictionary

| Topology | Example |
|---|---|
| circle S¹ | a drifting point: k⊕k[−1] in Dᵇ and in D_sg |
| generator of H¹(S¹) | Atiyah class of the Euler derivation |
| join S¹ * S¹ = S³ | punctured product of two one-point extensions |
| fundamental class of S³ | c=η_X with η∈HH³(T,T) |
| path fibration over S³, fibre with cohomology k[u] | algebra with one more vertex, d(u)=c |
| contractible total space | Ext*(N,N)=k, with an infinite resolution |

## 10. Scope and status

- All-degree statements are `proved/agent` (claims 94, 99–105). They are not independently audited and not owner-checked.
- The tables are exact rational calculations in degrees 1–6 only.
- The construction needs characteristic zero and uses q=2. ARC over finite fields is open.
- No minimality of 192 is claimed.

## Canonical implications

No claim status changes. This note adds a reader-oriented account, the connection criterion of §9.1, and the building-block tables.
