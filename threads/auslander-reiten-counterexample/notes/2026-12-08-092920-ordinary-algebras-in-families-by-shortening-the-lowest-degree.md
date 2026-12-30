# Ordinary algebras in families by shortening the lowest degree

Date: 2026-12-08T09:29:20+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner review.

Let R be a commutative noetherian ring. Let Q be a unital dg R-algebra whose underlying R-complex is perfect, and X a Q-module with underlying R-complex R in degree zero. Write Q(k) and X(k) for derived extension to a residue field k of R. Suppose every Q(k) is connective, every X(k) is nonperfect, and

    Hom(X(k), X(k)[i]) = Hom(X(k), Q(k)[i]) = 0      (i>0)

in D(Q(k)). Then there is a single finite locally free ordinary R-algebra A with an augmentation A→R such that its residue character over every k is a one-dimensional simple of infinite projective dimension satisfying the same two vanishings. For R=ℤ the algebra is finite free. The construction works for an R-algebra with either module convention, taking the opposite of an endomorphism algebra when necessary.

Over a field the [scalar-vertex realization](2026-12-05-030726-ordinary-arc-witnesses-from-connective-dg-algebras.md) uses a basis at each step. Across a family the dimension of the bottom cohomology may jump. A generating set for the *top cohomology of the dual* works on every fibre simultaneously.

## One change of generator

Choose d≥0 so that every Q(k) has cohomology in [−d,0]. Such a uniform bound exists by perfection. A perfect complex has Tor amplitude in this interval when all its residue fibres do, by splitting contractible unit entries in a finite projective model locally at every prime. In particular its dual Qᵛ=RHom_R(Q,R) has Tor amplitude [0,d]. The top-cohomology base-change map

    Hᵈ(Qᵛ) ⊗ k → Hᵈ(Qᵛ ⊗ᴸ k) = D_k H^(−d)(Q(k))

is an isomorphism. It is just right exactness of tensor on the highest cokernel of a projective complex in [0,d]. The module on the left before tensor is finite. These uses of strictly perfect representatives of specified amplitude also follow from [Stacks Project, Lemma 15.76.2](https://stacks.math.columbia.edu/tag/0658).

For d≥1 take generators ξ₁,…,ξ_m of Hᵈ(Qᵛ). Form the triangular dg algebra with diagonal Q,R and joining bimodule Qᵛ. Use right modules and the orientations of the scalar-vertex construction. Its two representables u,v satisfy

    RHom(u,u)=Q,   RHom(v,u)=0,   RHom(u,v)=Qᵛ,   RHom(v,v)=R

up to the uniform opposite convention. Put w=v[d−1], and complete the map with components ξᵢ to a triangle

    w^m → W → u → w^m[1].

Then W⊕w is a compact generator because the triangle recovers u from W and w. Its dg endomorphism algebra Q′ is perfect over R, and its formation commutes with derived extension of scalars. Indeed all its terms are obtained by finite sums, shifts and cones from representables with R-perfect mapping complexes.

We check that the amplitude of every Q′(k) is [1−d,0] or smaller. Work over k in this paragraph. In the triangle computing RHom(W,w), the map k^m→H¹RHom(u,w) is surjective because the specialized ξᵢ span the entire dual of H^(−d)Q. Hence RHom(W,w) is supported in [1−d,0]. RHom(w,W)=k^m in degree zero and RHom(W,u)=Q. The only possible class below 1−d in End(W) is the kernel of

    H^(−d)Q → H^(1−d)RHom(W,w)^m.

This map is injective. Its components come from composing a bottom class x with the ξᵢ by multiplication in Q; evaluation at the unit gives ξᵢ(x). More explicitly these components first lie in H^(1−d)RHom(u,w) and its map to H^(1−d)RHom(W,w) is injective by the triangle, including d=1. Since the functionals span the dual, their simultaneous values separate x. Above degree zero both outside terms in the triangle for End(W) vanish. This proves the bound. Linear independence of the specialized generators was never needed.

Embed X at the first vertex as (X,0) and apply RHom(W⊕w,−). Maps from w to (X,0) vanish and maps from W are the original X. Hence the new module has underlying R-complex R in degree zero. This operation commutes with derived base change because its representing source is compact. On each fibre the first-vertex embedding is fully faithful and reflects perfection on these objects: its component cofiber functor sends u to Q, v to zero, and (X,0) to X. For the positive regular test maps from (X,0) to u give RHom_Q(X,Q), and maps to w give D_k X[d−1] in nonpositive degree by coinduction. The displayed triangle proves vanishing into W as well. Changing the compact generator preserves nonperfection and the self-extension calculation.

After at most d steps the endomorphism algebra has R-perfect underlying complex of Tor amplitude [0,0]. Its H⁰ is finite projective over R and the dg algebra is equivalent to this ordinary algebra by connective truncation. The transported module has the single cohomology module R. Its action on that module is an R-algebra character and specializes as claimed. A nonperfect finite module over an ordinary finite-dimensional field algebra has infinite projective dimension.

## What a single integral example implies

Suppose A is a finite free augmented ℤ-algebra and its augmentation line has the claimed vanishings and infinite projective dimension over ℚ and every 𝔽_p. Then for **every nonzero commutative ring T**, with Λ=T⊗A and M=T via the same augmentation,

    Extⁱ_Λ(M,M⊕Λ)=0 for i>0,             pd_Λ M=∞.

Here T has a unit. The line is simple when T is a field. To prove the assertion take the augmented bar resolution of ℤ over A. Its terms are finite free A-modules because the augmentation ideal is a finite free abelian group. The augmentation is split contractible as an augmented complex of abelian groups by the bar contraction. Its extension to any T resolves M by finite free Λ-modules.

For either target N=ℤ,A, its Hom cochain C in this resolution is termwise finite free over ℤ and begins in degree zero. Specializing a term computes Hom to the specialized target in the specialized resolution. For each i>0 the universal coefficient sequence injects Hⁱ(C)⊗k into Hⁱ(C⊗k). Rational and all prime-field tests therefore kill Hⁱ(C), a finitely generated abelian group. In degree zero H⁰(C) is free. Each boundary group is a subgroup of a finite free abelian group, hence free. Both the exact sequence onto the next boundary and the one from cycles onto cohomology split over ℤ in every degree. As a complex C is consequently homotopy equivalent over ℤ to H⁰(C) in degree zero. Tensoring the splitting with any T proves the two Ext vanishings over T, including nonflat base changes. If M had finite projective dimension over Λ, tensor its finite projective resolution over T with any residue field of T. The projectives are T-flat and M=T is free, so this would give a finite projective resolution over that field. The infinite-projective-dimension hypothesis passes from its prime subfield by faithful flat descent of a splitting of a finite syzygy presentation. This is a contradiction.
