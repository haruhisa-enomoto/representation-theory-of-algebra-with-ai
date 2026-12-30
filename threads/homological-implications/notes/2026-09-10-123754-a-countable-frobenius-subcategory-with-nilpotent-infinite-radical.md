# A countable Frobenius subcategory with nilpotent infinite radical

Date: 2026-09-10T12:37:54+09:00
Agent: /root/fresh_nakayama_route, /root and /root/fresh_arc_route
Status: proved/agent; full independent audits by /root and /root/fresh_arc_route
Scope: k algebraically closed of characteristic different from two; k=C is permitted

Provenance: /root/fresh_nakayama_route constructed and proved the example.
/root and /root/fresh_arc_route independently checked the full argument,
including extension closure and the ambient almost-split sequences.
The independent audit is `.research-scratch/homological-implications/2026-09-10-negative-return/arc/countable-frobenius-subcategory-independent-audit.md`.
No publication-novelty claim is made.

## 1. The precise countertest

Let A=k[x,y]/(x^2,y^2), a four-dimensional commutative symmetric
algebra, and let R=k[x]/(x^2). For epsilon in {1,-1} and r>=1 let
M_r^epsilon=k^r direct_sum k^r, with

    x(u,v)=(0,u),
    y(u,v)=(0,C_r^epsilon u),
    C_r^epsilon=epsilon I+N_r,
    N_r e_1=0, N_r e_i=e_(i-1)  (i>1).

Define E to be the full additive category

    E=add { A, M_r^1, M_r^(-1) : r>=1 }.

Then E is an extension- and Omega^(+/-1)-closed full Frobenius
subcategory of A-mod, with projective-injective objects add A. In
particular it has a finite projective generator and injective
cogenerator A. It has countably infinitely many indecomposables,
is not contravariantly finite in A-mod, and is not of finite type.

Its intrinsic infinite radical and the restriction of the ambient
ordinary infinite radical to E are equal. Their ideal I has exact
nilpotence exponent five:

    I^5=0,    I^4!=0.                              (1)

This refutes a proposed finiteness or approximation theorem based
only on the Frobenius condition, a finite projective generator,
countability, and nilpotence of the indicated infinite radical.
It does not refute the full category configuration forced by a
TC2 witness: the nonprojective indecomposables here have nonzero
first self-Ext, and the two stable components here are periodic
tubes, rather than the two nonperiodic ZA_infinity components in
HI91. Those additional hypotheses remain essential and unresolved.

## 2. Modules, maps and projective factors

For any matrix C, write M_C for the R-free module with y=xC, in
the same top/bottom coordinates. Every A-map M_C->M_D has the form

    [[F,0],[H,F]],    D F=F C,                     (2)

where H is arbitrary. Its pure-H maps form a square-zero ideal
under composition whenever the intermediate modules are of this
form. For a Jordan block C, the quotient endomorphism algebra is
its centralizer k[N_r]. Thus each M_r^epsilon is indecomposable.
It is projective-free: xy annihilates it, whereas xy acts nontrivially
on the unique indecomposable projective A. Distinct sizes or signs
give nonisomorphic modules.

The exact projective-factor calculation from HI121 also follows
directly. A map f:M_C->A is determined by rows b,c with

    f(u,0)=x b C u + y b u + xy c u,
    f(0,v)=xy b v.

A map g:A->M_D is determined by g(1)=(p,q). Their composite is
pure-H, with H=D K+K C and K=p b. Allowing finite sums of A makes
K an arbitrary matrix. Thus the projective-factor subspace is

    { pure-H maps : H=D K+K C }.                  (3)

For equal signs epsilon, the operator in (3) is
2 epsilon K+N_s K+K N_r and is invertible: its nonconstant part
is nilpotent because the two nilpotent multiplication operators
commute. Hence all pure-H maps between equal-sign bands factor
through projectives, and

    Hom_st(M_r^epsilon,M_s^epsilon)
       = Hom_(k[z])(k[z]/z^r,k[z]/z^s).            (4)

