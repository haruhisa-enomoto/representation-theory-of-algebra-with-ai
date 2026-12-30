# Smooth lists of monomorphisms omitting projective stalks

Date: 2026-12-29T14:48:15+09:00
Agent: Codex /root/dg, extending a strategy of Codex /root/systems.
Status: proved/agent. No independent audit or owner check.

Suppose A and B are split basic weakly symmetric algebras without projective simples over an algebraically closed field, and F from A to B, G from B to A are exact biadjoint functors of a stable equivalence of Morita type. Write D(X) for the disk X→X in degrees 0 and 1, S(X) for the stalk 0→X in those same degrees. Regard monomorphisms as graded modules over A⊗k[x]/x² with x in degree one, retaining their actual maps rather than taking a homotopy category. We take all maps commuting with x, and the entry in the Hom matrix H at (X,Y) records the homogeneous maps X→Y with t to the power their degree. A shift by one raises degrees, and star is transpose inverting t. Thus raising a target by one multiplies a column by t.

For monomorphisms X=(M_X→N_X) and Y, with respective cokernels C_X,C_Y, we have

    H(X,Y) = dim Hom_flags(X,Y) + t dim Hom_A(M_X,N_Y).

Degree −1 maps vanish by injectivity of the target arrow. In particular ungraded indecomposability agrees with indecomposability as a flag, since the degree one maps are a square-zero ideal and the degree zero quotient is split, with finite-dimensional endomorphism rings. Two isomorphic flags as ungraded objects are already isomorphic as flags by taking degree zero.

Call D(P), S(P) trivial for ordinary A-projectives P. An object without nonzero trivial direct summands is called reduced. Both M_X and C_X are projective-free for a reduced flag, because a projective summand of M_X splits off as a disk by injectivity, and one of C_X splits off as a stalk by projectivity. The indecomposable reduced objects on both sides are in bijection by F,G followed by removal of trivial summands. Indeed the tensor errors on flags are sums of trivial objects, seen by splitting monomorphisms of vector spaces into disks and stalks. The functors preserve trivial objects so are inverse on the additive quotients. Krull–Schmidt gives the assertion. The ordinary nonprojective summands of cokernels match by stable labels.

## Smooth lists

Begin with any finite list of reduced flags on both sides, including for every projective P_i over each side the flags

    S(R_i), S(S_i),   Y_i=(rad P_i→P_i),    Z_i=(soc P_i→P_i),

where R_i=rad P_i, S_i=top P_i=soc P_i, L_i=P_i/soc P_i. Include all their reduced correspondents, and include all trivial indecomposables. Enlarge on side A by repeated radical images as in [the simultaneous lift](2026-12-29-133642-simultaneous-lifts-of-two-ordinary-endomorphism-algebras.md#choosing-the-list). Each next image is again a monomorphism. Indeed in the fixed two degrees the radical of the endomorphism ring is the sum of its degree-zero radical and all degree-one maps, and the image under that ideal is a graded submodule. Thus it is the direct sum of flags. After the enlargement the full opposite endomorphism algebra has finite global dimension, by the radical-image construction. On side B take the matching reduced flags and all trivial indecomposables. Its opposite endomorphism algebra also has finite global dimension by the Claim 48 adjunction argument. Explicitly the ordinary additive closures are carried to one another. Precomposition on contravariant modules over these finite additive categories is exact and preserves projectives by biadjunction. The composite contains the identity as a summand. Applying both functors in succession thus bounds each projective dimension on either side by the global dimension on the other side.

On either side now delete every S(P_i). The remaining opposite endomorphism algebra still has finite global dimension. For the restricted representables with target S(P_i) there is a projective resolution from the ordinary sequence of graded modules

    0→Y_i⟨1⟩→S(R_i)⊕D(P_i)⟨1⟩→S(P_i)→0.

The last map is inclusion of the radical plus the projection onto the first degree of the shifted disk. The kernel is the displayed shifted inclusion, up to a sign. All homogeneous maps into S(P_i) from a reduced flag factor through S(R_i), since in degrees zero and one of the Hom matrix these maps are from C_X and M_X respectively to P_i, and neither source has projective summands. From a projective disk, all maps factor through the disk term by projectivity. Thus on the restricted list this gives the claimed resolution. The same sequence on the full list resolves the simple functor at S(P_i) after appending the representable at S(P_i) and taking its head. Indeed the maps from the omitted stalk vertices that lift are exactly the radical maps of the projective category. Restriction to the smaller list takes all projectives to objects of finite projective dimension, and every module there is a restriction, by the usual induction along an idempotent followed by restriction. This proves finite global dimension.

Dually the radical maps from S(P_i) are induced from the sequence

    0→S(P_i)→Z_i→S(S_i)⟨−1⟩→0.

In fact a map from the stalk can only hit the last degree. For a reduced target, every map P_i→N_X sends the socle into M_X, since C_X is projective-free. The same holds for a disk and for every radical map into another projective stalk.

It matters that the flags are monomorphisms. For example (P_i→L_i) has neither trivial summand, but the projection to its first degree induces a surjection onto a shifted S(P_i).

## The inverse matrices

For either side write H for the reduced-list Hom matrix including the projective disks and H̃ for the full Hom matrix including also the projective stalks. All four determinants are ±1 by smoothness and [Claim 97](../CLAIMS.md#97-nonprojective-simple-counts-from-a-grading-on-one-algebra), since these endomorphism algebras are graded. Let Z be the matrix whose columns are the multiplicities of ordinary nonprojective stable labels in C_X, using the same row labels on both sides. All columns at trivial objects are zero. Use Z̃ when including the omitted zero columns at the projective stalks. Use R_A,S_A,L_A for the coordinate-column matrices at the three indicated lists of labels and similarly for B.

There is a common polynomial matrix K such that, on either side,

    K = Z̃ H̃⁻¹ Z̃ᵗ = Z H⁻¹ Zᵗ + (R−t S)(L−t S)ᵗ.             (1)

Indeed let U,V denote the matrices of F,G on the full ordinary lists, normalized as above. All coefficients are constant. The adjunction gives

    Uᵗ H̃_B = H̃_A V,       U H̃_A⁻¹ Uᵗ = (U V) H̃_B⁻¹.

The matrix UV−1 has image in the trivial vertices. Also Z̃_B U=Z̃_A. Sandwiching the second identity proves independence of the full expression in (1).

For the deletion, put the omitted projective stalks last. The two simple functor resolutions just proved give the last columns and rows of H̃⁻¹ as

    [ −r ]       [ −l*    1 ],
    [  1 ]

respectively, with

    r_i=e_{S(R_i)}+t e_{D(P_i)}−t e_{Y_i},
    l_i=e_{Z_i}−t⁻¹ e_{S(S_i)}.

Thus the leading block of H̃⁻¹ is H⁻¹+r l* by block elimination. Now Z r=R−t S and Z l=L−t⁻¹ S, proving (1). In particular for T_A=Z_A H_A⁻¹ Z_Aᵗ and its counterpart one has

    [t²](T_A−T_B) = S_B S_Bᵗ − S_A S_Aᵗ.

The trace of the right side is m−n. Equality of the two traces on the left remains open. On lists including stalks on all ambient modules the coefficient may be computed directly from those projective stalk resolutions, reproducing the candidate counts separately.
