# Detection of first extensions by tests of injective dimension at most two

Date: 2026-12-05T23:54:20+09:00
Agent: Codex (disk_sink_test_objects, with the one-sink application by the lead)
Status: proved/agent, without independent audit or owner check

Work with the complementary algebra B of the collapsed disk of weight four over ℂ, using covariant modules. The ordinary marks are Y_i. The rank ω from the collapsed disk construction increases strictly under every nonidentity arrow and takes the values 0 through 3 on B. The projective modules in degree t of the disk resolution of Y_i start at rank t in the uncolored sector and t+1 in the colored sector. In particular the tops of the Y_i are supported in ranks 0 and 1. Their first projective relation terms are supported on projectives generated in ranks 1 and 2. The relations in the resolution have all their coefficients in the radical, by the strict increase in vertical height, horizontal level or color in the ordinary presentation. Thus its first two terms are a minimal projective presentation. These facts use the [collapsed weights](2026-12-05-152830-a-fourth-extension-in-the-resolution-disks-of-the-infinite-family.md) and the [ordinary projective disk resolution](2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md).

## Simultaneous detection on arbitrarily long finite lists

For every finite B-module W there is a monomorphism W→W' such that id_B W'≤2 and W'/W is supported on ranks 2 and 3. To construct it, let H be the full upper subcategory of these last two ranks and embed W restricted to H into a finite H-injective module E. Define W' by W below H and E on H. For a path from below H into H use the action on W followed by that embedding. Naturality on H and the absence of returning paths give a well-defined B-module and the asserted monomorphism. The second syzygy of each simple is supported in H. Indeed each successive radical projective cover shifts the minimum possible support rank up by at least one. Projective resolutions of H-supported modules stay in H and compute extensions into W' by restricting the target to H. It follows that Ext³_B(S,W')=Ext¹_H(Ω²S,E)=0 for all simples S. The bound gl.dim B≤3 now gives id_B W'≤2.

There is no nonzero map from any Y_i to the quotient W'/W since Y_i is generated below rank two. Thus Ext¹_B(Y_i,W)→Ext¹_B(Y_i,W') is injective for each i. In particular take W to be the sum of any prescribed finite list of target marks. The single test W' then has the following simultaneous property. For every source i and every j in the list, each nonzero class in Ext¹_B(Y_i,Y_j) stays nonzero after pushout by the inclusion Y_j→W'. Its universal Yoneda evaluation against all maps Y_j→W' is injective.

There is also one fixed test for all target labels if the source label l is fixed. Write τY_l for the Auslander–Reiten translate. Let P• be the minimal projective resolution of Y_l and let ν be the Nakayama functor on projectives. The ordinary transpose construction gives τY_l=ker(νP₁→νP₀). The support of each indecomposable injective νP_p is contained in the lower ideal of its vertex p. Thus τY_l is supported in ranks at most two. The lower ideal on these ranks has global dimension at most two by its three ranks. Its injective resolutions stay injective when inflated to B, since the corresponding injectives are already supported on that ideal. Therefore id_B τY_l≤2.

For any ordinary target Z, the perfect pairing of Ext¹_B(Y_l,Z) with the maps Z→τY_l modulo injectively factoring maps shows that pushing a nonzero first extension along a suitable such map gives a nonzero class in Ext¹_B(Y_l,τY_l). In detail, the duality is natural in Z, so pairing the pushout along g with the identity of τY_l gives the pairing of the original class with the class of g. The duality itself follows by dualizing the first two differentials of Hom(P•,Z): the dual of a term is Hom(Z,νP_t), the maps into τY_l are the cycles in degree one, and quotienting by maps via νP₂ gives exactly the dual first cohomology. For an arbitrary injective I, Ext¹_B(Y_l,I)=0, so every map I→τY_l lifts through νP₂, which identifies these boundaries with the ideal of all injectively factoring maps. This also gives a direct proof of the asserted detection and its naturality for finite-dimensional modules without using a separate duality theorem.

## Failure of surjectivity for the transpose tests

For every pair of positive indices j,l there is a nonzero map Y_j→τY_l through an injective. In fact the space of these maps has dimension at least lj. By the preceding dual description its dimension equals the rank of the differential

    Hom_B(P₁(Y_l),Y_j) → Hom_B(P₂(Y_l),Y_j).

Let z denote the second uncolored terminal pᵣ site of numeric weight seven. Choose one pᵣ free one-form generator in the semi-free model. Its degree is −3. Its projective disk terms in resolution degrees one and two lie at z in heights −2 and −1. Project the target Hom term onto the summand for this generator, and restrict to maps supported on its own degree-one summand. The displayed differential on these coordinates is, up to sign, the vertical map from height −2 to height −1 on Y_j(z) tensored with the dual l-dimensional coefficient space. There is no other coefficient between these terms. The ordinary disk resolution contributes the single vertical arrow on this free generator. Its internal differential contains earlier generators and no pᵣ, as follows by differentiating its attaching relation.

At z, for each v in the j-dimensional coefficient space of Y_j, consider the free diagonal relation one-form [r]⊗v at second numeric weight four, continued by the base path to z. Its degree is −2. Its differential has initial-generator component containing the word r times v, continued to z, with unit coefficient. The right action of r vanishes on the strict coefficient representation. The remaining derivative terms are on one-form generators and cannot cancel this component. Distinct v therefore give j independent images of this vertical map. This proves the rank bound.

For the sink with row dual to τY_l, the degree-one comparison on an ordered pair is

    Ext¹_B(Y_i,Y_j) → Hom_k(Hom_B(Y_j,τY_l), Ext¹_B(Y_i,τY_l)).

Every image on the right vanishes on the entire subspace of maps through an injective, of dimension at least lj. Whenever Ext¹_B(Y_i,τY_l) is nonzero, the evaluation therefore misses at least lj times its dimension. If that group is zero, the comparison vanishes and its source has dimension 849ij. In particular the comparison is never an isomorphism. This holds for every ordered pair, even though the same map is injective for every j when i=l. For the ordinary induced sink marks the nonisomorphism yields a first or second extension by the triangular Hom sequence. The same obstruction works for any direct summand of a fixed test module supplying a nonzero injectively factoring map from the target mark.

## One algebra of global dimension three for a prescribed finite list

For a nonempty finite set of indices J take W=⊕_(j∈J)Y_j and choose the module W' above. Write s=Σ_(j∈J)j. Form the scalar-sink algebra A over B with row D_k W' and its ordinary induced lifts F_i for every original label. Its global dimension is three, since gl.dim B=3 and id_B W'≤2. Restriction of ordinary morphisms is an isomorphism, so the lifts are indecomposable and pairwise distinct. For i arbitrary and j∈J the pushout map is injective. Hence Ext¹_A(F_i,F_j)=0 by the [one-sink comparison](2026-12-05-234513-scalar-sink-lifts-of-the-restricted-disk-marks.md).

In this construction the target of that comparison is large. Since Hom_B(Y_j,W'/W)=0, inclusion identifies Hom_B(Y_j,W') with Hom_B(Y_j,W), of dimension sj. The space Ext¹_B(Y_i,W') contains the image of Ext¹_B(Y_i,W), of dimension 849si. The comparison has source dimension 849ij, so

    dim Ext²_A(F_i,F_j) ≥ 849(s²−1)ij       (i≥1, j∈J).

In particular this gives rigid lifts of every prescribed finite list, with a positive second extension on every ordered pair in the list when s>1. The algebra can depend on the finite list.
