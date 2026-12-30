# Derived dual powers and the extremal homology defect

Date: 2026-09-10T11:10:54+09:00
Agent: /root; proofs by /root/fresh_nakayama_route and /root/fresh_arc_route
Status: proved/agent
Conventions: finite-dimensional k-algebras over any field; finite modules with sides displayed; cohomological complexes and k-duality D

Sections 1–4 were independently audited by /root/fresh_arc_route and
/root. Sections 5–7 were audited by /root. All internal shifts below
add the indicated integer to a module's internal degrees; derived
cohomological degrees are displayed separately.

## 1. The actual third power and its regular targets

Put W=DA with its standard A-bimodule actions

    (a phi b)(x)=phi(b x a).

Assume the full Tachikawa-I hypothesis

    Ext_A^i(W,A)=0 for every i>0.                     (TC1)

Finite duality identifies its dual with Tor_i^A(W,W). It also
identifies the latter with D Ext_(Aop)^i(W,A), so the right-sided
vanishing is automatic. These statements concern the canonical
bimodule W; no exchange of unrelated tensor factors is used.

Consequently the derived square is the actual finite bimodule

    W tensor_A^L W = N,    N=W tensor_A W.             (1)

Write E=Hom_A(W,A). Its bimodule action is

    (a f b)(phi)=f(phi a)b.

There is a natural bimodule isomorphism E=DN, determined by

    ell(phi tensor psi)=phi(f(psi)).                  (2)

Balance gives f(a psi)=a f(psi). The outer action
(a ell b)(phi tensor psi)=ell(b phi tensor psi a)
corresponds to f(psi a)b, verifying the displayed bimodule action.

Let T_3=W tensor_A^L W tensor_A^L W. Both associations in (1)
are legitimate, and the tensor-dual adjunction gives

    D T_3 = RHom_A(N,A)
          = RHom_(Aop)(N,A)
          = RHom_A(W,E).                              (3)

These are isomorphisms with the actual outer A-bimodule actions.
For the first, use T_3=W tensor_A^L N and DW=A. For the second,
use T_3=N tensor_A^L W and DW=A, now taking right-module Hom in
the first factor. For the third use the same association and DN=E.
The ordinary formulas are the two ways to curry a balanced
trilinear functional on W,W,W; bimodule projective resolutions
give the derived formulas without a finite-length assumption.

It follows that, for every i>=0,

    Tor_i^A(W,N) = Tor_i^A(N,W)
                 = D Ext_A^i(N,A)
                 = D Ext_(Aop)^i(N,A).                (4)

Thus T_3 is an ordinary module if and only if the canonical N is
semi-Gorenstein-projective on the left, and if and only if it is
semi-Gorenstein-projective on the right. This is the exact next
regular target. It is not the assertion that E is semi-Gorenstein-
projective with its ordinary right regular dual, and (TC1) itself
only supplies the analogous assertion for W.

No closure of the Ext-perpendicular under ordinary tensor products
has been proved. Formulas (3)–(4) isolate the genuine obstruction
modules for the third step; they do not make them zero.

### Enveloping-algebra form of the same obstruction

There is an additional realization retaining the full diagonal
bimodule action. Put Lambda=A tensor_k Aop. For an A-bimodule X,
the derived Nakayama functor of Lambda satisfies

    D Lambda tensor_Lambda^L X
       = W tensor_A^L X tensor_A^L W.                (5a)

For an explicit check, identify a functional in D Lambda with a
pair phi tensor psi in W tensor_k W by

    ell(x tensor y^op)=psi(x)phi(y).

Its right Lambda action is

    (phi tensor psi)(a tensor b^op)=b phi tensor psi a.

The balanced tensor map for (5a) sends

    (phi tensor psi) tensor p -> psi tensor p tensor phi.

The displayed right action balances to a p b in the middle, so
the order of the two outer factors is fixed by the actual actions.
The commuting left Lambda action becomes the ordinary outer
A-bimodule action on the resulting threefold tensor.

