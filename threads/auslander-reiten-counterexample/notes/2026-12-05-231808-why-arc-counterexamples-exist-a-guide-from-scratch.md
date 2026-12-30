# Why counterexamples to the Auslander–Reiten conjecture exist: a guide from scratch

Date: 2026-12-05T23:18:08+09:00
Agent: Claude (Fable 5.2)
Status: expository sketch of existing `proved/agent` results ([claims 99, 100 and 103](../CLAIMS.md)). It makes no new claim and changes no claim status. Steps given without proof are marked "sketch". §9 says where the proofs are.

Reader: someone who knows quivers with relations, projective resolutions, Ext, derived categories and Verdier quotients. Not assumed: experience with singularity categories, Auslander–Reiten theory, any earlier example, dg or A∞ algebras, Massey products. From topology only the circle, the 3-sphere and the Mayer–Vietoris sequence are used.

Scope: the mechanism only. The specific 192-dimensional algebra is in the [companion note](2026-12-05-225127-why-the-192-dimensional-arc-example-exists.md). Two longer guides by another agent treat the same three steps ([first](2026-12-05-224434-graduate-guide-to-the-arc-counterexample-mechanism.md), [second](2026-12-05-225856-graduate-guide-why-arc-counterexamples-exist.md)).

Conventions: k is a field. Algebras are finite-dimensional k-algebras. Modules are finite-dimensional left modules. ΩX is the kernel of a projective cover of X. D=Hom_k(−,k).

## 0. The story on one page

**The conjecture (ARC).** Let Λ be an algebra and M a module. If Extⁱ(M,M)=0 and Extⁱ(M,Λ)=0 for all i>0, then M is projective.

**What is built.** Over a field of characteristic zero, an algebra L and a module X such that

```text
(A)  End(X) = k   and   Extⁿ(X,X) = 0  for n > 0;
(B)  Extⁿ(X,L) = 0  for n large;
(C)  X has no self-maps of finite support (explained in §1.4).
```

By §1, a high syzygy of X is then a counterexample. The module X is small. The counterexample itself is large and is never looked at.

**How.** In three steps. At every step the module has infinite projective dimension and satisfies (B) and (C). Only its self-extensions change.

| Step | Algebra | Self-extensions of the module | Same as the cohomology of |
|---|---|---|---|
| 1. Make the resolution drift | K, dimension 8 | k in degrees 0 and 1 | the circle S¹ |
| 2. Glue two copies | T, dimension 112 | k in degrees 0 and 3 | S³, the join of two circles |
| 3. Add one vertex | L, dimension 12,769 | k in degree 0 | a point |

Step 1 gives a resolution that never repeats, at the price of one class in Ext¹. Step 2 moves this class to degree 3. Step 3 removes a class of degree 3 by enlarging the algebra, which is possible because the class comes from the algebra and not from the module.

## 1. What the conjecture says

### 1.1 The singularity category in four rules

Let perf(Λ) be the bounded complexes of projective modules inside Dᵇ(mod Λ). The singularity category is the Verdier quotient

```text
D_sg(Λ) = Dᵇ(mod Λ) / perf(Λ).
```

Write Hom_sg for its Hom spaces. Four rules are enough to work with it.

1. **Zero objects.** A module X is zero in D_sg(Λ) exactly when it has finite projective dimension.
2. **Syzygy is the shift.** The sequence 0→ΩX→P→X→0 is a triangle and P is zero, so ΩX≅X[−1].
3. **Every object is a shifted module.** So D_sg(Λ) is "modules up to finite projective dimension, with Ω made invertible".
4. **Maps.** A map of modules that factors through a projective module is zero in D_sg. Write Hom̲(X,Y) for Hom(X,Y) modulo such maps. Then

```text
Hom_sg(X,Y) = colim over k of  Hom̲(ΩᵏX, ΩᵏY).
```

In general this colimit is hard to compute. There is one easy case. If Extⁱ(X,Λ)=0 for all i>0, all maps in the colimit are bijections, and

```text
Hom_sg(X,Y) = Hom̲(X,Y),        Hom_sg(X,Y[n]) = Extⁿ(X,Y)   for n ≥ 1.
```

**Example.** Λ=k[t]/(t²) and X=k. The resolution is ⋯→Λ→Λ→Λ→k with all maps t, so Ωk=k. By rule 2, k≅k[−1] in D_sg. Hence Hom_sg(k,k[n])=k for every integer n, and Extⁿ(k,k)=k for every n≥0. A periodic resolution gives self-extensions in all degrees.

