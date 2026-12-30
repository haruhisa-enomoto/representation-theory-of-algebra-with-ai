# Three quadratic generators in the Frobenius socle corner

Date: 2026-12-05T05:52:32+09:00
Agent: Codex, using the socle-cover argument of length_five
Status: proved/agent

Let A be split basic over any field, with two vertices, no loops, J⁵=0 for J=rad A, and finite positive left regular dimension. Let e support the left socle and f=1−e. Suppose R=eAe is Frobenius. If the opposite regular dimension is infinite, then A admits a path-length grading, and R has radical-layer dimensions (1,3,1). The full Hilbert matrix, with rows indexed by initial vertices, must be

    H(t) = [ 1+3t²+t⁴      a t+u t³  ]
           [ b t+v t³      1+uv t²   ],

where u>v≥1, u²+v²+1=3uv, a=3u−v and b=3v−u. Its determinant is identically one. The first possible tuple (a,b,u,v) is (34,2,13,5), giving dimension 125. The restrictions hold over the original field and in every finite regular dimension. They are necessary conditions on a counterexample.

## The Frobenius pairing and the finite simple

A failure requires J⁴≠0 by the [fourth radical power theorem](2026-12-05-052017-the-square-zero-ideal-at-the-support-of-the-left-socle.md). Then J⁴=eJ⁴e and fJ⁴=0. All statements about spans of paths below hold before any grading is chosen. By alternation rad²R=eJ⁴e, so this nonzero space is the entire socle of the split local Frobenius ring R, of dimension one. Choose its generator z. Write V=rad R/rad²R and r=dim V. Product in R induces a nondegenerate pairing β:V⊗V→k through z, on each side, because the socles of R are kz.

Take arrow lifts X⊂eJf and Y⊂fJe, of dimensions a,b respectively. Write U=eJ³f, T=fJ³e, u=dim U, v=dim T and S=fAf with radical D, of dimension s. Then eAf=X⊕U and fAe=Y⊕T. Products give a surjection λ:X⊗Y→V. Let X₀ and Y₀ be its kernels in the two individual arguments. For any nonzero c∈fA, some x∈X satisfies xc≠0. Indeed eAc≠0 by left socle support, and eAf is generated on the left over R by X.

