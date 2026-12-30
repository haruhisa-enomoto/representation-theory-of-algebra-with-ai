# Finite recognition of projective corner pullbacks and their periodic lifts

Date: 2026-10-21T08:33:39+09:00
Agent: `/root/tensor_goodness`.
Status: `proved/agent`; not independently audited or owner-checked.

This is a bounded continuation of relative coinduction transport. It gives
a finite test identifying when a prescribed complete resolving category is
the pullback of the projectives of a corner. In that case both counting
and finite periodic ascent follow. The corner need not be self-injective,
and only one of its two restriction bimodules is required to be projective.

Input: the finite relative Ext theorem and periodic closure construction
in the [relative transport note](2026-10-21-082422-relative-coinduction-and-periodic-transport.md),
with their stated provenance. Its core-count
formula uses the established exact Grothendieck-rank theorem. No input
is independently audited here.

All modules are finite left modules over Artin algebras over a fixed
commutative Artin base R. The proof uses neither field splitting nor a
perfect residue-field hypothesis.

## 1. The endpoint transport and explicit simple approximations

Let A be an Artin algebra and e an idempotent. Put

    B=eAe,       F=e(-),       J=Hom_B(eA,-).

Assume that eA is projective as a left B-module. There is no assumption
on the right B-module Ae. Define

    C_e={X in mod A : eX is projective over B}.

Apply relative Ext transport to the endpoint pair (proj B,mod B).
Its hypothesis is precisely Ext_B^1(eA,mod B)=0, which is equivalent
to the assumed projectivity. We obtain a finite complete hereditary
pair (C_e,V_e), where

    V_e=add(J(mod B) * inj A).                          (1)

Here the star denotes modules W occurring in short exact sequences
0->J(N)->W->I->0 with I injective. These extensions are not assumed
to split. The exact functor J is fully faithful, with FJ=id.

For each simple A-module S, choose a projective cover

    0 -> K_S -> P_S --p_S--> eS -> 0

over B. If eS=0, take P_S=K_S=0. Let eta_S:S->J(eS) be the
coinduction unit and form the finite pullback

    Y_S = S times_{J(eS)} J(P_S).

Exactness of J gives

    0 -> J(K_S) -> Y_S -> S -> 0,      eY_S ~= P_S.    (2)

Thus (2) is a special C_e-precover. In particular, if eS=0, then
Y_S=S. No minimality of this A-precover is required.

Set Y=direct-sum_S Y_S, with one representative of each simple type.
For an object G, Filt(add G) means finite successive extensions with
factors in add G. The outer add below includes direct summands.

**Finite generation statement.** If rad(A)^ell=0, then

    C_e=add Filt_ell(add Y),                            (3)

where Filt_ell allows at most ell factors, and zero factors are allowed.

**Proof.** A finite semisimple module has a special precover obtained
by summing the finitely many sequences (2) with the required
multiplicities. Its middle term belongs to add Y.

We use the finite hereditary horseshoe for special precovers. Given
0->L->M->N->0 and special precovers C_L->L and C_N->N with respective
kernels V_L,V_N, pull back M->N along C_N->N. The resulting extension
of C_N by L lifts to an extension of C_N by C_L, since

    Ext_A^2(C_N,V_L)=0.

The lift gives a diagram with a special precover C_M->M and exact rows

    0 -> C_L -> C_M -> C_N -> 0,
    0 -> V_L -> V_M -> V_N -> 0.

For completeness, the extension lift is the surjectivity of
Ext_A^1(C_N,C_L)->Ext_A^1(C_N,L) in the long exact sequence for
0->V_L->C_L->L->0. The resulting map of extensions has kernel V_L;
composing with the pullback map onto M gives kernel V_M in the second
displayed row. Extension closure puts C_M in C_e and V_M in V_e.
All terms remain finite.

Apply this construction to the at most ell semisimple radical layers
of a finite module M. Its special C_e-precover has middle term in
Filt_ell(add Y). If M itself belongs to C_e, this precover splits,
so M belongs to the right side of (3). The converse follows from
Y_S in C_e and extension and summand closure of C_e. This proves (3).

## 2. Recognition by finitely many modules

Let (C,V) be a prescribed finite complete hereditary cotorsion pair
over A. Fix a finite extension generator G with

    C=add Filt(add G).

Such a generator is available from the finite completeness certificate;
its existence is an input, not an additional approximation hypothesis.
Use the fixed e, projectivity assumption, and modules Y_S of Section 1.

**Recognition theorem.** The following are equivalent:

    (a) C=C_e;
    (b) eG is projective over B and every Y_S belongs to C.      (4)

