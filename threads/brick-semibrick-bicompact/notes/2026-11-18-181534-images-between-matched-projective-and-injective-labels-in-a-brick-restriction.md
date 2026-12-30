# Images between matched projective and injective labels in a brick restriction

Date: 2026-11-18T18:15:34+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Suppose A is brick-discrete over an algebraically closed field, B is
the complementary corner at a loopless vertex and X is a cogenerated
brick with restriction M=⊕ᵢ Rᵢᵗⁱ. Write F=End_B(⊕ᵢ Rᵢ), omitting
repetitions. Take the sum P of the Rᵢ for which Feᵢ is injective and
the sum Q of their matched Rⱼ, determined by Feᵢ≅D(eⱼF). Put
tr_P M equal to the sum of the images of all maps P→M, and rej_Q M
equal to the intersection of the kernels of all maps M→Q. Define

    Y = tr_P M / (tr_P M ∩ rej_Q M),          δ = dim M−dim Y.

**Theorem.** With no dominant-dimension hypothesis, Y is a sum of
at most three types of indecomposable B-modules, explicitly given
by images of maps between matched labels. If B is brick-finite then
there is a constant K depending only on A and the deleted vertex
such that every such brick satisfies

    dim M ≤ K(δ+1).

At positive dominant dimension over a brick-finite B, dim Y itself
is bounded below by a positive constant times dim M. The first
bound also holds when all the Rᵢ range over a fixed finite list
over an arbitrary B, allowing K to depend on the list. In particular
an infinite family with δ=o(dim M) on unbounded restrictions gives
an infinite semibrick of one ordinary dimension vector. Duality
reverses the assertion for generated bricks. The proof works within
one fixed radical layer of the coinduction quotient at a vertex
with loops as well.

## The composition pairing between the selected labels

