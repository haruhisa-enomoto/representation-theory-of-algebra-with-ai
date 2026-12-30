# The four-cycle canonical lift succeeds by idempotent transport

Date: 2026-10-21T06:49:17+09:00
Agent: /root/tensor_goodness and /root; integrated by /root.
Status: `proved/agent`, not independently audited or owner-checked.

The identification of the four-cycle candidate with the inverse image
of projectives, its explicit simple preenvelopes, and its finite
filtration generator were constructed here. The general exact-adjoint
pushout theorem in Section 1 was supplied by `/root`; its proof and
the accompanying left-class observation are preserved with that
provenance. The existing four-cycle base pair is an input, not re-audited.
The minimal-envelope calculation was supplied by /root from its recorded
approximation sequences.

The result establishes finite goodness ascent for this particular
nontrivial base pair, using its minimal canonical candidate. It also
gives a general Artin idempotent construction. It does not settle
universal canonical-candidate completeness or resolving PIC.

## 1. Exact-adjoint transport of finite complete pairs

This construction and proof were supplied by `/root`.

Let A and B be Artin algebras. Suppose

    F:mod A -> mod B,
    L:mod B -> mod A

are exact functors, L is left adjoint to F, and the unit
id -> FL is an isomorphism. Thus L is fully faithful. Let
(C_B,V_B) be a complete hereditary cotorsion pair in mod B, and set

    R = {X : FX belongs to V_B},       C_A = perp_1 R.

**Theorem.** (C_A,R) is a complete hereditary cotorsion pair in mod A.
Its special preenvelopes are obtained by finite pushouts.

**Proof.** For X in mod A, choose a finite special preenvelope

    0 -> FX --u--> V -> C -> 0

with V in V_B and C in C_B. Apply the exact functor L, and push out
L(u) along the counit epsilon_X:LFX->X. The result is

    0 -> X -> Y -> LC -> 0.                               (1)

Applying F to the pushout identifies FY with V: the map
F(epsilon_X):FLFX->FX is an isomorphism by the adjunction identity
and the invertible unit. Hence Y belongs to R.

L preserves projectives because F is exact. Applying L to a projective
resolution therefore gives, for n>=0,

    Ext_A^n(LC,Z) = Ext_B^n(C,FZ).                         (2)

For Z in R and n>0 this is zero. Thus (1) is a finite special
R-preenvelope.

The class R is coresolving. Exactness of F gives extension closure
and closure under cokernels of monomorphisms. It contains all
injective A-modules, because F is right adjoint to the exact functor
L and therefore preserves injectives. It is summand-closed.
Consequently Ext_A^{>0}(C_A,R)=0 by dimension shifting.

The special sequences (1) imply R=C_A^perp_1: for Z in the latter
class, its sequence (1) splits and makes Z a summand of Y in R.
To obtain finite special C_A-precovers, take a finite projective
epimorphism P->X with kernel K, and push out K->P along a special
preenvelope 0->K->R_K->C_K->0. The result fits into

    0 -> R_K -> E -> X -> 0,
    0 -> P -> E -> C_K -> 0.

The second sequence puts E in C_A. The first is the required special
precover. This proves completeness and heredity. QED.

There is a useful description under an additional assumption also
pointed out by `/root`. If F(proj A) is contained in V_B, then

    C_A = add(proj A union L(C_B)).                        (3)

Indeed, the special precover above has C_K=LC for a C in C_B.
Its sequence 0->P->E->LC->0 splits by (2), because FP belongs to
V_B. If X is in C_A, the other sequence splits as well. Hence X
is a summand of P direct-sum LC. The reverse inclusion follows
from projectivity and (2).

Under the same assumption, the core is

    C_A intersect R = add(proj A union L(C_B intersect V_B)). (4)

For the nontrivial inclusion, use (3) and finite Krull--Schmidt
decomposition. Fully faithful L takes indecomposables to
indecomposables. A nonprojective indecomposable core object is
therefore L(C_0) for an indecomposable C_0 in C_B. Its F-image is
C_0, so membership in R forces C_0 into V_B. Projective summands
already belong to R by the assumption. This proves (4).

## 2. An Artin idempotent construction and its periodic lift

Let A be an Artin algebra, let e be an idempotent, and put B=eAe.
Assume

    B is self-injective,
    Ae is projective as a right B-module,
    eA is projective as a left B-module.                   (5)

