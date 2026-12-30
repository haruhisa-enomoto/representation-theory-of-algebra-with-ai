# Quadratic evaluations force a small last-cut submodule in the outgoing generator

Date: 2026-11-19T19:16:05+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Suppose rational compatible M,N pass residue modules of dimensions d(5,12,4) on arbitrarily good fibres and admit no nonzero finite common orthogonal. Then N contains, over ℚ and supported on the last two vertices, at least one of the following modules:

- the middle simple or the sink injective of the last cut, of dimensions (1,0) and (4,1) there;
- the trace-zero module of dimensions (15,4);
- one of the three types below of dimensions (26,7), (33,9), (36,10), with a choice of a two-, three- or four-dimensional space of linear forms in the fixed arrow coordinates.

In particular the bound for the total dimension of this submodule is 46, independent of the generators. Any proposed incoming partner must have zero Hom into the embedded module. The assertion only uses the residue dimension vector. The examples at the end concern the actual matched blocks.

### The modules

Let V be the space of last arrows and L=V*. For nonzero F⊆L, let D_F=L F⊆Sym²L be the span of products. Define J(F) with sink D_F* and middle the span in L⊗D_F* of

    ker(v:L→k) ⊗ ev_v|D_F,       0≠v∈V.

The last arrows are evaluations in the L factor. Changing coordinates transports the entire construction. The annihilator of the middle consists of the polynomial vectors v↦h(v)v for h∈F. Indeed a tensor in V⊗D_F is a quadratic polynomial vector g(v). It annihilates the displayed generators exactly when g(v) is proportional to v for general v. The polynomial identities v_i g_j=v_j g_i imply g_i=v_i h for a single linear form h. In coordinates adapted to F, the quadrics in D_F are exactly those restricting to zero on the annihilator of F. Thus Lh⊆D_F exactly when h∈F, also when F=L. If f=dim F, then dim D_F=10−(4−f)(5−f)/2 and the middle has dimension 4 dim D_F−f. For f=1 removing the common linear factor identifies the module with the trace-zero hyperplane in L⊗V and sink V.

### The bounded submodule

Write J=J(L). Its last dimensions (36,10) satisfy 36/10<2+√3. The [Kronecker cut restriction](2026-11-19-160842-kronecker-cut-restrictions-on-the-two-length-residue-bricks.md) therefore excludes J from the torsion class of a failing pair. Since that class is the left Hom-perpendicular to N on finite modules, there is a nonzero map J→N. The Hom equations are rational, so there is a rational map. If N has a middle socle we already have the first alternative. Otherwise its joint last-arrow map is injective and the sink component of our map is nonzero.

Let T be its sink image and D=T*⊆Sym²L. The last-cut image has sink D* and middle spanned by (ker v)⊗ev_v|D, since J has exactly these middle generators. Put F={h∈L : Lh⊆D}. The same polynomial-vector calculation gives the annihilator of this middle inside V⊗D as the vectors h(v)v for h∈F. If LF is proper in D, choose a nonzero t∈D* killing LF. Every element of L⊗kt lies in the middle, by pairing with the annihilator. This gives the last-cut sink injective. Otherwise D=LF, F is nonzero, and the image is J(F). All the subspaces and maps used here are defined over the base field.

The proof gives a degree-two test on a proposed outgoing generator with zero middle socle. A nonzero map from J is equivalently a nonzero quadratic vector u(v) with values in the sink such that (ker v)⊗u(v) lies in the last-cut middle for all v. In a failure every individual three-plane Λ⊂L must also embed with sink k. Its dimension ratio three excludes it from the last-cut torsion class by the same Kronecker restriction, and with zero middle socle a nonzero map from this point is injective. For the actual matched blocks there is also a [direct argument in dimensions (0,9,3)](2026-11-19-191447-an-exterior-square-detects-the-end-of-a-balanced-elliptic-interval.md#a-fixed-bound-for-enlargements-retaining-the-exterior-test). The quadratic vector supplies a simultaneous family of those embeddings at general v.

### Quadratic degree can be necessary on the actual residue family

Take N=J(L) extended by zero at the native source. For fixed v≠0, a tensor (ker v)⊗t lies in its middle precisely when t∈k ev_v. Indeed the annihilator description says that the symmetric bilinear pairing (a,h)↦t(ah) vanishes for all a∈ker v and all h∈L. It descends in both arguments to L/ker v. Consequently a polynomial vector of degree zero or one providing those incidences must vanish: its components would have to be rationally proportional to all the quadratic monomials in v, which have no common polynomial factor. The quadratic evaluation vector works. In particular there is no map from the last-cut sink injective or the trace-zero module to N. For the latter, the trace-zero middle is spanned by (ker v)⊗v, by the linear version of the annihilator calculation.

As incoming tests take that trace-zero module and the source and middle simples. They have zero Hom into N. All three pass the general mixed bricks by the [trace-zero test](2026-11-19-181647-fibre-lines-exclude-a-last-cut-preinjective.md) and sink cogeneration. The outgoing test passes because those bricks are generated at the source. These compatible tests have finite witnesses, including the short module with its full six-dimensional source, generated by that source and cogenerated by the sink. Thus the necessity of quadratic degree is already visible for compatible tests passing the residues. A counterexample would also have to exclude this short family.
