# Relative coinduction, the complementary pair, and finite periodic transport

Date: 2026-10-21T08:24:22+09:00
Agent: `/root/tensor_goodness`.
Status: `proved/agent`; not independently audited or owner-checked.

The dual transport and the simultaneous compatibility test were developed
in response to `/root`'s proposal to combine relative induction and
coinduction. The complementary pair below completes the two-corner setup
constructed by `/root/nakayama_extension`. The periodic closure theorem is
a new construction here. It takes an existing finite periodic pair as an
input; it does not establish universal periodic ascent.

Inputs, used without an independent audit:

- [established input](2026-10-21-070234-tor-relative-corner-transport-and-defect-preserving-enlargement.md);
- [established input](2026-10-21-072632-transported-core-quotient-and-second-corner.md);
- [established input](2026-10-21-072632-two-corner-transversal-pairs.md);
- the good counterpart and exact Grothendieck-rank theorems recorded in
  claims 3--4 and 22.

All algebras are Artin algebras over a common commutative Artin base R.
All modules and approximations below are finite. D denotes Matlis duality
over R. No field or splitting hypothesis is imposed.

## 1. Coinduction needs Ext vanishing only on the right class

Let E be an Artin algebra, e an idempotent, B=eEe, and write

    F=e(-),                 J=Hom_B(eE,-).

F is exact and left adjoint to J, and the counit FJ -> id is an
isomorphism. Let (C_B,V_B) be a finite complete hereditary cotorsion
pair. Suppose

    Ext_B^1(eE,V)=0 for every V in V_B.                 (1)

Define

    C_E={X : eX belongs to C_B},
    R_E=C_E^perp_1.

**Theorem.** These form a finite complete hereditary cotorsion pair.
For all X in mod E, V in V_B, and n>=0,

    Ext_E^n(X,JV) ~= Ext_B^n(eX,V).                     (2)

Every finite X has a special C_E-precover with kernel JV for some
V in V_B. Moreover

    R_E=add(J(V_B) * inj E),                            (3)

where the star means extensions 0->JV->W->I->0 with I injective.

**Proof.** Coresolvingness of V_B and an injective coresolution inside
V_B turn (1) into Ext_B^n(eE,V)=0 for all n>0. J preserves injectives
because its left adjoint F is exact. Applying J to an injective
resolution of V therefore gives an injective E-resolution of JV.
Adjunction gives (2).

Choose a finite special precover

    0 -> V -> C -> eX -> 0.

Condition (1) makes its image under J short exact. Pull back the
epimorphism JC->J(eX) along the unit X->J(eX). This gives

    0 -> JV -> Y -> X -> 0,          eY ~= C.           (4)

The last identity follows by applying exact F and the adjunction
identities. Thus Y lies in C_E and JV lies in R_E by (2).

The inverse-image class C_E is closed under extensions, summands, and
kernels of epimorphisms. It contains every projective E-module P:
equation (2) implies Ext_B^1(eP,V)=0 for all V in V_B. Consequently
C_E is resolving, even when F does not send projective E-modules to
projective B-modules. Dimension shifting yields heredity.

For the other approximation, embed X into a finite injective I with
cokernel K, choose (4) for K, and pull it back along I->K. The resulting
module W fits into

    0 -> X -> W -> Y_K -> 0,
    0 -> JV_K -> W -> I -> 0.                           (5)

The second sequence puts W in R_E, so the first is a special
R_E-preenvelope. If X belongs to perp_1 R_E, (4) splits and X lies in
C_E. This proves the cotorsion equality and finite completeness.

Every module on the right side of (3) lies in R_E. If X lies in R_E,
its first sequence in (5) splits, so X is a summand of a module of the
form in the second sequence. This proves (3).

If add T_B is the old core and add T_E the new core, dualizing the
integral core-count theorem for relative Tor transport gives

    |T_E|=|T_B|+s(E)-s(B).                              (6)

