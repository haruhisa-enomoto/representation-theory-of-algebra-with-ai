# Single-column descent and protected negative generators

Date: 2026-10-14T00:48:08+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.

## Purpose and conventions

The [projective negative-column theorem](2026-10-13-233013-projective-negative-columns-force-a-semisimple-corner.md)
only needs a condition on ONE column of negative cohomology. We make this
stronger scope explicit. A separate minimal-cell argument then excludes
a genuinely nonprojective replacement and a crossed-column replacement.
No finite regular side or GSC counterexample results.

All modules are right unless another side is stated; paths multiply in
traversal order and dg differentials raise degree. For a crossed algebra
E=(M→S) in degrees -1,0, put B=H^0(E), K=H^(-1)(E), and P_i=e_iE.
The degree-zero algebra is split basic and the differential image radical.
D denotes k-linear duality.

## 1. One projective self-column already forces a semisimple corner

Let e be a primitive degree-zero idempotent. Suppose ONLY that

    K e ≅ B e ⊗_k V                                  (1)

as B--eBe bimodules, where V is a nonzero finite right eBe-module.
There is no factorization or projectivity assumption on the other columns
of K. If D(Ee) is perfect on the right, then

    dim_k V=1,       eBe=k.                            (2)

Here the right corner action in (1) is part of the hypothesis. An
isomorphism of left B-modules alone does not suffice.

To prove this, set F=D(Ee), X=F⊗_E^L B, and Z=Xe. The actual bimodule
triangle K[1]→E→B→K[2], used in the preceding note, gives after tensoring
and restricting to e

    (Z⊗_k V)[1] → Fe → Z → (Z⊗_k V)[2].               (3)

Indeed X⊗_B^L Ke is Z⊗V by (1), regardless of the other columns.
If F is perfect, X is perfect over the finite-dimensional algebra B,
so Z has bounded finite-dimensional cohomology.

Write n=dim V>0 and a=dim eBe. Fe has cohomology of dimensions a,an in
degrees zero and one. The extremal-degree argument in the preceding note
applies unchanged to (3): a lowest degree g<1 would leave a nonzero
class in degree g-1 of Z^n[1], and a highest degree t>1 would leave a
nonzero class in degree t of Z. Thus Z is concentrated in degree one.
The cohomology sequence gives a=an² and hence n=1. More importantly it
gives the actual right eBe-module isomorphism

    H^1(Z)⊗_k V ≅ D(eBe).

The radical of the split local corner kills the one-dimensional V, so
D(eBe) is semisimple and eBe=k. This proves (2).

This strictly strengthens the global hypothesis K≅Be⊗N: in that case
V=Ne. In particular, changing the OTHER columns to injectives or other
nonprojectives cannot repair a retained column satisfying (1) over a
nonsemisimple corner.

## 2. A protected negative vertex pins its projective cell degrees

The next statement applies to any number of primitive vertices. Suppose
there is an element

    z∈e_i K e_i,
    (rad S)z=0,
    z∉(rad S)M + M(rad S).                             (4)

Let F be a perfect right E-module with H^j(F)=0 for j<r, for an integer r.
In every finite minimal projective cell model of F, a sum of shifted e_jE,
generators of type e_iE have degree at least r+1.

Finite minimal models, including perfect summands, are justified by the
nilpotent-idempotent lifting argument in the preceding deep-socle note.
Choose an e_i-generator p of least such degree g. Then pz is a cycle:
all external coefficients are radical in degree zero or negative, and
these kill z on the left by (4) and M²=0.

There is no incoming external differential from another e_i-cell of
lower degree, by the choice of g. An incoming term from a DIFFERENT
primitive vertex can contribute to the negative coefficient at p in only
two ways: a degree-zero off-diagonal coefficient times an element of M,
or an element of M times a degree-zero off-diagonal coefficient. These
lie respectively in (rad S)M and M(rad S). Internal differentials cannot
produce a degree-minus-one coefficient from degree minus two, since
E^(-2)=0. A linear functional vanishing on those two subspaces and
nonzero on z therefore detects pz as a nonboundary. Its degree is g-1,
so g-1≥r, as claimed.

This is an individual-vertex constraint, not the old hypothesis that the
entire negative left socle be sincere. Both the left annihilation and the
exclusion from the bimodule radical in (4) are necessary to this proof.

