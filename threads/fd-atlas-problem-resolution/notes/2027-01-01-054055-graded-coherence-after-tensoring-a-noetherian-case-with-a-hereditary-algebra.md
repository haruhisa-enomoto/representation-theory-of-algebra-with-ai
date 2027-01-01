# Graded coherence after tensoring a noetherian case with a hereditary algebra

Date: 2027-01-01T05:40:55+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

Let H be r-representation infinite, r≥1, and let K be the
path algebra of a finite connected representation-infinite
acyclic quiver over the same arbitrary field. Put Λ=H⊗ₖK.
We use left modules and the usual conventions for Segre
products of the preprojective algebras.

**Theorem.** If the higher preprojective algebra A of H
is left noetherian, the higher preprojective algebra of Λ
is graded left coherent. The same is true on the right.

Thus H can in particular be any higher representation tame
algebra, while K can be wild. In this case the
[coherence dimension bounds](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md)
apply to Λ, and the
[polynomial factor obstruction](2027-01-01-050319-a-polynomial-factor-excludes-cluster-tilting-in-tensor-products.md)
excludes cluster tilting in dimension r+1.

## Proof

The global dimension bound r+1 follows by the length-one
resolution along the arrows of K with coefficients in
mod H, resolving each coefficient over H. Write F,G for
the two independent twists as in the polynomial factor
note, so that Φ=FG makes Λ (r+1)-representation infinite.

We use the method of the
[wild hereditary factor proof](2027-01-01-051419-graded-coherence-for-tensor-products-with-a-wild-hereditary-factor.md),
with the multiplicity estimate replaced by noetherianity.
Here are the details including the change needed for r>1.
The HIO–Minamoto heart ℋ=qgr A in Dᵇ(mod H) is noetherian.
For any H-module U, the graded A-module A⊗_H U is finitely
presented, and its degree m part is H⁰(FᵐU). If Y is the
image sheaf of this graded module, we have natural
identifications

    H⁰(FᵐU) = H⁰(FᵐY)                  for m≫0.

Indeed high sections agree with a finitely presented graded
representative by the positive-tail argument in the
[polynomial growth note](2027-01-01-043254-polynomial-growth-and-the-cluster-tilting-obstruction.md).
Here only left coherence and the derived equivalence enter
that argument. In particular if U is the restriction of a
Λ-module X, the identifications preserve the commuting
K-action. They compare degree-zero cohomology and require
no splitting of U into its ℋ-cohomology.

For each L≥0 form T_L⊂Y as the sum of the images of
evaluation from

    I⊗ₖ[I,Y]

for the finitely many indecomposable preinjective K-modules
of index at most L. Here [I,Y] denotes the K-linear maps
formed by a kernel in ℋ, as in the wild hereditary factor
proof. The T_L are K-stable and the increasing chain
stabilizes at some T=T_L. Put Z=Y/T. After high positive
F-twists the three objects are modules and give exact
sequences

    0 → T_m → Y_m → Z_m → 0,

where the subscripts now denote the degree m sections.
For any fixed preinjective I the preinjective summands of its
index are absent in all sufficiently late Z_m. Indeed
take L′≥L also covering that index, and use T_{L′}=T.
For that fixed finite set high twisting is exact on the
kernel and image descriptions, and the trace is the sum
of the preinjective summands in those indices. This uses
the vanishing of maps from a preinjective to modules
outside the preinjectives of at most its index.

In fact all preinjectives are absent in every sufficiently
late Z_m. Otherwise such a summand in a fixed cut could
only map under A into preinjectives of at most its own
index, absent far enough out. This contradicts the fact
that a nonzero section cannot be killed by all high degrees.
Meanwhile every late T_m has preinjectives of index bounded
by L only, using the one fixed description of T_L.

The last part of the wild hereditary factor proof now
applies without change. Explicitly for m≫0,

    X_m=H⁰(ΦᵐX)=H⁰(GᵐY_m)=GᵐZ_m.

The first equality after the definition uses right
t-exactness and the positive-tail identification above.
The second uses the sequence with T_m, moved into degree
−1 by Gᵐ, and the absence of preinjectives in Z_m.
As FʲZ_m is a module with the K-structure of Z_{m+j}
for every j≥0 when m is large, ΦʲX_m is also a module
for every such j. The tensor-algebra kernel argument
at the end of the cited proof gives graded left coherence.
The assertion on the right follows by opposites.
