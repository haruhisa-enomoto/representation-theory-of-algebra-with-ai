# Uniform dimension and simple objects in the opposite ind-category

Date: 2026-12-22T10:59:31+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let 𝒞 be any essentially small abelian category and put
𝒢=Ind(𝒞ᵒᵖ). For X in 𝒞 write Xᵒ for its image in 𝒢.
We use the convention of [Kanda on atoms as pro-objects](https://arxiv.org/abs/1810.04306v2)
(source lines 641–647, 1152–1180, 1333–1398), here
taking opposites to work with a Grothendieck category.
A nonzero object is monoform if it has no nonzero
subobject isomorphic to a subobject of any proper
quotient. Two monoform objects represent the same atom
when they share a nonzero subobject up to isomorphism.
We will also work with uniform objects, meaning nonzero
objects in which any two nonzero subobjects meet.
Every monoform object is uniform.

## The formula

Let g(X) be the supremum of the **finite** numbers of
nonzero subobjects of X in direct sum, taking value ∞
if these are unbounded. This is the uniform or Goldie
dimension with all infinite values identified. Then

    g(X) = Σ_S dim_{End S} Hom_𝒢(Xᵒ,S),                        (1)

where S ranges over the simple types of 𝒢 and we use
left dimensions, with the same convention at infinity.
More precisely, given finitely many maps to each of
finitely many simple types, independent over the respective
endomorphism rings, there are subobjects in direct sum
in X, **the same type repeated** for all the maps to a
fixed S. They may be chosen so the opposite quotient maps
from Xᵒ factor the given maps to the simples.

For the lower bound on the sum, a direct sum subobject
in X gives an epimorphism from Xᵒ onto the sum of the
opposites. Each summand admits an epimorphism to a simple
by finite generation. The resulting maps are independent
for each type.

Conversely fix an epimorphism P→S with P in 𝒞ᵒᵖ for each
of the finitely many types in use. Write S as the filtered
colimit of the quotients P/K_i by the finitely presented
subobjects of the kernel, using local coherence. The
transitions are epic. The given maps combine to an
epimorphism to a finite sum of simples. Otherwise a
nonzero map from that semisimple target to one of the
simples kills the image, contradicting independence.
By finite presentation of Xᵒ represent the maps to a
given S at one common stage. Eventually the resulting
map to the sum of the indicated stages is epic. Indeed
its cokernels give a filtered system of epimorphisms
with zero colimit and finitely generated initial term,
which forces eventual vanishing by taking the union of
the kernels. Pass to opposites. This proves the assertion.
One can use **any** presentation of S by such a system
with finitely presented terms.

## Uniform objects give simples

For uniform X the unique simple quotient S_X of Xᵒ is

    S_X = colim_{0≠U⊆X} Uᵒ                                   (2)

ordered by shrinking U. In fact the subobjects are
directed this way by uniformity. The colimit is nonzero
since the system is epic, starts at a finitely generated
object and never vanishes. A nonzero subobject of the
colimit is hit nontrivially by a map from some finitely
presented object. Factor at stage Uᵒ. The nonzero image
there has the form Vᵒ with U↠V in 𝒞. If the kernel in
U were nonzero, passing to it would kill the map. Thus
the map was already epic at that stage. This proves
simplicity. Uniqueness up to isomorphism, with dimension
one over the endomorphism division ring, follows from (1).

Uniform objects share a nonzero subobject up to
isomorphism iff they give the same simple by (2). One
direction is by cofinality. For the other, factor the
map from the second object opposite to this simple at
a stage of (2) for the first object, and use its nonzero
image there. In particular there is an injection

    atoms of 𝒞 → simple types of Ind(𝒞ᵒᵖ).

The residue division ring of the atom is End(S_X)ᵒᵖ.
Indeed morphisms between the pro-objects are the limits
over target subobjects of the colimits of Hom on source
subobjects, with composition by restriction. For X uniform,
any such class of a map to X can be restricted to land
in a given nonzero subobject by taking the inverse image.
If the class is nonzero its representative is monic,
since a nonzero kernel makes its class zero. This identifies
the endomorphism ring on the pro side with the ring of
essential maps used for the residue. This also explains
the opposite in the formula.

More precisely, a simple S occurs from a monoform object
iff it admits an epimorphism Xᵒ→S such that **no proper
subobject of Xᵒ in 𝒞ᵒᵖ admits a nonzero map to S**.
Indeed for a uniform X, (2) shows that
Hom((X/U)ᵒ,S_X)≠0 precisely if some nonzero subobject
of X embeds into X/U. For the forward implication factor
a nonzero map to the colimit at a stage. Its opposite is
a map from a nonzero subobject into X/U and must be monic,
since a nonzero kernel would kill the colimit map. The
converse uses the indicated embedding. Finally the test
in bold itself forces uniformity. Any disjoint nonzero
subobjects of X give two proper subobjects of Xᵒ with
sum Xᵒ, and one must have nonzero composite to S.

## The noetherian case

If X is noetherian, g(X) is finite. Indeed in any nonzero
subobject one can find a uniform subobject. If this
fails, split off disjoint nonzero subobjects successively
inside the remaining choice, producing an infinite direct
sum in the sense of strictly increasing finite partial
sums. Similarly a finite sum of uniform subobjects can
be chosen essential. The usual additivity of uniform
dimension on finite direct sums gives the finite bound.

For any simple S hit by Xᵒ with g(X) finite, a nonzero
uniform subobject U⊆X has S_U≅S. Use the presentation
of S by quotients of Xᵒ from the proof of (1). The
Hom spaces from those quotients to simples are decreasing
subspaces in the corresponding spaces from Xᵒ. They
stabilize simultaneously by the finite sum bound, and
their intersections are the spaces of maps from S.
Thus a sufficiently late stage opposite has uniform
dimension one and gives S.

Each nonzero noetherian object contains a monoform
subobject. See [Kanda](https://arxiv.org/abs/1112.6253v2),
source lines 305–337, for a filtration result. Here is
a short argument for the subobject assertion. Choose a
nonzero map to the given object from a subobject of it
with maximal kernel among all such maps. Its image H
is monoform, since otherwise a nonzero map from a
subobject of H to H with nonzero kernel, precomposed
on the inverse image, increases that kernel strictly.

Consequently when 𝒞 is noetherian, (2) is a **bijection**
from its atoms to the simple types of Ind(𝒞ᵒᵖ). Indeed
every simple there is hit by some Xᵒ and taking a monoform
subobject of the uniform U above preserves its simple.
There is no length hypothesis.
