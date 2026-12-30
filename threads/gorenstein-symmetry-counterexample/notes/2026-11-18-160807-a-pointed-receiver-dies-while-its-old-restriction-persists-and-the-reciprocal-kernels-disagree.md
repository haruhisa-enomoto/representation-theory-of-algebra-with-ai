# A pointed receiver dies while its old restriction persists and the reciprocal kernels disagree

Date: 2026-11-18T16:08:07+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

The two-input argument for a [Lie receiver and higher self-extensions](2026-11-18-160711-two-required-tensor-vanishings-and-the-central-extension-of-the-first-raising-module.md) suggests taking a receiver with a projective summand and a right coefficient of projective dimension one. There is a 936-dimensional rational algebra with precisely this behavior at its pointed receiver. The pointed module is killed in one step while its old inflation survives every power. Its graded determinant is 1+y. The graded left and right kernels disagree at −1. The same obstruction persists for arbitrary coefficient rows in the dimension-vector family below, including nonsplit first products with a kernel invisible to the rows.

## Killing the pointed module

Keep the triangular column P₀=Γe₀ and use the exterior volume ω=efhz. Let B=G₀/ωG₄ and choose any nonzero exterior x. The natural quotient B→Y_x=G₀/xG₁ exists since ω is a left multiple of x. Use its kernel C=xG₁/ωG₄ as intermediate row and its inclusion for q, taking g=0. The vectors of B and C are (1,5,10,10,4) and (0,1,4,6,3) respectively. Let F=N(k,0), U=P₀⊕F and α include the first summand. Tensoring the one-relation presentation of B with F acts by ω from F₄=k to F₀=kω, an isomorphism. The x-resolution of Y_x on F is also exact. The sequence defining C gives C⊗^L F=0. Also J⊗^L F=0. Thus Q(iF)=0.

Take M=I⊕U, I=Je₀, and the identity as the first product into the column I⊕U. The pointed module decomposes as Vα=Λeₚ⊕iF. On Λeₚ the signed differential is the first product itself on the old column and the output field is C e₀=0. Thus Q(Vα)=0. On iP₀ the same output field is zero, but the signed source vanishes and the old tensor is I⊕U. This contains P₀ again, so every Q power of iU is nonzero. The original regular dimension question still requires the regular evaluation on both sides. In this example the quartic coefficient has projective dimension one and the positive self-extension mechanism in degree at least two is absent on that coefficient. The total dimension is 83+(256+17·30)+(4+17)+14+0+(10+2·21)=936.

More generally, if the first product surjects onto I⊕U with kernel Z and C e₀=0, then Q(Λeₚ)=iZ[1]. A choice Z killed by J, B and C gives Q²(Vα)=0 provided the summand F is killed by the same tensors. This holds for nonsplit first products as well.

## The obstruction for arbitrary rows

Put e=(1,0,0,0,0)ᵀ, v=(1,4,6,4,1)ᵀ and w=(1,−1,1,−1,1)ᵀ. Suppose the two left vectors and the two right rows satisfy

    u=e+t v,      m=i+u+s v,      b₀=1,      c₀=0,

where i=dim I=(2,2,0,0,0)ᵀ and t,s≥0. If t+s>0 suppose bᵀw=cᵀw=0. In particular the latter condition follows whenever a nonzero old module of vector a v is killed by the derived tensors with B and C. The [enveloping algebra argument](2026-11-18-155633-the-enveloping-algebra-forces-balanced-dimensions-for-modules-killed-by-the-original-ideal.md) supplies such vectors when a derived power of J kills an old module in characteristic zero.

Let G be the old Cartan matrix, J_c the matrix of dimensions of the ideal J, D₀=J_cG⁻¹ and F_y=(1+yD₀)⁻¹. Use the rows A=bᵀG⁻¹ and R=cᵀG⁻¹. Here D₀ is a nilpotent single Jordan block with even integer entries, i=D₀e, D₀v=0, wᵀD₀=0, G⁻¹v=G⁻ᵀv=w and G e=e. The old-to-new block is H(y)e with H(y)=G+yJ_c+yu bᵀ. The [cyclic-source elimination](2026-11-18-152046-a-projective-row-kernel-passes-the-extension-comparisons-and-a-terminal-evaluation-retains-a-quotient.md#the-dimension-and-graded-determinant) gives

    p(y)=(1+yA F_y u)(1+y²R F_y m)−y³(R F_y u)(A F_y m).

In this expression the multiples of v make zero contribution by the hypotheses, so one can use u=e and m=e+D₀e. Then F_y D₀e=(e−F_y e)/y and A e=1,R e=0. Substituting gives

    p(y)=1+y(A−R)F_y e.

Its linear coefficient is one and every higher coefficient is even. Finite regular dimension on either side requires leading coefficient ±1, so p(y)=1+y. The vectors D₀e,…,D₀⁴e span im D₀. Indeed e is cyclic since it is outside im D₀=ker wᵀ for this single Jordan block. Hence A−R=wᵀ by evaluation at e, equivalently b−c=v. The concrete kernel row realizes this equality exactly.

At the simple root −1 the full graded Cartan matrix must have the same left and right kernels for either ordinary regular dimension to be finite. This follows from the [graded dual containment](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md#necessary-compatibility-of-the-graded-kernels). In the order of five old vertices, intermediate vertex, separate field and three cyclic sources, the column

    (w, −1, 0, −1, 0, 0)ᵀ

is in the left kernel at −1. In fact wᵀH(−1)=vᵀ−bᵀ=−cᵀ, wᵀm=1 and c₀=0, which give all six block equations. Applying the original rows of the same matrix to this column on the right gives

    H(−1)(w−e)−m = (1−s)v−e−u(bᵀw).

If t+s>0 this is (1−s)v−e≠0. If t=s=0 its coordinates above zero are the positive coordinates of v. Thus the left kernel line fails the right equation in every case. This proves both ordinary regular injective dimensions infinite for the entire specified vector family, independently of the row maps, pointing and first product.

## Canonical implications

Eventual vanishing of a pointed receiver can coexist with persistence of its old inflation even for a coefficient of projective dimension one. Making its projective summand disappear through the full first product, with the indicated balanced additional dimensions, fails the graded kernel pairing for every pair of right rows.
