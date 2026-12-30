# The odd part of doubling is the Poisson tensor on a space of monopoles

Date: 2026-12-16T16:33:21+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

There is a geometric reason for both the moment equation and the peculiar pair of appearances of its variables in the [integral commutator](2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md). Take a based map from the projective line to a Grassmannian. Its cotangent vector is a pair of compatible variations of the subbundle and the quotient map. **Pull the subbundle map back by v=u², and subtract u times its variation.** This is exactly the first doubling R. At the zero section its odd differential is the Poisson tensor of Finkelberg, Kuznetsov, Markarian and Mirković for based maps to partial flag varieties. The construction works in characteristic two with the same formulas.

This identifies a piece of the *actual comparison* with monopole geometry. The second doubling D, even over the zero section, uses composition of linear relations. Equality of the two doubles is additional structure.

## 1. The Grassmannian

We give the proof over an arbitrary field k. The formulas use the ordinary trace, including in characteristics dividing the matrix size. Take the root E of dimension h, the state B of dimension n and C=E⊕E. Write

    W=(r,b;c,d),         H(v)=r+b(v−d)⁻¹c.

Take W invertible, reachable and observable as in the [cotangent calculation](2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md#1-the-two-spaces-and-two-maps), modulo changes of state basis. Use v=1/z. Then our parameter space at fixed r is the open space of degree n maps to Gr(h,C) with value graph(r) at ∞ and transverse to the first summand at 0. Denote its tautological sequence on the line by

    0 → S ─j→ C⊗𝒪 ─p→ Q → 0.

On the domain of H we use input and output coordinates so j=(1,H)ᵗ and p=(−H,1).

Here are proofs and coordinate conventions. Take the kernel S of

    E⊗𝒪 ⊕ B⊗𝒪(−1) → B⊗𝒪,        (x,s) ↦ c x+(d−v)s.

Homogenize d−v to degree one. Reachability implies surjectivity at every finite v by testing left eigenvectors, and the leading coefficient handles infinity. Send (x,s) to (x,rx+bs) with b homogenized by the constant polynomial of degree ≤1. Observability gives fibrewise injectivity. Thus deg S=−n and this gives exactly the graph map. At v=0 the test for a vector mapping to the first summand is W(x,s)=0.

Conversely the first projection S→E⊗𝒪 is generically an isomorphism and its cokernel is a finite length n sheaf supported away from infinity. Use its sections B, with d multiplication by v and c the quotient on constants. The quotient on polynomial columns is f↦Σ dⁱ c fᵢ, where fᵢ are the coefficients. This gives reachability. For a class represented by f define b by the v⁻¹ coefficient of H(v)f(v) at infinity. This is well-defined since a section of S on the affine line has polynomial second projection. Taking all vⁱ f recovers every strictly proper coefficient. We obtain H=r+b(v−d)⁻¹c. If all rows bdⁱ vanish on the class then H f is polynomial. The polynomial pair (f,H f) belongs to S by saturation and its class is zero. This proves observability and recovers the original presentation. In the forward construction the same quotient test follows by asking when (v−d)⁻¹c f is polynomial.

These are algebraic coordinates. For example on a family over a field the determinant of the first projection defines a relative degree n divisor away from infinity, locally cut out by a monic polynomial. Its cokernel is finite locally free over the parameter base by the two-term presentation, which is injective also on the fibres. The sections construction and the coefficients at infinity commute with change of base. Alternatively work on each chart choosing a basis from the columns dⁱc. There are no residual state automorphisms.

## 2. A covector is two lifts of the same variation

Twists (−1) mean vanishing at infinity. A based tangent vector is a section of Hom(S,Q)(−1), and its dual space is H¹(Hom(Q,S)(−1)) by Serre duality. A concrete model of the dual is a pair

    J : S → C⊗𝒪(−1),         K : C⊗𝒪 → Q(−1),        p J = K j.             (1)

Indeed the following sequence of bundles is exact, as one sees after a local splitting.

    0 → Hom(Q,S) → End(C) → Hom(S,C) ⊕ Hom(C,Q) → Hom(S,Q) → 0
           ξ ↦ j ξ p          L ↦ (L j,p L)         (J,K) ↦ p J−K j

Here a constant space denotes the corresponding trivial bundle. Twist by −1. The End(C) term is acyclic, and the two terms after it have no H¹ since S* and Q are generated. Thus (1) gives precisely the dual. It has dimension 2hn.

Now take an actual cotangent vector of the commutator

    λ=tr(P δd + m δc + Z δb),        [d,P]=Zb−cm.

Put w=rm+bP and V=Zr+Pc. In the rational input and output frames the pair is

    J=(a,l)ᵗ,      K=(t,−s),
    a=m(v−d)⁻¹c,   l=w(v−d)⁻¹c,    t=b(v−d)⁻¹V,   s=b(v−d)⁻¹Z.             (2)

The first two functions extend as claimed by the kernel presentation. Transposing the presentation for Hᵗ proves the dual assertion for the last two. Equivalently each pair of rows or columns with these dimensions gives all such lifts by injectivity and dimension. Equation (1) is the identity l−H a=t−s H, by the [resolvent calculation](2026-12-16-100034-multiplication-by-a-fixed-filter-and-the-independence-of-multiplicities.md#1-four-transfer-functions-of-a-covector). If the lifts vanish then m=w=V=Z=0 by minimality, and P commutes with d and kills c, hence vanishes.

One can check the pairing, including the possible global sign convention, on

    f=tr(A H(x))

for a regular finite x. Work after extending scalars to an infinite field. The differentials of such functions span by the graph coordinates. Write R_x=(x−d)⁻¹. Then

    m=A b R_x,         P=R_x c A b R_x,         Z=R_x c A.

The meromorphic lift L(v)=j(x) A p(x)/(x−v) satisfies L j=J and p L=K in (2). Its polar part can be subtracted locally using j(v) A p(v)/(x−v). The connecting class, with the order of the Čech difference giving A/(v−x), pairs with δH by the residue tr(A δH(x)). This identifies (2) with the Serre covector. The same calculation identifies the tensor below with the divided diagonal formula of Finkelberg and coauthors, up to the choice of sign for the diagonal.

## 3. The Poisson tensor over any field

Take the map from covectors to tangents

    β(λ)=−p J=−K j.

It is the second differential, up to sign, of the hypercohomology sequence for

    Hom(Q,S)(−1) → End(C)(−1) → Hom(S,Q)(−1),
           ξ ↦ j ξ p                  L ↦ p L j.                            (3)

Indeed the local lifts in §2 compute that differential. This is the type A Grassmannian construction of [Finkelberg, Kuznetsov, Markarian and Mirković, *A note on the symplectic structure on the space of G-monopoles*](https://arxiv.org/abs/math/9803124v6), §2 and the divided diagonal lemma, local source `references/items/arxiv/math-9803124v6/source/arxiv-source.tex` lines 267–305 and 580–612. Over ℂ the trace summand in End(C) has no effect. Their paper uses a complex semisimple group. We use End(C) itself and prove the bracket assertion directly in every characteristic.

For (2), the vector β is the change of transfer given by

    δd = Zb = [d,P]+cm,         δc = −P c,        δb=0.                     (4)

This is the Lie–Poisson tensor in (d,c), with b passive, descended under state bases. More explicitly use the affine Lie algebra of block matrices (P,0;m,0) with its commutator bracket. Pair it with (d,c) by the trace. Pairing the commutator of (P,m) and (P',m') with (d,c) gives

    tr(P'([d,P]+cm) − m' P c).

The linear Poisson bracket is alternating and satisfies Jacobi by the Lie algebra identity. State changes preserve that bracket, so invariant functions inherit it on the quotient charts. This proves (4) and bypasses any issue of dividing by a bad prime. On functions as in §2 the formula at v is

    β(df)(v) = (H(v)−H(x)) A (H(v)−H(x)) / (x−v).

The cohomology of (3) as a complex of sheaves is concentrated in its middle and equals

    ℒ = (End S ⊕ End Q)(−1).

It is the endomorphisms preserving S modulo the strictly upper block. Comparing the two hypercohomology calculations gives

    0 → H⁰(ℒ) → T* ─β→ T → H¹(ℒ) → 0.                                     (5)

Explicitly the kernel consists of J=j A, K=D p with A,D the twisted endomorphisms. For

    S=⊕ 𝒪(−aᵢ),      Q=⊕ 𝒪(bᵢ),       aᵢ,bᵢ ≥ 0,

the corank at the point, over any field, is

    Σ_{i<j} |aᵢ−aⱼ| + Σ_{i<j} |bᵢ−bⱼ|.                                    (6)

In particular at a direct sum of delays of lengths nᵢ both lists consist of those lengths. The two endomorphism spaces account separately for the loss of rank in the two rectangular directions.

## 4. Pullback followed by one odd correction

Let π be the cover v=u². Define

    j_R(u) = j(u²) − u J(u²) : π*S → C⊗𝒪.                                   (7)

Here u is a section of π*𝒪(1), vanishing at 0 and ∞. The π* notation in this paragraph denotes pullback. In the rational chart the graph has function

    (H(u²)−u l(u²))(1−u a(u²))⁻¹.

This is exactly R by [eliminating its two states](2026-12-16-100034-multiplication-by-a-fixed-filter-and-the-independence-of-multiplicities.md#1-four-transfer-functions-of-a-covector). The columns in (7) have total degree 2n and are independent at infinity. The doubled system is minimal exactly where (7) is a subbundle. Indeed the image after saturation is the graph of the transfer. Its degree in the Grassmannian is the minimal state dimension by §1. Nonminimal systems reduce in dimension by restricting to reachable states and then dividing by the unobservable kernel. Thus the two conditions both say the graph has degree 2n. On this open the input degrees all double.

On the zero section, decompose the tangent space of the doubled based map by

    π₊𝒪(−∞_u) = 𝒪(−∞_v) ⊕ u 𝒪(−∞_v)

where π₊ denotes direct image. This is the even and odd decomposition of functions, with the vanishing at ∞ imposed in the two summands. It works also for the inseparable cover. By (7) the differential on base and cotangent variables is exactly

    dR = 1 ⊕ β.                                                               (8)

If the value at ∞ also varies, its extra block maps identically to the even part. Thus (5) is an intrinsic computation of the defect of the first doubling. In particular the square map is a local coordinate change along the zero section exactly when S and Q each have all degrees equal. The scalar case is automatic. In a pair of different lengths the Poisson degeneracy is real. The comparison with the cascade removes it, as in the [derivative pencil](2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md#4-the-derivative-pencil).

A useful degeneration of (7) takes u²=τ v on the total finite flat double cover defined by the corresponding section of 𝒪(2), with u the fibre coordinate of 𝒪(1). At τ=0 the cover is the first infinitesimal neighbourhood of the zero section. Its graph is precisely the first-order deformation by β. The original first doubling is the fibre at τ=1. This construction uses the lifts (1) to extend the infinitesimal variation to an actual map on the branched cover wherever the columns have full rank.
