# Affine families from the image of a chamber tangent map

Date: 2026-11-18T14:12:33+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let k be algebraically closed. Use the [socle chamber and its graph
equations](2026-11-18-140925-relative-extension-products-at-a-two-sided-socle-cut.md).
The subobject K of E⊗V corresponding to an ordinary brick X has quotient
N. Write ε for the class of this extension of N by K over the heart
algebra Γ. Write φ:Endₖ(V)→Hom_Γ(K,N) for restriction and projection of
scalar endomorphisms acting on E⊗V. Its kernel is the scalar line.

**Theorem.** Let s:K→N have image factorization K→L→N, with epimorphism
p and monomorphism i. If p_*i^*ε=0 in Ext¹_Γ(L,L) and s is outside
im φ, then infinitely many ordinary bricks have the vector of X. They
can retain any given stability weight of X. In particular every map
with rigid image belongs to im φ if there is no such fixed-vector family.

Suppose the indecomposable summands of K and N belong to fixed finite
lists. On bricks whose ordinary vector admits only finitely many bricks,
the dimension of Hom_Γ(K,N)/im φ is bounded by a constant depending
only on the two lists and Γ. It is independent of dim V and all summand
multiplicities. This applies to every chamber over a representation-finite
socle quotient B. In that case dim Ext¹_B(X/aX,X[a])−(rank a)²+1 stays
bounded on all bricks if A is brick-discrete.

## A line in the invariant Grassmannian

Choose a vertexwise splitting E⊗V=K⊕N and let ε_γ:N→K denote its
off-diagonal action. The extension of L by L in the hypothesis has
off-diagonal action pε_γi. Changing the original splitting by vertex
maps b:N→K changes this action by the inner derivation of pbi. Every
vertexwise endomorphism of L equals pbi for some b, since p is
surjective and i injective in every vertex space. The hypothesis lets
us choose the splitting so that pε_γi=0 for every γ.

The graph of λs is a submodule of E⊗V for every scalar λ. Indeed the
linear term in the graph equation vanishes because s is Γ-linear, and
the quadratic term sε_γs=i(pε_γi)p vanishes as well. Near λ=0 these
submodules are admissible, give bricks of the same ordinary vector,
and retain stability if X was stable, by openness and algebraic
reconstruction in the linked note. Let G=GL(V). Every G-orbit of a
brick in this open set has dimension (dim V)²−1, and its tangent
space at K is im φ because its scalar stabilizer is smooth.

If only finitely many orbits occurred on this open line, its image
would lie in the closure of one of them by irreducibility. A boundary
orbit has strictly smaller dimension. Since K has the same orbit
dimension, it belongs to the dense orbit. This orbit is open in its
closure, so the line maps into it on a neighborhood of zero. Its
tangent s would then lie in im φ. This proves the theorem about a
single direction, in arbitrary characteristic.

## A uniform bound on the remaining directions

Write K=⊕ᵢ Kᵢ⊗Uᵢ and N=⊕ⱼ Nⱼ⊗Wⱼ. Choose a basis of each
Hom_Γ(Kᵢ,Nⱼ). For one basis map s₀=i₀p₀ through its image L, put

    c₀ = rank(Ext¹_Γ(Nⱼ,Kᵢ) → Ext¹_Γ(L,L)),    η ↦ p₀* i₀* η,

where the first operation after pullback is pushout along p₀. The
upper bound for the theorem is the sum of c₀(c₀+1) over these finite
bases. To see this, project the (j,i)-block of ε to a basis of the
image of this map. Its coefficients are linear maps T_b:Wⱼ→Uᵢ
spanning a space D of dimension c≤c₀.

For a vector v∈Wⱼ and a linear form ℓ∈Uᵢ*, form the map s₀⊗vℓ
supported on this one block. When ℓ and v are nonzero it has image
L, identified using v. Its pushed and pulled extension has the
coefficients ℓT_bv. Thus for every ℓ annihilating Dv the map s₀⊗vℓ
belongs to im φ, in the absence of a family. The annihilator under
the trace pairing of the span of all such vℓ is the space

    Ref(D) = { T:Wⱼ→Uᵢ | Tv belongs to Dv for every v }.

For completeness, dim Ref(D)≤c(c+1). Choose x for which t=dim Dx
is maximal. For any T∈Ref(D) with Tx=0 choose D₁,…,D_t∈D such that
D₁x,…,D_t x form a basis of Dx. For every y and scalar z the wedge
of D₁(x+zy),…,D_t(x+zy),T(x+zy) vanishes by maximality and the
definition of Ref(D). Its coefficient of z gives Ty∈Dx because k
is infinite. This also holds for t=0. For every functional h on Uᵢ
one has hT∈hD, since hT annihilates the joint kernel of the forms hD.
Choose t functionals restricting to a basis of (Dx)*. Their t rows
determine T when Tx=0 and each ranges in at most c dimensions.
Evaluation at x contributes at most t further dimensions. This gives
dim Ref(D)≤t(c+1)≤c(c+1).

It follows that the image of the entire block s₀⊗Homₖ(Uᵢ,Wⱼ) in
Hom_Γ(K,N)/im φ has dimension at most c₀(c₀+1). Summing gives the
asserted constant. Over a representation-finite B the possible
indecomposable summands of N and of K=(X/aX)[−1] in a fixed chamber
belong to finite lists. There are only finitely many such chambers,
since there are only finitely many indecomposable B-modules.
