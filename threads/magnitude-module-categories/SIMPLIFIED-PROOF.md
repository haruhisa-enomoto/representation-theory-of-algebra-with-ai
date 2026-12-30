# A consolidated proof of the magnitude conjecture

Date: 2026-09-19T20:33:05+09:00
Updated: 2026-09-19T20:48:04+09:00
Agent: Codex (GPT-6)
Status: proved/agent; separate agent mathematical audit completed, no substantive gap found
Audit: [mathematical audit](notes/2026-09-19-211636-mathematical-audit-of-simplified-proof.md)

This document proves the magnitude conjecture from explicitly stated
literature inputs. All arguments specific to primitive deletion and to
the passage through finite graded algebras are included. The background
is ordinary Auslander--Reiten theory; the additional inputs are the
magnitude counting formula and converse, the standard-form theorem,
three biseriality criteria, and Dilworth's theorem. Precise references
appear in Section 13.

## 1. Statement, conventions, and background

Let k be an algebraically closed field. All algebras are finite-dimensional
over k, and all modules are finite-dimensional right modules unless a
left module is specified. An algebra is representation-finite when it
has finitely many indecomposable modules up to isomorphism. Write

    n(A) = number of simple A-modules,
    N(A) = number of indecomposable A-modules,
    a(A) = sum_(X,Y in ind A) dim_k Irr_A(X,Y).

Here ind A is a choice of indecomposable representatives. The categorical
radical is denoted rad, and Irr(X,Y)=rad(X,Y)/rad²(X,Y). Arrows always
count dimensions of irreducible spaces, including multiplicities.
For indecomposables, a map is irreducible if it is neither a section nor
a retraction and every factorization makes the first factor a section
or the second factor a retraction. A section is a split monomorphism,
and a retraction is a split epimorphism.

For representation-finite A, put H_A(X,Y)=dim_k Hom_A(X,Y). The magnitude
is the sum of all entries of H_A^(-1). The counting result of
Børve--Horiatakis--Kalck [BHK, Lemma 1.9, with the preceding existence
argument] says that this inverse exists and that

    chi(mod A) = 2N(A)-n(A)-a(A).

Define the surplus

    sigma(A) = chi(mod A)-n(A) = 2(N(A)-n(A))-a(A).        (1.1)

**Theorem.** Every representation-finite algebra A over k satisfies

    chi(mod A) >= n(A).

Equality holds if and only if A is special biserial.

These assertions are invariant under Morita equivalence and additive
on products, so we work with basic algebras. A basic algebra is special
biserial when it has a presentation kQ/R with R admissible, at most two
arrows entering and leaving each vertex, and at most one nonzero
continuation on either side of each arrow. More precisely, for an arrow
alpha, at most one composable beta has beta alpha outside R and at most
one composable gamma has alpha gamma outside R. Admissibility means
J_Q^m is contained in R and R is contained in J_Q² for some m>=2, where
J_Q is the arrow ideal. Products are composed from right to left.
For a general algebra, special biseriality means this property for its
basic algebra.

We call A biserial if the radical of every indecomposable projective,
on both the right and the left, is a sum of two uniserial submodules
whose intersection is simple or zero. A uniserial module has a unique
composition series. A module over a basic algebra is thin if each
simple has composition multiplicity at most one, equivalently if
dim_k Xe<=1 at each primitive idempotent e.

We use the following classical biseriality results:

1. If every indecomposable right module is thin, the algebra is
   representation-finite and biserial [PS, Proposition 1].
2. A representation-finite algebra is biserial if and only if every
   almost split sequence of right modules has at most two nonprojective
   indecomposable middle summands, counted with multiplicity
   [SW, p. 172 and Corollary to Theorem 1, p. 173].
3. A representation-finite biserial algebra is special biserial
   [PS, Theorem 2].

The one-sided form of item 2 uses the equivalence stated on p. 172
of [SW]; its relation to the corollary is explained in Section 13.
Finally, [BHK, Theorem 3.5] gives sigma(A)=0 for a representation-finite
special biserial algebra. Thus it remains to prove nonnegativity and
the implication from equality to special biseriality.

Here is the Auslander--Reiten background used below. For a nonprojective
indecomposable X, its almost split sequence is

    0 -> tau_A X -> theta_A X -> X -> 0.

Its last map is minimal right almost split: it is not a retraction, every
non-retraction to X factors through it, and an endomorphism fixing the
map is invertible. The first map is minimal left almost split, with the
dual properties. At a projective X, use rad X -> X and set tau_A X=0.
Dually use X -> X/soc X at an injective X and set tau_A^- X=0.
Translation tau_A is a bijection from nonprojective to noninjective
indecomposables, with inverse tau_A^-. The middle-summand multiplicities
are the dimensions of the incoming or outgoing irreducible spaces.
When indecomposable endomorphism rings are k, components representing
any bases of these spaces can be chosen for the corresponding minimal
almost split maps.

Write D_k=Hom_k(-,k). Auslander--Reiten duality, including the zero cases
at projectives and injectives, gives

    D_k Ext_A^1(U,V)
      = underline Hom_A(tau_A^- V,U)
      = overline Hom_A(V,tau_A U).                       (1.2)

The underline quotients by maps through projectives and the overline
by maps through injectives; see [AIR, Section 1.2]. We also use
Krull--Schmidt decomposition and nilpotence of the categorical radical
of a finite module category. The latter follows by taking the radical
of the endomorphism algebra of the sum of all indecomposables.

An algebra is representation-directed when there is no cycle of nonzero
nonisomorphisms between indecomposable modules. Every indecomposable
then has endomorphism ring k: a nonzero noninvertible endomorphism would
give a cycle, and a finite-dimensional division algebra over k is k.

Sections 2--9 prove the following stronger directed statement:

    sigma(A) >= sigma(A/AeA),
    equality implies dim_k Xe<=1 for every indecomposable X,       (1.3)

for every primitive e of a representation-finite directed A. Sections
10--12 deduce the theorem for arbitrary A from (1.3).

## 2. The primitive quotient and its almost split maps

