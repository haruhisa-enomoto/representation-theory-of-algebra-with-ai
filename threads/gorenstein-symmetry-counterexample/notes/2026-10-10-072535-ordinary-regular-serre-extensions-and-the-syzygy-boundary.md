# Ordinary regular/Serre extensions and the remaining syzygy boundary

Date: 2026-10-10T07:25:35+09:00
Agent: /root; constructing agent /root/adjoint_construction

Constructing agent: `/root/adjoint_construction`.
Status: `proved/agent` for the extension obstruction, using the exact
nine-pair rational certificate below; not independently audited or
owner-checked. The final syzygy candidate has an OPEN kernel test.

Use the fixed rational A25, its exceptional block B0=thick(E,F,G),
phantom P=B0^perp, inclusion j, and adjoints l⊣j⊣r. The task is to
find an ordinary A–A bimodule N for which

    U_N=l(N⊗_A^L−)j

has a nonzero killed object without being the zero functor. This note
rules out a class of genuinely coupled ordinary extension diagrams,
then gives an explicit ordinary candidate outside that class. It does
not produce a killed phantom object or a finite regular side.

## 1. The existing finite computational discriminator

The existing [rational nine-pair certificate](../../../results/gorenstein-symmetry-counterexample/a25-injective-projective.md) gives

    Hom_A(I_i,P_j)=0=Ext¹_A(I_i,P_j), 1≤i,j≤3.             (1)

It uses the source-faithful QPA engine over Q and covers precisely these
nine pairs. The source manifest supplies the frozen output, exact
conventions, engine version, and standalone replay program. Its vectors
are

    P1=(1,4,13), P2=(0,1,5), P3=(0,0,1),
    I1=(1,0,0), I2=(4,1,0), I3=(13,5,1).

This note uses that existing finite certificate. No new durable data
or independent audit is claimed. The construction below uses both its
Hom and Ext¹ vanishing, whereas the earlier direct-cube application
needed only Hom.

## 2. Both cross-extension groups of bimodules vanish

Equation(1) gives

    Hom_A(DA,A)=0=Ext¹_A(DA,A).

Consider any bimodule short exact sequence

    0→A→N→DA→0.

It splits as a left-module sequence. Its left-linear splitting is
unique because Hom_A(DA,A)=0. For every a∈A, compare the splitting
after right multiplication by a on its source and target. Their
difference is a left-linear map DA→A, hence zero. Thus the splitting
is right-linear too, and

    Ext¹_(A^e)(DA,A)=0.                                   (2)

The opposite ordered extension group also vanishes:

    Ext¹_(A^e)(A,DA)=D HH_1(A)=0.                         (3)

Here the final vanishing needs no new literature or computation. Let
R=k e1⊕k e2⊕k e3. The normalized relative Hochschild chain complex
has degree-n term A⊗_(R^e)(rad A)^(⊗_R n). For n>0 a nonzero term
would require a cyclically composable string containing a radical
path. The directed quiver1→2→3 has no such string. All those chain
terms are zero. The separability of R makes this the ordinary
Hochschild homology. Dualizing the bimodule bar resolution gives
the first equality in(3).

These are actual splitting assertions for ordinary bimodule
extensions. They do not just say that the induced maps vanish on K0.

## 3. The entire finite A/DA-filtered family is conservative

Let F_A be the ordinary extension closure of A and F_D the ordinary
extension closure of DA. Induction on finite filtrations and the
long exact Ext sequences applied to(2),(3) give

    Ext¹_(A^e)(F_A,F_D)=Ext¹_(A^e)(F_D,F_A)=0.              (4)

Any ordinary bimodule N filtered by copies of A and DA consequently
splits as N_A⊕N_D, with N_A∈F_A and N_D∈F_D. One proves this by
induction on a chosen filtration: at each extension by A or DA, the
extension class has zero component in the other family by(4), so
that summand splits off.

The projected return of A is Id_P. The projected return of DA is

    T=l S_A j=S_P^(-1) r S_A² j.                          (5)

The recorded conservative U2=r S_A²j discriminator therefore makes
T conservative. This is an existing source result, used without
independent audit.

There is a concrete reason why a same-type ordinary filtration stays
conservative here. For fixed X∈P, applying derived tensor, then l,
turns an A-filtration into a finite succession of triangles with
successive quotients X, and a DA-filtration into one with successive
quotients TX. Embed these triangles with j in Db(A). If X≠0, let d
be the highest nonzero ordinary cohomology degree of X, or of TX for
the second family. Every previous filtration stage has cohomology
zero above d. The long exact sequence at the final stage therefore
surjects its degree-d cohomology onto the nonzero degree-d cohomology
of its last quotient. That stage cannot vanish. This induction does
not assume that arbitrary extensions of conservative functors are
conservative.

