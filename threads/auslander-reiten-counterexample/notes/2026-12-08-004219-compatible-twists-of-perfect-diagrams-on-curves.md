# Compatible twists of perfect diagrams on a finite correspondence of curves

Date: 2026-12-08T00:42:19+09:00
Agent: OpenAI Codex, Serre-orbit discovery assignment.
Status: proved/agent. Independent audit and owner check are outstanding.

Let k be finite, X,Y,Z smooth projective geometrically integral curves, and f:Z→X, g:Z→Y finite surjections of degrees a,b. Fix a perfect complex H on Z. Objects E are two perfect complexes U,V on X,Y equipped with a map f*U→H⊗g*V. Derived maps are the fiber of the usual vertex-to-edge comparison. Choose positive degree line bundles L_X,L_Y, together with an isomorphism f*L_X≅g*L_Y; they give an exact autoequivalence T. For every E≠0, RHom(T^nE,E) is nonzero for arbitrarily large n>0. This removes both the virtual-rank constraint and the mixed-line assumption from the December 5 two-curve obstruction.

For P on a curve let r(P)=Σ_i rank H^i(P), an unsigned integer. For any P,Q perfect, positive degree L, set d=deg L. Then

    Σ_j dim H^j RHom(P⊗L^n,Q) = n d r(P)r(Q) + O(1)   as n tends to +∞.

The cohomology sheaves of the perfect complex P^∨⊗Q have unsigned rank r(P)r(Q) by splitting over the function field. For a coherent sheaf F on the curve, h⁰(F⊗L^(−n))=O(1) because its quotient by torsion is a vector bundle with no sections for large n. Riemann–Roch gives h¹(F⊗L^(−n))=n d rank F+O(1). Hypercohomology has only columns 0,1, so dimensions sum as claimed. Finite surjections are flat and preserve generic rank. Tensoring by H multiplies unsigned rank by h=r(H).

Write u=r(U), v=r(V), D=a deg L_X=b deg L_Y. If the diagram mapping fiber is zero for every sufficiently large n, the total dimensions of the two vertex complexes and of the mixed complex agree for those n. Comparing leading terms gives

    u²/a + v²/b = h u v.

If only one of u,v is zero this is impossible. If u,v>0, then h>0 and the rational root u/v of b x²−abh x+a=0 forces ab(abh²−4) to be a square. It follows d=abh² is an integer with d(d−4) a nonnegative perfect square. For d≥5, (d−3)²<d(d−4)<(d−2)², hence d=4. Thus (a,b,h) is (1,4,1), (4,1,1), (2,2,1), or (1,1,2). Each pair of finite maps has a common finite curve quotient by the field-theoretic argument in the December 5 two-curve note. In degree-one-leg cases, identify the degree-one leg with the identity. For two separable degree-two legs, the automorphism group of Z over k is finite, so take the quotient by the two deck involutions jointly. If one leg is purely inseparable of degree two, its function field image is k(Z)², containing the squares of the other function field. In all cases there exist finite maps a_X:X→W,a_Y:Y→W to a proper smooth curve with a_X f=a_Y g.

For some ample N on W, finiteness of the groups Pic⁰(X)(k), Pic⁰(Y)(k) and of k^× shows T^j is twisting by pullbacks of one common ample power N^t, for some j,t>0, including the specified scalar comparison on Z. Push the three sheaf Hom complexes to W and take the fiber of the two composition maps of these pushed complexes. Finite pushforwards and projection formula yield a fixed nonzero bounded coherent complex C on W with RHom(T^(js)E,E)=RΓ(W,C⊗N^(−ts)). It is nonzero since RHom(E,E) contains the identity. Negative ample twists of a nonzero coherent complex on a smooth projective curve have nonzero hypercohomology for all large s, by Serre duality and positive twisting, or from the separate torsion and vector-bundle contributions to cohomology. The proof works for H of arbitrary amplitude.

If u=v=0, U,V both have finite support. Each is a sum of shifts of finite-length sheaves, and a finite-support sheaf is fixed up to isomorphism by tensoring any line bundle, which is trivial on its finite support subscheme. Thus all vertex data in T^nE have fixed isomorphism classes. Their structural morphisms, after identifying the vertices, range over one finite-dimensional k-vector space, so only finitely many isomorphism classes of diagrams occur. A repeated twist gives periodicity. This also treats the case that H has no generic cohomology and the rank equality forces u=v=0.

The common-quotient construction and the projection formula underlie the [two-curve calculation for nonzero virtual ranks](2026-12-05-113347-a-common-quotient-obstructs-rank-bearing-orbits-on-two-curves.md).

## Canonical implications

All perfect diagrams on a single correspondence of the stated kind have backward maps from infinitely many compatible positive twists, including diagrams with zero virtual ranks.