Until Section 10, let A be basic, representation-finite, and directed.
Fix a primitive idempotent e and its simple module E. Put

    J=AeA,       B=A/J,       D=(mod A)/[mod B],
    P=eA,        I=D_k(Ae),   d_X=dim_k Xe=[X:E].

The ideal [mod B] consists of maps factoring through B-modules. The
subcategory mod B consists exactly of the modules with Xe=0. It is
closed under submodules, quotients, and extensions: J²=J, so an
extension V of modules annihilated by J satisfies VJ=VJ²=0. In
particular B is representation-finite and directed.

Evaluation F(X)=Xe is faithful on D. Indeed, f_e=0 implies that f
kills XeA, hence factors through the B-module X/XeA. Conversely any
factorization through a B-module has zero evaluation. The surviving
indecomposables in D are precisely those with d_X>0. They remain
distinct and have endomorphism ring k. For example, inverse maps in
the quotient between two survivors lift to inverse maps upstairs:
the errors factor through B, hence lie in the radical of their scalar
endomorphism rings and are zero. Every object of D is a sum of these
survivors, and D is directed.

There are natural identifications

    D(P,X)=Hom_A(P,X)=Xe,
    D(X,I)=Hom_A(X,I)=D_k(Xe).                           (2.1)

The first uses Hom_A(P,mod B)=0 and the second Hom_A(mod B,I)=0.
Thus every survivor receives a nonzero map from P and has a nonzero
map to I. Directedness makes P the unique source and I the unique
sink of the irreducible quiver. Here a nonzero nonisomorphism is a sum
of paths of irreducibles, by radical nilpotence. An incoming arrow at
P, or an outgoing arrow at I, would therefore give a directed cycle.

For surviving X,Y, maps through B lie in rad_A²(X,Y): both factors
through each indecomposable B-summand are radical. Radicals descend to
D, products lift, and products through killed objects become zero.
Consequently

    Irr_D(X,Y)=Irr_A(X,Y).                              (2.2)

We construct the sequences needed in D directly. A map f:L->V is a
weak kernel of g:V->Y if gf=0 and every h with gh=0 factors through f.
A weak cokernel has the dual property. No assertion about kernels of
arbitrary maps in D is required.

Take an ambient almost split sequence

    0 -> L --f--> V --g--> Y -> 0,                      (2.3)

and write bars for its image in D. Suppose Y survives. If bar(g)bar(h)=0,
write gh=vu with Z --u--> C --v--> Y and C in mod B. Since v is not
a retraction, v=gt for some t:C->V. Then g(h-tu)=0, so h-tu=fs by
exactness of (2.3). Thus bar(h)=bar(f)bar(s): bar(f) is a weak kernel
of bar(g). At an ambient projective Y the same argument with
rad Y -> Y gives the zero weak kernel.

Dually, if L survives and bar(h)bar(f)=0, write hf=uv through
L --v--> C --u--> Z with C in mod B. The map v is not a section,
so v=tf. Then (h-ut)f=0, whence h-ut=sg. Thus bar(g) is a weak
cokernel of bar(f). The injective boundary case is dual.

Right and left almost split factorizations also descend. A non-retraction
in D lifts to a non-retraction upstairs, and similarly for sections.
The descended map is itself nonsplit: at a surviving endpoint a splitting
modulo [mod B] would be an actual splitting, since this ideal is zero
on its endomorphism ring. Delete the B-summands from V. By (2.2), the
remaining components are still bases of the corresponding irreducible
spaces, so the maps are minimal. One can see minimality by reducing an
endomorphism fixing the map modulo the radical of End_D(V): its matrix
on every multiplicity space must be the identity.

If L survives, f_e is a nonzero injection, and End_D(L)=k gives
minimality of the weak kernel itself; if L is killed, its zero image
is already minimal. The weak cokernel assertion is dual. Moreover,
evaluation of (2.3) is exact and

    d_V=d_L+d_Y,                                       (2.4)

so the middle cannot disappear if either endpoint survives.

We may therefore write the resulting right sequences in D as

    tau X -> theta X -> X.

Here tau X is tau_A X when it survives and is zero otherwise, also
zero when X is ambient projective. The left sequences are obtained
dually. Call X tau-projective when tau X=0, and tau-injective when its
left translate is zero. Translation is a bijection between the
complements of these two sets. If tau X is nonzero, the right sequence
at X and the left sequence at tau X have the same middle term; arrows
Y->X are paired with arrows tau X->Y, with the same multiplicities.

Evaluating the ambient sequences and projective radical sequences gives

    d_X-d_(theta X)+d_(tau X) = [X=P],                  (2.5)

where a zero object has d=0 and brackets denote an indicator. The
dual identity has defect [X=I]. These sequences, identities, and arrow
pairings are all the quotient structure used below.

## 3. Multiplicity one at the boundary

We first prove an elementary finite-kernel lemma.

**Lemma.** Suppose A is representation-finite over an infinite field,
End_A(Z)=End_A(I)=k, I is injective, and Ext_A^1(U,Z)=0 for every
submodule U of I. Then dim_k Hom_A(Z,I)<=1.

**Proof.** Let f,g:Z->I be nonzero maps with isomorphic kernels. If
their kernels are nonzero, an isomorphism ker f -> ker g followed by
ker g -> Z extends to an endomorphism of Z: apply Hom_A(-,Z) to

    0 -> ker f -> Z -> Im f -> 0.

The Ext obstruction vanishes. The extension is a nonzero scalar,
so ker f=ker g as submodules. This equality is automatic when both
kernels are zero. The induced isomorphism Im f -> Im g extends to an
endomorphism of I by injectivity. It too is a nonzero scalar, so g is
a scalar multiple of f.

Thus different lines of Hom_A(Z,I) give nonisomorphic kernels. There
are only finitely many possible kernel isomorphism classes: their
lengths are bounded by the length of Z, and A has only finitely many
indecomposables. A vector space of dimension at least two over an
infinite field has infinitely many lines. This proves the lemma.

Return to the directed setting and I=I_A(E). If Z is injective, or
tau_A^- Z is a B-module, then Ext_A^1(U,Z)=0 for every U contained in
I. In the second case (1.2) applies, and even ordinary Hom vanishes:

    Hom_A(tau_A^- Z,U) embeds into
    Hom_A(tau_A^- Z,I)=D_k((tau_A^- Z)e)=0.

