# Two arbitrary separate powers with any number of square-zero variables

Date: 2027-01-01T06:43:21+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Write Tₘ=k[x]/xᵐ. For all m,n≥2 and any finite-dimensional S
with separable semisimple quotient and Loewy length l, we have

    gen.dim (Tₘ⊗Tₙ⊗S) ≤ l+3.                                         (1)

Thus whenever 1/m+1/n≤1/2 and h≥0, all three dimensions of

    Tₘ⊗Tₙ⊗T₂^{⊗h}

are h+4, over **every field**. In particular this includes every
abelian 2-group having exactly two elementary divisors larger
than two, in characteristic two. Indeed the upper bound in
(1) with l=h+1 is a representation-dimension bound by
self-injectivity. For the lower bound use the
[grid transfer](2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md)
and the
[reciprocal-sum criterion](2027-01-01-032516-a-reciprocal-sum-suffices-for-the-top-grid-dimension.md)
on the two long coordinates. There is a detected parameter
product of degree one for this grid, unchanged on adjoining
chains with only a single vertex.

The idea is to use monomorphism chains over Tₙ as a coefficient
category for the layer argument. Although this category is in
general infinite, it has a finite additive class giving proper
resolutions in one step and closed under syzygies.

## A general coefficient criterion

Retain the notation for chains and compression from
[the monomorphism approximation](2027-01-01-064216-monomorphism-chains-and-tensor-products-with-a-nilpotent-radical.md).
Suppose a finite additive class 𝒱 of monomorphism chains of
length m over D has the following properties.

* It contains the projectives in the ordinary category of
  chains and is closed under syzygies taken there.
* It is closed under deleting terms from the end and padding
  the same number of zeros at the beginning.
* Every monomorphism chain of length m has a resolution of
  length ≤b by 𝒱 which stays exact under Hom from 𝒱.

Then

    gen.dim (Tₘ⊗D⊗S) ≤ l+2+b.                                       (2)

Use the quotient tests Cₛ(q) of the monomorphism approximation
for q:P→V with V in 𝒱, over D. These are monomorphism chains
over D⊗S and form a finite additive class 𝒲 after closing
under sums and summands. The shift condition on 𝒱 ensures
the same condition on 𝒲.

We explain why the simultaneous
[layer argument](2027-01-01-032926-resolving-the-layers-simultaneously-and-a-tensor-product-bound.md#the-layer-criterion)
applies with the restriction to monomorphism chains, giving
proper 𝒲-resolutions of length at most b+l−1 there. Let
E=S/J for J the radical of S. At layer s take the class
𝒱⊗E, closed under summands, restricted to the blocks of E
acting nontrivially on J^{s−1}/Jˢ on the left. These are the
only possible blocks in ΦₛX, since multiplication by J^{s−1}
detects a nonzero class there. Equivalently apply the block
argument from that note to opposite rings.

Each ΦₛX is itself a monomorphism chain, as proved in the
monomorphism approximation. Thus it has resolution dimension
at most b with respect to the layer class, by restriction,
induction and separability as in the layer argument. The
required test for an epimorphism on that layer from an ordinary
projective is a summand of one of the Cₛ(q), by taking
projective covers. Conversely any unnecessary block at the
s-th layer contributes a lower test: if a projective S-summand
P′ of S has P′J^{s−1}=P′Jˢ, then P′J^{s−1}=0, and the
corresponding component of Cₛ(q) is simply P⊗P′. It is
already a test from the projectives at its last nonzero layer.
For a retained simple block the top of the test at layer s
is the specified V tensored with that block. This follows
directly from the quotient formula: in P⊗S/Jˢ an element
killed by J^{s−1} modulo K⊗J^{s−1}/Jˢ, K=ker q, has image
in V⊗E annihilating J^{s−1}/Jˢ, hence zero on the retained
blocks.

All lower layers of Cₛ(q), restricted to D-chains, are sums
of copies of P, V and K. Indeed the subspaces of S/Jˢ killed
by Jᵃ and those carried into J^{s−1}/Jˢ by Jᵃ form two flags.
A common adapted basis gives precisely the calculation in
[the tensor product part of the layer argument](2027-01-01-032926-resolving-the-layers-simultaneously-and-a-tensor-product-bound.md#the-tensor-product-calculation).
It applies to the whole chain, since P and K are fixed
chains and only the spaces in the S-coordinate are split.
Thus these layers belong to the corresponding layer classes
by the first hypothesis and separability.

The proof by proper approximations now stays within
monomorphism chains. Each step is epic on all layers and
its kernel remains a monomorphism chain as a subchain.
The layer resolutions decrease by one while positive and
remain at zero thereafter. The highest nonzero layer is
removed at the next step once its resolution dimension
is zero. After b+l−1 steps this leaves just the bottom
layer in its prescribed class. This proves the claimed
proper resolution bound. Passing to compression and using
the short exact sequence (2) of the monomorphism approximation
gives (2) here by the same second-syzygy argument.

## The one-step resolution

Take D=Tₙ with variable y, and H the linearly oriented
path algebra for m positions. Monomorphism chains over D
are precisely the H⊗D-modules which are projective over H:
any chain of inclusions of vector spaces splits into the
constant suffix chains. Let 𝒱 consist of sums and summands of

    P⊗Tₙ/(yⁱ),           P projective over H,     1≤i≤n.

This is closed under shifts of chains in the required sense,
and the syzygy condition follows by replacing i<n by n−i.

For X projective over H let F(X) be the compression in the
y-direction of

    X → yX → ⋯ → y^{n−1}X

with arrows multiplication by y. Each term is projective
over H, being a submodule of an H-projective. Each surjection
therefore splits over H. Splitting these surjections successively
exhibits F(X) as a sum of the indicated members of 𝒱.
We have the usual flag sequence

    0 → F(yX) → F(X) → X → 0,

where the last map sums the entries and a vector in position i
of F(yX) goes to its negative in position i of F(X) and itself
in position i+1. The first term is in 𝒱 as well. Every map
P⊗Tₙ/(yⁱ)→X lifts by placing the image of P in the initial
position, since this image is killed by yⁱ. This proves
properness. Thus (2) gives (1).
