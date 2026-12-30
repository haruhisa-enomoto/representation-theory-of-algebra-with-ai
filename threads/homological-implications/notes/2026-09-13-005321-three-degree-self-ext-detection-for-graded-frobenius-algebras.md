# Three-degree self-Ext detection for graded Frobenius algebras

Date: 2026-09-13T00:53:21+09:00
Agent: /root
Status: proved/agent

The argument has been checked by its author, not independently or by the
owner. Publication novelty is not established. This is a finite
projectivity criterion for a class of modules, not a resolution of
universal Tachikawa II or Auslander–Reiten.

## 1. Result and conventions

All algebras are finite-dimensional over an arbitrary field k, and all
modules are finite left modules. A connected grading means a
nonnegative integer grading A=direct_sum A_j with A_0=k. Internal
degrees are distinct from homological degrees. Write

    H_M(z) = sum_j (dim_k M_j) z^j,
    h_d = dim_k End_A(M)_d,
    x_(i,d) = dim_k Ext_A^i(M,M)_d.

The subscript d records maps raising internal degree by d in a graded
projective resolution. Ordinary Ext is the direct sum of these internal
components. The width of a nonzero graded module is the difference
between its largest and smallest occupied internal degrees.

**Theorem.** Suppose A is connected graded and

    H_A(z)=1+ez+ez^2+z^3,   e>=1.

If a nonzero graded module M is supported in three consecutive degrees
and Ext_A^1(M,M)=Ext_A^2(M,M)=0, then

    dim_k Ext_A^3(M,M)_(-1) >= dim_k End_A(M)_0 >= 1.       (1)

The theorem does not require A to be Frobenius. Its following
projectivity consequence does.

**Corollary.** Suppose in addition that A is graded Frobenius, with
socle in degree three. If M admits a compatible grading in which it is
generated in one degree, then

    Ext_A^i(M,M)=0 for i=1,2,3  =>  M is projective.         (2)

No commutativity, Koszul property, linear-resolution assumption,
algebraic closure, or restriction on characteristic is used. The
embedding dimension and module dimension are not bounded. The result
also applies to finite direct sums of modules generated individually
in one degree, since self-Ext vanishing passes to direct summands.

The three-degree bound cannot be replaced by two uniformly in this
class: the Böhmler–Marczinzik module described in section 5 is generated
in degree zero over a commutative graded Frobenius algebra of this
form and has vanishing first and second self-Ext.

## 2. A finite version of the graded Euler argument

Let A be any connected graded algebra, L its largest nonzero degree,
and M a nonzero finite graded module. Shift M so its support is
contained in [0,w], with both endpoints occupied. Let P_i be its
minimal graded free resolution, and b_i(z) the polynomial recording
the degrees of the free generators of P_i.

Minimality implies that every generator of P_i has degree at least i:
all entries of a minimal differential lie in A_+=rad A. Consequently

    Hom_A(P_i,M)_d=0 whenever i>w-d.                       (3)

In particular the Hom complex is finite in each fixed internal degree,
even when the projective resolution is infinite. Coefficientwise Euler
additivity gives

    F(z) := H_M(z) H_M(z^(-1)) / H_A(z^(-1))
         = sum_(i>=0) (-1)^i sum_d x_(i,d) z^d,            (4)

where x_(0,d)=h_d and the quotient is expanded at infinity. Indeed,
sum_i (-1)^i b_i(z)=H_M(z)/H_A(z) coefficientwise, and the Hilbert
series of Hom_A(P_i,M) is b_i(z^(-1)) H_M(z). Equation (3) justifies
the coefficientwise rearrangement. No evaluation of an infinite series
at z=1 is used.

This strengthens the use of the Euler identity in the
[earlier note](2026-09-09-152931-graded-euler-restrictions-for-tachikawa-ii.md):
individual coefficients can already be known from a finite Ext range.
In particular, if Ext_A^i(M,M)=0 for 1<=i<=N, then

    [z^d] F(z)=h_d whenever d>=w-N.                       (5)

There is also a general finite certification bound. Put
E(z)=sum_d h_d z^d. If N>=L+2w, then (5) implies the exact rational
identity F=E. To see this, the Laurent polynomial

    R(z)=H_M(z)H_M(z^(-1))-H_A(z^(-1)) E(z)

has support in [-L-w,w]. But F-E has no coefficient in degrees
at least -L-w. Multiplication by H_A(z^(-1)), whose highest term is 1,
preserves the highest nonzero degree of a series bounded above.
Thus a nonzero R would have highest degree below its least possible
degree, a contradiction.

If M is generated in degree zero, then h_d=0 for d<0, and the same
argument only requires N>=w+max(L,w), because R has no term below
-max(L,w).

If A is graded Frobenius of socle degree L, the identity F=E implies

    E(z)=z^L E(z^(-1)).                                  (6)

For w<L this is impossible: h_0>=1 but h_L=0. We obtain two useful
finite bounds:

- Every nonzero graded module of width w<L has some nonzero positive
  self-Ext in a degree at most L+2w.
- Every graded module generated in one degree over a connected graded
  Frobenius algebra of socle degree L>=1 is projective if its first
  2L-1 self-Ext groups vanish.

For the second assertion, split off graded projective summands first.
A projective-free module over a local self-injective algebra is
annihilated by the socle: a map A->M nonzero on the simple essential
socle is injective and splits. If M is generated in degree zero, such
a summand can be chosen with generator in degree zero, and a splitting
can be made graded by taking its degree-zero component. Repeating this
leaves a projective-free module generated in degree zero and supported
in [0,L-1]. Now use the sharper certification bound N=L+w<=2L-1.

The finite rational identity alone is not asserted to imply that every
self-Ext group vanishes. Its consequence here is the contradiction
between (6) and the short support.