The lemma and (2.1) show that d_Z<=1. Applying this result to the
opposite algebra and dual modules gives the other boundary:

    Z injective or (tau_A^- Z)e=0  ==> d_Z<=1,
    Z projective or (tau_A Z)e=0   ==> d_Z<=1.            (3.1)

Consequently every tau-projective and tau-injective of D has d=1.
All ambient indecomposable projectives and injectives have d<=1, and
an ambient almost split sequence 0->X->V->Y->0 satisfies

    Ye=0 ==> d_X<=1,       Xe=0 ==> d_Y<=1.              (3.2)

In particular Pe=Ie=k. Equation (2.5) now says that each tau-projective
other than P has exactly one incoming arrow, with multiplicity one.
There are none at P. Dually, each tau-injective other than I has exactly
one outgoing arrow, and there are none at I.

## 4. Heights and the arrow count in the quotient

Choose a topological order on the finite acyclic quiver of D. We
construct an integer height h with h(P)=0. At a tau-projective Q other
than P, let Y->Q be its unique incoming arrow and set h(Q)=h(Y)+1.
At a non-tau-projective X, every incoming Y->X is paired with
tau X->Y. Those arrows have already been processed. All such Y
therefore have height h(tau X)+1; set h(X)=h(tau X)+2. The middle
term is nonzero by (2.4), so this step has a predecessor. Induction gives

    h(Y)-h(X)=1 for every arrow X->Y,
    h(X)-h(tau X)=2 when tau X is nonzero.               (4.1)

Choose representatives for all irreducible bases. Expanding maps modulo
rad² and iterating radical nilpotence expresses every radical map as
a linear combination of paths of these representatives. All paths
between fixed endpoints X,Y have length h(Y)-h(X). Hence, if X,Y
are distinct and D(X,Y) is nonzero, then ell=h(Y)-h(X)>0 and

    D(X,Y)=rad^ell(X,Y),       rad^(ell+1)(X,Y)=0.       (4.2)

In particular distinct objects of the same height have no nonzero
maps between them, and any nonzero map across height difference one
is irreducible. Put L=h(I). By (2.1), every height lies between 0 and
L, with only P at 0 and only I at L.

Let N_D and a_D be the numbers of vertices and arrows of D, and let p
be the number of tau-projectives, which also equals the number of
tau-injectives. Write r(X),s(X) for indegree and outdegree. Let
H_P and H_I be the sums of heights on the tau-projectives and
tau-injectives, respectively. Summing (4.1) over translated pairs gives

    H_I-H_P=2(N_D-p).                                   (4.3)

Every arrow raises height by one, so

    a_D=sum_X h(X)(r(X)-s(X)).

For non-tau-projective X, r(X)=s(tau X). Change variables in this
part of the incoming sum. The boundary counts from Section 3 give

    a_D = 2 sum_(Y not tau-injective) s(Y)+H_P-H_I+L
        = 2(a_D-p+1)-2(N_D-p)+L.

Thus, on defining the intrinsic term epsilon by the following formula,

    a_D=2N_D-L-2,
    epsilon=2N_D-a_D-p-1=L-(p-1).                       (4.4)

This calculation includes the single-object case P=I and L=0.

## 5. A direct equivalence with a category of subspaces

Index the tau-projectives other than P by a finite set T, choosing
ambient representatives Q_t. Define

    s<=t  if and only if  D(Q_t,Q_s) is nonzero.

Each F(Q_t) is a line. Faithfulness of F makes all these Hom spaces
at most one-dimensional, and the composite of two nonzero maps is
nonzero because its evaluation is a composite of isomorphisms of
lines. This proves transitivity; directedness proves antisymmetry.
Thus T is a poset, with |T|=p-1.

A T-space is a finite-dimensional vector space W with subspaces W_t
such that W_s is contained in W_t whenever s<=t. Its morphisms are
linear maps preserving every indexed subspace. Denote this category
by T-Sp. For an upward-closed subset U of T, write K_U for the
T-space with total space k and indexed space k at t in U and zero
elsewhere.

Choose bases of F(Q_t), and normalize u_t:P->Q_t so that F(u_t)
sends 1 to the chosen basis vector. Set

    F_t(X)=image(D(Q_t,X) -> D(P,X)),    f |-> f u_t.

This map on Hom spaces is injective, because F(u_t) is an isomorphism
and F is faithful. For s<=t, precomposition with a normalized map
Q_t->Q_s gives F_s(X) contained in F_t(X). We obtain a faithful functor

    G:D -> T-Sp,       G(X)=(F(X); F_t(X)).               (5.1)

Its values on the boundary are

    G(P)=K_empty,       G(Q_t)=K_(up(t)),
    up(t)={s in T:t<=s}.                                (5.2)

Indeed Hom_D(Q_t,P)=0 by directedness. A map from K_(up(t)) to a
T-space is determined by an arbitrary vector in its t-subspace.
Consequently G is full on maps whose source is P or some Q_t.

We prove fullness on all sources by topological induction. If X is
not tau-projective, write its right sequence as

    tau X --f--> theta X --g--> X.

All summands of theta X precede X. Also F(g) is surjective: every
map P->X is a non-retraction and factors through g. For a T-space
map a:G(X)->G(Y), induction lifts aG(g) to b:theta X->Y. Faithfulness
gives bf=0. Since g is a weak cokernel of f, there is h:X->Y with
hg=b. Surjectivity of F(g) then implies G(h)=a. This proves fullness,
also for direct sums.

To prove essential surjectivity, call an A-module K generated at e
when K=KeA, equivalently when it is a quotient of a finite sum of
copies of P. For every tau-projective Q of D and such K,

    Ext_A^1(Q,K)=0.                                     (5.3)

For ambient projective Q this is immediate. Otherwise tau_A Q is a
B-module. Maps from K to B-modules vanish, so (1.2) gives (5.3).
It follows that maps from Q lift across any epimorphism whose kernel
is generated at e.

Now take an arbitrary T-space (W;W_t). Form

    V=(P tensor_k W) direct_sum
      direct_sum_(t in T) (Q_t tensor_k W_t).

