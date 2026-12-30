# Automatic continuity into countable modules

Date: 2026-12-20T07:30:49+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument in the December 19 Démonet campaign.
Uses Claim 95. No independent audit.

Let B→F be a ring epimorphism of k-algebras and suppose
F is a simple k-algebra with a countably infinite sequence of
nonzero pairwise orthogonal idempotents. This includes the minimum
model of Claim 95. Indeed each nonzero corner of its simple locally
finite F is infinite dimensional by fullness. It is simple and
locally finite, so contains a nontrivial idempotent. To see the
latter, if no such idempotent exists each finite subalgebra with
the corner unit is local, over the algebraically closed base field.
Their union is local and hence a division ring by simplicity, which
forces it to equal k by algebraicity. Repeated splitting now gives
the sequence.

Let G,H be respectively a left and a right F-module, both of at
most countable k-dimension. Use k-duality D and equip D H with the
topology of pointwise agreement on H, with discrete codomain G.

## Conclusion

Suppose L:D H→G is k-linear and b L−L b is continuous for each
b∈B. Then L is continuous. Consequently

    Hom_B(D H,G)=0,
    HH¹(B,G⊗ₖH) ↪ Ext¹_B(D H,G).

The injection uses finite
rank operators g⊗h acting on λ by λ(h)g. The statements hold also
with F replacing B and with the opposite convention.

## Proof

Continuous maps D H→G are exactly G⊗ₖH. They form an F-bimodule.
Modulo these maps, the commutator with L defines a derivation of
F zero on B, hence zero by ring epimorphy, as one sees by the
upper triangular extension. Thus a L−L a is continuous for
every a∈F.

If L is discontinuous, so is e L for every nonzero idempotent e.
Otherwise use 1=Σ a_i e b_i to express L=Σ a_i e L b_i modulo
continuous maps, a contradiction.

Let e_i be pairwise orthogonal nonzero idempotents indexed by
i≥1. Take increasing finite spaces V_i exhausting H. Enlarge them
so all commutators e_j L−L e_j with j≤i vanish on V_i^⊥.
Choose λ_i∈D H killing V_i+V_i e_i and with e_i L(λ_i)≠0,
by discontinuity. Now μ_i=e_i λ_i kills V_i and

    L(μ_i)=e_i L(λ_i)≠0.

For every scalar sequence t=(t_i), the sum μ(t)=Σ t_i μ_i
converges pointwise. If j is the first nonzero index of t then

    e_j L(μ(t)) = L(e_j μ(t)) = t_j L(μ_j) ≠ 0.

Indeed μ(t) kills V_j. This gives an injection of the product
k^ℕ into G, impossible. Over a countable field use cardinality,
and otherwise use the independent sequences of powers of distinct
scalars. This proves continuity.

Every B-linear L is then F-linear by the same commutator argument
or by ring epimorphy. Its finite-dimensional image is zero since
F is simple infinite dimensional. Finally an extension class in
the stated kernel gives a derivation into G⊗ₖH with a k-linear
implementer D H→G, by the usual vector-space splitting of module
extensions. This implementer must itself belong to G⊗ₖH, proving
injectivity.

## Arbitrary finite rank

More generally if b L−L b has finite rank, for each b∈B, then L has
finite rank. This gives also

    HH¹(B,G⊗ₖD D H) ↪ Ext¹_B(D H,G).

Indeed finite rank maps D H→G form the F-bimodule G⊗ₖD D H so the
hypothesis again passes from B to F. If L has infinite rank so
does e L for every nonzero idempotent e by the same fullness
argument. Hence e L e has infinite rank, since e L−e L e has
finite rank. Use V_i exhausting H, and choose λ_i killing V_i e_i
such that

    e_i L e_i(λ_i) ∉ im(e_i L−L e_i).

Again μ_i=e_i λ_i kills V_i. For μ(t) as above, L(μ(t))=0
would imply

    t_i L(μ_i)=L(e_i μ(t)) ∈ im(e_i L−L e_i)

for every i. If t_i≠0 this places e_i L(μ_i) in that same image,
since (e_i L−L e_i)(μ_i)=e_i L(μ_i)−L(μ_i), a contradiction.
This again embeds k^ℕ in G and proves the assertion.