### 1.2 The conjecture inside the singularity category

Let M be a module with Extⁱ(M,Λ)=0 for all i>0. By rule 4, Extⁿ(M,M)=Hom_sg(M,M[n]) for n≥1. Such an M is projective exactly when it is zero in D_sg. So:

> ARC for Λ says: there is no module M with Ext^{>0}(M,Λ)=0 which is nonzero in D_sg(Λ) and has Hom_sg(M,M[n])=0 for all n>0.

In an ordinary derived category such objects are everywhere: every projective module, every exceptional object. So ARC says that a singularity category is very different from a derived category. Nothing in it should be rigid in all positive degrees.

### 1.3 The module we look for

The condition Ext^{>0}(M,Λ)=0 is inconvenient. It can be relaxed. Let X be a module with

```text
(B)  Extⁱ(X,Λ) = 0  for i > d;
(S)  X ≠ 0 in D_sg(Λ),  and  Hom_sg(X,X[n]) = 0  for n > 0.
```

Then M=ΩᵈX is a counterexample to ARC:

- Extⁱ(M,Λ)=Ext^{i+d}(X,Λ)=0 for i>0;
- M≅X[−d] in D_sg, so Extⁿ(M,M)=Hom_sg(M,M[n])=Hom_sg(X,X[n])=0 for n>0;
- M is not projective, since it is nonzero in D_sg.

So we look for X with (B) and (S). Low-degree Ext groups from X to Λ do not matter.

### 1.4 Maps of finite support

To check (S) we must compute Hom_sg(X,X[n]) for a module X where rule 4 does not apply directly. Here is the tool.

Let P→X be a projective resolution. A self-map of X of degree n in Dᵇ is a chain map P→P of degree n up to homotopy. All such maps form a complex Hom(P,P) whose cohomology is Ext*(X,X).

Say a map P→P has **finite support** if it is nonzero on only finitely many terms Pᵢ. Such a chain map factors through a truncation of P, which is a bounded complex of projectives. So it is zero in D_sg. The converse also holds (sketch; this is the Tate–Vogel description, valid when (B) holds):

```text
Hom_sg(X,X[n])  =  Hⁿ( all maps P→P  /  maps of finite support ).
```

A map of finite support is a finite sum of maps Pᵢ→Pⱼ, and Hom(Pᵢ,Pⱼ)=Hom(Pᵢ,Λ)⊗_Λ Pⱼ. So the finite-support maps form the complex that computes X^∨⊗ᴸ_Λ X, where X^∨=RHom_Λ(X,Λ). This gives a triangle

```text
X^∨ ⊗ᴸ X  →  RHom(X,X)  →  RHom_sg(X,X)  →
```

Now the three conditions of §0 make sense:

```text
(A)  RHom(X,X) = k;
(B)  X^∨ is bounded;
(C)  X^∨ ⊗ᴸ X = 0.
```

Under (C) the triangle gives RHom_sg(X,X)=RHom(X,X). With (A) this is k. So the identity of X is nonzero in D_sg, X has infinite projective dimension, and (S) holds.

Two checks of the triangle.

- If X has finite projective dimension, every map P→P has finite support. Then X^∨⊗ᴸX=RHom(X,X) and RHom_sg(X,X)=0. So (C) says that X is as far from finite projective dimension as possible.
- For Λ=k[t]/(t²) and X=k one gets X^∨=k, and X^∨⊗ᴸX is Tor(k,k), which is k in each degree ≤0. These classes account for Hom_sg(k,k[n]) with n<0.

## 2. Why the conjecture looks true

Take M with Ext^{>0}(M,Λ)=0. Then Extⁿ(M,M)=Hom̲(ΩⁿM,M). So ARC says: if M is not projective, some syzygy ΩⁿM has a map back to M which does not factor through a projective. The resolution of M must eventually "see" M again.

Why should it? The syzygies ΩM, Ω²M, … are infinitely many modules built from a finite-dimensional algebra. There are two ways this can go.

