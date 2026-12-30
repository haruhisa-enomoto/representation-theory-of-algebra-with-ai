# Stability certificates for maximal semibricks

Date: 2026-09-29T05:24:03+09:00
Agent: /root
Status: proved/agent, using the identified literature inputs; not independently audited or owner-checked

Let A be a nonzero finite-dimensional algebra over an algebraically
closed field k, of arbitrary characteristic. Use finite left modules,
and let n be the number of simple-module isomorphism classes. Dimension
vectors are composition multiplicities in the ordinary simple basis.
A weight theta makes B stable when theta(dimvec B)=0 and theta(dimvec N)<0
for every nonzero proper submodule N of B.

## Criterion and finite certificates

Let S={B_1,...,B_r} be a finite maximal semibrick. Put

    W=Filt(S),  T=T_A(S),  F=F_A(S),
    L={}^perp S,  R=S^perp,

where perpendiculars use Hom. Let C(S) be the set of real weights
making every member of S stable. The following are equivalent:

1. C(S) is nonempty.
2. Some integral weight makes every member of S stable.
3. T is functorially finite.
4. F is functorially finite.

When these conditions hold, W is functorially finite and has a finite
intrinsic projective generator. More precisely, for every theta in C(S),

    W_theta=W,
    T_theta=L,       bar T_theta=T,
    F_theta=R,       bar F_theta=F.                         (1)

Here T_theta consists of modules all of whose nonzero quotients have
positive weight, and bar T_theta allows nonnegative weight. Dually,
F_theta uses strictly negative weights on nonzero submodules and
bar F_theta allows nonpositive weights.

The whole set C(S) is the relative interior of one two-term presilting
cone. Its primitive ray vectors extend to an integral basis of the
weight lattice. The dimension vectors of the B_i are linearly
independent; consequently r<=n and this cone has dimension n-r.

There is an effective bound for the integral weight in (2). If
b=max_i dim_k B_i, then one can choose

    max_j |theta_j| <= n! b^(n-1).                        (2)

Alternatively, failure has a small certificate. Write
rho=rank_Q{dimvec B_i}. Conditions (1)--(4) fail if and only if there
are proper nonzero brick submodules C_j of members of S, positive
integers m_j, and integers a_i such that

    sum_(j=1)^s m_j dimvec C_j
        = sum_(i=1)^r a_i dimvec B_i,
    1 <= s <= n-rho+1.                                    (3)

The coefficients a_i are allowed to be negative. Equation (3) is an
equality of dimension vectors, not an isomorphism of modules. Every
C_j in this certificate belongs to R; by maximality it also belongs
to F. This observation does not turn the numerical equality into a
common object of two perpendicular classes.

Under the finite-size uniqueness hypothesis U(A), the all-wide
approximation condition P(A) is therefore equivalent to the absence
of certificates (3) for every finite maximal semibrick. This is an
equivalent criterion for the unresolved generator step, not a proof
of P(A) or of brick-finiteness.

## Maximality identifies the numerical torsion interval

The maximal-semibrick interval theorem in Claim 59 gives

    L subset T,   R subset F,
    T intersect F=W,

and torsion pairs (L,F) and (T,R).

Fix theta in C(S). The stable objects of W_theta form a semibrick.
Any stable object not isomorphic to a member of S would be
Hom-orthogonal to all of S, contradicting maximality. Every object
of W_theta has finite intrinsic length: a strict chain of its
subobjects is a strict chain of finite A-submodules. Its simple
objects are the stable modules. Hence W_theta=Filt(S)=W.

Since S is semistable and bar T_theta is a torsion class,
T subset bar T_theta. The torsion pair (T_theta,bar F_theta)
also gives T_theta subset L, because S is contained in bar F_theta.
Thus

    T_theta subset L subset T subset bar T_theta.          (4)

For X in L, take its torsionfree quotient Y for
(T_theta,bar F_theta). Quotient closure and (4) give
Y in L intersect bar T_theta intersect bar F_theta=L intersect W.
This intersection is zero: a nonzero S-filtered object has a simple
intrinsic quotient in S, whereas every object of L has zero Hom
to S. Therefore Y=0 and L=T_theta. Taking right perpendiculars
gives F=bar F_theta.