Here tensoring a module with a vector space denotes the corresponding
direct sum, with A acting on the module factor. Identify
Ve=W direct_sum direct_sum_t W_t. Let pi:Ve->W be the sum of the
identity on W and the given inclusions W_t->W, and put R=ker pi.
Define alpha:P tensor_k R->V by alpha(e tensor r)=r. Set

    K=Im alpha,       M=V/K.

The module K is generated at e. Since eAe=k, alpha_e is exactly the
inclusion of R into Ve. Thus Ke=R and Me=Ve/R=W. Every map Q_s->M
lifts to V by (5.3). Equations (5.1)--(5.2) therefore give

    F_s(M)=pi(F_s(V))=sum_(t<=s) W_t=W_s.

Thus G(M) is the prescribed T-space. This proves the equivalence

    D ~= T-Sp.                                         (5.4)

Finally G(I)=K_T: F(I)=k, and D(Q_t,I)=D_k(Q_t e) is nonzero for
every t, so all its indexed subspaces equal k.

## 6. The intrinsic inequality and its equality case

For upward-closed U,V, the space Hom(K_U,K_V) is k if U is contained
in V and is zero otherwise. In the nonzero case use the map which is
the identity on total space. Every upward-closed U can be included
in a chain of upward-closed subsets from the empty set to T that
adds one element at each step. Transport these objects and maps
through (5.4). By (4.2), each step increases height by at least one.
Since K_empty=P and K_T=I, this proves

    h(K_U)>=|U|,       L-h(K_U)>=|T|-|U|.

In particular L>=|T|, and (4.4) gives epsilon>=0. If epsilon=0,
then equality holds throughout:

    h(K_U)=|U| for every upward-closed U.                (6.1)

Every one-element inclusion between such supports is now irreducible.

We need a consequence of the weak kernel property. Suppose four
irreducible maps form a commutative square

    X --a--> V
    |        |
    c        b
    v        v
    W --d--> Y,       ba=dc,       V not isomorphic to W.

Choose a minimal right almost split map g:theta Y->Y with b and d
as two components, by extending their classes to incoming irreducible
bases. The nonzero tuple z=(a,-c,0,...):X->theta Y satisfies gz=0.
The weak kernel property forces z to factor through tau Y. Thus tau Y
is nonzero and D(X,tau Y) is nonzero. Both objects have height
h(Y)-2, so (4.2) implies

    X is isomorphic to tau Y.                           (6.2)

Assume epsilon=0. If a,b,c are three pairwise incomparable elements
of T, put U={s:a<s or b<s or c<s}. This is upward-closed and contains
none of a,b,c. Every U union S with S contained in {a,b,c} is also
upward-closed. There are two commutative squares with bottom K_U,
one with intermediate objects K_(U union {a}), K_(U union {b}) and
top K_(U union {a,b}), the other with intermediate objects
K_(U union {a}), K_(U union {c}) and top K_(U union {a,c}). Their
maps are irreducible by (6.1). Equation (6.2) gives

    tau K_(U union {a,b}) = K_U = tau K_(U union {a,c}),

up to isomorphism. The two tops are distinct, contradicting injectivity
of translation. Thus T has width at most two, meaning it has no
antichain of size three.

Dilworth's theorem partitions T into at most two chains. For a T-space
(W;W_t), its subspaces along the two chains give two filtrations

    0=F_0 contained in ... contained in F_r=W,
    0=G_0 contained in ... contained in G_s=W,

after adjoining 0 and W. Choose C_ij as a complement of

    (F_(i-1) intersect G_j)+(F_i intersect G_(j-1))

in F_i intersect G_j. Induction on i+j gives

    F_i intersect G_j = direct_sum_(a<=i,b<=j) C_ab.

For the induction, the intersection of the two preceding subspaces
is F_(i-1) intersect G_(j-1), so their already chosen decompositions
agree on precisely the common rectangle. Bases of the C_ij together
give a basis of W adapted to both filtrations and hence to every W_t.
Each basis line defines a one-dimensional T-space, whose support is
upward-closed because the indexed subspaces are increasing. Therefore
every T-space is a direct sum of one-dimensional T-spaces.

By (5.4), every indecomposable of D then has d_X=1. We have proved

    epsilon>=0,
    epsilon=0 ==> d_X=1 for every survivor X.            (6.3)

## 7. Restricting almost split sequences to B

For any A-module Z define its largest B-submodule and B-quotient by

    R_B Z={z in Z:zJ=0},       L_B Z=Z/ZJ.

These are respectively right and left adjoint to the inclusion
mod B -> mod A. Extension closure of mod B implies that Z/R_B Z
has no nonzero B-submodule: the inverse image of such a submodule
would be a larger B-submodule of Z. Dually, the kernel of Z->L_B Z
has no nonzero B-quotient.

Let Y be a nonprojective indecomposable B-module. It is nonprojective
over A as well. Write q=tau_A Y and take its ambient almost split
sequence 0->q->V->Y->0. We claim that

    0 -> R_B q -> R_B V -> Y -> 0                        (7.1)

is the almost split sequence over B.

Every non-retraction W->Y with W in mod B factors through V->Y,
and its map into V has image in R_B V. This proves right almost
splitness of the restriction. It is nonsplit, since a section would
also split the ambient map. A nonsplit B-projective cover of Y
factors through it, so it is epic. Its kernel is R_B q and is nonzero.

Put Q=q/R_B q. There are no maps Y->Q, because their images would
be B-submodules. Since tau_A^- q=Y, equation (1.2) gives
Ext_A^1(Q,q)=0. Restriction is therefore surjective in

    End_A(q) -> Hom_A(R_B q,q)=End_A(R_B q).

The equality on the right holds because every map from R_B q into q
has image in R_B q. The restriction is a unital ring map; its source
is k and its target is nonzero. Thus End_A(R_B q)=k and R_B q is
indecomposable. If R_B V->Y were not right minimal, split off a
nonzero summand on which it is zero. Its kernel would decompose
as that summand plus the nonzero kernel of the remaining nonsplit
epimorphism. This contradicts indecomposability. Thus (7.1) is almost
split. The dual assertion follows by applying L_B to an ambient
almost split sequence starting at a noninjective B-module.