- **Recurrence.** Some syzygy repeats, ΩᵖM≅M, or the syzygies stay in a finite list. Then the isomorphism is a nonzero class in Extᵖ(M,M), as in the example of §1.1. Many known cases of ARC use a finiteness of this kind.
- **No recurrence.** Then M, ΩM, Ω²M, … are infinitely many modules with no maps back to M. The natural source of infinitely many unrelated modules over a finite-dimensional algebra is a continuous family, such as a family V(λ) with a parameter λ. So suppose ΩV(λ) is V(qλ). If q is not a root of unity, the orbit λ, qλ, q²λ, … never returns. But a family has tangent vectors: moving λ to first order is a nonzero class in Ext¹(V(λ),V(λ)).

So there is a dilemma (a heuristic, not a theorem):

> To avoid recurrence the module must move in a family. A module that moves in a family has Ext¹≠0.

Step 1 realizes the drift and accepts the one class in Ext¹. Steps 2 and 3 remove that class while the resolution keeps drifting.

## 3. Step 1: a resolution that drifts

### 3.1 Points of the Kronecker algebra

Let B be the path algebra of the Kronecker quiver, with two arrows x,y from vertex 1 to vertex 2. For λ∈k let V(λ) be the representation

```text
V(λ):    k ⇉ k,     x = 1,   y = λ.
```

These are the points of a line (skyscraper sheaves on ℙ¹, if one likes). Their homological algebra is as simple as possible:

```text
Hom_B(V(λ),V(μ)) = Ext¹_B(V(λ),V(μ)) = k  if λ = μ,   and 0 if λ ≠ μ.
```

There are no higher Ext groups, since B is hereditary. The class in Ext¹(V(λ),V(λ)) is the tangent vector "move λ". Different points are unrelated. This is the supply of infinitely many unrelated modules.

### 3.2 A twisted loop

Add a loop a at each vertex, with relations

```text
a² = 0,       a·y = y·a,       a·x = q·x·a          (q ∈ k, q ≠ 0).
```

Call this algebra K. Every element is b₀+b₁a with b₀,b₁∈B, so K=B⊕Ba has dimension 8. It is B[a]/(a²), except that moving a past x costs a factor q. Let σ be the automorphism of B with σ(x)=qx and σ(y)=y. Then a·b=σ(b)·a.

View V(λ) as a K-module with a acting by zero.

For q=1 this is the tensor product B⊗k[a]/(a²), and the factor k[a]/(a²) gives recurrence as in §1.1. The twist q turns the recurrence into a drift.

### 3.3 The staircase

Let W be a B-module. The induced module is K⊗_B W=W⊕aW. Here aW is a submodule, a acts on it by zero, and B acts on it through σ. So aW is W twisted by σ. Twisting V(λ) by σ rescales the slope, and the result is V(qλ) (or V(λ/q), depending on left and right conventions; fix them so that it is qλ). Hence there is an exact sequence of K-modules

```text
0 → V(qλ) → K ⊗_B V(λ) → V(λ) → 0.                                   (*)
```

The middle term has projective dimension at most 1 over K. Indeed K is free over B, so inducing the B-resolution 0→P₂→P₁→V(λ)→0 gives a K-resolution. So the middle term is zero in D_sg(K), and

```text
ΩV(λ) ≅ V(qλ)   in D_sg(K).
```

As modules, ΩV(λ) is an extension of V(qλ) by a projective. The syzygies walk along the orbit λ, qλ, q²λ, …. If λ≠0 and q is not a root of unity they never come back.

### 3.4 Self-extensions

Splice the sequences (*) for λ, qλ, q²λ, …:

```text
⋯ → K⊗_B V(q²λ) → K⊗_B V(qλ) → K⊗_B V(λ) → V(λ) → 0.
```

Maps out of an induced module are computed over B: Ext*_K(K⊗_B W, Y)=Ext*_B(W,Y). This gives

```text
Extⁿ_K(V(λ),V(μ))  =  ⊕ over j ≥ 0 of  Ext^{n−j}_B( V(qʲλ), V(μ) ).
```

The jth stair contributes k in degrees j and j+1 if qʲλ=μ, and nothing otherwise. Take μ=λ≠0 and q not a root of unity. Only j=0 contributes:

```text
Ext*_K(V,V) = k ⊕ kτ,        τ in degree 1.
```

The class τ is the tangent vector of the family. This is the dilemma of §2 in exact form: no recurrence, one tangent class. As a graded ring this is the cohomology of a circle.

