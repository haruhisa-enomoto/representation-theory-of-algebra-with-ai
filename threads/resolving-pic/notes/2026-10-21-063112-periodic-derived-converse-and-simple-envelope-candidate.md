# A finite derived converse and an explicit periodic candidate

Date: 2026-10-21T06:31:12+09:00
Agent: /root/tensor_goodness; integrated by /root

Status: `proved/agent` for the constructions and equivalences stated here;
not independently audited or owner-checked.

The cone construction, finite simple-envelope bridge, and candidate were
constructed here. `/root` independently suggested expressing the mixed
tests through the final cokernels, which is the simpler formulation used
below. The earlier periodic derived interval theorem is an input, not
re-audited here.

The result supplies an actual converse for one explicit finite right
class: its derived reflectivity and finite core representatives suffice
to construct special approximations of all finite periodic modules.
Those derived hypotheses are still unproved in general. No assertion
that this solves periodic goodness ascent or PIC is made.

## 1. Scope and notation

Let A be an arbitrary Artin algebra and (C,V) a complete hereditary
cotorsion pair in mod A, with core add T. Let G be the rank-four
periodic extension, so mod G=C_2(mod A). Differentials have degree +1,
indices are modulo two, and Sigma is complex shift. Write S_i(M) for
a stalk and D_i(M) for the disk with identity from i to i+1.

Let

    K=K_2(V),       Ac=Ac_2(V),       D=D_2(V)=K/Ac.

The finite derived interval theorem is the input

[the supporting note](2026-10-21-060823-periodic-derived-interval-and-endpoint-rigidity.md).

It identifies thick subcategories U of D with rotation-stable
coresolving classes R_U satisfying

    Psi(V) contained in R_U contained in dw(V).

It also proves the necessary derived condition for R_U to be the
right class of a finite complete hereditary pair: U is reflective,
and every object of N=left-perp U has a finite representative on add T
which is homotopy-orthogonal to Ac in both parities.

The all-modules extension of the base pair is denoted (Ahat,Bhat).
We use the established facts

    Bhat = X^perp_1 = C^perp,
    Ahat intersect Bhat = Add T,

where X is one finite special C-precover of A/rad A. The equality
C^perp includes vanishing of all positive Ext by heredity.

## 2. Two elementary homotopy lemmas

For a finite periodic complex F on C and a periodic complex Y on Bhat,
every component extension of F by Y splits. Hence

    Ext^1_G(F,Y) = Hom_K2(Mod A)(F,Sigma Y).                 (1)

The off-diagonal differential matrices of a componentwise split
extension give the right-hand side; changing the componentwise splitting
changes the matrices by a homotopy.

In fact, for every n>=1,

    Ext^n_G(F,Y) = Hom_K2(Mod A)(F,Sigma^n Y).               (2)

To see this, use the canonical componentwise split sequence

    0 -> Sigma^(-1)F -> D(F) -> F -> 0,

where D(F) is a sum of two disks on the terms of F. Disk adjunction and
Ext_A^{>0}(C,Bhat)=0 give Ext_G^{>0}(D(F),Y)=0. Dimension shifting,
followed by (1), proves (2). The same statement holds with finite Y
and V in place of Bhat.

**Bounded-source lemma.** Every folded bounded complex on C is
homotopy-orthogonal, in both parities, to Psi(Bhat).

For a stalk S_i(C), a chain map into Y in Psi(Bhat) is a map
C->Z_i(Y). It lifts through Y_(i-1)->Z_i(Y), since the kernel is in
Bhat and Ext^1_A(C,Bhat)=0. This lift is a null homotopy. A folded
bounded complex is obtained from finitely many such stalks by cones;
orthogonality is closed under these cones and shifts. This proves the
lemma. In particular the corresponding Hom functors descend through
D when restricted to complexes on V.

## 3. The internal derived converse

Let U be a reflective thick subcategory of D. Assume that every object
of N=left-perp U has a representative Q which is a finite periodic
complex on add T and satisfies

    Hom_K(Q,Z[j])=0 for every Z in Ac and every j.           (3)

Let R=R_U and L=perp_1 R in mod G.

**Proposition.** Every X in dw(V) has a finite special R-preenvelope

    0 -> X -> R_X -> L_X -> 0,

where L_X is a finite periodic complex on add T. In particular
L_X belongs to L, and Ext_G^{>0}(L_X,R)=0.

**Proof.** The reflection triangle has the form

    N_X -> X -> U_X -> Sigma N_X,