The coinduced object J(T_B) belongs to the new core by (2) and FJ=id.
Since J is fully faithful, it contributes exactly |T_B| distinct
indecomposable types. The extra s(E)-s(B) core types need not be
ambient injectives; formula (3) is not asserted to split in general.

## 2. A natural enlargement and exact simultaneous compatibility

Let (C,V) be a finite complete hereditary pair over A, with core add T.
Set B=End_A(T)^op and H=Hom_A(T,-). Its good counterpart is

    Y=H(V),             Z=D Hom_A(C,T),
    Y intersect Z=add DT.

For N in V put E=End_A(T direct-sum N)^op and let e select T. Then

    eE ~= B direct-sum H(N) as left B-modules.

This belongs to Y, so Ext_B^1(eE,Z)=0. Section 1 applies to (Y,Z)
and produces an actual finite pair over E, with left class

    {X : eX belongs to Y}.

If q counts the new indecomposable summands of N outside add T, this
pair has s(E)=|T|+q and core count s(A)+q. It is the coinduction
counterpart of adjoining an object of C by relative Tor transport.
Only relative Ext vanishing is used; J need not be exact on all modules.

There is an exact obstruction to applying both constructions to the
same nontrivial enlargement over a self-injective base. Assume A is
self-injective and take T basic after a basic Morita replacement.
Then A belongs to add T, so T is both a generator and a cogenerator.
For any finite X put E_X=End_A(T direct-sum X)^op. Then

    Tor_1^B(E_X e,Y)=0 for all Y in Y  iff  X belongs to C,       (7)
    Ext_B^1(eE_X,Z)=0 for all Z in Z  iff  X belongs to V.        (8)

To prove (7), write E_X e=B direct-sum Hom_A(X,T) as right
B-modules and use Matlis duality:

    D Tor_1^B(Hom_A(X,T),Y)
       ~= Ext_B^1(Y,D Hom_A(X,T)).

Thus the condition says D Hom_A(X,T) belongs to Z. The functor
Hom_A(-,T) is fully faithful on all finite modules because T contains
an injective cogenerator as a summand. Since Z is exactly the image
D Hom_A(C,T), the condition is equivalent to X in C. Likewise (8)
says H(X) belongs to perp_1 Z=Y. The generator property of T makes
H fully faithful on all finite modules, giving X in V.

Consequently the two relative compatibility conditions hold on the
same enlargement exactly when X belongs to add T. This excludes
adding a new vertex while requiring both conditions at that same
T-corner. It says nothing against different corners, different pairs,
or triangular constructions with a separate compatibility mechanism.

## 3. The complementary pair over a self-injective base

Continue with A self-injective. Put p=s(A), i=|T|, and let f in B
select the summand A of T. Then

    fBf=A,       fB=T as a left A-module,
    Hom_A(fB,-)=H.

Since Ext_A^{>0}(T,V)=0, Section 1 applies to the original pair
(C,V), without a Nakayama twist. It gives a finite complete hereditary
pair (P,S) over B with

    P={W : fW belongs to C}=perp_1 Y,
    S=add(Y * inj B).                                  (9)

Its core contains H(T)=B and has 2i-p indecomposable types. This is
complementary to the established pair (Q,R), obtained by relative Tor
transport of the Nakayama-twisted pair:

    Q=add(proj B * Z),       R=Z^perp_1.

Write P0=Y intersect Z=add DT. By the self-injective counterpart
theorem P0 consists of p ambient projective-injective types.

**Proposition.** The new pair satisfies

    P intersect Y=proj B,
    Z intersect S=inj B,                                (10)
    Omega_B^(-1)(S) subset Y,                           (11)
    S-coresdim(X)=id_B(X) for X in Z.                   (12)

Here Omega^(-1) means the minimal ambient injective cosyzygy, and
both sides in (12) are allowed to be infinite.

For the first equality in (10), an object H(V0) of Y belongs to P
exactly when V0 belongs to C intersect V=add T. Its image is therefore
projective B. The reverse containment is immediate.

For the second equality, take X in Z intersect S and realize X as a
summand of E0 in an extension 0->Y0->E0->I->0. A special Z-preenvelope
of Y0 has the form

    0 -> Y0 -> T0 -> Y1 -> 0,