Next let X belong to bar T_theta and take its torsionfree quotient
Z for (T,R). Since R subset F=bar F_theta and bar T_theta is
quotient-closed, Z belongs to R intersect W. This intersection
is zero, because every nonzero S-filtered object has a simple
intrinsic subobject in S. Thus X belongs to T, proving
T=bar T_theta. Taking right perpendiculars gives R=F_theta.
This proves (1) for every real theta in C(S).

## From stability to finiteness and one presilting cone

For each B_i there are only finitely many possible dimension vectors
of proper nonzero submodules. Consequently C(S) is the solution set
of finitely many homogeneous integral equalities and strict
inequalities. If nonempty, it contains a rational point: its equality
subspace is rational, and the strict inequalities define an open
subset of that subspace. Scaling gives an integral theta.

By (1), bar T_theta=T_A(S) is compact in the torsion lattice. Indeed,
if a directed union of torsion classes contains S, some member
contains all the finitely many B_i and hence T_A(S).
Asai's integral numerical compactness theorem now makes theta rigid:
it lies in the relative interior C^o(U) of a two-term presilting cone.
Both numerical torsion pairs are then functorially finite. Equation
(1) proves (3) and (4) of the criterion, and tau-tilting reduction
identifies W with modules over a finite-dimensional algebra.

Conversely, if T_A(S) is functorially finite, S is left finite.
Yurikusa's theorem realizes Filt(S) as W_eta for an integral weight
eta, so its simple objects S are eta-stable. The right finite case
follows by duality and negating the weight. This proves the four
equivalences. The left/right equivalence for maximal semibricks
also follows from Asai's maximal completion theorem cited below;
it is not being claimed as a previously unknown equivalence.

All weights in C(S) have the same two numerical torsion classes
by (1). Conversely, a weight with those classes has W as its entire
semistable category, and therefore makes exactly S stable. Thus
C(S) is a single TF-equivalence class. Since it contains the rigid
integral theta, Asai's presilting-cone theorem gives

    C(S)=C^o(U).                                          (5)

The basic presilting object U extends to a two-term silting object,
whose indecomposable classes form an integral basis of K_0(proj A).
In particular C(U) is simplicial and its primitive rays extend to
such a basis. Tau-tilting reduction says that W has n-|U| simple
objects. Since its simples are S, |U|=n-r.

On the other hand, the strict-inequality description makes C(S)
open in the subspace annihilating every dimvec B_i. Its dimension
is n-rho. Comparing with dim C^o(U)=|U|=n-r proves rho=r.
This establishes the cone and independence assertions.

## Bounding the integral weight

Let E be the set of dimension vectors of proper nonzero submodules
of members of S, and let D have columns dimvec B_i. If C(S) is
nonempty, its closure is

    {theta : D^t theta=0, theta(e)<=0 for every e in E}.    (6)

For the nontrivial inclusion, add epsilon times one point of C(S)
to an arbitrary point of (6), and then let epsilon decrease to zero.
Every entry of D and every coordinate of e in E is bounded by b.

If the cone is zero-dimensional, it is {0} and theta=0 suffices.
Otherwise each extreme ray of this pointed rational cone is the
one-dimensional kernel of n-1 independent active constraints
chosen from (6). An integral vector on this kernel is supplied by
the signed maximal minors of their (n-1)-by-n matrix. Each minor
has absolute value at most (n-1)! b^(n-1), by the determinant
expansion. Dividing by the gcd bounds the primitive ray vector
by the same quantity.

By (5) the cone has q=n-r rays and the sum of their primitive
generators lies in its relative interior. This sum is an integral
stability weight and has every coordinate bounded by
q (n-1)! b^(n-1), which implies (2).

Thus one can test the criterion using a bounded finite set of
integral weights, once the relevant submodule dimension vectors
have been determined. This statement is a finite mathematical
test; no module-enumeration algorithm or computation is asserted.

## Certificates using proper brick submodules

The strict inequalities need only be imposed on proper brick
submodules. To see this, let N be a nonzero submodule of B_i.
If N is not a brick, choose a nonzero noninvertible endomorphism
f of N. Both ker f and im f are nonzero shorter submodules of N,
and their dimension vectors add to dimvec N. Induction expresses
dimvec N as a sum of dimension vectors of brick submodules of N.
If N was proper in B_i, all those submodules are proper as well.

Let E_br be the finite set of the resulting possible brick
dimension vectors, and project it to

    V=R^n / span_R{dimvec B_i}.