For opposite signs the constant F in (2) is zero because the
spectra differ. Consequently all opposite-sign ordinary maps are
pure-H, whether or not they factor through projectives.

More generally, if C is a Jordan block of eigenvalue lambda not
in {1,-1}, stable Hom in either direction between M_C and every
M_r^epsilon is zero. The intertwiner equation forces F=0 because
lambda!=epsilon, while the projective-factor operator on H is
invertible because lambda!=-epsilon.

## 3. Closure and the Frobenius structure

Every finite A-module free over R is a direct sum of copies of A
and modules M_C. Here is a direct reduction. Regard y as an
R-linear square-zero operator. If its reduction modulo x is nonzero,
choose v whose reduction and the reduction of yv are linearly
independent; this is possible for a nonzero square-zero operator.
The map A->V sending 1 to v is an R-split injection, since v,yv
extend to an R-basis. It is therefore an A-injection and splits
because A is injective. Removing this summand and repeating leaves
y with image in xV, hence y=xC for a matrix C over k. Jordan form
decomposes the remaining matrix into its indecomposable blocks.

Consider an ordinary extension 0->U->V->W->0 with U,W in E. The
restriction to R splits because W is R-free, so V is R-free.
Decompose V as above. An unwanted summand M_C of eigenvalue
lambda not in {1,-1} has zero stable Hom into both U and W by
Section 2, including their projective summands. Applying stable
Hom(M_C,-) to the extension triangle forces Hom_st(M_C,V)=0.
This contradicts M_C being a nonprojective summand of V. Thus all
summands of V are in E and E is extension-closed.

There is an exact minimal two-periodic projective resolution of M_C
whose maps alternate the matrices

    y I-x C,    y I+x C.

Each matrix has image dimension 2r: the r independent linear
vectors (y I plus_or_minus x C)u and the r socle vectors xy u
span its image. Their product is zero, so dimensions prove
exactness. The image of y I-x C is M_(-C), since multiplication
by x sends its generators to xy u and multiplication by y sends
them to -xy C u. Therefore

    Omega M_C = M_(-C),    Omega^2 M_C=M_C.         (5)

The Jordan matrix -C_r^epsilon is similar to C_r^(-epsilon), by
alternating signs on the Jordan basis. Hence E is closed under
both syzygies and cosyzygies.

The inherited exact structure now makes E Frobenius. Ordinary
projective covers and injective envelopes give enough projectives
and injectives inside E by (5). Their objects in add A are both
projective and injective. Conversely, if an object of E were
relatively projective, its ordinary projective-cover sequence,
whose kernel is still in E, would split; it would be an ordinary
projective. The dual argument handles relative injectives.
Thus the projective-injectives are exactly add A.

In particular E is not abelian with the ordinary kernel and cokernel
operations: the nonzero map x:M_1^1->M_1^1 has kernel and image
the simple A-module S, which is not R-free and does not belong to E.

## 4. The intrinsic infinite radical, exactly

Let I have the following components on the indecomposable objects:

    I(A,A)=rad A;
    I(A,M_r^epsilon)=Hom_A(A,M_r^epsilon);
    I(M_r^epsilon,A)=Hom_A(M_r^epsilon,A);
    I(M_r^epsilon,M_s^delta)=all pure-H maps in (2).
                                                               (6)

First every displayed map lies in the intrinsic infinite radical.
For a pure-H map from M_r^epsilon to M_s^delta, choose n arbitrarily
large, lift H through the surjective Jordan quotient k^n->k^s,
and use the resulting pure-H map into M_n^delta. Follow it by the
successive quotient maps M_n^delta->...->M_s^delta. Their product
is the original map. All factors are nonisomorphisms between
nonisomorphic indecomposables when n>r, and their number is unbounded.

