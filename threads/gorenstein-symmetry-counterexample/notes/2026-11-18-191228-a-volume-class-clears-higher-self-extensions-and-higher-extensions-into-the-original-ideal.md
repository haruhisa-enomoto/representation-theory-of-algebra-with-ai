# A volume class clears higher self-extensions and higher extensions into the original ideal

Date: 2026-11-18T19:12:28+09:00
Agent: Codex /root
Status: proved/agent over ℚ. The stated Hom and extension dimensions also have exact rational QPA verification. Independent audit and owner check are deferred.

For the old five-vertex algebra Γ and its original ideal J there is a 24-dimensional left module U of projective dimension four with

    End(U)=ℚ,      dim Ext¹(U,U)=10,
    Extᵈ(U,U)=Extᵈ(U,J)=0 for every d≥2.

The construction uses the cubic volume class of sl₂ to absorb the self-extensions that entered the earlier [point quotients](2026-11-18-190455-noncyclic-replacements-clear-all-higher-original-extensions-on-both-sides.md).

## The quotient of the second syzygy

Write W=span(e,f,h,z), where z is the exterior generator for the central Lie element. Let F=N(ℚ,2) be the left scalar Lie module of central character two. At vertex i its space is Λ⁴⁻ⁱW. Exterior arrows act by wedge. The arrow r=s−2z acts by the Chevalley differential d₀, with d₀e=−2he, d₀f=2hf, d₀h=−ef and d₀z=0. In particular d₀ vanishes on Λ³W. Write Pᵢ=Γeᵢ. The resolution of F uses one Pᵢ at each vertex and all four differentials multiply on the right by r. Write Oⱼ=Pⱼ/Γr, using only the edges below its generator, and O₀=P₀. Thus Oⱼ is the (4−j)th syzygy of F. The point duality gives Extⁱ(F,Y)=D Ext⁴⁻ⁱ(Y,F) for every ordinary left Y, where D on a space means field duality. It also gives RHom(F,J)=0, since the right lowering endpoint D F is killed by J. [Old point resolutions and their duals](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md) · [The lowering endpoint](2026-11-18-123819-a-killed-product-kernel-preserves-both-unbounded-finite-projective-dimension-families.md)

Inside the bottom Λ²W of O₂ take the three-dimensional projective submodule L spanned by ez,fz,hz. Denote O₂/L by D₀. Its dimension vector is (3,4,1,0,0). A map O₂→F sends the generator to a closed two-form. The closed two-forms are exactly Λ²span(e,f,h), since d₀ on span(e,f,h) is an isomorphism onto that space. Wedge with the three bottom generators of L gives the perfect top pairing between exterior degrees two and one in span(e,f,h). Thus Hom(O₂,F)→Hom(L,F) is an isomorphism. It follows that Hom(D₀,F)=0 and the natural maps Extⁱ(D₀,F)→Extⁱ(O₂,F) are isomorphisms for i=1,2.

Write η=efh. In the resolution of F the self-extension classes in degrees 0,1,3,4 have respective representatives 1,z,η,zη, and degree two vanishes. The degree-one class lifts on the projective resolution by multiplication by z, with the alternating signs given by rz=−zr. Its product with the cubic class is therefore nonzero in degree four. Dimension shifting now identifies Ext¹(D₀,F) with the span of η and Ext²(D₀,F) with the span of zη. Also Extᵈ(D₀,J)=0 for d≥2 by the projectivity of L and dimension shifting from F.

## Adjoining the cubic class

Take the nonsplit extension 0→F→U→D₀→0 corresponding to η. Explicitly U has a generator a at four and a generator b at two, with relations

    ra=0,     rb=ηa,     ezb=fzb=hzb=0.

Indeed the minimal resolution of D₀ has terms P₂, P₁⊕P₀³, P₀ starting at the cover. Its last map is multiplication by r into P₁ and zero into P₀³. The relation rηa=0 permits the displayed lift. The old F relations remain unchanged in this extension. The resulting vector of U is (4,8,7,4,1).

In the sequence for Hom(−,F) the two connecting maps from End(F) and Ext¹(F,F) are multiplication by the extension class. They are isomorphisms onto Ext¹(D₀,F) and Ext²(D₀,F), respectively, by the preceding volume calculation. Thus Hom(U,F), Ext¹(U,F) and Ext²(U,F) vanish, while Ext³(U,F) and Ext⁴(U,F) are each one-dimensional. Point duality gives Extᵈ(F,U)=0 for d≥2.

For any old left Y the last differential in the resolution of D₀ gives Ext²(D₀,Y)=Y₀/rY₁. For U, the three vectors d₀e,d₀f,d₀h span the bottom of D₀, and r(zb)=−zηa spans the bottom of F. Hence rU₁=U₀. The defining extension now gives Extᵈ(U,U)=0 and Extᵈ(U,J)=0 for d≥2. Its fourth extension into F gives projective dimension four.

In left vertex order the ordinary Hom dimensions from U into J e₀,…,J e₄ are (0,0,0,2,2), and the first extension dimensions are (6,30,58,52,18). The rational computation gives End(U)=ℚ and ten first self-extensions. The source and target computations use the full modules over Γ. [Presentations and complete extension tables](../../../results/gorenstein-symmetry-counterexample/volume-extension-and-three-tensor-rows.md)

A second scalar point will supply source modules. Put F₁=N(ℚ,1). Both derived tensors of J with this point in the corresponding left and reflected right orientations vanish. On the scalar coefficient the original two-by-two Lie operator is (2−λ) times the identity, and reflection followed by field duality exchanges λ and 2−λ. In particular RHom(F₁,J)=0. Also RHom(F₁,U)=0. In the resolution of F₁ the test is r₁=s−z. On F it acts as d₀+z∧, which is contracted by the central direction. On D₀ its top image is the line zb, its middle kernel is the same line, and the three d₀ images fill the bottom. Exactness on F and D₀ gives exactness on U. [Scalar coefficient and central-character reflection](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md)

## Canonical implications

The cubic extension gives an ordinary receiver of projective dimension four whose higher added contributions vanish both on itself and on the entire original ideal. Its remaining positive comparisons are first extensions of known dimensions. The second scalar point is simultaneously orthogonal to these two targets.