A common stability weight exists exactly when a linear functional
on V is strictly negative on every projected member of E_br.
Finite-dimensional strict separation says that such a functional
fails to exist exactly when zero belongs to the convex hull of
the projected vectors. Caratheodory's theorem reduces a convex
expression for zero to at most dim V+1=n-rho+1 vectors.

All the original vectors are integral. The nonempty polytope of
coefficients for this selected support is rational, so it has
rational coefficients; remove zero coefficients. Expressing the
resulting vector in the rational span of the dimvec B_i and
clearing denominators gives (3), with m_j positive integers and
a_i integers. Conversely, applying a common stability weight to
(3) gives a strictly negative left side and zero on the right,
an immediate contradiction. This proves the certificate criterion.

Finally, for a proper submodule C of B_i and any B_l in S,
composition with C -> B_i shows Hom(B_l,C)=0. For l different
from i this uses semibrick orthogonality. For l=i a nonzero
composite would be an invertible endomorphism of B_i, impossible
with image in C. Hence C belongs to R, and maximality gives
R subset F as asserted.

## Consequence for the campaign

Under U(A), every semibrick extends to a finite maximal semibrick.
If each such maximal S satisfies the criterion above, its W has
a finite projective generator. Claim 59 then gives P(A).
Conversely P(A) makes every semibrick left finite by
brick-semibrick-bicompact:96, so every finite maximal S satisfies
the criterion and has no certificate (3).

The unresolved step is excluding (3) under U(A). Neither maximality
nor the cardinality bound in U(A) has been shown to exclude the
signed numerical relation. Finite generation of an individual
maximal Filt(S) has also not been proved sufficient for this
individual stability criterion. The separate implication
P(A) => brick-finiteness remains open in the campaign.

The subsequent
[rank-two argument](2026-09-29-053153-rank-two-uniqueness-forces-stability-and-wide-approximation.md)
establishes U(A) => P(A) when A has at most two ordinary simple
classes. The unresolved implication here concerns general rank;
the separate brick-finiteness step is unchanged.

No QPA computation was run and no data file was produced.

## Literature inputs

- Sota Asai, *Bicompact torsion classes and conjectures on brick
  infinite algebras*, [arXiv:2604.04505v1](https://arxiv.org/abs/2604.04505v1).
  Local `source/bicompact_tors1_arXiv1.tex`, lines 665--737:
  presilting cones, numerical torsion pairs and rigidity;
  lines 852--914: for integral theta over an algebraically closed
  field, compactness of bar T_theta forces rigidity. There is no
  characteristic-zero restriction. Algebraic closedness and
  integrality are retained in its application here.
- Toshiya Yurikusa, *Wide subcategories are semistable*,
  [arXiv:1705.07636v1](https://arxiv.org/abs/1705.07636v1).
  Local `source/arxiv-source.tex`, lines 76--146: left finite wide
  categories are semistable categories, and the explicit weight
  is integral on taking all positive coefficients equal to one.
  The existing [stability note](2026-09-10-223204-stability-from-brick-finite-annihilator-quotients.md)
  records its application to left and right finite semibricks.
- Sota Asai, *The wall-chamber structures of the real Grothendieck
  groups*, [arXiv:1905.02180v2](https://arxiv.org/abs/1905.02180v2).
  Local `source/chamber_structure_arXiv2.tex`, lines 1723--1741:
  presilting completion and the integral silting basis;
  lines 1899--1946 and 2011--2025: presilting cones and their exact
  identification as TF-equivalence classes; lines 2433--2470:
  the finite algebra model with n-|U| simples.
- Sota Asai, *Mutations of simple-minded collections revisited*,
  [arXiv:2606.15537v1](https://arxiv.org/abs/2606.15537v1).
  Local `source/mutation_smc2_arXiv1.tex`, lines 2235--2339:
  a right finite semibrick embeds into a maximal semibrick that
  is both left and right finite, and the dual completion consequence.
  Thus the maximal left/right symmetry above has a separate
  literature proof. Lines 2014--2025 still pose the unrestricted
  implication from all semibricks left finite to brick-finiteness
  as a conjecture.

## Canonical implications

Record the finite stability criterion, the bounded integral weight
and the small signed certificate in the claim catalog. Link the
criterion from the maximal-semibrick route without upgrading either
U(A) => P(A) or P(A) => brick-finiteness. Keep the exact goal active
and unresolved.