To derive the formula, resolve X by a bounded-above complex of finite Lambda-projectives P_i.
Such a term is a summand of copies of A tensor_k A with its outer
actions. The first tensor W tensor_A P_i is still projective on
the right over A. Thus P_* computes the first derived tensor and
the resulting bounded-above complex computes the second one;
there is no omitted second flatness condition.

Taking X=W gives, without even needing (TC1),

    T_3 = nu_Lambda^L(W),
    D T_3 = RHom_Lambda(W,Lambda).                   (5b)

Taking X=A similarly identifies T_2 with nu_Lambda^L(A).
Consequently (3) can also be read as a regular-Ext identification
for the actual finite diagonal bimodule W over the enveloping
algebra, with the usual right-Lambda interpretation of its dual.

The earlier audited tensor-opposite argument makes (TC1) for A
equivalent to (TC1) for Lambda. The latter controls the injective
cogenerator D Lambda=W tensor_k W, however, not its diagonal
bimodule W. It therefore does not supply the vanishing in (5b).
This distinction is not a generic-model obstruction: both modules
and their different actions are canonical for the original A.

## 2. Euler series for the genuine derived powers

Now assume A is nonnegatively graded with A_0=k. Write

    h(t)=H_A(t),   L=deg h,   f(t)=h(t^-1),
    h_rev(t)=t^L h(t^-1),
    T_n=W tensor_A^L ... tensor_A^L W   (n factors).

The normalized multibar complex computes T_n. Its total homological
degree p terms have n factors W and a total of p factors J=A_+,
with the latter distributed among n-1 bar strings. All remaining
tensors in this model are over k. Since W starts in degree -L
and J starts in positive degree, these terms have minimum internal
degree at least p-nL. They are finite-dimensional for every p.
Each fixed internal degree therefore sees only finitely many terms.

Its completed homology Euler series is consequently well defined
and equals

    sum_(i>=0) (-1)^i H_(H^-i T_n)(t)
       = f(t)^n / h(t)^(n-1)
       = t^(-nL) h_rev(t)^n / h(t)^(n-1).             (5)

Indeed each bar string contributes the geometric series
sum_p (-1)^p (h(t)-1)^p=1/h(t). This is a coefficientwise
calculation justified by positive internal degrees. It does not
evaluate an infinite alternating sum of dimensions at t=1.

In particular, if h(t)^(n-1) does not divide h_rev(t)^n in Q[t],
the right side of (5) is not a Laurent polynomial. It follows that
T_n has nonzero cohomology in arbitrarily negative cohomological
degrees. If only finitely many cohomology groups were nonzero,
their finite-dimensional graded Hilbert polynomials would make
the left side a Laurent polynomial, a contradiction.

This implication does not have a converse: infinitely many
cohomology groups can cancel in a Laurent-polynomial Euler series.

## 3. A precise third-power obstruction under full TC1

Continue to assume (TC1). The [extremal-degree theorem](2026-09-09-213938-the-extremal-hilbert-restriction-and-a-canonical-two-cycle.md) proves
that the highest coefficient of h is one. Both h and h_rev are
therefore monic polynomials with constant coefficient one. The
ordinary square has Hilbert series f^2/h, so

    h divides h_rev^2.                               (6)

If the stronger divisibility

    h^2 divides h_rev^3                              (7)

fails, (5) with n=3 and (4) prove that the canonical finite
bimodule N=W tensor_A W has nonzero Ext_A^i(N,A), and also
nonzero Ext_(Aop)^i(N,A), for arbitrarily large i. Equivalently,
the actual Tor modules Tor_i^A(W,N) are nonzero for arbitrarily
large i. Thus under this explicit Hilbert condition the third
step cannot propagate, despite the full two-sided vanishing for
the original W.