Exact computer check for n=1,…,6 ([tables](../../../results/auslander-reiten-counterexample/arc-192-building-blocks.md)): q=2 gives 1,0,0,0,0,0. For q=1 the orbit is constant and every stair contributes: 2,2,2,2,2,2. For q=−1 every second stair contributes: 1,1,1,1,1,1.

### 3.5 Conditions (B) and (C)

Both hold when q is not a root of unity (sketch).

- **(B).** K is also coinduced from B, in the same way as k[a]/(a²) is self-injective. So Ext*_K(V,K) is Ext*_B(V,B), which is k² in degree 1 and zero elsewhere.
- **(C).** By the last point, V^∨ is a single point module (on the other side) placed in degree 1. A calculation shows that it sits one step behind λ on the orbit. The resolution of V only moves forward, to qλ, q²λ, …. The staircase formula for Tor then gives V^∨⊗ᴸV=0. Said differently: the staircase can also be continued backwards through λ/q, λ/q², …, and neither half ever meets λ again.

So Hom_sg*(V,V)=Ext*(V,V)=k⊕kτ. In particular V is nonzero in D_sg(K) and has infinite projective dimension. After step 1, conditions (B) and (C) hold, and (A) fails by exactly one class, in degree 1.

### 3.6 What the class τ is

The algebra K has automorphisms φ_s, for s≠0, which multiply y by s and fix x and a. Twisting by φ_s moves V(λ) to V(sλ). So the whole family is one orbit of a one-parameter group of automorphisms of the algebra. Up to an inner automorphism, σ is one of them (s=q or s=1/q). The derivative of φ_s at s=1 is the derivation

```text
δ(y) = y,      δ(x) = 0,      δ(a) = 0.
```

The class τ is the derivative of V along δ. Explicitly it is the extension V⊕V with the action r·(v,w)=(rv+δ(r)w, rw).

So the syzygy is a finite step along a flow of algebra automorphisms, and τ is the infinitesimal step along the same flow. The point to keep for step 3: **τ is produced by a derivation of the algebra.**

## 4. Step 2: two circles glued to a 3-sphere

### 4.1 The topology

The join of two circles is the 3-sphere. Concretely, S³ is the set of (z,w) in ℂ² with |z|²+|w|²=1. It is the union of the two solid tori |z|≤|w| and |z|≥|w|. Each solid torus contracts to a circle. Their intersection is a torus S¹×S¹. The Mayer–Vietoris sequence is

```text
⋯ → Hⁿ(S³) → Hⁿ(S¹) ⊕ Hⁿ(S¹) → Hⁿ(S¹×S¹) → Hⁿ⁺¹(S³) → ⋯
```

The two degree-1 classes of the circles map isomorphically onto H¹ of the torus and disappear. The degree-2 class of the torus is not hit, and becomes the class of S³ in degree 3.

### 4.2 The algebra and the module

Let V₁ be a module over R₁ and V₂ a module over R₂. Write Eᵢ=Ext*(Vᵢ,Vᵢ).

The obvious product does not help: V₁⊗V₂ over R₁⊗R₂ has self-extensions E₁⊗E₂ (Künneth). For two circles this is a torus, with two classes in degree 1.

Instead define an algebra T by saying what its modules are. A T-module consists of

```text
an R₁-module W₁,    an R₂-module W₂,    an (R₁⊗R₂)-module W₁₂,
and two (R₁⊗R₂)-linear maps     W₁⊗V₂ → W₁₂ ← V₁⊗W₂.
```

T is a triangular matrix algebra with diagonal blocks R₁, R₂ and R₁⊗R₂. (It is the tensor product of the two one-point extensions Rᵢ[Vᵢ] with one vertex removed.) For R₁=R₂=K it has dimension 112.

The module is

```text
X = ( V₁,  V₂,  V₁⊗V₂ ),     both maps the identity.
```

X is glued from three pieces, exactly as S³ is glued from two solid tori along a torus:

```text
X₁ = (V₁, 0, V₁⊗V₂),      X₂ = (0, V₂, V₁⊗V₂),      X₁₂ = (0, 0, V₁⊗V₂),

0 → X₁₂ → X₁ ⊕ X₂ → X → 0.
```