A itself need not be self-injective in this section. Restriction
F=e(-) is exact, and its left adjoint L=Ae tensor_B - is exact by
(5). The unit is an isomorphism. Apply Section 1 to

    (C_B,V_B)=(mod B,proj B).

Since eA is projective over B, F preserves projectives. The resulting
finite complete hereditary pair has

    V = {X : eX belongs to proj B},
    C = add(proj A union Ae tensor_B mod B),
    C intersect V = proj A.                              (6)

The core assertion also has a direct proof. V is resolving as well
as coresolving: projectives are preserved, and inverse images of
extensions and kernels of epimorphisms between projective B-modules
remain projective. If X is in C intersect V, then in
0->Omega_A X->P->X->0 the kernel belongs to V. Cotorsion
orthogonality splits this sequence, so X is projective.

Now form the rank-four periodic extensions over the Artin base R:

    G=A tensor_R Lambda_R,
    H=B tensor_R Lambda_R,
    e'=e tensor 1.

Here H=e'Ge'. It is self-injective: in two-periodic B-complexes,
the projectives are disks on projective B-modules and the injectives
are disks on injective B-modules; these coincide. Tensoring the
split projective presentations in (5) with Lambda_R shows that
Ge' is projective as a right H-module and e'G is projective as a
left H-module. This uses split summands, not an unjustified
flatness assumption on the Artin base.

Applying the same transport theorem gives a finite complete hereditary
pair with right class

    R_per = {Y in C_2(mod A) : eY is projective over H}     (7)

and core proj G, that is, the contractible complexes on proj A.
It satisfies

    Psi(V) contained in R_per contained in dw(V).          (8)

The second inclusion follows from the terms of a projective periodic
B-complex. For the first, e takes an acyclic complex with cycles in
V to an acyclic B-complex with projective cycles, which is
contractible and projective over H. Rotation preserves (7).

Thus this gives a finite periodic lift of the particular pair (6),
not merely a different realization of its core.

### All modules and finite density

The same adjoints act on all modules. Over a self-injective Artin
algebra, projective and injective modules coincide, including arbitrary
cardinalities. Apply the same pushout construction to injective
embeddings over B or H. It gives complete hereditary large pairs
with right classes e(-)^(-1)(Proj B) and e(-)^(-1)(Proj H), and
cores Proj A and Proj G, respectively.

For a finite source one can choose a finite injective target over
B or H. The resulting cokernel is a finite induced module; (2)
shows that it is orthogonal to the entire large right class, not
just its finite part. Thus these large pairs actually restrict to
the finite pairs constructed above.

Their right classes are closed under filtered colimits: restriction
commutes with them, and over an Artin algebra filtered colimits of
projectives are flat and hence projective. The established finite
right-density criterion therefore gives

    e(-)^(-1)(Proj B) = Ind V,
    e(-)^(-1)(Proj H) = Ind R_per.                        (9)

In particular the base large right class Bhat in this case is
exactly e(-)^(-1)(Proj B). This also follows from the explicit
finite-filtration construction in Section 5 below when applied to
the base algebra.

## 3. When the idempotent class has the Hom-acyclic form

Put S_B=B/rad B and M=Ae tensor_B S_B. Then M belongs to C in (6),
and adjunction gives a natural isomorphism of periodic complexes

    Hom_A(M,Y) = Hom_B(S_B,eY).                            (10)

For any self-injective Artin algebra B, a periodic complex Z with
projective components is projective over its periodic extension if
and only if Hom_B(S_B,Z) is acyclic.

Here is a proof valid also for all modules. Each component Z_i is
injective. Thus Hom_B(-,Z) takes a short exact sequence of finite
B-modules to a short exact sequence of periodic complexes. If
Hom_B(S_B,Z) is acyclic, induction on composition length shows that
Hom_B(N,Z) is acyclic for every finite B-module N. Taking N=B
shows that Z is acyclic. Acyclicity of Hom_B(S_B,Z) then implies
surjectivity of

    Hom_B(S_B,Z_i) -> Hom_B(S_B,Z_(i+1)(Z)).

The cycle sequence and injectivity of Z_i give
Ext_B^1(S_B,Z_i(Z))=0. Induction gives this Ext vanishing for all
finite modules. By the Artin injectivity criterion (or Baer's
criterion, since all ideals are finite), every cycle is injective,
and hence projective. The cycle sequences split, proving that Z
is contractible on projectives. The converse is immediate.

