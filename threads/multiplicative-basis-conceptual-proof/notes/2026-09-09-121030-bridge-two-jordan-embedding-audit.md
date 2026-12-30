Date: 2026-09-09T12:10:30+09:00
Agent: Codex, independent audit agent `/root/finite_no_gap_audit`

# Independent audit of the bridge-two Jordan embedding


The construction in [the candidate](2026-09-09-121030-bridge-two-jordan-embedding.md) passes this independent correctness audit. It defines an exact faithful representation embedding from finite-dimensional k[z]-modules to modules over A(4,4,2), preserves indecomposability, and reflects isomorphism classes. Its Jordan-block images give pairwise nonisomorphic indecomposables of composition length 16r for every r≥1 and every parameter λ in the algebraically closed field k. The fixed decomposable pure endpoints and the stated bridge image are correct.

The finite-dimensional ℤ-graded algebra lemma used in the proof is valid over every infinite field, with no restriction on characteristic. I found no unresolved gap in the construction or its use of that lemma.

This is an agent correctness audit, not owner checking or a novelty assessment. I read the candidate and the explicit spaces, maps, and relations in [the scalar graded-family construction](2026-09-09-121030-bridge-two-graded-family.md). I derived the operator-valued morphism equations independently and did not use the scalar family's audit status as evidence. No computation, covering theorem, classification of representation-infinite algebras, multiplicative-basis theorem, no-gap theorem, or Brauer–Thrall theorem was used. The separate assertion about all Hom-separated indecomposable endpoint pairs having uniserial Ext is outside this report's scope and is not needed by the construction audited here.

## 1. The operator-valued module and its exact functor

The algebra has primitive vertices 1,2, loops a,c, a bridge b:1→2, and relations a⁴=c⁴=0, ab=bc, a²b=0. Give a,c degree one and b degree zero. All defining relations are homogeneous.

For an operator T on W, write X_d for the source-vertex space in degree d and Y_d for the target-vertex space. The construction has

```text
X_2=W², X_3=W³, X_4=W², X_5=W,
Y_0=W,  Y_1=W², Y_2=W³, Y_3=W².
```

The square uses the standard inclusions of W² into the first two coordinates of W³ and the corresponding projections, with composite identity on W². The remaining loop maps are

```text
Y_0→Y_1: w↦(w,0),
Y_1→Y_2: (u,v)↦(u,v,u),
X_3→X_4: (u,v,s)↦(u−s,v−s),
X_4→X_5: (u,v)↦Tu−v.
```

Replacing λ by T does not disturb a relation. The only square involving two nonzero bridge paths still has both composites equal to the identity. All other instances of ab=bc have both sides zero by support. Four consecutive loop maps vanish, and any a²b or bc² map vanishes by its endpoint degree. Thus the construction gives an A-module for every T, including singular T, in every characteristic.

For an intertwiner κT=T′κ, using κ on each displayed copy of W commutes with every scalar matrix and with the final operator map. This defines an additive k-linear functor. A short exact sequence of k[z]-modules becomes a short exact sequence in each of the displayed vertex-degree spaces. Consequently the functor to graded A-modules is exact. Forgetting the grading is exact as well. Faithfulness follows already from its action on any one displayed copy of W, and also follows from the full degree-zero Hom calculation below.

## 2. All degree-zero morphisms are intertwiners

This calculation works for arbitrary dimensions of W,W′, not only for scalar parameters or endomorphisms.

Consider a graded degree-zero map from F(W,T) to F(W′,T′). Compatibility with the four square maps forces a common map h:W²→(W′)² on X_2 and Y_3, and the maps

```text
diag(h,α) on X_3,
diag(h,β) on Y_2,
```

for maps α,β:W→W′. Both off-diagonal blocks vanish: the inclusions kill one block and the projections kill the other.

Write h=(h_ij) in two-by-two blocks. Let δ be the map on Y_1. Compatibility with (u,v)↦(u,v,u) gives

```text
h_11=β, h_12=0,
δ=[ β    0  ]
  [ h_21 h_22 ].
```

Compatibility with Y_0→Y_1, w↦(w,0), then forces h_21=0. Put γ=h_22. Thus h=diag(β,γ), δ=diag(β,γ), and the map on Y_0 is β.

Let η be the map on X_4. Its compatibility with the first outgoing map says

