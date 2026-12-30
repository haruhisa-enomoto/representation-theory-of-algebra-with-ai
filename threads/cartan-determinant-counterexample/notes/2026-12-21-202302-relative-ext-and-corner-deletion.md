# A relative grading for the Ext algebra of omitted simples

Date: 2026-12-21T20:23:02+09:00
Agent: Codex
Status: proved/agent, not owner-checked.

The theorem, including the delayed Tor test, and the relative weight argument
are from [tqyqiqi1509/CDC-conjecture-progress](https://github.com/tqyqiqi1509/CDC-conjecture-progress/tree/1f99b8d16cbb133f9fb305c24d63803baf7b06fc),
[round 4](https://github.com/tqyqiqi1509/CDC-conjecture-progress/releases/download/december-progress/CDC_Astra6.3.new_round4.zip)
(SHA-256 c8a4374dfcb282f2a6841d5d6666e66cd055b9360f9811a63a5ddc375794eb27),
`materials/cdc_dg_1216/29_hereditary_deleted_sign.md` §§1,3 and
`30_deleted_gd_two_sign.md` §§1–4. This audit gives a direct coalgebra
argument for the change of variables and keeps the division-ring lengths.

## Statement

Let A be basic finite dimensional over a field, e a nonempty proper sum of
primitive labels, B=eAe and D=A/AeA. Suppose A and B have finite global
dimension, gldim D≤2 and D/rad D is separable over the field. Write S for the
sum of the omitted simple right modules, one of each. Write H and K for
Ext*(S,S) over A and D respectively. Restriction embeds K in H.

If H/K is supported in degrees m+1 through 2m+1 for some integer m≥1, then
det C(A)=det C(B). In fact for the right-simple, projective-column Cartans
the omitted principal block L of C(A)⁻¹ satisfies

    C(D)L − I is nilpotent.

For m=1 it suffices that gldim A≤3. More generally it suffices that
Torᵢᴬ(D,D)=0 for 1≤i≤m and Extᴬʲ(S,S)=0 for j>2m+1. Thus when
gldim A≤5 only Tor₂ needs checking, since Tor₁ always vanishes.

## Restriction and weights

Put I=AeA. We have I²=I, hence Tor₁ᴬ(D,D)=0. More generally the indicated
Tor gap gives the same gap for S in the first variable by associating
S ⊗ᴸ_D (D ⊗ᴸ_A D) and filtering by homology of the inner complex.
The change-of-rings sequence with terms Ext_D^p(Tor_qᴬ(S,D),S) converging
to Ext_A^{p+q}(S,S) then identifies restriction through degree m and
gives injectivity at m+1. In particular m=1 gives the asserted embedding
in all degrees as K vanishes above two.

Set E=End(S), the product of the residue division algebras. Take strictly
unital minimal A∞ models over E. To specify the compatibility used here,
one can compute the derived endomorphisms by bar cochains
Hom_k(S ⊗ A^⊗n,S) and similarly for D, with cup composition. Precomposing
with the quotient on bar inputs gives a dg algebra map inducing restriction
(the bar resolutions compare by applying the quotient on every factor).
The cochains model derived endomorphisms by the cap action on the bar
resolution, a quasi-isomorphism by postcomposition with its augmentation.
Both contain the same E in degree zero. Since E is separable, the splittings
into boundaries, cohomology representatives and a complement of cycles can
be made E-bilinearly, fixing E. Homotopy transfer with these contractions
gives the operations and the strictly unital comparison f from K to H
by composing inclusion, restriction and projection at the A∞ level.
All positive inputs have positive output for both the morphism and the
operations. Thus we can work on the reduced tensor coalgebras over E,
with a letter of Ext degree q in degree q−1.

Identify K with its linear image and choose a graded E-bimodule complement N.
Extend the coalgebra map for f to an automorphism of the reduced bar
coalgebra of H as follows. Take linear part the identity, and for higher
components use those of f after projecting each input onto K. This is
invertible by induction on tensor length. Conjugating the bar differential
by this automorphism makes the K subcoalgebra a subcomplex with exactly its
own bar differential. This also handles words of arbitrary length in Ext¹.

An operation of arity r≥2 on positive inputs of degrees qᵢ has degree of
output 2+Σ(qᵢ−1). With one N input the output has degree ≥m+2 and so
belongs to N. With two or more it would have degree ≥2m+2 and vanishes.
Thus the bar differential preserves the number of N letters. This is the
relative grading. Giving every positive letter weight one would in general
fail already on products internal to K.

## Finiteness and the integral inverse

Here is the compactness argument on the required side. The cone of
Ae ⊗ᴸ_B eA → A is bounded with finite cohomology because B has finite
global dimension. Its restriction on the right to e is acyclic, so by
truncation and composition series it belongs to thick(S). Applying
RHom_A(−,S) gives a perfect left H-module, isomorphic to RHom_A(A,S)
by adjunction since Se=0. It is the augmentation E. Indeed its cohomology
is the regular left E in degree zero by basicness, and every minimal module
operation involving positive algebra inputs would land in positive degree.
Consequently the direct-sum bar E ⊗ᴸ_H E has finite total homology.

For K the same bar has homology in degree zero with length matrix C(D).
For details, the contravariant RHom_D(−,S) identifies thick(S) oppositely
with perfect left K-modules by the representable identity on S extended
by cones and summands. It takes the projective p_i D to E p_i, using p_i
also for the matched idempotent of E. Therefore
RHom_K(E p_j,E p_i) has just p_j D p_i in degree zero. The relative bar
resolution identifies these Hom cochains with the left p_i E-dual of
p_i (E ⊗ᴸ_K E) p_j. This dual is exact and faithful, using products over
word lengths. Its right division length is [p_j D:S_i]. This proves the
assertion without assuming a splitting field.

For an E-bimodule use the matrix of left division lengths of its blocks.
These matrices multiply under tensor over E. Put Q=Σ(−1)^q [N^q].
At fixed weight b filter the bar by the sum of Ext degrees of the b new
letters, using the decreasing filtration by lower bounds. This is finite.
Every operation involving a new letter raises the sum strictly. The remaining
differential acts separately on b+1 old runs, including empty runs. Künneth
over E now gives a finite homology page with Euler matrix

    C(D) (−Q C(D))^b.

The sign comes from suspension. Only finitely many weights have nonzero
homology by compactness and the direct sum decomposition. Thus Q C(D) is
nilpotent. Since left division lengths of Ext^q(S_j,S_i) count copies of
the i-th projective in term q for S_j, L=C(D)⁻¹+Q. This proves nilpotence
also for C(D)L−I and gives det L=1 by the global-dimension-two theorem
(Claim 6 with the whole algebra). Jacobi gives det L=det C(B)/det C(A).
Right and left composition determinants agree by diagonal rescaling and
transposition of the primitive dimension table.

## Canonical implications

The test permits old Ext¹ and Ext² together with new Ext² and Ext³.
It neither supplies a finite-global-dimension corner nor requires the
crossing modules of Claim 28 to have projective dimension at most one.
If new degrees two and four both occur, two new degree-two inputs can
produce degree four. The weight argument alone no longer applies.
