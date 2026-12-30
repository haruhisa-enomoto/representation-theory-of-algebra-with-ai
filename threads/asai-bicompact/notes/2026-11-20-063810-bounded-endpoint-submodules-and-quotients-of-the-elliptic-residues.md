# Bounded endpoint submodules and quotients of the elliptic residues

Date: 2026-11-20T06:38:10+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Fix a dimension bound B. At every sufficiently good prime of sufficiently large translation order d, the four-arrow endpoint of a general two-length residue has the following property. A nonzero endpoint submodule on at most B total dimensions has 23s≤16b; an endpoint quotient in the same bounded range has 15s≥28b. Here s and b are its source and sink dimensions. The assertions concern arbitrary bounded submodules and quotients, which can vary with the residue and the gluing. In particular the entire residue has endpoints (5d,4d) and is not in the bounded range as d grows.

## Counting maps before the free gluing

Use the [two-length pencils](2026-11-19-154206-elliptic-residue-bricks-with-an-isomorphic-cross-map-at-two-lengths.md) and their [Y corner decomposition](2026-11-19-161159-a-symmetric-corner-test-for-the-elliptic-residue-bricks.md#the-y-corner-pencil-on-an-isomorphic-line-block). The native sources are the sources of the separated Y pencil I₃^(d+1)⊕P_(d−4). The X coefficients form a 3d-dimensional space C, with pencil P₂^(d−1)⊕P_(d+2) on the same sink. Write X₀,X₁ for its maps and g for the freely varying native source map onto C. Each X direction is injective on C. Two of the I₃ sink spaces lie inside the long X block; the other d−1 are the ordinary short sinks.

Let Q be a possible submodule with its endpoint matrices in chosen bases. Its Y-pencil map f to the residue is injective on sources and sinks. Its preinjective summands I_j all have j≥3, since I_j for j<3 maps to neither target summand. Write p for the number of preprojective summands, including sink simples P₀, and i for the number of preinjectives. The elementary two-arrow Hom formulas give

    dim Hom(Q_Y,I₃) = s+3p−3i,
    dim Hom(Q_Y,P_(d−4)) = pd+O_B(1).

Indeed a P_j contributes j+3 to the first count, a regular of length j contributes j, and an I_j with j≥3 contributes j−2. For the second count only preprojectives contribute, by multiplication of binary forms. The two components of f are allowed to range over the full Y Hom space; imposing injectivity only shrinks it. The equation X₀g f_source=f_sink Q(X₀) then costs 3ds independent conditions on g if it is soluble, by the source injection and injectivity of X₀. The possible Q vary in at most 4sb dimensions independently of d. Thus dominance for arbitrarily large d requires s+4p−3i≥3s. Since p=b−s+i and i≤s/4, this gives 23s≤16b. The estimates are uniform in bounded dimensions: the regular eigenvalues affect none of the two counts, and there are finitely many size and singular-index lists. The incidence of a violation therefore misses general g at every sufficiently large order.

For a quotient let f be an onto Y-pencil map in the other direction. The quotient Y pencil has no preprojective summands at large d, since neither I₃ nor P_(d−4) maps to any bounded P_j. Write k=s−b for its preinjective count and k_j for the multiplicity at j. Put k_s=Σ_{j≤3}k_j and J=Σ_{j≤3}j k_j. The two Hom counts now give

    dim Hom(I₃,Q_Y)=4k_s−J,
    dim Hom(P_(d−4),Q_Y)=kd+O_B(1).

For this fixed onto f, put r=rank of the combined map C→Q_sink² with coordinates f_sink X₀ and f_sink X₁. The two X equations together cost 5dr conditions on g when soluble. We claim r≥b−J/3. In the dual X pencil consider the b-space from the dual sink injection. Its projection to the ordinary low sources has dimension l≤J, since only I_j for j≤3 receive Y maps from the ordinary I₃ blocks. On that projected l-space the two dual X arrows span at least 2l/3 dimensions: in I₂^(d−1) every submodule has that expansion, as preinjective summands of index below two cannot map there. On the remaining b−l dimensions supported on the high block they span at least b−l dimensions. Otherwise a subrepresentation of I_(d+2) on this bounded source would contain a smaller-index preinjective, which cannot map into it. Projecting onto the low target and counting these independent high images proves the claim. Consequently

    5b−5J/3 ≤ k+4k_s−J,
    5k ≥ 5b−2J/3 ≥ 13b/3.

This gives the quotient bound. As before the bounded ambient space of Q contributes only a constant to the incidence dimension. Properness of quiver Grassmannians, or closure of the lower-dimensional bad incidences, gives simultaneous nonempty opens for the finitely many bounded dimension vectors. Both opens intersect the general brick locus.

## Uniform finite tests for endpoint families

Let Z be a projective rational vector-bundle family of native modules. Suppose every nonzero quotient of every geometric endpoint fibre has s/b≥σ>16/23, taking positive source over zero sink as infinite. For every sufficiently high twist, ordinary sections of Z surject onto the geometric fibres and pass all sufficiently good general residues of large order on their endpoints. Dually, if every nonzero submodule of every endpoint fibre has s/b≤τ<28/15, high dual sections contain the fibres and receive no endpoint maps from those residues. For native Hom vanishing in the incoming case the target residue is sink-cogenerated; in the outgoing case it is source-generated.

Here is why passage to sections keeps a strict rational slope bound. In the incoming case choose rational α strictly between 16/23 and σ, taking it below σ even if the original bound is strict but not specified rationally. Choose a dimension vector (A,B') with A/B'=4−1/α and take a large common multiple. A general four-arrow target V of that size has zero Hom from every endpoint fibre at once. Indeed a nonzero map would embed an endpoint quotient of some fibre, of dimensions (a,b'). Its occurrence costs at least 4aB'−aA−b'B' conditions up to a bounded error. This follows by choosing matrices of the bounded quotient, its two vertex injections, and then the four arrows of V on a complement to their prescribed source image. The error depends only on the bounded fibre dimensions. The displayed quantity is B'(a/α−b'), strictly positive and growing linearly for each possible nonzero quotient, including b'=0. Taking a common multiple excludes all such maps. The vanishing is geometric and V may be chosen rational.

The fibrewise linear equations for Hom(Z_x,V) have zero kernel. Dualization and Serre vanishing at high twist give Hom(GΓ(Z(n)),V)=0 on the endpoints, where G takes the four corner arrows. More explicitly, use the equations for maps V*→Z_x* with arrows reversed, or take the dual of the bundle map defining candidates Z_x→V and take high sections. It is a surjection onto the bundle of dual candidate maps, whose dual on sections gives the asserted injection. Every quotient of the fixed section endpoint then has s/b≥α by its Euler pairing with V. A nonzero map to a large general residue would have image of bounded dimension simultaneously a quotient of this fixed module and a submodule of the residue, contrary to 23s≤16b. The dual proof uses a general large source of dimension ratio with Euler zero on the intermediate bound β between τ and 28/15. Equivalently apply the same slope-separation argument to opposite dual endpoints, choosing 1/β>1/4 and below the dual fibre quotient slopes. At a fixed twist the slope bound persists at all sufficiently good residue characteristics: the single auxiliary Hom vanishing and the section matrices spread by finite ranks. This proves the uniform statements without applying a characteristic-zero slope estimate to a varying positive-characteristic family.

For semistable endpoints the hypothesis uses just the slope of the fibres. The independent [restricted-trace construction at 5/4](2026-11-20-063134-incoming-elliptic-tests-down-to-the-residue-endpoint-slope.md) gives a fixed path-linear test for the stricter incoming range and describes the Y pencil at its equality boundary.
