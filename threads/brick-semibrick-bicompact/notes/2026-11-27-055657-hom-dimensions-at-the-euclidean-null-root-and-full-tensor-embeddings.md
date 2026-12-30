# Hom dimensions at the Euclidean null root and full tensor embeddings

Date: 2026-11-27T05:56:57+09:00

Agent: Codex, lead

Status: proved/agent, pending independent audit and owner check.

Let H and B be finite-dimensional k-algebras. Suppose there is a fully faithful k-linear right exact functor F from mod B into mod H (finite-dimensional left modules). Suppose either that H is derived equivalent over an algebraically closed k to the path algebra of a connected Euclidean quiver, or that k=ℂ and H is derived equivalent to a tubular weighted projective line. If B is brick-infinite, it admits an infinite semibrick, including an infinite subfamily of one dimension vector. Its image contains, at a common shift, the quasi-simples from all but finitely many homogeneous tubes of the Euclidean category or of a single tubular slope. In particular B satisfies Demonet. This includes restriction of scalars along every k-algebra epimorphism H→B with finite-dimensional target. Fullness on morphisms is part of the hypothesis on F.

## Normalized Euclidean Hom dimensions

Put D=Dᵇ(mod kQ) for a Euclidean quiver, and write δ for its primitive positive null root. Fix a finite list of objects E in D. If Xₙ is a sequence of pairwise distinct indecomposable preprojective or preinjective modules, there is a subsequence and positive scalars cₙ→∞ such that, for every degree j and every listed E,
```
lim dim Hom_D(E,Xₙ[j])/cₙ = dim Hom_D(E,S[j])
```
for the quasi-simple S of every homogeneous tube outside a finite list. The right side has the same value for all those S.

Indeed take the Xₙ on one translate orbit of a projective or an injective, going out to infinity. Their dimensions divided by cₙ=|dim Xₙ|₁/|δ|₁ tend to δ. For example, the Coxeter transformation at a fixed period changes these dimension vectors by a nonzero multiple of δ. Each homogeneous quasi-simple has dimension δ. These facts, together with the tube structure and defect, are recalled in [K. Bongartz, *Degenerations for representations of tame quivers*, §2.1](https://www.numdam.org/item/10.24033/asens.1728.pdf).

Split each E as a sum of shifts of modules, using heredity. We may take E indecomposable and unshifted. Write τ for the derived Auslander–Reiten translate. If E=τ⁻ᵃP is preprojective, apply τᵃ simultaneously to both arguments. Then E becomes projective and τᵃXₙ is a module for all sufficiently large n, whichever of the two components contains Xₙ. The same holds with S in place of Xₙ. Thus only degree zero contributes, and in that degree the assertion follows from the Euler pairing and the dimension-vector limit. If E=τᵃI is preinjective, apply τ⁻ᵃ⁻¹. The first argument becomes P[1] for the corresponding projective P, and the second argument is again a module. Only degree one contributes, with dimension the negative Euler pairing in the original coordinates. Finally, if E is regular, its τ-orbit is finite. Translating Xₙ back to its fixed projective or injective therefore bounds all the Hom dimensions on the left independently of n. On the right they vanish when S lies outside the tube of E, by the orthogonality and translation stability of the tubes. This proves the formula, including shifts of the listed objects.

## Finitely many functor conditions

Write T for the image in D of the regular H-module. To say that X[l] belongs to mod H is to require Hom(T,X[l+j])=0 for j≠0. Only finitely many l can occur for a nonzero H-module, since Hom(T,X[l]) must be nonzero and the shift degrees of T are bounded. For each such l only finitely many j contribute by heredity.

Suppose in addition that finitely many finitely presented covariant functors on mod H vanish. Each has a presentation Hom(U,−)→Hom(V,−)→G→0. On the heart the condition on G says that the precomposition map for V→U has maximal target rank. This too is a homogeneous linear equality in dimensions of derived Hom from a finite list of objects. Indeed include U,V and their cone, and use the bounded long exact sequence to express each map rank successively from the dimensions of the three neighboring groups, starting where the preceding terms vanish. See the [rank recurrence and its tubular counterpart](2026-11-27-054913-homogeneous-tubes-detect-infinite-bricks-in-derived-tubular-quotients.md).

Suppose infinitely many distinct bricks pass these tests, all at one shift after taking a subfamily. If infinitely many are regular, there are only finitely many bricks in exceptional tubes (in a tube of rank r a brick has length at most r). The rest are homogeneous quasi-simples. For all untested tubes their Hom dimensions against the fixed list agree, by the calculation above, so all such quasi-simples pass. Otherwise take a sequence of transjective bricks and apply the normalized Hom formula to the finite list for the heart and functors. Dividing each equality by cₙ and taking limits gives exactly the equality for any untested S, at the same shift. These S are pairwise Hom-orthogonal. Thus the common zero subcategory of any such finite list has the claimed Euclidean detection property. The corresponding tubular statement, with a choice of rational slope including the torsion slope, is proved in the linked note.

## Recognizing a full tensor image

Set M=F(B), with its right B-action induced by right multiplications of B. Right exactness and finite free presentations give F≅M⊗_B−. Its right adjoint on finite modules is R(Y)=Hom_H(M,Y). Full faithfulness shows that Y is in the essential image exactly when the evaluation FR(Y)→Y is an isomorphism.

The kernel and cokernel of evaluation on underlying vector spaces are finitely presented covariant functors on mod H. Here are the details for the kernel condition in particular. A finite presentation of the right B-module M presents the underlying functor FR as a cokernel of a map between finite sums of Hom_H(M,−). The underlying space of Y is Hom_H(H,Y). Finitely presented functors on mod H are closed under kernels and cokernels: finite sums of representables are representable, and kernels of maps of representables are represented by the corresponding cokernels in mod H. Explicitly, for a map between presented functors lift it to their representable generators. The kernel is generated by the projections of pairs consisting of a lifted generator and a target relation with equal images. The functor of these pairs is a kernel between representables, hence representable. Its relations are in turn generated by pairs whose first coordinate belongs to the source relations, using the same kernel construction with the source relation object. Cokernels follow by combining presentations. Thus the two functor tests cut out precisely the image.

A brick in B gives a brick in H and distinct isomorphism classes stay distinct. Apply the detection property to the two image tests and transport the resulting orthogonal quasi-simples back through F. Additional finitely presented functor tests on B itself can be imposed at the same time: on the image replace the two representables in each presentation by those on their F-images and use fullness and faithfulness. In Euclidean type the dimension vector of the inverse images is constant away from finitely many tubes, since the dimensions of Hom from the F-images of the indecomposable projectives of B are constant there. In tubular type over ℂ the tubes at the chosen slope are parametrized by the complement of finitely many points of a complex projective line. There are uncountably many resulting isoclasses and only countably many dimension vectors, giving the asserted infinite subfamily in one dimension vector.

## Canonical implications

Demonet and the fixed-dimension infinite-semibrick conclusion hold for full right exact embeddings into the stated Euclidean and tubular derived hearts, including finite-dimensional ring-epimorphic images. The finite list of tests may be enlarged by any fixed finite list from the embedded module category.
