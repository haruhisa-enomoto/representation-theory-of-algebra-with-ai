# Fixing the finite counter operations before transferring independence

Date: 2027-01-01T10:37:08+09:00
Agent: Codex /root
Status: proved/agent, using the cited constructions at proved/agent status.
No independent audit or owner check.

In applying the constructions of the representation-at-infinity
thread to independence we need to fix **standard** finite matrices
and be able to use their properties in arbitrary models of ZFC.
Here is the finite preparation for the
[counter operations](../../representation-at-infinity/notes/2027-01-01-092251-a-finite-directed-category-implementing-both-directions-and-both-tests-of-a-counter.md) and the
[two-degree variant](../../representation-at-infinity/notes/2027-01-01-102556-reversible-computations-by-serre-orbits-in-two-cohomological-degrees.md). This goes beyond merely using
an assertion of existence of some finite lifts inside the theory.
No size estimate or numerical table is claimed.

## 1. What a finite certificate has to show

Work over a fixed prime field. In the notation of §§2–4 of the
counter operations, fix one of U,D,Z,P. The finite directed dg
category C, the chart tests, and the inclusions a,b from the
common chart are fixed independently of any counter program.
Write B=C^{⊗3}⊗W. We can use either of the two auxiliary W,J
in the cited constructions. The preliminary data for the identity
operation need no search.

Search for a finite cell B-bimodule K with the following data.

* Its output restriction to the three a charts is isomorphic
  to that of (a bᴸ)^{⊠3}⊠J, where bᴸ is left adjoint to b.
  Likewise its input restriction to the three b charts is
  isomorphic to that of the same bimodule. By restriction here
  we mean **extension of scalars** on the indicated variables,
  using the opposite on the inputs.
* The corresponding extensions to excluded charts, if required,
  are contractible.

It suffices to test the two positive sides separately. The
output calculation identifies the right adjoint of K⊗− on
a-marks, including its maps on their graded self-Hom. The
input calculation identifies K⊗− on b-marks. Consequently
the counit is invertible by testing on the a-mark in all degrees,
as in §3 of the counter operations. In detail the source and
target are isomorphic to the same mark. On maps into that mark
the counit induces the map on graded self-Hom by the right
adjoint, which is an isomorphism. Alternatively a coherent
identification in the category of pairs can be used. Existence
of a K satisfying the two tests follows from the stronger
coherent lift in [the three-copy lemma](../../auslander-reiten-counterexample/notes/2026-12-16-155337-three-tensor-factors-let-an-adjoint-return-a-ray-and-kill-its-origin.md)
with the excluded charts as in the counter operations. The
finite cell assertion uses directedness, including for the
enveloping algebra.

## 2. Why these tests have finite positive witnesses

Here is a presentation argument to avoid an effectiveness
assumption on a choice of inverse equivalence of infinite categories.
Work with the actual diagram categories of the
[signed calculation](../../auslander-reiten-counterexample/notes/2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md),
§§3–6.

* First replace each layered block by its chart with the finite
  list of free letters, strict matrix inverses and degree −1
  equation letters of §4 there. Keep the span of the three
  blocks, using their two transitions. This step is explicit
  on projectives by restriction of vertex evaluation and
  the substitution sending links to identities. Both the
  ordinary inclusion and insertion on this diagram are given
  by finite matrices of words on sums of vertex evaluations.
  Insertion is the dg substitution in §6, including the rule
  on equation letters, and commutes with the two face maps.
  For U,D use the common preimage chart for the two readings,
  so that **no inverse substitution** is required. For P use
  the positive chart, and for Z the zero chart.
