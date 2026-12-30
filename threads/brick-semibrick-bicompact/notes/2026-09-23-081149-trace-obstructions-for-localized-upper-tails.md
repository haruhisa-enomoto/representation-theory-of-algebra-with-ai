# Trace obstructions for localized upper tails

Date: 2026-09-23T08:11:49+09:00
Agent: /root
Status: proved/agent

## The unrestricted upper-candidate problem

Work over C and use either localized algebra A^+ or A^±, its augmentation
brick B, and the
[section-space description](2026-09-23-074148-upper-labels-as-sections-over-three-vertex-tails.md).
Let C be the suffix algebra on vertices 2,3,4, P=P_1, R=rad P,
K=ker(P->B), and V=rad B. For a module U with

    Hom_A(B,U)=Ext_A^1(B,U)=0,

write L for its C-restriction and put

    E=End_C(L),       J=Hom_C(R,L),
    H=Hom_C(K,L),     W=Hom_C(V,L),
    h=dim H,         w=dim W.

Postcomposition makes J,H,W left E-modules. They form the exact sequence

    0 -> W -> J --pi--> H -> 0.                            (1)

The module U corresponds to a k-linear section sigma of pi. Its first
vertex is H; all sections form an affine space of dimension hw, on
which E^x acts. At a brick U its stabilizer is k^x. An open A-orbit
therefore requires

    dim E=1+hw.                                            (2)

The same description supplies two natural E-linear maps

    i_x:W->H, z |-> (z,0,0),
    i_y:W->H, z |-> (0,z,z),

in the positive-arrow coordinates x_1,y_1,v_1. Together they give
an injection W direct-sum W -> H. In particular h>=2w.

We prove the following restrictions, without choosing any other lower
label and without bounding dimensions.

**Proposition.** If U is a brick with open A-orbit and w>0, then

    dim Ext_E^1(W,W)>=2.                                  (3)

There are also two independent linear forms on E which vanish on
every commutator and every idempotent. Thus the vector-space quotient

    Q(E)=E/(span{ab-ba:a,b in E}+span{idempotents of E})

has dimension at least two. This is a vector-space quotient, not an
assertion about a quotient algebra by a commutator ideal.
In particular L cannot be a direct sum of bricks, even if its
nonisomorphic summands have nonzero Hom spaces between them.

If w=1, the simple E-module W has at least two self-extension
directions. Its associated indecomposable summand L_i of L satisfies

    dim rad End_C(L_i)/(rad End_C(L_i))^2 >= 2.              (4)

Independently of w, no open lift with w>0 exists when E is a finite
product of matrix algebras over truncated polynomial rings k[t]/(t^a).
Nor does an open receiving lift exist when both x_1-coefficient maps
in the cubic relations vanish on L_2. In particular U_4 cannot be zero.

These statements concern every potential receiving upper label in a
bicompact completion retaining B. They do not exclude arbitrary
endomorphism algebras E. An explicit abstract section problem below
shows why the two natural injections and finiteness of E alone cannot
give a contradiction.

## The derivation supplied by a section

For a in E let a_J,a_H,a_W denote its three induced actions. Define

    delta_sigma(a)=a_J sigma-sigma a_H in Hom_k(H,W).        (5)

The right side lands in W because pi is E-linear. The kernel of
delta_sigma is exactly End_A(U): by the section description, an
endomorphism of L extends to U if and only if it respects sigma,
and its first component is then forced to be a_H. For a brick this
kernel is k. Equation (2) therefore makes delta_sigma surjective.
This is an equality of ordinary linear maps; no inference from
smoothness of a representation scheme is used.

The map (5) obeys

    delta_sigma(ab)=a_W delta_sigma(b)+delta_sigma(a)b_H.     (6)

For either i=i_x or i_y put

    d_i(a)=delta_sigma(a)i in End_k(W).

Since i is E-linear, (6) becomes the derivation identity

    d_i(ab)=rho(a)d_i(b)+d_i(a)rho(b),                      (7)

where rho:E->End_k(W) is the representation on W. In particular d_i
is an ordinary self-extension cocycle for W. Explicitly,

    a |-> [[rho(a), d_i(a)], [0, rho(a)]]

defines an E-action on W direct-sum W and an extension of W by W.
Changing its vector-space splitting changes d_i by an inner
derivation a |-> rho(a)T-T rho(a).

## Two independent trace forms

