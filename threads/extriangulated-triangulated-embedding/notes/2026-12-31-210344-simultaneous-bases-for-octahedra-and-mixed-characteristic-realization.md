# Simultaneous bases for octahedra and the mixed-characteristic realization

Date: 2026-12-31T21:03:44+09:00
Agent: Codex
Status: proved/agent

## Result

For every prime p the Puppe hull T_p of
[the September construction](2026-09-16-073424-mixed-characteristic-pretriangulated-hull.md)
satisfies the octahedral axiom. Consequently it realizes the specified
three-object example C_p fully, with extension-closed image and all extension
labels. By [the coherent arrow obstruction](2026-09-16-071403-mixed-characteristic-topological-obstruction.md)
this triangulated category has no stable ∞-categorical enhancement.

More generally, start with T₀ = Kᵇ(proj R) for R = k[ε]/ε² and k = 𝔽_p.
For **any** set S of interval lengths at least two, replace the endomorphism
ring of each shift of each L_n with n in S by ℤ/p², identifying the old
socle generator t with p. Use exactly the compositions, suspension and
distinguished triangles of Sections 1–3 of the September construction, with
S in place of {2}. Write T(S) for the result. Each T(S) is triangulated,
has a tilting object P with endomorphism ring R, and has no stable enhancement
when S is nonempty. Different sets give inequivalent triangulated categories.
Thus even the single C_p has continuum many inequivalent such targets, by
taking all S containing 2.

The point in (TR4) is to choose bases for the entire octahedron modulo the
radical. Arbitrary lifts of unrelated base changes can fail, as in the
Schur complement example at the end of the earlier note.

## Maps with prescribed residues

Use finite sums of shifted intervals as in the earlier note, and write J
for the categorical radical. Recall the following facts from Sections 1–4
there. The two categories have identical objects, semisimple quotient and
additive radicals, and products agree under the comparison whenever one
factor is radical. An arbitrary matrix acts on J according to its old
matrix under the digit comparison. In particular a matrix of scalars on
multiplicity spaces in T₀ and any entrywise scalar lift in T(S) act alike
on J. The ambiguity of the lift lies in socles killing J. These facts apply
simultaneously to all the selected lengths, since each changed socle kills
every radical map on both sides. The arguments of Sections 1–4 therefore
give (TR1)–(TR3), including Hom-exactness, for every S. The suspension
identifies the chosen generators and commutes with scalar lifting.

A *partial permutation matrix* has at most one 1 per row and per column
and all other entries zero. We impose this condition separately at each
indecomposable type in the semisimple quotient. If an arrow in T₀ has
the form D + r, with D such a matrix of identities and r in J, use the
lift D + r in T(S) under the radical identification. The composite of two
arrows of this form lifts to the composite of their lifts. Indeed the two
identity matrices compose by partial matching, and all other terms lie in
the common additive radical. In particular equations of paths, including
zero paths, are preserved. The same comparison works for signed partial
permutations with the signs lifted literally whenever matching signed paths
are used. We will only need unsigned paths.

**Triangles.** If the three arrows of a distinguished triangle in T₀
have partial permutation residues, the lifted triangle is distinguished
in T(S). For an identity entry in the residue of one arrow, split off
its contractible triangle. This can be done by permutations and changes
of basis congruent to the identity modulo J. Indeed after permuting the
pivot into place it has the form 1 + r and the rest of its row and column
are radical. Normalize by the inverse of 1 + r and clear that row and
column. Consecutive zero composites force the matching row and column
of the adjacent arrows to be zero. All these operations, including
inversion of 1 + r, transport identically on lifting, by multiplication
in the common radical and the preceding rule. Allow the corresponding
suspended change of basis on the last term. Repeat until only a radical
triangle remains. This last triangle is distinguished upstairs by
definition, and contractible triangles split off with actual identities.
The procedure also works at the connecting map by changing the basis
of the unsuspended object. No change of signs of general digit lifts is
needed.

## A simultaneous basis lemma

Use the following elementary diagram of finite-dimensional k-spaces.
There are central vertices M_i indexed by the integers, two intermediate
vertices U_i,V_i between M_i and M_{i+1}, and arrows

    M_i → U_i → M_{i+1},       M_i → V_i → M_{i+1}.

Both paths displayed have the same composite. Through each M_{i+1},
the two crossed paths U_i → V_{i+1} and V_i → U_{i+1} vanish. Assume
finite support. Then one can choose bases at all vertices in which
**every arrow** is a partial permutation matrix.

First, all paths of length three vanish, by changing the leg of a
diamond to obtain a crossed path. Whenever a path of length two acts
nontrivially, a summand can be split off as follows.

- For a diamond choose a vector x at M_i whose image y at M_{i+1}
  is nonzero. These and the two intermediate images give the four
  one-dimensional spaces of a subrepresentation with arrows 1 on the
  diamond. There is a retraction. Choose a functional taking y to 1
  and pull it back along the arrows to the two legs and then the common
  path to M_i. Put zero elsewhere. This respects incoming arrows at M_i
  by length-three vanishing. Outgoing arrows kill y for the same reason.
- For the path from U_i through M_{i+1} to U_{i+1} do the same on its
  three vertices. The unwanted outgoing leg in the middle kills the
  middle vector and the unwanted incoming leg is killed by the middle
  functional, by the two crossing relations. Length-three vanishing
  deals with the ends. The V case is identical.

