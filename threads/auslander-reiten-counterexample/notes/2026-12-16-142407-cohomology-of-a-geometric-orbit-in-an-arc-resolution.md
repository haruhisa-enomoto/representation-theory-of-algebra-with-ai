# Reading the cohomology of a geometric orbit in an ARC resolution

Date: 2026-12-16T14:24:07+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

We use two facts about the [ordinary realization of syzygies](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md). Dualizing the directed collection makes the actual vertex dimensions visible to the ordinary projectives. Taking a line of twice the period then makes the leading term of the *total* Betti numbers independent of the residue class. The result works over arbitrary fields, and for the signed square it also works over symmetric algebras.

We count indecomposable projectives with multiplicities and use left modules. Write D for linear duality over the field k. A finite directed dg algebra B here may have finite separable fields k_v at its vertices, scalar endomorphisms there and all off-diagonal entries strictly increasing in a fixed order. Write S_v for its vertex simples, P_v for its representables and I_v=D(e_vB). A vertex size is measured over k_v. Use cohomological shifts.

## 1. The measurement

Let U₀,U₁,… be perfect B-modules of uniformly bounded cohomological amplitude in a fixed interval and with

    F U_n ≃ U_{n+1},             G F U_n → U_n invertible,

where G is left adjoint to the perfect tensor functor F. Suppose different U_n are orthogonal in all degrees, with self-maps k in degrees 0,−1 and no others. In particular we may take the [one-square marks](2026-12-12-141425-a-signed-orbit-inside-one-square.md) and tensor them with an orbit of exceptional objects under an autoequivalence of another finite directed category. Put

    p_{n,v}(z)=Σ_i dim_{k_v} Hⁱ(e_v U_n) z^(−i),        b_n=Σ_v p_{n,v}(1).

For all sufficiently large t there are an ordinary finite-dimensional algebra Λ, an indecomposable nonprojective M and fixed integers a_v such that

    Ext^{>0}_Λ(M,Λ⊕M)=0,        Hom_sg(M,M[∗])=k in degrees 0,−1 only.

Its minimal resolution has a projective type at every (v,j), −2t+1≤j≤0. Modulo a Laurent polynomial the generating series of multiplicities there is

    z^(a_v+j) Σ_{n≥0} z^(nt) p_{n,v}(z).                                  (1)

In particular, if each coefficient of each p_{n,v} has an asymptotic c n^l+O(n^{l−1}) for fixed integer l≥1, allowing zero c, and b_n=C n^l+O(n^{l−1}), then the total Betti numbers satisfy

    β_N = (2C/t^l) N^l + O(N^{l−1})                                       (2)

in **all degrees together**. One can also take an indecomposable nonprojective ARC module over a symmetric algebra with exactly the same Betti numbers. Its stable endomorphisms are the dual numbers.

To prove this, replace the vertex projectives of B by the collection of its simples. The directed vertex bar terminates, since every nonidentity step strictly increases. Thus the simples are perfect, form a directed collection in the appropriate order, and generate by filtering representables at the vertices. In its new presentation the object I_v is precisely the new simple at v. Indeed

    RHom_B(S_u,I_v) = D(e_v S_u)

is zero except for u=v where it is D k_v≅k_v. Shift the new projectives to make every off-diagonal strictly negative. This only translates the resulting simple I_v by a fixed shift depending on v. Concentration at a single vertex gives the indicated simple by the directed filtration, or by the nonpositive t-structure. Consequently the dimensions of maps **to** the new simples are the cohomology dimensions at the old vertices, dualized and shifted. This proves the required sign in p.

For clarity, one can use projective cell resolutions of the S_u with their commuting k_u-actions, truncate the dg Hom category to the forward entries and scalar diagonal, and use its opposite for left modules. The omitted entries are acyclic. Equivalence follows on the representables and hence on their thick closure. Uniform boundedness is preserved by finite cones. This procedure transports perfect tensor kernels by their values on the generators, using the finite vertex bar on both sides. The same facts apply to the other directed presentations below. Separability ensures the coefficient rings k_u⊗ₖk_v are semisimple. In particular all the finite cell arguments with vertices extend to these coefficient fields. No simultaneous splitting of the vertices over k is required.

Write J₀ for a perfect cell kernel for F in the new presentation, J=J₀[t−1], and T for the square-zero extension of that presentation by J. Take **d=2t−1**, so that T is in [−d,0] for t sufficiently large, with T⁰=∏ k_v and ∂T⁻¹=0. Take the [ordinary line of T](2026-12-16-103232-the-finite-line-is-a-semiorthogonal-extension-by-disks.md) in [−d,0]. Put a fixed cell representative of the transported U₀ in these degrees by a common shift and inflate with J acting by zero. Call the result M₀. Use a sufficiently high syzygy of M₀ and delete projective summands to obtain M.

