# Assembling a single brick while keeping every finite test

Date: 2026-12-23T13:50:35+09:00
Agent: OpenAI Codex
Status: proved/agent. Conclusion of the [single-brick theorem](2026-12-23-135035-one-opposite-side-brick-for-an-ordinary-join-irreducible.md).
No independent audit or owner check.

Use the [terminal family and K](2026-12-23-135035-a-common-field-for-incompatible-embeddings.md) and the
[pure extension lemmas](2026-12-23-135035-detecting-scalar-compatibility-by-pure-extensions.md). All endomorphisms whose rigidity
we seek are A-linear. All modules we construct carry K-actions, but
we may not assume an A-endomorphism respects them.

Recall λ=|k|^{ℵ₀}. The field K has cardinality |k|. The terminal
family has size at most λ, and each member is countably dimensional
over K. It consists of the Y_X and L_p, all separated. Each contains
copies of the E_n and every nonzero map from such a member to ℱ
is monic. We have a supply P of λ paths satisfying

    Hom_A(B_p,L_q) = 0    for p≠q in P.                          (7)

All paths used for the successive attachments will come from P,
without repetition. The full terminal family, including the other
paths, is still used at the start.

## The initial sum and two kinds of tests

Take M₀ to be a direct sum with λ copies of each of the following
A_K-modules.

1. Every member of the terminal family.
2. The middle term of every pure A_K-extension of L_p by Y, one for
   each extension class, where p,Y is a testing pair from that family.

There are at most λ required types, by the countable telescope sequences.
Call the displayed summands components of M₀. Each is separated and
countably dimensional over K. The modules at all stages will be unions
of a continuous increasing filtration beginning with M₀, each successive
quotient one of the L_p in (7), each step pure over A_K. In particular
all these stages and their quotients by earlier stages are separated.
All have cardinality at most λ as long as at most λ steps are used.

An **attachment** at stage β takes a pure A_K-extension of L_q by a
specified submodule X of M_β, pushes it out along X→M_β, and uses the
middle term as M_{β+1}. The small middle term embeds there as well.
Use a fresh q∈P. Write M for the eventual union. We use the following
observation for an A-endomorphism f of M, including a difference of
endomorphisms. If f(X)⊆M_β then f sends the small middle term into
M_{β+1}. Its composite into M/M_{β+1} factors through L_q, and is zero
by (7). Indeed a map from L_q is determined on i₀(E₀), whose finite
image already lies in some stage, and we can also argue by the first
stage containing a nonzero image. Thus f induces a map b∈End_A(L_q)
from this small extension to the stage extension. For its class ξ
and the inclusion j:X→M_β the necessary identity is

    (f|X)_* ξ = b* (j_* ξ)    in Ext¹_A(L_q,M_β).                 (8)

This is ordinary naturality for a map of short exact sequences, with
pushout on the left and pullback on the right. In (7) zero Hom from
B_p suffices since the quotient of L_p by B_p belongs to 𝒯.

We will impose two kinds of tests, the first to determine f on M₀,
the second to determine it on the rest of M. We first justify the
countable restrictions used to choose the tests.

## Keeping track of countable pieces

At any stage α use the presentation from the extensions. A stage β<α
has countably many difference maps from the finite F_n of its path
to M_β. The image of each such map uses only finitely many component
or attachment indices on a choice of K-linear splittings of the stages.
Take as dependencies of β the union of those supports. Equivalently
one may take the supports in the telescope presentation using the
sections themselves. Use the latter presentation, with one symbol for
each finite stage of the path and its relations with the next stage.
Each vector is represented by a finite expression, using K-bases for
the finite stages. For each difference map fix such expressions on
a basis. Thus the dependencies are countable and strictly earlier.

Any countable list of indices can be enlarged to a countable one
closed under these dependencies, by iterating countably often. It
defines a submodule C⊆M_α by using the indicated initial summands
and the successive small extensions with the indicated indices.
Indeed the chosen difference maps land in the previous part of C.
At an included index the map of extensions is injective on the kernel
and the identity on the quotient. At an omitted one leave C unchanged.
Consequently M_α/C has a filtration beginning with the complementary
initial summands and using just the omitted path quotients. Both C and
this quotient are separated. In particular any countable collection
of vectors is contained in such a C of countable K-dimension.

We may also use this argument modulo a direct summand Z of M₀
supported on finitely many components, taking that finite part in
full and dividing by Z. We use only Z with a separated complement
there. A map from a family member to M_α is supported on a countable
piece. It suffices to include its values on one original finite
nonzero stage because the quotient is in ℱ. The same holds for maps
from components of type 2. First include the image on the submodule,
then apply the argument to the induced map from the quotient into
the quotient by the piece.

For a fresh q and such a piece the map

    Ext¹_A(L_q,C) → Ext¹_A(L_q,M_α)                               (9)

is injective. Every map from L_q into M_α/C lands in its initial
part by (7), since modulo that part the filtration has only other
path quotients. Every map to that initial part lifts by the initial
direct sum. Apply the Hom exact sequence. The same proof applies
modulo Z, and the inclusion from a whole earlier stage induces an
injection on Ext¹ for q unused up through the current stage. This
prevents the loss of an obstruction when extending the target.

