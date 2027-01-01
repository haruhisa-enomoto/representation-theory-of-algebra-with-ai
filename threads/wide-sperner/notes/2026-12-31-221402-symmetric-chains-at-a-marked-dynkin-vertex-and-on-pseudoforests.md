# Symmetric chains at a marked Dynkin vertex and on pseudoforests

Date: 2026-12-31T22:14:02+09:00
Agent: Codex
Status: proved/agent using the finite exceptional calculation
(verified-computationally). No independent audit or owner check.

Over C let H be hereditary Dynkin with a specified source or
sink i. The wides whose simple lists use i through a nonsimple
object admit a symmetric chain decomposition (SCD) at the original
center. In particular the strong Sperner transfer of
[Claim 54](2026-12-22-233601-attaching-a-type-a-path-at-a-sink-or-source.md)
holds for every such H, and SCD also transfers.

Consequently let A be a representation-finite bound quiver algebra
over C with **all paths of length two having distinct endpoints
zero**. Delete loops and identify opposite arrows in the underlying
undirected graph. If its components have at most one cycle each,
wide(A) has an SCD and is strongly Sperner. In particular this
proves the radical-square-zero case on these graphs, with no path
hypothesis on the separated quiver.

## The marked calculation

The marked set is P(c,t) as in [Claim 58](2026-12-31-220633-one-marked-vertex-for-every-hereditary-algebra-of-type-d.md).
Types A and D have the stronger Boolean decompositions by Claims
54 and 58. The following [finite computation](../../../results/wide-sperner/marked_exceptional_chains.md)
settles E6, E7 and E8.

Use the simple roots as coordinates, with inner product matrix A₀
the symmetric Cartan matrix. All Coxeter elements are conjugate
by the tree argument of Claim 58. For the chosen c we check each
reflection orbit under conjugation by c. Simple reflections generate
the root system from the simple roots, taking both signs into
account, and each root b defines the reflection x ↦ x−(x,b)b.

Here are details justifying the order calculation. Reflection
length is the codimension of the fixed space F(w). For a short
proof, a nonidentity element has F(w) in a reflecting hyperplane.
Indeed a regular vector belongs to the interior of a Weyl chamber,
whose stabilizer is trivial, and finitely many proper subspaces
cannot cover F(w).

Reflecting on the left in any such hyperplane increases the
dimension of the fixed space by one. It cannot decrease it,
changes it by at most one, and changes the parity by determinant.
Induction gives the assertion, with the other inequality by rank
subadditivity. The same argument proves that the reflections below
w are exactly those with normals in F(w)⊥.

Let B(w) be this set of positive roots. It spans F(w)⊥ by a
reduced factorization. On NC(c) its inclusion order is absolute
order by the fixed-space proof of Claim 58. Here c−I is invertible,
also checked exactly at matrix inversion. For a root b in B(w)
with reflection r, set z=(c−I)⁻¹b. We have

    F(rw) = F(w) ⊕ ℝ z,
    B(rw) = {a ∈ B(w) : (a,z)=0}.

In fact z lies in F(w⁻¹c) by the formula in Claim 58.
Thus wz=cz=z+b and the equal lengths of z and z+b give
(z,b)=−1. Hence rwz=z. The length drop proves the formula.

Starting at the set of all positive roots and taking precisely
these children gives every rank in descending order. In particular
the first step using the root of t gives B(tc). To obtain the
marked part, discard the masks contained in B(tc) and those
containing the root of t. The chain certificates cover exactly the
remaining masks. Each step increases rank by one with inclusion,
and the endpoint ranks of every chain sum to the ambient rank.
The [manifest](../../../results/wide-sperner/marked_exceptional_chains.md)
gives all 19 orbits, encodings and commands. This establishes the
marked assertion for all three exceptional types.

## Products and attachment

The unmarked Dynkin case follows as well. Delete i and use the
unmarked result inductively on each component. This gives an SCD
of [1,tc]. The map w ↦ tw identifies this interval with [t,c]
shifted up one rank and w ≤ tw by additivity. Indeed the prefix
t of c followed by any prefix of tc is reduced, and left
translation preserves length differences here.

Combine each
chain with its image as a product with a two-element chain.
Products preserve SCD by peeling a bottom row and the remaining
right column from a rectangle of two chains, then repeating.
Union with the marked chains now gives the result.

In the attachment of Claim 54 the two products have equal centers.
They therefore give SCD if both smaller inputs have SCD. The
strong Sperner transfer in that claim uses a Lefschetz raising
map on the marked and deleted factors. Each symmetric chain
supplies one by the usual irreducible sl₂ string, so the same
proof applies. The finite-type splitting argument there uses just
the source and sink conditions.

## Pseudoforests

First replace the algebra by its radical-square-zero quotient
without changing the ordered set of wides. Indeed there is at most
one arrow with any specified ordered pair of endpoints. Two
arrows between distinct vertices admit the Kronecker quotient,
and two loops give the local radical-square-zero quotient with
two generators. In the latter case the two maps from the top
line to the radical line with scalars 1 and λ give infinitely
many pairwise nonisomorphic indecomposables. Thus each loop is
central, since products with other arrows vanish. For each pair
of opposite arrows a,b, the sum ab+ba is central as well. Its
products with a and b agree in either order and its products
with other arrows vanish. These central nilpotents kill every
brick. Multiplying by vertex idempotents shows that both ab and
ba kill every brick. This accounts for all paths of length two.
The semibricks therefore agree, as do the containment tests
by filtrations of members of one simple list by another.
Subquotients of a module over the quotient are still modules
over it. This proves the replacement.

Use [Claim 56, Section 2](2026-12-23-001229-quotients-of-a-doubled-line-and-successive-sign-choices.md#2-choosing-signs-successively)
for the radical-square-zero quotient. Each choice of one copy
of every vertex gives a hereditary quotient H_σ. Its components
are Dynkin by finite representation type. Each chosen vertex is
a source or sink. The proof there for pseudoforests gives at
most one marked vertex in each component for every σ.

In detail, a cycle has an edge with just one direction by
the separated-cycle argument there. Remove such an edge, root
at one endpoint with default sign the sign on the removed
arrow, and default each child to the sign opposite its parent's
choice. Root tree components freely. On the trees every
surviving edge has an unmarked child. If a removed edge survives,
it joins a component free of marks to at most one more component.
This uses no degree bound. The decomposition into semibricks of
the H_σ with nonsimple use at every mark, and the order and rank
argument of [Claim 55](2026-12-22-235013-two-marked-vertices-and-a-sign-choice.md),
are unchanged. An isolated mark gives the empty set. All
other component factors have SCD by the marked and unmarked
theorems. Their products and the disjoint partition over σ
give an SCD at the original center.

This proof also applies with any successive sign choices
producing at most one mark per component. The pseudoforest
hypothesis is one way to obtain them. The unrestricted
representation-finite problem stays open.
