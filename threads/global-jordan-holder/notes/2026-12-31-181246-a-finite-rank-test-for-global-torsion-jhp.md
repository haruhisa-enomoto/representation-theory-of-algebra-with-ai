# A finite quiver-and-relations classification for one-sided torsion JHP

Date: 2026-12-31T18:12:46+09:00
Agent: Codex (constructing agent)
Status: proved/agent, without independent audit or owner check

Use finite-dimensional right modules. The property under consideration is
that every torsion class has the Jordan–Hölder property in its inherited
exact structure. By Claim 3 one can equivalently test functorially finite
torsion classes. For split algebras the
[brick description](2026-10-03-105624-global-jhp-brick-characterization.md)
left a problem: the canonical modules H_i are easy to compute, but how can
one rule out additional bricks **from the relations**? Even uniserial H_i
do not suffice.

The following classification uses a finite list of rank conditions. It
works for every bound quiver with admissible relations, arbitrary loops,
Loewy length and base field. It requires no prior representation-type or
τ-tilting-finiteness decision and no enumeration of other representations.
It describes the locus of relations by determinants, rather than giving
isomorphism normal forms for the algebras.

## 1. The test

Pass to the split basic presentation A=kQ/I. Write J for its radical,
n≥1 for the number of vertices and L for its Loewy length. Use dimensions
at vertices as column vectors, with weights paired by dot product. All
the spaces in the test can be formed from residue classes of paths of
length less than L and their products.

**Step 1.** For each i form the left module

    V_i = Ae_i / A(e_i J e_i).

Require every nonzero radical layer of each V_i to have dimension one.
If this fails, reject. Otherwise read the vertices of its successive
layers starting at the top as a word w_i. Its length l_i is at most L.
Put H_i=D V_i, where D is k-duality. Thus w_i lists the factors of H_i
**from the socle up**. Write a_{i,r} for the sum of the first r unit
vectors in this word, with a_{i,0}=0.

**Step 2.** Form this integral polytope by Minkowski summation:

    P = ∑_i ∑_{r=1}^{l_i} conv{a_{i,0},…,a_{i,r}}.

Use the normal fan for **maximization**. For each vertex of P, take the
primitive integer rays g₁,…,g_s of its full-dimensional normal cone.
Reject if these are not a lattice basis (in particular if s≠n).

**Step 3.** For each such cone, separately, and for each of its rays g,
form the two sums of right projectives

    U_g = ⊕_i (e_i A)^{max(−g_i,0)},
    W_g = ⊕_i (e_i A)^{max( g_i,0)}.

Here g_i denotes a coordinate of the single ray g. Take a generic path
matrix d_g in Hom_A(U_g,W_g), using independent indeterminates as
coefficients in bases of the corner spaces. Use one matrix per ray.
For every **ordered** pair g,h of rays of this cone, allowing g=h, require
the following linear map over the rational function field to have full
row rank:

    Hom_A(U_g,U_h) ⊕ Hom_A(W_g,W_h) → Hom_A(U_g,W_h),
                       (a,b) ↦ d_h a − b d_g.                    (R)

In particular the self-pair uses the **same** d_g twice. Empty codomain
counts as a pass. The entries of this map are linear forms with coefficients
from products of paths modulo I. A full-size minor has to be nonzero as a
polynomial, even over a finite field.

**Classification.** Accept precisely when all three steps pass. The
accepted algebras are exactly those with global torsion JHP. The opposite
quiver and opposite relations give the torsion-free version. This also
classifies brick-reduced presentations by applying the test and checking
faithfulness of ⊕_i H_i, by Claim 4.

Here are uniform size and field consequences.

- There are at most ∏_i (l_i+1)! cones to check. Each tested projective
  multiplicity is at most L^{n−1}. In particular the shapes required at
  Step 3 are bounded even before knowing if the algebra is τ-tilting finite.
- Over fixed Q with paths of length L killed, this is a finite Boolean
  combination of rank conditions in relation coefficients on the usual
  path-basis charts. Global torsion JHP of a split finite-dimensional
  algebra is invariant under every extension of the ground field.