Call an almost split B-sequence new if it is not an almost split
A-sequence. Let r be their number. For indecomposable B-modules X,Y,
put

    c_XY=dim_k Irr_B(X,Y)-dim_k Irr_A(X,Y),
    c=sum_(X,Y in ind B) c_XY.                           (7.2)

These differences are nonnegative: the radical spaces on X,Y agree,
while rad_B²(X,Y) is contained in rad_A²(X,Y). Thus there is a
surjection Irr_B(X,Y)->Irr_A(X,Y).

For a new B-sequence

    0 -> X_0 -> U -> Y_0 -> 0,                          (7.3)

the restriction just proved and its dual give

    R_B(tau_A Y_0)=X_0,       L_B(tau_A^- X_0)=Y_0.

Both ambient translates survive: otherwise extension closure would
put the ambient sequence wholly in B, making (7.3) old. By (3.2)
both have e-dimension one. The ambient sequence ending at Y_0 thus
has middle term V=V_0 direct_sum Z, where V_0 belongs to mod B,
Z is indecomposable, and d_Z=1. Formula (7.1) identifies

    U=V_0 direct_sum R_B Z,
    [R_B Z:X]_direct_sum=c_(X,Y_0).                     (7.4)

Indeed the multiplicities in the ambient and relative middle terms
are their respective incoming irreducible dimensions. The analogous
statement at the left endpoint gives new middle multiplicities
c_(X_0,Y).

## 8. Ext compensation: there are at least r new arrows

For an indecomposable B-module X put

    eta_X=dim_k Ext_A^1(E,X),
    zeta_X=dim_k Ext_A^1(X,E).

At the simple E the stable Hom spaces in (1.2) equal ordinary Hom:

    eta_X=dim_k Hom_A(tau_A^- X,E),
    zeta_X=dim_k Hom_A(E,tau_A X).                       (8.1)

For the first equality, suppose a nonzero map tau_A^- X->E factors
through a projective. Some component factors nontrivially through
the projective cover P of E. The map tau_A^- X->P is then nonzero
on the top of P, hence epic by Nakayama's lemma. It splits and makes
the indecomposable tau_A^- X projective, a contradiction. If X is
injective, both sides are zero. Dually, a nonzero map E->tau_A X
factoring through injectives has a nonzero factor through I. The map
I->tau_A X is injective on the essential socle E of I, hence monic
and split, contradicting noninjectivity of tau_A X. This proves (8.1).
Since Xe=0, (3.2) bounds the e-dimensions of these translates by one.
It follows that

    eta_X,zeta_X are in {0,1}.                          (8.2)

They cannot both be one. In a directed category, Ext_A^1(U,V)!=0
forces a chain of nonzero nonisomorphisms from V to U: by (1.2)
there is a nonzero map V->tau_A U, followed by the two irreducible
maps through a middle summand of the almost split sequence ending
at U. Remove an isomorphism step if necessary. Nonzero Ext in both
directions between E and X would therefore give a cycle. Hence

    eta_X zeta_X=0.                                    (8.3)

If Irr_B(X,Y) is nonzero, choose an irreducible map f:X->Y. Factoring
f through its image shows that it is monic or epic: irreducibility
forces either its epimorphism onto the image or its inclusion from
the image to be an isomorphism. If f is monic, its cokernel is a
B-module and Hom_A(E,coker f)=0. The long exact sequence gives an
injection Ext_A^1(E,X)->Ext_A^1(E,Y). Thus eta_X=1 forces eta_Y=1
and zeta_Y=0. If f is epic, its kernel is a B-module and
Hom_A(ker f,E)=0; dually Ext_A^1(Y,E) injects into Ext_A^1(X,E).
Equations (8.2)--(8.3) prove the arrow bound

    Irr_B(X,Y)!=0 ==> eta_X+zeta_Y<=1.                 (8.4)

For any almost split B-sequence 0->X_0->U->Y_0->0 we also have

    eta_(X_0)+zeta_(Y_0)<=1.                            (8.5)

Indeed Hom_A(E,Y_0)=0 gives Ext_A^1(E,X_0) contained in Ext_A^1(E,U).
If eta_(X_0)=1, some indecomposable middle summand W has eta_W=1.
Its arrow to Y_0 and (8.4) force zeta_(Y_0)=0.

Now suppose the sequence is new and put q=tau_A Y_0. Section 7
gives R_B q=X_0 and d_q=1. The quotient Q=q/X_0 has no nonzero
B-submodule and has e-dimension one. Every simple in its socle is
therefore E, and its socle is exactly one copy of E. Applying
Hom_A(E,-) to 0->X_0->q->Q->0 gives

    0 -> Hom_A(E,q) -> k -> Ext_A^1(E,X_0)
      -> Ext_A^1(E,q).

The first space has dimension zeta_(Y_0) by (8.1), so exactness gives
eta_(X_0)+zeta_(Y_0)>=1. Together with (8.5) this proves

    eta_(X_0)+zeta_(Y_0)=1.                             (8.6)

It also proves that the map Ext_A^1(E,X_0)->Ext_A^1(E,q) is zero:
either its source is zero, or the connecting map from k is onto its
one-dimensional source. Dually, for p_0=tau_A^- X_0, the map
Ext_A^1(Y_0,E)->Ext_A^1(p_0,E) is zero.

Use the decomposition U=V_0 direct_sum R_B Z in (7.4). The injection
Ext_A^1(E,X_0)->Ext_A^1(E,U) has zero component in Ext_A^1(E,V_0).
In fact X_0->U->V_0 is the restriction of q->V->V_0, so its map
on Ext factors through the just-vanishing map into Ext_A^1(E,q).
Thus

    eta_(X_0) <= sum_X c_(X,Y_0) eta_X.

The dual argument gives

    zeta_(Y_0) <= sum_Y c_(X_0,Y) zeta_Y.

Sum these two inequalities over all new sequences. Their right
endpoints are distinct, and so are their left endpoints, by the
bijection defining AR translation over B. All coefficients are
nonnegative. Equations (8.4) and (8.6) therefore give

    r <= sum_(X,Y in ind B) c_XY(eta_X+zeta_Y)
      <= sum_(X,Y in ind B) c_XY = c.                  (8.7)

