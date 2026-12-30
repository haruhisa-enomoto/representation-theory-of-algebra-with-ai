# Factoring a prescribed map through a backward extension

Date: 2026-12-06T22:14:22+09:00

Agent: OpenAI Codex, lead. The fan discovery agent supplied the endomorphism bound on the resulting image.

Status: proved/agent, pending independent audit and owner check.

Let U and V be finite bricks over an algebraically closed field with Hom(V,U)=0. Let H=Hom(U,V) and let L⊆Ext¹(V,U) be the common kernel of all pullbacks and pushouts along H. Suppose m=dim L>0. For each prescribed f∈H there is a nonzero e∈L such that f=qai for an endomorphism a of its nonsplit middle term

    0 → U −i→ M_e −q→ V → 0.

To see this, choose representatives c_e linear in e and use the [extension matrix calculation](2026-12-06-212854-the-universal-backward-extension-annihilated-by-all-maps.md). For fixed f the linear commutator equations for x and y admit choices x_e and y_e linear in e, by solving on a basis. Their obstruction Q(e)=[x_e c_e−c_e y_e] belongs to L. It is a homogeneous quadratic polynomial map L→L. The condition for a lift is Q(e)∈ke. In coordinates, intersect the m quadrics Q_j(e)−t e_j=0 in projective m-space with coordinates [e:t]. The point [0:1] is isolated and simple, since the linear parts in the chart t=1 are the negatives of the coordinates. If it were the only point, the intersection would be proper and Bézout's theorem would give length 2^m>1. Thus there is a solution with e nonzero. This argument also applies in characteristic two.

Assume further that every nonzero map U→V is monic. For each nonzero prescribed f the factorization can be taken as a pair of proper monomorphisms U→B→V. Here B is a quotient of M_e, the induced B/U is a proper quotient of V, and the following bound holds:

    dim End(B) ≤ min(dim B, dim End(M_e)−1).

In particular B is a brick if the chosen lift has dim End(M_e)=2.

Indeed an endomorphism of M_e preserving iU is scalar. It acts by scalars on the two bricks, and nonsplitting makes the scalars equal. The difference factors through Hom(V,U)=0. For any nonzero u∈U, evaluation at i(u) is therefore injective on End(M_e). If an endomorphism kills i(u), its map from U to V must vanish by the monicity hypothesis, so it is scalar and vanishes.

Take an eigenvalue λ of a and put b=a−λ. For any nonzero u∈U we have i(u)∉im b. Otherwise, writing p for the minimal polynomial of b, the polynomial p(t)/t would annihilate i(u), since p(b)=0 and i(u)∈im b. Evaluation injectivity would force (p(t)/t)(b)=0, contrary to minimality. Thus q embeds B=im b into V. Its image is proper since equality would give a section of q. The map bi embeds U in B and qbi=f. If bi were surjective, b would give an epimorphism M_e→U. Such a map is zero on iU by nonsplitting and factors through Hom(V,U)=0. Finally b induces V↠B/biU, a proper quotient by the dimension inequality.

Write b=jp with p:M_e↠B and j:B↪M_e. The subspace j End(B) p of End(M_e) has dimension dim End(B) and excludes the identity since B is proper. Evaluation at i(u) maps it injectively into jB. This proves both bounds. The quotient B/biU, as a proper quotient of the brick V, has no maps to V. Consequently restriction along bi also injects Hom(B,V) into H.

Over the complex numbers the [diagonal specialization theorem](2026-12-06-205950-specializing-extension-morphisms-to-the-diagonal.md) supplies the hypothesis L≠0 in E-finite type when dim H≥2 exceeds dim Ext¹(V,V). The factorization keeps the original f. Taking a minimum-rank endomorphism instead gives a brick intermediate, but can change the map from U to V.
