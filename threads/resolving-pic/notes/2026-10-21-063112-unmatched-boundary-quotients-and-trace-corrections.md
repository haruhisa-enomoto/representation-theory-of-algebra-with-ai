# Unmatched boundary quotients and the terms lost by ordinary trace

Date: 2026-10-21T06:31:12+09:00
Agent: /root/ar_boundary; integrated by /root

Status: `proved/agent`; not independently audited or owner-checked.
Scope: the main example works over every field. The rational trace-pole
calculation in the appendix is over the rationals.
No counting conjecture is resolved or refuted here.

This is a direct symbolic construction, not a computational census. No QPA
operation, numerical experiment, or data artifact is used. The finite-corner
and unmatched-boundary definitions are inputs from
[the supporting note](2026-10-21-021314-finite-corner-regular-ext-and-ar-errors.md).

## The specific obstruction

Deleting the common projective-injective vertices from the finite boundary
algebra need not preserve derived morphisms. More specifically, derived
base change of a simple at an unmatched injective vertex can acquire
positive Tor at a matched projective vertex. Deleting the matched pair as
well can replace that correction by an odd-degree term at the unmatched
projective vertex.

This happens in a hereditary module category of type A3. The first quotient
algebra is hereditary, the final unmatched quotient is semisimple, and the
original simple has a finite projective resolution. Thus the issue does not
come from singular Cartan matrices or summation of infinite resolutions.

## The exact category and its boundary labels

Let E be the category of finite-dimensional representations over a field k
of the quiver

    1 -> 2 -> 3.

Equivalently choose a path-algebra convention for which these are left
modules. Write `ab...c` for the interval representation supported at the
consecutive vertices a through c, with identity arrow maps. Its top is a
and its socle is c. The six indecomposables are

    1, 2, 3, 12, 23, 123.

For intervals the Hom formula is

    dim_k Hom([a,b],[c,d]) = 1 if c <= a <= d <= b,
                            0 otherwise.                    (1)

It follows either by imposing commutativity at the two endpoints of the
overlap, or directly by propagating the common scalar along the overlap.

The projectives are 123, 23, 3 and the injectives are 1, 12, 123. Put

    G=123 direct-sum 23 direct-sum 3 direct-sum 1 direct-sum 12,
    Gamma=End_E(G)^op.

The common projective-injective is 123. The AR sequences ending at the
three nonprojectives are

    0 -> 2  -> 12           -> 1  -> 0,
    0 -> 23 -> 123 plus 2   -> 12 -> 0,
    0 -> 3  -> 23           -> 2  -> 0.                     (2)

Here the maps are the natural inclusions and quotients; in the middle
sequence choose opposite signs for the two maps into 12. Exactness is
checked at each quiver vertex. Formula (1) also proves the right almost
split property: every nonisomorphism from one of the six indecomposables
to the displayed endpoint factors through the indicated middle term.
None of the middle-term summands can be removed, so the maps are right
minimal. These nonsplit exact sequences are therefore AR sequences.

Consequently tau(1)=2, tau(12)=23 and tau(2)=3. In the notation of the
finite-corner note, the sole matched pair is

    (projective 23, injective 12),

and the unmatched sets are

    U_P={3},                 U_I={1}.                       (3)

The category E has p=i=3. In particular this example satisfies PIC.

## A minimal resolution of the unmatched injective simple

For X in add G write H_X=Hom_E(G,X), a left Gamma-projective, and let L_X
be its simple top. Let N=Hom_E(G,2). Evaluation of the first and third
sequences in (2) gives exact sequences

    0 -> N   -> H_12 -> H_1 -> L_1 -> 0,
    0 -> H_3 -> H_23 -> N   -> 0.                            (4)

For completeness these are exact without an appeal to defect theory.
Use the order (123,23,3,1,12) for evaluations. The nonzero evaluations
of H_12 are at 123,23,12, and those of H_1 are at 123,1,12.
The quotient map 12 -> 1 induces an isomorphism at 123 and 12,
has kernel k at 23, and has cokernel k at 1. Meanwhile N is nonzero
only at 23, where its value is k. Thus N is the simple L_23.
Finally H_23 is nonzero exactly at 23 and 3, and H_3 exactly at 3;
the inclusion 3 -> 23 identifies the latter evaluation. This proves
both statements in (4), including their Gamma-module structures.