This is the required compensation inequality.

## 9. The deletion identity and the directed theorem

Let H be the set of survivors, so |H|=N_D, and let z count ambient
arrows with one endpoint in H and the other in ind B. Arrows within
H are exactly the a_D arrows by (2.2). Definition (7.2) gives

    a(A)=a_D+z+a(B)-c,
    N(A)=N_D+N(B),       n(A)=n(B)+1.

Substituting in (1.1) and using (4.4) yields

    sigma(A)-sigma(B)=epsilon+p-1+c-z.                 (9.1)

We count ambient almost split sequences by the locations of their
endpoints. There are N_D-p with both endpoints in H, since these
are exactly the nonzero translated pairs in D. There are
N(B)-n(B)-r with both endpoints in B: extension closure puts their
middle terms in B, and they are exactly the old B-sequences.

The remaining ambient sequences, with exactly one endpoint in H,
are in bijection with the z crossing arrows. To check this precisely,
take a crossing arrow X->Y with X in B and Y in H. The module X
cannot be A-injective: an irreducible map from an injective is epic,
because a monomorphism from an injective splits; a quotient of X
would then still belong to B. Thus there is an almost split sequence
starting at X, and Y occurs in its middle term. By (3.2) its other
endpoint has e-dimension at most one, and exact evaluation shows it
has e-dimension exactly one. Its middle has a unique H-summand,
occurring once. Hence this sequence has exactly one crossing arrow
incident with its B-endpoint, namely the given arrow. Conversely
every sequence with left endpoint in B and right endpoint in H
has that unique crossing arrow. The reverse orientation follows by
duality; an irreducible arrow into a projective is monic, which
excludes an A-projective target lying in B in that argument.

There are N(A)-n(A) ambient almost split sequences in total, so

    N(A)-n(A)=(N_D-p)+(N(B)-n(B)-r)+z.

Cancellation gives r=z-p+1. Inserting this in (9.1), then using
(6.3) and (8.7), proves the exact formula and its sign:

    sigma(A)-sigma(B)=epsilon+c-r >=0.                 (9.2)

If equality holds, epsilon=0. Section 6 makes every survivor have
e-dimension one, and the B-modules have e-dimension zero. This
establishes (1.3), including its equality clause.

Successive primitive deletions stay representation-finite and directed
and end at the zero algebra, whose surplus is zero. Therefore
sigma(A)>=0 for every directed representation-finite A. If sigma(A)=0,
delete any primitive e first. Equation (9.2) and nonnegativity for B
give sigma(B)=0 and equality in the deletion. Since e was arbitrary,
every indecomposable A-module is thin. By [PS, Proposition 1], A is
biserial. We will use both conclusions in the general case:

    A directed ==> sigma(A)>=0,
    A directed and sigma(A)=0 ==> all indecomposables thin
                                and A biserial.         (9.3)

## 10. The standard form and its graded modules

Now let A be an arbitrary basic representation-finite algebra. We use
the standard-form theorem in the following precise form [BG, Sections
2.4, 2.8, 2.9, 5.1; BrG, Section 3.1]: there is a basic
representation-finite algebra S such that

1. S and A have isomorphic full AR translation quivers, preserving
   arrow multiplicities, translation, and projective and injective vertices;
2. ind S is k-linearly equivalent to the mesh category of this quiver,
   identifying vertices with their indecomposable modules.

The mesh category is the path category modulo the quadratic relations
given by the sums of paired length-two paths tau X->Y->X at
nonprojective vertices X. Thus item 2 gives an actual nonnegative
grading on the Hom spaces of ind S by path length, with

    Hom_S(X,Y)=direct_sum_(d>=0) Hom^d(X,Y),
    Hom^0(X,Y)=k if X=Y, and 0 otherwise.                (10.1)

Composition adds degrees. The positive-degree part is the radical,
and degrees at least two give its square; degree-one maps therefore
give all irreducibles. These assertions use that the mesh category
is generated by its arrows and has finite-dimensional Hom spaces.
The full quiver correspondence and (1.1) imply

    sigma(S)=sigma(A).                                 (10.2)

The standard-form theorem is a literature input, including the full
mesh equivalence in item 2. Its classical proof uses covering theory.
The following reduction uses finite algebras obtained from its grading.

Let P_1,...,P_n be the indecomposable projectives of S. Their sum is
the regular right module, and, with ordinary composition,

    End_S(direct_sum_i P_i)=S.

Consequently S inherits a nonnegative grading with S_0=k^n and
rad S=S_(>0). For each indecomposable X, the module

    M_X=Hom_S(direct_sum_i P_i,X)

has the grading induced by (10.1) and is X after forgetting the
grading. Composition makes it a right S-module. The usual equivalence
given by the regular module identifies its homogeneous module maps
with the corresponding components in (10.1).

Choose an integer h>=1 bounding all nonzero Hom degrees in (10.1).
There are finitely many pairs X,Y and finite-dimensional Hom spaces,
so such an h exists. In particular S_d=0 for d>h and every M_X is
supported in [0,h]. For a graded module M write

    (M<s>)_r=M_(r-s).

We work with finite-dimensional graded S-modules and maps of degree
zero. Then

    Hom_gr(M_X<s>,M_Y<t>)=Hom^(s-t)(X,Y).                (10.3)

**Graded classification.** Every indecomposable graded S-module is
isomorphic to exactly one M_X<s>.

To prove this, let V be an indecomposable graded module. The graded
category is Hom-finite and idempotent complete, hence Krull--Schmidt,
so End_gr(V) is local. Decompose its underlying module and choose maps

    f_j:V->M_(X_j),       g_j:M_(X_j)->V,
    sum_j g_j f_j=1_V.

Every such map is a finite sum of homogeneous S-linear maps: compare
degrees against each homogeneous element of S. Taking degree zero
in this identity gives

    1_V=sum_(j,d) (g_j)_(-d)(f_j)_d.

Some summand is invertible in End_gr(V), since the nonunits form its
maximal ideal. The corresponding homogeneous maps make V a graded
direct summand of a shift of M_(X_j). The latter is indecomposable
even after forgetting the grading, so this summand is the whole
module. Finally the underlying module determines X, and its least
nonzero degree determines s. This proves existence and uniqueness.