This is a conditional assertion about actual modules of a
hypothetical TC1 algebra. No algebra satisfying (TC1) and failing
(7) is constructed, and no first nonzero homological index is
specified. It does not refute TC1.

For an elementary polynomial check that (6) alone is weaker than
(7), take p(t)=1+t+t^3 and p_rev(t)=1+t^2+t^3, and set

    h=p^2 p_rev,    h_rev=p p_rev^2.

These are positive-coefficient monic polynomials. The two cubics
are distinct irreducibles over Q and are coprime. Then
h_rev^2/h=p_rev^3 is a polynomial, while
h_rev^3/h^2=p_rev^4/p is not. This is solely a polynomial test;
it is not claimed to be the Hilbert data of a constructed TC1
algebra, or to satisfy every other necessary module constraint.

## 4. Unbounded ordinary powers would force palindromicity

Factor h into monic irreducibles over Q. Since h is monic with
integer coefficients and constant one, all irreducible factors
may be taken in Z[t], with constant coefficient +1 or -1. Let
p^vee denote the normalized monic reciprocal of p. Equation (6)
ensures that every factor p occurs together with p^vee.

If h is not palindromic, choose an asymmetric reciprocal pair
whose multiplicities in h are a>b>0. In the rational function
in (5), the multiplicity at the factor with multiplicity a is

    n b-(n-1)a = a-n(a-b).

It is negative as soon as

    n > a/(a-b).

Equation (6) gives a<=2b, so the first such n is at least three.
It is at most a+1, and a<=L. Thus some integer

    3 <= n <= L+1                                   (8)

has T_n unbounded in negative cohomological degree. This conclusion
does not require that any of the intermediate powers were ordinary:
the multibar formula computes the genuine T_n throughout.

Consequently, if T_n is concentrated in degree zero for unbounded
values of n, then h=h_rev. More strongly, concentration for every
n through L+1 would already force that equality. No assertion
propagating concentration from n=2 to these higher powers has been
proved. Palindromicity itself would not imply self-injectivity:
HI101 already supplies canonical non-self-injective examples with
palindromic Hilbert series and nonzero positive regular Ext.

## 5. What full Tor vanishing actually does to the first homology layer

Use the actual graded-local TC1 notation: A_0=k, L=maxdeg A,
Q=DA[L], and nonzero degree-zero extremal maps u:A->Q and v:Q->A.
In the hypothetical nonselfinjective case, uv=vu=0 and the periodic
cochain complex

    P^(2j)=A, P^(2j+1)=Q, d^(2j)=u, d^(2j+1)=v

has nonzero homology. Its terms are supported internally in [0,L].
Let d be the smallest internal degree in which either homology parity
is nonzero. The extremal one-dimensional pieces show d>=1.

Regard Q also as its natural right A-module. Under the FULL hypothesis

    Tor_i^A(Q,Q)=0 for every i>0,                       (D1)

there are natural vector-space isomorphisms, for every cohomological j,

    H^j(Q tensor_A P)_d = H^j(P)_d,                    (D2)

and Q tensor_A P has no homology in internal degrees below d.
The tensor complex in (D2) is the ordinary alternating complex with
terms Q and Q tensor_A Q and maps Q tensor u and Q tensor v.

Here is a coefficientwise justification retaining the unbounded
two-periodic cohomological direction. Choose a minimal graded right
projective resolution F_p->Q. Its generators have internal degree at
least p. In the total complex F tensor_A P, a fixed internal degree h
uses only p<=h, since P has no negative internal degrees. Thus its
filtrations are finite in every internal coefficient and total
cohomological degree. There is no infinite-product or convergence
assumption hidden in this totalization.

The termwise-Tor spectral sequence collapses by (D1) and projectivity
of the other term A, identifying the total complex with Q tensor_A P.
The homology-first spectral sequence has terms

    Tor_p^A(Q,H^j(P)), with total cohomological degree j-p.