where Y1 lies in Y and T0 lies in P0. Push out Y0->E0 along Y0->T0.
The result has sequences

    0 -> E0 -> E1 -> Y1 -> 0,
    0 -> T0 -> E1 -> I -> 0.

Since T0 is ambient injective, E1 is injective. The projection E0->X
extends to E1 because Ext_B^1(Y1,X)=0. It splits the composite
X->E0->E1, so X is injective. Conversely all injectives lie in both
classes.

For S0 in S, take a special Z-preenvelope
0->S0->Z0->Y0->0. Since Y is contained in S and S is extension-closed,
Z0 belongs to Z intersect S and hence is injective. The minimal
injective cosyzygy of S0 is a summand of Y0, proving (11).

In a hereditary pair (P,S), a finite S-coresolution of length n
implies Ext_B^(n+1)(P,X)=0 by dimension shifting. This is equivalent
to the nth ambient injective cosyzygy of X belonging to S. Conversely,
that membership gives an S-coresolution of length n by truncating an
injective resolution. If X belongs to Z, all its ambient injective
cosyzygies belong to Z by coresolvingness. Their membership in S is
therefore equivalent to being injective, by (10). Hence
S-coresdim(X)<=n iff id_B(X)<=n, proving (12).

Restriction on the other intersection is explicit. With nu the
Nakayama autoequivalence of mod A,

    f(D Hom_A(C0,T)) ~= nu C0.

Thus P intersect Z is the image of C intersect nu^(-1)C under
D Hom_A(-,T). This is the dual orbit-intersection issue to
Y intersect R=H(V intersect nu V); approximation finiteness of these
intersections is not supplied by the existing pairs.

The condition S=Y is equivalent to i=p. In one direction S=Y puts
all injectives in Y intersect Z=P0, giving i<=p, while A in add T
gives p<=i. Conversely i=p makes the p injective summands of P0
exhaust all injectives, and extension closure of Y in (9) gives S=Y.
Thus replacing the actual right class S by Y in order to form an
adjacent cotorsion triple would already require the desired count.

There is a second elementary obstruction to applying an ordinary
Hovey compatibility theorem directly to the pairs (Y,Z) and (P,S):
their left classes intersect in proj B. If these two left classes
are nested, the smaller one must be proj B. Similarly, if their
right classes are nested, the smaller one must be inj B. This rules
out assuming the needed nesting in a non-extreme situation. It does
not rule out changing the pairs or obtaining a different finite
structure from their stable adjunctions.

In parallel, `/root/nakayama_extension` constructs the AR restrictions

    tau_B : Y/[proj B] -> R/[inj B],
    tau_B : P/[proj B] -> Z/[inj B]

as equivalences, and stronger adjunctions modulo P0, in
[the companion construction](2026-10-21-082422-core-quotient-adjoints-and-ar-rotation.md).
Those are that agent's independent constructions, cited here without
an audit. They provide additive localization data; an exact or Hovey
structure yielding a new finite periodic pair is not asserted by
either note.

## 4. Relative corner transports preserve existing finite periodic lifts

Let Lambda_R be the path algebra over R of the oriented two-cycle
modulo paths of length two. Modules over G_A=A tensor_R Lambda_R
are finite two-periodic complexes of A-modules. Write D_j(U) for a
contractible disk with component U, and Sigma for periodic shift.

Call a pair (L_A,N_A) of periodic classes compatible with (C_A,V_A)
in this section if all components of L_A-objects lie in C_A and all
components of N_A-objects lie in V_A. This is an explicit condition,
not an assertion about an arbitrary pair with the same core. The
usual right interval condition

    Psi(V_A) subset N_A subset dw(V_A)

implies it: disks of V_A belong to N_A and the disk Ext adjunction
forces components of L_A into C_A.