## First tests

Let Z range over the individual components of M₀ and the graphs
of all K-linear A-maps between two different copies or components.
These are direct summands with separated complements. Fix α and an
A-map h:Z→M_α whose image is not contained in Z. We will rule out
that restriction of an endomorphism of M.

Take a countable piece as above containing Z and h(Z) and use its
quotient by Z as target for the resulting nonzero map g from Z.
At some step β≥α select a fresh q∈P testing against that countable
target and the one or two terminal family members underlying Z.
Here “testing against” a general target means just Hom_A(B_q,−)=0.
Separation and (3) exclude only countably many paths for this purpose.
By the [pushout detection lemma](2026-12-23-135035-detecting-scalar-compatibility-by-pure-extensions.md#a-pushout-that-detects-a-given-map)
there is a pure A_K-extension ξ of L_q by Z whose pushout along g
is nonsplit over A. By (9) it stays nonsplit modulo Z in M_β/Z.
Attach it using X=Z.

If f|Z=h, reduce (8) modulo Z. Its right side vanishes because the
attachment was along Z, and its left side does not vanish. This is
the desired contradiction.

## Second tests

For each actual attachment at α, put p equal to its path and write
π:M_{α+1}→L_p for the projection. For each nonzero A-map
g:L_p→M_{α+1} we prohibit a map f with

    f|M_{α+1} = gπ.                                             (10)

Such a map is zero on M₀. Choose a countable piece of M_{α+1} containing
the image of g. At a stage β>α choose a fresh q in P testing against
that piece, L_p and the anchor Y₀. There are pure A_K-extensions ξ₁
of L_q by M_{α+1} whose pushout by gπ is nonsplit over A, even after
inclusion into M_β. Indeed for each n lift a map from the finite K-stage
of L_q to L_p nonzero on E₀ through π by purity. Such maps exist by
(C) on the pair q,L_p. As g is monic, these lifts meet (5). Apply
pushout detection to the countable target and use (9).

To use (6), reserve a countable direct sum W of fresh copies of Y₀
in M₀, untouched by the supports of the earlier attachments, **including**
the supports of (10) and the chosen differences of ξ₁. The sum W splits
off M_β by the telescope presentation. We spell out the choice of kernel
to keep these copies separate. Remove W from M_{α+1} by its coordinate
projection, writing M_{α+1}=U⊕W. Use ξ₁ with values in U, possible
by the choice of W. Then π kills W. Use ξ₂ from (6) with values in W.
Attach ξ=(ξ₁,ξ₂) using X=U⊕W=M_{α+1}. The right side of (8) projected
to W is b*ξ₂. The left side projects to zero by (10) and the choice
of W. Thus b=0 by (6), contradicting the nonsplitting of the left side.
This proves the prohibition.

## Scheduling and conclusion

Use the initial ordinal of cardinality λ. It has uncountable cofinality
by König's theorem, since λ^{ℵ₀}=λ. At each step fewer than λ paths
have been used, and fewer than λ initial copies have occurred in the
countable supports of the preceding steps. Hence all the choices can
be made.

At each α there are at most λ first tests. There are that many possible
graph domains since their sources have countable K-dimension. Maps
from any such domain are specified by at most λ choices, even when
merely A-linear. For a terminal member, the restriction to a finite
stage determines the map. For a middle term first prescribe the map
on the kernel, then two choices differing there by zero differ by
a map from the quotient. There are likewise at most λ second tests
for a given α. Schedule every test after it is specified. For instance
fix an injection from λ×λ to λ taking (α,j) to an ordinal strictly
greater than α, recursively in a well-order of type λ, and enumerate
the tests available from each stage into those slots. Leave an empty
slot unchanged. This is a continuous construction. At limit ordinals
use the union. Any restriction of an endomorphism of M to a first-test
domain lands in some M_α, by the same finite-stage determination applied
to the separated quotients. Thus every required test has been included.

Now let f∈End_A(M). The first tests imply it preserves every component
and every listed graph. Commuting with the identity graphs makes its
actions the same on all copies. The graphs of multiplications by K
make the actions K-linear. We have commutation with all K-linear A-maps
between components. In particular, using the injections and projections
of type 2, the actions on the terminal family satisfy the hypothesis of
the [extension test for (P)](2026-12-23-135035-detecting-scalar-compatibility-by-pure-extensions.md#how-the-extensions-test-p).
The terminal ring is K, so f acts by a common scalar on the type 1
components. It acts by that scalar on the type 2 components as well.
After subtracting the scalar, the middle action factors from L_p
to Y, and this Hom vanishes by the testing condition.

Subtract that scalar on all of M. If the difference is nonzero take the
first stage on which it is nonzero. It has to be an attachment α+1.
The restriction factors through L_p and has image in M_{α+1} by (7)
applied to the later quotients. This contradicts (10) by the second tests.
Therefore End_A(M)=K. Finally M is in ℱ and contains a copy of every
label by its initial summands. Its finite Hom annihilator is s, as
required.