## 3. A nonprojective injective-plus-simple replacement

Take

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1),
    B=S/(a_1b),       c=a_0b.

Then dim S=7, gl.dim S=2, dim B=6, and the right projective dimension
vectors of B are (2,2) at 0 and (1,1) at 1.

Let J=D(e_0B) be a LEFT injective B-module. It has basis U,W at vertex 0
and V,T at vertex 1, with nonzero left arrow actions

    bU=V,       a_0V=W,       a_1T=W.                  (5)

Let L=J⊕L_0, writing Z for the additional simple basis vector at 0.
Thus L has dimension vector (3,2) and its left socle is kW⊕kZ at 0.
It is not left-projective. For a semisimple right B-module N with
multiplicities (n_0,n_1), assume n_0>0 and set

    K=L⊗_k N.

Consider any crossed extension h:M→S with kernel this actual bimodule
and image k a_1b. Every such extension has, after a legitimate change of
lift, the form

    M=K⊕kx,       h(x)=a_1b,
    bx=0,
    xa_i∈(kW⊕kZ)⊗N e_1.                              (6)

For completeness, the Peiffer identity forces a_1(bx)=0, since K has
zero right radical action. Thus bx lies in kV⊗Ne_0 and can be removed
by subtracting an element of kU⊗Ne_0 from x. The mixed-action relation
then forces b(xa_i)=0, giving (6). All the remaining arrow actions on x
are determined or zero. Conversely arbitrary choices in (6) commute with
the left action and satisfy Peiffer, so these are actual crossed data.

We prove that DE is NEVER right-perfect in this family.

### All 0-cells are in degree one

Choose any nonzero n∈Ne_0. The cycle z=Z⊗n lies at (0,0), is killed
by the left radical, and is outside (rad S)M+M(rad S). Left radical
images in that corner come from W⊗N, not Z⊗N. Right radical images of
K are zero, and the only primitive right radical images in (6) lie in
corner (0,1), not (0,0). Thus (4) applies.

Take an index j with n_j>0 and put I_j=D(Ee_j). If I_j were perfect,
its minimal model would have top generator degree at most one, since
its cohomology is supported in [0,1]. Section 2 puts all its 0-cells in
degree exactly one.

The degree-one cohomology is D(Ke_j)=D(L)^(n_j), whose top is L_0^(2n_j).
Minimality therefore puts q=2n_j cells of type P_0 in degree one and no
P_1-cell in that degree.

If a P_1-cell had negative least generator degree g, all its outgoing
coefficients would be negative: a degree-zero coefficient could only go
to degree g+1, but the 0-cells are in degree one and the diagonal
radical e_1(rad S)e_1 is zero. Multiplying such a lowest P_1-cell by a
nonzero element of e_1K produces a cycle in degree g-1. It cannot be a
boundary, since there are no lower cells of either type. This contradicts
the cohomology window. Thus all P_1-cells are in degree zero.

The entire hypothetical model is consequently

    P_1^p → P_0^q,

with generator degrees 0,1, and a matrix of a_0,a_1 as external
differential. The internal differential h remains present.

### Incompatible ranks

Its degree-minus-one cohomology is the kernel of

    (e_1K)^p → (e_0K)^q.

Choose a right vertex where N is nonzero. In each copy of L, the source
has dimension two, spanned by V,T, and every a_i-image lies in the
one-dimensional W-line. Injectivity therefore requires

    2p≤q.                                              (7)

On the other hand, degree-one cohomology is the cokernel of the map on
H^0. At right vertex 1 the target has dimension 2q and the source has
dimension p. Its cokernel has dimension at least 2q-p. The prescribed
I_j has degree-one dimension 2n_j=q at that vertex, so

    p≥q.                                               (8)

Equations (7)--(8) contradict q=2n_j>0. Thus I_j and DE are nonperfect
for EVERY multiplicity and coupling in (6).

When n_1>0, the negative right socle is sincere, whereas the negative
left socle is supported only at 0. The opposite sincere-socle theorem
would identify DB and K on the left, impossible by their socles. Hence
the ordinary contexts have BOTH regular dimensions infinite. Their
ordinary dimensions are

    3 dim S + dim M = 22+5(n_0+n_1).

In particular the 37-dimensional choice (n_0,n_1)=(2,1), with the two
primitive right actions spanning W⊗Ne_1 and Z⊗Ne_1, is excluded. This
is not the earlier projective-column 37-dimensional family.

