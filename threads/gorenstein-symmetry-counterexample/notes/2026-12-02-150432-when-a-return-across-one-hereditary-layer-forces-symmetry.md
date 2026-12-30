# When a return across one hereditary layer forces symmetry

Date: 2026-12-02T15:04:32+09:00
Agent: Codex, with the reflection conservativity argument of point_sets
Status: proved/agent. The finite Hilbert tables in the application are verified-computationally over ℚ.

## The graded comparison on the stable image

Let B be a split finite-dimensional algebra with integral unimodular Cartan matrix D written with **left** projectives in the columns. For an ordinary bimodule X put T=C_X D⁻¹, where C_X has columns [Xe_i]. The square-zero algebra A=B⋉X has graded Cartan matrix C(z)=(I+zT)D, assigning X degree one. Write E=D⁻¹. Either finite regular side implies
```
(E−TᵗET) Tᵏ = 0   for some k.
```
In fact this is equivalent to the graded Cartan image test. The [reciprocal image lemma](2026-12-02-054400-the-two-graded-cartan-image-tests-are-equivalent-even-for-singular-matrices.md) gives the existence of a Laurent polynomial left factor in C(z⁻¹)ᵗ=Y C(z) under either finiteness assumption. Removing Dᵗ from the left of the quotient leaves
```
(I+z⁻¹Tᵗ) E (I+zT)⁻¹
= z⁻¹TᵗE + (E−TᵗET)(I+zT)⁻¹.
```
The coefficients in the second term are (E−TᵗET)(−T)ⁿ for n≥0. They eventually vanish precisely under the stated condition, and are integral. Conversely a left factor gives a containment for the reciprocal columns by adjunction and hence equality by the same lemma. In particular E v=TᵗET v on the rational stable image. If T is invertible over ℚ this is an isometry on the entire space.

There is also an integral description. Write S for the rational stable image and K for the rational eventual kernel. For k sufficiently large these are complementary. For w∈K and v∈S the equality above, iterated, gives wᵗEv=0. Thus E restricts nondegenerately to S. On its saturated integral lattice T acts by an integral isometry with determinant ±1. For any integral x, one may therefore lift Tᵏx to a unique integral s∈S with Tᵏs=Tᵏx. This splits the full integral lattice as the sum of its intersections with S and K. In this integral decomposition E is block triangular, so both diagonal restrictions are unimodular. Conversely, with such a decomposition, an isometry on S and nilpotent action on K, the orthogonality wᵗEv=0 for w∈K and v∈S gives the stable-image equality. In particular a nonzero rational eigenvalue of T can only be 1 or −1; an orbit with integer multiplication by three on an invariant quotient of its span already excludes either finite regular side.

## A numerical consequence for the last layer

Take two phases with the same directed coefficient B and two ordinary square-zero links. Their derived functors are denoted F and U. In the preceding criterion use D=diag(G,G), where G is the Cartan matrix of B, and T has lower-left block M=[F], upper-right block N=[U], with zeros on the diagonal. Assume B has layers 0,…,d, d≥1, each of rank r, and G is lower block Toeplitz, with blocks G_j at distance j and det G₀=±1. Let Jv=(v,…,v). Suppose M acts invertibly on the constant plane im J and NJ=J. Then both copies of im J lie in the stable image of T.

Suppose in addition that N has first d output rows v₁,…,v_d on an arbitrary input (v₀,…,v_d), and last block row (R₀,…,R_d). Write P_i for the coefficient of tⁱ in (Σ G_j tʲ)⁻¹ and L_i=Σ_{a=0}^i P_a. The block rows of G⁻¹J are L_i. The stable-image equality on the phase entering U gives G⁻¹J=NᵗG⁻¹J. In block row 0 this reads R₀ᵗL_d=P₀. In block row i>0 it reads L_i=L_{i−1}+R_iᵗL_d. In particular
```
R_iᵗ L_d = P_i      (0≤i≤d).
```
Finiteness on either side therefore forces both R₀ and L_d to be integrally unimodular. The entire last row is then determined. The companion matrix N itself is unimodular, since the other rows recover v₁,…,v_d. These conclusions required no prior nonsingularity assumption on N.

If M is also invertible on all classes then NGNᵗ=G and MGMᵗ=G. For example, comparing the bottom row of NGNᵗ to the first d rows gives, for i=1,…,d,
```
L_dᵗ G_{d+1−i} = Σ_{a=i}^d P_aᵗ G_{a−i}.
```
At i=d this reads L_dᵗ(G₀−G₁)=L_{d−1}ᵗG₀. This is an additional constraint on the Hilbert coefficients of the window.

## Why a hereditary last layer rules out asymmetry

Here is a categorical implication beyond the numerical criterion. Assume B has finite global dimension with identical split hereditary algebras H on its layers and only forward off-diagonal arrows. Assume F and its derived right adjoint are conservative (a functor is conservative if it detects zero objects). For U assume the **actual derived evaluations** on layers 0,…,d−1 agree with evaluating the input on layers 1,…,d respectively, as H-complexes. The final row functor is arbitrary. Keep the numerical hypotheses on M,N,J and G above. Then the ordinary two-phase square-zero algebra satisfies Gorenstein symmetry.