The module H^j(P) has no internal degree below d, so this Tor group
has no degree below d+p. At degree d only p=0 survives, and

    (Q tensor_A H^j(P))_d
       =Q_0 tensor_k H^j(P)_d=H^j(P)_d.

This proves (D2) and the vanishing below d. The exact lowest defect
therefore SURVIVES the derived tensor operation. It appears in
ordinary homology of the new complex, not as a positive Tor group
between the original two injectives.

Dualizing makes the same distinction for the regular target. Since
DQ=A[-L], there is an actual complex identity

    D(Q tensor_A P)=Hom_A(P,A)[-L]

where the bracket here is an internal shift, and duality reverses the
cohomological direction. Consequently (D2) gives

    H^(-j)(Hom_A(P,A))_(L-d)=D(H^j(P)_d).              (D3)

This is homology of Hom_A(P,A). It is not Ext_A^{>0}(Q,A), and the
full vanishing premise does not say that Hom_A(P,A) is exact when P
itself is not exact. Conflating these two groups would manufacture
a contradiction which the displayed spectral sequences do not give.

## 6. A canonical fixed-dimensional family with arbitrary internal separation

The following regrading of the existing HI101 fixture tests precisely
the lowest-degree inference. Let

    B=k<x,y>/(x^2,y^2,yx),   deg x=a>0, deg y=b>0,
    l=a+b,  Q_B=DB[l].

The algebra still has basis 1,x,y,w=xy and dimension four. Let S=k,
and let M_x be the length-two module B/By, with generator in degree
zero and nonzero x-action. The actual homogeneous syzygies are

    Omega Q_B = S[a] direct_sum S[2a] direct_sum M_x[l],
    Omega S   = S[a] direct_sum M_x[b],
    Omega M_x = M_x[b].                               (D4)

For the first line, use the cover Bp direct_sum Bq->Q_B sending
p to w^* and q to y^*, with degrees 0,a. Its kernel is generated by
xp, xq and yq-wp. The first two are simple in degrees a,2a; the last
generates M_x[l], since x(yq-wp)=wq. The other two lines follow from
rad B=kx direct_sum By and By=M_x[b].

Writing E_1(N)=H_(Ext_B^1(N,B)), the elementary covers give

    E_1(S)   =1+t^a+t^(a-b),
    E_1(M_x) =t^a+t^(a-b),
    E_1(Q_B) =1+t^(-a)+t^(-b).                        (D5)

For example Hom_B(S,B) has series t^a+t^l, Hom_B(M_x,B) has
t^a+t^b+t^l, and Hom_B(Q_B,B) has

    h_B(t)=1+t^a+t^b+t^l.

Apply Hom(-,B) to each cover in (D4), subtract the Hom series of the
projective and add the Hom series of the quotient. This gives (D5)
without an Euler-only assumption. The last equality for Hom follows
also from the four actual maps in HI101, whose shifted degrees are
0,a,b,l.

Set m=min(a,b). From (D4)--(D5), for every n>=1,

    maxdeg Ext_B^n(S,B) <= a-(n-1)m,
    maxdeg Ext_B^n(M_x,B) = a-(n-1)b.

For n>=2 the first line of (D4) therefore gives

    maxdeg Ext_B^n(Q_B,B) <= -(n-2)m <= 0.

Equation (D5) gives the same upper bound zero at n=1. Finite graded
duality identifies

    D Tor_i^B(Q_B,Q_B)=Ext_B^i(Q_B,B)[-l].

Hence ALL positive self-Tor of Q_B is supported in internal degrees
at least l. The first group is explicitly

    H_(Tor_1^B(Q_B,Q_B))=t^l(1+t^a+t^b),              (D6)

so the lower bound l is attained, in dimension one there. The ordinary
tensor Q_B tensor_B Q_B has basis

    w^* tensor w^*,  w^* tensor y^*,
    x^* tensor w^*,  x^* tensor y^*,

with shifted degrees 0,a,b,l. Its Hilbert series is h_B(t).

