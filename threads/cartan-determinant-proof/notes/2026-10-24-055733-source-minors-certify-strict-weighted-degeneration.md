# Finite source minors certify simultaneous strict weighted degeneration

Date: 2026-10-24T05:57:33+09:00
Agent: /root/graded_realization; recorded by /root
Status: proved/agent; not independently audited or owner-checked.
No universal feasibility assertion is proved.

For a fixed Peirce basis of a split basic algebra and fixed finite minimal
resolutions of its simples, simultaneous strict degeneration has an exact
finite certificate. The certificate consists of weights, generator shifts,
and one nonzero maximal-rank source minor for each differential. Its
conditions are linear inequalities and equalities. It does not require
computing any resolution over the target algebra.

The five-dimensional cyclic example makes the distinction between
multiplicativity and exactness explicit: the compatible weight cone is
z>=x+y, but exactness holds only on its boundary z=x+y. Thus strictly
separating weights, including generic perturbations into this cone's
interior, can destroy finite global dimension. A successful joint choice
must allow exact weight ties.

## 1. Fixed source data

Let A be a split basic finite-dimensional k-algebra, with primitive
idempotents e_1,...,e_n and radical J. Fix a Peirce-compatible basis

    X={e_1,...,e_n} union X_J,

where X_J is a basis of J and every x in X belongs to one e_i A e_j.
Write its multiplication table as

    x_a x_b = sum_c m_(ab)^c x_c.

For each simple S_i, fix a finite minimal augmented projective resolution
over A, with actual differentials and specified decompositions of its terms
into copies of A e_j. Choose the generator e_j in each such summand. The
k-basis of that summand is then the subset of X belonging to A e_j.
The basis of S_i is its top vector. This is all source data.

The criterion applies to any finite chosen family of such finite exact
complexes. Including every simple will give finite global dimension of the
target. The fixed-basis condition is real: changing either the algebra
basis or the projective-generator coordinates changes the system below.
One may start with a Peirce basis adapted to the ordinary radical powers;
then at least the multiplication inequalities have the familiar feasible
radical-degree assignment.

## 2. Multiplication and differential inequalities

Assign a real weight w_a to every x_a, with

    w_(e_i)=0,       w_a>0 for x_a in X_J.          (1)

For every nonzero multiplication coefficient impose

    w_c-w_a-w_b >= 0       if m_(ab)^c != 0.        (2)

For integer weights these are exactly the conditions that

    F^r A=span_k{x_a: w_a>=r}

be a finite descending multiplicative filtration with F^0 A=A and
F^1 A=J. Its associated graded algebra B has degree-zero part k^n.
Each Peirce block has its original dimension, so C(B)=C(A).

For each projective summand in each resolution choose a generator shift s.
The induced weight of its basis vector x_a is w_a+s. Fix the simple's
top vector in degree zero. Let D be the scalar matrix of an augmented
differential, including the augmentation to S_i. Write u_c for the weight
of its c-th source basis vector and v_r for the weight of its r-th target
basis vector. Impose

    v_r-u_c >= 0                 whenever D_(r,c) != 0.        (3)

These are precisely the filtered-map conditions for this matrix. The
usual minimal augmentation has P_0=Ae_i; its rank condition below forces
that generator shift to be zero, so one may normalize it to zero from
the outset. Shifts in higher projective terms need not be separately
constrained to be positive.

All u_c and v_r are linear forms in the algebra weights and generator
shifts. Thus (1)-(3) are a finite homogeneous linear system, apart from
the strict positivity in (1).

## 3. The exact rank-minor condition

Let r_D be the rank over k of the actual source differential D. For
r_D>0 choose row and column sets R_D,C_D of cardinality r_D such that

    det D[R_D,C_D] != 0.

Add the single equation

    sum_(r in R_D) v_r - sum_(c in C_D) u_c = 0.    (4)

If r_D=0 no minor and no extra equation are needed. Make one such choice
for every augmented differential in every selected resolution.

Theorem. Conditions (1)-(4), after positive integer scaling, produce a
Cartan-preserving positively graded algebra B for which the associated
graded complexes are exact. If all simple resolutions are included,

    gldim B <= max_i pd_A S_i.

