# What fails when the hull has no projective generator?

Date: 2026-12-31T19:50:36+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Assume familiarity with finite modules, torsion pairs, two-term
projective complexes and the HRS tilt. Work over an algebraically
closed field k. The algebra may have relations
and infinite global dimension.

Let A be a basic finite-dimensional algebra and W a sincere finite
right module. All modules are finite unless explicitly indicated. Use Hom for perpendiculars and fix

    V_W = {}^⊥W.

Call a finite left module admissible if tensoring its minimal
projective presentation by W gives an injection.

**Theorem.** If V_W is not functorially finite, there are arbitrarily
many pairwise nonisomorphic admissible indecomposables of bounded
length such that every admissible quotient of any mixed sum splits.
The bound is independent of the number of types and summands.

To see why the hypothesis concerns the missing end, take a
deflation-closed additive family T with finitely many indecomposable
types in an essentially small, idempotent-complete, Hom-finite
k-linear extriangulated category with bilinear extensions and
enough projectives. Write Z for the targets of deflations from
zero. Use the algebra of a basic generator of T/[Z], and take
W=D Hom(p,−)|T, where D is k-duality and p is projective with
a deflation onto a generator of T. Evaluation on W detects
deflations by lifting and cancellation, so W is sincere after
removing Z. The defects vanishing on Z are exactly V_W.
A [projective generator of the hull](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md)
exists exactly when this torsion class is functorially finite,
using also [passage to the quotient by Z](2026-12-29-081457-both-approximations-to-a-hull-from-one-module-category.md).

The issue is how to find the left modules when the generator
does not exist. We will use ordinary ranks and approximations
to find a category of maps between projectives with two properties.

* The differences of the projective terms span a line.
* Every nonzero object has a self-extension.

The first property makes one tensor functor sufficient to recognize
isomorphisms. The second lets us vary the presentation without
keeping a common indecomposable summand. We explain the return to
the original category in §7.

## 1. A reason to invert a map

For f:P → Q between finite right projectives put

    f(X) = Hom(f,X),         J(f) = {X | f(X) is invertible},
    D(H) = {f | H belongs to J(f)}.

J(f) is wide by the snake lemma. Take D(H) up to homotopy, so
isomorphisms of projectives give zero objects. Rigidity of f
means Hom(f,f[1])=0, equivalently f(coker f) is onto by lifting
through the projectives. For an ordinary module X use [X] for
its composition vector. The index of f is the additive function

    a = [Q]−[P],      a(X) = dim Hom(Q,X) − dim Hom(P,X).

This identifies the split projective lattice with the integral
dual of the composition lattice. The **rank of D(H)** is the
dimension of the span of its indices.

Suppose we find H whose class is that of a submodule of a sum of
W. If f inverts H and f(W) is injective, the left module

    N = coker(f*),       (−)* = Hom_A(−,A),

is admissible. Evaluation on a right module agrees with tensoring
by the dual presentation. Now H ⊗ N=0. This passes to any quotient M
of any sum of copies of N. Thus H tensors the minimal presentation
of M to a surjection. If M is admissible the submodule of the sum of
W gives an injection on this presentation. The dimensions are the
same for the two tests, so H gives an isomorphism.

This is why we insist on the composition vector. It forces all
admissible quotients to remain in the category where we can
recognize isomorphisms.

## 2. Two facts about ranks

For X denote by I(X), R(X), C(X) the cones of indices permitting
injection, surjection, respectively inversion on X. A rational
index is permitted if some positive multiple is realized. Use the
closures for real indices. In particular C(X)=I(X) ∩ R(X).

