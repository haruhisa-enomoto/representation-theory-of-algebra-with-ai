# The third step as a fibration, and the general parts of the ARC mechanism

Date: 2026-12-06T00:43:21+09:00
Agent: Claude (Fable 5.2)
Status: exposition of existing `proved/agent` results. It makes no new claim and changes no claim status. The dictionary of §1 and the example of §3.4 are explanations, not theorems.

This note continues the [guide from scratch](2026-12-05-231808-why-arc-counterexamples-exist-a-guide-from-scratch.md). It answers two questions about it. Why does the third step need Hochschild cohomology, an embedding into End_k(T), a deformation and a matrix algebra? And which parts of the three steps are general theorems?

Notation as in the guide: T is an algebra, X a T-module with Ext*_T(X,X)=k⊕k·c, c in degree 3, and L is the algebra of the third step.

## 1. The picture: an algebra is a space, a module is a local system

The Sullivan model of the path space of S³ is (Λ(y)⊗ℚ[u], du=y). This model uses only one piece of data: a class y∈H³ of the base. For every space B with a class y∈H³(B) there is a fibration E→B which kills y. Its fibre has rational cohomology ℚ[u] with u in degree 2, and E has the model (A(B)⊗ℚ[u], du=y). The path space is the case B=S³.

So the fibration is built over the base, from a class of the base. In our situation the base is the algebra T, not the module X.

| Topology | Algebra |
|---|---|
| space B | algebra T |
| local system on B | T-module |
| cohomology of B with coefficients in Hom(U,V) | Ext*_T(U,V) |
| cohomology ring H*(B), which acts on all of these | Hochschild cohomology HH*(T) |
| class y∈H³(B) | class η∈HH³(T) |
| fibration E→B killing y | algebra map L→T |
| pull back a local system to E | view a T-module as an L-module |
| Serre spectral sequence with d(u)=y | Ext*_T(U,V)[u] ⇒ Ext*_L(U,V) with d(u)=η |

In the self-orthogonal thread this table is literal: there T is built from a triangulated 3-manifold, the modules are local systems, and η is the orientation class ([claim 138](../../self-orthogonal-pathologies/CLAIMS.md)).

The pair (T,X) of the second step behaves like S³ with the trivial local system, as far as X can see. The third step needs the class c to come from a class of T. This is what Hochschild cohomology provides.

## 2. Hochschild cohomology in five lines

- A T-bimodule N gives a functor N⊗_T− from T-modules to T-modules. The bimodule T gives the identity functor.
- HH⁰(T)=Hom(T,T) in bimodules. This is the centre of T. A central element z acts on every module Y by a map z_Y:Y→Y, and these maps commute with all module maps.
- HHⁿ(T)=Extⁿ(T,T) in bimodules. It is the centre in degree n. A class η gives η_Y∈Extⁿ_T(Y,Y) for every module Y, and these classes commute with all maps: η_Z∘f=f∘η_Y.
- HH¹(T) is derivations modulo inner derivations.
- HH²(T,N)=Ext²(T,N) classifies algebras T′ with a square-zero ideal N and T′/N=T.

A variable u with d(u)=c can only be added to the whole module category if c is defined on every module and commutes with every map. That is exactly a Hochschild class. An arbitrary element of Ext³(X,X) is not of this form.

In our case c is of this form because the tangent class of the first step is δ_V for a derivation δ. A derivation is an element of HH¹.

## 3. The fibration as a dg algebra

Accept dg algebras for this section. Then the third step is short.

### 3.1 The product fibration

Let ε have degree −1 and ε²=0. Put T₀=T⊗k[ε]/(ε²)=T⊕Tε. The algebra k[ε]/(ε²) has Ext*(k,k)=k[u] with u in degree 2. (With ε in degree 0 this is the usual k[u] with u in degree 1. Lowering ε by one raises u by one.) So for T-modules U,V, on which ε acts by zero,

```text
Ext*_{T₀}(U,V) = Ext*_T(U,V) ⊗ k[u].
```

This is the product of the base with the fibre.

### 3.2 The twist

T₀ is a square-zero extension of T by the bimodule Tε=T[1]. By §2 the square-zero extensions of T by T[1] are classified by

```text
HH²(T, T[1]) = HH³(T, T).
```

So every η∈HH³(T) gives a dg algebra T_η with cohomology T in degree 0 and T in degree −1. It is T₀ for η=0. This is the fibration classified by η.