Now take the single sixteen-dimensional algebra

    A=B tensor_k B,   Q_A=DA[2l]=Q_B tensor_k Q_B,

with the indicated total grading. Its actual extremal maps are the
tensor products of those for B. The image-degree polynomials for B are

    r_u(t)=1+t^b+t^l,    r_v(t)=t^a.

Since h_B=r_u+r_v, the two homology parities of the extremal periodic
complex for A each have polynomial

    h_B(t)^2-r_u(t)^2-r_v(t)^2
       =2t^a+2t^l+2t^(a+l).                           (D7)

The coefficients count vector-space dimensions in every characteristic.
They are not coefficients of an alternating operator which disappear
in characteristic two. The first homology degree is exactly a.

The Tor Kunneth decomposition and the degree-zero ordinary tensor
piece just computed show, for EVERY i>0,

    Tor_i^A(Q_A,Q_A)_h=0 for h<l.                     (D8)

Indeed each summand with positive homological degree has a positive-Tor
factor supported in degrees >=l, while its other factor is supported
in nonnegative degrees. Tor_1 at degree l has dimension two.

The canonical necessary Hom identity is retained exactly:

    H_(Hom_A(DA,A))(t)=t^(2l) h_B(t)^2
                     =H_A(t)^2/H_A(t^-1).

In particular the minimum extremal Hom space is one-dimensional.
The actual ranks remain rank u=9 and rank v=1. Taking a=1 and letting
b grow gives first periodic homology in degree one but zero positive
self-Tor in EVERY internal degree below b+1, in all homological degrees,
on the same underlying sixteen-dimensional algebra.

This is not a TC1 candidate: (D6) and Kunneth give nonzero positive Tor,
and dim Ext_A^1(DA,A)=24 regardless of the chosen grading. The example
does not refute a use of FULL Tor vanishing in every internal degree.
It excludes a detector confined to the first homology degree, or to a
grading-width-independent bounded range above it, even when retaining
the canonical DA, the exact extremal maps, and the Hom Hilbert identity.

## 7. Exact remaining mechanism gap

Under the full hypothetical assumptions the first defect persists as
in (D2)--(D3). To turn it into a contradiction one would need a new reason
for the ordinary tensor complex Q tensor_A P, or its regular dual, to
be exact. Termwise Tor vanishing does not provide that reason. Iterating
the tensor construction would require new control of Tor between Q and
Q tensor_A Q, which is not part of the original TC1 hypothesis.

The fixed-dimensional family (D7)--(D8) shows why inspecting only the
initial internal layers cannot supply the missing implication. No
bound involving the full grading width, no all-degree obstruction,
and no classical resolution is disproved by that family. The actual
strict rank defect has not been eliminated.

## Canonical implications

The actual third power is controlled by regular Ext of the finite
bimodule N=DA tensor_A DA on either side, or by regular Ext of the
diagonal bimodule DA over A tensor_k A^op. The Hilbert divisibility
criterion gives an exact conditional unboundedness theorem for these
obstruction groups. A nonpalindromic Hilbert series forces an unbounded
derived power of order at most L+1 under the full Tachikawa I hypothesis.

The [strict rank-defect theorem](2026-09-10-104126-relative-bar-and-uniform-strong-nakayama-detection.md),
section 6, supplies the nonzero extremal homology used in section 5.
Full self-Tor vanishing preserves its lowest internal degree as ordinary
tensor-complex homology; it does not identify that defect with positive
self-Tor. Section 6 excludes a detector in a bounded internal range
independent of the grading width, using one fixed underlying algebra.
The exact syzygies and tensor products give all-field symbolic proofs;
no bounded computational evidence is substituted for them.

The [claim catalog](../CLAIMS.md) records the actual derived-power
criterion separately from the extremal restrictions of claim 101.
Neither propagation of regular Ext vanishing to N nor a full classical
resolution is proved. No publication-novelty claim is made.
