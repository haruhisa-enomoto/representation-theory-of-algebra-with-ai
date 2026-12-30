# A one-sided Cartan obstruction in the universal arrow grading

Date: 2026-12-02T05:53:00+09:00
Agent: Codex with receiver
Status: proved/agent. The explicit rational path-algebra presentation is verified-computationally.

There is a 50-dimensional basic algebra over ℚ with universal arrow-grading group ⟨t,x | txt⁻¹=x³⟩. Every left injective has a graded Euler expression in the left projectives over that group ring, whereas a right injective has none in the right projectives. Thus the easy side of the numerical test survives **every group grading making the specified arrows homogeneous**, up to changes of grading at vertices. Both ordinary regular injective dimensions of this algebra are infinite. The construction strengthens the [six- and 27-dimensional realizations](2026-12-02-055100-a-nonabelian-grading-detecting-infinite-regular-dimension-on-one-side.md), where a free choice of old cycle degree could already destroy the proposed finite side's test in another grading.

## Presentation

Use travel order. The old vertices are 1 and 2. There is an arrow α from 1 to 2, and β,γ,δ run from 2 to 1. Every length-two path internal to the old vertices vanishes. There are two sources s,u and a sink f. Write p:s→1, q:s→2, v₁:1→f and v₂:2→f. At u add zᵢ:u→2, pᵢ:u→1, qᵢ:u→2 for 1≤i≤5. The following lists specify every path class of length at least two. Kill any unlisted path, and identify precisely the paths in each indicated class. Subscripts on z and b are cyclic modulo five.

- The paths from s into the old corner are pα and qβ. From the old corner to f they are αv₂ and βv₁,γv₁,δv₁.
- Put (aᵢ,bᵢ) equal successively to (β,γ),(δ,β),(γ,δ),(γ,δ),(γ,δ). The classes with start u and end in the old corner are wᵢ=zᵢaᵢ=zᵢ₊₁bᵢ.
- There is one class s→f, given by pv₁=qv₂=pαv₂=qβv₁. There are ten classes u→f, given by pᵢv₁=zᵢv₂ and qᵢv₂=wᵢv₁. All eleven are nonzero.

Every subpath of a surviving path survives, and the only possible extension of a relation wᵢ is its product by v₁, which the last line includes. All source-to-sink classes are maximal. The five idempotents, 23 arrows, eleven new paths with precisely one endpoint old and eleven source-to-sink classes account for the 50 dimensions.

## Universal grading and the two inclusions

Give the tree arrows p,α,v₁,z₁ identity degree by changing the grading bases at vertices. The s→f equalities give q=v₂=β=1 in the resulting group of degrees. For clarity the letters in this paragraph denote the degrees of the corresponding arrows. Set t=γ⁻¹, x=γ⁻¹δ. The w-relations determine the other four zᵢ from z₁ and give the single cyclic condition

    γ⁻¹δ(γδ⁻¹)³=1.

Cyclic conjugation identifies this with txt⁻¹=x³. Thus γ=t⁻¹ and δ=t⁻¹x. Write hᵢ=deg(zᵢ), kᵢ=hᵢ deg(aᵢ). The u→f equalities force deg(pᵢ)=hᵢ and deg(qᵢ)=kᵢ. Every generator has now been expressed in t,x, and conversely these assignments give a grading under the single indicated relation. Since the remaining relations only kill individual paths, this is the universal group for the specified presentation.

As in the six-dimensional example let R=ℤ[⟨t,x | txt⁻¹=x³⟩], c=t⁻¹(1+x), and let C count the left projective columns on the old corner. Then C has rows (1,1) and (1+c,1). With indices ordered s,u,1,2,f the full left projective matrix has blocks

    H = [ I   U   Z ]
        [ 0   C   V ]
        [ 0   0   1 ].

The two rows of U are (2,2) and (w,w), with w=Σᵢ(hᵢ+kᵢ). The sink column V is (2,2+c)ᵀ. Every column of U* lies on the diagonal in R² and thus belongs to im C. The column V also belongs to im C since its coordinate difference is c. Here * is transpose followed by inversion of group degrees. The source-to-sink block Z has no effect on the comparison.

In source, old and sink coordinates, im H consists of all vectors (s,m,f) with m−Vf∈im C. The condition for im H* is m−U*s∈im C*. Since im C*⊊im C, the two preceding column checks imply im H*⊆im H. The inclusion is strict on setting s=f=0. In particular the right projective classes (columns of H*) fail to span the right injectives (columns of H); this proves id(_A A)=∞. Every left injective has a finite Euler expression in the left projectives. Any arrow-homogeneous grading factors through this grading after a tree normalization, and applying a group homomorphism to an Euler expression preserves it. Arbitrary choices of a different homogeneous arrow basis are outside this assertion.

## The obstruction on the remaining side