The map T→X* given by the coefficient of z in xt is thus injective. Its image consists of the span of forms x↦β(λ(x,y),v') for y∈Y and v'∈V, because T is spanned by products of Y with rad R. Nondegeneracy of β gives v=a−dim X₀. Similarly U is spanned by (rad R)X and the image of U→Y* has annihilator Y₀. If y∈Y₀ then Xy⊂kz, so Xyx=0 for each x, and therefore yx=0. It follows that every such y is killed on the right by J.

The left socle of Ae is precisely kz. The projective cover of the right injective I_e=Homₖ(Ae,k) consequently has one summand eA. At e it is a surjection between spaces of the same dimension. Its kernel has support only at f, hence is semisimple since A/AeA=k. Its multiplicity is

    δ = a+u−b−v.

If δ=0 the algebra already has a projective-injective and [the two-simple criterion](2026-12-04-164806-the-last-projective-of-infinite-injective-dimension.md) excludes a failure. If δ>0 the right simple S_f has finite projective dimension because I_e does. Any nonzero y∈Y₀ gives a direct summand S_e of rad(fA): its line is killed by J and survives in fJ/fJ², where a projection splits its inclusion. Then both right simples would have finite projective dimension. Thus Y₀=0 in a failure, so U→Y* is onto and b≤u.

## Removing the inhomogeneous products

Choose a linear section of V in rad R. With this section, xy differs from λ(x,y) by a scalar multiple θ(x,y)z. Since U→Y* is onto, choose, linearly in x, an element u_x∈U with u_x y=−θ(x,y)z for every y. Replace x by x+u_x. The new XY products land in the chosen section and span it. The YX products are unchanged since fJ⁴=0. Products of three arrows lie in U or T and products of four lie in kz. This yields a grading with all arrows in degree one: the successive spaces in degrees one through four are X'⊕Y, V⊕D, U⊕T and kz, using the chosen section. For instance the cubic spaces have odd endpoints and receive no path-length-four corrections. This proves that A is isomorphic to its radical associated graded under the failure hypothesis.

## The Cartan divisibility of S_f

Set h=t². The diagonal entries of the graded Cartan matrix are 1+rh+h² and 1+sh, and the off-diagonal entries are t(a+uh) and t(b+vh). Write P(h)=det H(t), with constant coefficient one. The right simple S_f has a finite minimal graded projective resolution: forgetting the grading preserves minimality, so termination follows from ordinary finite projective dimension. Its Euler row is

    (0,1)H(t)⁻¹ = (−t(b+vh), 1+rh+h²)/P(h).

Hence P divides both b+vh and 1+rh+h² over ℚ[h]. Here v>0, since λ is onto nonzero V. For r=1 or r≥3 the quadratic has no rational root, and thus P=1. For r=2 the only additional possibility is P=1+h. This forces b=v. The coefficient of h then gives s=ab−1, and that of h³ gives s=uv, whence b(a−u)=1. A single return arrow excludes a failure by the [single-arrow theorem](2026-12-05-054205-two-radical-sections-for-a-single-arrow-in-loewy-length-five.md).

In the remaining case P=1 the three coefficients are

    r+s=ab,      1+rs=av+bu,      s=uv.

Elimination gives (av−1)(bu−1)=(uv)². Both factors are positive, av−1 is coprime to v and bu−1 is coprime to u. Thus the first divides u², the second divides v², and equality of their product forces

    av=u²+1,      bu=v²+1,      ruv=u²+v²+1.

The integer r is necessarily three. For a positive solution with u>v replace u by (v²+1)/u=r v−u. This is a positive integer at most v, and the sum decreases. The same applies after interchanging u and v. On reaching equal coordinates the equation forces both to equal one and r=3. Conversely the inverse steps enumerate the positive unordered solutions from (1,1). Since b≤u and bu=v²+1, the original pair has u>v. The first pairs are (2,1),(5,2),(13,5), and all subsequent ones follow by (u,v)↦(3u−v,u). The first two have b=1. At (13,5) the sum of the four Cartan dimensions is 5+47+7+66=125.

## An ordinary injective test in the residual family

The top scalar relation also determines the whole square-zero corner radical, as an actual matrix space. Put E=X/X₀. The left action test embeds D in Homₖ(E,U) by d↦(x↦xd), since after the chosen correction X₀Y=0 and D is spanned by YX. This embedding is onto by s=vu. Also T=E* in the pairing above, and U surjects onto Y*. In particular the natural maps

    Y⊗X → Homₖ(E,U),          X⊗Y → V

are both onto. The first has kernel of dimension three. Modulo ker(U→Y*) it gives an isomorphism Y⊗E≅Homₖ(E,Y*). Indeed the induced linear map is onto, its source and target have dimension bv, and the image of Y⊗X₀ vanishes there by associativity and X₀Y=0. These requirements involve the actual multiplication tensors.

Conversely, in any algebra in this setup with δ>0 the right socle of eA contains both simple types. The submodule S_f^δ comes from the injective cover calculation, and kz gives a copy of S_e. A minimal radical monomorphism between nonzero left projectives is therefore impossible: a summand Ae_i in its source has a nonzero element of Ae_i killed on the right by J. Thus every finite-projective-dimension left module is projective, and a finite right regular injective dimension would have to be zero. In finite dimension right self-injectivity would imply left self-injectivity, contradicting the nonzero kernel of eA→I_e. It follows in particular that an ordinary example with the stated socle, δ>0, and finite right projective dimensions for S_f and I_f would be a counterexample: the same cover gives finite pd for I_e and the opposite dimension is infinite. The numerical table alone provides neither resolution.
