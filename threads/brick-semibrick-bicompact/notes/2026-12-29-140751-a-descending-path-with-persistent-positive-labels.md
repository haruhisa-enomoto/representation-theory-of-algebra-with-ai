# An infinite path with persistent positive labels

Date: 2026-12-29T14:07:51+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the [minimum model](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md).
Fix a non-functorially finite torsion class t₀⊆𝒦 and put f₀=t₀^⊥.
Apply [the mutation rule](2026-12-29-135725-finite-chains-of-new-exact-simples-after-one-mutation.md) with lower endpoint zero.
Write S(g) for the exact simples of a functorially finite torsion
class g⊆𝒦. These are exactly its positive labels. All nonzero
maps between them are epic, so the relation Y→J of admitting a
nonzero map is transitive, with strict decrease of dimension on
proper arrows. The list is finite. Indeed a finite generator of
g surjects onto each one, and there are finitely many bricks in
𝒦 through any dimension bound.

## Choice of the descending chain

Start with g₀=𝒦. At stage i choose Iᵢ of largest dimension among
the members of Sᵢ=S(gᵢ) in f₀. Define

    gᵢ₊₁ = gᵢ∩{}^⊥Iᵢ,          t = ⋂gᵢ,           f=t^⊥.

Inductively gᵢ contains t₀ and is functorially finite by the oriented
test applied to 𝒦∩{}^⊥(I₀⊕⋯⊕Iᵢ₋₁). Thus gᵢ properly contains t₀,
and gᵢ∩f₀ contains a nonzero module, obtained by removing the
t₀-radical. A nonzero submodule in gᵢ of minimum dimension gives a
member of Sᵢ∩f₀. This justifies the choice. No other member of Sᵢ
maps nontrivially to Iᵢ, by dimension and Hom(t₀,f₀)=0. Here each
member of Sᵢ belongs to t₀ or f₀ by its t₀-radical sequence.

One has f=⋃gᵢ^⊥. Indeed the descending gᵢ-radicals of any fixed
module stabilize to its t-radical. If t were functorially finite,
a finite cogenerator of f would belong to some gᵢ^⊥, implying
t=gᵢ, impossible by strict decrease at every step. Use the
strict separator θ for this limit t, and set p(Y)=|θ[Y]|.
Each choice Iᵢ lies in f, hence remains largest among the members
of Sᵢ in f. Again each member has one sign, by the t-radical
sequence.

## Persistence and a ray of epimorphisms

Under the mutation rule all members of Sᵢ except Iᵢ survive, and
all members of Sᵢ in f are eventually removed, since otherwise
they would belong to t. The increasing union of the sets Sᵢ∩t is
exactly the set of positive labels of t. In one direction use
t⊆gᵢ. For the converse, all proper submodules of a fixed positive
label lie in f. They belong uniformly to gᵢ^⊥ for one i. Indeed on
the finitely many submodule Grassmannians these conditions give an
increasing open cover, by the Hom test from a finite generator of
gᵢ and upper semicontinuity. Use quasicompactness. The label
therefore belongs to Sᵢ.

In particular |Sᵢ∩t| tends to infinity. Give each positive born
at a step the parent Y in the exact sequence at its birth

    0 → Iᵢ → X → Y → 0.

The parent belongs to t since θ[Y]=θ[X]+p(Iᵢ)>0. It can also
have been born earlier in the same step. The resulting rooted
forest has finitely many roots, and each vertex Y has only finitely
many children. Indeed ext¹(Y,Iᵢ)=1 by the mutation rule and
p(Iᵢ)<p(Y). By [the uniform estimate](2026-12-29-135725-linear-growth-for-fixed-tests-in-the-tilted-heart.md), |Iᵢ| is bounded
in terms of Y. The Iᵢ are distinct bricks in 𝒦 and hence only
finitely many can occur here. Each allows at most one child.

Consequently there is a ray of actual positive labels

    X₀ ← X₁ ← X₂ ← ⋯

whose arrows are epimorphisms spanning their Hom spaces. The step
indices i(r) at the births of Xᵣ, r>0, are nondecreasing and
tend to infinity. Moreover

    ∑_{r>0} p(Iᵢ₍ᵣ₎) = p(X₀),

by telescoping and p(Xᵣ)→0. For each fixed r the uniform estimate
gives a linear lower bound on hom(Xₛ,Xᵣ) in terms of |Xₛ| as
s→∞. Thus any such ray must acquire additional maps beyond
the composites of its designated arrows.

## Behaviour of sources

Call a member of Sᵢ a source if no other member maps to it
nontrivially. Write I=Iᵢ and consider the chains in Sᵢ₊₁

    J=J₀ ← J₁ ← ⋯ ← J_m,       J∈Sᵢ∖{I}.

Every old source J≠I gives a distinct new source J_m, allowing
m=0. Indeed a map from a member Y_a of any other chain to J_m
would compose to a surjection onto J. It would factor through Y,
since Hom(I,J)=0 and the kernel of Y_a→Y belongs to Filt I.
This contradicts the source property of J. Within the chain
there is no map from a proper predecessor to J_m.

Conversely if J_m is a source of Sᵢ₊₁, the only possible proper
incoming arrows at J in Sᵢ come from I. For m=0 this follows by
persistence. For m>0 suppose that there is a proper incoming
arrow b:Y→J with Y≠I. Form the pullback E of J_m→J along b,
and write L_m for the kernel of J_m→J. Then

    0 → L_m → E → Y → 0

belongs to gᵢ, with L_m in W=Filt I and Y in gᵢ₊₁. The
gᵢ₊₁-radical of E is nonzero. Otherwise E belongs to W,
since every member of gᵢ has a submodule in gᵢ₊₁ with quotient
in W by the mutation rule. This would give Y∈W by wideness,
a contradiction. Choose Z∈Sᵢ₊₁ contained in this radical.
It maps nontrivially to J_m since the kernel of E→J_m is the
kernel of b and lies in gᵢ^⊥. Thus Z≅J_m by the source
hypothesis. The map Z→Y is nonzero since the kernel L_m lies
in gᵢ₊₁^⊥. Its kernel is in W by the predecessor argument
of the mutation rule and must be all of L_m inside Z≅J_m,
in the sense of the unique full chain down to an old vertex.
Indeed the mutation rule gives a unique old vertex obtainable
from Z by a quotient with kernel in W. Hence Y≅J, impossible.

In particular every member newly attaining the largest dimension
in Sᵢ₊₁∩f is a source there, and its old root has no proper
incoming arrows in Sᵢ except possibly from I. This applies as well
to an absolute dimension maximum. Every birth in f has dimension
strictly larger than |I|. Consequently, if there is such a birth
at every sufficiently late step, then Sᵢ∩f is eventually a
singleton and there is exactly one birth in f per step. Indeed
the next choice must be among the new births, so any older member
of f left over would survive forever.
