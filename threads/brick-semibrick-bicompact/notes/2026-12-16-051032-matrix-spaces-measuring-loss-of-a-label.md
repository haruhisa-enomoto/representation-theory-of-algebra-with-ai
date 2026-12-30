# Matrix spaces measuring loss of a label

Date: 2026-12-16T05:10:32+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use B→A⊂F from [Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over an algebraically closed field. Write |−| for ordinary dimension
and D for k-dual. Negative and positive labels are relative simples
of f and t respectively. Loss at A means nonexistence of an
A-action extending the given B-action.

## Induction of a negative label

Take a negative B-label N. The unit N→A⊗_B N is injective since N
embeds in a sufficiently long negative label admitting A. Put

    q_A(N)=|(A/B)⊗_B N|=hom_B(N,D(A/B)).

In particular if N is lost then q_A(N)>0. For any A-module H
containing N as B-submodule and generated over A by N, set Q=H/N.
There is a B-bimodule map

    A/B → Homₖ(N,Q),     z ↦ (x ↦ zx mod N).                       (1)

For N a negative wall label in Claim 90 or a negative simple of
**any** stage this map is onto. For distinct negative simples N_j
of one stage these maps are jointly onto for arbitrary such H_j.
In particular

    Σ_j |N_j| q_A(N_j) ≤ |A/B|,

and there is the individual estimate for a wall label as well.

Indeed the map A/B⊗_B N→Q is onto by generation. Under adjunction
we get an injection DQ→Hom_B(N,D(A/B)). The dual of (1) is the
evaluation of these maps on N. The module D(A/B) belongs to f,
so the individual or joint injectivity follows from the
[two trace properties](2026-12-13-051201-the-two-wall-lists-together-and-a-tilted-algebra-on-stage-simples.md#two-trace-properties).
For the estimates use the induced modules themselves. In particular
a lost N of either indicated type satisfies

    |N| · |f(A⊗_B N)/N| ≤ |A/B|,

with both factors nonzero. Indeed the unit still embeds after the
torsion-free quotient by the long-label argument. The torsion
radical is an A-submodule by the stage sign tests, so equality
of this quotient with N would give an action.

## An exact sequence of three labels

Suppose

    0 → N → X → P → 0,

with N negative and P positive labels, X any A-module and N lost.
For each nonzero x∈N the k-linear image of Ax in P is all of P.
In fact Ax/Bx is a quotient of A/B so its image in P belongs to
t. This image cannot be zero. No nonzero A-submodule lies in N,
by the [largest stage test](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md#the-maximum)
applied to a negative relative simple inside that submodule.
Now use relative simplicity of P. Thus (1) with H=X has image R
satisfying

    |A/B| ≥ dim R ≥ |N|+|P|−1.

Indeed the annihilator of R in N⊗ₖD P contains no nonzero
decomposable tensor, so its projectivization is disjoint from
the Segre variety of dimension |N|+|P|−2. The projective dimension
inequality gives the bound, also immediate if the annihilator
vanishes. More generally every A-submodule of X maps to P either
injectively or surjectively, by applying the result to any nonzero
vector of its intersection with N.

If **either** N or D P is a negative wall label or a negative
stage simple on its respective side, R is the whole matrix space
and |N| |P|≤|A/B|. For N this follows from AN=X and the first part.
For D P apply that part on the right, since (D P)A=D X by the
absence of nonzero A-submodules in N. The opposite map is the
transpose of (1). This assertion does not require P to be lost.

All conclusions have their opposite versions. These estimates do
not assert that the annihilator for arbitrary pairs vanishes.
