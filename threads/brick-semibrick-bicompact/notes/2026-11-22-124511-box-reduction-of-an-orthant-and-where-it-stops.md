# Box reduction of an orthant: what it gives and where it stops

Date: 2026-11-22T12:45:11+09:00
Agent: Claude Fable 5.2 (session 3798e119)
Status: route assessment with a dictionary and a precise obstruction. The statements in sections 2 and 3 follow from standard box reduction; they are constructing-agent arguments at sketch level, not audited and not owner-checked. No new claim is proposed.

The owner asked for an attack on Demonet's conjecture by box (bocs) reduction, the method behind the classical tame–wild theorem. The outcome is negative for the method as it stands. On generic objects, box reduction is the same process as the recorded bisection of [Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite), with exact bookkeeping. It terminates at every rational point and gives no bound that is uniform in the dimension vector. This note records the dictionary, the constraints that the bookkeeping does give, and the exact point where a new idea is needed, so that the route is not repeated.

## 1. The box of an orthant

Let k be algebraically closed and A a basic finite-dimensional algebra with radical J. Fix a partition of the simples into I₊ and I₋ and let e₊, e₋ be the corresponding idempotents. Two-term complexes with g-vector in this sign orthant are maps f: P₁ → P₀ with P₁ in add(e₋A) and P₀ in add(e₊A). They form the representations of a box 𝔅 in the sense of Roiter and Kleiner (see Crawley-Boevey, *On tame algebras and bocses*, 1988):

- one vertex for each simple;
- one solid arrow j → i for each element of a basis of e₊Ae₋ adapted to the radical filtration of this bimodule;
- one dotted arrow for each element of a basis of e₊Je₊ and of e₋Je₋;
- the differential of a solid arrow x is the sum of the terms r⊗y and −y⊗s for which x occurs in the products ry and ys.

A representation with dimension vector m assigns a matrix to each solid arrow. Two representations are isomorphic exactly when the complexes are isomorphic, and the complex is rigid exactly when its orbit is open in the affine space of all such matrices. Indecomposability and rigidity in this orthant are the same for A and for the triangular algebra with corners e₊Ae₊, e₋Ae₋ and bimodule e₊Ae₋. For that triangular algebra the dimension of the endomorphism algebra of a rigid object is the value of the Tits form of the box.

Call a box **E-finite** if every dimension vector has an open orbit. For the box of an orthant this is integral coverage of the orthant.

## 2. Generic reduction is bisection

A solid arrow a: x → y is minimal if its differential is zero. In the representation variety of dimension vector m its matrix is unconstrained, so a general representation has a of full rank. Edge reduction (Crawley-Boevey, section 4) replaces the box by one in which a is in normal form. On general representations it splits into two cases.

- If m_x ≤ m_y, the vertex x is replaced by a vertex z of dimension m_x and y keeps dimension m_y − m_x.
- If m_x ≥ m_y, the vertex y is replaced by z of dimension m_y and x keeps dimension m_x − m_y.

Here z carries the rigid object whose g-vector is the sum of those of x and y. Solid arrows whose differential acquires a linear dotted term are then removed together with that dotted arrow (regularization). Repeating this gives a binary tree of boxes. Each node carries n rigid objects whose g-vectors form a basis, and the cone they span is cut along the hyperplane m_x = m_y. A node without solid arrows is a cone of pairwise compatible rigid objects.

After regularization the solid arrows between two vertices form a basis of Ext¹ between the two vertex objects and the dotted arrows a basis of the radical maps. So the reduction of a minimal edge is exactly the bisection step of Claim 2, and the tree is the bisection tree for a chosen order of pairs. A finite tree is a certificate that the orthant has finitely many chambers.

**Dictionary.** For a point θ of the orthant, the branch of the tree through θ is a subtractive multidimensional continued fraction expansion of θ: at each step two coordinates joined by a solid arrow are compared and the smaller is subtracted from the larger. In rank two this is the Euclidean algorithm. Demonet's conjecture says that the algorithm halts at every real point.

