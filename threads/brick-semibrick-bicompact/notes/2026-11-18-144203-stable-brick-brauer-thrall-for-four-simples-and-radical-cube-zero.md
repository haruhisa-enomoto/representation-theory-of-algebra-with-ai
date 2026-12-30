# Stable brick Brauer–Thrall for four simples and radical cube zero

Date: 2026-11-18T14:42:03+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

**Theorem.** A finite-dimensional brick-infinite algebra over an
algebraically closed field with at most four simple module classes
and (rad A)³=0 has infinitely many bricks of one ordinary dimension
vector stable for one integral weight. The assertion holds in every
characteristic. More generally, on any sign orthant with semisimple
cross radical, lists of at most four compatible Dynkin first-layer
objects support only finitely many indecomposable presilting lifts
if the orthant has full integral coverage.

The [three-simple and residual-quiver proof](2026-11-18-142409-stable-brick-brauer-thrall-for-three-simples-and-radical-cube-zero.md),
the [pendant triangle](2026-11-18-143412-finite-presilting-type-on-residual-trees-with-separated-branches.md)
and the [diamond](2026-11-18-143629-the-two-triangles-sharing-an-edge-in-a-presilting-lift.md)
reduce the assertion to a complete directed acyclic graph on four
compatible distinct first-layer objects F₁,…,F₄. Order its labels
increasingly and use the six coordinates

    E:1→2,  P:1→3,  H:1→4,  G:2→3,  J:2→4,  M:3→4.

These names denote maps between the multiplicity vector spaces V_i.

## First-layer morphisms and the direction of every change

For any compatible first-layer list, if a quiver morphism f:X→Y
is injective on all negative vertex spaces, precomposition gives a
surjection L(Z,Y)→L(Z,X), where L(Z,X) denotes residual entries
from the negative spaces of X to the positive spaces of Z. Indeed
each linear map out of a subspace extends, separately for each pair
of vertices and each coefficient in the cross radical. The commutator
translation spaces are preserved by precomposition. Similarly a
morphism surjective on positive spaces gives surjections L(X,Z)→L(Y,Z)
by postcomposition. Taking Z=Y in the first case or Z=X in the second
shows L(Y,X)=0, since diagonal residual spaces are zero under coverage.