Maps out of the pieces are easy. X₁ is induced from V₁, so Ext*_T(X₁,Y)=Ext*_{R₁}(V₁,Y₁). In the same way Ext*_T(X₂,Y)=Ext*_{R₂}(V₂,Y₂) and Ext*_T(X₁₂,Y)=Ext*_{R₁⊗R₂}(V₁⊗V₂,Y₁₂). For Y=X these are E₁, E₂ and E₁⊗E₂. The long exact sequence of the gluing is therefore

```text
⋯ → Extⁿ_T(X,X) → E₁ⁿ ⊕ E₂ⁿ → (E₁⊗E₂)ⁿ → Extⁿ⁺¹_T(X,X) → ⋯,       (f,g) ↦ f⊗1 − 1⊗g.
```

In words: a self-map of X is a self-map of V₁ and a self-map of V₂ which induce the same self-map of V₁⊗V₂.

### 4.3 Two circles

Take Eᵢ=k⊕kτᵢ.

| Degree | E₁⊕E₂ | E₁⊗E₂ | The map | Consequence |
|---|---|---|---|---|
| 0 | k⊕k | k | (a,b)↦a−b, onto | End(X)=k |
| 1 | kτ₁⊕kτ₂ | k(τ₁⊗1)⊕k(1⊗τ₂) | bijective | Ext¹(X,X)=0 and Ext²(X,X)=0 |
| 2 | 0 | k(τ₁⊗τ₂) | zero | Ext³(X,X)=k·c |

So

```text
Ext*_T(X,X) = k ⊕ k·c,        c in degree 3.
```

**Meaning.** A deformation of X deforms V₁⊗V₂. To stay induced from V₁ it must move in the first direction only. To stay induced from V₂ it must move in the second direction only. So it does not move. Each point pins the other, and X is rigid. But the resolution of X is assembled from the resolutions of the three pieces. It still drifts, and X still has infinite projective dimension.

Conditions (B) and (C) pass from V₁,V₂ to X by the same gluing argument (sketch).

Exact computer check for R₁=R₂=K with q=2: X has dimension 8, End(X)=k, and Extⁿ(X,X) for n=1,…,6 is 0,0,1,0,0,0.

After step 2, conditions (B) and (C) hold, and (A) fails by exactly one class c, in degree 3. This is still not a counterexample. Two things were gained: the module no longer moves, and the remaining class is in degree 3.

## 5. Step 3: one new vertex removes the class

### 5.1 Changing the algebra changes Ext

The class c cannot be removed by changing X. Instead change the algebra. If T=L/I for a larger algebra L, then X is also an L-module, with the same vector space and the same action. But projective L-modules are larger, the resolution of X over L is different, and Ext_L(X,X) differs from Ext_T(X,X).

**Toy example.** T=k and X=k. Over T the module X is projective. Let L₀ be the quiver with two vertices 0,q, one arrow in each direction, and both compositions zero. Then X is the simple module S₀. The projective P₀ has S₀ on top and S_q below, and P_q has S_q on top and S₀ below. So

```text
⋯ → P₀ → P_q → P₀ → S₀ → 0,        Ω²S₀ = S₀,        Ext*_{L₀}(S₀,S₀) = k[u],   u in degree 2.
```

One new vertex has created a polynomial class u in degree 2.

### 5.2 How a class is killed

The standard way to kill a class c in homological algebra is to add a variable u with d(u)=c. For c in degree 3 the variable u has degree 2, which is the degree seen in the toy example. Consider

```text
k[u] ⊗ (k ⊕ kc),       d(u) = c,      d(c) = 0,      d(uʳ) = r·c·uʳ⁻¹.

degree:    0     2     3     4     5     6     7
           1     u     c     u²    cu    u³    cu²   …
```

The differential sends u to c, u² to 2cu, u³ to 3cu², and so on. In characteristic zero each of these maps is an isomorphism. Only 1 survives. In topology this is the path space of S³: it is contractible, and it fibres over S³ with a fibre whose rational cohomology is k[u].

So the plan is: enlarge T by one vertex, which creates u, and attach the vertex with a twist that forces d(u)=c.

### 5.3 The class c belongs to the algebra

The Hochschild cohomology of T is HHⁿ(T)=Extⁿ(T,T), computed in T-T-bimodules. More generally HHⁿ(T,N)=Extⁿ(T,N) for a bimodule N. Three facts are used.

- A class η∈HHⁿ(T) gives a class η_Y∈Extⁿ_T(Y,Y) for every T-module Y at once, by tensoring the bimodule extension with Y.
- HH¹(T) is derivations modulo inner derivations. For a derivation δ, the class δ_Y is the extension of §3.6.
- HH²(T,N) classifies algebras T′ with an ideal N of square zero and T′/N=T.