### 3.3 The rule

For T-modules U,V there is a spectral sequence

```text
Ext*_T(U,V) ⊗ k[u]  ⇒  Ext*_{T_η}(U,V),        d(u) = η.
```

For U=V=X this is the Sullivan model k[u]⊗Λ(c) with d(u)=c, and Ext*_{T_η}(X,X)=k in characteristic zero.

### 3.4 The same rule one degree lower, for ordinary algebras

Take ε in degree 0. Then T_η is an ordinary algebra T′ with a square-zero ideal isomorphic to T, the class η lies in HH²(T), and u has degree 1.

Example: T=k[x]/(x²) and T′=k[x]/(x⁴). The kernel of T′→T is spanned by x²,x³ and is isomorphic to T. Here Ext*_T(k,k)=k[s] with s in degree 1, and η acts on k by s². The rule d(u)=s² gives

```text
k[s] ⊗ k[u],  d(u) = s²     ⇒     Λ(s) ⊗ k[u²],
```

which is the known answer Ext*_{T′}(k,k)=Λ(s)⊗k[w] with w in degree 2. The class u² survives because u has odd degree. In our case u has even degree, d(uʳ)=r·c·uʳ⁻¹, and nothing survives.

So "square-zero extension classified by a Hochschild class" is the algebraic form of "fibration classified by a cohomology class". The third step is the case where the new copy of T sits in degree −1.

## 4. Why the ordinary algebra L has its shape

ARC is about ordinary algebras, and T_η has a part in degree −1. The device that turns one into the other is an idempotent.

Let L be an ordinary algebra with an idempotent q such that qLq=k. Put e=1−q. Modules killed by q are modules over L/LqL. But inside D(L) they do not see L/LqL. They see the derived quotient, a dg algebra Γ with

```text
H⁰(Γ) = L/LqL,        H⁻¹(Γ) = kernel of the multiplication  Lq ⊗ qL → L.
```

Usually one wants this kernel to be zero. We want Γ=T_η, so we want L/LqL=T and the kernel equal to T. Now every part of L is forced.

1. **The corners at q.** Put F=eLq, a left T-module, and G=qLe, a right T-module. The kernel lives in F⊗G and must be the bimodule T. The cheapest choice is G=DF, since then F⊗DF=End_k(F), and T maps to End_k(F) by its action on F. This map is injective when F is faithful. Take F=T. This is the embedding into End_k(T).
2. **The ideal J.** The image of the multiplication is J=End_k(T)/T. It must sit inside eLe as an ideal, with quotient T. So eLe is an algebra T′ with a square-zero ideal J and T′/J=T.
3. **The deformation.** The only choice left is which extension T′ of T by J to take. These are classified by HH²(T,J). The sequence 0→T→End_k(T)→J→0 gives an isomorphism HH²(T,J)≅HH³(T,T). Under it, the extension T′ goes to the twist η of Γ. For η=0 one takes T′=T⊕J.
4. **The reverse product.** DT·T is set to zero. A nonzero pairing, such as evaluation, would make L a matrix algebra and the kernel zero.

The result is

```text
L = [ T′   T ]
    [ DT   k ].
```

So the new vertex is there to create a part in degree −1. End_k(T) is the cheapest bimodule that passes through one vertex and contains T. The deformation T′ is the only place where η can enter. For T=k everything collapses to the quiver with two vertices, one arrow in each direction and both compositions zero.

A smaller faithful module F can replace T if η_F=0 in Ext³_T(F,F), because then η still lifts to HH²(T,End_k(F)/T). The 192-dimensional example uses such an F, under extra conditions ([companion note, §7](2026-12-05-225127-why-the-192-dimensional-arc-example-exists.md)).

## 5. Which language is best

Hochschild cohomology and dg algebras are the right language. With them the third step is: "take the square-zero extension of T by T[1] with class η, and realize it as the derived quotient of an ordinary algebra by one idempotent".

A∞ algebras add nothing essential. They appear only if one writes T_η on its cohomology T⊕Tε with zero differential. Then the twist becomes a ternary product m₃(a,b,c)=η(a,b,c)ε. This is the same information as the class of the extension.

Neither is needed for the proof. The thread has a proof using only the ordinary bar resolution and a finite filtration ([one-flag note, "A proof directly in the ordinary bar resolution"](../../self-orthogonal-pathologies/notes/2026-12-05-130439-the-orientation-class-and-ordinary-extensions-of-three-manifold-local-systems.md)).