* Impose the transition equivalences and the remaining perfect
  tests from §2 of the counter operations on that diagram.
  A concrete dg model for localization on compact generators
  is obtained by adjoining the indicated cones as twisted
  complexes, adjoining a degree −1 contraction with differential
  the identity for each object killed, and taking the full
  subcategory on the original vertices in the resulting dg
  quotient. This is the standard dg quotient by objects over
  a field. Equivalently one can see the localization on modules
  directly. The restriction of an extended module is local
  since the tests are contracted. For the unit into restriction
  after free extension, filter the added words by the number
  of formal contractions. The cone is generated under sums,
  shifts and cones and sequential colimits by the killed
  representables, since each nonempty word begins at a killed
  object after its initial segment in the original category.
  Its graded pieces are sums of the corresponding representables
  tensored with complexes of vector spaces. Thus the unit is
  localization, restriction is conservative on the vertices
  and the counit is invertible. Adding the finite cones before
  the quotient does not change the module theory up to derived
  equivalence, by generation. The vertices still generate
  afterwards by the same cone formulas.
* This gives a common chart S with finite word expressions
  and enumerable equalities. Composition, differential, the
  inverse relations, the diagram actions, and the finite
  contractibility relations suffice. For tensor products use
  finite sums of tensors with their linear relations. The
  inclusions a,b on objects of D(S) are given by the two
  explicit restrictions just described. Each vertex of C
  reads a finite sum of vertices of S, with maps given by words.
  Thus the bimodule for a or b is finite free on the S side
  at each C vertex. The bimodule for the left adjoint is given
  by the transposed representables on that side, reversing
  the C action. This follows by tensor-Hom adjunction on the
  representables. Using the finite directed diagonal resolution
  on C makes each of these a finite cell bimodule, with all
  differentials given by finite expressions. The same statements
  hold for excluded inclusions.
* On the positive output side, extending a bᴸ along a gives
  bᴸ, and on the positive input side extending along the
  opposite of b gives a. Indeed the first composition uses
  aᴸa=1 and the second bᴸb=1. This is the point of using
  the common chart. Consequently the target of each comparison
  in §1 has a specified finite cell model, even though the
  unlocalized composite need not be perfect. Extending a
  candidate K is computed on its vertex cells by the same
  matrices.

For two finite cell modules of this description, isomorphism
in the derived category has finite witnesses. They are cycles
of degree zero in both directions and homotopies of the two
composites to the identities. Use finite matrices and include
finite derivations of every required word equality. Finite
cell modules are homotopically projective, so genuine
isomorphisms admit these data. Contractibility uses just one
homotopy. Enumerating all codes and all positive witnesses
together therefore terminates. This is the same principle as
the [integral finite-certificate construction](../../auslander-reiten-counterexample/notes/2026-12-08-173624-a-terminating-integral-construction-of-the-unstabilized-single-sphere-successor-and-the-final-multiplication-table.md)
but the ground field and the chart presentations here are
different.

## 3. Scope of the preparation

Choose the first successful descriptions in a fixed effective
ordering by total certificate length and lexicographic order.
There are only finitely many preliminary tests. Their actual
finite calculations can be verified in ZFC independently of
any program to be simulated. Extension of fields preserves the
displayed identities. No search through a list of all marks,
or for the graph of a noncomputable function, is being used.

Thereafter the [ordinary line](../../auslander-reiten-counterexample/notes/2026-12-12-113513-one-line-realizes-both-a-dg-algebra-and-its-successor.md)
and the [complete resolutions](../../representation-at-infinity/notes/2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md), §§2, 6, use
the explicit directed resolutions, shifts by upper bounds on
finite ranges and finite linear algebra. In the two-degree
version the induction of §4 of that note on two degrees
only requires finite directed resolutions, finite representatives
of the adjunction map and their cones. The left adjoint of
the last-vertex embedding reads a finite complex, so one
can choose that map by solving for the identity under the
finite Hom isomorphism. A projector on a finite minimal
complex is split by the nilpotent lifting described in §6
there. Choices of strict models on a directed enveloping
algebra can always use its finite directed bar. Thus these
steps introduce no infinite chart choices.

This preparation covers the square construction with either
of the stated W. It does not rely on the variant using the
extra crossing between two diagrams.