## 3. The improvement to degree three

Assume H_A=1+ez+ez^2+z^3, and shift M so its support is in [0,2].
Allow zero endpoint coefficients and write

    H_M(z)=a+bz+cz^2.

Assume Ext_A^1(M,M)=Ext_A^2(M,M)=0. For d>=0, (3) kills all Hom terms
with i>=3. Thus the coefficients of F in degrees 2, 1, and 0 are
respectively h_2, h_1, and h_0. Multiplying by H_A(z^(-1)) gives

    h_2 = ac,
    h_1 = b(a+c)-e ac,
    h_0 = a^2+b^2+c^2-e h_1-e h_2.                       (7)

For internal degree -1, (3) kills the Hom terms with i>=4. Hence

    [z^(-1)] F = h_(-1)-x_(3,-1)
               = b(a+c)-e h_0-e h_1-h_2.

Put D=h_2-h_1 and Delta=a+c-b. Using (7), these equalities become

    h_0 = (e-2)D+Delta^2,
    q := x_(3,-1)-h_(-1) = e h_0-(e-1)D.                 (8)

All quantities here are integer dimensions or expressions in those
dimensions. The following inequalities take place in Q or R, not in
the coefficient field k; they remain valid in characteristic two.

If e>=3, eliminate D to obtain

    q = ((e^2-3e+1)h_0+(e-1)Delta^2)/(e-2) >= h_0.       (9)

Indeed (e^2-3e+1)/(e-2)>=1 for e>=3. If e=2, then h_0=Delta^2 and a
direct rearrangement gives

    4q = 4h_0+(a+c-2b)^2+3(a-c)^2 >= 4h_0.              (10)

If e=1, (8) gives q=h_0 directly. In every case,

    x_(3,-1)=h_(-1)+q >= h_0 >= 1,

which proves (1).

For the Frobenius corollary, split off projectives as in section 2.
The remaining module is generated in one degree and annihilated by
A_3=soc A, so it is supported in three consecutive degrees. Vanishing
of the first three self-Ext groups contradicts (1) unless this
remaining module is zero. This proves (2).

## 4. Checks on the argument

The crucial truncation is internal, not homological: no assertion that
the resolution is linear or terminates is needed. Generators of P_i
may occur in degrees strictly larger than i; this only strengthens
(3). Ordinary Ext^1 and Ext^2 vanishing kills every internal component.

The proof of (1) permits degree-lowering endomorphisms. Their dimension
h_(-1) appears with a positive sign, so they cannot cancel the forced
third extension. Only the application to a degree-zero-generated
module sets h_(-1)=0.

For a free module generated in degree zero, the Hilbert support reaches
degree three. Thus it does not satisfy the short-support hypothesis of
(1); there is no contradiction with its vanishing self-Ext. Projective
summands are removed only in the separate Frobenius argument.

As a lower-socle-degree check, the same calculation for
H_A=1+ez+z^2 and H_M=a+bz gives, under Ext_A^1(M,M)=0,

    dim Ext_A^2(M,M)_(-1)=h_(-1)+e h_0>0.

This agrees with the two-degree obstruction in that shorter setting.

## 5. The 404-dimensional obstruction in the recent example

Bernhard Böhmler and René Marczinzik, *Tor and Ext vanishing results for
commutative Artinian rings*,
[arXiv:2608.09701v1](https://arxiv.org/abs/2608.09701v1), construct over
F_2 a commutative graded local Frobenius algebra R with

    H_R(z)=1+14z+14z^2+z^3,

and a module M presented by a 2-by-3 matrix of linear forms. Their
source gives radical layers (2,25,4), End dimension 47, and
Ext_R^1(M,M)=Ext_R^2(M,M)=0. The presentation is homogeneous, the
algebra is generated in degree one, and M is generated in degree zero,
so these radical layers give

    H_M(z)=2+25z+4z^2.

Exact source:
Mainfilenew_revised_1_.tex,
lines 883–960 for the algebra, module, and vanishings; line 1120 states
that Ext^3 is nonzero without giving its dimension.

Substitution in (7) gives

    h_2=8,  h_1=150-14*8=38,
    h_0=645-14*38-14*8=1.

These sum to the reported End dimension 47. Since M is generated in
degree zero, h_(-1)=0. Equation (8) now gives the exact component

    dim_F2 Ext_R^3(M,M)_(-1)
      =14*1-13*(8-38)=404.                              (11)

Thus the total third self-Ext has dimension at least 404. Equality for
the total Ext group is not claimed: other internal components have
not been calculated. This is an analytic consequence of the
source-checked Hilbert data and first two vanishings, not a new QPA or
Magma verification of the example. No computation files are needed
for the displayed integer substitution.

The same obstruction applies to any alteration of the multiplication
or presentation that retains these Hilbert series, generation in one
degree, and the first two vanishings. It cannot be removed by tuning
coefficients while keeping that data fixed.

## 6. Remaining gap and canonical implications

The result concerns modules admitting the indicated grading, not every
module over an algebra with this Hilbert series. Rigidity gives
gradability by the separately recorded theorem in claim 164; it does
not put all generators in one degree. A projective-free hypothetical
self-orthogonal module can still have support of width at least three
and generators in several degrees. The same must be true of every
nonzero syzygy and cosyzygy, because self-Ext is invariant under stable
syzygy over a self-injective algebra. No argument forcing a short or
single-generation representative has been obtained.

Claim 76 is strengthened by the finite Euler certification and the
three-degree criterion. The Böhmler–Marczinzik application is kept in
this proof note rather than made a separate claim. The universal
target, owner route freedom, and campaign resolution counts are
unchanged. No manuscript was edited and no data/ files were produced.
