# Simultaneous radical contractions serialize, and triangular stabilization does not create a first old contraction

Date: 2026-10-24T09:31:58+09:00
Agent: /root/field_reductions (construction); /root (integration)
Constructing agent: /root/field_reductions
Status: proved/agent over every field; not independently audited or
owner-checked.

This note identifies two precise limits of the proposed extension of
Claim 108. Simultaneous radical quotients do give a smaller subalgebra,
and an acyclic dependency of actual source resolutions gives finite
global dimension and determinant preservation. However, every such
block contraction is a succession of the already available single-row
contractions. It cannot solve their missing availability problem.

Likewise, one-sided triangular stabilization cannot create the first
contraction that changes the old algebra. Either restriction preserves
the old resolutions, or it sends projectives to old projectives and zero
and produces an admissible quotient in the old algebra directly.

These are source-side obstructions to the stated mechanisms. They do
not rule out cyclic contraction systems, two-sided replacements or
general tilting. No universal existence statement is made.

We use split basic finite-dimensional k-algebras, right modules,
P_i=e_iA, S_i=top P_i, and Cartan matrices with projectives indexing rows:
C_A(i,j)=dim e_iAe_j. All statements hold over every field.

## 1. Simultaneous right-radical submodules always define a subalgebra

For every vertex i choose a right A-submodule

    M_i subset rad P_i,

and put

    Q_i=rad P_i/M_i,
    B=direct_sum_i (k e_i direct_sum M_i).         (1)

Let I be the set of vertices with Q_i!=0. For i outside I, M_i=rad P_i
and the entire row e_iA is retained.

The space B is a unital subalgebra. Indeed M=direct_sum_i M_i is a
right A-ideal and is stable under left multiplication by every e_i.
Thus products within E+M, where E=direct_sum_i k e_i, stay in E+M.
Moreover

    rad B=M=B intersect rad A,
    B/rad B=k^n.                                 (2)

The ideal M is nilpotent, and the displayed quotient is semisimple,
which proves (2). The A-simples restrict to all the B-simples with the
same labels. For every i there is an actual short exact sequence of
right B-modules

    0 -> e_iB -> (P_i)_B -> (Q_i)_B -> 0.         (3)

Also A/B ~= direct_sum_i (Q_i)_B as a right B-module. These assertions
are about restriction to B; no A-module structure on A/B is assumed.

The dimension change is always strict when I is nonempty:

    dim B=dim A-sum_(i in I) dim Q_i < dim A.     (4)

Thus closure and dimension descent cause no block-existence problem.
The additional issues are homological restriction and orientation.

## 2. Acyclic source dependencies give an exact finite theorem

Assume gldim A=d<infinity. Choose a finite projective A-resolution R_i
of every nonzero Q_i, of length r_i. Define a directed graph on I by
putting an edge i->j whenever P_j occurs in any term of R_i.

Theorem. If this graph is acyclic, then B in (1) has finite global
dimension and det C(B)=det C(A). More precisely define numbers t_j=0
for j outside I and, recursively in sink order, put

    t_i=max{l+t_j : P_j occurs in degree l of R_i}.

Then

    pd_B (P_i)_B <= t_i,
    pd_B A <= t=max_i t_i,
    gldim B <= d+t.                               (5)

With minimal source resolutions, one may take t<=|I|d, and hence
gldim B<=(|I|+1)d.

Proof of the homological assertion. For j outside I, (P_j)_B=e_jB
is projective. Suppose the assertion has been proved at the changed
vertices on which R_i depends. Restrict R_i to B. It is still exact,
and its term in degree l has projective dimension at most the maximum
of the t_j for its projective summands. A bounded resolution with such
terms gives

    pd_B (Q_i)_B <= max_(l,j)(l+t_j)=t_i.

Applying (3) now gives pd_B(P_i)_B<=t_i. Acyclicity makes this induction
finite. Restricting finite A-projective resolutions of all simples
then gives the global-dimension bound in (5). With minimal resolutions,
r_i<=d, and a dependency path passes through at most |I| changed
vertices, proving the stated uniform bound.

Proof of the determinant assertion. Let eta_i be the projective Euler
row of the supplied source resolution R_i, so

    dimvec Q_i=eta_i C_A.

Form the n-by-n matrix Z whose row i is eta_i for i in I and is zero
otherwise. Removing the indicated dimensions from each row gives

    C_B=(I-Z)C_A.                                 (6)