Combining (9)--(10) yields

    e(-)^(-1)(Proj H)
      = {Y in dw(Bhat) : Hom_A(M,Y) is acyclic}.            (11)

This is the same form as the new minimal-envelope candidate. In
general this section does not identify M with its minimal-envelope
object. The identification is verified for the four-cycle pair next.

## 4. The specific four-cycle pair

Use the recorded algebra and notation from

[the earlier four-cycle obstruction](2026-10-21-002432-fixed-pair-periodic-criterion-obstruction.md).

Thus A is the oriented four-cycle modulo all paths of length four,
over an arbitrary field k, and

    S_i=i,    U_i=i(i+1),    M_i=i(i+1)(i+2),
    P_i=i(i+1)(i+2)(i+3),

with indices modulo four. The established pair is

    C=add(P_1,P_2,P_3,P_4,U_1,U_3),
    V=add(P_1,P_2,P_3,P_4,S_2,S_4,M_1,M_3),
    C intersect V=add A.

Its recorded minimal envelopes, followed by minimal core envelopes,
give the candidate object

    M=U_1 direct-sum U_3.                                (12)

For example S_1 embeds in M_3 with quotient U_3, and U_3 embeds
in P_1 with quotient U_1. The index-shifted sequence handles S_3;
S_2 and S_4 have identity envelopes.

Take e=e_1+e_3. The corner B=eAe is the radical-square-zero oriented
two-cycle: its arrows are the two paths of length two between the
odd vertices. It is a self-injective Artin algebra. Moreover

    Ae as a right B-module is B direct-sum B,
    eA as a left B-module is B direct-sum B.               (13)

For an explicit path proof, split either module into its even-length
and odd-length path subspaces. The even subspace is B. In the odd
subspace there is one length-one generator at each of the relevant
odd vertices; multiplying by the corresponding length-two corner
arrow gives its nonzero length-three successor. These are precisely
the two indecomposable projective B-modules, each once. This proves
(13), on both sides, without any field restriction.

Write Q_1,Q_3 for the two indecomposable projective B-modules and
s_1,s_3 for its simples. Restriction to the odd vertices gives

| A-module | B-module after applying e |
| --- | --- |
| P_1, P_4, M_1 | Q_1 |
| P_2, P_3, M_3 | Q_3 |
| S_2, S_4 | 0 |
| S_1, U_1, U_4, M_4 | s_1 |
| S_3, U_2, U_3, M_2 | s_3 |

The four-cycle algebra has the recorded sixteen indecomposables,
so this proves

    V = {X : eX is projective over B}.                     (14)

Induction takes Q_i to P_i for i=1,3 and takes s_i to U_i:
Ae tensor_B s_i is the quotient of P_i by rad^2 P_i. Hence

    Ae tensor_B (B/rad B) = U_1 direct-sum U_3=M.

Formula (3) also recovers exactly the given C. Thus (11) applies to
the actual minimal canonical candidate, giving

    R_can = {Y : eY is projective over B tensor_k Lambda_k}.

Sections 1--2 prove finite completeness, the contractible Add A
large core, and finite right-class density for this candidate.

## 5. Explicit finite envelopes and a finite filtration generator

The following makes the success concrete without relying solely on
the adjoint description. For i=1,3 and r in Z/2, let W_(i,r) have

    degree r-1: P_(i+2),
    degree r:   M_(i+2),
    differential P_(i+2) -> M_(i+2): quotient by its socle,
    other differential: zero.

The socle inclusion S_i->M_(i+2) gives an injection of complexes

    S_r(S_i) -> W_(i,r).

Its cokernel E_(i,r) is

    degree r-1: P_(i+2),
    degree r:   U_(i+2),
    differential: the projective-cover quotient,
    other differential: zero.                            (15)

Let G and H be the periodic algebras of A and B. Under restriction,
the map in W_(i,r) becomes the identity of Q_(i+2). Thus W_(i,r)
is in R_can. The cokernel (15) is induced from the H-module

    Q_(i+2) -> s_(i+2)

in the same two degrees. For every Y in R_can, its restriction eY
is projective-injective over H. Formula (2) therefore gives

    Ext_G^n(E_(i,r),Y)=0 for all n>0.                      (16)

