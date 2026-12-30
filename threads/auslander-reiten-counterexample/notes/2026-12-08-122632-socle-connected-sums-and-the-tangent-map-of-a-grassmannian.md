# Connected sums along the scalar socles give one periodic extension with a controlled symmetry

Date: 2026-12-08T12:07:00+09:00
Agent: OpenAI Codex, graded socle assignment.
Status: proved/agent for the homological calculations and symmetry. The connected-sum operation is the definition of Ananthnarayan, Avramov, and Moore.

Let k be any field and A_i, 1≤i≤n, n≥2, finite-dimensional associative augmented k-algebras with scalar augmentation N_i. Assume that REnd_(A_i)(N_i)=k, RHom_(A_i)(N_i,A_i)=kh_i in degree zero, and ah_i=h_ia=ε_i(a)h_i with ε_i(h_i)=0. The normalized single-sphere examples give these hypotheses over every field. Let P=A_1×_k⋯×_k A_n. Choose λ_i∈k×, put j=Σ_i λ_i h_i, and denote C=P/kj and its augmentation S. Then

    Ext*_C(S,S)=k[x], |x|=2,
    RHom_C(S,C)=(⊕_i kh_i)/kj in degree zero.

For two branches and j=h_1−h_2 the construction identifies the two socle elements; this is precisely the associative connected sum of A_1 and A_2 over k. The product first identifies their augmentations and sets mixed products equal to zero. The quotient then identifies their two socle elements. When A_1=A_2, swapping the branches negates the degree-two self-extension and fixes the common socle. Over characteristic different from two this gives an ordinary polynomial character equipped with a genuine sign involution, constructed without choosing any symmetry of the original example. It has a one-dimensional regular dual.

## The calculation

Write M=k over P. Its ordinary self algebra is k and

    H⁰ RHom_P(M,P)=⊕_i kh_i,
    H¹ RHom_P(M,P)=k^n/k·(1,…,1),      H^{≥2}=0.

Indeed the normalized augmented bar for P splits into alternating maximal blocks of a single augmentation ideal. Every nonempty such block has zero reduced cohomology because each A_i has self Yoneda algebra k. For regular coefficient A_i the same argument leaves RHom_(A_i)(N_i,A_i). Apply RHom_P(M,−) to the sequence P→⊕A_i→k^n/k, where the last arrow takes all augmentations modulo the diagonal. This is also the [ordinary fiber-product computation](2026-12-08-113442-the-regular-dual-of-an-augmented-fiber-product.md). The branch representatives of the degree-one classes are particularly simple. For t=(t_i) let f_t:ker(ε_P)→P send (a_i)↦(t_i a_i). It is right P-linear and is the connecting cochain obtained by lifting the vector of augmentations t to (t_i 1_{A_i})∈⊕ A_i. Coboundaries identify vectors differing by the diagonal.

In 0→kj→P→C→0 the ideal has the trivial action on both sides. Since M⊗ᴸ_P M=k by duality with its self bar, Z=M⊗ᴸ_P C has S in degree zero and kj⊗S in degree −1. Its truncation triangle is

    (kj⊗S)[1] → Z → S → (kj⊗S)[2].

RHom_C(Z,S)=RHom_P(M,M)=k. The connecting element identifies (kj)* with Ext²_C(S,S), and the long exact sequence says that its products generate each even extension isomorphically while all odd groups vanish.

Applying RHom_P(M,−) to the same coefficient sequence computes H⁰ RHom_P(M,C)=(⊕ kh_i)/kj and H¹ RHom_P(M,C)=k^n/k·1, with every higher group zero. The degree-zero regular socle over C is the same vector space, either by adjunction on ordinary modules or directly: if y ker ε_P⊂kj, then multiplying by an element supported on one branch gives zero because kj meets that branch trivially. Thus y annihilates ker ε_P on the right, so is an old socle element.

On applying RHom_C(−,C) to the truncation triangle, the map

    Ext¹_P(M,C) → Hom_k(kj,Hom_C(S,C))