Because the chosen source resolutions are minimal, the associated graded
resolutions are minimal too. In fact each simple has the same ungraded
projective Betti multiplicities as over A, and its projective dimension
is unchanged.

Conversely, for these fixed bases and projective-generator coordinates,
any integer weight/shift assignment making all those associated graded
complexes exact satisfies (1)-(4) for at least one choice of minors.

### Proof of the rank assertion

For the descending Rees convention, a basis element of weight u becomes
x t^(-u). The matrix of the Rees differential is therefore

    D(t)_(r,c)=D_(r,c) t^(v_r-u_c).                (5)

Its exponents are nonnegative by (3). At t=0 this retains just the
entries with v_r=u_c. For every square submatrix its determinant is

    det D(t)[R,C]
      =det D[R,C] t^(sum_R v-sum_C u).             (6)

Indeed all permutation terms have the same exponent. A zero source minor
stays zero, so rank D(0)<=r_D. A nonzero rank-r_D minor survives at zero
if and only if its exponent in (6) is zero. This is exactly (4). This
argument accounts for cancellations in a minor: its source determinant,
rather than the existence of a nonzero permutation term, must be nonzero.

The Rees matrices still form a complex. In a product of consecutive
differentials every intermediate weight cancels, so each matrix entry
is the corresponding zero source entry multiplied by one common power
of t. Thus the associated graded matrices also form a complex.

Every source augmented complex is exact. If every differential retains
its rank, its special-fiber images and kernels have the same dimensions
as before, hence remain equal. Conversely, exactness of a finite complex
with these fixed term dimensions forces the original ranks, starting
from either endpoint and using

    rank d_(i+1)+rank d_i=dim P_i.

This proves the rank equivalence and exactness criterion. The terms are
the canonical shifted B-projectives. Source minimality puts every
unaugmented differential entry in J; by (1), its surviving initial
entries are in B_+. The graded resolutions are therefore minimal, which
proves the Betti assertion and the equality of simple projective
dimensions.

## 4. Finite union and integral realization

There are finitely many maximal-rank nonzero minors of every finite source
matrix. Consequently the full successful set for these fixed data is
the union, over finitely many tuples of minor choices, of the solutions
to (1)-(4). Each piece is a rational polyhedral cone with the radical
weights required to be strictly positive. Equivalently one can normalize
to w_a>=1 on X_J, obtaining a finite union of closed rational polyhedra.

Every nonempty piece has a rational point. Multiplying its weights and
shifts by a common positive denominator gives integer values and preserves
all inequalities and equalities. Since the original radical weights are
strictly positive, their scaled integer values are at least one.

For fixed data this gives a finite decision procedure: find the nonzero
source minors and test their rational systems. It may be expensive, but
has no unbounded module search. An infeasible system for every tuple
obstructs these fixed source coordinates; it is not an obstruction to
another basis, another projective coordinate choice, or a longer source
complex with contractible summands. Those quantifiers must be kept
separate from the finite certificate.

The finite minors are also a way to avoid guessing a contracting
homotopy. Once the filtered complex is strict exact, filtered k-linear
splittings of its images produce a filtered k-linear contraction.
Conversely such a contraction proves special-fiber exactness. Arbitrary
source vector-space disk splittings therefore solve the linear exactness
problem, but they do not force the term filtrations to be sums of shifts
of this one common algebra filtration. Conditions (2)-(4) express that
additional compatibility.

## 5. Bimodule version

Suppose instead that a finite projective A-bimodule resolution of A is
given, with terms decomposed into summands

    A e_i tensor_k e_j A.

Assign a shift s to each such summand. Give its basis element x_a tensor
x_b weight w_a+w_b+s; give the augmented target A its weight w_c. Use
the same differential inequalities (3) and source-minor equalities (4).
The proof is unchanged. A successful assignment gives a finite projective
B-bimodule resolution of B of the same length.

Tensoring it over B with any left B-module remains exact: viewed as a
right B-resolution of B it is split exact. Each resulting term is a
direct sum of B e_i tensor_k e_j X, hence left B-projective. Thus a
length-d certificate gives gldim B<=d. This is an alternative finite
source certificate, not a claim that every finite A-bimodule resolution
admits compatible weights.

## 6. Complete cone calculation for the five-dimensional cyclic source

Use the all-field example already constructed in