Hence U_N is conservative for every nonzero ordinary A/DA-filtered N.
Self-extensions may be nonsplit; their actual extension maps are
retained by the triangle argument. No nonzero killed phantom object
can be obtained in this entire ordinary extension family.

The recorded inverse-Serre discriminator also says that

    T^R=r S_A^(-1)j=U_(-1)

is conservative. Taking right adjoints reverses each of the preceding
exact triangles without shifting its filtration quotients. The
right-adjoint functor therefore has a finite filtration by Id or T^R,
and the identical highest-cohomology argument proves U_N^R
conservative. This uses the existing U_(-1) proof, not a new audit or
an inference from forward conservativity.

The complete bridge's fixed nonzero reverse seed r S_A^(-1)(B0)
survives, giving an infinite LEFT regular dimension. The complete
bounded-mortality transfer then gives an infinite RIGHT regular
dimension too. Both complete tests, including forward evaluation
defects, are retained by that transfer. Thus every nonzero ordinary
A/DA-filtered bimodule gives two infinite sides in this bridge.

## 4. A concrete syzygy candidate outside the filtered family

Let p1,...,p13 be a basis of the length-two path space e3 A e1, and
let phi1,...,phi13 be the corresponding functionals in e1 DA e3.
Define the actual bimodule epimorphism

    epsilon:(A e1⊗_k e3 A)^13→DA,
    epsilon_alpha(u⊗v)=u phi_alpha v,

and let

    N=ker(epsilon)=Omega¹_(A^e)(DA).                      (6)

This is the minimal bimodule projective cover. Indeed the two-sided
socle of A is precisely e3 A e1: the b5 map on the a-arrow space is
injective, and right multiplication by a4 on the b-arrow space is
injective. For the latter claim, a combination of the seven relations
supported only on b_j a4 has coefficients1,2,3,7 zero from its a2/a3
entries; the b4a1 entry then forces coefficient6 zero, the b4a2 entry
forces coefficient4 zero, and the b3a2 entry forces coefficient5 zero.
The b5-injectivity calculation was already given in the singular
retraction construction. No shorter path can therefore lie in the
two-sided socle. Dualizing identifies the top of DA with the13 chosen
maximal-path functionals. This proves the asserted cover and its
surjectivity.

The cover has dimension13·18·19=4446, so N has dimension4421.
These sizes are only formulas; no4421-dimensional module has been
allocated. Formula(6) gives its ordinary left and right actions and
the actual evaluation map completely.

Derived tensoring(6) and applying l gives the exact return triangle

    U_N X → l(P1)⊗_k(e3jX)^13
             --l(epsilon_X)--> l S_A jX → U_N X[1].        (7)

The middle map is induced by the thirteen maximal-path functionals.
It has not been replaced by an arbitrary map between the displayed
objects. The compact right adjoint remains

    U_N^R=r RHom_A(N,−) j.                                (8)

A nonzero killed object for this candidate is therefore exactly a
nonzero X∈P for which the specified middle map in(7) is an
isomorphism. The diagonal support and coupling in N avoid the
zero-diagonal and quotient closures. The target of that map is
l S_A j, which is conservative but is not established to be an
autoequivalence. Thus the finite split-rank correction lemma for
an autoequivalence does not directly settle(7).

No such X has been constructed, and no conservativity proof for(7)
is claimed. This is the precise remaining kernel test, rather than
an asserted new counterexample candidate with a finite side.

There is a useful distinction from the other projection: applying r
instead of l to(6) gives

    r(N⊗_A^L−)j → rP1⊗_k(e3j)^13 → S_P.

The finite split-rank correction lemma applies because the last term
is the intrinsic Serre equivalence S_P. Hence this RIGHT-projected
return and its right adjoint are conservative. It does not decide(7):
ker l=B0 and ker r=S_A B0 are different, so replacing one projection
by the other would discard precisely the unresolved block leakage.

## 5. Complete ordinary seed interface remains compulsory

For the ordinary bridge take F=DN. Its two ordered evaluation defects
are

    Cone(DN⊗_A^L N→DA),
    Cone(N⊗_A^L DN→DA).

Both are retained. The complete forward seed is l a S_Gamma² H, not
only the exceptional-block image, and the fixed reverse category is
r S_A^(-1)(B0). Even a positive solution of(7) would be only an
ingredient: one still needs mortality of all complete forward seeds
and persistent reverse seed, or the opposite orientation. None of
those regular-dimension conclusions is established for(6).

## Recorded inputs

[recorded inverse/second-Serre conservativity](2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md);
[complete shortcut tests](2026-10-10-063836-ordinary-bimodule-shortcut-and-complete-return-tests.md);
[b5 path independence](2026-10-10-070547-singular-two-layer-retraction-and-both-ordinary-twists.md).
