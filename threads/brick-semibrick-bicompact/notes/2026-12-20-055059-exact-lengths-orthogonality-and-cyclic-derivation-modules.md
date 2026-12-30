# Exact lengths, orthogonality, and cyclic modules of derivations

Date: 2026-12-20T05:50:59+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument in the 2026-12-19 Démonet campaign. For
the additive weight on finitely generated modules use
2026-11-28-135727-finite-slope-filtrations-of-modules-at-an-irrational-cut.
For F, the common vector, and the extension images use Claims 95 and 96
and 2026-12-13-005445-the-common-limiting-weight-on-the-two-sides-of-the-simple-target.
The standard terminology of normalized length functions
occurs e.g. in Hanfeng Li, Bivariant and extended Sylvester rank
functions, [arXiv:1901.07158v2](https://arxiv.org/abs/1901.07158v2), arxiv-source.tex, §4, lines 920–938. We give all the arguments here. Equality of the two
ranks remains open.

## Length on arbitrary modules

Use the simple target B⊂F and strict separator θ. The two additive
weights b_l,b_r on finitely generated left, respectively right,
F-modules extend to length functions on arbitrary modules by
the supremum on finitely generated submodules. In particular both
are exact, with values in [0,∞], and b_l(F)=b_r(F)=b. For b>0
they give normalized length functions after division by b.

Here are details for b_l. It is monotone on finitely generated
submodules of finitely generated modules by additivity. It also
does not increase on taking quotients with arbitrary kernels,
by the finite-submodule formula. Namely for a finite generating
B-submodule U of X with X/U a directed union of finite objects in t,

    b_l(X) = −sup { θ[V] : U⊆V⊆X, V finite over B }.

One may always take a finite B-span of a tuple of F-generators.
Projecting V under the quotient cannot decrease its θ-value since
the finite submodule in the kernel belongs to f.

Fix such X and a submodule Y⊆X. Write Y as the union of a directed
system of submodules Y_i. Then

    b_l(X/Y) = inf_i b_l(X/Y_i).

For any finite submodule V of X/Y containing the image of U, take
a finite B-submodule V'⊂X containing U and mapping onto V. Its
intersection with Y is already in some Y_i. Hence its image in
X/Y_i is isomorphic to V and gives b_l(X/Y_i)≤−θ[V]. Take the
supremum of θ[V] to prove the remaining inequality. In particular
on taking all finitely generated Y_i one gets b_l(X)=b_l(Y)+b_l(X/Y).

For an arbitrary inclusion Y⊂X take finitely generated X'⊂X and
apply the last result with Y∩X'. The lengths on the two terms
converge increasingly to those on Y and X/Y. Indeed every finitely
generated submodule of either is contained in such an intersection
or such an image, respectively. This gives exactness. Dualize the
proof over the opposite algebra for the right function.

## Orthogonality criterion

For a matrix x∈F^{n×m} let

    p(x)=b_l(F^{1×n}x),        q(x)=b_r(xF^{m×1}).

Then p=q on all matrices if and only if for each m one has

    b_l(L)+b_r(K) ≤ m b                                            (1)

whenever L⊆F^{1×m} is a left submodule, K⊆F^{m×1} a right submodule,
and LK=0. It suffices to test finitely generated pairs.

Indeed in the finitely generated case write L=F^{1×n}x and
K=yF^{v×1} for xy=0. Exactness gives q(x)+q(y)≤mb. This proves (1)
if the functions agree, and (1) on finitely generated pairs gives
the full assertion by suprema. Conversely take L=F^{1×n}x and
K=ker(x:F^{m×1}→F^{n×1}). Then b_r(K)=mb−q(x), so (1) gives
p(x)≤q(x). Interchange sides to get the other inequality.

In particular equality gives the exact identity

    b_l(L)+b_r(Ann_r L)=mb                                          (2)

for every finitely generated left submodule of a finite free
module, using the common annihilator among columns.

## Cyclic modules of derivations

For a finitely generated right module W and a derivation
d:B→F⊗ₖW for the two outer B-actions put

    Z = [d]F ⊂ HH¹(B,F⊗ₖW),

using right multiplication in the first factor. For a finite
exhaustion D T_j⊂W, starting with a generating submodule and
containing the coefficients, write I_j⊂F for the images in the
extension length formula of
2026-12-12-235028-subobjects-quotients-and-two-lengths-in-the-tilted-heart.
These are finitely generated left ideals, decreasing with j,
and m(d)=inf_j b_l(I_j). We also have

    b_r(Z)=inf_j { b−b_r(Ann_r I_j) }.                             (3)

Consequently p=q would imply b_r(Z)=m(d). In general (3) and the
extension formula compute the infima of q(x_j) and p(x_j),
respectively, for a column x_j of generators of I_j.

In fact HH¹ here is the filtered colimit of the groups
Ext¹_B(T_j,F), by finite dimensionality of B and the elementary
cocycle description. Let d_j be the class at j. It is a map
T_j→F[1] in the tilted heart, with image I_j[1]. Thus d_j u=0
for u∈F precisely when right multiplication by u vanishes on I_j.
Here we use exactness of the inclusion of shifted F-modules
and the ordinary computation of their maps. Hence Z is a quotient
of F by the increasing union of the annihilators in (3). The
quotient formula proves the claim. When W=F this applies in
particular to double derivations of F restricted to B, with that
restriction injective on first Hochschild cohomology by epimorphy.
