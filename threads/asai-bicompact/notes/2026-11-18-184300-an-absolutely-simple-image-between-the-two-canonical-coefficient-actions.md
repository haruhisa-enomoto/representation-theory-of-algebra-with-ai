# An absolutely simple image between the two canonical coefficient actions

Date: 2026-11-18T18:43:00+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let R act on E and fix the scalar tests P⊆E⊗M and Q⊆E⊗N, with Z=(E⊗N)/Q. Write B⊆E for the span of the coefficient contractions of P, L for the largest subspace with L⊗N⊆Q, and T=E/L. Let c:B→T be the natural map and I=im c. Each of these coefficient spaces has its induced R-action. Assume M,N are nonzero and the cross scalar map space vanishes.

**Theorem.** If I is geometrically simple and every R-map P→Z is the restriction of a scalar map M→N, this pair has finite detection over its starting field. There is no restriction on the two algebras acting on B and T. In particular I is geometrically nonzero and nonsimple on the canonical tests of any failing scalar pair. For this theorem it suffices that the two scalar identifications with Hom(P,I) and Hom(I,Z) below hold geometrically.

In general the actions on B and T may be made independent subject only to agreeing on I. Consequently the separate representation-finite, string or tame hereditary action criterion requires geometric representation finiteness only of the action on I. Both larger action algebras keep their original representations.

## Extending independent endomorphisms of the two coefficient modules

Write R_B,R_T,R_I for the images of R on the three modules. The induced maps R_B→R_I and R_T→R_I are surjective. Inside End(E) take the algebra R′ of operators preserving B,L whose actions on B,T belong to R_B,R_T. This contains R and preserves P,Q. Its image on B⊕T is

    R_B ×_(R_I) R_T.

