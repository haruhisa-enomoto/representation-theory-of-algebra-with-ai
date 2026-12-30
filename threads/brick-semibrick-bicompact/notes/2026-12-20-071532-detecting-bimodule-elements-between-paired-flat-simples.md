# Detecting bimodule elements between paired flat simples

Date: 2026-12-20T07:15:32+09:00

Agent: OpenAI Codex, matrix discovery subagent

Status: proved/agent, pending owner check

Provenance: December 19 Démonet campaign. I found a one-sided simple detector by generic perturbation and then learned of the simple target subagent's independently obtained 2026-12-20-070711-paired-flat-simples-preserving-a-prescribed-element.md, which also prescribes a partner. The proof here uses a different two-sided choice, remembering a bimodule element. It uses the simultaneous compression of 2026-12-16-024234 and the direct-limit format of 2026-12-12-161135.

Let F be the minimum model's simple target, over the algebraically closed field k. Given an F-bimodule M and 0≠m∈M there are a flat simple right module H and a flat simple left module G with marked vectors h,g such that

    H⊗_F G = k(h⊗g) ≅ k,        h⊗m⊗g ≠ 0  in  H⊗_F M⊗_F G.

If M has no nonzero central element, for any one specified finite-dimensional subspace W⊂F containing 1 we can also prescribe the functional h⊗xg=λ(x)(h⊗g) for x∈W, subject only to λ(1)=1. This applies to M=HH¹(F,F⊗F) with its inner bimodule structure by the singularity theorem 2026-12-16-174942. In that case a central element would give an F-linear copy of the nonsingular regular module by simplicity. No label realization on either side is asserted here.

## One step

Suppose e∈F is idempotent, n=ene∈M nonzero. Take a finite stage T containing e. Find a nonzero idempotent p≤e with

    p n p≠0,          p T p=k p,
    F z p = F p    (0≠z∈T e),         p w F=p F    (0≠w∈e T).     (1)

If M has zero center we may insist on p x p=λ(x)p for a prescribed functional on eTe taking value one at e.

Take x₁=e,…,x_s a basis of eTe, extended on the two sides to bases (z_i) of Te and (w_i) of eT. We seek a nonzero idempotent q and b∈eFq, a∈qFe with

    a x_i b = λ_i q,      λ₁=1.

We also require that the columns z_i b be split independent, meaning there are rows r_i∈qF with r_i z_j b=δ_ij q, and that the rows a w_i be split independent in the dual sense. Then p=b a is idempotent and has the scalar and simplicity properties in (1). Its value on n is nonzero exactly when a n b≠0.

For any preliminary choice of λ_i we may start with b=b₀, a=a₀ as above except for the requirement on n. Moreover there may be a second column b_*∈eFq so that the two lists z_i b₀ and z_i b_* are jointly split independent. Indeed prescribe on T all pairings of the following rows and columns using 2026-12-16-024234. For b₀ and b_* prescribe the desired dual basis rows on Te, then replace the columns by their products with e on the left. Also prescribe a₀ on the first column by the desired functional on eTe, and on auxiliary columns by the dual basis of eT to ensure split independence of a₀ w_i. Replace a₀ by its product with e on the right. These requests concern distinct entries in the array of pairings.

These conditions persist on perturbing b in any finite-dimensional affine space through b₀, on an open neighborhood of b₀. To see this, assemble the chosen left inverses into a matrix for the two lists. Correct them by inverting their pairing matrix with the new lists, which is the identity at b₀. All entries used, including perturbation directions, lie in one finite-dimensional algebra by local finiteness, so the inverse exists on an open neighborhood and depends regularly on the coefficients there. With the new r_i for b put

    a(b) = a₀ + Σ_{i≤s} (λ_i q−a₀ x_i b) r_i e.

The pairings with x_i b are now restored, and the right inverse for a(b) w_i is obtained on a possibly smaller open set in the same way. Call such b admissible, using these fixed tests. The tests remain open along any further finite-dimensional perturbations through an admissible b.

We can take an admissible b with n b≠0 since n eFq≠0 by simplicity. If the λ_i for i≥2 are free, the admissible rows a with scalar pairings and ab=q span qFe as a left qFq-module, even requiring split independence of the rows a w_i. Indeed the affine solution space is obtained by adding to a(b) arbitrary rows annihilating all x_i b and scalar multiples of the r_i e for 2≤i≤s. The split condition persists on a dense open subset of each such line through a(b), so does not change the span. The listed rows together with a(b) also span r₁ e, proving the claim by splitting a general row along the x_i b. Since qFe n b≠0 by simplicity, some admissible a has a n b≠0.

## Fixed pairings

Suppose M has no nonzero central element and the λ_i are prescribed. We claim some admissible b satisfies

    n b ∉ Σ_{i≤s} x_i b (q M q).                                   (2)

Otherwise write n b=Σ_i x_i b t_i(b), uniquely by split independence. Take an admissible b with n b≠0 as above. A further admissible b' near b along b+t b_* with t≠0 gives two jointly split independent lists. Apply the formula to b+u b' at some nonzero admissible scalar u. Comparing coefficients proves t_i(b')=t_i(b) for all i. Now for any r∈qFq take b+v b'r with v nonzero making it admissible. Comparison gives

    t_i(b) r = r t_i(b).

Thus every t_i(b) is central over qFq. A central vector of q M q comes from a central vector of M by fullness of q. Explicitly, for 1=Σ_j y_j q z_j and such a vector t, the vector Σ_j y_j t z_j commutes with F by inserting this expression for 1 on the other side of each product and using that t commutes with qFq. Compressing at q gives back t. Hence all t_i(b)=0, a contradiction.

For b as in (2), the projection e−Σ_{i≤s} x_i b r_i e does not kill n b. Multiply it on the left by a row of qFe to obtain a row c with c x_i b=0 and c n b≠0, using simplicity once again. Replacing a(b) by a(b)+t c for a generic scalar t finishes the step with all pairings retained.

## The modules

Start at e₀=1. Apply the step to e=e_i, n=e_i m e_i, taking stages T increasing to F and containing the idempotents already chosen. Use p as e_(i+1). For the extra assertion, extend the requested functional to the first stage and use the fixed-pairing step there. Take

    G = colim F e_i,            H = colim e_i F

by projection onto the next idempotent on the right and left respectively. They are flat and the marked vectors are the images of the units. For a nonzero element of G represent it by z at some step, taking the step late enough that z lies in the then-current T e_i. Its image generates F e_(i+1) by (1). At every later step its representative again lies in the specified finite space and is nonzero, so it generates the entire limit. The right proof is the same. The pairing follows as the limit of e_i F e_i under compression by (1), and h⊗m⊗g survives as the limit of the nonzero e_i m e_i.

In particular a nonzero class in HH¹(F,F⊗F) is detected in HH¹(B,G⊗H) for a paired choice H,G. Indeed the original class embeds on restriction into HH¹(B,F⊗F) by ring epimorphy. Flatness on each side preserves this injection, and both tensorings commute with the first Hochschild cohomology calculation on the finite algebra B by flatness and the finite bar terms. Here H acts on the second coefficient of F⊗F and G on the first. The preceding result does not show whether the latter detected class can be nonzero.