[the selective-repair note](2026-10-24-053139-selective-rees-repair-and-necessary-terminal-torsion.md).

Products are compositions. The quiver is 0 --a--> 1 --b--> 0, with
ab=0 and c=ba nonzero. The basis is e0,e1,a,b,c. All three-arrow
products vanish. The left projectives have bases

    P0=(e0,a,c),       P1=(e1,b).

The supplied source resolutions have pd S0=1 and pd S1=2. In particular

    0 -> P1 --a--> P0 -> S0 -> 0,

where e1 maps to a and b maps to c.

Put w(a)=x, w(b)=y, w(c)=z. The entire algebra compatibility condition,
besides x,y,z>0, is

    z>=x+y.                                          (7)

Give the source P1 generator shift s and the target P0 generator shift
zero. The two nonzero differential entries give

    x>=s,       z>=y+s.                              (8)

The unique nonzero rank-two minor has rows (a,c) and columns (e1,b).
Its rank-preservation equation is

    x+z-y-2s=0.                                      (9)

The two nonnegative slacks in (8) sum to the left side of (9). Hence
they must both vanish. We obtain precisely

    s=x,       z=x+y.                               (10)

Thus retaining even this single original resolution already forces the
boundary of the multiplication cone. Conversely, if (10) holds, B is
the original algebra with its weighted grading. For S1 use

    0 -> P1<x+y> --a--> P0<y> --b--> P1 -> S1 -> 0.

Both its maps have their source ranks, so both simple resolutions are
strict exact. The joint feasible set is exactly x,y>0 and z=x+y.

At the old weights (x,y,z)=(1,1,3), take the largest permitted s=1.
The nonzero part of (5), in the displayed source and target bases, is

    diag(1,t).

Its special-fiber rank falls from two to one. At P0 the missing image
is the class of c in degree three; in the preceding P1 the extra kernel
is the class of b in degree two. Both are copies of S0 in those degrees.
The Rees complex has middle homology k[t]/(t), represented by c/t^3;
its adjacent special-fiber kernel is the corresponding t-torsion term.

The old point lies in the strict interior z>x+y. Every such interior
point has both arrow products zero in B and the surviving radical basis
element c as a square-zero loop. It is therefore singular, as is also
seen from the supplied simple syzygy recursion. At (1,2,3), the equality
z=x+y is restored, the rank is two, and both resolutions are exact.

This gives an actual obstruction to generic perturbation, to requiring
all multiplication inequalities to be strict, and to uniform stretching
as a remedy for this fixed rank loss. Stretching multiplies the positive
gap z-x-y. It does not close it. The example does not obstruct a joint
weight choice: it displays exactly the needed equality.

## 7. Scope of the unchanged-Betti requirement

There is an existing example showing that unchanged source Betti data are
too restrictive for some good target filtrations. Claim 74's fifteen-
dimensional source has global dimension two, while every recorded full
dimension-cap corner for N>=8 has global dimension exactly three; see

[the full-cap theorem](2026-10-24-042301-full-dimension-caps-raise-global-dimension-from-two-to-three.md).

This is used with its existing constructing provenance, without an audit.
For any one of those filtrations, no shifts, projective coordinate changes,
or adapted algebra basis can make all minimal source resolutions strict
exact: such resolutions have length at most two and would force the
target to have global dimension at most two. Thus the obstruction is
intrinsic to those fixed filtrations, rather than an unlucky choice of
minors.

This does not show that the same source lacks another successful
unchanged-Betti filtration. No source with that stronger universal failure
is established here. A criterion allowing added contractible source
projective summands can accommodate the extra target Betti numbers; the [stabilized construction](2026-10-24-055733-stabilized-source-resolutions-and-rees-cancellations.md) supplies that extension.

## 8. What this advances and leaves open

The finite certificate reduces a joint source-resolution construction to
explicit algebra structure constants, projective matrices, and rational
linear conditions. Rank-cancellation requirements are exact equations;
they cannot safely be replaced by generic strict inequalities. The small
cyclic source exhibits both failure and repair on the resulting cone.

There is no argument that the union is nonempty for every finite-global-
dimension algebra, even after changing coordinates. Hence this is a
source-derived sufficient criterion and an exact fixed-data obstruction
test, not a field-wide determinant-one theorem. No new algebra/module computation is used.
