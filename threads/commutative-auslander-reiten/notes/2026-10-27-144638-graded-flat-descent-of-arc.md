# Ext detection over positively graded flat coefficient extensions

Date: 2026-10-27 14:46:38 JST
Agent: /root, with /root/dg_realization's relative-bar
proof and faithful field-descent observation. Status: proved/agent;
not independently audited or owner-checked.

## The graded statement

Let (B,n,k) be a finite-dimensional commutative local k-algebra with
residue field k. Let R be a finite B-free nonnegatively graded
commutative algebra, with R_0=B, and put G=R/nR. Thus G_0=k.
For finite graded R-modules M,N that are free over B, put
V=M/nM and W=N/nN. Then

    sup {i>=0: Ext_R^i(M,N) != 0}
      = sup {i>=0: Ext_G^i(V,W) != 0}.                 (1)

The value may be infinity or minus infinity (when the set is empty).
This is an equality of the largest nonvanishing degrees, not an
isomorphism of individual Ext groups. It applies separately in every
internal degree as well.

## Bounded internal-degree strands

Put R_+=direct_sum_(d>0) R_d. Every R_d and every homogeneous component
of M,N is a finite projective, hence free, B-module: it is a direct
summand of a finite free B-module. The normalized relative bar
resolution of M has terms

    P_i=R tensor_B R_+^(tensor_B i) tensor_B M.

They are free R-modules. The usual bar differential, with the final
factor acting on M, gives an R-free resolution; its contracting
homotopy before forgetting the relative B-splitting proves exactness.
Reducing modulo n gives the normalized G-bar resolution of V.

Apply Hom_R(-,N). Its internal-degree-j strand is a complex C_j of
finite free B-modules, whose i-th term is

    Hom_B(R_+^(tensor_B i) tensor_B M,N)_j.

If the nonzero degrees of M,N have extrema a=min deg M and b=max deg N,
then this term is zero for i>b-a-j: all positive homogeneous factors
have degree at least one. Thus C_j is a bounded complex in nonnegative
cohomological degrees. Its reduction modulo n computes
Ext_G^*(V,W)_j.

Over an Artinian local ring, a bounded complex C of finite free modules
splits as a minimal complex F plus contractible pairs. To obtain this,
whenever a differential has a unit entry, choose bases isolating that
unit and split off the two-term identity complex. Each step decreases
the total rank, so the process terminates. Every differential of F has
entries in n; consequently F tensor_B k has zero differential and

    rank_B F^i = dim_k H^i(C tensor_B k).

If F is nonzero, let t be its largest nonzero degree. Then
H^t(F)=F^t/im(d^(t-1)) is nonzero, since the image lies in n F^t.
There is no cohomology above t. Hence sup H(C)=sup H(C tensor_B k),
including the empty case. Apply this to C_j, and then take the
supremum over internal degrees, to prove (1).

In particular, if all positive Ext_R(M,N) vanish, then all positive
Ext_G(V,W) vanish. In that case each F_j is concentrated in degree
zero; therefore Hom_R(M,N) is B-free and its reduction is
Hom_G(V,W). Only finitely many internal degrees can occur in Hom,
so the direct sum of these degree-zero terms is finite free.

## Ungraded rigid modules

Suppose M is B-free and Ext_R^1(M,M)=0, without a grading hypothesis.
Extend scalars from k to an algebraic closure K. B_K is still local
with residue K and the same nilpotent maximal ideal. Rigidity is
preserved by the finite-dimensional Ext base-change identity.

Use the previously checked Amiot--Oppermann rigidity-to-gradability
theorem for finite-dimensional Z-graded algebras. It does not require
the degree-zero algebra to be semisimple. It supplies a grading of
M_K compatible with the given grading of R_K. Because B_K has degree
zero, its homogeneous pieces are B_K-direct summands of M_K and are
free. Apply (1) with N=M_K and with N=R_K. Faithful scalar extension
then gives the ungraded equalities

    sup Ext_R^*(M,M)=sup Ext_G^*(V,V),
    sup Ext_R^*(M,R)=sup Ext_G^*(V,G).                 (2)

The grading of V_K need not descend to k: the ungraded Ext groups do.
In particular no assumption that ARC itself ascends to K is needed.

The literature input is Amiot--Oppermann, arXiv:1010.1129v1, local
source lines 478--497, already checked in [the graded-twist note](2026-10-27-101830-graded-twist-transport.md)
and [the graded-Euler note](2026-10-27-111719-graded-euler-bounds.md). This proof uses that input at its recorded
status and does not independently audit it.

## ARC equivalence on coefficient-free modules

For the fixed map B->R above, the following are equivalent:

1. G satisfies ARC.
2. Every finite R-module M free over B with
   Ext_R^i(M,M direct_sum R)=0 for every i>0 is R-free.

Indeed, (2) in the preceding section gives both vanishings for V.
If G satisfies ARC, V is free. Lift a G-basis of V to M. The resulting
map R^r->M is surjective by Nakayama; both sides are B-free of the same
rank, since rank_B M=dim_k V=r dim_k G=r rank_B R. The map is therefore
an isomorphism.

For the converse, a finite self-orthogonal G-module V admits a B-free
R-module lift. One can lift its action successively through small
extensions in a composition series of the coefficient radical.
For a small kernel J annihilated by the coefficient radical, choose
linear lifts of its action. The multiplicativity defect is a normalized
2-cocycle on G with coefficients in End_k(V) tensor_k J. Its cohomology
class lies in Ext_G^2(V,V) tensor_k J, which is zero. Correcting the
lift by a 1-cochain kills the defect. The underlying module stays free
over the corresponding coefficient quotient at each step. The unit
is kept fixed throughout the normalized equations. This is the same
module-lifting argument already used in [the square-zero coefficient
reduction](2026-10-27-133330-nonfree-coefficient-modules-and-frobenius-reduction.md), now repeated along a finite small-extension filtration.

For the resulting B-free M, take any R-free resolution and note that
every syzygy is B-free: each short exact sequence splits over B.
Its reduction is a G-free resolution of V. Filtering the Hom complex
by powers of n has associated graded the tensor of gr B with the
fiber Hom complex. The coefficient filtration is finite, so vanishing
of all positive Ext_G(V,V) and Ext_G(V,G) implies vanishing of all
positive Ext_R(M,M) and Ext_R(M,R). A free M would have free fiber.
Thus a nonfree ARC witness over G lifts to a nonfree coefficient-free
ARC witness over R. No grading of this lifted action is needed.

The converse lifting and filtration argument only uses finite freeness
over B; the positive grading is needed for descent via (2).

## Canonical implications and limits

Taking R=G tensor_k B gives the fixed-tensor special case, for every
split Artinian coefficient ring B, with no bound on its dimension or
Loewy length. For the Jørgensen--Şega G12, the existing project theorem
for split commutative Gorenstein rings with fourth radical power zero
supplies ARC at its recorded proved/agent status:
[classical-conjecture-campaign, claim 85](../../classical-conjecture-campaign/CLAIMS.md). Hence no B-free
module over G12 tensor B can be an ARC counterexample, regardless of
its fiber or the number and kinds of extension classes used.

The result also excludes positively graded flat deformations with
R_0=B and the same ARC fiber. It does not exclude simultaneous ring
and module deformations which destroy that grading, nor modules that
are not free over B. Giving B positive degree is not the grading
hypothesis of the theorem. A total grading that mixes coefficient and
fiber degrees therefore does not by itself trigger this result.

This is a construction-level reduction. It neither restricts the
campaign to Gorenstein rings nor settles commutative Artinian ARC.
