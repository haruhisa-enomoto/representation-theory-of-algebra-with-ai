# The top regular Ext of the five-vertex algebra obstructs rectangular Kronecker pencils

Date: 2026-12-02T04:37:00+09:00
Agent: Codex and finite_side
Status: proved/agent. Independent audit and owner check pending. Exact computations are identified separately.

Keep the three-arrow or more generally d-arrow coloured Frobenius construction, with d≥3 and all simples marked. On one edge take a basic sum U of regular Kronecker modules with top X, bottom Y and H=End_K(U). Write w₁,…,w_d:X→Y for the arrow maps, considered as maps of left H-modules. Assume H is isomorphic to the rational 336-dimensional algebra R or its opposite. There are five local primitive injectives indexed by the summands of U as well as the one indexed by the marked simple. The results concern their necessary tests on this edge, independently of the other colours.

* If the marked simple passes its local finite-projective-dimension test, at most one of the five U-summands passes. This conclusion applies to arbitrary arrow maps.
* If a rectangular block matrix of linear combinations of the w_i gives an isomorphism X^a→Y^b for positive integers a,b, at least one U-summand fails, without any hypothesis on the simple. If the simple passes in this case, all five summands fail. Thus every such edge produces at least two injectives of infinite projective dimension on the intended finite side. The conclusion about at least two applies on the other side as well, using the transposed block and the reflection of R.

A failed local test gives infinite projective dimension for the indicated right injective of the full endomorphism algebra by restriction of a homogeneous relative resolution. The point and lowering modules used below concern R, not modules on the surrounding coloured Frobenius algebra.

## Restricting the comparison to selected projectives

Let C=coker(X→Y^d), using the arrow maps, and F=Ext¹_K(U,U), with left H-action on the second argument and right H-action on the first. The standard Kronecker cochain calculation gives an exact sequence of H-bimodules

    0 → H → Y⊗DY → C⊗DX → F → 0.

For the calculation, quotient the two-term cochain complex for representation maps by the injective map from End_k(X) to Hom_k(X,Y^d) obtained by postcomposition with the jointly injective arrow map. The inclusion of H into End_k(Y) is its actual action. The simple's local test is finite exactly when C has finite left H-injective dimension. The U_j test is finite exactly when F e_j has finite left H-injective dimension, by hereditary Auslander–Reiten duality. See [the local action comparison](2026-12-02-001428-a-one-sided-finite-approximation-at-a-nonbrick.md).

Suppose the simple and the tests at a set of labels J pass. For e the sum of their idempotents, the cone of He→Y⊗D(eY) has finite injective dimension as a left H-complex: the remaining terms are C⊗D(eX) and F e. For every finite left module N and all sufficiently large n, uniformly in N, we obtain an isomorphism of right eHe-modules

    Extⁿ_H(N,H)e ≅ Extⁿ_H(N,Y) ⊗ D(eY).

Only finitely many indecomposable summand types can occur after restricting the right side to any subalgebra of eHe. On the original core and on its opposite, the regular Ext calculation supplies in every sufficiently large even degree infinitely many point modules P_x as summands upon restriction to the old algebra Γ, up to the vertex reflection and switch of sides. [Point summands in high degrees](2026-12-01-104353-point-modules-in-high-regular-ext-and-a-second-square-zero-ideal.md). We show that any two distinct vertex spaces, with the paths between them, still detect the parameter.

Normalize P_x on the left so its vector spaces in degrees q=0,…,4 occur at the five consecutive vertices in descending order. Let W be the four-dimensional exterior arrow space and write V=W/kx. The degree-q normal forms consist of Λ^q V and sΛ^(q−1)V, after choosing a complement to kx. Multiplying on the left by a decomposable ℓ-form α in Λ^ℓ W induces exterior multiplication by its image on both diagonal blocks, up to sign. The cross term from the s block is exterior multiplication by the image of d₀α, an (ℓ+1)-form: this follows from moving s past the exterior letters and the derivation rule. [Point normal forms](2026-12-02-024003-four-intervals-generate-the-point-complexes-but-cannot-resolve-them.md).

For 1≤ℓ≤3 write L for the ℓ-plane defining α. The following lower bounds for rank when x is outside L and upper bounds when x belongs to L are indexed by q=0,…,4−ℓ:

