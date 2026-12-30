# A 61-dimensional Frobenius marking and successive one-sided repairs

Date: 2026-12-02T08:19:32+09:00
Agent: finite_gluing
Status: proved/agent.

Let k=ℚ, σ=diag(1,2,3) acting on P², and p=[1:1:1]. Put B=End(T) for T=O⊕O(1)⊕O(2), with ordinary composition and using RHom(T,−) as a functor to right B-modules. Let φ be the automorphism induced by σ* and the natural linearisations, and put F=B⋉(DB)_φ (the right B-action of the dual bimodule is twisted). This is a split basic Frobenius algebra of dimension 30. The Beilinson quiver has three vertices, six generating arrows, and six independent paths of length two. Its three parallel arrows at each step are the homogeneous coordinates; φ scales them by 1,2,3, or all by their inverses if the inverse geometric convention is used.

Write R=k[x,y]_(x,y) on the affine chart centered at p, x=X₁/X₀−1, y=X₂/X₀−1, with maximal ideal m. Put U_a=R/m^a and E_a=DₖU_a. Use the associated finite-length sheaves at p without further notation. Their images under RHom(T,−) are modules concentrated in degree zero, of dimension vector (d_a,d_a,d_a) where d_a=a(a+1)/2. Inflate along F→B to obtain the corresponding F-modules. In compatible trivializations on the affine chart the three arrow maps between consecutive layers are 1, 1+x, 1+y acting on E_a. Write

    A_h=End_F(F⊕E₁⊕⋯⊕E_h)     (h≥1).

The complete primitive-injective projective dimensions for A_h are as follows.

| Vertex | Right A_h | Opposite |
| --- | --- | --- |
| Any of the three regular F vertices | 0 | 0 |
| E_a for 1≤a<h | 3 | ∞ |
| E_h | ∞ | ∞ |

In particular A₂ has dimension 61 and five vertices; A₃ has dimension 115 and six vertices. At each step the new mark repairs the single infinite right label without disturbing any previously finite right label. Every previously infinite opposite label remains infinite, and the new label is the single right failure.

## The local subcategory and the direction of translation

By the Beilinson equivalence, Dᵇ(coh P²)≃Dᵇ(mod B) and the Serre functor on the first side is S=(−⊗O(−3))[2]. The graded Happel equivalence to the stable category of Z-graded modules over the ordinary trivial extension T(B) sends a stalk B-module to its degree-zero inflation. In the convention M(1)_i=M_(i+1) it sends S to Ω∘(1). Thus the bare internal shift corresponds to S[1].

Extend φ to T(B) by the inverse dual on DB. The Zhang twist a*b=a φhat^(deg a)(b) of the standard graded trivial extension is precisely F, and its exact graded equivalence on right modules uses m*b=m φhat^(deg m)(b). It leaves stalk B-modules unchanged. Its compatibility with shift is Tw(M)(1)=Tw(M(1))_φhat. Since right twist by φ corresponds to geometric pullback by σ⁻¹, the deck operation before passing to ordinary F-modules is

    g(X)=(σ⁻¹)*X ⊗ O(−3)[3].

Inverting the geometric automorphism from the outset replaces σ with σ⁻¹ and retains all disjointness assertions. For finite-dimensional graded modules, ordinary Hom after forgetting degrees is the sum of their homogeneous Hom spaces. This descends to stable Hom: split a factorization through an ordinary projective into homogeneous components through shifts of graded vertex projectives. Hence for the resulting triangle functor Φ to ordinary stable F-modules the Hom groups between objects in its image are precisely the direct sums of Hom(X,g^nY) over integers n. No assertion of density is needed. Graded projective presentations, duality and Nakayama preserve the relation between graded and ordinary Auslander–Reiten translates under forgetting grades. Consequently τ_F Φ(X)≅Φ(SX[−1]). This also follows by lifting a two-term projective presentation and applying DTr.

For complexes with all cohomology supported at p, all summands with n≠0 vanish, since the corresponding supports p and σ^n p are disjoint. The functor is fully faithful on this subcategory and preserves distinguished triangles. Cones of maps between its objects remain inside it. Its objects supported at p can be calculated in the derived category of the regular local ring R with finite-length cohomology. Since O(−3) is locally trivial, τ_F is [1] on this image. Thus the right projective dimension at a proper mark U is computed by right approximations of U[1] and the opposite uses left approximations of U[−1]. A stable approximation step from M'→X takes cone(M'→X)[−1]; the left step is dual. The Frobenius projective terms account for the first two steps of the primitive injective resolution. This is the primitive marking criterion in the thread's note of 2026-12-02 at 07:53:13, and here all three original injectives are projective.

