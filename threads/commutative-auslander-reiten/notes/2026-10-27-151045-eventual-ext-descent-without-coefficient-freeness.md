# Eventual Ext descent without coefficient freeness

Date: 2026-10-27 15:10:45 JST
Agent: /root. Status: proved/agent; not independently audited or
owner-checked.

## Statement

Let B be a finite-dimensional commutative local k-algebra with residue
field k. Let R be a finite B-free nonnegatively graded commutative
algebra with R_0=B. If M,N are finite graded R-modules, then

    Ext_R^n(M,N)=0 for all sufficiently large n
      implies Ext_B^n(M,N)=0 for all sufficiently large n.       (1)

Neither M nor N is assumed free over B. The conclusion is eventual
vanishing; this argument does not assert descent of vanishing in each
positive degree or an equality of the last nonzero degrees.

For an ordinary finite R-module M with Ext_R^1(M,M)=0, eventual
self-Ext vanishing over R therefore implies eventual self-Ext
vanishing over B as well.

## A bounded-column relative-bar spectral sequence

Write A=R_+. The normalized relative bar resolution has terms

    P_p=R tensor_B A^(tensor_B p) tensor_B M,   p>=0.

It is an exact resolution of M, split as a complex of B-modules.
Its terms need not be R-projective. Each homogeneous component of
A is B-free, because it is a direct summand of the finite free
B-module R.

Resolve the target by graded injectives and apply Hom_R(P,-).
The spectral sequence that first takes cohomology in the target
resolution is

    E_1^(p,q)(j)
      = Ext_B^q(A^(tensor_B p) tensor_B M,N)_j
      => Ext_R^(p+q)(M,N)_j.                            (2)

The displayed identification follows from induction-restriction
adjunction and the B-flatness of R: inducing a B-projective
resolution computes the Ext on the R side. Taking cohomology first
in the bar direction instead gives Ext_R(M,N), since injectivity
makes Hom into the target resolution exact on the augmented bar
resolution. Thus projectivity of M over B is unnecessary here.

Internal degree j means that a homogeneous map sends degree d to
degree d+j. Put a=min deg M and b=max deg N. Because each factor
of A has degree at least one, the E_1 term is zero whenever

    p>b-a-j.                                           (3)

This holds in every q: B has degree zero, so a graded B-projective
resolution preserves the degree of each homogeneous B-summand of
M. For fixed j, (2) consequently has only finitely many columns.
It is a first-quadrant spectral sequence, and its convergence in
each total degree is finite. The finite column bound will also
bound all possible differentials leaving column zero uniformly
in q.

## The extreme surviving internal degree

Suppose the right-hand conclusion of (1) fails. The decomposition
of M,N into finitely many homogeneous B-modules gives

    Ext_B^q(M,N)=direct_sum_(u,v) Ext_B^q(M_u,N_v).

At least one pair (u,v) has nonzero Ext in arbitrarily large q.
Among all such pairs choose the largest difference

    w=v-u.

For every pair with v-u>w, the Ext groups vanish above a finite
bound. There are finitely many pairs, so choose a common bound Q
for all of them; Q=0 is allowed if there are no such pairs.

For p>=1, each homogeneous free summand of A^(tensor_B p) has
positive degree d>=p. A contribution to E_1^(p,q)(w) consequently
comes from a pair satisfying v-u=w+d>w. Hence

    E_1^(p,q)(w)=0 for p>=1 and q>Q.                    (4)

In contrast E_1^(0,q)(w) is nonzero for arbitrarily large q by
the choice of w. Set H=b-a-w>=0. There is no differential entering
column zero. A differential leaving (0,q) on page r has target
(r,q-r+1); it is zero for r>H by (3), and for r<=H and q>Q+H
by (4). Every such nonzero column-zero term therefore survives to
E_infinity and gives a nonzero Ext_R^q(M,N)_w. This proves (1)
by contraposition.

This proof uses unbounded nonvanishing, not a purported highest
nonzero B-Ext degree. In particular it does not treat the bounded
but nonzero B-Ext case as if there were no transgressions to row
zero.

## Ordinary rigid modules

Extend scalars to an algebraic closure K. Rigidity and all Ext
vanishings are preserved by finite-dimensional field base change.
The Amiot--Oppermann gradability theorem gives a compatible grading
on M_K. Its degree-zero algebra may be B_K rather than a semisimple
algebra. Apply (1) to M_K twice and descend eventual vanishing by
the faithful extension K/k. A uniform eventual bound exists over
K by the proved statement, so the same bound works over k.

The literature input and its hypotheses were already checked in
[the graded flat descent note](2026-10-27-144638-graded-flat-descent-of-arc.md):
Amiot--Oppermann, arXiv:1010.1129v1, source lines 478--497, with the
algebraically closed field convention at line 264. It is used here
at its recorded status, without a new independent audit.

## Canonical implications

The earlier bar argument compared R with its fiber only for
B-free modules. Formula (1) is a different descent statement,
from R to the coefficient ring B, and applies to every graded
module. It therefore detects nonfree coefficient inputs with an
unbounded self-Ext tail, including inputs with free summands.
The companion ARC reduction uses regular-target Ext comparison
to force coefficient freeness before invoking fiber descent.

The hypothesis R_0=B is essential to this proof. A total grading
that gives positive degrees to elements of B does not supply
the bounded columns in the form used here. No conclusion for
arbitrary ungraded finite flat extensions is asserted.