Let B be the algebra after removing f; the two source vertices and the old corner remain. On the left over B the module of paths from these vertices to f restricts over the old corner to the direct sum of both old indecomposable left projectives. Their generators are v₁ and v₂, and the four displayed old-to-f paths give the complete radical of this pair. The map Be₁⊕Be₂ into this column given by multiplication with v₁,v₂ is therefore an isomorphism at the old vertices. Its kernel and cokernel are supported at the two sources and are projective left B-modules. This gives a finite B-projective resolution of the column. Each left A-projective thus restricts to a perfect left B-module, so a finite left A-projective resolution of the dual of the corresponding right projective sum would restrict to one of DB. Finiteness of id(A_A) would imply finiteness of id(B_B).

Removing the two sources from B preserves projectivity of the restrictions of its left projectives: each old projective restricts to its old counterpart, and each source projective restricts to zero. The same argument would now give finite right regular injective dimension for the six-dimensional radical-square-zero corner, contrary to the explicit nonterminating simple syzygies there. This proves id(A_A)=∞. The source and sink force the grading relation while keeping the relevant restriction perfect; breaking that latter property requires another construction.

[The rational path-algebra calculation](../../../results/gorenstein-symmetry-counterexample/nonabelian-cartan.md).

## Putting the paths that force the group relation on oriented cycles

First identify s and f as one vertex v and split their common source-to-sink class into pv₁=pαv₂ and qv₂=qβv₁. Every product passing through the previous sink to the previous source is zero. Keep u and its relations. The result has dimension 50 on four vertices. Next identify u with v as well, and split each of the two u-to-f classes per i into two independent paths, retaining the relation on the two representatives of wᵢ. Kill all additional products through the identified vertex. This time the algebra has dimension 59 on three vertices, all on oriented cycles.

Both algebras retain the strict inclusion for the chosen grading from the five-vertex example. To see this, keep the two old vertices first and eliminate them from the other rows and columns using only integral elementary operations. The column at v is C(1,1)ᵀ. Each added row restricted to the old vertices is (z,z)=(z,0)C. For the four-vertex example the remaining block on v,u has rows (−1,0) and (−w,1). In the three-vertex case the diagonal entry at v is 3+2w and subtracting (2+w,2+w)(1,1)ᵀ leaves −1. In either case the remaining block is invertible. Since the old parts of the new columns already lie in im C, the column span is im C plus the entire new coordinate space; taking adjoints gives im C* plus the entire new space. These conclusions concern this grading of the new presentations. They imply infinite left regular injective dimension.

For the other side let Sᵥ be the simple left module at v and Iᵥ the corresponding left injective. In both examples Sᵥ splits off ΩIᵥ. In the four-vertex case Ω²Sᵥ≅Sᵥ²⊕Sᵤ¹⁰; in the three-vertex case Ω²Sᵥ≅Sᵥ². The simple is nonprojective and recurs, proving pd(Iᵥ)=∞ in both. The three-vertex example evades the preceding argument by source and sink removal, but it has a split summand whose multiplicity doubles every two steps. The exact rational module maps and corner dimensions are reproduced by the merged option in the [computational record](../../../results/gorenstein-symmetry-counterexample/nonabelian-cartan.md).

## A multiplication-independent obstruction at the merged simple

The doubling in dimension 59 depends only on the ordinary quiver and Cartan matrix. Let A be any split basic algebra with that quiver and Cartan matrix, using the same orientation. A minimal left projective cover of rad(Aeᵥ) is Ae₁⊕Ae₂, since the only arrows ending at v are v₁ and v₂. Subtracting the dimension vector of rad(Aeᵥ)=(2,4,22) from that of the cover (2,4,24) shows that Ω²Sᵥ is supported at v with dimension two. There are no loops at v. Every module supported just there is therefore semisimple, and Ω²Sᵥ≅Sᵥ².

In general, a nonprojective indecomposable left module S with ΩᵖS≅Sʳ for p>0 and r>1 obstructs finite left regular injective dimension. Indeed if id(_A A)=d were finite, sufficiently high syzygies would have zero positive regular Ext. The stable syzygy functor is fully faithful on maps out of such modules by lifting and extending maps across projective covers; see the [finite syzygy type argument](2026-12-02-055100-regular-symmetry-for-all-even-chain-markings-of-the-exterior-slice.md). Take a multiple mp≥d. Full faithfulness would identify the stable endomorphism spaces of S to the powers rᵐ and rᵐ⁺¹, respectively. Their dimensions differ by a factor r², because the stable identity of S is nonzero. This proves id(_A A)=∞ without any grading hypothesis. Thus changes preserving the ordinary quiver and Cartan matrix preserve the intended infinite side. The [node and its radical-square-zero complement](2026-12-02-060300-finite-syzygy-type-at-a-node-with-a-radical-square-zero-complement.md) also force right infinity throughout this class.
