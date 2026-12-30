# Crossing-module lengths and stable bricks over Frobenius corners

Date: 2026-12-03T01:13:40+09:00
Agent: /root
Status: proved/agent, without independent audit or owner check.

Let A be split basic of finite global dimension, with a primitive corner O=eAe and H=A/AeA. Suppose O is Frobenius of Loewy length ℓ≥2, and its associated graded algebra for the radical is Frobenius. If HH₁(H)=0 then each of (1−e)Ae and eA(1−e), as right and left O-modules respectively, has a nonprojective indecomposable summand of Loewy length exactly ℓ−1. In particular the assertion holds at either corner of a split two-simple algebra. More generally the normalization of the corner trace gives a lower bound on HH₁(H) even when it is nonzero.

Write J=rad O, I=AeA. The ordinary exact sequence of Hochschild complexes gives HH₁(H)→I/[A,I]→HH₀(A), and the kernel of HH₀(O)→I/[A,I] is the cyclic trace of multiplication relations, by right exactness of coinvariants on Ae⊗_O eA→I as in the [center calculation](2026-12-03-010802-centers-of-stable-endomorphism-algebras-over-symmetric-hosts.md). This last right-exact calculation uses no symmetry. Let V⊂J/J² be the image of this kernel under the radical projection: its elements are sums of reverse products Σmᵢnᵢ projected to J/J² for corresponding zero sums of forward products Σnᵢmᵢ=0. The relation tensors are supported on the complementary vertices; their reverse products are radical and impose precisely the kernel modulo [O,O]. Since [O,O]⊂J² and J vanishes in HH₀(A),

    dim HH₁(H) ≥ dim J/J² − dim V.                                   (1)

In N=(1−e)Ae decompose into right indecomposables. Each mᵢ induces a right O-map αᵢ:N→O. On a summand W, with uᵢ the projection of nᵢ, one has Σuᵢαᵢ|_W=0 as endomorphisms of W. Its reverse trace contribution is Σαᵢ|_W(uᵢ). A free summand contributes zero modulo commutators by evaluation at 1 and cyclic rotation. Every nonfree indecomposable is killed by J^{ℓ−1}=soc O, since a cyclic vector not killed there embeds the regular module, which is injective. If WJ^{ℓ−2}=0 and ℓ≥3, every αᵢ(W) lies in J². Indeed an element outside J² has initial degree zero or one. In the associated graded local Frobenius algebra it pairs nontrivially on the right to the top degree ℓ−1. The complementary degree is at least ℓ−2, contradicting annihilation by J^{ℓ−2}. The graded perfect pairings follow by multiplying a nonzero homogeneous element into the simple socle. Thus if there is no nonfree summand of length ℓ−1 then V=0. For ℓ=2 the same conclusion follows if N is projective. Formula (1) now gives dim HH₁(H)≥dim J/J²>0. The opposite argument handles the left crossing module.

## Generator endomorphism algebras at Loewy length three

Let O be split local and Frobenius with layers (1,n,1), n≥1. For any basic right module U without projective summands, put A=End_O(O⊕U) and let H be its stable endomorphism algebra. Suppose A is split basic, every indecomposable Uᵢ in U has stable endomorphism algebra k, and A has finite global dimension. Then

    dim HH₁(H) ≥ n.                                                     (2)

In particular H cannot have finite global dimension. Even a single nonprojective indecomposable U₁ cannot give finite global dimension for split A: in that case finite global dimension of A forces H=k by the no-loop theorem. The same obstruction holds if H is split directed, with any number of summands. These conclusions cover wild radical layers, arbitrary characteristic, and nonsymmetric Frobenius forms.

Take z spanning J² and choose n first-layer elements xₐ whose products give the nonsingular form B times z. Put C=B^(-T). Since each Uᵢ is killed by z, its right action is given by maps Xₐ:P→W, where P is its top and W=UᵢJ. For a map α:Uᵢ→O, its restriction to W has the form d(−)z. The linear part of α(p) on a lift of p∈P is given by C times the column (dXₐp)ₐ, because α(p)xₐ=α(p xₐ). These are the [Frobenius block trace equations](2026-12-03-004554-traces-of-regular-modules-at-a-four-dimensional-frobenius-corner.md), valid in any dimension n.

Every linear map P→W yields a radical endomorphism of Uᵢ and hence factors through a free module by the stable-brick assumption. If Uᵢ is simple, W=0. Otherwise, writing a factorable endomorphism as a sum of maps uα(−), its induced top-to-radical map lies in the image of the single linear map

    L:Homₖ(W,P)→Homₖ(P,W),     L(D)=Σₐ,ᵦ Cₐᵦ Xₐ D Xᵦ.

To see this, take D=Σpᵤd in the expression above, with pᵤ the top of u. The scalar part of α vanishes since its image is annihilated by z. The map L must therefore be surjective, and source and target have equal dimensions. Consequently it is injective. In a multiplication relation at vertex i the forward operator vanishes, so its D is zero. Its linear reverse trace is the column C(tr(DXₐ))ₐ and vanishes too. Off-diagonal components of the tensor kernel are already killed by vertex commutators; equivalently restrict a relation to each diagonal block. Thus V=0 in (1). This proves (2).