## 6. What is general

Each row is a statement that does not mention the specific example. All are `proved/agent` unless marked as literature.

| Tool | Input | Output | Field | Where |
|---|---|---|---|---|
| ARC inside D_sg | Λ and M with Ext^{>0}(M,Λ)=0 | Extⁿ(M,Y)=Hom_sg(M,Y[n]) for n≥1; a module X with RHom(X,X)=k, bounded Ext to Λ and X^∨⊗ᴸX=0 gives a counterexample | any | claim 103, first part |
| Finite-support triangle | a module X with bounded Ext to Λ | X^∨⊗ᴸX → RHom(X,X) → RHom_sg(X,X) | any | literature (Tate–Vogel); used in claim 52 |
| External products | modules over two algebras | singular Hom of U₁⊗U₂ as a homotopy pullback | any | claim 52 |
| Drift (step 1) | B of finite global dimension, an automorphism σ, a module V whose σ-orbit is pairwise Ext-orthogonal | over B twisted by σ with a square-zero loop: ordinary and singular self-extensions of V both equal Ext*_B(V,V), in all degrees. Necessary: the Euler form of V with itself is zero | any | claim 103, second part |
| Join (step 2) | any two pairs (R₁,V₁), (R₂,V₂) | REnd(X) is formal with cohomology k⊕(Ē₁⊗Ē₂)[−1]; agreement of ordinary and singular self-extensions passes to X | any | claim 100 |
| Hochschild class on a join | a join of two classes of degree 1, one of them δ_V for a derivation δ | the class in degree 3 is η_X for some η∈HH³(T) | stated in characteristic 0 | claim 99, last sentence |
| Removing an odd Hochschild class (step 3) | T, η∈HHᵈ(T) with d odd and d≥3, modules whose only positive self-extension is η in degree d, no Ext between different ones | one ordinary algebra over which these modules have no positive Ext at all. For d=3: one new vertex, dimension (dim T+1)² | characteristic 0 | self-orthogonal claim 138 (general part) |
| The same, with D_sg | T, η∈HH³(T), X as in step 2 | singular self-extensions and bounded Ext to the algebra are also preserved | characteristic 0 | claim 99 |
| Symmetric transfer | any (Λ,N) with RHom(N,N)=k, bounded Ext to Λ, N^∨⊗ᴸN=0 | a self-orthogonal nonprojective module over the symmetric algebra Λ⋉DΛ | any | claim 102 |
| Non-admissibility | any ARC counterexample M | thick(M) has no right adjoint inclusion in D_sg | any | claim 103 |
| Deformation test | a graded pair with self-Ext k[u]⊗Λ(c), u in degree 2, c in degree 3, and some bounds | a filtered deformation gives a counterexample exactly when Ext² vanishes | characteristic 0 | claim 101, last sentence |

Put together, the three steps give one general theorem (claim 99): in characteristic zero, a module V over R with self-extensions k in degrees 0 and 1 in both Dᵇ and D_sg, with tangent class δ_V for a derivation δ, and with bounded Ext to R, produces an ARC counterexample.

Uses outside this thread:

- Step 3 was first used in the self-orthogonal thread, for local systems on 3-manifolds and for sl₂-modules ([one-flag note](../../self-orthogonal-pathologies/notes/2026-12-05-130439-the-orientation-class-and-ordinary-extensions-of-three-manifold-local-systems.md)), and before that in a [crossed-extension calculation](../../enomoto-questions/notes/2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md).
- Algebras twisted by an automorphism with a square-zero loop also appear in the Gorenstein-symmetry thread (its claims 51, 158, 164, 165), for a different purpose. I did not compare the statements.

## 7. What is specific to our example

- The choice of input for step 1: the Kronecker algebra, the scaling automorphism, q=2, and the Euler derivation.
- In the 192-dimensional algebra: a different first coordinate (a graded cover of a quantum exterior algebra), the small module F at the two fixed points, deletion of vertices that the resolution never visits, folding by C₂×C₂, and the argument that the second syzygy is enough.
- All numbers: 8, 112, 12,769, 192.

Not covered by any of the general tools: a class of degree 1 (step 3 needs odd degree at least 3), positive characteristic, and finite fields.

## Canonical implications

No claim status changes.
