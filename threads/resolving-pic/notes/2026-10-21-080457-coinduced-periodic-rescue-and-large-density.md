# A dual canonical rescue inside the original periodic interval

Date: 2026-10-21T08:04:57+09:00
Agent: `/root/tensor_goodness`.
Status: `proved/agent`; not independently audited or owner-checked.

This note continues the [four-cycle canonical failure](2026-10-21-075058-four-cycle-canonical-failure-and-finite-support-gluing.md).
The [earlier successful canonical lift](2026-10-21-064917-four-cycle-canonical-success-and-idempotent-transport.md)
and [finite periodic-derived criterion](2026-10-21-063112-periodic-derived-converse-and-simple-envelope-candidate.md)
are established inputs. The
coinduction transport proof below is the direct dual construction of
the exact-adjoint pushout method originally supplied by `/root`;
it is written out for arbitrary modules so that no infinite Matlis
duality assertion is needed. The interval containment, explicit
right class, and finite density are constructed here. `/root` proposed
using the successful dual orientation and requested the strict upper
containment witness.

The main conclusion is a finite complete periodic pair strictly inside
the original interval Psi(V) contained in R contained in dw(V), even
though the original canonical class is Psi(V) and is not finitely
complete. The successful class retains nonzero ordinary Euler classes.
There is no assertion that one of the two canonical orientations must
always work.

## 1. General containment under finite duality

Let (C,V) be a finite complete hereditary pair over an Artin algebra A,
with core add T. Matlis duality gives the pair

    (C^d,V^d)=(D V,D C)

over the opposite algebra, with core add DT. Suppose its canonical
periodic construction succeeds, with finite complete hereditary pair
(L^d,R^d). Dualizing finite periodic modules, with the harmless reversal
of parity indices, gives another finite complete hereditary pair

    (D R^d,D L^d)

over the original periodic algebra, with core the contractible add T
complexes. Denote its right class by R_alt=D L^d.

There is always an upper containment

    R_alt contained in dw(V).                            (1)

Indeed, R^d contains every disk on an object of V^d. Disk adjunction
therefore puts the components of L^d in C^d=D V. Finite duality
gives (1).

The lower containment is a separate condition:

    Psi(V) contained in R_alt
    <=> Psi(D V) contained in L^d.                      (2)

Here duality takes acyclic complexes with cycles in V to acyclic
complexes with cycles in D V. Equivalently, the right side of (2)
is Ext^1(Psi(D V),R^d)=0 over the opposite periodic algebra. This
orthogonality is not a formal consequence of the upper and lower
containments imposed on R^d alone. We do not assert its universal
validity. The following exact coinduction construction proves it
for the example, and more generally for its coinduced family.

These are finite duality statements. For all modules we instead use
the actual pullback construction in the next section.

## 2. Exact coinduction transport, including arbitrary modules

Let E be an Artin algebra, e an idempotent, and B=eEe. Assume

    B is self-injective,
    eE is projective as a left B-module,
    Ee is projective as a right B-module.               (3)

Let F=e(-) and J=Hom_B(eE,-). Then F is exact, J is its exact
right adjoint, and the counit FJ->id is an isomorphism. In particular
J is fully faithful. Exactness of J makes F preserve projectives.
For all finite or arbitrary modules this gives

    Ext_E^n(X,JY) ~= Ext_B^n(FX,Y),       n>=0.           (4)

Also F takes injective E-modules to projective B-modules. For finite
injectives this follows by dualizing the right B-projectivity of Ee;
the result is injective over B and hence projective. Arbitrary
injectives over an Artin algebra are sums of finite indecomposable
injectives, and F commutes with these sums. Since B is self-injective,
the same assertion follows for arbitrary injectives. We use the usual
fact that an Artin self-injective algebra is quasi-Frobenius, so its
arbitrary projective and injective modules coincide.

