# Relative Tor vanishing transports finite pairs and preserves their defect

Date: 2026-10-21T07:02:34+09:00
Agent: /root/tensor_goodness; integrated by /root.
Status: `proved/agent`; not independently audited or owner-checked.

This note develops the exact-adjoint pushout construction supplied by
`/root` in
[the exact-adjoint transport note](2026-10-21-064917-four-cycle-canonical-success-and-idempotent-transport.md).
The new points are that Tor vanishing on the given left class replaces
exactness of induction on all modules, that this hypothesis holds for a
natural finite endomorphism enlargement of any complete pair, and that
the enlargement preserves the numerical counting defect. The integral
Grothendieck-rank formula is an existing input from claim 22, specifically
[the exact Grothendieck-rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).
The good counterpart pair used below is also an established input, not
re-audited here.

All algebras are Artin algebras over a common commutative Artin base. All
modules, approximations, resolutions at each degree, and cotorsion-pair
completeness statements concern finite left modules. No splitting or
perfectness assumption on residue fields is made. An exact Grothendieck
group always uses the inherited short exact sequences.

## 1. Transport with Tor vanishing on the left class

Let E be an Artin algebra, let e be an idempotent, and put B=eEe. Write

    F=e(-):mod E -> mod B,
    L=Ee tensor_B -:mod B -> mod E.

F is exact, L is left adjoint to F, and the unit id -> FL is an
isomorphism. L need not be exact. Let (C_B,V_B) be a complete hereditary
cotorsion pair in mod B. Assume only

    Tor_1^B(Ee,C)=0 for every C in C_B.                    (1)

Define

    R={X in mod E : eX belongs to V_B},
    C_E=perp_1 R.

**Theorem.** (C_E,R) is a complete hereditary cotorsion pair in finite
E-modules. Every finite X has a finite special R-preenvelope whose
cokernel is L(C) for some C in C_B. Moreover,

    Ext_E^n(LC,Z) ~= Ext_B^n(C,eZ)

for C in C_B, Z in mod E, and every n>=0.

**Proof.** Since C_B is resolving, every ordinary B-syzygy of a C in
C_B again belongs to C_B. Dimension shifting in (1) gives

    Tor_n^B(Ee,C)=0 for all n>0 and C in C_B.              (2)

Induction sends projective B-modules to projective E-modules: a finite
projective is a summand of B^m, and its image is a summand of (Ee)^m.
Consequently, applying L to a projective resolution of C produces a
projective E-resolution of LC by (2). Degreewise adjunction gives

    Ext_E^n(LC,Z) ~= Ext_B^n(C,eZ).                       (3)

In particular LC is left Ext-orthogonal in every positive degree to R.

For X in mod E, choose a finite special preenvelope

    0 -> eX --u--> V -> C -> 0,

with V in V_B and C in C_B. The Tor hypothesis on C, rather than
flatness of Ee, gives an exact sequence

    0 -> L(eX) --Lu--> LV -> LC -> 0.

Push out its first map along the counit epsilon_X:L(eX)->X. This gives

    0 -> X -> Y -> LC -> 0.                              (4)

Applying exact F to the pushout identifies eY with V. Indeed,
F(epsilon_X) is an isomorphism by the adjunction identity and the
invertible unit. Thus Y belongs to R, and (3) makes (4) a finite special
R-preenvelope.

The class R is summand-closed, extension-closed, and closed under
cokernels of monomorphisms, by the corresponding properties of V_B and
the exactness of F. It also contains every injective E-module J. In fact
(3) gives

    Ext_B^1(C,eJ)=Ext_E^1(LC,J)=0

for every C in C_B, so eJ lies in V_B. This is the needed replacement
for the generally false assertion that F preserves injectives when L
is not exact. Hence R is coresolving.

Dimension shifting along injective coresolutions inside R now gives
Ext_E^{>0}(C_E,R)=0. It follows that C_E is resolving. If Z belongs to
C_E^perp_1, its sequence (4) splits; hence Z is a summand of Y and
belongs to R. Therefore R=C_E^perp_1.

For completeness on the other side, take a finite projective epimorphism
P->X with kernel K. Choose (4) for K and push out K->P along K->Y_K.
The pushout E_X fits into

    0 -> Y_K -> E_X -> X -> 0,
    0 -> P -> E_X -> LC_K -> 0.

Both P and LC_K belong to C_E, so E_X belongs to C_E. The first
sequence is a finite special C_E-precover. This proves the theorem.

No assumption that e(proj E) lies in V_B was used. Without that
additional assumption, the second sequence above need not split, and
the earlier formula C_E=add(proj E union L(C_B)) is not asserted.

## 2. An integral Grothendieck sequence for the right class

Set

    K=mod(E/EeE),
    q=s(E/EeE)=s(E)-s(B).

Here K is identified with the E-modules killed by e. The equality of
simple counts is the usual idempotent correspondence: simple E-modules
not killed by e correspond bijectively to simple eEe-modules, and the
remaining simple E-modules are exactly those of E/EeE.

