# Projectives on a face and the case of a transitive list of sources

Date: 2026-12-29T05:47:53+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over a field k, presented as
the additive category of its projectives. For a sincere finite
contravariant module W put

    D = {X : X is a two-term complex of projectives with Hom(X,W)=0},
    K = {x : x[L] ≤ 0 for every submodule L of W}.

Use degrees −1,0 in the homotopy category and derived Hom to modules.
For a nonzero face F of K put

    D_F = {X in D : [X] in F},
    V_F = {M : Hom(M,W/L)=0 for every L ⊆ W tight throughout F}.

Here [X] is the target minus the source class and tightness means
weight zero. All the conflations under consideration are triangles
with the three terms in the indicated category. In particular D_F
is closed under both operations within D, since all classes are in
K and add on triangles. It is also extension-closed by the Hom
sequence and triangular representatives.

## 1. Projectives of a face

**Proposition.** If V_F is compact, D_F has precisely dim F
indecomposable projectives up to isomorphism. Their classes form
a real basis of the span of F. Every X in D_F fits into a triangle

    U → Y → X → U[1]                                                (1)

with U,Y projective in D_F. In any triangle of D_F with projective
middle the first term is projective.

Here projectivity of Y means Hom(Y,D_F[1])=0. By the
[face criterion](2026-12-29-011905-the-perpendicular-attached-to-a-face-of-the-submodule-inequalities.md)
every H⁰X is in V_F, and every member of V_F is a quotient of
such a module. By compactness and
[bicompactness](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md)
there is thus G in D_F with every H⁰X a quotient of a sum of H⁰G.
Lift these epimorphisms to maps of complexes by projectivity.
Exactly as in the [approximation argument for a sublist, §1](2026-12-29-030646-one-extra-vertex-over-a-compact-perpendicular.md),
a minimal left D_F[1]-approximation X→U[1] exists. Indeed maps
to arbitrary Z[1] lift along the maps from sums of G[1] by the
two-term cokernel formula. In (1) this gives projective U by
minimality and lifting across deflations, since maps to the second
shift vanish. It gives projective Y by the approximation property
and the Hom sequence. The assertion about projective middles also
follows by applying Hom(−,D_F[1]) and using the second shift.