**Periodic transport theorem.** Suppose a corner E,e,B satisfies
the relative Tor hypothesis for (C_B,V_B), or the relative Ext
hypothesis (1), and let (C_E,R_E) be the corresponding finite pair.
Suppose there is a rotation-stable finite complete hereditary pair
(L_B,N_B) over G_B compatible with (C_B,V_B), whose core is exactly
the contractible complexes with terms in add T_B. Then the matching
relative transport through the corner G_B=eG_Ee constructs a
rotation-stable finite complete hereditary pair over G_E compatible
with (C_E,R_E), whose core is exactly the contractible complexes
with terms in add T_E.

For the Tor construction its right class is e^(-1)(N_B). If the
source also satisfies the displayed right interval condition, the
target satisfies

    Psi(R_E) subset e^(-1)(N_B) subset dw(R_E).         (13)

For the Ext construction its left class is e^(-1)(L_B). Compatibility
and the stated core conclusion hold; a lower inclusion Psi(R_E) in
the new right class is not asserted without a separate argument.

**Proof.** Periodic induction and coinduction act componentwise.
In particular, for finite periodic X,Y and each parity j,

    (Tor_n^(G_B)(G_E e,X))_j ~= Tor_n^B(Ee,X_j),
    (Ext_(G_B)^n(eG_E,Y))_j ~= Ext_B^n(eE,Y_j).         (14)

The second formula describes the components of the derived
coinduction module. To justify the first, take a projective G_B-
resolution of X; every component is a projective B-resolution of
X_j, and the component of induced terms is Ee tensor_B the
corresponding component. For the second, use an injective G_B-
resolution of Y. Its components are B-injective, since component
evaluation has an exact disk left adjoint, and coinduction is
componentwise Hom_B(eE,-).

The Tor condition holds on L_B by its component condition and (14).
The Ext condition holds on N_B for the same reason. The finite
relative transport theorem therefore applies to the actual pair
(L_B,N_B). Every object and construction stays finite. Restriction
commutes with Sigma, so the transported pair is rotation-stable.

In the Tor case, a target right object has components in R_E,
because its restricted components lie in V_B. Every disk D_j(V)
with V in R_E is in the target right class: its restriction is a
disk in N_B. The disk Ext adjunction then forces every component
of a target left object into C_E. In the Ext case, left objects have
components in C_E directly; all disks of C_E belong to the left
class, so right components belong to R_E. This proves compatibility
in both cases. The same disk adjunctions show that disks of C_E
and R_E belong to the respective classes.

Every target core object X now has components in add T_E. The
components are self-orthogonal, so all extensions between such
complexes are degreewise split and

    Ext_(G_E)^1(X,Y) ~= Hom_(K_2(E))(X,Sigma Y)

for core objects X,Y. Rotation stability puts Sigma^(-1)X in the
core. Taking Y=Sigma^(-1)X shows that the identity of X is zero in
the homotopy category. Thus X is contractible. Its cycle modules
are summands of its terms, hence lie in add T_E. Conversely every
disk of add T_E lies in both classes by the disk Ext adjunction.
This proves the exact core assertion.

Finally, for (13), restriction is exact on periodic complexes and
cycles. It sends an acyclic complex with cycles in R_E to one with
cycles in V_B, proving the lower inclusion. The upper inclusion
was already established in the compatibility proof.

The theorem is a finite closure mechanism requiring no global
flatness of Ee and no global exactness of J. It does not provide
the source periodic pair. In particular, applying it to the
counterpart pair of an arbitrary good T still requires a periodic
lift of that counterpart, which is part of the original unresolved
problem. Nor does the simultaneous compatibility obstruction in
Section 2 exclude a construction using different corners or new
pairs. No claim of general PIC or universal periodic ascent follows.


## Canonical implications

Claim 39 gains the finite relative Ext transport theorem and preservation
of existing compatible periodic lifts. Over a self-injective base, a single
endomorphism enlargement satisfies both counterpart compatibility conditions
exactly when no new summand is added outside the core. Claim 42 gains the
complementary finite pair (P,S), its core count, intersections and cosyzygy
control. These are actual finite constructions, but they require a source
periodic lift to transport one and do not establish universal ascent.
