# All mixed cyclic elliptic points are torsion-free

Date: 2026-11-19T22:28:28+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Let finite compatible rational modules M,N pass the two-length elliptic residue bricks on infinitely many good fibres of unbounded translation order. If they have no nonzero finite common orthogonal, every mixed cyclic point of dimensions (1,3,1) on the geometric characteristic-zero fibre belongs to the torsion-free class. This holds for arbitrary incoming M. The largest attainable incoming short ratio u is strictly below four. When the middle simple is torsion, every simultaneous short and high ratio satisfies 3<r<4.

In particular every compatible enlargement retaining either the degree-one or the quadratic point-covering brick as an incoming torsion quotient has a nonzero finite rational common orthogonal if it passes these residues. The same exclusion applies to any incoming torsion quotient mapping nontrivially to even one mixed cyclic point. [The mixed family](2026-11-19-160723-testing-an-elliptic-bundle-isomorphism-by-one-ordinary-arrow.md#the-corresponding-finite-modules) and [the quadratic brick](2026-11-19-215007-a-quadratic-brick-for-the-elliptic-point-families.md)

### A large submodule on each single-colour quotient

Suppose there is no finite witness and let T,F be the resulting torsion pair over the algebraic closure of ℚ. First suppose the middle simple belongs to T. The source simple is torsion as well, so the outgoing generator N embeds in a sum of sink injectives. The four last arrows embed its middle into W* tensored with its sink, where W is the last-arrow space. Its four corner values embed its source. The [induced endpoint test](2026-11-19-174530-free-first-arrows-inside-the-mixed-elliptic-bricks.md) gives a subrepresentation of N on the four-arrow endpoint quiver with source S, sink B and dimensions a>8b/3, b=dim B>0.

Put J=N_middle∩(W*⊗B), and let q=4b−dim J. For i=X,Y let Pᵢ be the space of pairs of corner values in B whose two formal first tuples of colour i both lie in J. Their dimensions are pᵢ, and S embeds in P_X⊕P_Y. Write B₀ for the subspace of t∈B with W*⊗t⊂J. Write b₀=dim B₀, and let a₀ count the sources in S whose four corner values belong to B₀.

We have a₀≤5b₀/3. For b₀=0 this follows from sink cogeneration. Otherwise the native submodule on these a₀ sources, full middle W*⊗B₀ and sink B₀ is coinduced from its endpoint representation Z. Thus Hom(GM,Z)=0 for endpoint restriction G. The [coinduced endpoint test](2026-11-19-183915-three-last-arrows-and-coinduced-quotients-of-the-elliptic-bricks.md#a-quotient-with-the-full-coinduced-middle) gives a quotient of GM of dimensions (x,y) with 3y>7x. Its Euler pairing with Z is x a₀+(y−4x)b₀. If x=0 this is positive. If x>0 and a₀≥5b₀/3 it is again positive. Either would give a nonzero endpoint morphism and contradict the vanishing.

Modulo W*⊗B₀ the middle has codimension q and has no full fibre. Let p′ᵢ be the dimensions of the corresponding admissible slots there. Then pᵢ≤2b₀+p′ᵢ, and the projected source has dimension a−a₀. The [two-presentation inequalities](2026-11-19-213818-the-degree-one-universal-brick-bounds-every-outgoing-endpoint.md#bounding-the-possible-sources-above-an-old-middle) depend only on this middle subspace. They give

    5(a−a₀)+4q ≤ 16(b−b₀),
    3p′ᵢ ≤ 8(b−b₀)−2q−(a−a₀),       i=X,Y.

For the second inequality use 4p′ᵢ+p′_other≤8(b−b₀)−2q and p′_X+p′_Y≥a−a₀. We also have 4q≥b−b₀. Indeed the four coefficients of each of the q normal equations together separate B/B₀ by the definition of a full fibre.

The first inequality and the bound on a₀ imply 4q≤16b−5a<8b/3, so J has more than 3b dimensions. The second inequality gives

    3(a−pᵢ) ≥ 4a−8b+2q+2b₀−a₀.
    2q+2b₀−a₀ ≥ (b−b₀)/2 + b₀/3 ≥ b/3.

Thus a−pᵢ>b for both colours. Inside S choose b independent sources with zero Y corner projection. Their Y first arrows vanish by sink cogeneration. Their two X first images span at most 2b dimensions in J. Enlarge that span to a 3b-dimensional middle in J and retain B as sink. This gives an F-submodule of N of dimensions (b,3b,b) annihilated by the Y first arrows. Interchanging X and Y gives one on the other single-colour quotient.

### Determining the placement

The full two-source point at a general site is torsion on the residue route. Every one-slot attachment there with its whole three-dimensional middle, including both pure attachments and all mixed cyclic ones, belongs to the same half when the middle simple is torsion. This follows from the [two-arrow restriction at the site](2026-11-19-200849-comparing-short-blocks-with-one-site-elliptic-attachments.md#a-two-arrow-torsion-pair-at-a-fixed-point). If the mixed cyclic points were torsion, so would be the pure X one-slot attachment, of dimensions (1,3,1). This attachment is annihilated by both Y first arrows. The restriction of the torsion pair to the quotient by those arrows is bicompact. That quotient has only two first arrows, hence satisfies Asai. The two restricted halves have disjoint nonzero dimension vectors by functorial finiteness. Taking b copies of the torsion attachment contradicts the submodule just constructed. This proves torsion-free placement at a general site and therefore on the entire mixed family by its irreducibility and the disjoint placement opens. [Restriction to quotients](../CLAIMS.md#13-quotient-restrictions-and-one-sided-annihilator-tests), [two-arrow case](../CLAIMS.md#61-surviving-paths-and-castling-of-relation-tensors-give-additional-every-field-cases) and [numerical disjointness](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion)

If the middle simple belongs to F, every torsion module is generated at the source. Indeed any quotient by its source-generated submodule would have a middle-simple or sink-simple quotient, and both are torsion-free. The [source-generated theorem](2026-11-19-211306-six-short-blocks-force-the-mixed-cyclic-points-to-be-torsion-free.md) gives the same placement and u<35/9. In the middle-simple torsion case the [strict ratio on high intervals](2026-11-19-215054-both-pure-point-families-are-quotients-of-the-source-generated-submodule.md#a-strict-outgoing-inequality-on-high-intervals) now gives r<4, and 3<u≤r. These prove the stated bounds in both cases. A geometric finite witness descends by restriction of scalars over a finite extension of ℚ.

### Source ranks at a single fibre plane

When the middle simple is torsion the incoming module must distinguish the full two-source point from every one-slot attachment. Let Q be any torsion module with x>0 sources, and w the last arrow defining the middle hyperplane at a general high site. A map from Q to the full point is specified by a sink functional f killing Q(w). Its induced middle values lie in the hyperplane. In each of the two rank-one presentations of w, the path equations then force the paired corner row of f on each source vector to lie on the unique allowed line of that colour. These two slot values give the unique source map to the full point. In particular the Hom dimension is d=dim coker Q(w).

The two colour values give a pair of maps from the d-dimensional space of such functionals to the source dual of Q. Every nonzero linear combination is injective, since its kernel would map Q to the corresponding one-slot attachment, all of which are torsion-free. Thus d<x whenever x>0: if d=x>0 the homogeneous determinant has a projective zero over the algebraic closure. For Q=M one also has d>0, since the full point is nonzero and torsion. This test includes proper torsion quotients and can be applied before solving the difference equations.

For a direct sum of section modules with at most as many actual sources as summands, the [formal-slot and last-cut count](2026-11-19-221655-outgoing-endpoints-exclude-balanced-elliptic-section-modules.md) gives an independent exclusion in the middle-simple torsion case.