Splicing gives

    0 -> H_3 -> H_23 -> H_12 -> H_1 -> L_1 -> 0.              (5)

The map H_23 -> H_12 comes from the map 23 -> 12 with image 2.
Crucially this map also factors as

    23 -> 123 -> 12.                                        (6)

All the maps between projectives in (5) come from nonisomorphisms
between distinct indecomposables. They therefore belong to the
radical of add G. Resolution (5) is minimal, so pd_Gamma L_1=3.
Applying Hom_Gamma(-,L_3), using

    Hom_Gamma(H_X,L_3)=e_X L_3,

also gives the precise cross-boundary group

    Ext_Gamma^3(L_1,L_3)=k.                                 (7)

## Deleting only the common boundary

Let e_X be the primitive idempotent labelled by X and put

    Gamma_bar=Gamma/Gamma e_123 Gamma.

The quotient of add G by maps factoring through 123 has four remaining
indecomposables. By (1), its only nonidentity morphisms are generated by

    3 -> 23,                 12 -> 1.                       (8)

Indeed 23 -> 12 is the only additional nonzero cross morphism before
taking the quotient, and (6) kills it. Neither arrow in (8) factors
through 123: Hom(123,23)=0 and Hom(12,123)=0. Thus Gamma_bar is a product
of two path algebras of type A2, with the appropriate opposite convention.
In particular it is hereditary.

Write H_bar_X=Gamma_bar tensor_Gamma H_X and L_bar_X for its vertex
simple. Tensor (5) termwise with Gamma_bar. The resulting complex in
homological degrees 3 through 0 is

    H_bar_3 -> H_bar_23 --0--> H_bar_12 -> H_bar_1.           (9)

The two nonzero maps are injective. Their cokernels are respectively
L_bar_23 and L_bar_1, as is immediate from the two components in (8).
Consequently

    Tor_0^Gamma(Gamma_bar,L_1)=L_bar_1,
    Tor_2^Gamma(Gamma_bar,L_1)=L_bar_23,
    Tor_n^Gamma(Gamma_bar,L_1)=0 for n != 0,2.                (10)

Derived base change has therefore carried a simple supported at the
unmatched injective vertex to a complex with an additional term at the
matched projective vertex. Support at the unmatched vertices is not
preserved by this operation.

The exact restriction from Gamma_bar-modules to Gamma-modules is not
fully faithful on derived categories. The objects L_bar_1 and L_bar_3
belong to different product factors of Gamma_bar, so their Ext groups
over Gamma_bar all vanish. Their restrictions have the nonzero group
(7) over Gamma. This explicitly identifies a derived morphism lost by
ordinary deletion of the common projective-injective.

## Deleting all the other boundary vertices

Consider the quotient supported exactly on the unmatched sets:

    Lambda=Gamma/Gamma(1-e_3-e_1)Gamma.

Formula (1) gives no maps between 3 and 1, so Lambda is k times k.
Each of the two separate error algebras from the finite-corner note is
likewise k. Tensor (5) with Lambda. The terms at 23 and 12 vanish,
leaving only L_3 in homological degree 3 and L_1 in degree 0.
Thus, in cohomological shift notation,

    Lambda tensor_Gamma^L L_1 = L_1 direct-sum L_3[3].        (11)

In particular the finite derived Euler class is

    [L_1] - [L_3] in K_0(Lambda),                            (12)

whereas ordinary tensor gives the module L_1 and hence class [L_1].
Over the semisimple algebra Lambda these are also the corresponding
Hattori--Stallings Euler traces, with [L_X] identified with [e_X].
They are different over every field. The coefficient of e_3 is nonzero
even in characteristic two.

Again restriction of quotient modules is not derived fully faithful:
Ext_Lambda^3(L_1,L_3)=0, in contrast with (7). Thus an ordinary functor
category supported on the two unmatched finite sets does not by itself
retain the finite-corner derived boundary data.