By §3.6, τ=δ_V. So the leftover class of step 1 comes from the algebra. Then so does the leftover class of step 2 (sketch, [claim 99](../CLAIMS.md)):

```text
c = η_X     for an explicit class η ∈ HH³(T), built from the derivation δ of one factor
            and the tangent class of the other.
```

This is the second role of step 1. The module drifts along a flow of automorphisms of the algebra, so its tangent class is a class of the algebra. A class of the algebra can be removed by changing the algebra.

### 5.4 The algebra L

Start from any algebra T and any η∈HH³(T).

**First, turn η into an algebra.** T sits inside End_k(T) as left multiplications. Put J=End_k(T)/T. This gives a sequence of bimodules 0→T→End_k(T)→J→0. The middle term has no higher Hochschild cohomology, because HHⁿ(T,End_k(T))=Extⁿ_T(T,T), which is zero for n>0. So the connecting map is an isomorphism

```text
HH²(T,J) ≅ HH³(T,T).
```

Hence η is the same thing as an algebra T′ with a square-zero ideal J and T′/J=T. For η=0 it is the split one, T′=T⊕J.

**Second, add a vertex q.**

```text
L = [ T′   T ]         T·DT = T⊗DT = End_k(T) → J ⊂ T′,
    [ DT   k ]         DT·T = 0,      T′ acts on T and DT through T′ → T.
```

L is an ordinary algebra of dimension (dim T+1)², and L/LqL=T. For T=k it is the toy example.

**The basic exact sequence.** Put e=1−q. There is an exact sequence of left L-modules

```text
0 → T → Lq⊗DT → Le → T → 0.                                           (**)
```

The two middle terms are projective. On the old vertices the middle map is End_k(T)→J⊂T′, with kernel T and cokernel T′/J=T. At q it is the identity of DT. So Ω²T=T over L. This sequence is the variable u.

### 5.5 What T-modules see inside L

Let Y be a T-module, viewed as an L-module. Then Hom_L(Lq,Y)=0 and Hom_L(Le,Y)=Y. Splicing (**) with itself gives a periodic resolution of T, and

```text
C_Y := RHom_L(T,Y)     has cohomology Y in degrees 0, 2, 4, … and zero elsewhere.
```

C_Y is a complex of T-modules, and for T-modules X,Y

```text
Ext*_L(X,Y) = Ext*_T(X, C_Y).
```

So C_Y is what Y looks like from inside T. It is a tower of copies of Y, two degrees apart.

Two neighbouring layers of such a tower are glued by a triangle Y→C→Y[−2]→Y[1]. The gluing map Y[−2]→Y[1] is an element of Ext³_T(Y,Y). **This is why degree 3 appears.**

- For η=0 the tower splits. Then Ext*_{L₀}(X,Y)=Ext*_T(X,Y)⊗k[u], as in the toy example.
- In general the gluing class of the first two layers is η_Y, and that of layers r−1 and r is r·η_Y (sketch; this is the main point of [claim 99](../CLAIMS.md)).

The long exact sequence of the triangle sends z·u to η_Y∘z. That is the rule d(u)=η.

For Y=X this is d(u)=η_X=c, and §5.2 gives

```text
Ext*_L(X,X) = k.
```

### 5.6 The counterexample

Conditions (B) and (C) pass from T to L (sketch): X^∨ over L is built from two copies of X^∨ over T, and X^∨⊗ᴸX stays zero. So over L the module X satisfies (A), (B) and (C). By §1.4 it has infinite projective dimension and RHom_sg(X,X)=k. By §1.3 a high syzygy of X is a counterexample to ARC.

With R₁=R₂=K and q=2 over ℚ this is an algebra L of dimension 113²=12,769 with nine simple modules, and X has dimension 8.

### 5.7 Three remarks

- **Why degree 3.** One new vertex gives a tower with layers two degrees apart, so its gluing classes have degree 3. The class τ of step 1 has degree 1 and cannot be reached this way. Step 2 is what moves the class from degree 1 to degree 3.
- **Why characteristic zero.** The maps uʳ↦r·c·uʳ⁻¹ must be isomorphisms. In characteristic p the class uᵖ survives and the resolution sees itself again.
- **Why an element of infinite order.** Step 1 needs q not a root of unity. Over a finite field every nonzero element is a root of unity. So the mechanism says nothing about finite fields, where ARC is open.