| ℓ | x outside L, rank at least | x in L, rank at most |
|---|---|---|
| 1 | 1,3,3,1 | 0,1,1,0 |
| 2 | 1,2,1 | 0,1,0 |
| 3 | 1,1 | 0,0 |

The lower bounds sum the ranks of the two diagonal exterior maps on the three-dimensional V. With x in L those blocks vanish and only multiplication by a single (ℓ+1)-form on Λ^(q−1)V remains. For distance four, use sα with α a decomposable three-form. Its map from degree zero to four is nonzero exactly when x lies outside the three-plane of α. Thus the rank functions determine the line kx for every pair of retained vertices. Infinitely many different rational lines occur on the returning quadric, and the restricted modules have bounded dimension. A finite list of indecomposables admits only finitely many direct sums of bounded dimension. This contradicts the comparison when J contains two vertices, proving the first assertion.

## A top-degree inequality without the simple test

Suppose now that every F e_j has finite injective dimension, so F does too. Let a block pencil X^a→Y^b be invertible. We allow noncoprime repetition numbers in the pencil, and write the ratio of the total dimensions of X and Y in lowest terms as r=v/u with gcd(u,v)=1. Thus b/a=r. At every H-vertex j the two dimensions are v l_j and u l_j for some positive integer l_j. The vector-space coefficient map k^(da)→k^b presenting the block is onto; its kernel gives, by restriction of the quotient Y^(da)→C^a, an H-isomorphism

    Y^(da−b) ≅ C^a.

Indeed the restriction is along the kernel of that scalar coefficient map tensored with Y, and the other summand is the image of X^a because the pencil was invertible. Put Δ=d u v−u²−v². Regular indecomposables of the wild Kronecker quiver have imaginary dimension vector; here common slope and the lack of rational isotropic directions give Δ>0. Alternatively only this strict inequality is needed in what follows.

Take a left H-module N of projective dimension p exceeding id F+2. Suppose Ext^p_H(N,H)=T is nonzero. Put h=dim Ext^p_H(N,Y). At degree p the bimodule sequence induces a surjection

    Ext^p_H(N,Y)⊗DY → Ext^p_H(N,C)⊗DX,

since Ext^{p+1}_H(N,H)=0. The ratio of its target dimension to its source dimension, if h is positive, is r(d−r)>1 by the C-isomorphism and the block pencil. Thus h=0. The same long exact sequence gives T as a quotient of Ext^(p−1)(N,C)⊗DX by the image of Ext^(p−1)(N,Y)⊗DY. In particular h'=dim Ext^(p−1)(N,Y)>0. It is a multiple of u by the isomorphism X^a≅Y^b. Taking the dimension at e_j gives

    dim T e_j ≥ h' (r(d−r)−1) u l_j ≥ Δ l_j.                 (1)

The cokernel description uses only the high-degree vanishing of Ext into F. It requires neither finiteness into C nor passage to an infinite resolution.

We may normalize the slope before applying (1). Reflection at the source replaces (X,Y) by (Y,C), with coordinate inclusions as arrows. It preserves the end algebra and the left H-module Ext¹_K(U,U), by the exact equivalence between the subcategories where the joint source map is injective and the joint target map is onto. The kernel of that target map gives the inverse. Extensions with endpoints in each of these subcategories stay there by the kernel-cokernel sequence, giving the asserted Ext¹ identification. The block description above provides an invertible block pencil Y^(da−b)→C^a for the new arrows. Dually reflection at the sink uses the kernel of X^d→Y; taking the dual block and dualizing the source-reflection construction gives another invertible pencil. For all these reflections the regular summands stay indecomposable and neither disappear nor acquire a simple summand. This follows also from preservation of their negative quadratic form and the reflection equivalence. The multiplicities l_j are unchanged, and the primitive pair (u,v) changes by the integral reflection of the dimension vector, preserving gcd and Δ.

If 2v>du reflect at the source, and if 2u>dv reflect at the sink. Each operation reduces the sum of the two positive primitive dimensions. At termination, for m=min(u,v) and n=max(u,v) we have m≤n≤dm/2. Hence Δ=dmn−n²−m²≥(d−2)m²≥m. Both the top and bottom of the resulting representation are faithful H-modules, because its Kronecker maps span the bottom and are jointly injective on the top. In particular the one with smaller vector has coordinates m l_j. For every pair of H-idempotents this faithfulness requires

    dim e_i H e_j ≤ m² l_i l_j ≤ (dim T e_i)(dim T e_j).