Every nonzero Z_ij requires occurrence of P_j in R_i; alternating
cancellation can remove such an entry but cannot create a new one.
The graph on I is acyclic, and vertices outside I have zero rows.
Thus the whole support graph of Z is acyclic. After ordering the
vertices, Z is strictly triangular, and in particular nilpotent.
Therefore det(I-Z)=1, proving determinant preservation in (6).

No nonnegativity of the Euler rows is being asserted. It is the
acyclic source-resolution support, rather than a numerical sign
assumption, that supplies the orientation.

## 3. The acyclic block construction always serializes

Theorem. Under the hypotheses of Section 2, B is obtained by applying
Claim 108 one vertex at a time. In particular this acyclic block
mechanism has no greater availability than the single-row theorem.

Proof. List I as i_1,...,i_s so that every changed vertex occurring in
R_(i_t) belongs to {i_1,...,i_(t-1)}. This is the sink-first order of
the dependency graph. Let B_t be the subalgebra obtained by replacing
exactly the first t rows by k e_i+M_i. Thus B_0=A and B_s=B.

We prove inductively both that B_t has finite global dimension and
that, for every processed vertex j, the original module P_j restricted
to B_t has a finite projective resolution whose labels are among the
processed vertices and those outside I. At t=0 there is nothing to
prove, and the rows outside I remain projective at every stage.

For the next vertex i=i_t, its row has not yet been altered. Hence

    e_iB_(t-1)=P_i,
    rad(e_iB_(t-1))=rad P_i,

and the quotient by M_i is still the restriction of Q_i. The terms
of its original resolution R_i have labels outside I or among the
previously processed vertices. The induction hypothesis resolves
their restrictions using the same two sets of labels. None is i.

One can now replace the restricted terms by these finite resolutions,
or equivalently use their vanishing Ext groups against S_i and the
long exact sequences of the restricted resolution. This gives

    Ext_(B_(t-1))^j(Q_i,S_i)=0 for every j>=0.     (7)

The source B_(t-1) has finite global dimension by induction, so its
minimal projective resolution of Q_i is finite and avoids label i.
Claim 108 therefore applies and produces precisely B_t, with finite
global dimension and the same determinant.

For the resolution-support induction, the old resolutions of the
already processed P_j remain valid after restriction to B_t: every
projective label used in them is different from i, and those rows
have not changed in this step. The new restricted P_i fits in (3)
with kernel e_iB_t projective and quotient Q_i resolved by the earlier
labels and those outside I. The horseshoe construction supplies a
finite resolution of P_i using these labels and i. This proves the
induction and hence the serialization.

Already at the original source, acyclicity excludes a self-edge at
every i in I, so every individual Q_i avoids P_i in its A-resolution.
The theorem above says more: the complete simultaneous result itself
can be achieved by legal successive contractions, not merely that
some first contraction exists.

Consequently, replacing a missing single quotient by an acyclic family
of source-resolution dependencies cannot bypass that missing choice.
An availability improvement must genuinely use cyclic dependencies,
different source objects or a replacement beyond this serialization.

## 4. Why finite restriction alone does not settle cyclic blocks

Cyclic dependence is not prohibited by finite global dimension of the
resulting subalgebra. For any A, take M_i=0 for every i. Then B=E=k^n
is semisimple and restriction of every A-module to B is projective.
Thus the homological restriction problem has a universal simultaneous
solution; that solution does not establish the determinant orientation.

For this choice Q_i=rad P_i and

    Z=(C_A-I)C_A^(-1)=I-C_A^(-1),
    C_B=(I-Z)C_A=I.                               (8)

The sign of det(I-Z) is exactly the original Cartan sign. Proving that
this universal block operation always has positive determinant factor
would therefore be equivalent to CDC, not a consequence already
supplied by finite restriction dimensions.

There is a small actual boundary example. For

    D=k(0 --a--> 1 --b--> 0)/(ba)

the supplied source resolutions give gldim D=2,
rad P_0~=P_1 and rad P_1~=S_0. The latter has projective resolution
0->P_1->P_0->S_0->0. Taking both M_i=0 gives E=k^2, while the source
dependency graph has 0->1 and 1->0, as well as 1->1 in positive
resolution degree. Its Euler matrix is

    Z=[[0,1],[1,-1]],

and det(I-Z)=1. Thus cycles need neither destroy finite global
dimension nor obstruct the sign in a concrete example. They require
a different, actual cancellation mechanism; the acyclic bound in
Sections 2--3 cannot simply be asserted for them.

## 5. One-sided triangular stabilization cannot create the first old contraction