Set

    L_E={X : FX is projective over B},
    R_E=Add(Inj E union J(Mod B)).                      (5)

For finite modules replace Add, Inj, Mod by add, inj, mod. Then (5)
is a complete hereditary cotorsion pair, and its core is Inj E
(respectively inj E in finite modules).

Here is the direct construction. For any X choose a projective
epimorphism P->FX with kernel K over B. Apply exact J and pull
back JP->JFX along the adjunction unit X->JFX. The result is

    0 -> JK -> Y -> X -> 0,
    FY~=P.                                             (6)

Thus Y belongs to L_E, and JK is right Ext-orthogonal in every
positive degree to L_E by (4). Next embed X into an injective
E-module I with cokernel X_1. Apply (6) to X_1 and pull back its
epimorphism along I->X_1. The resulting middle module R_X fits into

    0 -> X -> R_X -> Y_1 -> 0,
    0 -> JK_1 -> R_X -> I -> 0.                        (7)

The second sequence splits: (4) identifies its Ext group with
Ext_B^1(FI,K_1)=0. Hence R_X~=JK_1 direct-sum I, which belongs
to the class in (5). All choices are finite when X is finite.

The inverse image L_E is resolving because F is exact and preserves
projectives. It is also coresolving: F takes injectives to projectives,
and a monomorphism between projective B-modules splits since these
modules are injective over B. Formula (4) proves orthogonality to
the displayed generators of R_E in every positive degree. It passes
to sums, summands, and arbitrary J-modules as used in (5); injectives
cause no additional Ext. The sequences (6)--(7), followed by the
usual splitting argument, identify both orthogonals and prove
completeness and heredity.

To identify the core without a finite Krull--Schmidt argument, let
X belong to L_E intersect R_E and take 0->X->I->X_1->0 with I
injective. Since L_E is coresolving, X_1 lies in L_E. Orthogonality
splits the sequence, so X is injective. Conversely every injective
lies in L_E by (3). This proves the core assertion for arbitrary
modules too.

### An actual finite-density statement

Let ell_B be the Loewy length of B, let S_B be the finite direct
sum of one representative of each simple B-module, and let I_E
be a finite injective cogenerator of E. Put

    W=I_E direct-sum J(S_B).

Every B-module has a Loewy filtration of length at most ell_B with
semisimple layers. Exact J commutes with sums because eE is finite
projective. Hence J of any B-module is filtered in at most ell_B
steps by Add J(S_B). Adding an arbitrary injective E-summand does
not increase this bound: place it in the first layer. Using (5) and
the extension closure of the right class gives

    R_E=summand-closure Filt_(ell_B)(Add W).             (8)

The same argument gives the finite formula with add W. The finite
intersection of the large class is exactly the finite right class:
one inclusion is immediate, and for the other a finite X in the
large class splits from its finite envelope (7), because Y_1 lies
in the large left class. The finite-density criterion in claim 35,
applied to (8), therefore gives

    R_E=Ind(R_E intersect mod E).                      (9)

This is equality for the explicitly constructed large class, not
just existence of a different large extension of its finite part.

## 3. Periodic interval compatibility for the coinduced family

Apply Section 2 at an Artin algebra A with an idempotent f satisfying
(3), and write B=fAf, J_A=Hom_B(fA,-). Its finite base pair is

    C={X:fX is projective over B},
    V=add(inj A union J_A(mod B)),                     (10)

with core inj A. Pass to the rank-four periodic algebras

    G=A tensor Lambda,
    H=B tensor Lambda=fGf.

The two projective bimodule conditions persist by tensoring their
split finite projective presentations. H is self-injective because
its periodic projectives and injectives are the disks on the same
B-modules. Section 2 now gives a finite periodic pair with right
class

    R_per=add(inj G union J_G(mod H)),                  (11)

where J_G is coinduction and is the termwise extension of J_A.
Its core is inj G, the contractible complexes on inj A.