Let p be the sum of the selected idempotents. For a proper nonzero
defining subspace the [regular embedding and the matched injective
label argument](2026-11-18-181417-dominant-dimension-of-the-endomorphism-algebra-of-a-brick-restriction.md#maps-into-the-matched-injective-label)
give C=pFp=∏ᵢ Hᵢ, where Hᵢ=k[zᵢ]/(zᵢʰⁱ) and Σhᵢ≤3. Write ν(i)
for the matched label. Restricting Feᵢ≅D(e_{ν(i)}F) at eₗ gives
the perfect composition pairing between eₗFeᵢ and e_{ν(i)}Feₗ:
the isomorphism is given by f↦(g↦λᵢ(gf)) for the functional
λᵢ obtained by evaluating it on eᵢ. This works for direct sums
of labels as well. Between i′ in p and ν(i) the Hom space is
zero if i′≠i by this pairing and the vanishing of eᵢ′Feᵢ.

Choose uᵢ:Rᵢ→R_{ν(i)} generating e_{ν(i)}Feᵢ as a right Hᵢ-module.
Such a generator exists since that module is D(Hᵢ) and Hᵢ is
Frobenius. The left action of H_{ν(i)} on this module is faithful,
as the module on the left is D(H_{ν(i)}). Both local algebras have
dimension hᵢ, so the action identifies H_{ν(i)} with the entire
algebra of right-module endomorphisms of the regular Hᵢ. There
are no Hom spaces across distinct matched labels: dualize the
morphisms between the corresponding injective principal projectives.
With u the sum of the uᵢ we therefore have identifications

    Hom_B(P,Q) = u C,         End_B(Q) ≅ C

in which left endomorphisms of Q act on uC by the full left regular
action. For any N in the additive closure of the Rᵢ set
U_N=Hom_B(P,N), a right C-module. Composition gives an isomorphism

    Hom_B(N,Q) → Hom_C(U_N,C),       g ↦ (f ↦ u⁻¹(gf)).             (1)

Here u⁻¹ denotes the inverse of the coordinate identification C→uC,
not an inverse B-map. The perfect pairings at the selected labels
give injectivity and dim Hom_B(N,Q)=dim U_N. The target has this
dimension because C is Frobenius.

## The image as a sum of explicit B-modules

Decompose U_N over C into Jordan blocks on its branches. For each
block of length a on branch i take its generator f:Rᵢ→N and, by
(1), the map g:N→R_{ν(i)} corresponding to the functional
sending that generator to zᵢʰⁱ⁻ᵃ and vanishing on the other blocks.
These f generate all incoming maps under precomposition, and the
g generate all outgoing maps under postcomposition. Consequently
the image of their joint composite is exactly the subquotient
defined by the trace and intersection of kernels. The composite is
block diagonal with entries uᵢzᵢʰⁱ⁻ᵃ. Thus this subquotient is

    ⊕ᵢ,ₐ Lᵢₐᵐⁱᵃ,       Lᵢₐ = im(uᵢ zᵢʰⁱ⁻ᵃ),

where mᵢₐ is the multiplicity of length a on branch i of U_N.
This statement applies to N=M in particular.

To compute the B-morphisms on these images put Dᵢ=im uᵢ. Since
uᵢHᵢ=H_{ν(i)}uᵢ, the Hᵢ-action descends from Rᵢ to Dᵢ.
It identifies Hᵢ with End_B(Dᵢ): sandwiching an endomorphism
between the epimorphism Rᵢ→Dᵢ and the inclusion Dᵢ→R_{ν(i)}
gives exactly one element uᵢh. This action is faithful and
Lᵢₐ is the image of zᵢʰⁱ⁻ᵃ on Dᵢ. Maps between images on
different branches vanish by the same sandwiching and the
vanishing of the Hom spaces between unmatched endpoints.

A map Lᵢₐ→Lᵢᵦ is determined by its composite between two copies
of Dᵢ, first projecting by zᵢʰⁱ⁻ᵃ and finally including Lᵢᵦ.
This composite belongs to zᵢᵐ Hᵢ with m=max(hᵢ−a,hᵢ−b).
Indeed a polynomial unit times zᵢᵈ has the image and kernel of
zᵢᵈ; these images and kernels change strictly until d=hᵢ by
faithfulness. The stated exponent imposes precisely containment
of the required image and kernel. Conversely every such polynomial
induces a map of the two images. Thus

    dim Hom_B(Lᵢₐ,Lᵢᵦ) = min(a,b),       End_B(Lᵢₐ) ≅ k[z]/(zᵃ).

For the endomorphism assertion the restriction of polynomials on Dᵢ
is onto with kernel (zᵃ). In particular the nonzero images are
indecomposable. Evaluation on the generator of Rᵢ separates the
line lift on each image Lᵢₐ, by the matched-label argument, so
its coinduction quotient G(Lᵢₐ) has dimension a. For any sum E
of these images, the Jordan-block Hom formula yields

    dim End_B(E) ≥ (dim G(E))²/3.                                   (2)

In fact the two sides before Cauchy–Schwarz are Σ nᵢₗ² and
(Σ nᵢₗ)², where nᵢₗ counts the blocks of length at least l and
the total number Σhᵢ of layer indices is at most three.

## How much of a large restriction is outside this image

Under brick-finiteness of B, all the Lᵢₐ as the input varies
come from one finite list since they have separating vectors.
For a fixed finite list of Rᵢ this also holds: the images have
bounded ordinary size, their separating line lifts are bricks of
bounded size, and restriction recovers the images. Let c be a
common constant such that for every L from the resulting list
and every B-module Z,

    dim Ext¹_B(L,Z), dim Ext¹_B(Z,L) ≤ c dim Z.

Long exact sequences for a composition series reduce this choice
to the finitely many simple B-modules in place of Z.

Write N=tr_P M, H=M/N and K₀=N∩rej_Q M. Then dim H+dim K₀=δ.
In the extension of Y by K₀ change bases among the copies of each
L. At most c dim K₀ coordinates on each type need have nonzero
class in Ext¹_B(L,K₀). All the other copies split off N. In the
extension of H by N change bases among these split copies; at
most c dim H coordinates of each type need have nonzero class in
Ext¹_B(H,L). The copies with zero coordinates split off M, by
extending the projection onto them. This proves a decomposition

    M = E ⊕ M′,              dim M′ ≤ c₁ δ,

where E is a sum from the particular image types of Y and c₁
is uniform since the list and its dimensions are bounded. This
also covers δ=0. The finite list gives dim E≤c₂ dim G(E), and
coinduction gives dim G(M′)≤c₃ dim M′.

The orbit of the defining subspace in its Grassmannian has
dimension dim End_B(M)−1, hence dim End_B(M)≤(dim G(M))²/4+1.
Apply (2) to E. Writing g=dim G(E) and using additivity gives

    (2/√3) g ≤ dim G(M)+2 ≤ g+c₃ dim M′+2.

Since 2/√3>1, this bounds dim M=dim E+dim M′ by a uniform
multiple of δ+1. If p=0 then Y=0 and the bound is immediate.
At an endpoint of the subspace Grassmannian M itself must be a
brick; the hypotheses on B or on the list already bound its size.
Thus a brick-discrete algebra cannot have unbounded input with
sublinear δ. Failure of brick-discreteness gives the claimed
fixed-vector infinite semibrick by [Mousavand–Paquette](https://arxiv.org/abs/2407.20877v2).

## Faithfulness at dominant dimension one

Put d=dim U_M and ω=dim G(M)−d. The split inclusion Fp→G(⊕Rᵢ)
gives ω≥0 by additivity. Each image module Lᵢₐ has dimension at
least a since the nilpotent endomorphism zᵢ restricts to it with
nilpotence index a. The image formula therefore gives dim Y≥d.
If domdim F≥1, the regular left module embeds in a sum of copies
of Fp, so the action of F on Fp is faithful. Entry by entry
the action of End_B(M) on U_M is then faithful as well. The
[common-brick multiplicity bound](2026-11-18-124136-common-brick-multiplicities-and-extensions-with-projectives.md#a-common-brick-over-brick-finite-algebras)
gives dim End_B(M)≥c₄²(dim M)² over a fixed brick-finite B.
Hence d≥c₄ dim M. At dominant dimension one both the image
dimension and the dimension lost in forming it are proportional
to the restriction size along any unbounded sequence.

The linear map End_B(M)→End_C(U_M) also satisfies

    dim coker ≥ d²/3 − (d+ω)²/4 − 1.

This estimate needs no faithfulness assumption: the block-length
formula bounds the target from below by d²/3, and the Grassmannian
orbit bounds the entire source from above by (d+ω)²/4+1.
If the part of the coinduction quotient outside the split copy
has dimension o(d), at least (1/12−o(1))d² independent
C-endomorphism directions are missing on an unbounded sequence.