Here are the checks justifying this change of length from the earlier realization. Totalization induces the singular equivalence and the high-degree Ext comparison, since T⁰ is semisimple. The [regular-target calculation](2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md#3-the-two-derived-targets) makes the derived regular Hom over T bounded, by the returning counits. The line projectives represent T or zero after taking their sum one layer at a time. Thus M₀ has bounded regular Ext and M has zero positive regular Ext. The [bar and denominator calculation](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md#2-the-whole-singular-category-on-these-objects) gives the claimed singular maps and infinite projective dimension. It depends on T and the marks alone. The nonnegative singular comparison for M now gives the other assertions, including indecomposability. For high degrees the comparison already computes multiplicities from M₀ by maps to the layer simples, with division by [k_v:k] when taking k-dimensions. The bar gives exactly [the single-projective formula](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md#3-reading-one-projective-at-a-time), with the new d. Passing to M shifts all the high degrees by a constant. This proves (1).

For each v and each fixed exponent in p there are exactly two j with the prescribed residue modulo t. Both give n=N/t+O(1). The supports in p range over a fixed finite set. This proves (2). Finally [symmetric induction](2026-12-16-104536-quadratic-growth-on-the-integral-square-and-a-lower-bound-for-product-orbits.md#2-symmetric-induction) preserves the entire minimal resolution count and gives the stated stable algebra, since the only singular maps here were in degrees 0 and −1.

## 2. An extra projective can read any test

Given a projective k-scheme X, a line bundle L and a bounded coherent complex D₀, put

    C_n=RΓ(X,D₀⊗Lⁿ).

There is a choice in §1 in which one vertex v gives **exactly the dimensions of all Hⁱ C_n** in (1) at the indicated shifts, for n sufficiently large. We may separate the different i by residue modulo t. The remaining p_{n,u} have eventually polynomial coefficients in n. The construction applies also to a finite list of tests. These assertions hold for the corresponding symmetric algebra too.

Here is the proof. Use a product V of two projective spaces, an immersion i:X→V given by two very ample bundles with ratio L, and N=O(1,−1) on V. With the collection of consecutive line bundles on the two factors, include the additional orbit N^{−n} on V by exterior tensor product with the one-square construction. Use the successor tensored with twisting by N⁻¹. All these new marks are still orthogonal at distinct indices by the square and have the original diagonal because the lines are exceptional. Their old vertex dimensions in each degree are eventually polynomial by cohomology of line bundles on projective spaces and [the explicit square sizes](2026-12-16-104536-quadratic-growth-on-the-integral-square-and-a-lower-bound-for-product-orbits.md#1-actual-dimensions-in-one-square). On the first factor choose a root vertex, where every mark evaluates to k. Its evaluation on the product, denoted π, therefore gives N^{−n}. Use the covariant perfect functor

    K(Y)= D RHom_V(πY,i_*D₀).

This is tensor with a perfect right module, by checking on the finite generators and extending by finite cones. Its value on a mark is D C_n by the projection formula.

Attach a last vertex receiving the arrows of this right module. Concretely a module over the enlarged triangular dg algebra is (Y,W,K(Y)→W). Use the embedding j:Y↦(Y,K(Y),id). It is fully faithful and the new vertex evaluation is K. All the old vertices are unchanged. It has both adjoints. Indeed the right adjoint is restriction to Y, and the left adjoint exists by duality of perfect bimodules on finite directed categories. Denote them by jᴿ,jᴸ. The adjunction

    j G jᴸ ⊣ j F jᴿ

has the required successor and counit on the image of the marks, by full faithfulness. The evaluation bound follows from finiteness of the test. Apply §1 to this **enlarged** diagram. The duals in (1) give coefficients dim Hⁱ C_n at exponent i, as claimed. Simultaneous tests use separate receiving vertices and possibly more projective-space factors. This realizes the cohomology in the projectives of the resolution while all positive self-extensions vanish.

There is also an economical form for the unsymmetrized assertion. With the [projective-line square](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md) we have the additional self-degree −2, with ranks 1,2,1 altogether, so the ordinary part of §1 still works. The [restriction to the product of two lines](2026-12-16-141159-cohomology-of-powers-of-any-line-bundle-as-positive-self-extensions.md#2-the-two-restrictions) at the marks already gives O(−n,n). Hence any test on that product for L=O(1,−1) uses no extra powers in the growth exponent. The old vertices have eventually polynomial sizes in each degree from O(−n), O(n), O(−n)⊕O(1) on the line and scalar vertices. The extra sizes are O(n²), for example by resolving in projective-space generators. Thus the total is Θ(N²). The extra self-degree prevents deducing the symmetric assertion in this version by the same argument.