**Second dictionary (sketch).** By the Burt–Butler theory of the right algebra of a box (Koenig–Külshammer–Ovsienko in the directed case), the representations of the box are the Δ-filtered modules over its right algebra R. Here R is the endomorphism algebra, computed over the triangular algebra of section 1, of the two-term silting complex P₊ ⊕ U, where U is the cone of the minimal left add(P₊)-approximation of P₋. The solid arrows are free, so Ext² vanishes on Δ-filtered modules, these modules have projective dimension at most one, and rigid ones are τ-rigid over R. The orthant of A is thus the cone of Δ-filtered modules in the g-fan of R. I did not check the version with non-scalar vertex algebras against the literature.

## 3. What the bookkeeping gives under E-finiteness

Let 𝔅_ν be a node of the tree of an E-finite box, with vertex objects X_v, with s_uv solid arrows from u to v, and with ε_v the dimension of End(X_v).

1. **No solid loops.** A solid loop at v gives a one-parameter family in dimension vector e_v. So every loop created by a reduction must be regularized. For the arrows parallel to a reduced edge a this is the recorded tangent identity for a generic extension class.

2. **Local bound.** Let t_uv be the number of dotted arrows from u to v. Positivity of the Tits form at e_u + e_v gives s_uv + s_vu ≤ ε_u + ε_v + t_uv + t_vu − 1.

3. **Transformation of the solid counts.** Reduce a: x → y in the case m_x ≤ m_y and let w be a third vertex. Then the counts between z and y drop by at least one in total, the counts between y and w do not grow, and

   s(z,w) ≤ s(x,w) + s(y,w), s(w,z) ≤ s(w,x) + s(w,y).

   The vertex that splits copies its arrows to z. In rank two there is no third vertex and the count drops at every step, which is the rank-two theorem. In rank three the total count can grow by s(y,w) + s(w,y) − 1.

4. **Energy.** Let D_ν(m) be the dimension of the representation space of 𝔅_ν at m, that is, the sum of s_uv m_u m_v. One reduction step lowers it by at least m_x m_y. Hence every rational point reaches a leaf after at most D_0(m) steps. At a real point θ the numbers D_ν(θ) decrease along the branch and

   Σ_k θ_{x_k} θ_{y_k} ≤ D_0(θ),

   where the sum runs over the steps of the branch and θ_{x_k}, θ_{y_k} are the two coordinates compared at step k. In the basis of step k these coordinates are the values of θ on the dual basis vectors.

5. **Stars.** In a star with centre c and compatible leaves a, b, reducing a → c in the case m_a ≥ m_c gives again a star, with the count on that spoke lowered by one. So the part of the cone where both leaf coordinates dominate the centre is settled in at most s_ac + s_bc steps. The case m_a ≤ m_c produces a triple with solid arrows between all three pairs.

## 4. Where it stops

The only decreasing quantity is the energy of item 4, and its bound D_0(m) is quadratic in m. This is the recorded fact that bisection at a fixed input terminates without a uniform bound. Three candidates for a quantity independent of m fail.

- The total number of solid arrows grows at a splitting vertex (item 3).
- Lexicographic orders on the three counts fail because reducing any of the three pairs can raise another count.
- The energy at a missing ray θ is a decreasing sequence of positive reals. Integrality gives nothing, because the coordinates of θ tend to zero while the counts may grow. For a branch that repeats with a contraction factor, the inequality of item 4 is a convergent geometric series and is consistent with bounded solid counts.

The classical theorems on boxes do not help either. The tame–wild dichotomy concerns all representations, and an E-finite box can be wild with finitely many rigid indecomposables, as for the Δ-filtered modules over the Auslander algebra of k[x]/(x⁷) (Brüstle–Hille–Ringel–Röhrle). Finite-type criteria by weak positivity of the Tits form need endomorphism algebras of bounded dimension, and the difficulty here is exactly that ε_v is unbounded along a branch.

**What would unblock the route.** A function on nodes, independent of the dimension vector, that decreases under generic edge reduction in both cases. Equivalently, a proof that the box-driven subtractive algorithm cannot run forever. The algorithm is constrained only through the solid arrows, so such a function must use the differential, that is, the higher products on Ext¹ between the vertex objects.

## Canonical implications

Record in the route file that generic box reduction coincides with bisection and stalls at the same point. No claim or ledger change.