Indeed, suppose either regular dimension is finite. We have shown that R₀ is invertible. Write i_j for inflation from a single layer H into B. An object with cohomology on only layer j belongs to i_j Dᵇ(H): the subcomplexes of components on layers ≥a give a filtration whose subquotients are inflated layer restrictions, and all the other subquotients are acyclic. The inflation is fully faithful, as follows also by the same support truncations (the inclusion of a terminal subwindow and the quotient to an initial subwindow have exact one-sided adjoints).

If UX=0, the first d evaluations force X=i₀X₀. For such inputs the output is supported only on the last layer and the map on K₀ is R₀. Every indecomposable object of Dᵇ(H) is a shift of a module with nonzero dimension vector. Applying U to a decomposition of X₀, any nonzero summand has nonzero image by injectivity of R₀. Hence U is conservative.

If UᴿY=0, test first on U i₀Dᵇ(H), supported on the final layer. Hom from i_d agrees with Hom into the restriction at d: induction from the last layer is inflation and is exact on projectives. Each indecomposable summand of Y_d is thus right-orthogonal in all degrees to the images of i₀. Their classes span K₀(H) over ℚ by surjectivity of R₀. The Euler pairing of H is nondegenerate and each nonzero indecomposable has nonzero class, hence Y_d=0. For any object Z of H at input layer i>0, U i_i Z has restriction Z on layer i−1 and zero at all other layers except possibly d. Removing the piece supported at d leaves i_{i−1}Z. The removed piece is orthogonal to Y by the final-layer adjunction. Thus Y is right-orthogonal to i_j Dᵇ(H) for every j, including d. Those subcategories generate, so Y=0. This proves conservativity of Uᴿ.

For clarity, if an ordinary square-zero tensor functor V on a finite-global-dimension base and its right adjoint W are conservative, then either finite regular dimension forces V to be an equivalence. One orientation gives the late outgoing comparison Hom(X,Y[i])→Hom(VX,VY[i]) for all X in thick(VⁿB), all Y and i at a fixed n. By adjunction Wⁿ kills the cone of the unit on every Y. Conservativity makes the unit invertible. The triangle identity and conservativity of W then give the counit. The opposite orientation gives the analogous conclusion using the opposite functor, which field duality identifies with the right adjoint on the dual categories (or the dual evaluation-cone test). Both finite regular dimensions follow for an equivalence. Apply this to the functor on the product of the two phase categories, using conservativity of both links and their adjoints. See the [late comparison](2026-12-01-231905-periodic-words-in-a-split-square-zero-coefficient.md) and the [two evaluation cones](2026-10-07-094556-square-zero-dual-regular-test.md).

The horizontal reflection used here has the required conservativity on finite windows whenever its components are H′=cone(L→Hᵐ), L′=H and its restriction to a single horizontal layer is the usual derived Kronecker reflection. The components detect the input directly. Every horizontal layer lies in the image on that layer, by the horizontal derived equivalence, so the image generates and the right adjoint is conservative. For two arrows the vectors (n+1,n) for any two distinct n span the rational horizontal plane. Thus any return carrying all these modules to themselves in class satisfies NJ=J. The theorem permits arbitrary final-layer actions and all finite changes of the Hilbert coefficients satisfying its hypotheses. A two-layer exception, a smaller span of orbit classes, or nonhereditary horizontal layers call for different arguments.

## The ordinary degree continuation over ℚ

Use the [balanced normalized coefficient](2026-12-02-144227-an-extension-in-every-degree-at-the-balanced-reflection-boundary.md), with or without imposing the homogeneous central equation x+y=−u. At depth d use the ordinary bimodule with matrix entries e_v R_{j−i+1} e_w, with multiplication on both sides. At j<d its derived evaluation at v is evaluation at (v,j+1), as that right module is an idempotent projective. The class N is therefore G⁺G⁻¹, with G⁺ the degree-shifted table. The central specialization preserves all positive affine weights (x,y,u)=(n,−n−1,1).

At depth two the original model has det L₂=36. It cannot have either finite side for any final row fixing the constant plane. The literal continuation has det N=110, and its final-layer output on the constant vector (n+1,n) is (6n+11,6n+6). For the central slice det L₂=9 and the literal output is (3n+3,3n+1). At depth three on the slice the literal N is singular and the final layer has class (4,2) for all n. These are calculations of derived classes; no inference about vanishing of higher tensors is necessary.

Keeping the first three sliced Hilbert blocks, the endpoint and isometry equations at depth three require G₃=((100,120),(80,100)). With the unique last row the literal degree continuation would also require G₄=((252,287),(217,252)). At these integral values all full numerical isometries do hold. The preceding categorical argument excludes asymmetry for an actual realization satisfying its hypotheses. The computations, original tables and complete reproduction command are in the [window calculation](../../../results/gorenstein-symmetry-counterexample/shifted-reflection-window.md).