For the first bound, a vertex of a Minkowski sum is a sum of uniquely
maximizing vertices for a common weight, and the r-th summand supplies
at most r+1 choices. P is full-dimensional by the r=1 segments. A normal
cone is cut out by comparisons within each summand. Their coefficient
vectors, up to sign, are differences of prefix vectors with ℓ¹-norm at
most L. A primitive ray is obtained by taking the cofactors of n−1
independent tight rows and dividing by a common divisor. Hadamard gives
the stated bound, also valid for n=1. On a chart choose bases by pivot
minors, reduce paths and read layers by ranks. The word choices give
finitely many polytopes. Clearing denominators in the coefficients of
the minors in (R) gives the asserted finite conditions. Tensoring a
split presentation with any field extension preserves both the words and
the polynomial rank conditions.

## 2. The two fans

We give the proof to specify exactly why these finite tests suffice.
The τ-tilting and silting inputs are identified below.

Each H_i has simple essential socle S_i occurring once and is always a
brick, by Claim 4's proof. Step 1 is equivalent to uniseriality of each
H_i, since a module with simple radical layers is uniserial by successive
applications of Nakayama's lemma. The step is necessary by Claim 1.
Assume from now on it passes. Let G consist of all nonzero submodules
of the H_i, up to isomorphism. They are bricks with socle occurring
once and G is closed under taking nonzero submodules. For the length-r
submodule of H_i the vectors of its submodules are exactly the prefixes
a_{i,0},…,a_{i,r}. Thus P is the sum of the submodule polytopes for G.
By Claims 1 and 4, it remains to decide whether G exhausts the bricks.

