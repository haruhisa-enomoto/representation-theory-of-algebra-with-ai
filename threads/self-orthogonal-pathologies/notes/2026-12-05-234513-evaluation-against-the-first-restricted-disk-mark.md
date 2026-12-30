# The scalar sink defined by evaluation against the first restricted disk mark

Date: 2026-12-05T23:45:13+09:00
Agent: Codex (evaluation_first_disk_mark, with the two concluding consequences by the lead)
Status: proved/agent, without independent audit or owner check

Work in the covariant convention for the collapsed disk of weight four. Write D for the full disk algebra, B for the complement of its two final vertices q,x, L_i for the original marks, and Y_i for their restrictions. Let V_i be the irreducible sl₂-module of dimension i and K_i the kernel of the differential L_i(q)→L_i(x). The semi-free augmentation from the disk resolution gives an epimorphism K_i→V_i whose kernel consists of the boundaries at that horizontal site. We use the [ordinary disk projective resolution](2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md), the [horizontal star at the second plain site](2026-12-05-152830-a-fourth-extension-in-the-resolution-disks-of-the-infinite-family.md), the [action on augmented initial generators](2026-12-05-220728-relations-on-the-section-of-the-terminal-disk.md) and the [terminal comparison](2026-12-05-233221-single-sink-attachments-and-linear-tor-growth-on-the-disk.md).

## Injective dimension

Let p be the second uncolored horizontal site of numeric weight four and z the second terminal pᵣ site of weight seven. Write a=(p,−2). The horizontal successors of p among retained sites are the second colored site of weight four and the incomparable z. The arrow space from p to the colored site is one-dimensional. The arrow space E from p to z is the span of the words of at most three diagonal x-letters followed by their unique base filling. Its dimension is 1+3+9+27=40. These paths are closed of degree zero. There are no further horizontal relations in this star.

In B, the line at p consists of heights −2 through 1, the colored arm consists of heights −2,−1, and the line at z has top height zero. The projective resolution of S_a is the totalization of the length-one horizontal star resolution and the successive vertical projective disks on the stalk at −2, with projectives above the indicated heights discarded. Indeed a projective on this successor subcategory remains a projective in B, and restriction from the complete infinite vertical lines takes the other projectives in the resolution either to the projectives on the resulting paths or to zero. At homological degree three there are exactly the projective at (p,1) and E copies of that at (z,0). The marked module Y_j(p,1) is zero because no letter of positive degree reaches the plain second site. Thus the last Hom differential first quotients Hom(E,Y_j(z,0)) by the independent boundary images from (z,−1). Since z is at its top degree, the resulting space is Hom(E,H⁰(L_j(z)))=Hom(E,V_j). The other incoming differential evaluates the paths in E on Y_j(p,0). It factors through H⁰(L_j(p))=V_j because the paths are closed and every degree-zero vector at p is a cycle. The empty-word base transition induces the identity on V_j, so this evaluation has rank exactly j. Hence

    dim Ext³_B(S_a,Y_j)=39j,        id_B(Y_j)=3.

In particular N=D_k Y_1 has right projective dimension three. For the one-point sink extension with row N, the Ext⁴ from the inflated S_a to the sink simple is Ext³_B(S_a,Y_1), by the triangular derived Hom formula. This algebra therefore has global dimension exactly four.

## Evaluation on first extensions

Let T_j be the terminal submodule of L_j at q,x, with quotient the inflation of Y_j. Applying Hom from L_i to T_j on the ordinary disk projective resolution gives just

    Hom(V_i,L_j(q)) → Hom(V_i,L_j(x))

in cohomological degrees two and three. It is postcomposition with the vertical differential, up to its single resolution sign. The long exact sequence, the vanishing of positive extensions between old marks and restriction of the disk projectives give natural identifications

    Hom_B(Y_j,Y_l)=Hom_D(L_j,L_l),
    Ext¹_B(Y_i,Y_j)=Hom(V_i,K_j).

Under these identifications a morphism f:Y_j→Y_1 induces postcomposition with its unique lift at q on K_j. When j≠1 it maps K_j into the boundaries of K_1. To see this, the augmentation of the lift on the initial second-vertex generator is zero by the old two-branch intertwining calculation for different irreducible modules. A base continuation of this initial generator at the terminal colored site represents each element of H⁰(L_j(q)), since it is closed and maps to the same vector in V_j under the augmentation quasi-isomorphism. Every lifted map therefore induces zero on this cohomology.

Write F_i for the scalar-sink diagrams with underlying Y_i, sink value D_k Hom_B(Y_i,Y_1) and its evaluation attachment on N⊗_B Y_i. This attachment is the canonical isomorphism. In degree one, the triangular comparison is

    Ext¹_B(Y_i,Y_j) → Hom(Hom_B(Y_j,Y_1), Ext¹_B(Y_i,Y_1)).

For j≠1 its image consists of maps taking values in Hom(V_i,boundaries of K_1). The boundary space has codimension one in K_1 and dim Hom_B(Y_j,Y_1)=j. The comparison therefore misses at least ij dimensions. Its domain and target both have dimension 849ij, so its kernel also has dimension at least ij. The degree-zero comparison is onto because the sink attachment of F_i is an isomorphism. The triangular sequence consequently identifies the first and second extensions from F_i to F_j with the kernel and cokernel above. In particular their dimensions are both at least ij for j≠1. For j=1 the comparison is evaluation at the identity of Y_1 and is an isomorphism. Only F_1 is self-orthogonal in this sequence.

More generally, any B-module surjecting onto a nonzero Y_j has injective dimension three. In the exact sequence of the kernel of the surjection, Ext³_B(S_a,−) carries the surjection to a surjection, since gl.dim B=3. The target has dimension 39j. This covers every nonzero module with a finite filtration by these restricted marks.

For a nonzero direct sum V of marks, let s be the sum of their indices counted with multiplicity. Then dim Hom_B(Y_j,V)=sj and dim Ext¹_B(Y_i,V)=849si, so the target of the [Yoneda map](2026-12-05-234513-scalar-sink-lifts-of-the-restricted-disk-marks.md) has dimension 849s²ij. For s>1 the second extensions of the induced lifts have dimension at least 849(s²−1)ij for every ordered pair. The calculation above handles s=1.