By (10.1)--(10.3), graded endomorphism rings of these indecomposables
are k, and any nonzero map between distinct ones has s>t. Thus this
graded category is directed. Its irreducibles are exactly the lifts
of degree-one maps, from M_X<t+1> to M_Y<t>: any higher-degree map
is a sum of paths and factors through the corresponding intermediate
graded objects.

## 11. Finite intervals and the surplus slope

For m>=0 let S_m be the algebra of the finite k-category with objects
(i,r), where 1<=i<=n and 0<=r<=m, and morphisms

    Hom((i,r),(j,s))=(e_j S e_i)_(r-s).                 (11.1)

Negative components are zero, and composition is multiplication in
S. An algebra of a finite k-category means the direct sum of all
its morphism spaces, with zero products for noncomposable pairs.
The algebra S_m is triangular, with m+1 diagonal blocks S_0=k^n,
so it has n(m+1) simple modules.

Its module category is exactly the full category of graded S-modules
supported in [0,m]. Explicitly, a graded module V assigns V_r e_i
to (i,r); an element a in (11.1) acts by right multiplication from
V_s e_j to V_r e_i. Conversely these action maps recover the graded
module by putting zero outside [0,m]. Associativity across the
boundary holds because S is nonnegatively graded: if the starting
and final degrees of a product are inside the interval, every
intermediate degree is also inside it. The equivalence preserves
Hom spaces, direct sums, and exact sequences.

The indecomposables of S_m are therefore exactly the shifts M_X<t>
whose support fits in [0,m]. There are finitely many, and Section 10
makes S_m directed. By (9.3),

    sigma(S_m)>=0 for every m.                          (11.2)

For each X, let l_X and u_X in [0,h] be its least and greatest nonzero
graded degrees. Its allowed shifts are

    -l_X<=t<=m-u_X.

Here and below O(1) denotes an error bounded independently of m,
with S and h fixed. Counting these shifts gives

    N(S_m)=(m+1)N(S)+O(1).                             (11.3)

We count arrows by their targets. If M_X<s> has a nonzero map into
M_Y<t>, equation (10.3) forces

    t<=s<=t+h.                                        (11.4)

For m>=2h and 0<=t<=m-2h, every possible incoming indecomposable
is supported in [t,t+2h]. This includes every intermediate object
in a nonzero radical-square factorization, since it too maps to the
target. All these objects and maps occur inside S_m, so the indegree
is exactly indeg_S(Y).

There are at most 3h N(S) other targets, because every allowed shift
lies in [-h,m]. By (11.4), each target receives maps from at most
(h+1)N(S) indecomposables. Their Hom dimensions are bounded by the
fixed Hom dimensions over S, and irreducible dimensions are no
larger. The total boundary indegree is therefore O(1), including
arrows which become irreducible only near a boundary. Hence

    a(S_m)=(m-2h+1)a(S)+O(1)=(m+1)a(S)+O(1).           (11.5)

Combining (11.3), (11.5), and n(S_m)=(m+1)n(S) proves

    sigma(S_m)=(m+1)sigma(S)+O(1).                      (11.6)

Divide by m+1 and let m tend to infinity. Nonnegativity in (11.2)
gives sigma(S)>=0, and (10.2) proves sigma(A)>=0.

## 12. Equality and the biseriality criterion

First we show that sigma(A)=0 forces sigma(S_r)=0 for every r>=0.
Fix r, put ell=r+h+1, and choose q>=1. Inside [0,M], where

    M=q ell-h-1,

retain the q intervals [j ell,j ell+r], for 0<=j<q, deleting all
primitive vertices in the gaps. Each gap has h degrees. There are
no morphisms between different retained blocks because S_d=0 for
d>h. A morphism within one block cannot factor through a deleted
vertex: degrees are monotone under nonzero morphisms, so every
intermediate degree stays in that same interval. Thus the quotient
by these vertices is the product of q copies of S_r.

Apply the directed deletion inequality successively in S_M and use
additivity on products. This yields

    q sigma(S_r)<=sigma(S_M).

By (11.6), sigma(S_M)=(q ell-h)sigma(S)+O(1), with the error
bounded independently of q. Dividing by q and letting q grow gives

    0<=sigma(S_r)<=(r+h+1)sigma(S).                     (12.1)

If sigma(A)=sigma(S)=0, all intervals S_r therefore have surplus
zero. By (9.3), every indecomposable S_r-module is thin and S_r
is biserial.

It remains to transfer biseriality to A. For a representation-finite
algebra C let beta_R(C) be the maximum number of nonprojective
indecomposable middle summands in an almost split sequence of right
modules, counting multiplicities and taking an empty maximum to be
zero. We prove for the single interval C=S_(h+2) that

    beta_R(S)<=beta_R(C).                               (12.2)

Let X be a nonprojective indecomposable S-module. Choose degree-one
representatives for all incoming irreducible bases. Their components
give a minimal right almost split map: radical nilpotence expresses
every radical map as a sum of paths ending with these components,
and their basis property gives minimality. In graded form its
sequence is

    0 -> K_X -> direct_sum_Y M_Y<1>^(a_YX)
      -> M_X -> 0,                                    (12.3)

where a_YX=dim_k Irr_S(Y,X). Its underlying sequence is almost
split. The target is supported in [0,h]; its middle and kernel are
supported in [1,h+1]. Thus it is a sequence in mod C.

It remains almost split in C. A degree-zero map that is a retraction
over S already has a degree-zero section. Thus a non-retraction in
C ending at M_X remains one over S; its almost split factorization
can be replaced by its degree-zero component. Right minimality also
passes: a degree-zero endomorphism fixing the last map is invertible
ungraded, and its inverse has degree zero. The sequence is therefore
the almost split sequence ending at M_X in C.

If Y is nonprojective over S, apply (12.3) to Y and shift once more.
Its middle and kernel are supported in [2,h+2], and its target is
M_Y<1>. This nonsplit epimorphism lies inside C, so M_Y<1> is
nonprojective there. Every nonprojective middle summand counted over
S is consequently counted in C, with the same multiplicity. This
proves (12.2).