For the base pair (10), the finite right class (11) lies in the
original interval:

    Psi(V) contained in R_per contained in dw(V).      (12)

The upper containment is immediate from the terms of the two
families in (11). To prove the lower containment, take a finite
acyclic complex Y with cycles in V. By finite Krull--Schmidt
decomposition, each cycle splits as an injective A-summand plus
an object in the fully faithful coinduced image. The core inj A
is projective for the inherited exact structure of V. Therefore
an injective summand I of a cycle lifts across the preceding
cycle deflation. This gives a disk D(I) embedded in Y. That disk
is injective over G, so it splits off. Repeat for the finitely
many injective cycle summands.

The remaining cycles are in J_A(mod B). This image is closed under
extensions in mod A. Indeed, (4) with X=J_A X' identifies the
Ext groups between image objects with Ext_B(X',Y'), and exact
coinduction realizes every such extension. Hence every remaining
term also belongs to the image. Full faithfulness lifts all its
differentials to B-maps, which still square to zero. Thus the
remaining complex is J_G of a finite H-module. The original Y
is a sum of this image complex and injective disks, proving (12).

This argument establishes the finite interval containment. Section 2
applied to G,H independently supplies the actual large class,
its finite generator, and density (9). No claim about arbitrary
Matlis duals is used.

## 4. The explicit rescue of the four-cycle failure pair

Use the algebra and composition-word notation of the
[canonical-failure note](2026-10-21-075058-four-cycle-canonical-failure-and-finite-support-gluing.md). Thus A is the oriented four-cycle with paths of
length four zero, and

    C=add(A,S_1,M_2,S_3,M_4),
    V=add(A,U_1,U_3),
    T=A.                                               (13)

Set f=e_2+e_4. The corner B=fAf is the radical-square-zero
oriented two-cycle. Splitting paths according to their parity gives

    Af as a right B-module ~= B^2,
    fA as a left B-module ~= B^2.

The projective bimodule assumptions in (3) therefore hold. Restriction
of the sixteen indecomposables shows

    C={X:fX is projective over B}.                     (14)

Explicitly, the four projectives restrict to projectives; S_1,S_3
restrict to zero; and M_2,M_4 restrict to the two corner projectives.
Every other nonprojective indecomposable has a nonzero simple
restriction, so fails projectivity over the self-injective B.

Coinduction has the following images. Label the simple B-modules by
2 and 4, and the two B-projectives by their tops:

    J_A(S_2^B)=U_1,
    J_A(S_4^B)=U_3,
    J_A(P_2^B)=P_1,
    J_A(P_4^B)=P_3.                                   (15)

For the simple images, adjunction identifies the socle as S_2 or
S_4. The left B-decomposition fA~=B^2 gives dimension two. The
vertex restrictions place their supports at {1,2} and {3,4},
respectively, giving U_1 and U_3. Coinduction preserves injectives;
the projective B-modules are its injectives, and their socles identify
the images as I_A(S_4)=P_1 and I_A(S_2)=P_3. This proves (15).

Consequently (10) is exactly the base pair (13), with no change of
its C or V. Put G=A tensor Lambda and H=B tensor Lambda. The
successful finite periodic pair is

    L_alt={X in mod G:fX is projective over H},
    R_alt=add(proj G union J_G(mod H)).                 (16)

Here inj G=proj G because A and hence G are self-injective.
Equations (12) and (15) give

    Psi(V) strictly contained in R_alt
      strictly contained in dw(V).                    (17)

For the first strictness, the degree-zero stalk U_1 is coinduced
from the corresponding simple H-stalk, so it belongs to R_alt;
it is not acyclic. The stalk U_3 gives a second witness.

For the upper strictness, the stalk P_2 belongs to dw(V) and is
indecomposable over G. If it belonged to R_alt, finite
Krull--Schmidt decomposition in (16) would make it either an
indecomposable projective G-module or an indecomposable coinduced
module. The first possibility is excluded because G-projectives
are disks, with both components nonzero. The second is excluded
by (15): every term of a coinduced complex belongs to
add(P_1,P_3,U_1,U_3), which does not contain P_2. The stalk P_4
is another witness.

