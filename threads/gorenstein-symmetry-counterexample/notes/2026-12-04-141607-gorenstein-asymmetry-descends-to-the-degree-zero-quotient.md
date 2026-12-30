# Gorenstein asymmetry descends to the degree-zero quotient when it has finite right projective dimension

Date: 2026-12-04T14:16:07+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be an ordinary finite-dimensional algebra over any field, with a nonnegative integer grading. Put B=A₀, viewed as the degree-zero quotient, and suppose B as a right A-module has finite projective dimension. If id(_A A)<∞, then id(_B B)<∞. If also id(A_A)=∞, then id(B_B)=∞. Taking the opposite gives the corresponding assertion with sides reversed.

Consequently a counterexample of least vector-space dimension over its field, oriented with finite left regular dimension, has pd(B as a right A-module)=∞ for every nontrivial nonnegative grading. In particular it admits no nonzero split square-zero ideal of finite right projective dimension.

## The internal degrees of the derived self-tensor

Put T=B⊗ᴸ_A B. It is perfect as a right B-complex by extension of a finite right A-projective resolution of B. It has finite total cohomology over k. Its decomposition by internal degrees T=⊕ T_d makes every T_d right B-perfect, and only finitely many T_d are nonzero in the derived category.

We show by induction in d≥1 that A_d is right B-perfect. Use the ordinary two-sided bar complex B⊗_k A^{⊗_k ℓ}⊗_k B to compute T. At internal degree d filter its chains by the number q of positive-degree factors. The bar differential can decrease this number, or preserve it. There are at most d such factors. For q≥1 the quotient for exactly q factors is the direct sum over all ordered compositions i₁+⋯+i_q=d, i_j>0, of

    (A_{i₁} ⊗ᴸ_B ⋯ ⊗ᴸ_B A_{i_q})[q].

Indeed the strings of degree-zero B factors compute the ordinary bar complexes over B between consecutive positive factors. The strings at the two ends have the regular B module at the exterior end and augment to the adjacent module. In the associated graded the multiplications of two positive factors disappear. This computation uses bar complexes over the field and requires no flatness of the homogeneous components over B.

For q=1 the quotient is A_d[1]. If q≥2 every i_j<d. A derived tensor of bimodules which are individually right B-perfect is right B-perfect: tensoring a bounded complex of right projectives with the last factor gives an object built from that factor in finitely many triangles and direct summands. The induction hypothesis makes all the q≥2 quotients right B-perfect. The finite filtration and perfection of T_d now give the same for A_d. This includes d=1 directly since q=1 is its sole layer. Thus the right B-module A is perfect.

## Descent of the regular dimensions

Write n=id(_A A)<∞ and p=pd(A as a right B-module). For each finite left B-module M, derived adjunction gives

    RHom_B(M, A) ≅ RHom_A(A⊗ᴸ_B M, A).

The tensor has cohomology in [−p,0], so the right side vanishes above degree n+p. It follows that every homogeneous piece of A, including B, has finite injective dimension as a left B-module.

Suppose id(B_B)<∞. Every finite left injective B-module is then perfect since it is a summand of a finite sum of copies of DB. A finite injective resolution consequently makes each left module A_d perfect. Each D(A_d) is likewise perfect on the left over B: finite right projective dimension of A_d gives its dual finite left injective dimension. In the above filtration of T_d all derived tensors are now left B-perfect. Only finitely many T_d have nonzero cohomology, so the whole complex T is left B-perfect.

Inflation of any perfect left B-complex M is now perfect over A. Indeed

    B⊗ᴸ_A Inf M ≅ T⊗ᴸ_B M

is left B-perfect. To see that this detects A-perfection, take a bounded-above minimal finite projective resolution of Inf M over A. Reduction modulo A_{>0} preserves minimality because the differentials are radical, and every nonzero finite projective has a nonzero reduction because A_{>0} is nilpotent. The reduced complex represents a perfect complex over B, so its minimal representative has only finitely many nonzero terms. The same follows before reduction.

Finally, filter DA on the left by internal degree. Its subquotients are the inflated modules D(A_d), with the internal shifts suppressed. Each is left A-perfect by the last paragraph. Thus DA is left A-perfect, which is equivalent to id(A_A)<∞. This proves the assertion about descent of asymmetry.

## The split square-zero case

If A=B⋉Z, put Z in degree one. Then pd(B as a right A-module)<∞ is equivalent to finite right A-projective dimension of the ideal Z by 0→Z→A→B→0. In this case the bar differential preserves q itself and gives

    B⊗ᴸ_A B ≅ B ⊕ ⨁_{q≥1} (Z⊗ᴸ_B ⋯ ⊗ᴸ_B Z)[q].

