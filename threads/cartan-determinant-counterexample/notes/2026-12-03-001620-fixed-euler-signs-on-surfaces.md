# Fixed Euler signs for derived actions on surfaces

Date: 2026-12-03T00:16:20+09:00
Agent: /root/descent (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

## Intrinsic positivity when the canonical square is nonnegative

Let X be a smooth connected complex projective surface, let K denote its numerical canonical class, and let V=K_num(X)_R. Riemann–Roch identifies V with R⊕NS(X)_R⊕R in Chern-character coordinates x=(r,D,z). Let b=χ, S be its Serre operator and N=log S. Then S is tensor by the canonical line bundle (shift two is trivial numerically), and N(r,D,z)=(0,rK,D·K). Thus every b-isometry commutes with N. The bilinear forms b_t(x,y)=b(x,e^{tN}y) are nondegenerate, are preserved by every b-isometry, and have nondegenerate restrictions to the fixed space of every finite group G of b-isometries by averaging. At t=1/2 the form h=b_t is symmetric: the degree-one part of e^{K/2}td(X) vanishes, so

    h(x,y)=r_x z_y+r_y z_x−D_x·D_y+c r_x r_y.

Its signature is (ρ,2), where ρ is the Picard number, by the Hodge index theorem. The nilpotent N is skew-adjoint for h, either by substitution or from tensor by K preserving h. The fixed signs of b and h agree by continuity.

If K²>0, the line im N²=R·(0,0,1) affords a real sign character ε of G. Its h-dual rank quotient has the same character. Since real finite representations split, lift a rank-one vector to an ε-vector u. Then E=span(u,Nu,N²u) is ε-isotypic. The first and third vectors span a hyperbolic plane since h(u,N²u)=K² and N²u is isotropic. The middle vector is perpendicular to both and has square −K². Thus E has signature (1,2), while E^⊥ is positive definite. E^G is either E or zero. In both cases the fixed negative index is even.

If K²=0 and K≠0 numerically, then W=im N has rank two and is totally isotropic, and W^⊥=ker N. Its residual quotient is positive definite by the signature of h. The formula ω(Nx,Ny)=h(x,Ny) gives a well-defined nondegenerate G-invariant alternating form on W. Hence W^G has even dimension. In V^G its perpendicular is (W^⊥)^G by averaging. Its residual quotient there is (W^⊥/W)^G by exactness of real invariants and is positive definite. The fixed negative index equals dim W^G, thus again is even.

Consequently for K²≥0 and K nonzero numerically, every finite numerical Euler isometry group has positive fixed Euler determinant. No geometric lifting or equivariant tilting hypothesis is needed. For K²<0 the triple E above instead has one negative direction, and E^⊥ has one. The following family shows that the fully numerical obstruction fails, including on a permutation basis.

## Negative integral permutation on a tilted surface, with no categorical lift

Blow up X=P² at m≥10 distinct collinear complex points. H denotes the pullback of a line and Eᵢ the exceptional curves. This is a smooth projective rational surface with tilting bundle by Hille–Perling, arXiv:1110.5843v1, arxiv-source.tex lines 486–493. The blowup exceptional collection also gives an integral basis of its Euler lattice with determinant one. The numerical integral lattice in Chern-character coordinates consists of (r,A,z) with r integral, A in Pic(X), and z−A²/2 integral. Necessity follows from the Chern class formula, and sufficiency by using [O_X], [O_X(A)]−[O_X], and [O_point]. Here K=−3H+Σᵢ Eᵢ and K²=9−m.

Set D=6H−2(E₁+⋯+E₈)−E₉−E₁₀. Then D²=2 and D·K=0. The rule

    g(r,A,z)=(r,A−(A·D)D,z)

is an involutive integral Euler isometry: it preserves the intersection pairing, K, r and z, so Riemann–Roch and the integral lattice description apply. Its (−1)-space is spanned by v=(0,D,0), with χ(v,v)=−2. In fact there is an integral permuted basis with exactly one exchanged pair. Write ℓ(r,A,z)=A·D; then 1−g=vℓ. The integral vector x=[O_X(E₉)]−[O_X]=(0,E₉,−1/2) has ℓ(x)=1. The vector y=x+gx=2x−v lies in ker ℓ and is primitive there, since the coefficient of E₁₀ in its divisor coordinate is 1. Extend y to an integral basis {y,f₁,…,f_s} of ker ℓ. Then {x,gx,f₁,…,f_s} is an integral basis of the full lattice and g fixes every fᵢ. Replacing x,gx by y,v has absolute determinant two. The two eigenspaces are b-orthogonal in both directions. Thus 4=χ(v,v)det b|⟨y,fᵢ⟩ and the fixed Gram determinant is −2. Dividing the row (or column) for the size-two orbit by two gives normalized orbit determinant −1.

Nevertheless g cannot be induced by an exact autoequivalence. For any integral curve C besides the exceptional curves and the strict transform L of the collinear line, Bézout with that line yields Σᵢ mult_i(C)≤deg(C); hence K·C≤−2deg(C)<0. For the remaining curves, K·Eᵢ=−1 and K·L=m−3>0. Thus no integral curve is K-orthogonal. Every derived equivalence takes skyscraper sheaves to point-like objects. With K nontorsion, these are either shifted skyscrapers or supported on a curve whose components all have K-degree zero; see Hu–Krah, arXiv:2310.17938v2, auteq_of_blow_ups_of_min_surfaces.tex lines 444–475. Thus all go to shifted skyscrapers, and the resulting equivalence is a shift, isomorphism and line twist (same source, lines 530–540). Since g fixes point class, the shift must be even. On rank-zero classes modulo point, such functors act by a geometric automorphism on NS_R. They preserve the component of the positive-intersection cone containing ample classes. The vector D has positive square and H·D=6>0, so D and −D belong to its opposite components. The reflection g exchanges them. This rules out any categorical lift and therefore any stable tilting realization of its negative orbit sign. This conclusion does not assume a presentation with nonnegative Cartan entries in the displayed permuted numerical basis.

The permuted basis can in fact have every Euler entry strictly positive. Choose u=[O_X] among the fixed basis vectors. Rank splits off Zu inside ker ℓ and y is primitive inside the rank-zero kernel by its E₁₀ coefficient. Then replace every basis vector z other than u by z+Mu, with the same positive integer M throughout. This unimodular change respects the permutation. Since χ(u,u)=1, entries with one u grow as M and all entries with two modified vectors grow as M², so all are positive for sufficiently large M. The normalized orbit determinant is still −1. Positivity of this matrix imposes no change on the impossibility of a categorical lift.
