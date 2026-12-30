# One indecomposable lattice polytope per brick for all finite torsion quotients

Date: 2026-12-22T14:07:19+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field. Use
K=K₀(mod A), with classes written [M], and K_ℝ its real
span. For a polytope in this space orient edges by increasing
ordinary length whenever this is generic.

**Theorem.** The following are equivalent.

* A is E-finite.
* Every finite lattice quotient of tors A is the oriented
  graph of a lattice polytope in K_ℝ, with a cover labelled
  B directed by a positive multiple of [B].
* Even for every **continuous** finite quotient it is possible
  to assign distinct vertices of a real polytope in K_ℝ to all
  its elements so the covers give edges in the stated directions.
  Additional vertices and edges are allowed in this test.

For the second condition one asks in particular that retained
cover labels give unambiguous labels in the quotient. Under
E-finiteness we have the following stronger conclusions.

1. There is a canonical Minkowski indecomposable lattice polytope
   P_B for each brick B. Use origin at its least vertex. For any
   finite lattice quotient q with retained labels D one may use

       P_D = Σ_{B∈D} P_B.                                        (1)

   Arbitrary strictly positive real coefficients give the same
   fan. Every nonempty face has vertex set a binuclear interval,
   and all of them occur, ordered by containment. Its dimension
   is the size of its simple list S as in the
   [nested semibrick formula](2026-12-22-140536-finite-quotients-and-their-faces-labelled-by-nested-semibricks.md).
   Thus (2) there counts the p-faces in **any** interval of q.
   The face exposed by θ has vertex set [q(l_θ),q(u_θ)].
2. P_B has jumps one across every occurrence of B. All its other
   jumps belong to labels strictly forcing B and have minimum
   zero on each such label. Here jumps are measured in the
   corresponding brick vectors. In particular this construction
   depends only on B in A, with no choice of cutoff.
3. The virtual integral support functions of the fan in 1,
   modulo linear functions, are free on the P_B with B∈D.
   Their cone of convex functions is given by nonnegative
   minima of the jumps, one coordinate per retained brick, as
   in the [triangular construction](2026-12-22-140202-edge-lengths-from-brick-labels-and-a-triangular-construction-of-polytopes.md).
   For D closed under brick sections another integral basis
   uses the ordinary submodule polytopes N(B) of the same bricks.
   In that case their sum also has the same normal fan as (1).

