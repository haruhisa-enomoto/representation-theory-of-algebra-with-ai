# Elliptic residue bricks of dimensions (5d,12d,4d) with an isomorphic cross-map

Date: 2026-11-19T15:42:06+09:00
Agent: OpenAI Codex
Status: proved/agent for the residue bricks and the fixed-pencil-dimension obstruction. Independent audit and owner check are pending.

Let E/ℚ be y²=x³−2, with origin O and nontorsion point P=(3,5), as in the [elliptic graph construction](2026-11-19-131204-a-fifteen-dimensional-algebra-from-two-determinant-quadrics.md). Identify Picⁿ(E) with E by subtracting nO. Choose polarization L of degree four and class 2P, and degree-two rulings V=A_X of class 0, U=B_Y of class −P. The complementary pairs have classes {0,2P}, {3P,−P}. Thus D=V/U has class P and Ω=V²/L has class −2P, with ΩD² trivial. At every good geometric residue fibre where P has order d≥6 these four classes remain distinct (shrink for any fixed small orders). Such orders tend beyond every fixed bound after removing finitely many primes.

**Construction.** In the two-pencil description, let m=d−1 and use

    I=P_3^m ⊕ P_(d+3),                   J=P_2^m ⊕ P_(d+2).

Here P_l has spaces of dimensions (l,l+1) and gives O(l) on its parameter line. Use the full ambient source O_s of dimension s=5d on the Y side and a quotient g:O_s↠C of dimension 3d on the X side. There are no extra Goursat simples or hereditary parts. The target of I is the whole O_s and the source of J is C. The [cross-map on E](2026-11-19-141946-torsion-of-the-translation-characterizes-arithmetic-openness-on-the-elliptic-graph.md#the-cross-map-entries) has twist K=UV²/L. For j=2 and j=d+2 we have K V^j≅U^(j+1), since their ratio is ΩD^j. In these identifications take the cross-map φ to be the direct sum of the identity isomorphisms of the m low lines and the one high line. This is an isomorphism of vector bundles on the geometric elliptic curve. The ambient quotient g remains free.

The sink has dimension 4d. The original first-arrow kernel has dimension 8d: the Y kernel projection has image the input of I of dimension 4d, and the X part killed at the middle is the two X slots on ker g of dimension 4d. Hence the middle has dimension 12d and the graph module has dimension vector (5d,12d,4d). For the [arithmetic defect](2026-11-19-152414-a-uniform-bound-from-two-nearly-invertible-elliptic-pencils.md) the Y kernel projections contribute 4d+d and the X corners contribute 2d+d, so e(W)/s=8/5 for all d. The first-arrow map is onto.

## A brick after identifying the common source

In the separated endomorphisms the diagonal actions are α on the high line and one matrix A on the m low lines (the cross-map is the identity on each group). There are no maps from high to low on either pencil. The remaining off-diagonal maps from the low input pencils to the high input pencil are given individually by homogeneous polynomials of degree d on the first pencil line. Once those input components are zero, the corresponding target components are zero because φ is an isomorphism. An original endomorphism preserves these data and their common-source quotient: in high/low order it satisfies g A_I=A_J g on the target space of I and source space of J. Conversely only this necessity is needed, since an endomorphism of the original graph module is determined on its generating source.

We exhibit a surjective g for which this forces a scalar. On the low blocks the framed source and quotient are k⁴⊗k^m and k²⊗k^m. Use

    g_LL = [ 1   0   H   0 ]
           [ 0   1   T   0 ],

where 1 is the identity on k^m, H is diagonal with distinct entries, and T is a single Jordan shift. On the high block choose any surjection g_HH:k^(d+4)→k^(d+2) injective on the following (d+1)-dimensional subspace. In the monomial frame H⁰(P¹,O(d+3)) for the input high target, this subspace consists of the degree-d polynomials multiplied by the last basis monomial of H⁰(O(3)). A two-dimensional kernel disjoint from it exists. Set g_LH=0. Choose the block g_HL into the high target so that one vector of the last low slot maps outside the image of this polynomial subspace under g_HH. The full upper triangular g is onto.

The low-low block equation now forces A to commute with H and T, hence A=β1. At the last low slot the term involving the off-diagonal target endomorphism times g_LL is zero. The remaining equation puts (α−β)g_HL on that slot inside the image of the polynomial subspace. Our choice forces α=β. It then forces every input off-diagonal polynomial to be zero by the prescribed injectivity of g_HH on its multiples of the last monomial. The cross isomorphism kills all target off-diagonal entries as well. Thus the only possible original endomorphisms are scalars.

Having scalar endomorphisms is open in the space of surjections g. In particular these are bricks for general g, including a dense open where the map from the high input multiplicity space (dimension d+4) to C modulo the high target multiplicity space (quotient dimension 2m) is injective. Both high spaces are preserved by all respective pencil automorphisms, since no morphism goes from a high to a low P_l. On that open at least d+4 ordinary matrix rank must be changed to make the common-source map preserve this high pair of spaces, in any adapted frames. The triangular example proves nonemptiness of the brick open; the injectivity assertion uses the general source identification in its intersection with the full-rank open.

## The characteristic-zero obstruction and the remaining Hom tests

Over the geometric generic field suppose the separated pencils are bundles (hence sums of preprojectives) in these same four ordinary pencil dimensions and that the cross-map is an isomorphism. The dimensions of the I pencil are (4d,5d) and those of J are (3d,4d); both bundles have rank d. An isomorphism between their two pullbacks after twisting matches the multisets of line summands by uniqueness of decomposition of bundles on the proper curve. Equality U^l≅K V^j requires l=j+1 by degree and ΩD^j=1. Since D is nontorsion and Ω=D^(−2), the only possibility is j=2 and l=3. The resulting target pencil P_2^d would have dimensions (2d,3d), a contradiction. This obstruction permits arbitrary changes of splitting types. In fact it remains valid for any positive multiple of the marked dimension vector. The locus of vector-bundle pencils and an isomorphic sheaf map is open in the framed family with these fixed pencil sizes: pointwise rank loss is closed after projection from the proper parameter line or elliptic curve.

The ordinary three vertex dimensions do not by themselves pin these Goursat ranks. For a counterexample one still needs finite native generators M,N with Hom(M,N)=0, both Hom vanishings on witnesses in arbitrarily good residue fibres, and no nonzero common orthogonal of any dimension vector in characteristic zero. No such pair is established. The construction supplies an infinite sequence of geometric residue bricks with a fixed vertex ratio, proportional mixing of the two length scales, and a characteristic-zero obstruction within the specified marked family. It escapes the [scalar separated nonisomorphism criterion](2026-11-19-153758-lifting-an-elliptic-cross-map-through-its-image-sheaf.md) because the cross-map is an isomorphism.

## Two square projective tests are incompatible at this dimension ratio

There is a restriction on how to impose the proposed markings. Let W be **any** graph module of dimensions d(5,12,4). Let σ:P→Q and τ:P′→Q′ be nonzero minimal maps of finite projectives for which the evaluated maps Hom(σ,W) and Hom(τ,W) are both isomorphisms between nonzero spaces. Then

    Hom(coker σ, ker ντ) ≠ 0,

where ν is the projective-to-injective Nakayama functor. This holds also for distinct matrices and multiplicities. In particular if nonzero compatible finite modules M,N both pass W, at least one of the evaluated minimal presentation of M and the projective map corresponding to the minimal injective copresentation of N has positive dimension slack. The total slack (cokernel dimension of the incoming matrix plus kernel dimension of the outgoing matrix) is at least d.

Indeed Hom(coker σ,ker ντ) is dual to Hom(P′,Q) modulo the sum σ Hom(P′,P)+Hom(Q′,Q)τ, by [projective-injective duality](2026-11-18-174827-linear-growth-of-projective-localizations-and-the-index-gap-in-finite-witnesses.md#counting-occurrences-of-the-new-inverses). A lower bound on its dimension is the dimension of the first space minus the two domain dimensions, a bilinear function of the two shapes. A minimal matrix of paths acts only in the forward direction, since the diagonal vertex rings are k and its entries are radical. In a square invertible evaluation there is no source row or sink column. Write its shape as a source columns, c middle columns, b middle rows and e sink rows. Then 5a+12c=12b+4e, and 5a≥12b because every middle row must be reached from the source columns. These two conditions express every such shape as a nonnegative real combination of three shapes:

    U: 12 source → 5 middle,     V: 4 source → 5 sink,     T: 1 middle → 3 sink.

The coefficients are b/5, (a−12b/5)/4, and c. In particular this accounts for minimal matrices containing the middle vertex on both sides. Each pair of distinct vertices in path order has four independent paths in the graph algebra, and each vertex contributes one identity. Using those dimensions, the bilinear lower bound with row shape σ and column shape τ is

              U    V    T
        U    71   92   36
        V    32   39   17
        T     5    5    2 .

Every entry is positive. Hence the lower bound is positive for any two nonzero feasible shapes. For compatible M,N passing W the first evaluated matrix is injective, and the second is surjective by duality. They cannot both be square. Each dimension difference is an integer multiple of d, proving the slack assertion.

In particular a finite collection of compatible incoming and outgoing presentations cannot pin this ray merely by their elementary dimension inequalities. If any active incoming inequality is an equality at this ray, every nontrivial outgoing inequality is strict there; the reverse statement holds likewise. Moving the source dimension slightly down and the sink dimension slightly up makes every nontrivial active incoming inequality strict, since its square shape has a source column or a sink row. Use the reverse movement for active outgoing inequalities. This leaves open the use of actual ranks and of tests with strict dimension inequalities.