The shifted summand with q factors vanishes above cohomological degree −q, while the entire derived self-tensor is bounded when B is A-perfect on the right. A sufficiently high derived tensor power of Z over B is therefore zero. The grading argument also applies when the products of positive-degree components are nonzero.

For comparison, Kostas's theorem on cleft extensions assumes a perfect nilpotent right-exact functor, including specified higher-Tor vanishings. Qin–Xu–Zhang–Zhou's bounded extensions also impose finite projective dimension of the quotient bimodule over the enveloping algebra and higher-Tor vanishings. The argument above uses the projective dimension of the right quotient over the extension and the bar summands. [Kostas, Theorem B(i) and the definition of a perfect functor](https://arxiv.org/abs/2409.07919v3) · [Qin–Xu–Zhang–Zhou, bounded extensions](https://arxiv.org/abs/2407.21480v3)

## Removing a direct summand over a possibly singular base

Let A=R⋉(Y⊕Z) with Y,Z ordinary R-bimodules. Suppose Z, as a right R-module, is perfect and every successive derived tensor with Y⊕Z stays perfect and is eventually zero. Then the inflated right A-module Z is perfect. Indeed iterate the right-module triangle from 0→Y⊕Z→A→R→0 using bounded projective complexes over R, on the finite sequence of iterates of Z. At each step its middle term is induced from a right R-perfect complex, and the last iterate is zero, so descending induction proves perfection over A. It follows that finiteness on the left and infinitude on the right descend together from A to R⋉Y. There is no restriction on the global dimension of R in this assertion. For the separate finite-global-dimension result with an arbitrary summand, see [the periodic-word argument](2026-12-01-231905-periodic-words-in-a-split-square-zero-coefficient.md).

In a two-sheet construction suppose the killed primitive idempotent j centralizes im σ and the twisted right R-action on Rj factors through the scalar character at h. Write e=1−j. The restricted bimodule R_σ splits as Re⊕Rj and the second dual summand in D(R_σ) has underlying right module I_j=D(Rj). If a finite left side forces I_j into the eventual kernel of tensor with D(R_σ), the preceding reduction applies. In particular any asymmetric such algebra already gives a smaller asymmetric algebra R⋉D(Re) with the surviving twisted left action. In a split basic algebra the tensor with the deleted summand sends a perfect X to a direct sum of shifts of I_j, one per occurrence of P_h in its minimal projective representative. Indeed the left action factors through the simple at h, so every radical differential acts as zero.

For the original 1,534-dimensional example these two summands give an actual return of I_j after five tensors. Write Q₀ for tensor with D(Re), Q₁ for tensor with D(Rj), and use h=r₀. Since every full iterate of I_j is perfect, its summand Q₀ⁱ(I_j) is perfect. Order the old cores K₀,K₁ first, then the seven auxiliary labels (s₀,s₁,t₀,t₁,r₀,r₁,j). With p=(1,−1,1,−1,1), the projective classes of the successive Q₀ⁱ(I_j) are

| i | K₀ | K₁ | Auxiliary coordinates |
|---|---|---|---|
| 0 | 0 | 0 | (0,0,0,1,0,−1,0) |
| 1 | 0 | 0 | (−1,0,0,0,0,0,0) |
| 2 | 0 | p | (0,−1,0,0,0,1,0) |
| 3 | 2p | 0 | (0,0,1,0,0,0,0) |
| 4 | 0 | 2p | (1,0,1,1,−1,−1,−1) |

To check each row xᵢ, multiply xᵢ₊₁ C=xᵢ F₀ Cᵀ, where F₀ exchanges the two sheets and kills j, and C is the ordinary Cartan matrix. For the old blocks it suffices to use pK=n, Kpᵀ=nᵀ and pnᵀ=0, where n=(1,4,6,4,1) and K is the five-by-five core Cartan matrix. The other entries count the auxiliary components of the projectives in the defining construction. [Projectives of the two sheets](2026-12-04-140320-all-regular-comparison-iterates-are-perfect-in-a-1534-dimensional-algebra.md#replacing-the-attachment) · [Explicit core matrix](2026-12-04-141607-quadratic-returns-through-scalar-vertices-keep-a-regular-cone-alive.md#no-third-generalized-zero-eigenvector)

At i=4 the r₀ coefficient is −1, so the minimal projective representative contains P_{r₀}. Therefore Q₁Q₀⁴(I_j) contains a shift of I_j as a direct summand. Iterating this word exhibits a nonzero summand at every fifth tensor. This detects the surviving regular cone by an actual return of complexes.