For comparison, the Newton polytope and graph contraction result
of [Aoki–Higashitani–Iyama–Kase–Mizuno, lines 3359–3392](https://arxiv.org/abs/2203.15213v4)
uses g-finite A and equality of the torsion parts of a module.
The [earlier integral coordinates](2026-11-28-122115-integral-brick-coordinates-for-submodule-polytopes.md)
use submodule polytopes at a length bound. Here D need only
be closed under **forcing** and (1) requires no module whose
torsion parts realize the quotient. We prove no such module
realization statement for an arbitrary D. For the distinction
see [ringel-brick-chain-filtrations Claim 27](../../ringel-brick-chain-filtrations/notes/2026-10-03-045508-eight-element-nonrealizability-self-contained-proof.md)
(proved/agent), which treats a general algebra outside our
E-finite hypothesis. For the analogous construction in central
hyperplane arrangements see [weak shard polytopes](2026-12-22-140355-weak-shard-polytopes-and-quotientopes-of-congruence-uniform-lattices-of-regions.md).

## The starting polytope

Assume E-finiteness. For a finite lower set D first enlarge
it to E, the bricks of length ≤m for a sufficiently large
m≥1. This is finite by Claims 9–10. In fact for the starting
construction one can use **any** finite E closed under brick
sections. It is a lower set by the pair filtration theorem
and order in its quotient q_E is inclusion on membership
lists, by the nested semibrick formula.

Write t_x M for the torsion radical of M at x∈tors A. Take

    N_E = Σ_{B∈E} N(B),         N(M)=conv{ [L] : L⊆M }.

The vertices are exactly g(x)=Σ_{B∈E}[t_x B], with equality
exactly on the fibers of q_E. First, every submodule of a
member of E has membership determined by q_E. This follows
by filtration into brick sections in the class, using images
and cokernels of nonzero nonunits. Hence so does each radical
on the list. Second, these choices of submodule can be exposed
simultaneously and strictly. For all alternatives L⊆B use
the vectors of t_x B/(L∩t_x B) in x and negatives of those
of L/(L∩t_x B) in x^⊥, omitting zero. They admit a strictly
positive common weight. Otherwise a nonnegative relation,
taken rational and cleared, contradicts equal-class Hom
(Claim 9). There are only finitely many class vectors. This
proves exposure and also shows that different choices of
radicals give distinct vertices. The choices recover B∈x
by testing the whole module.

For any θ the two radicals at l=l_θ and u=u_θ are the least
and greatest maximizing submodules of each M. Indeed compare
any L first to t_l M by intersection. Missing part of t_l M
costs strictly positive weight and the image of L in M/t_l M
has nonpositive weight. The analogous comparison at u uses
nonnegative weight on the missing part and strictly negative
weight on any nonzero image in M/t_u M. Here l^⊥ and u^⊥
test nonpositive and strictly negative weights on subobjects,
as follows by taking a maximal-weight subobject of smallest
or largest length. Also t_x M maximizes for every l≤x≤u,
since t_x M/t_l M is in u∩l^⊥. This proves there are no other
vertices by exposing them with θ. In general the vertex set
maximizing θ is exactly

    [q_E(l),q_E(u)].                                             (2)

Necessity follows by testing B∈l and B∈x on E. For sufficiency
use a lift in [l,u] and constancy of the actual radicals.

Let S be the retained θ-stables. Differences on the exposed
face lie in the span of [S], since the intervening factors
t_x B/t_l B for a lift l≤x≤u are semistable and their stable
types are brick sections of B. Conversely, for each C∈S use
the step out of l corresponding to Filt C in the semistable
category. All radical increments lie in Filt C by the interval
correspondence and the increment on C is C itself. Thus the
face spans precisely those directions. They are independent by
Claim 9. We conclude from the nested semibrick formula that
the edges are exactly covers with the stated directions and
that every selection of k incoming edges occurs at the top
of a k-face.

## Construction on all quotients

In (2) of dimension two let S={B,C}. The interval is a
polygon with first edges labelled B,C. They are exchanged
on the final edges. Indeed the two coatoms are the images of
the left perpendiculars of the two simples of Filt S, and
each contains just the other simple from S. A label cannot
occur twice on one chain, by its membership test. All other
edges have labels filtered by B,C and using both. This uses
the restriction to the torsion lattice of Filt S in the
proof of the nested semibrick formula. Thus these labels are
strictly higher in forcing and their class vectors are integral
combinations of [B],[C]. The one-incoming vertices are exactly
the singleton lists in E by the point formula. We have all
the hypotheses of the triangular construction.

Apply it to N_E with v_B=[B]. The sum in (1) contracts precisely
the edges outside D. The induced quotient q_E→q_D exists by
membership, with each fiber an interval, hence connected.
Thus the gradients give exactly the vertices indexed by q_D,
and their maximal normal cones are the unions over these
fibers. The new face exposed by θ has vertex set the image of
(2). Indeed every closed old cone containing θ contributes
and the unions introduce no further vertices there. This
proves the face assertion as a statement of incidence.

For dimension, adjacent old vertices in (2) have label semistable
at θ, by lifting their edge inside [l,u]. When retained in D
it is filtered by the list S of θ-stables **in D** by forcing.
Thus gradient differences on the new face lie in the span of
[S], by connectedness of the old face graph. Each C in this S
occurs as an initial edge of the old face and retains a strictly
positive jump. This gives equality of the span and proves the
dimension. In particular the graph and its directions are as
claimed.

## Canonicity and integral bases

For E⊆E′ as above, the fan of N_{E′} refines that of N_E by
summation. A function on the latter has zero jumps on edges
contracted in q_{E′}→q_E. All remaining jumps are exactly
repetitions of the corresponding jumps for E, since both
gradients descend and a cover projects to a cover with the
same label. Every old cover is lifted. Thus on going to a
larger set our prescribed minima persist with extra zeros.
Uniqueness in the triangular construction proves independence
of E, using a common larger cutoff. The same reasoning works
between any two lower sets via a common cutoff. Conversely
zero jumps on contracted edges give precisely the functions
on the quotient fan, by connectedness of the fibers.

Each [B] is primitive. It is the class of a simple in the
length heart at tors B and the heart basis goes to an integral
basis of K via the alternating class. Thus integral gradients
are equivalent to integral jumps under the normalization at
zero. The integral basis assertion follows from part 4 of
the triangular construction. For section-closed E, each N(B)
on that fan has jump one on each edge labelled B and only
strictly shorter other labels, by the radical description on
covers. Indeed a nonzero increment filtered by a label C puts
C among brick sections of B. If the lengths are equal then
B=C, and on its own edge the whole B enters, since B is
free at the bottom and torsion at the top. This proves the other integral basis by
unitriangularity.

## The converse

Suppose A is E-infinite. Take two Hom-orthogonal bricks B,C
of proportional composition vectors. They exist by the
[curve theorem](2026-12-22-042620-a-curve-of-full-exact-embeddings-and-pruefer-modules-of-finite-bricks.md).
Indeed on a closed fiber both the total dimension over the
residue field and the dimensions of the primitive idempotent
components over it are bounded. Thus only finitely many rays
occur, even over a finite field.

Take a continuous finite lattice quotient retaining both by
combining the [finite observations](2026-12-22-045906-automatic-continuity-of-torsion-lattice-quotients-over-every-field.md)
for B and C. At tors{B,C} its two lower covers labelled B
and C survive and remain distinct, since each misses just
one of the two modules. This uses the wide interval of the
semibrick, as in the [pair filtration proof](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md),
valid without E-finiteness. Two distinct edges entering a
vertex of a polytope cannot have the same directed ray.
This disproves even the weakest test.