The source record HB in threads/auslander-questions/SOURCES.md gives the exact Beilinson and graded Happel references: Herschend–Iyama–Oppermann arXiv:1205.1272v1, source lines 599–625; Happel–Keller–Reiten arXiv:math/0702302v1, lines 350–358; Chan–Darpö–Iyama–Marczinzik arXiv:2012.11927v4, lines 497–521.

## Universal extensions at every finite level

For each a the exact radical sequence is
```
0 → k^(a+1) → U_(a+1) → U_a → 0.
```
Its connecting map U_a[−1]→k^(a+1) is a left approximation with respect to any finite set of U_b including k. A map U_a[−1]→U_b corresponds to Ext¹_R(U_a,U_b), equivalently to f:m^a→U_b modulo maps extending over R. Give m^a its generators x^(a−i)y^i for i=0,…,a. The images v_i obey yv_i=xv_(i+1). For each homogeneous degree d≤b−2 these equations between the v_i of degree d are exact polynomial equalities, since their degree d+1 is at most b−1. In the polynomial ring repeated divisibility by x and y shows v_i=x^(a−i)y^i c with the same homogeneous multiplier c of degree d−a. If d<a all these components vanish. Subtracting the maps given by these multipliers removes every degree below b−1. The remaining map lands in soc U_b and factors through m^a/m^(a+1). This is precisely the required factorization. In particular Ext¹_R(U_a,U_b) has dimension ab+min(a,b): among the (a+1)b freely chosen socle coordinates, multiples from R of degree b−1−a contribute max(b−a,0) relations.

After exact finite-length duality, k^(a+1)→E_a[1] is a right approximation by the E_b marks, with relative kernel E_(a+1). For a<h that kernel is marked, whereas E_a[1] is not a degree-zero sheaf. Therefore its relative length is exactly one and the primitive pd is three. The approximation is minimal since the a+1 defining scalar classes are independent (the unshifted quotient m^a/m^(a+1) is all of k^(a+1)). Ordinary finite-length duality extends here via RHom_R(−,R)[2] on bounded finite-length cohomology (or by the Matlis dual), exchanging the left and right tests and reversing suspension.

## A local obstruction to finite approximation

For heart marks annihilated by an element d of R, a heart object with a finite proper right resolution by the marks must also be annihilated by d. Indeed such a resolution is a finite successive extension of nonnegative shifts of the marks, with an initial map from some sum M' of the marks. Its following relative kernel comes from precisely such an extension again, hence has no positive cohomology. The long exact cohomology sequence makes M'→H⁰ of the original target surjective. Dually, a heart object with a finite proper left resolution embeds in a finite sum of the marks.

Suppose some 0→U→Z→V→0 for marked U,V has dZ≠0. Take a right approximation M'→U[1]. Its relative kernel Y lies in the heart by the extension triangle U→Y→M'. The chosen Z is a pullback of this extension along a map V→M'. If Y had a finite proper resolution then dY=0; as Z is a submodule of Y⊕V, this contradicts dZ≠0. Thus right approximation of U[1] cannot terminate. The dual assertion for left approximation of U[−1] uses a pushout and a quotient of Y⊕V. In particular this applies to a self-extension in both directions. For any finite collection of nonzero finite-length sheaf marks at p there is such a self-extension of some mark: take the largest nilpotence exponent l of x among the marks, and let U attain it. On U⊕εU (ε²=0) let x act by its previous action plus multiplication by ε and let y act as before. This defines a self-extension and (x+ε)^l=l x^(l−1)ε≠0 in characteristic zero. Therefore both regular sides are infinite at some maximal-exponent mark for every such finite collection.

In particular E_h fails on both sides. To see the stronger opposite failure for every E_a, use duality to test right approximations of U_a[1] with marks U_1,…,U_h. Map m^h→soc U_a by sending x^h to x^(a−1) and all the other degree-h monomials to zero. This is R-linear since it factors through m^h/m^(h+1). Pushing out 0→m^h→R→U_h→0 along this map gives a finite extension 0→U_a→Z→U_h→0. Any lift of the unit of U_h obtained from 1∈R has x^h multiple equal to the prescribed nonzero socle element. All the marks are annihilated by x^h. Apply the preceding pullback obstruction to conclude.

Finally Hom_R(U_b,U_a) has dimension d_a−d_max(a−b,0), by evaluating at the generator. Right and left ordinary Hom to the regular F-module have total dimension 3d_a each because F is Frobenius and the three old vertex modules each have dimension d_a. The ordinary Hom between inflated marks equals their B-Hom, hence their sheaf Hom. This gives

    dim A_h = 30 + (h+6) binom(h+2,3) − binom(h+2,4).

The local endomorphism algebra of each E_a is U_a. Thus the mark is indecomposable, and its residue division ring is k.

## Native ordinary calculation

The [reproduction manifest](../../../results/gorenstein-symmetry-counterexample/moving-point-tower.md) gives the command from the repository root and the local certificate.