Indeed a compatible pair prescribes an operator on B and on E/L which agrees on the image of B in E/L. Extend the operator from B∩L to L with values in L, and then lift the prescribed map on a complement of (B+L)/L in E/L. This gives the required endomorphism of E. The kernel of restriction to B⊕T is the full rectangle Homₖ(E/B,L). A failure for R remains a failure for R′ by [stabilizer enlargement](2026-11-18-123326-the-full-coefficient-stabilizer-in-the-subspace-test.md#following-an-infinite-chain-in-the-larger-heart).

In the [flag description](2026-11-18-183711-the-two-coefficient-actions-seen-by-the-canonical-scalar-tests.md#from-the-coefficient-support-to-a-flag) write V=H⊕U. After removing L⊗H the witness submodule is K⊂(T⊗H)⊕(B⊗U). Its projections X⊂T⊗H and Y⊂B⊗U have a common quotient, with surjections π:X→C and σ:Y→C for which K consists of (x,y) with πx=σy. Conversely every such choice gives an allowed lifted submodule. The kernels of the two action projections in the fibre product above sum to the kernel of its map onto R_I. Therefore C is an R_I-module. The [separate action proof using a finite list for C](2026-11-18-183711-the-two-coefficient-actions-seen-by-the-canonical-scalar-tests.md#separate-action-algebras) now works whenever R_I is geometrically representation-finite and each of R_B,R_T is geometrically representation-finite, string or Dynkin or Euclidean hereditary.

## The submodule and quotient tests at a simple image

Work geometrically, write S=I and factor c as B→S↪T, with maps u and s. The algebra R_I is End(S) by simplicity over the algebraically closed field. Let i:P↪B⊗M be the original inclusion, let d:T⊗N→Z be the original quotient, and put

    p=(u⊗1)i:P→S⊗M,                 z=d(s⊗1):S⊗N→Z.

The map p is onto and z is injective. Every submodule of a power S⊗M is S tensored with a subspace of M. If p misses a nonzero scalar functional f, composing with any nonzero vector of N gives a nonzero scalar cross map carrying P into Q. The dual argument gives injectivity of z. Moreover the hypotheses imply that composition with p and z gives identifications

    M* = Hom_R(P,S),                  N = Hom_R(S,Z).

For example any map P→S followed by any fixed nonzero embedding S→S⊗N→Z has a scalar lift. Its corresponding map S⊗M→S⊗N has image in that same copy of S because p is onto and z is monic. Thus its scalar functional on M gives the original map P→S. Composing an arbitrary map S→Z with a surjection P→S arising from a nonzero scalar functional gives the dual assertion. These arguments also show that every map into or from a finite power of S has the corresponding matrix description.

There are two single-coefficient restrictions. On B only they test i and the quotient z(u⊗1) on B⊗N. Its kernel is (ker u)⊗N, so the outgoing configuration is a sum of identical scalar lines. On T only they test the incoming submodule p(P) embedded by s, and the outgoing quotient d. The incoming configuration is a sum of identical scalar lines. Every witness on either restriction gives one for R′ on E, by taking H=0 or U=0 in its flag. Both restrictions have every-field finite detection by the [single-line summand theorem](2026-11-18-123026-sections-of-subspace-tests-and-multiplicity-one.md).

## Varying the identification of the common quotient

Suppose a finite R′-witness is given over an algebraically closed field and that both H and U are nonzero. Write C=S⊗D. With X,Y,π,σ as above put A₀=X∩(sS⊗H) and B₀=ker((u⊗1)|Y). Then

    π is injective on A₀,             (u⊗1)Y = S⊗U.

In fact a nonzero simple in A₀∩ker π is S⊗kh for some h in H. A map of rank one M→kh would give a nonzero incoming scalar map to K. If (u⊗1)Y is proper, some nonzero map b:U→N kills its multiplicity subspace, giving an outgoing scalar map which is zero on H. These arguments use p onto and z monic.

Define D₁,D₀⊆D by π(A₀)=S⊗D₁ and σ(B₀)=S⊗D₀. Vary π by postcomposing with 1_S⊗g for g∈GL(D), keeping X,Y,σ fixed. The fibre product submodules form a vector bundle because the difference of the two quotient maps is onto. The two Hom vanishings hold on an open subset containing the identity. Choose g there putting gD₁ and D₀ in general position, using irreducibility of GL(D). Rename the resulting subspace D₁. Thus either D₁+D₀=D or D₁∩D₀=0.

If D₁+D₀=D, take Y′=σ⁻¹(S⊗D₁)⊂Y. It still surjects onto S⊗U under u⊗1. For any lift in Y, subtract an element of B₀ to put its image under σ in S⊗D₁. Hence the pure B configuration on (U,Y′) has zero outgoing scalar Hom. If a nonzero y:M→U carried P into Y′, the map σ(1_B⊗y)i:P→S⊗D₁ would factor through p by the Hom(P,S) identification above. Identifying S⊗D₁ with A₀ via π, it would be given by (s⊗x)p for a scalar x:M→H. The pair (x,y) would carry P into K. Thus the pure B configuration is a witness.

If D₁∩D₀=0, take X′=π⁻¹(S⊗D₀)⊂X. It has zero intersection with sS⊗H, by injectivity of π on A₀, so the pure T configuration on (H,X′) has zero incoming Hom. Suppose a scalar a:H→N kills X′ under d(1_T⊗a). This module map on X factors through π by a map C→Z vanishing on S⊗D₀. Every such map is z(1_S⊗h) for a scalar h:D→N. The composite (1_S⊗h)σ kills B₀ and hence factors through (u⊗1)|Y onto S⊗U by a scalar map U→N. With the negative of this latter map on U and a on H one obtains an outgoing scalar map on K. It must vanish, so a=0. The pure T configuration is a witness. If one outside space was zero the witness was already pure. This proves that every finite geometric witness for the compatible action yields a finite witness on one of the two restrictions of multiplicity at most the original one.

## Returning to the starting field

Assume the original pair fails. Pass to an algebraically closed field by [scalar descent and extension for the ordinary pair](2026-11-18-112632-scalar-extension-and-the-three-layer-test-over-each-field.md#changing-scalars-on-a-given-pair) and take the compatible enlargement. The two pure restrictions have no finite geometric witnesses. Their one-point ordinary tests, with the old injective cogenerator included, therefore generate bicompact pairs. By the line-summand theorem both are functorially finite. Spread the two finite silting certificates and their identifications of the halves to obtain a dense arithmetic open where neither restriction has any geometric finite witness. [Constructible silting certificates](../../brick-semibrick-bicompact/notes/2026-11-11-003725-bounded-silting-certificates-and-uniform-bicompact-detection.md#a-constructible-locus-of-bounded-certificates)

On the same base keep the linear ranks for the compatible algebra, the maps c,p,z and the two fixed Hom identifications. In particular the action on S remains the full matrix algebra throughout. The enlarged failing ordinary pair has a finite witness on every good closed fibre by the [finite-field specialization argument](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion). Apply the general-position calculation over the algebraic closure of its residue field. It produces a pure geometric witness there, contradicting the two specialized certificates. Finally I=0 with nonzero M,N would make every scalar map a cross map. Thus the canonical pair in a failure has geometric image I of length at least two. The action on each of its larger coefficient spaces can still have arbitrary representation type.