Every object of K belongs to R. Exact restriction gives a homomorphism
F_*:K_0(R)->K_0(V_B). Inclusion of K gives i_*:G_0(K)->K_0(R).

**Proposition.** There is an integral short exact sequence

    0 -> G_0(E/EeE) --i_*--> K_0(R)
      --F_*--> K_0(V_B) -> 0.                            (5)

The first group is Z^q. In the present complete-pair setting all three
groups are finitely generated free abelian; hence (5) splits as a
sequence of abelian groups, without a preferred splitting.

**Proof.** The composite of i_* with K_0(R)->G_0(E) sends the simple
classes of E/EeE to the corresponding distinct simple E-classes.
They are linearly independent in G_0(E). Thus i_* is injective.

For V in V_B, LV belongs to R because eLV~=V. Although L need not be
exact on V_B, the assignment [V]->[LV] is additive modulo image i_*.
To see this, let

    0 -> V_1 -> V_2 -> V_3 -> 0

be a conflation in V_B. Right exactness gives

    0 -> K_0 -> LV_1 -> LV_2 -> LV_3 -> 0.

Applying e shows eK_0=0. If I is the image of LV_1->LV_2, then
eI~=V_1, so I belongs to R. The two short exact sequences through I
are conflations in R and give

    [LV_2]-[LV_1]-[LV_3]=-[K_0].                        (6)

The right side belongs to image i_*. We obtain a well-defined map

    lambda:K_0(V_B) -> K_0(R)/image i_*,
    lambda([V])=[LV] modulo image i_*.

The counit L(eX)->X for X in R has kernel and cokernel killed by e.
Its image belongs to R, since its e-image is eX. Taking the two
short exact sequences through that image gives

    [X]-[L(eX)]=[coker epsilon_X]-[ker epsilon_X].        (7)

Thus lambda and the map induced by F_* are inverse isomorphisms.
This proves exactness of (5), including surjectivity.

Claim 22 gives finite generation and torsion-freeness of K_0(R) and
K_0(V_B), since these are right classes of finite complete hereditary
pairs. The first group is the ordinary Grothendieck group of an Artin
module category and is free on its q simples. Freeness of the last
group gives the stated noncanonical splitting. No rationalization or
division-length weights enter (5).

The proof of (5) only uses that R is this inverse image, that its
inherited exact structure is available, and that L has the indicated
unit and right exactness. The preceding Tor theorem is what supplies
the finite complete pair needed for the rank consequences below.

## 3. Exactly q new core summands

Write add T_B=C_B intersect V_B and add T_E=C_E intersect R. A finite
core generator T_E exists by the established finite complete-pair
theorem. Applying claim 22 to the two pairs gives

    rank K_0(R)   = (s(E)+|T_E|)/2,
    rank K_0(V_B) = (s(B)+|T_B|)/2.

Taking ranks in (5) and using s(E)=s(B)+q yields

    |T_E|=|T_B|+q.                                      (8)

Equivalently,

    |T_E|-s(E)=|T_B|-s(B).                              (9)

Thus the corner transport preserves the counting defect. This holds
without flatness of Ee and without e(proj E) being contained in V_B.

There is also an object-level interpretation of (8). The objects
L(T_B) belong to the new core: (3) puts them in C_E and their
restrictions belong to V_B. The unit is an isomorphism, so L is fully
faithful. It preserves indecomposability and distinguishes the
indecomposable summands of a basic T_B. Consequently a basic generator
of the new core can be written

    T_E = L(T_B) direct-sum J,
    |J|=q,

after removing repeated summands, with no summand of J isomorphic to
a summand of L(T_B). This argument determines the exact number of
additional core summands, not their individual isomorphism types.

## 4. The hypothesis holds for a natural endomorphism enlargement

Start with any finite complete hereditary pair (C,V) over an Artin
algebra A, with core add T. Put

    B=End_A(T)^op,
    H=Hom_A(T,-):V -> mod B.

Use the established good counterpart pair (Y,Z) over B:

    Y=H(V),
    Z=DT tensor_A C,
    Y intersect Z=add DT.                               (10)

Here D is Matlis duality over the fixed Artin base. The number of
indecomposable summands of DT as a left B-module is s(A), as in the
existing counterpart theorem. Equivalently, its basic summands are
H(I_a), where I_a runs over the indecomposable injective A-modules.
This follows from the exact equivalence H on V, which contains the
injectives. In particular no split-field interpretation of D is used.

Fix any finite M in C. This includes the finite test module in the
minimal canonical periodic candidate. Put

    N=Hom_A(M,T),       U=T direct-sum M,
    E=End_A(U)^op.

N is a right B-module: if b=r^op for r in End_A(T), define n b=r n.
The left B-action on H(V) is b g=g r. Composition therefore gives a
balanced natural map

    N tensor_B H(V) -> Hom_A(M,V),
    n tensor g |-> g n.                                 (11)

