# Surjective commutators on surviving labels

Date: 2026-12-16T04:40:14+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
of the algebraically closed minimum model B. Fix an exhaustion from
B by the [single-derivation steps](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md)
of Claim 92. Let A be any sufficiently late member. Take labels X
negative and P positive admitting A, and a B-map a:X→P which is
not A-linear. The labels need not be simple over A.

## Statement

The commutator is surjective,

    A → Homₖ(X,P),          z ↦ a z_X − z_P a.                      (1)

For every nonzero A-submodule L of X and every nonzero A-quotient
Q of P the composite

    L → X → P → Q                                                 (2)

has full rank and is not A-linear. In particular |L| and |Q| are
different, with |−| denoting dimension over k, and the composition
vectors over B are strictly comparable coordinatewise in the
sense of a nonzero difference with nonnegative entries.

The A-socle of X and the A-top of P have no repeated simple
summands. One of them is simple and the other has length at most
four. In particular in coordinates of the basic algebra of A,
both X and P have total dimension at most the dimension of that
algebra. If L and Q are themselves labels then also

    hom_A(L,X) = hom_A(P,Q) = 1.

These conclusions apply to the surviving pairs at
[minimum lost weight](2026-12-16-043341-uniqueness-at-the-least-weight-of-a-lost-label.md)
for stages along this exhaustion. We do not assume that an
arbitrary inclusion of stages has an elementary refinement.

## Detection at the first step

Choose the first step S↪W↠S' up to A where a ceases to be
linear. All the actions are compatible by uniqueness on labels.
With U and T the negative and positive inputs of this step, use
the surjective universal derivation δ:W→Homₖ(U,T) killing S.
The assertion for the commutator on W is the identity

    a w_X − w_P a = b(δ(w)),              b:Homₖ(U,T)→Homₖ(X,P),

where b is a nonzero W-bimodule map for the outer actions.
Indeed the derivation on the left vanishes on S. In particular
b represents a nonzero tensor in

    Hom_W(T,P) ⊗ₖ Hom_W(X,U).                                     (3)

Every nonzero map in the first factor is epic because T∈t and P
is a positive label. Every nonzero map in the second is monic
by the opposite test. Thus |X|≤|U| and |P|≤|T|. As A runs out
the exhaustion, the minimum sizes of labels admitting A tend
to infinity. This follows from escape of the simple dimensions.
The first failure must therefore occur arbitrarily late as well,
since the inputs of each fixed step are fixed finite modules.

Now for any nonzero W-submodule L of X and any nonzero W-quotient
Q of P the two linear maps

    Hom_W(T,P) → Hom_W(T,Q),           Hom_W(X,U) → Hom_W(L,U)

are both injective by the same epic and monic tests. Their tensor
is injective, so (2) fails W-linearity even with both operations
performed together. No relative simplicity is needed for L,Q here.

## The whole matrix space

Take L simple in the W-socle of X and Q simple in the W-top of P.
They are negative and positive labels, respectively, over S'
and over B, since the S'-actions come from restriction from A.
By the [map bound on simples](2026-12-15-214925-maps-between-signed-labels-and-between-simple-modules-of-a-stage.md#a-finite-stage-of-the-simple-target)
we have hom_B(L,Q)=1 once the first step is sufficiently late.
For a fixed projection to Q, composition with it after a gives
an injection Hom_W(L,X)→Hom_B(L,Q) since every nonzero input
yields a non-W-linear composite. Likewise Hom_W(P,Q) has
dimension one. Thus both the socle and the top are multiplicity
free.

Dualize b. The socle of its domain D P⊗ₖX for the outer actions
is the tensor of the socles on the two sides. Indeed it is the
common annihilator of the actions of the two radicals, and the
semisimple quotients are split. Its pairwise nonisomorphic simple
summands are D Q⊗ₖL for the pairs just considered. On each the
dual map is nonzero by (2) and the description in (3).
Consequently b is onto, since a nonzero kernel of its dual
would contain a simple submodule. Surjectivity of δ gives (1)
already over W, hence over S' and A.

## Consequences

Projection and restriction of (1) to L and Q over A are
surjective too. They give the commutator of (2). If (2) has
both a nonzero kernel and a nonzero cokernel, every commutator
acts by zero from that kernel to that cokernel, contradicting
surjectivity onto all linear maps. This proves the rank statement.
An isomorphism is impossible since L∈f and Q∈t. For L,Q labels
the same composition proof as for simples uses the
[one-dimensionality theorem](2026-12-15-233518-lifting-through-the-torsion-radical-and-finiteness-of-the-double-centralizer.md)
on L,Q. All nonzero maps in Hom_A(L,X) are monic and all those
in Hom_A(P,Q) are epic, so the resulting injections into Hom_B(L,Q)
apply again.

Finally take A-simples. The two lists form a complete bipartite
subgraph of the graph of Claim 107 since every (2) is nonzero.
They are multiplicity free as above. That graph has no four-cycle
and has degree at most four. The bound in basic coordinates follows
by embedding X in the basic injective cogenerator and mapping the
basic projective generator onto P, after passage to the basic
algebra.