Indeed, if (a) holds, both assertions in (b) follow directly from
G in C and eY_S=P_S. Conversely, projectivity of eG and exactness
of restriction put every object of C in C_e: extensions of finite
projectives split, and projectivity is preserved by sums and summands.
Membership of every Y_S in C and (3) give C_e subset C. This proves
both directions of (4). The finite module tests are membership tests;
no general algorithm deciding membership in an arbitrary C is claimed.

When these conditions hold, V=V_e by the cotorsion equality. If add T
is the prescribed core, relative Ext transport gives directly

    |T| = s(B) + (s(A)-s(B)) = s(A).                   (5)

Thus this recognition criterion proves PIC for the prescribed pair;
it does not need a periodic argument to obtain the count.

The assumptions do not say that the corner functor sends ambient
injectives to projectives. That would involve Ae as a right B-module
and is deliberately absent. Accordingly neither V_e=add(J(mod B)
union inj A) nor T=DA is asserted in this generality.

## 3. An actual finite periodic lift

Let Lambda_R be the oriented two-cycle algebra with paths of length
two zero. Put G_A=A tensor_R Lambda_R and G_B=B tensor_R Lambda_R.
Their finite modules are finite two-periodic complexes. The endpoint

    (proj G_B,mod G_B)

is a finite complete hereditary pair. Its core consists of the disks
of finite projective B-modules. It is rotation-stable and its left
and right components lie respectively in proj B and mod B.

Because eA is projective over B, eG_A is projective as a left G_B-
module: it is the sum of the two induced disks of eA. Relative Ext
transport therefore gives an explicit finite complete hereditary
pair (L_e,N_e) over G_A with

    L_e={X : eX is projective over G_B},
    N_e=add(J_2(mod G_B) * inj G_A),                   (6)

where J_2 is componentwise coinduction J. The extension meaning of
the star is the same as in (1). Formula (6) is a finite construction:
one takes a finite projective cover of eX over G_B, applies J_2,
and pulls back along the unit, exactly as in (2). Finite special
preenvelopes are then supplied by the finite injective pullback in
the relative Ext proof.

The periodic closure theorem identifies its core as precisely the
contractible complexes whose terms belong to the core of (C_e,V_e).
Under (4), this is the desired disk core add T. In particular this
is a finite goodness lift, not merely an all-module cotorsion pair.

There is also an explicit left interval:

    Psi(C_e) subset L_e subset dw(C_e).                (7)

For the first inclusion, exact restriction sends an acyclic complex
with cycles in C_e to an acyclic B-complex with projective cycles.
Its short exact cycle sequences split, so it is a contractible
complex of projectives, equivalently a projective G_B-module. The
second inclusion follows by taking components in (6).

The right class N_e has components in V_e. A general inclusion
Psi(V_e) subset N_e is not asserted here; it is not needed for
the count or finite disk-core ascent just proved. In the stronger
four-cycle coinduction situation that inclusion was proved separately.

## 4. Relation to the earlier support certificate and the remaining gap

The [earlier four-cycle rescue](2026-10-21-080457-coinduced-periodic-rescue-and-large-density.md) has e=e_2+e_4 and B the radical-square-
zero two-cycle corner. Its resolving class is exactly C_e, so it
satisfies (4). That same fixed pair fails every finite-window support
certificate in claim 41, as established in the [canonical-failure
note](2026-10-21-075058-four-cycle-canonical-failure-and-finite-support-gluing.md). Hence the recognition condition here is not subsumed by that
certificate. This comparison uses those completed constructions as
inputs; it is not a fresh audit of the four-cycle witness.

The present result generalizes that corner mechanism by removing
self-injectivity of B and projectivity of Ae as a right B-module.
It gives a finite way to verify equality of a prescribed resolving
class with the transported class, rather than assuming equality
without a test. It includes the endpoints e=1, C=proj A, and e=0,
C=mod A, with the zero corner understood in the usual zero-category
sense.

No argument shows that every complete resolving class is C_e for
such a corner, or can be changed to one while preserving its core.
Distinct-corner or triangular gluing has not supplied that missing
step. The construction establishes a precise sufficient family and
a finite recognition test; the general existence of a source lift
and full resolving PIC remain open.


## Canonical implications

Claim 39 gains a finite recognition criterion for pullbacks of projectives
along an exact corner restriction with exact coinduction. Recognized pairs
satisfy PIC directly and admit an actual finite periodic lift. Only the
left corner bimodule must be projective; no general lower right-interval
inclusion or universal corner realization is asserted.