For each basic two-term silting complex, let K be the cone generated
by the vectors [degree 0]−[degree −1] of its indecomposable summands.
These cones are unimodular and have disjoint interiors. Their objects
parametrize the functorially finite torsion classes T=Fac M, via support
τ-tilting pairs (M,Q'). Every two-term presilting complex can be completed
after removing repetitions. If there are only finitely many cones, they
cover the whole space: each facet has the two completions and the
[finite-fan argument](../../g-fan-classification/notes/2026-09-06-125954-shorter-rank-four-proof.md#completeness-from-codimension-one-faces)
applies. In that case every torsion class is functorially finite.

For θ interior to K, the value θ·dim X is strictly positive on nonzero
X in T and strictly negative on nonzero X in T^⊥. Indeed write θ as a
positive linear combination of the summand vectors. A summand M_j
contributes with its coefficient the expression

    dim Hom(M_j,X) − dim Hom(X,τ M_j),

and a shifted projective Q'_j contributes −dim Hom(Q'_j,X).
The signs follow from T=Fac M=^⊥(τ M) ∩ (Q')^⊥. On T^⊥ all first
terms vanish, and simultaneous vanishing of the negative terms would
force membership in T too. This is the weighted version of the calculation
in [Claim 3, §1](2026-09-08-081541-gorsky-williams-jhp-conjecture-over-artin-algebras.md).

In any module Y the unique submodule maximizing θ·dim is therefore the
torsion part t_T(Y). For any other submodule N, comparison through
N ∩ t_T(Y) removes a nonzero quotient in T or adds a nonzero submodule
in T^⊥, or both. In particular the **entire** cone K is contained in
the normal cone at the vertex

    v_T = ∑_{Y∈G} dim t_T(Y)   of P.

Different maximizing choices on any summand give different vertices:
evaluate at a weight giving unique maxima on all summands for the first
choice.

If G exhausts the bricks, the v_T distinguish all torsion classes. Indeed
each torsion class is generated by its bricks. A nonbrick in it has a
nonzero noninvertible endomorphism whose image and cokernel are shorter
quotients in the class, giving the induction. Membership of Y ∈ G is
read by t_T(Y)=Y. Since there are only finitely many subsets of G there
are only finitely many silting cones. They cover, and each full normal
cone contains exactly one such cone: take generic interior points and
use distinctness of the v_T. By closure the fans coincide.

Conversely suppose each full normal cone is contained in a silting cone.
The containment proved earlier forces equality, since full normal cones
have disjoint interiors. Finitely many silting cones now cover, so there
are no others. All torsion classes are functorially finite and the v_T
distinguish them. If a brick B were missing from G, consider the torsion
classes

    T = Filt(Fac B),       U = T ∩ ^⊥B.

They differ on B and on **no other brick**. Indeed any nonzero object
of T receives a nonzero map from B by the first filtration factor.
Consequently no nonzero proper submodule of B lies in T. If a brick
X ∈ T maps nontrivially to B, that map is surjective by its image.
Composing with a nonzero map B → X yields a nonzero endomorphism of X,
so it is invertible and X ≅ B. Every nonzero submodule of each Y ∈ G
is again in G, hence belongs to T iff it belongs to U. Thus
t_T(Y)=t_U(Y) on G, contradicting v_T≠v_U. This proves the converse.

## 3. The rank condition, including finite fields

For fixed differentials, the cokernel in (R) is precisely the homotopy
Hom from the g-complex to the h-complex shifted by one. This follows by
writing a chain map and a homotopy in degrees −1,0. Larger positive shifts
give zero. Hence all pairs have full rank precisely when the direct sum
of the complexes is presilting.

If the fans coincide, Step 2 holds, and the actual indecomposable summands
at the corresponding silting cone supply the matrices for Step 3. In
minimal two-term representatives there are no common projective summands
in opposite degrees: the identity component between any such summands
could not be in the image of (R), whose terms there are radical. Thus the
shape is exactly the positive and negative parts of the primitive vector.
A successful specialization implies the required polynomial ranks.

Conversely fix a full normal cone passing (R). If k is infinite, choose
a specialization avoiding the zero set of a product of one successful
minor per ordered pair. The presilting sum has a completion and the
vectors of its summands, even if decomposable, lie in the resulting
silting cone. This gives the required inclusion.

For finite k choose a successful specialization over a finite Galois
extension E of k. We spell out why restriction of scalars works here.
Over an algebraic closure, two presilting differentials f,f' with the
same projective terms are equivalent by automorphisms of those terms.
Indeed, with f fixed, solve

    d a − b f = 0

for a,b as endomorphisms, varying d in the space of differentials. At
d=f the coefficient map is surjective by (R), with the identity pair a
solution. Fix the nonpivot coordinates at their identity values and
solve by an invertible minor. On an open neighborhood of f this gives
a solution with a and b invertible. Thus the orbit contains an open
neighborhood, and the same holds for f'. The two neighborhoods intersect
in the affine space, proving equivalence.

All Galois conjugates of each specialized differential consequently become
isomorphic to it over the algebraic closure. The restriction of the
presilting sum, extended to the algebraic closure, is the direct sum of
its conjugates and therefore still presilting. The homotopy Hom spaces
commute with extension of scalars by the same cokernel formula, so the
restriction is presilting over k. Each restricted block has vector
[E:k]g. Completing once again puts all the rays in one silting cone.
This finishes the proof over arbitrary fields.

## 4. Source and scope details

The numerical sign comparison adapts the quotient-polytope argument
already attributed in Claim 3, using submodules and the full family of
canonical tails here. We use the following standard inputs, checked with
the local versioned sources.

- Adachi–Iyama–Reiten, [τ-tilting theory](https://arxiv.org/abs/1210.1036v4),
  `references/items/arxiv/1210.1036v4/source/TAUTILTING5.tex`, lines
  684–692, 746–756 and 1753–1937, for the presentation identity, torsion
  correspondence, two-term completion, pair description and two complements.
- Demonet–Iyama–Jasso,
  [τ-tilting finite algebras, bricks and g-vectors](https://arxiv.org/abs/1503.00285v6),
  `references/items/arxiv/1503.00285v6/source/content.tex`, lines 243,
  347–378, 459–490, 876–889, 1320–1359, 1575–1598 and 1776–1789,
  for the arbitrary-field conventions, completion and fan inputs,
  finiteness equivalences and functorial finiteness of every torsion
  class in τ-tilting finite type. The projective basis and module side here are
  those of the [finite-fan argument](../../g-fan-classification/notes/2026-09-06-125954-shorter-rank-four-proof.md).

No assertion of novelty for the polytope or silting machinery is intended.
All tests are proved analytically. No census or executable implementation
is used.

## 5. Finite-dimensional algebras that are not split

The same method gives a finite test from the multiplication table over
**any field**, after passing to a basic algebra. We specify the changes,
since uniseriality in Step 1 can fail in valid examples.

Compute V_i and H_i by the same formula. The module H_i has essential
simple socle S_i with [H_i:S_i]=1: it is a submodule of D(Ae_i) with
i-component dual to the division ring e_i A e_i/e_i J e_i. Every module
with this socle occurring once embeds in H_i, since it embeds in D(Ae_i)
and the dual quotient of Ae_i kills e_i J e_i. Nonzero submodules of
H_i are bricks, and nonzero maps between two of them are injective:
a nonzero kernel would contain S_i and the image could have no S_i.
Under global JHP every brick has simple socle occurring once. Indeed
two independent simple subobjects contradict the brick property of their
sum in Claim 1, and a second occurrence of the socle gives a nonsimple
subobject surjecting onto its own socle, again contradicting Claim 1.

Fix any composition flag F₀=0 ⊂ F₁ ⊂ ⋯ ⊂ F_m=H_i. In place of Step 1
require every length-r submodule of H_i to be isomorphic to F_r for
r=1,…,m. This is necessary by the comparison by monomorphisms in Claim 1.
Here is a finite **rank test** for this requirement, so no enumeration of
submodules is assumed.

Suppose it holds through length r. Every isomorphism between two length-r
submodules extends to an automorphism of H_i: extend into the injective
hull, where the resulting endomorphism is invertible by essentiality
when r>0. The module H_i is invariant under automorphisms of the hull
by the maximality description above. For r=0 use the identity. Thus it
suffices to treat the length-(r+1) submodules containing F_r. These are
the inverse images of the images of nonzero maps

    j:S → H_i/F_r

from simples S. Denote the projection by π. Such a submodule is isomorphic
to F_{r+1} iff the linear map

    Hom(F_{r+1},H_i) ⊕ Hom(F_{r+1},S) → Hom(F_{r+1},H_i/F_r),
                         (a,b) ↦ πa − jb

has nonzero kernel. Indeed j is monic, so a nonzero solution has a≠0,
which is then monic into a submodule of equal length. For each S with
nonzero parameter space check failure of full column rank for all j≠0.
Over an infinite field this means identical vanishing of the corresponding
minors in independent coordinates of j. Over a finite field one can
evaluate on the finite set. This completes Step 1 by induction.

Use the flag terms for G up to isomorphism, so G is again closed under
nonzero submodules up to isomorphism. Use **weighted** composition vectors

    v(X)_i = dim_k Hom(e_i A,X) = dim_k(S_i) [X:S_i]

for the polytope. The prefixes are now v(F_r). The proofs in §§2–3
apply unchanged: these are precisely the vectors paired with projective
coordinates in the numerical sign formula. The argument about the missing
brick uses membership of all submodules, which is invariant under
isomorphism. In particular no uniqueness of the embedded copy of F_r is
needed. The rank tests still use the original projective terms if field
extension splits them, since the open-orbit argument only requires fixed
terms. Replace L in the cofactor bound by the maximum k-dimension of H_i.
This gives a finite criterion also in the nonsplit case, with the field
invariance assertion restricted to split algebras.

## Canonical implications

The one-sided split quiver-and-relations problem has a finite determinantal
classification, including loops. There is also a finite multiplication-table
test in the nonsplit case. In the affirmative case the normal fan in Step 2
gives the entire two-term silting fan.

No manuscript is changed.