By induction the remainder has all length-two composites zero. At each
vertex split off the sum of incoming images as a vector subspace, choosing
a complement. Arrows now go from complements to incoming subspaces, so
the basis problems are separate forks with two arrows pointing out or
two pointing in. In the outgoing case choose a basis adapted to both
kernels, beginning with their intersection, and extend the two induced
image bases at the targets. Dualize for an incoming fork. This proves
the lemma.

## Applying the lemma to Verdier's octahedron

Use the usual convention with four distinguished triangles

    X —f→ Y —i→ A —j→ ΣX,
    X —gf→ Z —k→ B —l→ ΣX,
    Y —g→ Z —u→ C —v→ ΣY,
    A —a→ B —b→ C —(Σi)v→ ΣA

and equations

    a i = k g,       l a = j,       b k = u,       v b = (Σf) l.

This positive sign convention for the fourth connecting map is the one
from the standard complex cones, with the target first in the cone.
Read the octahedron in T₀, extend by all shifts, and reduce modulo J.
The two successive diamonds are

    Y → Z → B,         B → C  → ΣY,
    Y → A → B,         B → ΣX → ΣY.

Their relations are the first and last equations. At B the two zero
composites are l k and b a. At ΣY they are (Σg)v and (Σi)(Σf). Thus the
diagram has exactly the relations required in the lemma, on interchanging
the names of the legs when necessary so that the zero paths are crossed.
The remaining arrows of the octahedron are paths in this diagram.

For each n apply the lemma to the multiplicities of the **one fixed**
interval L_n in this doubly infinite diagram of shifts. They have finite
support, since each of the six objects is a finite sum and no interval
is periodic. The basis at ΣʳX for this multiplicity specifies the basis
of the Σ⁻ʳL_n multiplicity in X, and similarly for the other five objects.
Consequently the basis choices are compatible with suspension. They are
made separately at the six positions even if objects happen to coincide.
Lifting these bases by pure scalar matrices in T₀ gives an isomorphic
octahedron in which all arrows, including all composite arrows, have
partial permutation residues.

Lifting the arrows now gives a genuine octahedron in T(S). Each of its
four triangles is distinguished by the triangle argument above. Each
of the required path equalities holds by the composition rule. It remains
to make sure that one obtains an octahedron on the *given* pair of maps.

## Preserving the two prescribed maps

Begin with any composable pair in T(S). By changes of basis at X,Y,Z
put both residues in partial permutation form. Over k this just uses
bases at the middle adapted to the incoming image and outgoing kernel,
then lifts and extensions of bases at the ends. Arbitrary lifts of these
invertible bases are invertible in T(S). Write the pair in the new
coordinates as D + r, E + s with radical corrections. Start the T₀
octahedron on this pair interpreted in T₀.

Suppose the simultaneous bases in the preceding section use pure scalar
matrices H_X,H_Y,H_Z on the first three terms, changing D,E to D′,E′.
Thus

    H_Y D = D′ H_X,          H_Z E = E′ H_Y.

Lift each entry of H by the same digit rule on copies of a given
indecomposable. **These equations still hold exactly.** Each entry
of either side is a single entry or zero, so there is no addition of
scalars. For the radical corrections the transformed maps r′,s′ satisfy

    H_Y r = r′ H_X,          H_Z s = s′ H_Y

and these equations transport by the common radical action. Hence the
lifted octahedron starts on a pair isomorphic in T(S) to the original
pair. Transport along this isomorphism. If initial triangles on f, g
and gf have been prescribed, (TR3) and Hom-exactness identify the
corresponding triangles by isomorphisms fixing the ends of the first
arrows. Transport the maps of cones as well. This proves (TR4).

## Tilting and the family of targets

The stalk P = R in degree zero has End(P) = R and no self-maps to
nonzero shifts. Any interval of length greater than one has the usual
triangle given by its upper brutal truncation, itself and the lowest
term in its own degree. This is a radical triangle in T₀ (the attaching
map involves ε) and hence lifts to T(S). Thus P generates T(S) as a
thick subcategory and is a tilting object.

If T(S) admitted a stable enhancement, all intervals would be killed
by p. Indeed, for an interval in degrees [a,b], b > a, rotate its
truncation triangle to

    Σ⁻¹P[−a] → upper truncation → interval → P[−a].

The first two terms are killed by p by induction. Maps from P[−a]
to the upper truncation are zero by disjoint degrees, also in T(S).
Apply the scalar annihilation lemma of
[the enhancement obstruction, Section 1](2026-09-16-071403-mixed-characteristic-topological-obstruction.md).
This contradicts the additive order of the identity for every selected
interval.

For n > 1 an interval has a nonzero map to its shift by n−1. Use the
identity in the one overlapping degree from the lowest source degree
to the highest target degree. A homotopy boundary has only entries
in (ε). This nonzero group survives the change. Hence P is the unique
indecomposable tilting object up to shift. For any interval X its length
is one plus the width of the set of i with Hom(P,ΣⁱX) nonzero. Indeed
these groups in T₀ compute cohomology, supported precisely at the two
ends for n > 1 and in the sole degree for n = 1, and the groups are
unchanged here. Thus a triangle equivalence preserves length. The
identity order p² distinguishes the selected lengths, recovering S.

For S containing 2 the full subcategory on P, its shift and the two-term
interval is unchanged from T({2}), including all its degree-one groups
and elementary triangles. Section 5 of the September construction
therefore gives precisely the required realization of C_p.

## Canonical implications

Claim 29 now gives actual triangulated realizations. The mixed-characteristic
example separates triangulated realization from stable enhancement. The
general Hom-finite field-linear question is unaffected.