Set lambda_i(a)=trace(d_i(a)). From (7) and invariance of matrix
trace under cyclic permutation,

    lambda_i(ab-ba)=0.                                    (8)

If p is an idempotent and P=rho(p), then
d_i(p)=P d_i(p)+d_i(p)P. Relative to im P direct-sum ker P,
both diagonal blocks of d_i(p) are zero. Hence

    lambda_i(p)=0.                                        (9)

These forms are independent. Surjectivity of delta_sigma lets us
prescribe any F in Hom_k(H,W). Because i_x(W) and i_y(W) have
direct sum, Fi_x and Fi_y can be prescribed independently as
endomorphisms of W. Their traces can consequently take arbitrary
values. This proves dim Q(E)>=2.

An inner derivation has identically zero trace. Thus no nonzero
linear combination of d_x,d_y is inner, proving (3) through the
block-matrix extension description. In particular the exact sequence
(1) cannot split as E-modules: with an E-linear initial section,
each d_i obtained from another section would be inner.

## Direct sums of bricks are excluded

Suppose L is a finite direct sum of bricks, with repetitions allowed.
Choose projections onto its individual summands. Every off-diagonal
endomorphism is a commutator with one of these projections. Every
diagonal endomorphism is a scalar multiple of the corresponding
projection, since that summand is a brick over k.

Thus E is spanned by commutators and idempotents, giving Q(E)=0.
This contradicts the trace forms. No Hom-orthogonality between
different summands was used.

This subsumes the orbit exclusion for the injective tails in the
[extremal-stratum analysis](2026-09-23-074748-extremal-upper-tails-split-into-injectives.md).
It also rules out using arbitrary direct sums of exceptional modules
as the tail of a receiving upper label.

## The one-dimensional receipt case

When w=1, W is a simple left E-module. Let f be a primitive idempotent
for it; the corresponding summand L_i of L has local endomorphism
ring fEf. The usual projective-cover calculation gives

    dim Ext_E^1(W,W)=dim f(rad E)f / f(rad E)^2 f.

Here f(rad E)f=rad(fEf), while f(rad E)^2 f contains
(rad(fEf))^2. Equation (3) therefore proves (4).

In particular, when w=1 it is insufficient to use a tail all of whose
indecomposable summands have endomorphism ring k or k[t]/(t^a).
Cross Hom spaces between those summands do not repair the missing
two loop directions at the summand supporting W.

## Truncated-polynomial endomorphism algebras in every receipt dimension

Here a direct orbit argument works even without assuming the lift
is a brick. First suppose E=Mat_m(k[t]/(t^a)). By matrix Morita
equivalence write

    J=k^m tensor J_0,       H=k^m tensor H_0,
    W=k^m tensor W_0,

where 0->W_0->J_0->H_0->0 is a sequence of k[t]/(t^a)-modules.
Put h_0=dim H_0 and w_0=dim W_0. The two natural injections give
W_0^2 embedded in H_0, so h_0>=2w_0.

Let ell be the nilpotence index of t on J_0. The E-action on the
section space factors through the unit group of
Mat_m(k[t]/(t^ell)), of dimension m^2 ell. Scalar units fix every
section. Thus any orbit has dimension at most m^2 ell-1, whereas
the section space has dimension m^2 h_0 w_0. Also

    ell<=h_0+w_0.                                         (10)

If w_0>=2, h_0>=2w_0 gives h_0 w_0>h_0+w_0, so no orbit
can be open. If w_0=1 and ell=h_0+1, the t-action on J_0 is
one Jordan block. Its only one-dimensional submodule is W_0,
and its quotient H_0 is again one Jordan block. This would give
dim Hom(W_0,H_0)=1, contradicting the two independent injections.
Therefore ell<=h_0 in this case, which again makes the orbit
dimension strictly less than m^2 h_0. This excludes open orbits
whenever W is nonzero.

Now suppose E is a finite product of such matrix algebras. Its
central idempotents split (1) into sequences indexed by the factors.
Projection of a section onto any diagonal factor is an equivariant,
surjective affine projection onto that factor's section space.
The image of an open orbit would be an open orbit there: affine
projections are open, and equivariance identifies the image orbit.
At least one factor has nonzero W-component, and the preceding
argument rules out an open orbit in that factor. This proves the
product assertion.

## A flat Hom pencil forces the cubic contribution to be nonzero