Suppose now that sigma(A)=0. By (12.1), C is biserial. The
one-sided Skowroński--Waschbüsch criterion in Section 1 gives
beta_R(C)<=2. Equation (12.2) and the AR correspondence preserving
projective vertices give beta_R(A)=beta_R(S)<=2. The same criterion
makes A biserial. By [PS, Theorem 2], it is special biserial. Conversely,
[BHK, Theorem 3.5] gives sigma(A)=0 when A is special biserial.

Together with Section 11 this proves both assertions of the theorem.

## 13. Literature inputs and locators

The references below supply only the inputs stated in the proof. All
are used over an algebraically closed field. Statements written for
left modules apply to right modules by passing to the opposite algebra
or by k-duality; the Hom matrix is transposed, which preserves its
magnitude.

**[AIR]** T. Adachi, O. Iyama, and I. Reiten, *τ-tilting theory*,
Compositio Mathematica **150** (2014), 415--452;
[arXiv:1210.1036v4](https://arxiv.org/abs/1210.1036v4).
Section 1.2 recalls the stable and costable forms of AR duality used
in (1.2). Existence, uniqueness, and the irreducible-multiplicity
description of almost split sequences are ordinary AR theory.

**[BG]** K. Bongartz and P. Gabriel, *Covering spaces in representation
theory*, Inventiones Mathematicae **65** (1981/82), 331--378.
Section 5.1, pp. 351--352, gives the mesh-category description and
its identification with the associated graded indecomposable
category. For the full equivalence with the modules of the standard
form used in Section 10, the relevant steps are Section 2.9,
(i) implies (ii), p. 343; the Auslander-category description in
Section 2.8, p. 341; and restriction to projective vertices at the
end of Section 2.4, p. 339.

**[BHK]** E. D. Børve, D. Horiatakis, and M. Kalck,
*Magnitude of module categories*,
[arXiv:2607.07555v1](https://arxiv.org/abs/2607.07555v1) (2026).
Lemma 1.9 gives chi=2N-n-a, and the preceding discussion of
Auslander algebras gives invertibility of the Hom matrix. Theorem
3.5 gives equality for representation-finite special biserial
algebras. In the versioned source `magnitude.tex`, the counting
statement is `lem:MagARQuiver`, lines 381--386; the converse is
`thm:SpecialBiserial`, lines 791--793. The existence and
module-category identification occur in lines 315--353.

**[BrG]** O. Bretscher and P. Gabriel, *The standard form of a
representation-finite algebra*, Bulletin de la Société Mathématique
de France **111** (1983), 21--40. Section 3.1, p. 36, constructs
the standard form from the projective vertices of the mesh category
and states preservation of finite representation type and the AR
quiver. Together with [BG], this gives both clauses of the
standard-form input in Section 10, component by component if the
algebra is disconnected.

**[Dilworth]** R. P. Dilworth, *A decomposition theorem for partially
ordered sets*, Annals of Mathematics (2) **51** (1950), 161--166.
The finite-poset theorem says that the minimum number of chains in
a partition equals the largest antichain size. Only its width-two
case is used in Section 6; the simultaneous-basis argument is proved
there explicitly.

**[PS]** Z. Pogorzały and A. Skowroński, *On algebras whose
indecomposable modules are multiplicity-free*, Proceedings of the
London Mathematical Society (3) **47** (1983), 463--479.
Proposition 1, pp. 464--466, makes an algebra with only
multiplicity-free indecomposables representation-finite and biserial.
Theorem 2, p. 466, gives a special biserial presentation for every
basic representation-finite biserial algebra.

**[SW]** A. Skowroński and J. Waschbüsch, *Representation-finite
biserial algebras*, Journal für die reine und angewandte Mathematik
**345** (1983), 172--181. The introduction, p. 172, defines beta_R
using nonprojective middle summands of right-module almost split
sequences, beta_L using left modules, and beta=max{beta_R,beta_L}.
It states that beta_R<=2, beta_L<=2, and beta<=2 are equivalent,
attributing to Gabriel the equality beta_R=beta_L whenever either
is at least three. The Corollary to Theorem 1, p. 173, identifies
beta<=2 with biseriality for representation-finite algebras. Together
these give exactly the one-sided criterion used in Sections 1 and 12.

## Provenance and evidence scope

This is one complete assembly of the simplified proof, with the
literature boundary stated above. Its mathematical status is
proved/agent; the separate agent audit linked above found no substantive gap. The
standard-form and biseriality imports remain, and the finite
intervals are constructed from a grading. No independence from the
covering methods in the proofs of the imported results is asserted.

The local replacements are recorded in the notes on
[ambient boundary multiplicities and Ext](notes/2026-09-19-191454-ambient-boundary-and-irreducible-ext-simplification.md),
[equality from commutative squares](notes/2026-09-19-192755-poset-equality-from-commutative-squares.md),
[direct poset realization](notes/2026-09-19-194413-direct-poset-realization-by-generated-relations.md),
[quotient sequences and the arrow count](notes/2026-09-19-195304-direct-quotient-sequences-and-global-arrow-count.md),
and [height from the boundary](notes/2026-09-19-200232-grading-directly-from-the-boundary.md).
The general reduction uses the grading and classification from the
[finite graded proof](notes/2026-09-19-182152-finite-graded-global-proof.md)
and the [bounded counts and one-sided AR transfer](notes/2026-09-19-204804-bounded-interval-count-and-one-sided-equality.md).
The stronger [exact counts and two-sided transfer](notes/2026-09-19-184623-exact-graded-counts-and-ar-transfer.md)
remain available separately.
The alternative [all-orbit averaging route](notes/2026-09-19-182152-all-orbit-average-and-hammock-import.md)
is not needed in this assembly.

The retained relative-sequence and compensation arguments also appear
in the manuscript, source
blob `b8bae236f92b9bdf02568ed76c01cfe2dbef4bf8`. The independently
audited [frozen proof F1](notes/2026-09-10-211227-frozen-research-proof.md)
has a different global reduction. Its
[audit](notes/2026-09-10-222631-independent-audit-of-frozen-proof-f1.md)
does not certify the later replacements assembled here.