Apply this to the known family of left lowering modules in arbitrarily large projective degree p. Up to the reflection of R the last regular Ext is the induced module whose restriction is L₀⊕L₁, with dimension vector (3,12,18,12,3). [Top Ext and its two summands](2026-12-01-104353-point-modules-in-high-regular-ext-and-a-second-square-zero-ideal.md). One corner between vertices zero and four has dimension 13 in the rational presentation. The displayed inequality would require 13≤3·3. This proves that some summand test fails.

Finally, if the simple test does pass, finiteness of id C and the block identities give finite id Y and id X; the multiplier da−b is positive. Then the bimodule sequence at e_j says F e_j has finite injective dimension exactly when H e_j does. Each of these five left projectives has infinite injective dimension: the last regular Ext of the lowering family is nonzero at every vertex in arbitrarily large degrees. This proves the stated count.

## A test without a block pencil when only the simple is allowed to fail

Here is a necessary condition on any remaining nonsquare construction. Take left lowering modules N as above, keep p above the finite injective dimension of F plus two, and follow U through all source and sink reflections. Write Y_i for their successive bottom H-modules; the top of the representation with bottom Y_i is Y_{i−1}. They fit in exact sequences

    0 → Y_{i−1} → Y_i^d → Y_{i+1} → 0.

For each integer i put a_i=dim Ext^p_H(N,Y_i), and y_{ij}=dim e_jY_i. For every i the regular summands stay regular, F is preserved and Y_i is faithful. Top degree applied to the exact sequence gives c_i=a_{i+1}−d a_i+a_{i−1}≥0. Applying the high-degree bimodule comparison for the reflected U gives

    0 ≤ D_{ij}=a_i y_{ij}−a_{i+1} y_{i−1,j} ≤ dim T e_j.

The lower bound uses surjectivity onto Ext^p_H(N,Y_{i+1})⊗D(e_jY_{i−1}); the kernel is an image of T e_j. The recurrence of y gives D_{ij}−D_{i−1,j}=−c_i y_{i−1,j}. At every i, faithfulness forces y_{i−1,0} y_{i−1,4}≥13, so one endpoint exceeds its corresponding bound 3. Hence c_i=0 and all D_{ij} are constant in i. In particular applying the top Ext to each displayed exact sequence stays exact, also on the left. This necessity applies without any semistability or pencil assumption. The vector spaces in the test can be computed directly from the single right H-module T, since Ext^p_H(N,Y)=T⊗_H Y by evaluation on a finite projective resolution of N ending in degree p.

There is also a right-module test in the hereditary category itself. For every sufficiently large n the high Ext of N into the cochain complex RHom_K(U,U) agrees with Ext^n_H(N,H), by finite left id F. By evaluation on a projective resolution of N this cochain complex computes RHom_K(U,RHom_H(N,U)); one can use the functorial two-term Kronecker complex in the first variable. Since K is hereditary the bounded complex RHom_H(N,U) splits into its cohomology modules with shifts. At n=p+1 this gives Ext¹_K(U,T⊗_H U)=0. At n=p it yields an isomorphism of right H-modules

    T ≅ Hom_K(U,T⊗_H U) ⊕ Ext¹_K(U,Ext^(p−1)_H(N,U)).

The splitting need only be made in the Kronecker derived category; the right H-action is preserved by precomposition on U. The top Ext T is indecomposable because it is induced from L₀ with simple top, and induction from Γ to Γ⋉J preserves that top. Thus exactly one summand in the displayed decomposition is nonzero. Together with the recurrence these are tests for a regular representation with no rectangular invertible pencil that might remove all five local translate failures.

The high-degree point comparison also shows that *every* Y_i in this orbit would have infinite left injective dimension. Indeed if id Y_i were finite, the first term Y_i⊗D Y_i in the reflected comparison would have finite injective dimension. F has finite injective dimension by hypothesis. Thus in all sufficiently large degrees the regular Ext with arbitrary finite first argument N would have to be a direct sum of copies of D Y_{i−1}, from the remaining term Y_{i+1}⊗D Y_{i−1}. This contradicts the returning Γ-point family. In particular neither a vertex module nor the kernel or cokernel supplied by a neighbouring reflection can be made injective-perfect while all five translate tests remain finite.

## Rigidity eliminates the nonzero top branch