```text
η(u−s,v−s)=(βu−αs, γv−αs).
```

Comparing the independent u,v coefficients gives η=diag(β,γ). Comparing the s coefficient gives β=α=γ. Write their common value as κ. This remains valid in characteristic two: no division or distinction between plus and minus is involved.

Finally, if θ is the map on X_5, compatibility with the last loop map is

```text
θ(Tu−v)=T′κu−κv.
```

The v coefficient gives θ=κ, and the u coefficient gives κT=T′κ. Every displayed map is therefore determined by this single intertwiner. Conversely, every intertwiner gives precisely these maps. Composition agrees with composition of κ, so the claimed identification of Hom spaces is natural and multiplicative on endomorphism rings. The graded functor is fully faithful.

## 3. The finite-grading local-ring lemma

Let D be a finite-dimensional ℤ-graded algebra over an infinite field, with identity in degree zero, and suppose D_0 is local. Put J=rad D.

The radical is invariant under every grading automorphism x_d↦λ^d x_d. The candidate correctly proves that this forces J to be graded. On the finite degree support, the distinct functions λ↦λ^d are linearly independent on k*. A nonzero Laurent polynomial cannot vanish on that infinite set. Hence finitely many evaluation vectors span their full coefficient space, allowing every homogeneous component of an element of J to be recovered as a linear combination of its grading-automorphism images. This argument works in positive characteristic as well.

Thus Q=D/J is a finite-dimensional graded semisimple algebra, and Q_0 is a quotient of the local algebra D_0, hence local. Every graded left ideal L in Q has a graded left-module complement. Indeed an ungraded Q-linear retraction Q→L exists by semisimplicity. Its degree-zero component is still Q-linear: homogeneous components of maps between graded modules are module maps. On a homogeneous element of L that component is the identity, so it remains a retraction.

A nonzero proper graded left ideal would therefore yield a nontrivial idempotent in End_gr(_Q Q)=Q_0^op. A local ring has no such idempotent. The left regular graded Q-module consequently has no nonzero proper graded submodule.

For a nonzero homogeneous x∈Q, right multiplication by x is a homogeneous Q-linear map of the left regular module. Its kernel and image are graded left ideals. Its image is nonzero, so the image is Q; its kernel is proper, so the kernel is zero. Hence x is a unit. But a homogeneous element of nonzero degree in a finite-dimensional ℤ-graded algebra is nilpotent, since sufficiently high powers lie outside its finite degree support. Therefore Q has no nonzero part in nonzero degree.

Now every left ideal of Q is graded, so its left regular module is simple. Q is a division ring. A finite-dimensional algebra whose semisimple quotient is a division ring is local, proving the lemma exactly as used. The proof requires neither algebraic closedness nor a split semisimple quotient, only the infinite-field hypothesis used to grade J.

## 4. Indecomposability and ungraded isomorphism reflection

Every ungraded A-map between the displayed modules splits as a finite sum of homogeneous A-maps. This follows because the algebra generators are homogeneous. A module map preserves the two primitive vertices, and each vertex's degree support spans only four consecutive degrees. Its homogeneous degrees therefore lie in [−3,3], as claimed.

For a single Jordan block J_r(λ), graded full faithfulness identifies the degree-zero endomorphism algebra with k[ε]/(ε^r), which is local. The full endomorphism algebra is finite-dimensional and ℤ-graded with the same degree-zero part. The lemma proves that it is local. Thus every F(J_r(λ)) is indecomposable after forgetting the grading. This argument does not assume that its entire endomorphism algebra equals the degree-zero part.

For isomorphism reflection, suppose f:F(J_r(λ))→F(J_s(μ)) is an ungraded isomorphism, with inverse g. Equality of total dimensions gives r=s. Decompose f,g into homogeneous components. Then

```text
id=(gf)_0=Σ_d g_(−d)f_d
```

is an equality in the local degree-zero endomorphism ring of the source. If a term with d≠0 were a unit, f_d would be injective, and equality of total dimensions would make it bijective. A bijective homogeneous map of degree d would shift the entire graded dimension support by d. The source and target have the same bounded nonempty graded dimension vector, so that is impossible unless d=0.