This holds for the whole large right class. Hence

    0 -> S_r(S_i) -> W_(i,r) -> E_(i,r) -> 0

is a finite special R_can-preenvelope. For i=2,4 the stalk
S_r(S_i) already lies in R_can, so its identity is a special
preenvelope. These are explicit special preenvelopes of all eight
simple G-modules.

Let W be the sum of their targets. Concretely, W has the four stalks

    S_0(S_2), S_1(S_2), S_0(S_4), S_1(S_4)

and the four complexes P_1->M_1 and P_3->M_3, each in the two
possible parities. Then

    R_can = filt(Add W),
    R_can intersect mod G = filt(add W).                  (17)

Here filt includes direct summands. One may use the established
finite-pair filtration theorem, since W is a special preenvelope
target for the direct sum of the simples. There is also a direct
proof that includes a uniform filtration bound.

The radical of G has fifth power zero. Indeed, it is generated by
the commuting ideals rad A tensor Lambda and A tensor rad Lambda;
their fourth and second powers, respectively, vanish. Every module
therefore has a radical filtration of length at most five with
semisimple layers. Take arbitrary coproducts of the eight special
preenvelopes above to handle any semisimple layer. Their cokernels
remain left orthogonal to R_can. The finite horseshoe construction,
using Ext^2(left,R_can)=0, constructs a special preenvelope of any
module with target filtered by at most five objects of Add W.
For a finite source, all sums and targets can be finite.

If the source itself belongs to R_can, this special preenvelope
splits. It is therefore a direct summand of that target. Conversely
R_can is closed under sums, summands, and extensions. This proves
(17), in fact with at most five filtration steps before taking the
final summand. In particular finite density is directly visible.

This successful class is genuinely intermediate. The even stalks
S_r(S_2) and S_r(S_4) belong to R_can and are not acyclic, so

    Psi(Bhat) is properly contained in R_can.

The stalk on M_1 or M_3 lies in dw(Bhat) but its nonzero restricted
projective B-module, with zero periodic differential, is not a
projective H-module. Hence

    R_can is properly contained in dw(Bhat).

The same strict inclusions hold for the finite classes.

## 6. Constructive derived reflection and finite core representatives

The preceding construction also gives the derived conclusion directly.
For X in dw(V), take an injective envelope over H

    0 -> eX -> I -> C_X -> 0,

with finite I. Apply induction and push out along the counit
Ge' tensor_H eX -> X. This gives

    0 -> X -> R_X -> Ge' tensor_H C_X -> 0.                (18)

The middle term belongs to R_can. The components of eX are
projective B-modules, and the components of I are also projective.
Since B is self-injective, the component injections split. Therefore
the components of C_X are projective B-modules. Consequently
Ge' tensor_H C_X has finite projective A-module components, which
are exactly add T for this pair.

Its orthogonality to R_can, including Psi(V), follows from (2), as
in (16). The componentwise Ext/homotopy identification then shows
that it is homotopy-orthogonal to Ac_2(V) in both parities. The
triangle of (18) provides the left reflection into U_M and the
required finite core representative of its complementary object.

Thus both derived properties in the canonical-candidate criterion
are established constructively for this example. No representation
of the individual functors Hom_A(U_i,-) by a finite core complex
is assumed or needed.

## 7. Consequences and limitations

The minimal canonical construction succeeds for the same four-cycle
pair whose earlier finite Hom criterion failed for every choice of
its approximation data. It does not switch to the projective pair
with the same core. The candidate is a proper intermediate class,
has an explicit finite filtration generator, and admits finite
special approximations of every periodic module.

The general exact-adjoint theorem has full Artin scope. The
idempotent criterion (5) gives a reusable sufficient mechanism for
periodic lifting when the base right class is an inverse image of
projectives. The particular four-cycle realization works over every
field. No claim is made that every complete pair has such an
idempotent presentation, or that all minimal canonical candidates
are finitely complete.

No computation or data output was used.

## Canonical implications

The exact-adjoint theorem supplies a general Artin construction of finite complete hereditary pairs and an idempotent sufficient condition for periodic lifting. It is recorded as claim 39. Claim 37 gains success of its minimal candidate on the fixed four-cycle pair, with an explicit finite filtration generator and actual large right-class density. The earlier fixed-pair Hom-criterion obstruction remains valid, but does not obstruct this different construction on the same pair. Universal periodic ascent and PIC remain open.