with N_X in N and U_X in U. Choose a representative Q of N_X as in
(3). Orthogonality to Ac makes localization fully faithful on maps
out of Q. Therefore N_X->X lifts to an actual chain map f:Q->X.
Its cone represents U_X, hence belongs to R. The componentwise split
sequence

    0 -> X -> Cone(f) -> Sigma Q -> 0                       (4)

has finite terms. Derived orthogonality, full faithfulness out of Q,
and (1) give Ext^1_G(Sigma Q,R)=0. Formula (2) gives vanishing in all
positive degrees. Thus (4) is the required special preenvelope. QED.

This is a genuine internal converse. It does not require finite
approximations by all of dw(V) for modules outside that class.

## 4. Finite outer data from the ambient simple modules

For each isomorphism class of simple A-module S, choose two finite
sequences

    0 -> S --a_S--> V_S --p_S--> C_S -> 0,                 (5)
    0 -> C_S --b_S--> T_S -> M_S -> 0,                     (6)

where (5) is a special V-preenvelope, T_S belongs to add T, and M_S
belongs to C. The second sequence exists because add T is an injective
cogenerator of the exact category C. For a canonical choice, take both
preenvelopes minimal; the effect of nonminimal choices is described in
Section 9. Put M=direct-sum_S M_S.

Define finite periodic complexes

    B_S = (V_S --b_S p_S--> T_S),
    Q_S = (C_S --b_S--> T_S),

with the displayed maps from degree zero to degree one and the other
differentials zero. There is an explicit short exact sequence

    0 -> S_0(S) -> B_S -> Q_S -> 0.                        (7)

Here B_S belongs to dw(V), and Q_S is a folded bounded C-complex.
Rotating (7) supplies the analogous sequence for S_1(S). These are all
simple G-modules, since the arrow ideal of the periodic extension is
nilpotent and its semisimple quotient has the two copies of the simple
A-modules.

For a degreewise-Bhat complex Y, applying Hom_A(-,Y_i) to (6) gives a
short exact sequence in every degree, since Ext^1_A(M_S,Y_i)=0. These
assemble to

    0 -> Hom_A(M_S,Y) -> Hom_A(T_S,Y)
                         -> Hom_A(C_S,Y) -> 0.

The total Hom complex from Q_S is the cone of the last map. Thus

    Hom_K2(Mod A)(Q_S,Sigma^j Y)
       = H^(j+1) Hom_A(M_S,Y).                            (8)

Only the vanishing in both parities is needed, so the chosen shift
convention does not affect the tests.

By the bounded-source lemma, these cohomological functors vanish on
Ac and therefore descend to D. Equivalently, Hom_A(M_S,-) sends
Psi(V) to acyclic complexes, since M_S belongs to C.

Let U_M be their common kernel:

    U_M = {Y in D : Hom_A(M,Y) is acyclic}.                 (9)

More precisely, (9) denotes the kernel of the descended exact functor
from D to the periodic derived category of modules over End_A(M)^op;
when M=0 it means all of D. It is a thick subcategory. One can instead
define it directly by the two cohomological functors in (8), without
introducing the endomorphism algebra.

## 5. A sufficient finite outer condition

**Theorem.** Suppose U is reflective, its left complement has the
finite representatives (3), and

    U contained in U_M.                                  (10)

Then R_U is the right class of a complete hereditary cotorsion pair
in mod G. Its core is the contractible complexes on add T.

**Proof on simples.** Apply Section 3 to B_S in (7), obtaining

    0 -> B_S -> R_S -> N_S -> 0,

with R_S in R_U and N_S in L. By (8) and (10), Q_S is also in L:
its components are in C, so (1) identifies its Ext^1 against R_U
with one of the vanishing Hom groups. The composite
S_0(S)->B_S->R_S has cokernel E_S in a short exact sequence

    0 -> Q_S -> E_S -> N_S -> 0.

Hence E_S belongs to L. This is a finite special R_U-preenvelope of
the stalk simple. Rotation gives one for the other stalk. QED for
the simple objects.

Here are the finite induction and completeness details used to pass
from these simples to all modules. They also make clear why no
infinite approximation procedure is hidden in the theorem.

### Finite horseshoe for special preenvelopes

Let R be any summand-closed coresolving class in mod G, and set
L=perp_1 R. Dimension shifting along finite injective presentations
of objects of R shows

    Ext_G^n(L,R)=0 for every n>=1.

The class L is resolving and extension-closed. Suppose

    0 -> X_1 -> X -> X_2 -> 0

and finite special preenvelopes 0->X_i->R_i->L_i->0 have been
constructed. Push out X_1->X along X_1->R_1. The result E fits into

    0 -> R_1 -> E -> X_2 -> 0,
    0 -> X -> E -> L_1 -> 0.

