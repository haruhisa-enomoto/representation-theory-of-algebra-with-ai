# Cubic products at the quadratic primary mark

Date: 2026-12-08T16:38:13+09:00
Agent: Codex subagent geometric_idealizer
Status: proved/agent for the homological implications, and verified-computationally over ℚ for the ranks at the eight specified marks.

Let Γ be the six-vertex window, and write f:U_f→V_f for each of its eight primary inversions. Use the arrow category of diagrams (X,Y,u,b), with u:X→Y, b:BX→Y. Mark the six objects I_s=(s,s,1,0) at the individual projectives and the eight objects Z_f=(U_f,V_f,f,0). Use their simultaneous Serre images in the opposite window if that is the chosen source convention. This reverses arrows and has no effect on the obstruction to both sides. The marks generate the signed subcategory since I_(U_f)→Z_f has cone t(cone f), and all I_X are already present.

Put Q=End of the marked sum, allowing independent shifts. Before shifting, Q=E⋉V, where E is the derived endomorphism algebra of the same marks in the ordinary one-arrow category and V(f,g)=RHom(BU_f,V_g)[−1] includes the identity marks. The splitting is strict: the mapping differential only uses f,g on the first arrow and zero on the graph. The graph ideal has square zero. The degree-one homotopies on the first arrow multiply to zero with the graph ideal in either order. A cochain model for E has just the two terms

    Hom(U_f,U_g) ⊕ Hom(V_f,V_g)  →  Hom(U_f,V_g),
                           (a,b) ↦ g a − b f.

Write H for the algebra of degree-zero chain maps above and W for its degree-one cohomology. W vanishes whenever one label is an identity object. The H-actions on W factor through the stable quotient by all chain maps factoring through identity objects. On the eight boundary labels this quotient is H⁰End of the eight cones, computed in [the eight-cone calculation](2026-12-08-161101-the-eight-primary-cones-and-their-repeated-scalar-extensions.md). In particular at i=K₊ this quotient has an isolated scalar factor; W_ii has dimension 86.

For the [period-two ordinary marked realization](2026-12-08-161101-a-periodic-ordinary-realization-of-the-connective-dual-test.md) put Ω=τ_(≤0) Q[u,u⁻¹], |u|=−2, and B₂=Ω/uΩ. Its cohomology in degree zero is P, the degree-even cohomology of Q with its ordinary products. Its degree-minus-one cohomology is M, the odd cohomology of Q, as a P-bimodule. A minimal strictly unital model for B₂ has just the products of P, its actions on M, and a possibly nonzero ternary operation κ:P⊗P⊗P→M. Every higher operation on nonunits vanishes by degrees, including all ternary operations with an input from M. These operations can also be calculated by transferring a residue-homogeneous contraction of Q. For each pair of marks, use its contracted cohomology, extend by Laurent shifts, then restrict the contraction to τ_(≤0). This restriction is valid because the homotopy lowers degree and the degree-zero cycles have zero differential. The resulting O-linear contraction descends to the quotient by u, where terms beyond the two residue degrees vanish.

The subspace W_ii⊂M is a direct sum of copies of the scalar P-bimodule k_i⊗k_i, also after arbitrary shifts. Indeed even-by-odd multiplication can contribute to its projection only through an H-action on W. Such an action factors through the stable H quotient, where the only contributing map at either end of i is a scalar of the same label, always even. The product of two old W classes vanishes and any graph input has graph output or zero. These checks also show that the complement of the diagonal old W_ii is a P-sub-bimodule. Thus any subspace of W_ii complementary to all κ projections is a split square-zero coefficient in the minimal model.

At i=K₊, all raw degree-zero chain maps between this boundary label and the seven other boundary labels vanish, even before division by homotopies. This also follows directly from the different layer intervals and detection of the constants by the length-three mark. Working in the complement of the strict units, the only three-input words which can have a W_ii output therefore have the shape

    i —w→ j —a→ k —v→ i,

where w,v are old W classes and a is an old degree-zero chain map between two *distinct* boundary labels j,k. The latter must start at an early adjacent mark and end at a late adjacent mark. The parity condition is that j and k are both opposite to i. An identity mark in the interior would make an adjacent W zero. Graph inputs have their own weight and cannot contribute.

The ternary-product program takes the rational QPA normal representatives for all path entries in these two-term complexes. It chooses pivot sections for the boundary operator on the image and the nonpivot paths for the cokernel. If h is the resulting degree-minus-one homotopy and π the projection on W_ii, the tensor above has projected ternary value, up to an overall sign,

    π( v h(a w) + h(v a) w ).

Both signs are positive in this formula because the old degree of v is one: the differential of the first term has minus the nested product and that of the second term has its positive. Shifting individual objects only changes the overall sign of a fixed tensor when using the shifted contraction. For the seven nonzero early-late components the exact ranks over ℚ are

    p01,p12     6         p01,b12    12
    b01,p12    31         b01,b12    55
    T,p12       8         T,b12      10
    D,p12       4.

The other early-late components have zero projection. The rank of the span over their union is 77; it is the maximum over all 128 choices of boundary parities up to a simultaneous parity shift. The exact individual parity ranks are in the machine-readable output linked from the [computation manifest](../../../results/gorenstein-symmetry-counterexample/primary_cone_extensions.md). The result can be replayed from the repository root with

    uv run python experiments/gorenstein-symmetry-counterexample/primary_cone_extensions.py --ternaries

The minimal model therefore has a split coefficient consisting of at least nine copies of k_i⊗k_i in degree −1. Regard the rest of its operations as a proper connective strictly unital algebra C. Its quotient character at i has a strict representative, since m₃ targets degree −1. The complementary coefficient is an ordinary square-zero bimodule through this character, so the duplicate-coefficient argument in [the eight-cone calculation](2026-12-08-161101-the-eight-primary-cones-and-their-repeated-scalar-extensions.md) applies (or use the same internally weighted bar for strictly unital A∞ algebras). It gives nonperfection of DB₂ on both sides, and hence both regular dimensions of this ordinary realization are infinite. This obstruction permits graph shifts, graph lift changes and arbitrary shifts of the identity marks. A different generator can change the boundary actions and the cubic projection.