Every map A->M_s^epsilon likewise lifts through these surjective
quotient chains because A is projective. Every map M_r^epsilon->A
factors through arbitrarily long inclusion chains
M_r^epsilon->...->M_n^epsilon: extend its rows b,c from the first r
coordinates to n coordinates in the formula of Section 2. The
Jordan inclusions commute with C, so the composite is the given map.
Again all factors are radical. Finally the compositions
A->M_1^epsilon->A sending 1 successively to the top generator and
then to y+epsilon x give y+x and y-x in the infinite radical at A.
They span x,y, and the ideal property also supplies xy. This gives
all of rad A in (6).

For the reverse inclusion between bands, take the quotient which
forgets H, sends A to zero, and sends M_r^epsilon to k[z]/z^r in
the epsilon component. It sends radical maps to radical maps in
the disjoint union of the two nilpotent k[z]-module categories.
For a fixed pair k[z]/z^r,k[z]/z^s, the latter radical has zero
nth power whenever n>r+s-2. To verify this without a representation-
type theorem, write a nonzero radical composition through lengths
r=r_0,...,r_n=s. Let a_i be the z-valuation of its ith factor.
Then a_i>=max(0,r_i-r_(i-1)), and a_i>=1 when the consecutive lengths
are equal. A nonzero composite has total valuation at most s-1.
If U is the sum of the positive length increases, D the sum of
the decreases and e the number of equal-length steps, then

    U+e<=s-1,    D=U+r-s<=r-1,
    n<=U+D+e<=r+s-2.

Therefore the constant F of an infinite-radical map between bands
must vanish. The other components in (6) are already the largest
possible radical spaces. This proves that I is exactly the intrinsic
infinite radical of E.

## 5. Exact uniform nilpotence, including the projective object

Write J=rad A and S_A=soc A=k xy, and denote the radical of a band
module M by rad M. Introduce the following finite decreasing
filtrations, allowing repeated terms:

    A: A, J, J, S_A, S_A, 0;
    M: M, M, rad M, rad M, 0, 0.

Every map in I sends each filtration term into the next term of
the target filtration. This follows from (6) and the explicit maps:
maps A->M send J into rad M and S_A to zero; maps M->A send M
into J and rad M into S_A; pure-H maps send M into rad M and
kill rad M; radical endomorphisms of A multiply by elements of J.
Consequently I^5=0, uniformly on arbitrary finite direct sums.

On the other hand, let f:A->M_1^1 and g:M_1^1->A be the maps
used above with gf multiplication by y+x. Both are in I. Then

    g f g f = multiplication by (y+x)^2=2xy !=0.

This proves the exact exponent in (1). On the projective-free
objects alone the ideal is already square-zero; allowing A as
an intermediate object is what changes the exponent.

## 6. Failure of contravariant finiteness

Let S be the simple A-module and suppose f:E_0->S were a right
E-approximation. Let b be the largest size of any positive-sign
band summand of E_0, or zero if there is none. Choose r>b.

Every A-map M_r^1->S is an arbitrary linear functional on its
top k^r. A factorization through an A summand of E_0 is zero:
M_r^1->A has image in J and A->S kills J. A factorization through
a negative-sign band is also zero: its first map is pure-H and
its image is in the radical of the intermediate band. For a
positive-sign summand M_s^1 with s<=b, the constant F in the first
map satisfies F N_r=N_s F, hence

    F N_r^b=N_s^b F=0.

Thus every map factoring through f kills the image of N_r^b on
the top. This image is nonzero since r>b. A linear functional
nonzero on it defines an A-map M_r^1->S which does not factor
through f, a contradiction. There is no right E-approximation of S.

## 7. The same ideal is the ambient restricted infinite radical

This section checks the stronger scope rather than identifying
intrinsic and ambient infinite radicals without justification.