Every term with d≠0 is therefore a nonunit in this local ring and lies in its radical. Their finite sum lies there too. Hence g_0f_0 is a unit, and f_0 is injective and therefore bijective. Its inverse is degree zero, so it is a graded isomorphism. Graded full faithfulness now gives J_r(λ)≅J_s(μ).

For arbitrary finite-dimensional k[z]-modules over the algebraically closed field, decompose into Jordan-block indecomposables. The functor is additive and preserves each indecomposable. Krull–Schmidt in mod A, together with reflection for individual blocks, then proves reflection of isomorphism classes for all source modules. The zero module causes no exception, since every nonzero source has positive image dimension.

This proves that the ungraded functor is an exact faithful representation embedding, without asserting it is full.

## 5. Lengths and parameters

The source-vertex dimension is (2+3+2+1)r=8r and the target-vertex dimension is (1+2+3+2)r=8r. The algebra is split basic, so every simple module is one-dimensional. Hence the total composition length is exactly 16r.

In fixed displayed bases, only the final map depends on T and it does so linearly. For T=J_r(λ), its matrix entries are polynomial of degree at most one in λ. Different λ give nonisomorphic source Jordan blocks and therefore nonisomorphic A-modules. This is the precise length spectrum established here: parameter families at lengths 16,32,48,… . The construction alone does not prove consecutive-length existence or identify all possible indecomposable lengths of A.

## 6. The fixed decomposable pure endpoints

Write L_i=k[t]/(t^i) and B=L_4⊕L_3⊕L_1. I checked the decomposition of each vertex module explicitly, not only by counting dimensions.

At the source, take the following generators:

```text
length four, in degree 2: (0,−w),
length three, in degree 2: (w,Tw),
length one, in degree 3: (w,w,w).
```

The length-four string runs through (0,−w,0), then (0,−w), then w. The length-three string runs through (w,Tw,0), then (w,Tw), and its next image is zero. The length-one generator is killed by (u,v,s)↦(u−s,v−s).

These strings are independent and span in every degree. In degree 2 and degree 4 the two displayed W-families form an invertible block change of coordinates for every T; in degree 3 the extra generator has an independent last coordinate; and in degree 5 the length-four string spans. This is an isomorphism with B⊗W as an ungraded loop module. It is natural for intertwiners because κT=T′κ carries each generator to the corresponding generator.

The target decomposition is independent of T. An explicit choice is:

```text
length four: w in Y_0,
length three: (0,w) in Y_1,
length one: (0,0,w) in Y_2.
```

Their strings span the target spaces in degrees 0,1,2,3. This also proves the claimed B⊗W identification naturally in W. Equivalently, its successive loop ranks are 5 dim W, 3 dim W, dim W, giving exactly dim W blocks of each length 4,3,1 and no length-two blocks.

The bridge image has a copy of W² in target degree 2, mapped isomorphically by c to the copy of W² in target degree 3 and then to zero. Therefore its loop-module type is L_2^(2 dim W), exactly as stated.

For a right module with arrow 1→2, the target vertex alone is a submodule and the source vertex is the corresponding quotient. Thus there is a short exact sequence

```text
0 → (0,B⊗W) → F(W,T) → (B⊗W,0) → 0.
```

After choosing a basis of W, these are dim W copies of the fixed pure endpoints (0,B) and (B,0). The endpoints have disjoint vertex support, so their Hom spaces vanish in both directions. Each endpoint is decomposable, since B has three nonzero cyclic summands. The source and target gradings place their strings in different degrees; the asserted common B identifies their underlying loop modules, not an unstated identical grading on B.

## 7. Dependency and comparison limits

All load-bearing inputs were the eight displayed spaces and maps, the homogeneous-component calculation, elementary linear algebra over k[z], finite-dimensional radicals and local rings, semisimple module splitting, and Krull–Schmidt. The generalized graded-local-ring lemma was checked through its full proof above, not accepted merely from a named grading theorem. No external structural theorem about A(4,4,2) is required.

The construction demonstrates that fixed decomposable pure endpoints can support an exact operator-retaining embedding and parameter families. Its comparison with a separately established failure of all Hom-separated indecomposable endpoint pairs is not part of this audit. Nor does this report assert a universal extraction theorem, a new classification, or a no-gap consequence. The exact embedding, length-16r families, and endpoint identifications themselves are fully supported at the agent-proof level.