Since Ext_G^2(L_2,R_1)=0, the first extension lifts across X_2->R_2
to an extension

    0 -> R_1 -> R_X -> R_2 -> 0.

The pullback of this extension over X_2 is E. Therefore E embeds
in R_X, with quotient L_2. The composite X->R_X has cokernel L_X
in an exact sequence

    0 -> L_1 -> L_X -> L_2 -> 0.

Thus R_X belongs to R and L_X belongs to L. This constructs a
finite special preenvelope of X. Induction on a finite composition
series now supplies one for every finite G-module.

### Both cotorsion orthogonals and special precovers

If Z belongs to L^perp_1, its special sequence
0->Z->R_Z->L_Z->0 splits. Summand closure gives Z in R. Hence
R=L^perp_1.

For a finite module X, take a projective epimorphism P->X with
kernel K. Push out K->P along a finite special preenvelope
0->K->R_K->L_K->0. The resulting finite module E fits into

    0 -> R_K -> E -> X -> 0,
    0 -> P -> E -> L_K -> 0.

The latter sequence puts E in L. The former is a finite special
L-precover. This proves completeness in both directions. Heredity
follows from the already established Ext^{>0} vanishing.

Finally, the interval and rotation argument from the input note gives
the core. Disk tests put its terms in C intersect V=add T; the cone
of the identity splits by rotation-stable cotorsion orthogonality,
so the complex is contractible. Conversely the disks on add T are
orthogonal to all degreewise-V complexes and belong to the core.
This finishes the theorem.

## 6. A canonical large candidate with four finite generators

The object M from minimal (5)--(6) gives the explicit large class

    R_can = {Y in dw(Bhat) : Hom_A(M,Y) is acyclic}.         (11)

It is the Ext^1 right orthogonal of the four finite G-modules

    D_0(X), D_1(X), S_0(M), S_1(M).                        (12)

Zero objects in this list may of course be discarded. Disk adjunction
imposes the two component conditions Y_i in Bhat. Once they hold,
(1) for the two stalks imposes the two homology vanishings in (11).
Equivalently one may replace the stalks in (12) by the Q_S and their
rotations, using (8).

The set-generated cotorsion-pair theorem gives a complete large pair
(perp_1 R_can,R_can). It is hereditary. For an explicit verification,
R_can contains the injective G-modules by (12). In a short exact
sequence of complexes whose appropriate terms are in R_can,
coresolvingness of Bhat puts the remaining terms in Bhat. Applying
Hom_A(M,-) componentwise is exact because Ext^1_A(M,Bhat)=0. The
homology long exact sequence therefore proves extension closure and
closure under cokernels of monomorphisms. Thus R_can is coresolving,
which gives Ext^{>0} orthogonality by dimension shifting.

The inclusion

    Psi(Bhat) contained in R_can contained in dw(Bhat)

holds: Hom_A(M,-) is exact on the cycle conflations of an object of
Psi(Bhat). The class is rotation-stable. Consequently this large pair
has core exactly the contractible complexes on Add T, by the input
interval-core argument. Its right class is closed under filtered
colimits, either directly from (11) or from the finite tests (12).

This produces a specific candidate, not a proof of its finite density.

## 7. Exact equivalence at the finite right-class level

Put R_can,f=R_can intersect mod G. It is precisely R_(U_M) under the
finite derived interval correspondence.

**Corollary.** The following are equivalent.

1. R_can,f is the right class of a complete hereditary cotorsion pair
   in mod G.
2. U_M is reflective in D, and every object of left-perp U_M has a
   finite representative on add T satisfying (3).

In either case the finite pair has core contractible add T, and
therefore supplies the finite goodness ascent required by claim 16.

**Proof.** The implication 1->2 is the necessary theorem in the
input periodic derived note. For 2->1, apply Section 5 with U=U_M.
Condition (10) is then automatic. All finite special approximations
are supplied by the displayed cone and horseshoe constructions. QED.

There is a deliberate large-category distinction. Condition 1 concerns
the finite right class, with left class perp_1 R_can,f computed using
finite targets. It does not, without further justification, identify
that left class with (perp_1 R_can) intersect mod G. Consequently this
note does not assert that 1 or 2 implies

    R_can = Ind R_can,f.

The finite pair does have its own complete large extension with core
contractible Add T, by the established finite-to-all-modules theorem.
Identifying that extension with the particular set-generated pair in
Section 6 would require the additional large-target orthogonality or
density statement. No such identification is needed for the finite
goodness conclusion of the corollary.

## 8. The minimal recipe at the dual-number endpoints

Let A=k[epsilon]/(epsilon^2), over any field k.