Equations (10)--(12) are the claimed obstruction. They do not show that
a derived or dg quotient invariant is impossible. In this example the
correction actually links the two unmatched vertices. What fails is
replacing that correction by ordinary support deletion or by the
ordinary trace of the surviving simple. No general bound, duality, or
nondegenerate pairing for these derived corrections has been proved.

## Appendix: both boundary tails do not ensure a regular Euler limit

This appendix records a separate diagnostic. All its boundary vertices
are common, so it cannot refute an invariant designed specifically for
the unmatched sets. The main example above supplies that missing
support-sensitive issue.

Work over k=Q. Let D=k e_1 plus k e_2 and let J be the D-bimodule with

    dim e_2 J e_1=2,    dim e_1 J e_2=1,
    dim e_2 J e_2=1,    dim e_1 J e_1=0.

Put B=D plus J with J squared zero. This specifies a six-dimensional
basic algebra without a path-orientation convention. Its indecomposable
left projectives P_a=B e_a satisfy

    top P_1=S_1,       rad P_1=S_2 squared,
    top P_2=S_2,       rad P_2=S_1 plus S_2.

The Cartan matrix and radical multiplicity matrix, with columns indexed
by projectives, are

    C = [[1,1],[2,2]],       R=C-Id=[[0,1],[2,1]].

Take the split exact category E=proj B. It is a finite-type dualizing
category and its exact projectives and injectives are the same two
objects P_1,P_2. The assertion about AR conflations is vacuous, since
every object is both projective and injective; the finite additive
category nevertheless has the usual boundary almost split maps.
All universal finite-boundary tail conditions hold, with every term
already in the boundary.

The functor category mod E identifies with mod B. For the sum of its
two simples, let v=(1,1)^t. Since J squared is zero, all syzygies are
semisimple and the multiplicity vector of the nth projective term in
its minimal projective resolution is R^n v. Thus its alternating
formal projective Betti series is

    F_P(z)=sum_(n>=0) (-z)^n R^n v
          =(Id+zR)^(-1)v
          =(1,1-2z)^t / ((1-z)(1+2z)).                    (13)

On the injective side the corresponding cosyzygy multiplicity matrix
is R^t. Indeed I_a=D(e_a B) has socle S_a, and its quotient by its
socle has the multiplicities in the ath column of C^t-Id. Therefore,
identifying the injective labels with the projective labels by the
Nakayama bijection P_a -> I_a, the analogous series is

    F_I(z)=(Id+zR^t)^(-1)v=v/(1+2z).                       (14)

Their difference is

    F_P(z)-F_I(z)=z(1,-1)^t / ((1-z)(1+2z)).               (15)

The Hattori--Stallings trace of the identity of B e_a is the class of
e_a in B/[B,B]. The further map to (B/J)/[B/J,B/J]=k squared sends
these classes to the two independent coordinate vectors. Hence (15)
has a nonzero pole at z=1 even after taking this finite semisimple
trace quotient; multiplying by (1-z) gives the limit (1,-1)^t/3.

The language of convergence needs care: (13) is initially a formal
power series, and analytically its radius of convergence is only 1/2.
It therefore does not possess an ordinary Abel limit at z=1 in the
first place. The stronger statement is that even its rational
continuation has a nonremovable pole there, while (14) is regular.
Thus the existence of both finite-boundary tails and nilpotence of
the radical do not justify a balanced infinite Euler-trace operation.
The equality of the two boundary counts, which is 2 here, is unaffected.

The appendix uses only explicitly computed minimal (co)resolutions and
the defining identity-projective trace. It supplies no new singular
Cartan count criterion. Its role is to delimit the proposed trace
regularization before one invokes it in the general AR count problem.

## Canonical implications

The unmatched AR boundary classes cannot be isolated by ordinary idempotent deletion while retaining their derived corrections, even when the resulting algebras are hereditary or semisimple. Claim 19 retains the derived correction terms; their two counts remain uncompared.