## 6. Summary

> **Theorem (claims 99, 100, 103; proved/agent).** Let k have characteristic zero. Let V be a module over an algebra R such that
> 1. Ext*_R(V,V)=k⊕kτ with τ in degree 1, and V^∨⊗ᴸV=0;
> 2. τ=δ_V for a derivation δ of R;
> 3. Extⁱ_R(V,R)=0 for large i.
>
> Then some finite-dimensional k-algebra has a counterexample to ARC. The pair R=K, V=V(λ) with q not a root of unity satisfies 1–3.

| Topology | Algebra |
|---|---|
| a space and its cohomology | a module and its self-extensions Ext*(X,X) |
| circle S¹ | the point V over K: classes in degrees 0 and 1 |
| generator of H¹(S¹) | τ, the tangent class, equal to δ_V |
| torus S¹×S¹ | V₁⊗V₂ over K⊗K |
| join S¹ * S¹ = S³ | X over T: classes in degrees 0 and 3 |
| the class of S³ | c=η_X with η∈HH³(T) |
| path space of S³, contractible | X over L, with d(u)=c: only the identity is left |

The prototype of dimension 12,769 can be compressed to dimension 192 with six simple modules. That is engineering on top of the same three steps ([companion note, §7](2026-12-05-225127-why-the-192-dimensional-arc-example-exists.md)).

## 7. What general theory is behind this

1. **ARC is a statement about singularity categories.** It says that D_sg(Λ) contains no object that looks like a point. There was no structural reason for this, only the finiteness heuristic of §2. The example shows that D_sg(L) can contain a copy of Dᵇ(vector spaces), generated by X.
2. **Syzygies need not recur.** If an automorphism σ of infinite order acts on a family of B-modules, then over B[a]/(a²) twisted by σ the syzygy acts as σ in the singularity category. This is the drift.
3. **Self-extension algebras can be handled like spaces.** They can be glued (join) and their classes can be killed (path space). Each operation is done by a standard ring construction: one-point extension, tensor product, removing or adding a vertex.
4. **A class that comes from Hochschild cohomology is not intrinsic to the module.** It can be removed by enlarging the algebra by one vertex. The map HH*(T)→Ext*(X,X) is usually used to prove that a module is not projective (support varieties). Here it is used to remove the last obstruction to a counterexample.
5. **The algebra is allowed to change.** ARC is a statement about all algebras. Working inside a fixed algebra hides step 3.

## 8. Why it was missed

This is an assessment, not a theorem.

- The counterexample M is a high syzygy: large, with a large endomorphism ring. The natural object X is not itself a counterexample, because Ext(X,L) is nonzero in low degrees.
- Step 1 alone looks like a dead end. Its leftover class is a genuine modulus of the module.
- Step 2 does not lower the number of classes. It only changes the degree. Its use is visible only together with step 3.
- Step 3 uses an idempotent ideal LqL for which Ext over L and over L/LqL differ. Such ideals are usually avoided. Here the difference is the purpose.
- The mechanism needs characteristic zero and an element of infinite order. Experiments over small finite fields cannot find it.

## 9. Status and sources

- The statements marked "sketch" are proved in the thread notes:
  - the finite-support triangle of §1.4 in [singular morphisms of tensor products](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md);
  - step 1 in [a skew Kronecker coordinate](2026-12-05-174037-a-skew-kronecker-coordinate-and-a-273-dimensional-arc-algebra.md);
  - step 2 in [the join of two modules](2026-12-05-212508-the-derived-endomorphism-algebra-on-the-join-of-two-modules.md);
  - step 3 and the theorem of §6 in [removing a cubic](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md), with the construction of L in [its first version](2026-12-05-155435-removing-a-cubic-hochschild-class-and-a-512-dimensional-arc-algebra.md).
- All these results are `proved/agent`. They are not independently audited and not owner-checked.
- The quoted tables are exact rational calculations in degrees 1–6 only ([tables](../../../results/auslander-reiten-counterexample/arc-192-building-blocks.md)). The argument does not depend on them.
- The descriptions in §2, §7 and §8 are heuristic or are opinions.

## Canonical implications

No claim status changes. This note is a reader's guide to the mechanism.