Here are the rank facts used below. They follow from
[divisibility of the maximum rank](2026-12-31-193031-one-cyclic-shift-for-ranks-and-splitting.md#2-ranks)
and [taking traces of cokernels](2026-12-31-181816-the-torsion-pair-obtained-by-taking-traces-of-cokernels.md#1-the-trace-of-a-cokernel).
We give the needed details to specify the numerical input.

**Optimal ranks.** Use disjoint projectives P,Q for an integral
index a. Maximize rank on X on m copies of these terms, dividing
by m. The maximum over all m is attained for all sufficiently
large m. We can meet any finite list of such maxima at once
by nonvanishing of minors. Common summands in the terms have
no effect on minimum kernel and cokernel dimensions since we may
simultaneously make the common diagonal block invertible and cancel.

For a map attaining the maximum there is an exact sequence

    0 → L → X → Y → 0

on which that map evaluates surjectively on L and injectively
on Y. In fact L is obtained by taking images of maps from the
cokernel of the chosen map, then repeating on the quotient.
Thus L is filtered by quotients of sums of that cokernel.
Dividing by m, the minimum kernel and cokernel dimensions on X are

    κₐ(X)=a(L),        γₐ(X)=−a(Y).                                 (1)

Both functions are subadditive in a by direct sum, and homogeneous
by taking common multiples. They extend continuously to real
indices by bounding differences along each coordinate. There
are only finitely many possible classes in (1), uniformly for
bounded length. Hence the cones are rational polyhedral and only
finitely many occur at bounded length. Indeed each function chooses
a linear form from a finite list, so is linear on each chamber
of their comparisons. The formulas with some submodule and quotient
still hold at real indices. Injection passes to submodules and
surjection to quotients, also by continuity there.

A useful consequence is that R(X) contains a neighbourhood of a
if a is strictly positive on nonzero quotients of X, using (1)
and the finite list. Conversely at an interior point we may
subtract a small multiple of ordinary length while retaining
surjection, which gives the strict bound. The dual statement
holds for I(X).

**Uniformity over all lengths.** At a fixed integral a, write
plus for modules permitting surjection and minus for modules
permitting injection. Write J for modules permitting both.
There is a finite list of integral vectors of strictly positive value
such that the class of every plus module is a sum of vectors
from that list and classes in J.

Here is an ordinary module proof. Plus is closed under quotients
and extensions and minus under submodules and extensions. Each
module has a plus submodule with minus quotient by (1). For a
fixed plus module D consider maps

    X → D,        X plus,       kernel minus.                       (2)

Each [X] is a vector from a fixed finite list depending on D,
plus the class of a member of J. Allow zero in the list. Prove
this simultaneously with the dual statement for maps from a fixed
minus module to minus modules with plus cokernel. Induct on |a(D)|. In (2) one has 0≤a(X)≤a(D), and value zero means
X belongs to J. This also gives the base case.

Choose u:Z → D as in (2) minimizing a(Z)>0 when possible.
Set K=ker u, C=coker u. Both −a(K) and a(C) are smaller than
a(D). For maps as in (2) into Z the assertion already holds.
Indeed composing with u still gives a map as in (2), so positive
value must equal a(Z). Then kernel and cokernel have value zero.
The kernel is in J and the image is plus of bounded length.

Given (2), choose a plus submodule X₀ of ker(X → C) with minus
quotient there. The induced X/X₀ → C is as in (2). Form the
pullback B=X₀ ×_D Z and choose a plus submodule B₀ with minus
quotient. We have maps

    B₀ → Z with minus kernel,      K → B/B₀ with plus cokernel.

Indeed the first kernel lies in ker(X → D), and the second
cokernel is a quotient of X₀ since B → X₀ is onto. Apply the
assertion for Z and induction for C and K to

    [X] = [X/X₀] + [B₀] + ([B/B₀]−[K]).                           (3)

Only the fixed vector [K] is subtracted. Thus this is another
finite list plus classes in J. This completes the induction.

For D take the sum of the plus submodules of an injective
cogenerator. Embed any plus module into a sum of copies of D.
At the first projection take a plus submodule of the kernel with
minus quotient there. The quotient of our module by that submodule
is as in (2), and the submodule embeds into the remaining copies.
Repeat. The terms of value zero already belong to J, giving the
assertion on all plus modules.

In particular if an additive function c is nonnegative on J then

    a+εc belongs to R(X) for every X with a in R(X)                  (4)

for all sufficiently small ε>0 with one common bound. Indeed it
is nonnegative on all plus modules by the finite list. Apply
(1) since their quotients are plus too. This is the only uniform
perturbation we need.

## 3. Finding the first modules to invert

We use two elementary properties of C(X). At a rational point x
choose a map f realizing inversion. A submodule L of X inverts
f exactly when x(L)=0, since f(L) is injective. In particular
the simple factors of X in J(f) depend only on x. Denote their
sum without repetitions by B. Then

    C(B) is the smallest face of C(X) containing x.
    Its span consists of the functions zero on each summand of B.

Indeed take a composition series in J(f). Requiring equality
on its submodules cuts out the face C(B) by exactness. For
each simple factor all nonzero proper submodules have strictly
negative value at x. The finite possibilities in (1) preserve
inversion near x in the indicated span. The same argument gives
the same factors throughout the relative interior of the face.
If X is sincere even I(X) is pointed, since opposite indices
there give equality on an ordinary composition series of X.

We can choose a sincere direct sum S of pairwise nonisomorphic
submodules Sᵢ of W with

    C(S) ⊆ I(W),      the Sᵢ simple in J(f) for one f in D(S).      (5)

Start with the injection requirement on W. Keep one list for
inversion, initially empty, and one for injection. At a relative
interior point of the common cone the first list consists of
distinct simples as above and all injection requirements are
in the ordinary interior. Initially use −[A].

Replace members of the second list by submodules keeping the
cone unchanged, minimizing the counts in decreasing order of
length. If B remains, there is a rational point attaining every
requirement except injection on B but attaining injection on all
its proper submodules. Otherwise we could replace B by these
submodules, using just a finite list by §2. On the segment from
the interior point to this witness, stop at the last point
permitting injection on B. Every other injection requirement,
including on nonzero proper submodules of B, is still interior.
By (1) some nonzero submodule of B must now have value zero,
so it is B itself. Move B to the inversion list. The earlier
simples stay simple along the open segment and B is new by the
original strictness. The dimension has dropped.

At termination we obtain (5). Pointedness forces sincerity
since an absent simple type would give a line. In fact the sum
embeds in W. Choose one f inverting the list and giving injection
on W at the same point. The image of the sum in W belongs to
J(f) by surjectivity on quotients and injectivity on submodules.
The distinct simple subobjects there have direct sum.

We recall an [approximation fact](2026-12-31-184449-enough-projectives-among-the-maps-inverted-by-a-semibrick.md#2-what-one-approximation-does-to-the-shifted-simples).
For a functorially finite torsion class M take a minimal left
M-approximation A → E and its target's minimal presentation e.
Then M=Fac E, e is rigid, e(X) is onto on M and e inverts each
X whose shift is simple in the tilted heart

    H(M)=M^⊥[1] ∗ M.

Here Fac uses quotients of finite sums and the subobject comes
first in ∗. For M={}^⊥S the Sᵢ[1] are such simples since the summands are pairwise
Hom-orthogonal bricks, being distinct simples in one J(f). We also use that a rigid map realizes every
attainable requirement on its ray, by the open orbit of its
powers after adding identities. This follows by
[solving the equations for a change of basis](2026-12-31-184449-enough-projectives-among-the-maps-inverted-by-a-semibrick.md#1-the-cokernel-of-a-projective-generator).

Consequently V={}^⊥S fails functorial finiteness. Otherwise
e inverts S, hence e(W) is injective by (5) and rigidity. This
makes V=Fac E contained in V_W. The reverse inclusion holds
since the Sᵢ embed into W.

## 4. A finite list of maps

We prove the following implication for **any** sincere S.

> Suppose each rank one category D(H) with H containing S
> as a summand and [H]=m[S] contains a nonzero rigid object.
> For each f in D(S), both Filt Sub B and Filt Fac B are
> functorially finite, for B the distinct simple factors
> of S in J(f).

Here Filt denotes extension closure and Sub uses submodules
of finite sums. The implication will give our required H by (5)
and §3, since the two halves of a torsion pair are functorially
finite together. Its [converse and poset version](2026-12-31-191903-finitely-many-categories-of-inverted-maps-or-a-descending-chain.md)
are useful independently.

First replace the hypothesis by the following finite list condition.

    A finite list of maps in D(S) suffices to generate every C(H)
    as above, using the indices of the listed maps in D(H).          (6)

To prove this, take an extreme ray of C(H). Take all simple
factors of H there, with repetitions, as another module H′.
Then C(H′) is that ray by §3. We may append S, since inverting
H′ already inverts S. The hypothesis gives a rigid e on the
ray inverting H′. The simple classes of J(e) are independent
in the ordinary lattice. Indeed J(e)[1] is Serre in the length
heart H(Fac coker e) by the nonnegative index of e there.
Here Fac coker e is a torsion class by rigidity, and value zero
in the heart means exactly J(e)[1] by evaluation.

Thus H and Sᵐ have the same simple multiplicities in J(e).
The factors of S already cut out this ray, so it is extreme in
C(S). Take one rigid map for each such ray. It works for every
H requiring that ray by rigidity, giving (6).

Conversely (6) implies the hypothesis. We use here the following
part of the [rank one argument](2026-12-31-191457-rigidity-and-simultaneous-inversion-when-the-indices-span-a-line.md#1-both-torsion-pairs-are-determined-by-j),
recalled in §6. In rank one, a nonzero map f of D(H) is rigid
if every module inverting some nonzero map there inverts f.
If no map on the ray is rigid, choose for each nonzero listed
map there one module failing it but inverting another nonzero
map. All chosen modules can be inverted together with H by §2.
Append them to H and pad to a multiple of [H] by its simple
factors on the ray, repeating the chosen modules if needed.
Indeed these factors span the hyperplane annihilated by the
ray by §3 and occur with positive coefficients in [H].
Express the required classes rationally in them, subtract from
a sufficiently large multiple and clear denominators. The
resulting cone is still the ray but no nonzero listed map
qualifies. This contradicts (6).

We induct on d=dim C(S). Condition (6) passes to B on each face.
Indeed pad any multiple of [B] to a multiple of [S] by summands
of B, using a filtration of S. In dimension zero all factors
are ordinary simples, which gives the assertion since S is
sincere. Thus we may use the conclusion on every proper face.
It remains to prove it for the relative interior, so we may
replace S by the sum of those distinct factors without changing
the cone. Write Sᵢ for its summands and V={}^⊥S. By duality
it suffices to prove that V is functorially finite.


## 5. Which surjections can one prescribe at the same time?

Take a compact rational cross section P of C(S), one point per
nonzero ray. At a rational x in P let

    M(x) = {X in V | x belongs to R(X)}.

It is a torsion class by simultaneous attainment. Every proper
quotient of every Sᵢ belongs to M(x), by inversion and the
semibrick property. Some such quotient is nonzero since d>0.

**A maximal class.** Suppose M=M(x) is maximal among these
classes. If some rational v killing the Sᵢ is uniformly positive
on M, then V is functorially finite. Uniformly positive means
bounded below by a fixed positive multiple of ordinary length.

Indeed v permits surjection on M by (1) and quotient closure.
It inverts S by the proper quotients. Thus M=M(v) by maximality,
normalizing v to P. Moreover v is nonpositive on M^⊥. For
X in M^⊥ take an optimal map at v on X simultaneously inverting
S. The cokernel of that map belongs to V. Thus so does its trace
submodule L in (1), and v permits surjection on L. Thus L belongs to M and
is zero. This proves nonpositivity. Subtract a small multiple
of ordinary length from v and clear denominators to obtain
a strictly positive integral size on H(M). Thus M is functorially
finite by [bicompactness](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md#4-what-the-conjecture-says-for-a-length-heart).

If M is smaller than V, take a nonzero X in M^⊥ ∩ V by torsion
decomposition. A simple quotient of X[1] in H(M) has form Y[1].
The Sᵢ[1] are simple there. Indeed the part of size zero for v
is Serre and consists of shifts of modules in M^⊥ of value zero.
A subobject of Sᵢ[1] there comes from a submodule of Sᵢ of
value zero, and no nonzero proper one exists. As Hom(X,S)=0,
the simple Y[1] is different from the Sᵢ[1], hence Y belongs
to V. The approximation e of §3 inverts S and Y and gives
surjection on M. It is nonzero since M is nonzero. Its index
therefore gives a strictly larger class, a contradiction.

**The boundary.** Suppose V is not functorially finite. On each
proper nonzero face G put B equal to the sum of the distinct
factors of S there. Induction gives functorial finiteness of
Filt Fac B. The [dual approximation of §3](2026-12-31-192925-reflecting-a-module-into-the-modules-that-invert-a-rigid-map.md#the-boundary-in-the-finite-cover)
gives a rigid p with

    J(p)=Filt B,          p(X) onto exactly on Filt Fac B.

Write D_G=coker p. It is in V since p inverts S.

Apply induction to S inside J(p), a finite module category by
[reflection](2026-12-31-192925-reflecting-a-module-into-the-modules-that-invert-a-rigid-map.md).
S is sincere there since all Bᵢ occur, and the internal
simple classes are independent as in §4. The internal cone
has dimension at most d−dim G. Indeed the span upstairs is
cut out by vanishing on the Sᵢ, and restriction to the Bᵢ
kills precisely the span of G. The Sᵢ remain simple for the
restriction of an interior map of C(S). Every internal submodule
inverting it is an ordinary submodule inverting that map.

To check (6) internally restrict the finite list. Hom(P′,−)
for an ambient projective P′ restricts to a representable
functor with projective representative by reflection. Hence
maps restrict and indices restrict as additive functions.
For any H as in (6) in J(p), extend an internal rational
index b inverting H to an ambient c. Then [p]+εc is in C(H)
for small rational ε>0. Indeed in (1) at these nearby points
any maximizing L has index pairing zero with p by continuity and finiteness
of the possible classes. Thus L is a J(p)-submodule of H.
Internal inversion implies b(L)≤0, giving κ=0 and then γ=0.
Express [p]+εc by the list and restrict to express εb.
This proves (6).

The internal left perpendicular to S is therefore functorially
finite. The internal approximation of §3 gives an index killing
the Sᵢ and uniformly positive on this perpendicular. In fact
its value on X there is dim Hom(E,X), and E generates it under
quotients of sums. By [one pushout and a trace quotient](2026-12-31-192925-reflecting-a-module-into-the-modules-that-invert-a-rigid-map.md#transporting-a-positive-bound)
there is an ambient w killing the Sᵢ and uniformly positive on

    V ∩ D_G^⊥.

In detail, reflection into J(p) sends V into the internal
perpendicular by adjunction. On D_G^⊥ the entire change in
the composition vector is bounded in norm by a constant times
the dimension of the cokernel of p(X), namely minus the index
pairing with p. Thus extend the internal index and subtract a large
multiple of [p].

The finitely many relatively open sets

    O_G = P ∩ int R(D_G)

cover the relative boundary. Indeed D_G belongs to Filt Fac B
by rigidity, and has no maps to B. Each nonzero quotient is
therefore filtered by quotients of individual Bᵢ with at least
one nonzero proper quotient. The latter have strictly positive
value on the relative interior of G, and whole Bᵢ have value
zero. Apply §2.

Each z in O_G has a neighbourhood with **one** rational v
killing all Sᵢ and uniformly positive on all M(y) for rational
y there. In fact z is uniformly positive on Fac D_G by subtracting
a small multiple of length inside R(D_G). Split X in M(y) by
the torsion pair (Fac D_G,D_G^⊥). Its quotient remains in M(y),
so y is nonnegative there and w uniformly positive. Thus z+εw
works for small fixed ε>0 and y sufficiently close to z, as
does a sufficiently close rational approximation killing the Sᵢ.
The same estimate works at a real z for any quotient-closed
family in V whose surjections are permitted at z.

**A point determined by its requests.** Write E=P ∖ ⋃ O_G.
For any finite list Y in V put P_Y=P ∩ R(⊕Y). We claim

    P_Y nonempty   implies   P_Y meets E.                          (7)

Otherwise cover P_Y by finitely many neighbourhoods as above.
Each meeting P_Y contains a rational point of P_Y by rational
polyhedrality. For the corresponding v the first paragraph on
maximal classes gives M(y) ⊆ M(v) throughout the neighbourhood,
without using maximality for this inclusion. In particular all
the normalized v belong to P_Y. Take an inclusion-maximal M(v)
among this finite list. Any larger class must contain Y and
hence is itself contained in one from the list. Thus M(v) is
maximal overall. The neighbourhood covering v gives the uniform
bound already excluded. This proves (7).

In particular E is nonempty and is a finite union of rational
polytopes in the relative interior. Take a vertex x of its
convex hull. Let Y consist of the D_G with x in R(D_G). Then

    P_Y ∩ E = {x}.

Indeed for z in the intersection we have x+ε(x−z) in E for
small ε>0. Outside a closed cone at x we stay outside. At a
boundary point x of a cone containing z, extrapolation cannot
enter its interior. Extremality now gives z=x.

For every X in M(y) with y in P_Y, apply (7) with X appended
to Y. This proves M(y) ⊆ M(x). Thus M(x) is maximal and x is
the unique point allowing all its surjections. Any other such
point would lie in one of the O_G, yielding the excluded bound.

**The line.** Scale x to be integral. Take J as in §2 at x.
If c is nonnegative on J and c(S)=0, it kills each Sᵢ.
By (4), x+εc still permits all the surjections of M(x) as
well as surjection on S, hence inversion on S. Uniqueness
forces c proportional to x. By separation [S] is interior to
the cone of classes of J in the hyperplane x=0. In particular
choose H containing S in J with [H]=m[S] and with the classes
of its summands spanning x=0. Indeed subtract a small multiple
of a finite spanning list from [S] and clear denominators in
a rational expression for the remainder, then append S.

Now D(H) has rank one by simultaneous attainment. By hypothesis
it contains a nonzero rigid h. Hence J=J(h) by the open orbit.
Independence of simple classes and the interiority of [S] show
that all simples of J(h) occur in S. They are exactly the Sᵢ
since x is in the relative interior. On M(x) every h(X) is
onto. The quotient of X by the trace of coker h still lies
in M(x) and also in J(h), by rigidity and the torsion pair
of Fac coker h. It is zero since X has no maps to S. So x is
uniformly positive on M(x) by generation under quotients of
sums by coker h. This is the final contradiction proving §4.


## 6. Why a line gives one simple object

By §§3–5 we have H containing S with [H]=m[S] such that D(H)
has rank one and no nonzero rigid object. Here are the details
of the rank one argument, including the fact used in §4.

In **any** such rank one category with H sincere, its nonzero
objects have index on a single ray. Index zero gives an
isomorphism by Fitting decomposition and sincerity. Define

    J = ⋃ J(f),           F = ⋃ (coker f)^⊥,          U = {}^⊥F

using all nonzero f in D(H). These depend only on the category
of maps. For the primitive index a on the ray, F consists of
modules permitting injection and J of those permitting inversion,
since we may always require inversion on H as well. Thus F is
torsion-free by simultaneous attainment, and J is wide.

In the tilt H(U) the index a is nonnegative with zero part J[1].
Indeed a is nonpositive on F by injection. For X in U, the
quotient Y of (1) is zero, so evaluation can be made onto X
and a is strictly positive unless X=0. Thus H(U)/J[1] has
finite length. Its class group is the ordinary group modulo
classes in J by the bounded heart and Serre quotient formulas.
These classes span the hyperplane a=0 by §3 applied to H.
Hence the quotient has just one simple object, with multiplicity
given by a by primitivity.

This gives U={}^⊥J. Otherwise some nonzero X in F has no maps
to J. Its shift is nonzero in the quotient and must map
nontrivially there to an ordinary simple of positive value.
Such a simple exists by sincerity of H and a(H)=0, and belongs
to U by the torsion pair. In the fraction formula we cannot
shrink X[1] by a quotient in J[1] by orthogonality, or divide
the ordinary simple by a subobject in J[1] by degrees. Thus
the map would exist in H(U), impossible by degrees. Consequently
F=Filt Sub J, and dually the modules permitting surjection are
Filt Fac J.

If every member of J inverts a nonzero f in D(H), then
coker f belongs to U. Evaluation f(−) is surjective throughout
Filt Fac J, in particular on U. Thus f is rigid. This proves
the fact used in §4, independently of the construction in §5.

We need one more consequence of the unique simple. It lifts to
R[1] for some R in F with a(R)=−1, by taking a simple quotient
of a shifted ordinary simple of negative value. Indeed fractions
lift quotients to quotients in the heart, and F[1] is closed
under quotients there. By lifting composition series the regular
module A is generated by R and finitely many objects of J using
shifts, cones and summands. Any two lifts of the simple are
related by maps with kernel and cokernel in J[1], which suffices
for this assertion. Include also finitely many objects of J
whose submodules filter R. As in §4 append the list to H and pad
by its simple factors to obtain H′ with [H′]=b[H] in J containing H.

On left modules with a projective presentation inverted by
tensoring with H′ the functor

    E = R ⊗ −

detects isomorphisms. Lift a map to presentations and use its
mapping cone. Tensoring with R gives injections on the two
presentations by the filtration, so the cone is acyclic on R
if E gives an isomorphism. It is also acyclic on H′, thus on
A by generation. We may use arbitrary sums of projectives as
terms, even after extension of scalars. The generation argument
only takes cones in the fixed right variable.

## 7. Returning to the closed families

Take disjoint projectives P,Q of difference a. On a nonempty
open set of maps f:Pʳ → Qʳ for a fixed sufficiently large r,
we have inversion on H′ and injection on W by §2 and (5).
For N=coker f* we therefore have dim E(N)=r. Note that f*
is a minimal presentation by disjointness and injection on
sincere W.

Here are the two linear algebra arguments that finish the proof.

* On a nonempty open set of pairs f,g the dimension of the space
  of chain maps g → f is minimal. If they share a summand, vary
  the differential on that summand in f along an arbitrary line.
  The map equal to the identity on that summand and zero elsewhere
  extends along the line by solving the same maximal minor.
  Comparing linear terms on the summand gives rigidity, a
  contradiction. Thus we can insist on pairwise disjoint sets
  of indecomposable summands for any finite tuple. See
  [the chain map calculation](2026-12-31-191457-rigidity-and-simultaneous-inversion-when-the-indices-span-a-line.md#4-two-blocks-have-no-common-summand).
* [One cyclic shift](2026-12-31-193031-one-cyclic-shift-for-ranks-and-splitting.md#3-splitting-over-k)
  gives tuples in this open for which every quotient inverting
  H′ of every mixed sum splits. For q blocks move the tuple over
  k(s,t) with a semilinear cyclic shift whose rq-th power is s.
  We may increase r and q to be prime to the characteristic.
  On the combined E-space of dimension rq every invariant
  subspace has dimension divisible by rq by taking determinants.
  Thus it is simple. Adding the scalar translates of a surjection
  brings us to sums of this simple. Some coordinate subsum maps
  isomorphically after E, hence before E. The specialization in
  §4 of the linked proof uses a single kernel vector and Fitting
  decomposition and handles all repetitions at once.

By §1 every admissible quotient inverts H′. Choose one
indecomposable summand from each block. This proves the theorem.

For the extriangulated application, view the left module as a
covariant T-module vanishing on Z. Use its minimal presentation
over T and take the first term of the conflation for the resulting
deflation. By the [ordinary quotient argument](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md)
every subset of the resulting objects together with the sources
of inflations into zero is inflation-closed. To be explicit about
the number of distinct objects, modules yielding the same
indecomposable X embed in Hom(X,−)|T and are pairwise comparable
there by taking the diagonal. Thus distinct ones have distinct
lengths, bounded independently of q. We lose at most a fixed
factor when retaining one per type, and discard the finitely
many types forced by zero when counting at a finite size.
This gives arbitrarily many choices in every finite size above
the number forced by zero.

## Canonical implications

This is a route to the missing-end implication over an algebraically
closed field with no hereditary hypothesis. In the presence also
of enough injectives its dual applies and the
[finite-count argument](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md#counting)
gives equidistribution if either count is finite.

The finite list in §2 is proved by a pullback and induction. The
selection uses only ranks, convexity in the projective terms,
ordinary torsion classes and the finite tilt criterion. We use
the one-simple quotient only for a category of maps already
of rank one. There is no theorem about stability or matrix
of independent parameters in the argument. The attainable
rank conditions are still numerically equivalent to the usual
inequalities in stability, and this proof still uses convexity
and two scalar parameters.