We next make precise a limitation of determinant-preserving source
enlargement. Let Gamma be a split basic triangular algebra with A as
one diagonal block and another finite-dimensional block D. Assume
Gamma has finite global dimension, as is required for a source
replacement. With idempotents e for A and f for D, consider either

    Gamma=[[A,0],[X,D]]                            (9)

or

    Gamma=[[A,X],[0,D]].                           (10)

In each case the Cartan matrix is block triangular, so
det C(Gamma)=det C(A) det C(D). Taking D=k, or any known determinant-one
source, preserves the old Cartan sign. The following assertions do
not assume a missing contraction in A exists.

For (9), every old projective e_iGamma equals e_iA, supported entirely
on the old block. Its radical submodules and quotients are exactly
the old ones. Minimal projective resolutions of these modules use
only old projectives and are identical over Gamma and A: their tops
are supported on old vertices, and taking covers and kernels repeats
this observation at every stage. Therefore

    Ext_Gamma^j(Q,S_i)=Ext_A^j(Q,S_i)

for an old radical quotient Q and its old label i. An admissible
contraction at an old row exists in (9) exactly when it already exists
in A.

For (10), restriction by (-)e is exact, takes an old projective to
the corresponding A-projective, and takes every new projective to
zero. The radical identity for triangular algebras gives

    (rad e_iGamma)e=rad e_iA.

Suppose Q=rad(e_iGamma)/M is an admissible quotient at an old vertex i,
so it has a finite projective Gamma-resolution avoiding e_iGamma.
Restriction gives an exact finite A-projective resolution

    Qe=rad(e_iA)/(Me)

whose terms avoid P_i. If Qe!=0, this is already an admissible
Claim 108 quotient in A. If Qe=0, then Me=rad e_iA and that contraction
does not change the old corner eGamma e=A at all.

These statements continue to apply during a succession of row
contractions. The row construction preserves the relevant zero
off-diagonal block and hence the triangular shape. Before the first
step that changes the old corner, that corner remains exactly A.
In case (9) such a step is an old admissible quotient of A; in case
(10) its nonzero old restriction is one. A contraction at a vertex
of D cannot directly change eGamma e.

Thus, if A has no admissible single-row quotient, no succession of
Claim 108 contractions after either one-sided triangular stabilization
can change its old A-corner. The contractions may remove newly added
rows or off-diagonal data, but this does not supply the missing first
reduction of A. The same conclusion applies to an acyclic block
contraction by Section 3.

This is not an obstruction to general tilting or a two-sided
replacement: those operations need not have a restriction functor
with the projective behavior just proved. It does locate the precise
failure of the simplest sign-preserving stabilization proposal.

## 6. Remaining availability target and provenance

The concrete block theorem is complete, but its entire output
serializes into Claim 108. The triangular stabilization obstruction
shows that merely adding a source or sink block and contracting does
not create the first old quotient either. A strict dimension decrease
inside an enlarged algebra is not by itself strict progress on the
original availability problem.

What remains outside these obstructions is a source-controlled
cancellation for cyclic resolution dependencies, or a genuine
two-sided/tilting replacement that produces a new admissible quotient
and a complexity measure that decreases after returning to the old
problem. No such universal construction is established here.

Claim 106's exchange-closure theorem was consulted as directed. It
shows that simple-projective APR-type exchanges preserve positive-word
membership under its stated hypotheses; it does not give universal
availability of the radical quotients studied here. This note makes
no new claim about arbitrary tilting exchange.

The simultaneous theorem, its serialization and the triangular
stabilization obstruction are new constructions by
/root/field_reductions. They use the supplied one-row theorem without
independent rechecking:

- [2026-10-24-091819-radical-quotient-subalgebras-preserve-cartan-determinants.md](2026-10-24-091819-radical-quotient-subalgebras-preserve-cartan-determinants.md),
  especially Section 3 and its actual minimal-resolution criterion.
- [2026-10-24-091819-projective-exchanges-preserve-positive-cartan-words.md](2026-10-24-091819-projective-exchanges-preserve-positive-cartan-words.md),
  for the stated boundary of the existing exchange construction.

No software computation or independent proof audit underlies this note.

## Canonical implications

These results constrain attempts to make Claim 108 universally available.
Acyclic simultaneous contraction gives no additional source availability;
one-sided triangular stabilization cannot create the first old contraction.
The [flat-family obstruction](2026-10-24-093158-radical-quotient-contractions-fail-in-a-flat-quadratic-family.md) shows that this
absence occurs for actual finite-global-dimension sources. The remaining
routes must supply cyclic cancellation or a replacement outside the
specified triangular and serializable constructions.