The [Happel–Ringel lemma, §4.1](https://www.math.uni-bielefeld.de/~ringel/opus/tilted.pdf)
says a nonzero map between these indecomposable hereditary summands is
mono or epi: the required opposite Ext¹ vanishes on the compatible list.
Thus Hom(X,Y)≠0 forces L(Y,X)=0. On any complete residual subgraph,
nonzero morphisms between its distinct first-layer objects consequently
run opposite to its residual arrows. A change involving a triangle may
only add its longest arrow to one of the shorter ones.

For four vertices the possible nontrivial elementary changes are
therefore precisely of the following forms, with arbitrary multiplicity
matrix and a fixed possibly zero coefficient at each named position:

| First-layer pair | Destinations and supplying arrows |
| --- | --- |
| 2→1 | P can add to G, H can add to J |
| 4→3 | H can add to P, J can add to G |
| 3→2 | P can add to E, J can add to M |
| 4→2 | H can add to E |
| 3→1 | H can add to M |

The pair 4→1 has no common exterior neighbor and does nothing. H is
fixed except for its vertex bases; E,G,M never supply another entry.
On the rectangle P,H,G,J the first two pairs act by commuting
multiplications on opposite sides. If either has a change effective
at both positions and the other has any nonzero change, the other
is effective at both positions. That case was settled by the
[string and band argument for two tied parabolics](2026-11-18-143958-integral-limits-and-middle-labels-in-the-complete-four-vertex-graph.md).
Within each pair its nonzero single-position changes can otherwise
occur at only one position, since a linear combination nonzero at
both exists over the infinite ground field whenever both occur.

We use one consequence of the diamond proof also in changed coordinates.
Its matrix argument requires a simple directed diamond with the
indicated elementary operations coming from a bimodule, an open orbit
at every size and direct-sum reconstruction. All cases either bound
indecomposable types by finite diagrams or send every unbounded
sequence of indecomposable open-orbit objects in a single case to an
affine square, with additive size reconstruction. Thus if these
objects lift indecomposably to ordinary presiltings, the square case
also bounds their sizes: an unbounded subsequence would have a rational
limit after any fixed nonnegative integral reconstruction nonzero on
each basis vector, contrary to the [ordinary fan neighborhood lemma](2026-11-18-142833-missing-null-root-directions-and-posets-at-branching-vertices.md).
This argument concerns the actual original presiltings and does not
require a separate realization of a changed diamond as an algebra.

In particular a terminal arrow line, one supplying no further entry,
is a subbimodule. Projecting away its entry gives a diamond with all
sizes open by equivariance and open projection. If that entry is
removable by a change affecting only it when H has a specified rank,
every indecomposable lift in that rank locus projects to an
indecomposable diamond: any block decomposition downstairs can be
lifted and the entry again set to zero upstairs. These lifts are
therefore bounded, with the identity as size reconstruction.

## Neither side of the rectangle has a change at both positions

Here the changes from 2→1 and 4→3 can each be used at only a single
position. The triangles on 1,2,4 and 1,3,4 require H to supply at
least one of E,J and at least one of P,M, respectively.

Suppose H supplies an arrow leaving 1. It then supplies a terminal
arrow leaving 1 by a change affecting only that arrow. This is
immediate for E. If H supplies P, P cannot supply G, since the
nonzero two-step product from H to G would force changes at all four
rectangle positions by commutativity. If P supplies E, composition
gives an isolated change from H to E. Otherwise P itself is terminal.
Dually, if H supplies an arrow entering 4, it supplies a terminal
arrow entering 4 by an isolated change. Hence if both possibilities
occur, choose H of maximal rank. Injectivity removes the terminal
arrow leaving 1 and surjectivity removes the terminal arrow entering
4. The projection to a diamond bounds both cases.

It remains, up to duality and order reversal, that H supplies only
arrows leaving 1. It supplies both E and P, by independent changes,
and supplies neither J nor M. For H injective the terminal-arrow
argument already suffices. For H surjective split V₁=K⊕V₄ with H
the projection. Set E and P to zero on the complementary V₄ by
their two changes. The surviving five entries are

    K→V₂,    K→V₃,    V₂→V₃,    V₂→V₄,    V₃→V₄.

Their effective changes are those of the diamond obtained by restricting
the original bimodule to its subspace of entries with H=0. Indeed
Hom(V₄,K) in the stabilizer of H changes E,P on the chosen complement
only, and both corrections back to zero are independent and affect no
other arrow. Changes from 3→2 act on the two surviving positions as
before; a change from 2→1 on G uses only its free K-component, since
there is no change on J. Bases at K,V₂,V₃,V₄ are independent.
The reduced diamond has open orbits in every size: prescribe its sizes,
take dim V₁=dim K+dim V₄, fix a surjective H, and divide the fibre by
the two free complementary-entry translations. Orbit and ambient
dimensions lose the same base and translation dimensions. Every
decomposition lifts through V₁=K⊕V₄. The diamond argument again
applies with this additive reconstruction.

## Exactly one side acts at both positions

Take the fully effective change to be β:4→3 by simultaneous duality
and order reversal. It adds uH to P and a nonzero multiple of uJ to
G, using the same u:V₄→V₃. Absorb the coefficients in the chosen
bases. The pair 2→1 acts nowhere, or both sides would be fully
effective. Coverage on 1,2,4 gives an independent change adding H
to E, and coverage on 1,2,3 gives a change adding P to E from
the pair 3→2.

For H injective, E is removable and terminal. For H surjective, if
H can add to M, this change affects only M and removes that terminal
entry. Both cases project to diamonds. Suppose then that H is
surjective and no change adds H to M. Some 3→2 change must add
J to M: otherwise all off-diagonal changes at dimension (1,1,1,1)
give at most one orbit dimension on E and one from β on P,G, besides
the three vertex-torus dimensions. This is too small for six entries.
Choose a 3→2 morphism nonzero on both E and M, by taking a linear
combination if necessary. Only this subgroup of changes is needed.

Write V₁=K⊕V₄. Set E and P to zero on V₄, using the independent
change into E and the coupled β change into P,G. Denote the remaining
maps by

    a:K→V₂,   b:K→V₃,   c:V₂→V₃,   d:V₂→V₄,   m:V₃→V₄.

The group contains the following changes with arbitrary v:V₃→V₂ and
t:V₄→K, where λ≠0:

    (a,m) ↦ (a+vb, m+λdv),          c ↦ c+btd.

For the second change use the unipotent t in the stabilizer of H.
It produces values at,bt on the complementary V₄ of E,P. Cancel
the first independently and the second with β. The compensating
change on c is a nonzero multiple of btd, which can be rescaled.
The other normalized entries are unchanged. Keeping this correction
is essential.

Choose b and d of maximal rank; the two are independent unrestricted
coordinates in this chart. Use

    K=K₀⊕U,      V₃=U⊕U′,      V₂=S₀⊕S,      V₄=S⊕S′,

with b,d identities on U,S respectively. At least one of K₀,U′
is zero and at least one of S₀,S′ is zero. The btd change removes the
whole S→U block of c. The v change removes the values of a on U and
the block U′→S of m. The two earlier blocks U→S of a and m share
one parameter and leave a single free map U→S. All remaining maps are

    K₀→S₀, K₀→S,  U→S, U→S′, U′→S′,  S₀→U, S₀→U′, S→U′.

Independent bases at the displayed spaces lift and act on these entries
as ordinary vertex bases. When b is injective and d surjective the
remaining square is U–S–U′–S₀–U. When both are injective it is
U–S–U′–S′–U. When both are surjective it is K₀–S₀–U–S–K₀.
When b is surjective and d injective it is the path K₀–S–U–S′.
Zero dimensions can further shorten these diagrams. Decompositions
preserve all the normalized identities and reconstruct the two initial
pivots and V₁=K⊕V₄. The path has finite type and each square has
its positive integral null-root direction after reconstruction.
The neighborhood lemma excludes unbounded indecomposable presiltings
in all four cases. This settles the complete residual graph.

Finally (rad A)³=0 makes the cross bimodule radical semisimple in
every sign partition. If there is no missing integral vector, the
first-layer graphs are Dynkin and their compatible lists have at most
four objects by hereditary tilting completion. There are finitely many
lists and orthants. The preceding bounds therefore give finitely many
indecomposable ordinary two-term presiltings, implying brick-finiteness.
For a brick-infinite algebra in the stated class some integral vector
is thus missing. The [common-weight stable-family theorem](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md)
gives the required ordinary bricks of one dimension vector.