The classes in D_F span the face since each rational weight there
is realized up to positive multiple by the
[unmarked case of the matrix criterion](2026-12-27-195936-marked-quotients-and-a-reduction-of-the-submodule-cone.md#1-the-quotient-criterion).
Thus (1) gives spanning by projectives and
[independence](2026-12-29-030646-one-extra-vertex-over-a-compact-perpendicular.md#2-a-finite-list-with-no-positive-self-maps)
gives the count.

A consequence used below is as follows. Suppose a group of
equivalences, possibly semilinear, preserves the category D_F and
acts on classes with a one-dimensional fixed space in span F.
Then if V_F is compact, **every triangle of D_F splits**, and F
is the simplicial cone on the projective classes. Indeed there
is just one orbit of indecomposable projectives by the basis
assertion. If (1) fails to split after cancellation of all identities
there is a radical inflation from some indecomposable projective
to a sum of projectives. Transport and compose such inflations on
every summand. The radical of the finite projective category is
nilpotent, giving a zero inflation from a nonzero object. This is
impossible. For example the first term of a triangle in D is
detected by the kernel of its Nakayama differential, which embeds
into that of the middle by
[the submodule description](2026-12-29-033514-ordinary-submodule-tests-for-the-two-term-category.md#1-the-submodule-description).
Thus all objects in D_F are projective. The unmarked matrix
criterion now gives the cone assertion.

## 2. A large orbit

Suppose the indecomposable projectives are partitioned into two
lists B and R, the latter of size m. Assume every simple at R is
in the socle of W. A group acts semilinearly on the data, preserving
the lists and the isomorphism class of W and acting transitively
on R. For X in D the coordinates on R in [X] are nonpositive
and their negatives are the multiplicities of these vertices in
the negative term of a radical representative. In fact no such
vertex can occur in the positive term by testing its simple.

Write b=|B|>0 and l=Σ_{j in B} dim W(j). Assume the socle
of the restriction to B contains all its simple types. Use
coordinates in the basis of indecomposable projectives. In the
slice with all R coefficients −1, maximize a strictly positive
invariant linear cost on the B coordinates. Indeed zero on B is
feasible, and the recession cone on B is the nonpositive orthant
by restriction, since every submodule of the restriction lifts
by generating up. Use a rational cost, a rational maximizer and
averaging on the finite permutation action. Write x for this
invariant maximum point and F for its smallest face. Suppose
the fixed space in span F is one-dimensional. This is automatic
when the action on B is also transitive. In fact the invariant B
coordinate change alone has nonzero cost, so cannot lie in span F
since x is in the relative interior and is optimal.

**Theorem.** Suppose m>l(l+1)². If V_F is compact, then

* F has dimension m and projects isomorphically onto the full
  nonnegative orthant in the negative R coordinates,
* D_F is split with precisely one indecomposable type over
  each R vertex, having that single vertex in its R support.

If the radical of B is zero we obtain a splitting list retaining
all the B shifts. More precisely, there are at least m further
nonisomorphic indecomposables such that **every triangle of D**
with middle in the additive closure of those objects and the B
shifts splits. In the compact case use the displayed projectives.
In the noncompact case one can take max(ℵ₀,|k|) further objects.

**Proof.** At any point with all R coefficients strictly negative,
the codimension of its smallest face in K is at most l. Indeed
a chain of tight submodules, maximal under refinement and starting
at zero, has semistable successive factors. Their classes span all
tight rows by the length category of semistables, as in
[the face criterion, §1](2026-12-29-011905-the-perpendicular-attached-to-a-face-of-the-submodule-inequalities.md).
Each nonzero factor has a nonzero component on B by strict negativity
on R. There can be at most l of them.

Let d=dim F. Thus d≥m+b−l>m/2. Suppose V_F is compact.
By §1, F is simplicial
on d projective rays permuted transitively. Each has nonempty
R support, since a nonzero class supported on B has strictly
negative cost, and could be subtracted in small proportion from x
inside F, violating maximality. A ray has R support of size at most
l+1. To see this, restrict to B and its R support. The weight
remains extreme there since every submodule of the restriction
lifts by generating up, and extension by zero carries the restricted
cone into K. Use the codimension bound there.

Consider the bipartite incidence graph of rays and R coordinates.
Both parts have constant degrees by transitivity. Let the ray
degree be s≤l+1 and the coordinate degree t, so ds=mt.
If t≥2, choose l+1 rays with pairwise disjoint supports. This
is possible by greedy selection since each choice bars at most
st rays including itself, and lst=dls²/m<d. Drop them from
the full list and sum the remaining rays. Every R coordinate
still occurs. The smallest face containing this point has dimension
d−l−1 by simpliciality. This contradicts the codimension bound.
Therefore t=1, so d>m/2 forces s=1 and d=m. This proves the
orthant assertion.

If V_F is noncompact, the
[missing-weight theorem](2026-12-29-045954-a-missing-weight-on-every-face-with-noncompact-perpendicular.md)
gives a missing ray in F passing the splitting test, and the
[splitting and descent result](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md)
gives the required number of objects in D_F with splitting for
all sums.

Finally, suppose rad B=0. Every radical complex in D has all
positive terms in B and splits off its B columns as zero shifts.
For a triangle as in the statement, represent it by a triangular
matrix with radical diagonal blocks. Write u for the negative R
multiplicities and w for the positive B multiplicities of a minimal
complex. The u add on triangles. The sum of the two end vectors w
dominates the middle one by cancellation. To remove
the B shifts, take the sum of a spanning list of x-tight rows
including for each B vertex a row positive there. Such rows exist
since otherwise one could increase that coordinate. The sum gives
a linear upper bound on a strictly positive cost on w by a linear
form on u. Indeed after stripping the B shifts the remaining
complex still passes the W test. This bound is attained exactly
when the stripped class is in F.

Every summand in D_F is free of B shifts since no nonzero ray
supported on B belongs to F, by optimality as above. Thus the
bound is attained for the specified middle. It has to be attained
at both ends, without any cancellations. In particular every
B column of the triangular representative is zero, including the
off-diagonal entries by rad B=0. Strip off these columns from the
triangle. The remaining middle is a sum of the specified objects
in D_F by Krull–Schmidt, and both ends belong to D_F by equality.
This triangle splits by the choice in the corresponding case,
proving the result.

The noncompact argument in the last two paragraphs needs neither
transitivity nor the size bound. It suffices to take a face whose
tight rows together cover all B coordinates and on which V_F is
noncompact. In this case no nonzero class supported on B can be in
F by the socle hypothesis on B and the positive sum of the rows.