is restriction of the corresponding cochain ker ε_P→C to kj. This is the restriction-to-Tor edge map: the two-term start ker ε_P→P of the augmented resolution embeds j in the kernel of (ker ε_P)⊗_P C→C, and this class represents Tor₁^P(M,C). Equivalently, for a projective replacement mapping onto ker ε_P, a lift of j in its first term is a cycle after reduction to C and evaluation by the cochain gives f_t(j). Choosing j as basis, the map is therefore

    k^n/k·1 → k^n/kλ,       (t_i) ↦ (λ_i t_i).

It is an isomorphism, since all λ_i are units. The long exact sequence gives Ext¹_C(S,C)=Ext²_C(S,C)=0, and all subsequent positive groups follow by the two-step recurrence, as RHom_P(M,C) has no cohomology there. This proves both formulas.

If n≥2 and all A_i are the same, a branch permutation preserving kj acts on Ext²_C(S,S) by the dual character of its action on kj and on the regular degree zero term by the quotient of the permutation representation by kj. In particular a transitive cyclic permutation with j a nontrivial eigenvector with all coordinates nonzero makes the Yoneda generator nontrivial but leaves an invariant socle line whenever the order of the group is invertible in k: the all-ones vector spans an invariant line complementary to kj. Even when the eigenvalue is 1, the degree-two generator exists in every characteristic. Over a finite field of characteristic two one may take three branches after the finite scalar extension adjoining a primitive cube root; weights are 1,ζ,ζ². This construction does not supply a regular-null signed polynomial character.

The characteristic-zero and odd-characteristic two-branch statements also have a quotient-space description. In the ordinary end-algebra realization the quotient of each regular summand is E=Λ(u), |u|=−1. Embed F=Λ(v) into E×E by v↦(u,−u), sending scalars diagonally. The homotopy pullback of B×B→E×E along F has cohomology only in degree zero, so is ordinary. Its residual quotient is F by the same regular-idempotent multiplication triangle as in the [pullback theorem](2026-12-08-114503-a-split-derived-quotient-and-symmetric-homological-quotients-of-all-odd-radical-ranks.md). The cokernel of F→E×E is a free F-module on a sign vector in degree zero. Its socle v has sign as well inside F, yielding the trivial regular dual over C. The elementary calculation above avoids this choice of exterior models.

## The tangent space of a Grassmannian determines every regular extension

