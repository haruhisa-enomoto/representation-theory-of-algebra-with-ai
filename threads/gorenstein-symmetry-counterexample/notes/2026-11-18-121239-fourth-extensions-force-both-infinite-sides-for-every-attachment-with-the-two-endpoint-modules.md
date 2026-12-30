# Fourth extensions in every source attachment with the two fixed endpoint modules

Date: 2026-11-18T12:12:39+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Work over ℚ with the old algebra Γ and its bimodule J. Let T'=D(e₄J), B₀=Je₀, and let H be the submodule of Γe₄ generated at vertex one by efh. In the [paired-source construction](2026-11-18-115859-a-346-dimensional-source-projective-with-prescribed-regular-dual.md), suppose there is an injection T'→M and a surjection M→H and the reverse product factors through H⊗ₖD T' by these maps. Both regular injective dimensions are infinite for every such M. This conclusion is independent of the dimensions, extensions and endomorphisms of the middle module.

## A condition on the Euler characteristic

Let F=X⊗_B^L−, with S the new source simple. More generally suppose the second arm of the pairing factors through D N for a proper old submodule u:N→M with injective dimension at most one. If FS contains no shift of S as a direct summand, then

    χ(M,M) ≥ 1+χ(M,N).

Indeed the [field comparison in the source triangle](2026-11-18-120853-a-balanced-indecomposable-source-attachment-and-its-220-self-extensions.md) requires the images of Hom(M,N) and the identity to span End(M), and Extʲ(M,N)→Extʲ(M,M) to be onto for every j>0. In degree zero the map from Hom(M,N)⊕k is injective, since u is monic and the identity cannot factor through a proper submodule. Hence dim End(M)=1+dim Hom(M,N). All self-extensions in degrees at least two vanish, and the first self-extension dimension is at most dim Ext¹(M,N). Subtraction gives the inequality. Failure gives a source summand in FS, so FⁿS remains nonzero for every n. The opposite statement uses the proper quotient M→H of projective dimension at most one, with χ(H,M) in place of χ(M,N).

For the vector m=(23,78,97,52,10) of the [858-dimensional construction](2026-11-18-120853-a-balanced-indecomposable-source-attachment-and-its-220-self-extensions.md), the three characteristics χ(M,M), χ(M,T'), χ(H,M) are 1,24,9. Both source simples therefore recur for every attachment with that vector and these two endpoint maps. The old-row bounds in the same construction give infinite injective dimension at all five old projectives on each side.

## The fourth extension from the upper to the lower endpoint

Write S_i for the old simple at vertex i. Suppose U is supported at three and four with dimensions u₃,u₄, and V at zero and one with dimensions v₀,v₁. Put r=rank(z:V₁→V₀). Then

    dim Ext⁴(U,V) ≥ 70u₄v₀ − 35u₃v₀ − 35u₄v₁ + u₃r.

Here Ext means Ext over Γ. To prove this, the projectives and the Cartan matrix G of the [old presentation](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) give χ(U,V)=vᵀG⁻¹u. The upper triangular matrix G⁻¹ has first five diagonals 1,−5,15,−35,70. There is no Hom or Ext¹ from U to V, by their simple filtrations and the distances between the vertices.

For two simples, Ext² is dual to the space of minimal relations between their vertices. All the old relations are quadratic and there are 15 independent relations on each two-edge interval, since its 25 degree-two words give a ten-dimensional path space. Thus Ext²(S₄,V)=0, and restriction embeds Ext²(U,V) in Ext²(S₃^{u₃},V). This group embeds in Ext²(S₃^{u₃},S₁^{v₁}) as the kernel of the connecting map to Ext³(S₃^{u₃},S₀^{v₀}).

The connecting map has rank at least u₃r. Retain only the vertices and the z arrows, with products of consecutive arrows zero. This algebra embeds in Γ and has a retraction killing e,f,h,s. In its simple resolutions each step moves one vertex down, so the product of the two-edge extension with the next one-edge extension is the nonzero three-edge extension. Inflate the two-edge class along the retraction and give it arbitrary matrix coefficients k^{u₃}→k^{v₁}. Restricting their connecting images to the one-arrow algebra gives the three-edge class with coefficient obtained by composing with z:V₁→V₀. These coefficients span dimension u₃r. Consequently dim Ext²(U,V)≤15u₃v₁−u₃r. Since Γ has global dimension four, χ(U,V)=dim Ext²−dim Ext³+dim Ext⁴. This proves the asserted bound.

Take U=T', with u₃=u₄=2. For V=H the lower dimensions are 2,1 and z has rank one. For V=B₀ they are 2,2 and z has rank two by the [endpoint presentations](2026-11-18-120724-an-indecomposable-attachment-with-nonsplit-action-and-a-projective-free-quotient.md). Hence

    dim Ext⁴(T',H) ≥ 72,                 dim Ext⁴(T',B₀) ≥ 4.

## The two regular resolutions

Fourth Ext is right exact in its second argument and takes injections in its first argument to surjections, because fifth Ext vanishes. Therefore the inclusion T'→M and projection M→H give epimorphisms

    Ext⁴(M,M) → Ext⁴(T',M) → Ext⁴(T',H).

As id(T')≤1, the cohomology in degree four cannot come from Ext⁴(M,T') or Ext⁴(T',T'). In F(iM) this gives a summand S[4] mapping trivially to F(Bf)=S. Thus S[5] splits from FS. At the old vertex four the regular evaluation starts with F(iT'); the same field comparison gives a summand S[4]. It maps trivially to the old-vertex injective D(e₄B), since Hom_B(S,D(e₄B))=D(e₄S)=0 and the target is injective. The evaluation cone contains S[5], whose derived tensor powers never vanish. The [dual regular criterion](2026-10-07-094556-square-zero-dual-regular-test.md) gives infinite right injective dimension at old vertex four.

Pass to the opposite algebra and apply the [old vertex reflection](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md). The reflected attachment M' has the same self-extension dimensions as M. Its second coefficient injects as the reflected D H and has injective dimension at most one because pd H=1. Hence its source also recurs in degree five. The inclusion T'→M dualizes to a surjection M'→B₀. The degree-four comparison at reflected old vertex four again fails, since Ext⁴(T',M') surjects onto Ext⁴(T',B₀). This gives infinite left injective dimension at original old vertex zero. These arguments use actual summands at every tensor depth.

For comparison, the Euler tests alone can distinguish the sides in this same family. With a=(1,2,1,0,0), b=(1,3,3,1,0) and v=(1,4,6,4,1), choose m=a−5b+26v=(22,91,142,99,26). The matrix calculation in the 858-dimensional construction gives graded determinant one and χ(M,M)=1. The right and left source characteristics are χ(M,T')=2(m₃−4m₄)=−10 and χ(H,M)=m₁−3m₀=25. This passes the right source Euler inequality and fails the left one. It is an actual attachment, obtained from the 744-dimensional construction by adding a semisimple module of vector (0,30,72,59,16) with zero action on both arms. Its algebra has dimension 1098. The fourth extensions prove that changing how this correction is attached cannot make one side finite while the endpoint maps are retained.

## Canonical implications

The projective-injective source, the nonsplit image and the graded determinant can be retained while varying the attachment, but no choice of middle module with these two endpoint maps yields the required unequal regular dimensions. A replacement using the same kind of triangular source can be tested before constructing its middle module. Any injection N→M and surjection M→H force Ext⁴(M,M) to surject onto Ext⁴(N,H). If the second coefficient has injective dimension below four, nonzero Ext⁴(N,H) already forces a recurring source summand. Separate old regular evaluations must still be tested to deduce infinite regular dimension.