**Lemma.** For every V in V, (11) is an isomorphism, and

    Tor_i^B(N,H(V))=0 for every i>0.                     (12)

**Proof.** Every V in V admits an epimorphism T_0->V with T_0 in
add T and kernel again in V. Indeed, take a finite special C-precover
of V; its middle term lies in V by extension closure, hence belongs
to the core. Iterating gives a proper T-resolution

    ... -> T_2 -> T_1 -> T_0 -> V -> 0

with all kernels in V. H is exact on these sequences because
Ext_A^1(T,V)=0. Hence applying H gives a projective B-resolution of
H(V). For T_j in add T the composition map (11) is an isomorphism,
as follows first for T and then for finite sums and summands.
Applying Hom_A(M,-) to the displayed resolution is exact, because
M belongs to C and every kernel belongs to V. Comparing this exact
complex with N tensor_B H(T_*) proves (11) and (12).

Let e in E be the idempotent belonging to the summand T of U. Then

    eEe=B,
    Ee=Hom_A(U,T) as an E-B-bimodule,
    (Ee)_B ~= B_B direct-sum N_B.                       (13)

Formula (12) now gives Tor_i^B(Ee,Y)=0 for every Y in Y and i>0.
Section 1 applies to the actual finite counterpart pair (Y,Z). We
obtain a finite complete hereditary pair (C_E,R_E) over E with

    R_E={X in mod E : eX belongs to Z}.                  (14)

In particular this is a constructed pair, not merely a hypothetical
pair contingent on an unproved flatness condition.

On the exact category Y, induction is exact and has the concrete
description

    Ee tensor_B H(V) ~= Hom_A(U,V),                     (15)

again by the proper T-resolution. This proves exactness only on Y
and the required resolution complexes. It does not make Ee flat on
all finite B-modules.

If p=s(A), i=|T|_A, and

    q=|T direct-sum M|_A-|T|_A,

then s(E)=i+q and s(B)=i. By (8), the newly constructed pair has

    |T_E|_E=p+q,
    |T_E|_E-s(E)=p-i.                                  (16)

Its core contains L(DT) and exactly q further indecomposable summands.
The passage to the counterpart reverses the original defect i-p;
the endomorphism enlargement itself preserves the counterpart's
defect. Thus adding arbitrary finitely many C-objects to T gives a
finite algebra carrying a pair with exactly tracked counts.

## 5. Why this does not supply an absolute adjoint or periodic ascent

Induction in (13) is exact on all modules if and only if N_B is
projective: finite flat modules over an Artin algebra are projective,
and (Ee)_B=B_B direct-sum N_B. That condition is not automatic.

For example take A=k[epsilon]/(epsilon^2), C=mod A, V=proj A,
T=A, and M=k. This M is also the minimal canonical test module for
this endpoint. Then B=A and N=Hom_A(k,A)~=k has infinite projective
dimension, as shown by the periodic resolution with differential
epsilon. Thus L is not exact on all modules, although (12) holds on
Y=proj B and the transport in Section 4 applies. Here T itself is
projective; imposing finite projective dimension on T does not repair
this absolute flatness failure.

There is a related obstruction to realizing the original test functor
by an adjunction inside V. Put D_M=End_A(M)^op. If the exact functor

    Hom_A(M,-):V -> mod D_M

had a left adjoint, its value P at the free module D_M would represent
the underlying functor Hom_A(M,-) on V. This functor is exact on V,
so P would be projective for the inherited exact structure of V.
The proper T-epimorphism onto P would split, giving P in add T.
Evaluation at T, with its natural End_A(T)-action, would force

    N_B ~= Hom_A(P,T)_B,

which is projective. The dual-number example therefore excludes this
unrestricted adjoint realization even at a successful periodic
endpoint. It does not exclude the relative Tor transport just proved.

Finally, the right class in (14) tests eX in the counterpart right
class Z. It is not the canonical periodic condition that
Hom_A(M,Y) be acyclic for a periodic Y with terms in V. The present
construction therefore does not by itself prove finite periodic
goodness ascent. Applying it after periodicization would require an
appropriate already constructed periodic counterpart pair, and that
input cannot be assumed in a universal proof.

The new usable conclusion is a defect-preserving finite auxiliary
algebra construction for every M in C, with no finite global-dimension
assumption. A choice of M making this auxiliary algebra fall into a
known counting class would prove counting for the original pair.
No such choice is supplied here; in particular, existence of an
internal finite-global-dimension endomorphism generator remains the
previous unresolved issue.

## Canonical implications

Claim 39 now needs Tor vanishing only on the transported left class, and its integral Grothendieck sequence proves exact preservation of the counting defect. Every finite M in C yields an actual finite complete pair over End_A(T⊕M)^op, with ambient count |T|+q and core count s(A)+q. This construction supplies a finite auxiliary pair, but not the periodic pair required for universal ascent.