For one fixed sign, ordinary R-split extensions of M_r^epsilon by
M_s^epsilon are represented by off-diagonal matrices in y. The
constant part of such a matrix is zero: square-zero of y requires
C_s^epsilon H_0+H_0 C_r^epsilon=0, and this operator is invertible.
The remaining off-diagonal part is xH_1, with equivalences changing
H_1 by C_s^epsilon T-T C_r^epsilon. Therefore

    Ext_A^1(M_r^epsilon,M_s^epsilon)
       = Mat_(s by r)(k) / {N_s T-T N_r}.          (7)

This is exactly the extension space in the nilpotent k[z]-module
category, under its exact functor V->M_(epsilon I+z|V). Its module
actions agree with (4).

In that nilpotent category the sequence

    0 -> V_r --(z, quotient)--> V_(r+1) direct_sum V_(r-1)
       --(quotient, -z)--> V_r -> 0

has class z^(r-1) in Ext^1(V_r,V_r)=k[z]/z^r: lifting the generator
of the quotient to (1,0) makes its z^r relation the image of
z^(r-1) under the injection. This class is nonzero and annihilated
by the radical of End(V_r). By (4)--(7), the corresponding A-extension
has the same nonzero socle property with respect to End_st(M_r^epsilon).
Since A is symmetric and tau M_r^epsilon=Omega^2 M_r^epsilon=M_r^epsilon,
Serre/AR duality identifies this socle class with the almost-vanishing
connecting map. It is consequently the actual ambient almost-split
sequence. Its nonprojective mesh stays within the same-sign bands.

All same-sign stable morphisms and mesh maps are the nilpotent
k[z]-module morphisms in (4). Repeated ambient right-almost-split
factorization, exactly as in HI91's radical-depth proof, expresses
an nth ambient stable radical map as a sum of n mesh arrows composed
with an arbitrary Hom from its source. These maps lie in the nth
radical power of the nilpotent k[z]-module category, which is zero
for n>r+s-2 by Section 4. Hence the ambient stable infinite radical
vanishes between same-sign bands.

The ordinary-to-stable infinite-radical surjection in HI121 then
puts all same-sign ordinary infinite-radical maps in the projective-
factor ideal, namely the pure-H maps. Opposite-sign ordinary maps
are already all pure-H. At pairs involving A, (6) is already the
largest possible ordinary radical space. Since every map in (6)
was proved intrinsically infinitely radical, this proves equality
with the restriction of the ambient ordinary infinite radical.

Thus (1) retains the ambient restricted-ideal scope, not merely
an intrinsic exact-category version of nilpotence.

## 8. Rigidity boundary and disposition

The category is not the full configuration of a hypothetical TC2
witness. Already M_1^1=A/(y-x) has the two-periodic resolution with
maps y-x,y+x. Its self-Hom cochain differentials alternate 0,2x,
so dim Ext_A^i(M_1^1,M_1^1)=1 for every i>=1. In fact (7) gives
dim Ext_A^1(M_r^epsilon,M_r^epsilon)=r.

The construction therefore excludes functorial finiteness and finite
type as consequences of the weaker finite-projective-generator and
nilpotent-infinite-radical hypotheses, even for a countable Frobenius
subcategory inside modules over an ordinary finite symmetric algebra.
It leaves the all-indecomposable-rigidity and nonperiodic component
hypotheses untouched. Neither an actual TC2 witness nor an existence
obstruction for its complete category E is constructed.

## Canonical implications

[HI121](../CLAIMS.md) now includes the finite-projective-generator
Frobenius countertest, with the exact ambient restricted radical bound
and the failure of an approximation of the simple module. The earlier
[projective-factor theorem](2026-09-10-120749-projective-factor-nilpotence-and-stable-radical-depth.md)
retains its general all-field scope. [HI91](../CLAIMS.md) retains the
stronger all-rigid and nonperiodic configuration forced by a hypothetical
self-orthogonal stable brick; the present example does not realize it.
No classical resolution is added, and the full campaign goal remains active.
The argument is symbolic; no computation engine or data outputs were used.
