# Finite torsionfree classes yield graded corners of finite global dimension

Date: 2026-10-24T06:07:28+09:00
Agent: /root/field_reductions; /root (finite-class scope barrier in Section 7)
Status: proved/agent, using the primary-source statements identified below.
Not independently audited or owner-checked.

## 1. Statements and scope

All modules in this note are finite-dimensional left modules. Let A be a
split basic finite-dimensional algebra over an arbitrary field k. A full
subcategory F of mod A is called a faithful torsionfree class if it
contains A and is closed under submodules and extensions. Such a class
is also closed under finite direct sums and direct summands. Say that
F is finite if it has only finitely many indecomposable isomorphism
classes.

**Finite-class theorem.** Suppose F is a finite faithful torsionfree
class. Let M be its basic additive generator, put

    Gamma=End_A(M)^op,       Lambda=gr_rad Gamma,

and let e select the summands of M that are indecomposable A-projectives.
Set B=e Lambda e. There is a finite faithful torsionfree class F' in
mod B and an object correspondence X |-> X# between the indecomposables
of F and F', with the following properties.

1. Projectives correspond to projectives, and the simple residue division
   rings at corresponding indecomposables agree.
2. For every X in F of finite projective dimension,

       pd_B X# = pd_A X.                           (1)

3. If r=max{pd_A X:X in ind F} is finite, then

       gldim B <= r+1,       C(B)=C(A).             (2)

   Consequently det C(A)=1.

Here C denotes the ordinary integral Cartan matrix. The construction is
the specified finite full categorical corner; it is not an arbitrary
algebra with the same matrix. It may omit some original A-simples.

**Finite-support corollary.** Let P be the sum of the indecomposable
A-projectives and put I=rad_modA^infinity(P,P). Then, without a global
dimension assumption,

    I=0
      iff Hom_A(-,A) has finite indecomposable support.           (3)

If in addition gldim A=d<infinity and I=0, the finite-class construction
can be applied to

    F=Filt(Sub A),

where Sub A consists of submodules of finite direct sums of A and Filt
means finite extension filtrations. For d>=1 this gives

    gldim B <= d,       C(B)=C(A),       det C(A)=1.               (4)

The semisimple case d=0 is immediate. Thus CDC holds for this class over
every field, including the split basic finite-field scope.

The finite-class theorem is more general than the corollary: it only
requires a finite faithful torsionfree class and finite projective
dimensions of its objects. It does not require I=0. Conversely, (3)
is an elementary support criterion and does not require finite global
dimension, splitness, or a field beyond the usual Artin setting.

These statements do not prove that the ambient radical limit B_infinity
has finite global dimension whenever A does. They produce a selected
finite corner. In particular, no identification of this selected corner
with B_infinity is assumed.

## 2. Finite projective support and the class Filt(Sub A)

First prove (3). If I=0, the descending chain of finite-dimensional
spaces rad^n(P,P) is eventually zero. Fix m with rad^m(P,P)=0. For an
arbitrary module X, an indecomposable projective Q, and
f in rad^m(X,Q), take an ordinary projective cover pi:P_X->X. The map
f pi lies in rad^m(P_X,Q), which is zero because P_X is in add P.
Since pi is an epimorphism, f=0. Thus

    rad^m(X,Q)=0 for every X and every projective Q.              (5)

For a fixed indecomposable Q, only finitely many indecomposables X
can have Hom(X,Q)/rad^m(X,Q) nonzero. This follows by iterating right
almost split maps into Q and their finitely many indecomposable source
summands for m steps: outside the resulting finite predecessor list,
every map into Q factors through m radical maps. At a projective target
its radical inclusion is the right almost split map. Combining with
(5), Hom(-,Q) has finite support, and hence so does Hom(-,A).

Conversely suppose this support is finite, and let C be its full
additive category. It contains all projectives. Its radical is nilpotent;
choose a nilpotency exponent m. A nonzero composite of m radical maps
between indecomposables ending in a projective has every partial suffix
nonzero. Every intermediate therefore maps nontrivially to A and lies
in C. This would be a nonzero product of m radical maps in C, a
contradiction. Hence rad^m(-,P)=0, proving I=0.

Now set T=Sub A and F=Filt(T). Intersecting a T-filtration with a
submodule gives a filtration whose factors are submodules of the old
factors. Since T is closed under submodules, F is closed under
submodules. Splicing filtrations proves extension closure. Thus F is a
faithful torsionfree class.

Every nonzero object X of F has a nonzero torsionless quotient: take
the last nonzero factor in a defining filtration. That quotient embeds
in A^s, so composition with a suitable coordinate gives a nonzero map
X->A. Consequently every indecomposable object of F lies in the
support in (3). If I=0, that support is finite, and F is finite.

If gldim A=d>=1, every T in Sub A fits into

    0 -> T -> A^s -> Z -> 0.

