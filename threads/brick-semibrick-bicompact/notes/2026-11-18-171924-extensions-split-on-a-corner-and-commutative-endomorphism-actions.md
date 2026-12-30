# Extensions split on a corner and commutative endomorphism actions

Date: 2026-11-18T17:19:24+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be basic over an algebraically closed field. For an idempotent
e which is a sum of primitive vertices put B=eAe and R=A/AeA.
For a B-module D let J(D)=Hom_B(eA,D), I(D)=AeJ(D) and W(D)=J(D)/I(D).
For an A-module Y write U=Y/AeY, an R-module.

## Extensions with a split restriction

There is a natural exact sequence

    Hom_B(eY,D) → Hom_R(U,W(D)) → Ext¹_A(Y,I(D)) → Ext¹_B(eY,D),

with exactness at the two middle terms. The last arrow is restriction.
The first arrow extends a corner map by coinduction and passes to the
quotients. The second pulls back 0→I(D)→J(D)→W(D)→0 along Y→U→W(D).
Adjunction and the Hom sequence give exactness at Hom_R. Such a
pullback splits on e. Conversely, if an extension of Y by I(D) splits
on e, choose a retraction of its e-part onto D. The adjoint map from
its middle term to J(D) restricts to the inclusion of I(D). The
pushout along this inclusion therefore splits. Exactness of the
ordinary Hom sequence shows that the extension was one of the
displayed pullbacks. No exactness of coinduction is used.

Suppose D is a brick and Y is a brick with
Hom_A(Y,I(D))=Hom_A(I(D),Y)=0. If the cokernel of the first arrow
has dimension at least two, the nonsplit extensions from any pencil
there give a fixed-vector semibrick. For two extensions a map induces
scalars on their subobject and quotient, since maps from I(D) to Y
vanish. A map inducing zero scalars factors through a map Y→I(D)
and is zero. The two scalars must identify the corresponding
extension classes, giving zero Hom across distinct projective
classes and scalars on each middle term.