## 4. Changing a projective column's vertex also fails in a small model

A separate construction takes K with zero right radical action and left
columns

    K e_0 = B e_1,       K e_1 = D(e_0B)=J.              (9)

The first column is projective at the OTHER vertex, so Section 1 does
not exclude it. Its basis consists of T_0 at row 1 and A_0,A_1 at row 0,
with a_i T_0=A_i. The second column has the basis and actions (5).
Adjoin x at (0,0) with h(x)=a_1b, bx=0, and xa_i=λ_i W, where W is in
column 1. These are crossed data for every λ, with dim K=7, dim M=8,
and ordinary context dimension 29. The dg Euler matrix is diag(0,-1).

Again the left negative socle is supported only at 0 and the right socle
is sincere, so the left dg dual is nonperfect. We also exclude the right
dual, without assuming that the model is formal.

Suppose a minimal model of I_1=D(Ee_1) has least generator degree g<0.
A lowest 0-cell would give a surviving negative socle class immediately,
so all lowest cells are P_1-cells. Write p>0 for their number, and q for
the P_0-cells in degree g+1. Injectivity on the negative cohomology in
column 1 of (9) requires 2p≤q, because its two-dimensional V,T space
maps only into the W-line of each target cell.

Now use column 0. Every one of those q cells has two negative left-socle
classes A_0,A_1, in total dimension 2q and total degree g. Incoming
terms from the lowest P_1-cells have rank at most p, since their column-0
negative space is one-dimensional. No other lower cells can enter these
classes: a negative coefficient would need a cell in degree g-1, and a
same-vertex coefficient would need a lower P_0-cell. All these socle
classes are cycles. Thus at least 2q-p>0 classes survive in degree g<0,
a contradiction.

Therefore every generator has degree at least zero. A 0-cell in degree
zero is still impossible by the lowest-socle argument. The degree-one
cohomology D(J)=e_0B has top L_0, so the only possible model has one
P_0-cell in degree one and p P_1-cells in degree zero. Its Euler vector,
using diag(0,-1), agrees with I_1 only if p=1. But its negative map in
column 1 would need 2p≤1. This is impossible. Hence both dg duals are
nonperfect and both regular dimensions of the ordinary context are infinite.

At λ=0, the primitive kx→k a_1b is an actual acyclic dg ideal. Removing
it gives the zero-differential algebra B⊕K[1]. The graded-dual/ordinary
square-zero comparison in the [dg-descent theorem](2026-10-13-143423-two-term-dg-descent-and-the-failure-of-self-dual-bridge-repairs.md)
therefore also excludes the ordinary 13-dimensional algebra B⋉K. No nontermination
prefix is used to justify this all-degree conclusion.

## 5. Computation provenance and the next boundary

The computations were exploratory and used the exact QPA engine, runtime
qpa-rust 0.2.1. Scripts and outputs remain under

    .research-scratch/gorenstein-symmetry-counterexample/
      2026-10-13-active-bar-tail/

The generic injective-plus-simple 37-dimensional input returned
[None,None,1,2] at bound 4. Its bound-8 run timed out before emitting a
completed invariant row. A four-input GF(2), bound-6 probe of the
intermediate family with Ke_0=Be_0 and Ke_1=J also returned
[None,None,1,2]; that family is excluded by Section 1. The ordinary
13-dimensional crossed-column probe timed out before completing its
bound-8 row. No interrupted batch is called exhausted, and None is not
an infinity result. Sections 1--4 are written arguments independent of
these probes. No data/ files were produced.

The tests now require more than changing a projective column to an
injective-plus-simple one, or changing its vertex. A nonprojective
coefficient must also escape the individual-vertex bound (4) and the
competing column ranks. These are exclusions, not a construction of a
finite dual or a completed GSC campaign. Further small right-semisimple
variations have diminishing value without an actual finite-side model.
The separate full-host eventual-counit route remains available, with its
actual denominator mortality and localized-adjoint tests still unproved.

## Canonical implications

Strengthen claim96 to the single-column hypothesis (1). Retain (4) as an
independently useful minimal-cell constraint. Record the two nonprojective
replacement families as excluded and preserve the timeouts' finite scope.
The owner-directed counterexample goal remains active and unresolved.