In fact all five translate tests can be finite only if **T⊗_H X=T⊗_H Y=0**, on every reflection of the edge. The other branch in the hereditary test above is the only one possible. Here only the arrow maps defining the Kronecker representation and H=R are assumed.

To see this, write W=T⊗_H U. In the top-degree comparison the map T→Hom_K(U,W) is the usual tensor unit, t↦(u↦t⊗u). This follows by evaluation on the last projective of the resolution of N and the degree-zero action H→RHom_K(U,U). If W≠0 this map is nonzero and is an isomorphism by the right-module splitting and indecomposability of T. Together with Ext¹_K(U,W)=0 and hereditariness, this gives RHom_K(U,W)≅T. Tensor-Hom adjunction gives End_K(W)=End_H(T)=ℚ. There is also an injection

    Ext¹_K(W,W) → Ext¹_H(T,T).

Indeed the truncation triangle for B=T⊗ᴸ_H U is τ_≤−1 B→B→W→. The module W is concentrated in degree zero, so Hom(τ_≤−1 B,W)=0. Thus Hom(W,W[1]) injects into Hom(B,W[1]), which is Ext¹_H(T,T) by the derived adjunction. The rational terminal module has Ext¹_H(T,T)=0 by the [finite calculation](../../../results/gorenstein-symmetry-counterexample/edge-corestriction.md). This also follows from its minimal injective copresentation, End(T)=ℚ and dim Hom(T,Ω⁻¹T)=5.

Hence the Kronecker dimension vector of W has quadratic form one, by its hereditary Euler identity. Its coordinates are (a_{−1},a_0) in the notation above. The exact reflection recurrence gives nonnegative integers a_i in both directions, with a_{i−1}²+a_i²−d a_{i−1}a_i=1 at every step. This is impossible. If one coordinate vanishes, its two neighbours have opposite signs unless both vanish. Otherwise, if neither 2a_{i−1}>d a_i nor 2a_i>d a_{i−1}, the quadratic form is nonpositive. Reflect at the larger offending coordinate. The new pair is still nonnegative, has the same quadratic form, and its sum strictly decreases. This eventually reaches the impossible zero-coordinate case. We conclude W=0. Even without the rational terminal-module computation the argument applies to any repeatable indecomposable rigid top regular Ext with scalar endomorphisms for which the exact reflection recurrence has been established.

In particular neither vertex space in any reflected pair can contain a nonzero projective summand: T is sincere and T⊗_H He_j=T e_j. Both spaces must simultaneously have infinite injective dimension by the point test. If a vertex space contains any other summand Z with Hom_H(Z,DT)≠0, the same obstruction applies, since D(T⊗_H Z)=Hom_H(Z,DT). Moreover the top-degree identity Tor_p^H(M,N)=Hom_(Hᵒᵖ)(T,M) follows by applying Hom(−,M) to the last two dual projectives in a length-p resolution of N. Thus both Ω⁻¹T and Ω⁻²T have infinite right projective dimension: their Hom dimensions from T are respectively 5 and 19, and p is arbitrarily large.

The remaining branch of this top-degree calculation would realize T as Ext¹_K(U,Ext^(p−1)_H(N,U)) for every sufficiently high lowering module N while T tensors to zero with the entire reflection orbit. The [penultimate-degree calculation](2026-12-02-045700-two-consecutive-regular-ext-groups-exclude-every-kronecker-realization-of-the-five-vertex-edge.md) excludes this branch too.

## Projective and injective vertex spaces

Write w=(1,4,6,4,1)ᵀ and r=(1,−1,1,−1,1)ᵀ. With H in the travel-order convention of the certificate, T is a right module obtained from P₄ by killing the generator multiplied by s₃−2t₃. This is the induced presentation of L₀, with its central character two. Its top is S₄, its dimension vector is 3w, its endomorphism ring is ℚ, and its minimal injective copresentation begins with two copies of I₀ followed by two copies of I₁. For the opposite identification reverse the labels. For the Cartan matrix C_H, in either orientation C_H r=C_Hᵀr=w and rᵀw=0. [Exact rational calculation](../../../results/gorenstein-symmetry-counterexample/edge-corestriction.md).

For comparison, the terminal group already detects failure of the rectangular criterion numerically at the two endpoint spaces. Each has dimension three, less in product than the thirteen maps across the corresponding corner. Its injective copresentation also gives the explicit rigidity calculation used above.