For the canonical normalized inputs these Grassmannians already parametrize all extension algebras of the following kind. Write B_i=A_i/kh_i and D=B_1×_k⋯×_k B_n. The augmentation ideal of D is the direct sum of the idempotent ideals I_i=ker(B_i→k), with zero cross products. Its balanced square splits as the sum of I_i⊗_(B_i) I_i: for i≠j, write each element of I_i as a sum of products in I_i and move the second factors through the tensor product onto I_j, where they vanish. The diagonal balancing is precisely over B_i since D→B_i is onto. By [Quillen's universal central extension](2026-12-08-114503-quillens-universal-central-extension-of-the-augmentation-ideal-gives-the-counterexample.md), the canonical augmented algebra of D is exactly P. Its kernel is V=⊕kh_i. Any ordinary annihilator-central extension of the augmentation ideal of D with idempotent source receives a unique map from this universal balanced square. That map is surjective, because products of lifts span the idempotent source and all such products occur in its image. The kernel is then exactly a subspace W of V. Conversely every subspace is an ideal, and its corresponding source remains idempotent. Isomorphisms over the fixed D preserve W by uniqueness of the universal map. Unitizing gives precisely the algebras C_W below. Here the base D and its identified projection are part of the moduli problem.

For identical canonical branches with connected regular corner eBe, one can also recognize augmented isomorphisms that move the base. The centroid of the nonunital branch ideal U=Be⊗_(eBe)eB is precisely Z(eBe). Indeed a centroid operator f is determined by f(p)∈Z(pUp) for p=e⊗e and pUp=eBe: U=UpU, and f(upv)=u f(p)v. Conversely z∈Z(eBe) acts by b e⊗e b′↦b e z⊗e b′, which is balanced and commutes with multiplication. Thus this centroid has no nontrivial idempotents. The centroid of ⊕U_i is the product of the branch centroids, since every summand is spanned by its products and a centroid map preserves them. Its primitive idempotents recover exactly the branch projections. Hence augmented automorphisms of P are precisely independent branch automorphisms followed by permutations. Also P is the universal extension of each C_W: its central kernel is W, its augmentation ideal is idempotent, and (2) below identifies Tor₂^(C_W)(S,S) with W, so the surjective comparison from the universal extension has equal dimensions. It follows that C_W and C_(W′) are augmented isomorphic exactly when an available branch permutation and the actual scalars by which the branch automorphisms act on kh send W to W′. In particular the diagonal torus used to describe the linear map (1) below acts on the space of subspaces; identifying a torus element with an algebra automorphism requires the corresponding branch scalars to be available.

Identify the full marked socle of P with V=kⁿ via the h_i. For any subspace W⊂V put C_W=P/W, r=dim W, and write S for its scalar character. Let T=(G_m)^n/G_m act on the Grassmannian of r-planes in V by separately scaling the coordinates, modulo common scalars. The tangent map of its orbit through W is

    θ_W : kⁿ/k·1 → Hom_k(W,V/W),
    θ_W(t)(w) = (t_i w_i)_i mod W.                                         (1)

For example, over k[ε]/ε², applying diag(1+εt_i) to W changes the inclusion of w by ε times (1). The formula makes sense over a finite field through these infinitesimal motions.

Set E^j=Ext^j_(C_W)(S,C_W). Then

    Ext*_(C_W)(S,S)=T_k(W*), with W* in degree two,
    E⁰=V/W,         E¹=ker θ_W,        E²=coker θ_W,
    E^(q+2)=W*⊗E^q for q≥1.                                                (2)

The proof for a line applies in this generality without changing its edge map. From 0→W→P→C_W→0, get H⁰ RHom_P(M,C_W)=V/W, H¹ RHom_P(M,C_W)=kⁿ/k·1, and no higher groups. This also identifies E⁰ since C_W→S and P→S are the same character. The tensor truncation triangle now has W⊗S[1] on its left and connection S→W⊗S[2]. Adjunction into S identifies W* with Ext² and iterated precomposition freely generates all of its Yoneda algebra. Adjunction into C_W gives the exact sequence

    0 → E¹ → kⁿ/k·1 → Hom_k(W,V/W) → E² → 0

and isomorphisms in the remaining degrees in (2). The middle arrow evaluates a branch cochain on each w∈W, hence is precisely (1). This even works for W=0 and W=V.

The dimensions involve just the number of components of one representable matroid. Let a_i∈W* be the restriction of the ith coordinate. The column matroid is the dependence matroid of this labelled configuration: circuits are its minimally dependent subsets. Two labels are in the same component if a chain of circuits joins them; an isolated label, including a zero vector or a coloop, counts as a singleton component. Write c for the number of components. Then

    dim E¹=c−1,           dim E²=r(n−r)−n+c.

To see this, a diagonal t preserves W exactly when all coordinate restrictions are eigenvectors of a single endomorphism of W*, with eigenvalues t_i at the nonzero a_i. On a circuit the unique linear dependence has nonzero coefficients everywhere, so all eigenvalues there agree. Conversely the spans of the components lie in direct sum: otherwise subtract linear bases for these spans from a minimal cross-component dependence to obtain a circuit meeting different components. On these direct summands define the endomorphism by the corresponding scalars. At a zero vector the selected t_i is arbitrary. Thus the stabilizing diagonals are exactly the c componentwise constants. Their scalar subspace has dimension one.

In particular, for n≥2, every positive regular Ext vanishes if and only if W is a line with every coordinate nonzero or is a hyperplane whose defining covector has every coordinate nonzero. Indeed θ_W must be an isomorphism. The equality r(n−r)=n−1 gives r=1 or r=n−1, and the formula with c=1 in these cases is the displayed nonvanishing of coordinates. Equivalently W lies in one of the two open torus orbits. In the hyperplane case the algebra has scalar regular socle and free noncommutative self Yoneda algebra on n−1 degree-two generators. Choosing W=ker(sum) simply identifies all branch socles; this is the iterated connected sum, over every field.

As an example take r=2,n=4 and arrange the columns to be four distinct labelled lines in k². Their matroid is connected. The one-dimensional E² is the infinitesimal direction of the cross-ratio: with three of the four points of P¹ fixed at 0,1,∞ the remaining point varies in one parameter. E¹=0, dim E^(2m)=2^(m−1) for m≥1, and every odd positive group vanishes. The rank formulas themselves do not need four distinct k-points; three distinct column directions with one repeated already give a connected matroid over F₂, hence the same dimensions. The cross-ratio description apart from the repeated boundary case applies whenever four distinct points are available.

## The star quiver gives the same two obstruction groups

Let Q have one source and n leaves, with one arrow to each leaf. Define X_W by W at the source, k at every leaf, and the n coordinate maps W→k on its arrows. Then

    E¹ = End_Q(X_W)/k,                E² = Ext¹_Q(X_W,X_W).

Indeed its hereditary self-Hom complex is the two-term complex from End(W)⊕kⁿ to Hom(W,kⁿ) sending (f,t) to diag(t)i−i f, where i:W→kⁿ is the inclusion. One can obtain it either from the standard length-one projective resolution of a quiver representation or by writing the vertex maps and changes of splitting of a short exact self-extension. Since i is injective, quotienting the target by i End(W) identifies it with Hom(W,kⁿ/W). The common scalar acts trivially. The kernel and cokernel are thus exactly the two groups in (2). All positive regular Ext of the ordinary socle quotient vanish precisely when this explicit star-quiver representation is exceptional. In particular the generic four-line example has dimension vector (2,1,1,1,1), the minimal imaginary root of the affine four-subspace quiver D̃₄; its one self-extension is the same cross-ratio direction.

The equality of the positive regular vanishing criteria for W and its annihilator W^⊥ is also the central reflection of this quiver. At the central source the reflection functor replaces W by kⁿ/W, turns the arrows around and uses the coordinate inclusions into this quotient. Dualizing yields exactly X_(W^⊥). The constructions can be read directly off these linear maps.

## One integer controls every positive regular extension

For m a nonzero integer let A_ℤ be the finite free normalized sphere model, with primitive socle h, and set

    C_m=(A_ℤ×_ℤ A_ℤ)/ℤ(h_1+m h_2).

The displayed relation is primitive, so C_m is finite free. After base change to any commutative ring T, its scalar module S=T has self Yoneda algebra T[x], |x|=2, and regular Hom T in degree zero. Its positive regular Ext are two-periodic with

    Ext^(2j+1)(S,C_m⊗T)=ann_T(m),           Ext^(2j+2)(S,C_m⊗T)=T/mT,   j≥0.

Indeed W=T(1,m) is a free direct summand in T². Identify the quotient by W with T by (a,b)↦b−ma and the quotient by the diagonal with T by (u,v)↦v−u. In these coordinates θ is multiplication by m. All the preceding triangles and the two-row calculation apply over T: the branch normalized bars and regular computations are split on the underlying integral complexes by the established finite-free sphere model, and hence retain their conclusions after base change. In the block decomposition of the fiber-product bar, tensoring any positive augmented contractible branch block still gives a contractible summand. The coefficient exact sequences split on the underlying T-modules. The free rank-one group in the truncation triangle gives the identical two-step recurrence. In particular the positive integral regular Ext are ℤ/m in even degree and zero in odd degree. On a field fiber the positive groups vanish exactly in characteristics not dividing m, and are one-dimensional in every positive degree at the primes that divide m. Choosing a product of primes prescribes any finite exceptional set.

More generally choose λ=(1,m_1,…,m_t) with every m_i a nonzero integer and use n=t+1 branches. For the line W=Tλ the edge map is diag(λ):Tⁿ→Tⁿ on passage from the quotient by T·1 to the quotient by Tλ. The map on the two distinguished free lines is an isomorphism. The kernel and cokernel of θ therefore coincide with those of diag(λ). For this one integral C, every positive odd regular Ext after base change to T is ⊕_i ann_T(m_i), and every positive even one is ⊕_i T/m_iT. Every finite abelian group occurs as the full sequence of positive even regular extension groups over ℤ, with scalar self Yoneda algebra ℤ[x₂] and positive odd groups zero. The dual hyperplane W=ker(λ:Tⁿ→T) gives a free rank-one regular socle. Identifying W* with (Tⁿ)*/Tλ by the split dual sequence gives the identical diagonal map on the quotient in (1). Its first two positive groups are the same, and the successive two-step terms are tensored each time by the free rank-t module W*. Thus the integral group in positive even degree 2s is the prescribed finite abelian group repeated t^(s−1) times.

For an arbitrary saturated W⊂ℤⁿ let c₀ be the number of coordinate-matroid components over ℚ and c_p the number over F_p. Inclusions and quotient by W are split as abelian groups, hence define the integral Grassmannian map between finite free lattices, and its reduction is exactly θ_(W⊗F_p). The rank of its kernel over ℤ is c₀−1. Smith normal form gives

    dim_(F_p) tors(E²_ℤ)[p] = c_p−c₀.

Consequently torsion in the first even obstruction occurs precisely at the primes where the connected-component count increases. The represented matroid may lose bases without changing any fieldwise regular Ext dimension when its component count stays constant.

## References

H. Ananthnarayan, Luchezar L. Avramov, and W. Frank Moore, *Connected sums of Gorenstein local rings*, arXiv:1005.1304v2, `references/items/arxiv/1005.1304v2/source/arxiv-source.tex`, lines 557–585 for the diagonal-ideal quotient, 1002–1011 for the associative bimodule version, and 1016–1027 for its realization on the cohomology of oriented manifold connected sums. The homogeneous injections in the present example are 1↦h_1 and 1↦−h_2. The ring construction is theirs; the formula above for the regular and scalar Ext of these possibly noncommutative, nonlocal augmented algebras is the calculation here. The preprint is already filed in the local catalog; the corresponding Benson copy is in `[local literature archive: an/ananthnarayan-avramov-moore/connected-sums-of-Gorenstein-local-rings.pdf]`. The [other thread's commutative application](../../homological-implications/notes/2026-09-13-061034-tachikawa-for-all-short-commutative-gorenstein-algebras.md) uses their later general cohomology calculations for artinian Gorenstein local rings. [Exact preprint](https://arxiv.org/abs/1005.1304v2).

Graham Denham, *Toric and tropical compactifications of hyperplane complements*, arXiv:1306.3519v1, `references/items/arxiv/1306.3519v1/source/arxiv-source.tex`, lines 746–792, describes the torus action and proves the componentwise-constant stabilizer in Proposition 2.12 (label `prop:Gr_orbit`). This geometric result explains the dimension of the orbit; the identification of its differential with the two regular Ext groups is (1)–(2). The elementary proof above works directly over every field and includes zero columns. [Exact preprint](https://arxiv.org/abs/1306.3519v1).

I. N. Bernstein, I. M. Gel'fand, and V. A. Ponomarev, *Coxeter functors and Gabriel's theorem*, Russian Mathematical Surveys 28 (1973), 17–32, p. 21, give the cokernel construction of source reflection. Local Benson PDF `[local literature archive: be/bernstein-gelfand-ponomarev/Coxeter-functors-and-Gabriels-theorem.pdf]`, PDF p. 5, with the prepared derivative `references/derived/text/bernstein-gelfand-ponomarev-coxeter-gabriel.txt`, lines 195–217. The [other thread’s four-subspace algebra](../../fd-atlas-problem-resolution/notes/2026-11-20-222009-one-domestic-string-component-screen.md) uses the same star in an independent one-point-extension problem. [Published article](https://doi.org/10.1070/RM1973v028n02ABEH001526).