Dimension shifting gives pd_A T<=d-1. Successive extensions preserve
this bound, so

    pd_A X<=d-1 for every X in F.                                (6)

This proves that (2) implies (4), once the finite-class theorem is
established. It also explains why all positive source syzygies are
contained in the constructed finite class.

## 3. Radical grading and the canonical torsionfree realization

We use Iyama's theorem on artinian strict tau-categories, in exactly
its finite faithful torsionfree-class scope. Its source statements are
listed in Section 8. Since F has additive generator M, the equivalence

    F ~= proj Gamma

identifies F with a strict tau-category. Iyama's radical-grading theorem
shows that D=proj Lambda is again a strict tau-category and preserves
the two tau-sequences, their object multiplicities, and their boundary
sets. Concretely, if the right tau-sequence at X gives a simple
Gamma-module resolution

    0 -> Q_(tau+ X) -> Q_(theta+ X) -> Q_X -> L_X -> 0,

the radical-layer theorem yields the graded resolution

    0 -> (gr Q_(tau+ X))<2>
      -> (gr Q_(theta+ X))<1> -> gr Q_X -> L_X -> 0.

Its maps have positive degree, so it remains minimal after forgetting
the grading. Applying the same statement to the opposite algebra
handles the left tau-sequences. Also

    End_D(Q_X#)/rad ~= End_A(X)/rad.                             (7)

By Iyama's realization theorem, D is equivalent to a finite faithful
torsionfree class over some Artin algebra B'. Its indecomposable
projective boundary objects are precisely the projective B'-modules;
the boundary identification is also proved directly in Section 4.
Since the boundary was preserved, Q=Lambda e maps to a projective
generator of mod B'. Morita theory therefore identifies the realization
with the canonical k-linear functor

    H=Hom_Lambda(Lambda e,-):D -> mod B,
    B=e Lambda e.

Its image F' is a finite faithful torsionfree class. Write

    X#=H(Q_X#).

This functor is fully faithful on D, by the faithful torsionfree
realization; thus the X# are pairwise nonisomorphic indecomposables.
This conclusion is specific to the finite torsionfree category just
constructed. It is not claimed for arbitrary finite full categories,
dimension caps, or the entire ambient graded module category.

## 4. The exact-category boundaries agree with the tau boundaries

The next verification is needed before applying the extriangulated
stable-category theorem. Give F the exact structure inherited from
mod A, and give F' the one inherited from mod B.

For any faithful torsionfree class E in mod R, ordinary projective
covers and their kernels lie in E. Hence E has enough projectives,
and its exact-projective objects are exactly the ordinary R-projectives:
a nonprojective X has a nonsplit cover sequence

    0 -> Omega_R X -> P_X -> X -> 0

inside E. At an ordinary projective Q the radical inclusion rad Q->Q
is right almost split in E, with zero kernel. Hence tau+ Q=0.

For a nonprojective X, its projective cover factors through the right
almost split map theta+ X->X. Therefore this latter map is an ordinary
epimorphism. Its ordinary kernel lies in E by submodule closure and
is its categorical kernel. Consequently the right tau-sequence is an
actual nonsplit short exact almost split sequence

    0 -> tau+ X -> theta+ X -> X -> 0.                           (8)

In particular its left term is not exact-injective.

The left boundary also agrees with the exact-injective boundary. One
direction follows from (8) and the inverse-bijection property of tau:
if tau- X is nonzero, then X is the left term of a sequence (8), so
is not exact-injective. For the other direction, suppose X is not
exact-injective and choose a nonsplit inflation i:X->Z with cokernel
W in E. Let f:X->theta- X be its left source map. There is h with
i=h f. If tau- X=0, strictness says that f is an epimorphism in E.
Writing p:Z->W, the equality p h f=0 would imply p h=0. Thus h=i s
for some s:theta- X->X, and cancellation of i in i=i s f gives
s f=1_X. This contradicts that f is a source map in the radical.

It follows that the tau-quiver data of E, with both boundaries, are
exactly its Auslander--Reiten data as an exact category. In particular
E has almost split extensions, enough projectives, and source morphisms.
This applies to both F and F'. It addresses the warning in INP that
the tau-category and extriangulated boundary sets need not coincide
for an arbitrary extriangulated category.

## 5. Stable Hom lengths and actual kernel multiplicities

Let underline F denote the quotient of F by maps factoring through
ordinary A-projectives, and define underline F' similarly. By INP's
Theorem 7.15(2), both stable categories are tau-categories, and their
valued tau-quivers are determined by the exact AR data. Section 4 and
the preserved tau-sequences in Section 3 show that these data agree.

Both stable categories have finitely many indecomposable objects and
finite-dimensional Hom spaces; their radicals are nilpotent. INP's
radical-layer length formula therefore shows that the lengths of
corresponding stable Hom spaces as modules over the local source
endomorphism rings agree. The residue division rings agree by (7),
and a projective-factorization ideal is radical at a nonprojective
indecomposable. Multiplying length by the k-dimension of this residue
division ring gives

    dim_k underline Hom_A(X,M)
      = dim_k underline Hom_B(X#,M#)                            (9)

for X,M in F. On each side the stable Hom is computed in the ambient
module category: all maps between these objects already belong to the
full torsionfree class, and all ordinary projectives belong to it.

Here is the kernel comparison, with its actual exact maps. For a
projective cover P_M->M inside F, its ordinary kernel sequence gives

    0 -> Hom_A(Y,Omega_A M) -> Hom_A(Y,P_M)
      -> Hom_A(Y,M) -> underline Hom_A(Y,M) -> 0                 (10)

for every Y in F. The last quotient has this description because every
map from a projective to M lifts through the cover. The analogous
sequence holds for the B-projective cover of M#, since its kernel
lies in F'.

For an indecomposable X in F, define

    delta_X h=h(X)-h(theta- X)+h(tau- X),
    w_X=dim_k(End_A(X)/rad End_A(X)).

The strict left tau-sequence gives the exact Hom sequence

    0 -> Hom_A(tau- X,N) -> Hom_A(theta- X,N)
      -> rad_F(X,N) -> 0.

Thus, for h_N(Y)=dim_k Hom_A(Y,N),

    delta_X h_N=w_X [N:X],                                      (11)

where [N:X] is the indecomposable summand multiplicity. Let
u_M(Y)=dim_k underline Hom_A(Y,M). Taking dimensions in (10), then
applying (11), yields for nonprojective X

    [Omega_A M:X]
      =-[M:X]+delta_X u_M/w_X.                                 (12)

This is Chen--Guo's local syzygy-multiplicity argument, applied here
to the finite faithful torsionfree exact categories. Every object and
kernel in (10)--(12) belongs to the corresponding category, as required.
The right side is preserved by (7), (9), and the left tau-data, so

    [Omega_A M:X]=[Omega_B M#:X#]
      for every nonprojective indecomposable X in F.            (13)

Since all B-kernel summands belong to F', (13) detects every
nonprojective kernel summand, rather than only a selected subcollection.

## 6. Projective dimensions, the Cartan matrix, and determinant one

Induction on pd_A M proves (1). Projectives correspond by Section 4.
If pd_A M=1 and M is indecomposable nonprojective, (13) says that its
B-syzygy is projective; this syzygy is nonzero because M# is
nonprojective. For pd_A M>=2, the nonprojective summands of Omega_A M
have maximal projective dimension pd_A M-1. By induction and (13),
the same holds for Omega_B M#. Projective summands do not change
this maximum. Direct sums then give (1) for every M in F of finite
projective dimension.

Every B-simple S has Omega_B S in F', because F' contains B and is
closed under submodules. If r is as in (2), equation (1) gives
pd_B Omega_B S<=r. Therefore gldim B<=r+1.

The algebra B has a finite nonnegative grading with semisimple
degree-zero part. For original indecomposable projectives Pi,Pj,
its Peirce block is the associated graded of Hom_A(Pi,Pj) for the
finite radical filtration induced from F. Thus its total dimension
equals dim_k Hom_A(Pi,Pj). Since A is split basic, these are precisely
the Cartan entries, with a possible common transpose from conventions.
This proves C(B)=C(A).

For completeness, finite global dimension of B gives a polynomial
inverse over Z[t] of its graded Cartan matrix C_B(t), by alternating
the graded projective resolutions of its simples. All shifts are
nonnegative, and C_B(0)=I. Hence det C_B(t) is a unit of Z[t] with
constant term one, so is identically one. At t=1 this gives

    det C(A)=det C(B)=1.

Together with (3) and (6), the finite-support corollary follows.

## 7. What remains separate

The hypothesis I=0 forces the existence of the finite torsionfree
class used here. It is not asserted to be necessary: the finite-class
theorem can apply when I is nonzero.

The selected finite corner is formed using the intrinsic radical of
F=Filt(Sub A). Its grading need not be the ambient categorical radical
grading. The argument has not identified it with B_infinity, nor
shown that every sufficiently large finite enlargement has finite
global dimension. Claim 82's retraction theorem alone does not supply
this missing implication: a finite-global-dimension selected corner
need not contain the finite witnesses required for the limiting
retraction. Equal underlying dimensions when I=0 do not establish
that the two radical filtrations agree.

Thus the unconditional general questions about B_infinity and universal
finite repair remain open. The completed result here is a finite
construction and CDC theorem under the stated finite torsionfree-class
hypothesis, together with the exact sufficient condition I=0.

### A finite faithful torsionfree class need not exist

The following additional scope deduction is by /root, using the existing
constructing-agent source and modules of [Claim 74](2026-10-24-032233-original-cover-strictness-fails-at-every-dimension-cap.md), Sections 1--3 and 5.
That fifteen-dimensional algebra A has global dimension two and a
projective P_c whose radical contains the old Kronecker module

    M=(k,k; a=1, b=0).

For every l>=1, the old-vertex module

    R_l=(k^l,k^l; a=1, b=J_l)

is also an A-module, with zero spaces at the two added vertices. Here
J_l is one nilpotent Jordan block. Its common invariant flag at the two
old vertices gives an A-module filtration with l factors isomorphic to M.
Its endomorphism ring is k[J_l], which is local; hence R_l is
indecomposable. Their dimensions 2l distinguish them. These statements
hold over every field, as do the supplied source algebra and inclusion
M->P_c; no field-finiteness assumption is used here.

Any faithful torsionfree class contains P_c, therefore its submodule M,
and therefore every iterated extension R_l. Consequently no such class
can be finite for this A. Equivalently, its smallest faithful torsionfree
class Filt(Sub A) is infinite.

This prevents the finite-class construction from being a universal route
merely by choosing a different faithful torsionfree class. It is compatible
with [Claim 74's finite full corners](2026-10-24-042301-full-dimension-caps-raise-global-dimension-from-two-to-three.md), which have global dimension three over every finite field: those
finite categories need not be closed under all submodules and extensions.
A general construction must retain that additional flexibility or use
another source certificate.

## 8. Primary sources and method credit

The local catalog was checked first. Source reading below checks the
hypotheses needed for the new argument; it is not an independent audit
of previous agent proofs.

1. Osamu Iyama, *The relationship between homological properties and
   representation theoretic realization of Artin algebras*,
   arXiv:math/0307392v1; published in Trans. Amer. Math. Soc. 357
   (2005), 709--734, DOI 10.1090/S0002-9947-04-03482-8.
   Local TeX: `references/items/arxiv/math0307392v1/source/TAU4new.tex`.
   The statements used as literature are:

   * Definition 1.2 and Proposition 1.2.1: faithful torsionfree classes,
     lines 350--379.
   * Example 1.3.2(1): finite (hence contravariantly finite) torsionfree
     classes are strict tau-categories, line 407.
   * Theorem 2.1, lines 451--466: finite strict tau-categories are
     realizable as faithful torsionfree classes.
   * Theorem 2.5 and Lemma 2.5.1, lines 560--570: radical grading
     preserves strictness and the displayed simple-resolution layers.
   * Section 3.2(2), lines 652--671: the canonical realization selects
     the tau-projective boundary and realizes it as the ordinary
     projectives. Section 4 above also proves the required boundary
     statement in the present setting.

   Versioned primary source: [Iyama, math/0307392v1](https://arxiv.org/abs/math/0307392v1).

2. Osamu Iyama, Hiroyuki Nakaoka and Yann Palu, *Auslander--Reiten
   theory in extriangulated categories*, arXiv:1805.03776v3.
   Local TeX: `references/items/arxiv/1805.03776v3/source/arxiv-source.tex`.
   The exact-category results used as literature are:

   * The boundary warning, lines 2410--2421; its potential mismatch is
     resolved for the present categories in Section 4 above.
   * Definition 7.6, lines 2449--2485: radical-layer recursions from
     the valued tau-quiver.
   * Theorem 7.15(2), lines 3525--3532: an exact category with almost
     split extensions, enough projectives and source morphisms has a
     stable tau-category determined by its exact AR data.
   * Corollary 7.21(3), lines 3727--3760: the stable Hom length formula
     when the stable infinite radical vanishes. Our stable categories
     have finite additive generators, so their radicals are nilpotent.

   Versioned primary source: [Iyama–Nakaoka–Palu, 1805.03776v3](https://arxiv.org/abs/1805.03776v3).

3. Chen--Guo, *The Cartan determinant conjecture for representation-
   finite Artin algebras*, arXiv:2610.14638v2, local
   `references/items/arxiv/2610.14638v2/source/main.tex`.
   The method being extended is their radical-graded realization and
   stable-Hom recovery of syzygies: lines 180--243, 270--282, and
   284--337, especially the exact cover sequence and local
   multiplicity formula at lines 300--327. That paper's theorem is
   for representation-finite Artin algebras. The finite faithful
   torsionfree-class extension, the boundary verification, and the
   finite-support construction in this note are the constructing
   agent's arguments, not claims attributed to their theorem.

   Versioned primary source: [Chen–Guo, 2610.14638v2](https://arxiv.org/abs/2610.14638v2).

No computation or data output is used for this proof. Claim 52's standard representation-finite host theorem is
a different hypothesis: the present argument directly uses a finite
faithful torsionfree class and does not construct a standard
representation-finite host.