Write E_i,X_i,Y_i,Z_i for the maps on L assigned to e_i,x_i,y_i,v_i,
respectively, and compose linear maps rightmost first. Suppose that
both x_1-coefficient maps of the cubic relations vanish:

    Y_3 Y_2+2 X_3 X_2=0,
    Y_3 X_2+3 X_3 Y_2=0                     on L_2.        (11)

Then every triple (a,0,0), with a in L_2, belongs to H: the
inverse relations vanish on such a triple, and (11) gives the two
cubic conditions. Let t:H->L_2 be the first e-arrow of the lift
and define F(a)=t(a,0,0). The commuting-square relations give

    X_2 F=E_2,       Y_2 F=Z_2 F=0.                        (12)

For a scalar parameter tau put

    W_tau=ker(X_2-tau E_2) intersect ker Y_2 intersect ker Z_2.

On the open neighborhood of zero where 1-tau F is invertible,
equation (12) gives

    [X_2-tau E_2;Y_2;Z_2]=[X_2;Y_2;Z_2](1-tau F),
    W_tau=(1-tau F)^(-1) W.                                (13)

Every W_tau is E-stable, since an endomorphism of L commutes with
all arrow maps. Transport its E-action back to W by 1-tau F. For
a in E this gives a regular family of representations

    rho_tau(a)=(1-tau F)a_2(1-tau F)^(-1)|_W
              =rho(a)+tau(a_2 F-F a_2)|_W+O(tau^2)
              =rho(a)+tau d_x(a)+O(tau^2).                  (14)

For fixed a, each rho_tau(a) is conjugate to the restriction of
the fixed operator a_2 to an invariant subspace of L_2. Its
characteristic polynomial can take only finitely many values:
its eigenvalues come from those of a_2, with bounded integer
multiplicities. Those coefficients are regular functions of tau
on an irreducible open subset of the affine line, so they are
constant. In particular trace rho_tau(a) is constant. Equation
(14) therefore forces trace d_x(a)=0 for every a in E.

This contradicts the nonzero trace form forced by an open brick
with w>0. Hence (11) cannot hold for a receiving open upper label.
In particular U_4 cannot be zero. The previous bounds h>=2w>0
and rank(E_2|_W)>0 also make U_1,U_2,U_3 nonzero. Every receiving
canonical upper label is therefore sincere. This assertion is
about labels receiving V, not necessarily every upper label.

## The abstract endomorphism problem still has open orbits

The new restrictions cannot be replaced by a general prohibition
using only finite-dimensional E and W^2 embedded in H. Let

    E=k<p,q>/(all words of length 3),       J=D E,
    W=soc_E J,                            H=J/W.

Then dim E=7, dim W=1 and dim H=6. The E-action on D E is
(a phi)(b)=phi(ba). The socle of H has dimension two, dual to
rad E/(rad E)^2, so it contains two independent copies of W.

A section of J->H is the same as a hyperplane complementing W.
Under D J=E, such hyperplanes are kernels of the functionals
phi |-> phi(c), where c is a unit. Normalizing the augmentation
of c to one identifies these hyperplanes with 1+rad E.
Multiplication by E^x acts transitively on them; the stabilizer
of any one is k^x. Thus the entire six-dimensional section space
is one open orbit, with scalar stabilizer, and dim E=1+hw.

This is an elementary abstract model of (1), not a C-module L
or an A-module U. No realization satisfying the localized algebra's
relations has been constructed. It shows that the remaining task
must use those relations or other canonical-pair conditions; finite
endomorphism algebras and two natural injections alone are insufficient.

## Canonical implications

A bicompact completion with B below must have an upper label receiving
V. Its tail now needs an indecomposable nonbrick summand and must pass
the trace and self-extension tests (3)--(4), as well as the earlier
strict rank bound and section-orbit equality. Direct sums of bricks
and all tails with endomorphism algebra a product of matrix truncated-
polynomial rings are excluded in all dimensions. For w=1 there must
be at least two radical generators at the summand supporting W.

The flat Hom pencil further requires a nonzero coefficient map in
(11), so the receiving label must be sincere. The actual cubic
constraints cannot be removed from the remaining orbit problem.

The remaining endomorphism algebras are not ruled out. The abstract
model identifies a genuine limit of an argument using only the affine
group action. No full conjecture is settled, and the free-choice
campaign remains active. This construction-specific reduction adds
no new entry to the general claim catalog.
