# Recovering a split monomial algebra from a forest of pentagons

Date: 2026-12-31T22:00:31+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

This removes the unbounded permutation search from
[ENO-019](../QUESTIONS.md#eno-019) for a family specified
solely by the input lattice. Use finite right modules.

Let L be a nontrivial finite lattice. For each pair of distinct
atoms i,j require the interval [0,i ∨ j] to be a square or a
pentagon. Draw no edge in the first case. In a pentagon draw
i → j if i is on the longer chain. Suppose the undirected
graph is a forest.

**Theorem.** Artin realization of L is decidable. In fact L
itself specifies a monomial bound quiver on each tree. If a
realization exists, the specified quivers over suitable finite
fields realize L by direct product. This conclusion allows field
changes and different characteristics on distinct trees. The
input imposes no restrictions on loops or residue rings in a
possible Artin realization.

## Reading the candidate

For each tree H write t_H for the join of its atoms and
L_H = [0,t_H]. Require the map x ↦ (x ∧ t_H)_H to identify L
with the product of these intervals. Failure means no realization,
by the [component correspondence](2026-12-23-120723-finite-length-torsion-classes-over-arbitrary-rings.md#intrinsic-factors).

Work with one L_H. Take the directed tree already drawn. For
each directed path of length at least two with vertex set U,
keep the path exactly when some join-irreducible z of L_H satisfies

    z ≤ ⋁ U,        z ≰ ⋁ U′ for every proper U′ ⊊ U.              (1)

Kill the remaining paths. If the prescription keeps a path
while killing a subpath, reject. Denote the resulting monomial
algebra over a field F by C_H(F).

The test is whether the prescribed C_H(F) realizes L_H over
some field F, separately for each tree. This is a finite test by
[Claim 64](2026-12-31-213950-a-finite-certificate-for-realizing-a-torsion-lattice.md#matrix-tests-using-l).
Use its chamber matrices and vanishing tests with **fixed**
structure constants 0,1 on surviving paths, and the prescribed
vertex projectives. The algebra is already split and basic.
All possible numberings may be used. The finite list of integer
polynomial ideals is checked for properness, and any successful
system has a finite-field solution as in that note. Sufficiency
is immediate by direct product. The rest of the argument proves
necessity.

## What the pentagon forces

Suppose an Artin realization exists. By the component formula and
the [field reduction of Claim 64](2026-12-31-213950-a-finite-certificate-for-realizing-a-torsion-lattice.md#reduction-to-separable-residue-fields)
we may work with a basic finite-dimensional algebra A over k
for one tree, with simple residues finite separable fields F_i/k.
Use the induced atom identification with L_H. Let J = rad A,
choose primitive orthogonal idempotents e_i, and put

    R_i = e_i A e_i,        N_i = e_i J e_i.

The atoms are the classes filtered by each simple S_i. The
join on a subset is the Serre class on it. Hence its lower
interval is exactly the torsion lattice on modules supported
on that subset. The join-irreducibles are precisely tors(B)
for bricks B with no repetitions. Indeed the injectivity and
brick filtrations are in [Claim 41](2026-12-23-120251-neighborhoods-of-bricks-and-inclusion-of-wide-and-ie-classes.md#when-finite-sets-of-generators-suffice).
The unique lower cover argument for tors(B) is in
[Claim 66](2026-12-31-215128-a-smooth-newton-polytope-for-a-finite-torsion-lattice.md#strict-separation).
For finite L every join-irreducible arises since every class
is the join over its bricks.

In particular a pentagon gives exactly one nonsimple brick on
the pair, and a square gives none. A nonsplit extension with
distinct simple top and socle is a brick. In the pentagon its
torsion class contains the atom of its top and excludes the
socle atom, since the extension has no map to the socle simple.
There is such an extension by the component argument on the
two-vertex category. Thus the arrow i → j means Ext¹(S_i,S_j)
is nonzero, and the reverse group vanishes. Equivalently the
off-diagonal nonzero spaces e_i(J/J²)e_j give precisely the
directed tree, by taking the first radical layer of e_i A.

Between distinct vertices every nonzero corner requires a
directed path. Moreover the corners along a path are spanned
by products of successive adjacent corners. To see this, lift
bases of all the corners of J/J². Their products with diagonal
residue representatives span each successive radical layer.
The only steps which stay at one vertex are absorbed in R_i.
After omitting them, any walk between different vertices in the
oriented tree must be the unique directed path. In particular
for adjacent i → j, killing the other vertices preserves the
whole corners R_i, R_j and M = e_i A e_j. This gives the
triangular algebra with diagonal R_i,R_j and off-diagonal M.

Further quotient by the ideal generated by N_i. The right
projective at i now has endomorphism ring F_i, hence is a
brick, and its j-part is M/N_i M ≠ 0 by nilpotence. It must be
the unique nonsimple brick, the length-two extension above.
Thus M/N_i M is simple on the right, so M N_j ⊆ N_i M.
Dually, quotient by N_j and take the k-dual of the left
projective at j. This gives the reverse inclusion and left
simplicity. Therefore

    N_i M = M N_j,      M/N_i M is one-dimensional on each side.   (2)

Choose m_ij ∈ M lifting a generator. Then M = R_i m_ij = m_ij R_j
by Nakayama, and N_i^d m_ij = m_ij N_j^d for all d ≥ 0.
On the simple bimodule in (2) the element m_ij identifies the
two residue fields over k.

## Removing the diagonal radicals

Put N = ⊕_i N_i. Equation (2) and the path description show
NA = AN, so I = AN is an ideal and I^d = AN^d. In particular
I is nilpotent. In C = A/I all residue fields can be identified
with one F over k by transporting along the tree. There is no
cycle imposing additional identifications. With these choices
F acts centrally, all adjacent arrows have dimension one and
generate C over the vertex fields. Thus C is a split monomial
quotient of the directed tree over F. Indeed each pair of
endpoints has at most one path. There is no claim that N
itself is central in A.

We show that **I kills every brick of A**. The point here is
that commuting with the arrows may initially give only a
k-linear map at the vertices. We first establish the following
fact about C. Write C₀ for the same monomial algebra over k.
For all finite C-modules Y,Z,

    Hom_C(Y,Z) = 0    ⇒    Hom_{C₀}(Y,Z) = 0.                     (3)

The torsion lattice of C is finite, since restriction to the
modules killed by I is onto on torsion classes by taking
filtration closure for a lift. For a finite Galois closure K/k
of F/k the same monomial algebra C_K over K is still torsion
finite, by scalar extension of a split algebra as in
[Claim 64](2026-12-31-213950-a-finite-certificate-for-realizing-a-torsion-lattice.md#reduction-to-separable-residue-fields).
Fix one embedding of F in K. The scalar extensions Y′,Z′ from
F to K still have zero Hom by linear equations. Apply the
[strict separation in Claim 66](2026-12-31-215128-a-smooth-newton-polytope-for-a-finite-torsion-lattice.md#strict-separation)
to the torsion class generated by Y′. Some integral weight is
strictly positive on every nonzero quotient of Y′ and strictly
negative on every nonzero submodule of Z′. Twisting either
module independently by a Galois automorphism preserves those
inequalities because the monomial relations and vertex labels
are fixed and all subobject and quotient dimensions are preserved.
Hence there are no maps between any such conjugates, by taking
images. But extension to K **from k** of the restrictions to C₀
gives precisely sums of these conjugates, by separability of F/k.
This proves (3).

If a brick X has XI ≠ 0, take d ≥ 1 maximal with Z = XI^d ≠ 0
and put Y = X/XI. Both are C-modules. Any nonzero map Y → Z
would give a nonzero noninvertible endomorphism of X, impossible.
On the other hand choose a vertex i and r_i ∈ N_i^d acting
nontrivially on X. This is possible since XI^d = XN^d. Starting
there and proceeding outwards, choose r_j ∈ N_j^d at every other
vertex so that on every directed edge a → b,

    r_a m_ab = m_ab r_b.

The equality of the two sets following (2) allows propagation
in either direction. The tree makes the choices consistent.
Right multiplication by r_i on each vertex induces a k-linear
map Y e_i → Z e_i, since XI^{d+1} = 0. These maps commute with
all chosen arrows by construction and give a nonzero C₀-map,
contrary to (3). This proves the assertion.

The brick graph, including all Hom vanishings, is therefore
unchanged on passage from A to C. By Claim 41 this preserves
the entire torsion lattice, with its atoms.

## Recovering the relations

Condition (1) is exactly the existence of a brick with support
U. In C the full subcategory supported on the vertices of a
directed path is the corresponding oriented line with inherited
zero relations. A surviving path supports a brick with
one-dimensional spaces and all path arrows identities.
Conversely, if the full path acts by zero, a representation
with all these spaces nonzero is decomposable. Number its
vertices 0 through r. Take d < r largest for which the map
from vertex 0 through vertex d is nonzero, allowing d = 0.
Choose a vector at 0 with nonzero image at d. Its successive
images span a subrepresentation supported on 0 through d.
It splits off. Take a functional at d taking value one on
the image and pull it back to each earlier space, using zero
maps for the retraction at later vertices. These give the
retraction, and the space at r remains nonzero in the complement.
A brick cannot decompose. This proves (1) recovers exactly the
surviving paths. The candidate C_H(F) is therefore forced,
completing the test.