This is the finite dual of the earlier successful canonical pair.
Under the duality and vertex relabeling i |-> 3-i used in the
failure note, the old odd corner {1,3} becomes the present even
corner {2,4}. Induction on the old side becomes coinduction here;
old projectives dualize to the present injectives, which are
projective. Thus (16) realizes the proposed dual canonical rescue,
rather than a separate endpoint pair.

## 5. Explicit large density in the example

The all-modules version of (16) has the actual right class

    Rhat_alt=Add(Proj G union J_G(Mod H)).               (18)

It is complete hereditary, has core Proj G, and restricts to (16),
by the direct construction of Section 2. Let

    W=G direct-sum S_0(U_1) direct-sum S_1(U_1)
        direct-sum S_0(U_3) direct-sum S_1(U_3).        (19)

The algebra H is the tensor product of two split radical-square-zero
two-cycle algebras. Its radical has cube zero and square nonzero,
so its Loewy length is three, over every field. Its four simples
are the two parities of the two B-simples. Their coinductions are
exactly the four stalks in (19). Formula (8) becomes

    Rhat_alt=summand-closure Filt_3(Add W),
    R_alt=add Filt_3(add W),
    Rhat_alt=Ind R_alt.                                (20)

This is actual finite right-class density of the displayed coinduced
pair. In particular the large construction has the required
contractible Add A core, and its finite restriction has the
contractible add A core.

## 6. What the rescue changes in the outer criterion

For the pair (13), the canonical module is

    M=S_1 direct-sum M_2 direct-sum S_3 direct-sum M_4,

and its canonical finite class is Psi(V). Thus U_M=0 in D_2(V).
The successful class (16) retains the stalks U_1,U_3, which are
nonzero objects of D_2(V), since ordinary homology does not vanish.
Its corresponding reflective subcategory U_alt is therefore not
contained in U_M.

This is a strict applicability example for the
[adaptive outer bridge](2026-10-21-080457-adaptive-outer-periodic-representability.md) constructed by `/root/ar_boundary`. Given any of the
finite Q_S complexes in that criterion, its special R_alt-envelope
has a middle term with components in add A: Q_S has components
in C, the middle term belongs degreewise to V, and the left
orthogonality forces the same middle term degreewise into C.
Its quotient supplies the required relative orthogonality. Thus
the adaptive bridge can use nonzero outer functors on U_alt,
whereas the earlier sufficient condition U contained in U_M
cannot apply to this rescue. This paragraph invokes that agent's
construction as an input and is not an independent audit of it.

Finally, duality is an alternative criterion, not a universal
choice rule. As a short scope observation, take the direct product
of the failure pair and its finite dual. Minimal simple envelopes
and canonical candidates split by algebra blocks. The right
canonical candidate has the failed factor from the first block;
the dual canonical candidate has the failed factor from the other
block. Finite completeness of either product would imply finite
completeness of every factor, which is impossible. Hence both
orientations can fail simultaneously on a disconnected algebra.
No connected example or further search is claimed here.

The positive result is (17)--(20): duality gives a concrete
original-pair-compatible intermediate class with finite special
approximations and actual large density, beyond both the failed
canonical class and every single-support certificate from claim 41
for that canonical data.


## Canonical implications

Claim 37's canonical-failure pair has a strict intermediate periodic
right class within its original interval, with finite completeness and
actual large density. This removes the example as an obstruction to
existence of some compatible intermediate lift. The universal canonical
and single-support assertions remain refuted, and the two global
canonical orientations can fail simultaneously on a disconnected algebra.
The coinduction construction provides a full Artin family with explicit
large right classes; it does not settle existence for arbitrary cores.