When D=Sⱼ is an ordinary simple on e, I(D)=Sⱼ. If Y has no Sⱼ in
its ordinary top or socle, it is the intermediate extension from
the corner deleting j. Whenever Y has a stability weight on that
corner, its extension by zero makes Y and Sⱼ simultaneously stable.
In particular this holds when the corner deleting j is brick-finite.
The classes [Y] and [Sⱼ] are independent. A weight taking values
1 on Y and −1 on Sⱼ, plus a large multiple of the simultaneous
weight, stabilizes all the nonsplit extensions. In the original
semistable category each has length two and its only possible
nonzero proper subobject is Sⱼ. The perturbation works uniformly
by the fixed ordinary vector. This argument also applies if Y's
joint top and socle support lies on a brick-finite corner omitting
j. Both facts use [intermediate extension and stability](2026-11-18-170245-corner-restriction-and-the-top-socle-multiplicities-of-large-bricks.md#a-proportional-alternative-at-each-deleted-vertex).

For any single deleted vertex i, even with loops, this gives

    dim Ext¹_A(Y,Sⱼ) ≥ tᵢ(Y) dim Ext¹_A(Sᵢ,Sⱼ) − dim Hom_B(eY,Sⱼ),

where tᵢ(Y)=dim Hom_A(Y,Sᵢ). Indeed U surjects onto Sᵢ to the
power tᵢ(Y), and Hom_R(Sᵢ,W(Sⱼ))=Ext¹_A(Sᵢ,Sⱼ) by the exact sequence
above with Y=Sᵢ. Composition gives the claimed lower bound. There
is a dual estimate with ordinary socles. In a minimum-rank Demonet
counterexample, for every brick Y with neither top nor socle label j,
Ext¹_A(Y,Sⱼ) and Ext¹_A(Sⱼ,Y) each have dimension at most one, by
the preceding stability argument and rank descent. Moreover at most
three such labels can have nonzero extensions in any one direction
from Y. Otherwise take four of them and the full corner on the
other vertices, which contains the entire top and socle of Y and is
brick-finite. Its stable weight for Y, extended by zero, stabilizes
all five bricks. Their classes are independent. The four-arrow
hereditary star on them has no paths of length two and yields a
common stable family by the [hereditary quiver construction](2026-11-18-162625-hereditary-quivers-on-orthogonal-bricks-and-their-yoneda-obstructions.md#ordinary-families-and-a-common-ambient-weight).

## Graphs on an orthogonal summand

For an ordinary loopless deletion, let Y=X(V,L) be a cogenerated
brick with V=eY, L⊆W(V), and let D be a B-brick orthogonal to V in
both directions. For any map f:L→W(D), its graph in W(V⊕D) defines
an A-module E_f with kernel I(D) and quotient Y. For nonzero f,g
the Hom between E_f and E_g is

    {(a,b)∈k² : b f = g a}.

In fact the corner map is diagonal by orthogonality, and its first
entry preserves L and hence acts by a scalar because Y is a brick.
The graph condition gives the formula. Thus dim L dim W(D)≥2
produces a fixed-vector semibrick. The preceding weight argument
applies when D is a suitable ordinary simple. For a looped deletion
or more than one deleted vertex exactly the same graph formula
holds with R-linear f,g. Common dimension here follows from the
fixed module L. In particular, in a minimum-rank Demonet
counterexample a cogenerated brick Y at a loopless i with tᵢ(Y)≥2
has every j≠i with Ext¹_A(Sᵢ,Sⱼ)≠0 in the top or socle of eY
as a corner module. Otherwise take D=Sⱼ. Here dim W(Sⱼ) is exactly
dim Ext¹_A(Sᵢ,Sⱼ) since R=k.

## A commutative endomorphism algebra on one summand

Continue with i loopless and assume A is brick-discrete. Let V
be indecomposable, with commutative H=End_B(V) acting faithfully
on G=W(V)≠0, and put J_H=rad H, S=J_H G and T=G/S. Then either
H=k[t]/(t³) and G is its regular module, or J_H²=0. In the latter
case a nonzero J_H acts by all maps T→S and dim H=1+dim T dim S.
For H=k the nonzero coefficient is a single line. In particular a
cogenerated brick over Vⁿ with n>1 forces noncommutativity of H.
This conclusion also holds for the dual orientation and for a
single successive radical layer of a looped deletion.

Choose a linear complement T₀ of S in G. Every complement U
generates G as an H-module by Nakayama's lemma. A radical element
preserving U kills it, since its values lie in S. Commutativity
then makes it zero on G, so it is zero by faithfulness. Each such
U gives a brick. The affine chart of complements has dimension
dim T dim S, and each brick orbit has dimension dim H−1. Thus
brick-discreteness and the injective evaluation J_H→Homₖ(T₀,S)
make this evaluation bijective. If dim T=1 then a vector in T₀
separates H, and the [endomorphism-kernel theorem](2026-11-18-171555-endomorphism-kernels-and-separating-vectors-at-a-deleted-vertex.md#the-algebra-acting-on-a-separating-vector)
gives the claimed alternatives.

If dim T≥2 choose a basis of T₀. The radical is spanned by elements
x whose values on this basis have just one possible nonzero slot.
Choose a different slot and an element y with arbitrary prescribed
value there. Commutativity gives xy=yx and the latter vanishes on
that basis vector. Thus x kills every element of S. This proves
J_H²=0 and identifies its action with the full rectangular matrix
space. The [graph and multiplicity argument](2026-11-18-171555-endomorphism-kernels-and-separating-vectors-at-a-deleted-vertex.md#actions-with-square-zero-radical)
now excludes Vⁿ when n>1, also in the cubic case. A nonfaithful
action already prevents a brick with this repeated corner.

## A finite list of orthogonal modules with commutative endomorphisms

If infinitely many pairwise nonisomorphic A-bricks restrict at a
loopless deletion to direct sums from a fixed finite list of
indecomposables with commutative endomorphism algebras, and distinct
types occurring in each sum are Hom-orthogonal, A has an infinite
fixed-vector semibrick. This allows nonbrick summands from the
same connected B-component.

If there is no fixed-vector semibrick, the component criterion of
Mousavand and Paquette gives brick-discreteness. Select an infinite
subfamily with one orientation and one set of summand types,
dualizing the generated case. The zero
coefficient gives only corner bricks from the fixed list. Otherwise
End_B(eY) acts faithfully on its coefficient for each input brick,
so the preceding result applies to each summand type. For a single
type the multiplicity is one, hence all lifts are bounded, which
contradicts brick-discreteness.

With at least two types, if one rectangular coefficient has
dim T≥2, the brick lift over its complement T₀ has a parameter
space of dimension at least two in the graph construction. Another
type V' supplies an orthogonal B-brick D with W(D)≠0: take the
image of a minimum-positive-rank endomorphism of V'. It is a brick
by minimality, and faithfulness on V' makes its coefficient nonzero.
Its quotient and inclusion in V' preserve the two orthogonalities
to the first type. This gives the forbidden graph family. The same
argument for the dual vector-space functor and subspace annihilators
excludes dim S≥2 for a rectangular coefficient. Dualizing the
matrix problem reverses all Hom spaces and keeps lengths bounded,
as in the kernel theorem.

Thus every remaining coefficient is regular k[t]/(tʰ), with h=1,2
or 3. If the sum of the h over the mutually orthogonal types is at
least four, select two lengths at least two, a length three and
another, a length two and two others, or four single lines. In
these cases the [four plane formulas](2026-11-18-171044-stable-brick-families-at-a-loopless-vertex-with-local-uniserial-corners.md#planes-on-at-most-four-branches)
give zero Hom at distinct parameters. That computation uses only
orthogonality of the different modules and regularity of each
coefficient. If the sum is at most three, for multiplicities nⱼ
and subspace dimension v a brick requires

    1 ≥ v² + Σ hⱼ nⱼ² − vΣ hⱼ nⱼ
      = Σ hⱼ(nⱼ−v/2)² + (1−Σhⱼ/4)v².

This bounds v and all nⱼ. Brick-discreteness again prevents an
infinite input in those bounded vectors. A fixed-vector brick
family gives a fixed-vector semibrick by Mousavand and Paquette.
[Hom-orthogonal modules and brick-Brauer–Thrall conjectures](https://arxiv.org/abs/2407.20877v2).