For (C,V)=(proj A,mod A), the minimal V-envelope of the sole simple
k is its identity. Thus C_k=0, and its minimal core envelope is also
zero. Hence M=0. Formula (11) gives

    R_can=Mod G.

Correspondingly U_M=D and the left complement is zero. The theorem
returns the projective pair, as required.

For (C,V)=(mod A,proj A), the minimal data are

    0 -> k -> A -> k -> 0,
    0 -> k -> A -> k -> 0,

where both injections identify k with epsilon A. Thus M=k and

    R_can={Y in dw(Proj A) : Hom_A(k,Y) is acyclic}.

This class is exactly Proj G, even for arbitrary module cardinalities.
Indeed, identify Hom_A(k,Y) with the subcomplex epsilon Y. For free
components there is a short exact sequence of complexes

    0 -> epsilon Y -> Y --epsilon--> epsilon Y -> 0.

Acyclicity of epsilon Y implies acyclicity of Y. Now write the cycle
sequences as 0->Z_i(Y)->Y_i->Z_(i+1)(Y)->0. Acyclicity of Hom_A(k,Y)
means that Hom_A(k,Y_i)->Hom_A(k,Z_(i+1)(Y)) is onto. Since Y_i is
injective, the Hom/Ext sequence gives Ext^1_A(k,Z_i(Y))=0. Over the
dual numbers this says Z_i(Y) is projective: every module is a direct
sum of copies of A and k, and Ext^1_A(k,k) is nonzero. Therefore all
cycle sequences split and Y is contractible on projectives. The
converse is immediate.

Thus the recipe selects the injective pair at this endpoint. Here
U_M=0 in D_2(proj A)=K_2(proj A). Its left complement is the whole
homotopy category, whose objects already are finite complexes on the
core, and Ac is zero. The corollary applies.

These checks show that the minimal recipe chooses the correct opposite
extremes in the two examples where the uniform degreewise and acyclic
recipes fail. They do not prove success beyond those endpoints.

## 9. Choice dependence and redundant core summands

Minimal special V-preenvelopes in the finite Krull--Schmidt category
are unique up to isomorphism. The minimal V-preenvelope of an object
of C belongs to add T, so it provides the minimal choice in (6).
Consequently the object M above is well-defined up to isomorphism
after these minimal choices. The finite X used in (12) only presents
the already fixed class Bhat, so its choice does not change (11).

For clarity, the effect of nonminimality can be described exactly.
A nonminimal special V-preenvelope of S splits as its minimal one
plus a zero map into an object U of V. Its cokernel is C_S direct-sum U;
since that cokernel belongs to C, U lies in add T. If the next core
envelope is chosen minimally, its extra part is the identity U->U.
The resulting Q_S acquires only the contractible summand D_0(U),
and the final cokernel M_S is unchanged.

In contrast, adding a redundant summand U' in add T to the target of
the second envelope adds the stalk S_1(U') to Q_S and adds U' to M_S.
It imposes the additional requirement that Hom_A(U',Y) be acyclic.
The elementary splitting assertions follow by factoring the two
preenvelopes through each other and using left minimality; the
complement receives the zero map from the source. For the second
envelope, its target and any complement belong to add T.

This dependence is substantial. At the projective endpoint, C_S=0.
Replacing its zero minimal envelope by 0->A adds M_S=A. Formula (11)
then becomes the acyclic right class, exactly the previously recorded
failed finite-density lift over the dual numbers. Minimality is
therefore part of the useful canonical recipe, although Sections
4--7 remain valid for any fixed choices satisfying (5)--(6).

## 10. Remaining step and scope

The arbitrary-module gap is now removed for the explicit finite
candidate: proving reflectivity of U_M and the finite add T
representative condition proves finite completeness by a construction,
not merely by a necessary reformulation. The same construction works
for any smaller U satisfying those two derived hypotheses.

The base special approximations supply all of (5)--(7) and the finite
tests (12). They do not currently establish those derived hypotheses.
In particular, taking U=D without the outer tests is invalid in
general: for V=proj A over the dual numbers it satisfies the internal
derived condition vacuously but yields the failed class dw(proj A).

All construction and sufficiency statements above have full Artin
scope. The endpoint calculation has the stated arbitrary-field dual-
number scope. No universal reflectivity theorem, large-pair density
identification, or proof of PIC is claimed. No computation or data output was used.

## Canonical implications

Claim 37 gains a constructive converse for the explicit finite right class defined by the two-step simple envelopes. The remaining hypotheses are reflectivity and finite core representatives; approximation of arbitrary finite periodic modules then follows. This does not identify the chosen large pair with the finite pair’s extension or prove PIC.
