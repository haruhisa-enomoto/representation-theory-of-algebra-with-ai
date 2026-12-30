# Good mutation and the nondualizing limit of a summand deletion

Date: 2026-10-21T01:21:05+09:00
Agent: /root/nakayama_extension; integrated by /root

Status: proved/agent; not independently audited or owner-checked.
No novelty assertion is made for the exchange construction. The argument
includes the finite approximation and exact-core assertions needed here.
It does not prove resolving PIC.

All modules are finite left modules. A good Wakamatsu module means a
module whose additive closure is the core of some complete hereditary
cotorsion pair in finite modules, using the established
[core/good equivalence](2026-10-08-195746-good-wakamatsu-equivalences.md).
The finite-generation and finite-extension approximation inputs are those
of the [bounded extension argument](2026-10-08-195746-good-wakamatsu-equivalences.md#bounded-extension-generation-and-transport).
The parity input below is the
[Hom-pairing theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).
The parity application was suggested by `/root`; the constructing agent
integrated it and the fixed-algebra finiteness reformulation into this proof.

## One monomorphic exchange preserves goodness

Let A be an Artin algebra, let C be a contravariantly finite resolving
subcategory of mod A, and write its basic injective cogenerator as

    U = U' direct-sum W,

where W is indecomposable and W does not belong to add U'. Choose a
minimal left add U'-approximation

    u:W -> U_0',       U_0' in add U'.

Assume u is a monomorphism, and write its exchange sequence as

    0 -> W --u--> U_0' --q--> K -> 0.                             (1)

The monomorphism assumption is automatic if U' is an ambient injective
cogenerator. In particular, it is automatic when A is self-injective
and U' contains an ambient projective generator.

Use C * add K for the modules X in sequences

    0 -> C_0 -> X -> K_0 -> 0,       C_0 in C, K_0 in add K.

Set

    C^+ = add(C * add K).

**Theorem.** C^+ is contravariantly finite and resolving, with exact
injective cogenerator U' direct-sum K. Moreover, K is indecomposable,
does not belong to add U, and does not belong to C. Hence

    C is properly contained in C^+,
    |U' direct-sum K| = |U|.

Thus the exchange is a good Wakamatsu mutation. It replaces W by a
new summand, rather than removing a summand from the count.

### Orthogonality

Since U is the injective cogenerator of the resolving category C,

    Ext_A^{>0}(C,U)=0.

Applying Hom_A(C,-) to (1) gives

    Ext_A^{>0}(C,K)=0.                                          (2)

The left approximation property gives Ext_A^1(K,U')=0; higher
Ext_A^r(K,U') vanish by dimension shifting and selforthogonality of U.
Also Ext_A^{>0}(U',K)=0 by (2). Finally, apply Hom_A(K,-) to (1):
the vanishings just proved and

    Ext_A^{r+1}(K,W) ~= Ext_A^r(W,W)=0       for r>=1

give Ext_A^{>0}(K,K)=0. Thus U' direct-sum K is selforthogonal.

### Resolving closure

Equation (2) implies Ext_A^1(C,add K)=0. Consequently the two middle
factors in

    (C * add K) * (C * add K)

can be interchanged: an extension with subobject in add K and quotient
in C splits. Associativity of extension products, extension closure of
C, and selforthogonality of K then show that C * add K is extension
closed. Its additive summand closure C^+ is extension closed as well.

Equation (1), with W and U_0' in C, implies that an ambient syzygy of
K belongs to C. Indeed, compare (1) with a projective cover of K;
the standard pullback argument and resolving closure give the claim.
The horseshoe construction now gives

    Omega(C^+) subset C.

Since C^+ contains all ambient projectives and is extension closed
and summand closed, closure under syzygies implies closure under kernels
of epimorphisms. Explicitly, for an epimorphism X -> Y in C^+, pull
back a projective cover of Y. Its kernel sequence expresses the original
kernel, up to a projective summand, as an extension of X by Omega Y.
Thus C^+ is resolving.

### Finite approximation

Write C=add F_r(add G) using the established uniform extension
generation theorem. Then

    C^+ = add F_{r+1}(add(G direct-sum K)).                        (3)

For the nontrivial inclusion, add a complement to the C term in an
extension 0 -> C_0 -> X -> K_0 -> 0 so that this term has a filtration
of length at most r by add G. The resulting module has a filtration
of length at most r+1 by add(G direct-sum K).

For the reverse inclusion, C^+ is extension closed and contains G and K.
Thus (3) holds. The finite-extension approximation theorem used in the
thread now makes C^+ functorially finite; in particular it is
contravariantly finite. No arbitrary union or unrestricted resolving
closure is used at this finite step.

### The exact injectives

The orthogonality above shows that U' and K are injective in C^+.
It remains to show that they are enough.

For C_0 in C, take an old injective inflation

    0 -> C_0 -> U_C -> C_1 -> 0,       U_C in add U, C_1 in C.

Write U_C as a sum of an add U' term and copies of W, and replace
each W by its inflation (1). This gives an inflation

    C_0 -> U_C',       U_C' in add U',

whose cokernel L is an extension

    0 -> C_1 -> L -> K^a -> 0.

Hence L belongs to C^+.

Now let 0 -> C_0 -> X -> K_0 -> 0 represent an object of
C * add K. Push out C_0 -> X along C_0 -> U_C'. The pushout is an
extension of K_0 by U_C', and it splits because Ext_A^1(K,U')=0.
Thus X admits an inflation into U_C' direct-sum K_0 with cokernel L
in C^+. The same conclusion passes to direct summands: compose a
split inclusion with such an inflation and use extension closure of C^+
for its cokernel.

Therefore U' direct-sum K is an injective cogenerator. Every relative
injective splits off one of these inflations, so the full injective
class is exactly add(U' direct-sum K).

### Indecomposability and strict enlargement

First, q in (1) is a right add U'-approximation: apply Hom_A(U',-)
and use Ext_A^1(U',W)=0.

The two approximation properties give an isomorphism

    End_A(W)/[add U'](W,W)
       ~= End_A(K)/[add U'](K,K).                                (4)

Here [add U'] denotes the maps factoring through add U'. To construct
the map, extend an endomorphism of W to U_0' using the left
approximation, then descend it to K. Different extensions change
the descended map by a map through U_0'. Conversely, lift an
endomorphism of K to U_0' using the right approximation, then restrict
it to W. A map factoring through add U' induces zero in the opposite
quotient, and these two constructions are inverse.

For clarity, the kernel calculation can be checked directly. If an
endomorphism of U_0' descends to zero on K, it factors through the
inclusion W -> U_0'; its restriction to W therefore factors through
U_0'. If the descended endomorphism merely factors through add U',
lift that factorization through q first and subtract it, reducing to
the preceding case.

The ring on the left of (4) is nonzero and local, since W is
indecomposable and not in add U'. Therefore K has exactly one
indecomposable summand outside add U'.

It has no nonzero summand in add U'. If N were such a summand, pulling
(1) back along N -> K would split because Ext_A^1(N,W)=0. This would
give a summand N of U_0' on which u has zero component. Projection
away from N would then be a noninvertible endomorphism fixing u,
contrary to left minimality. Thus K is indecomposable and is not in
add U'.

Finally K cannot belong to C. If it did, (1) would be a C-conflation
and would split because W is injective in C. That would put W in
add U'. In particular K is not isomorphic to W and is not an ambient
projective. Since K belongs to C^+, the inclusion C subset C^+ is strict.

## Iteration over a self-injective algebra

Assume now that A is self-injective and that U' contains an ambient
projective generator. Put C_0=C and W_0=W. Inductively choose minimal
left add U'-approximations

    0 -> W_n -> U_n' -> W_{n+1} -> 0

and put

    C_{n+1} = add(C_n * add W_{n+1}).

Each approximation is monomorphic: any embedding W_n into an ambient
injective, which belongs to add U', factors through it.

The theorem gives, for every n,

    C_n contravariantly finite and resolving,
    Inj(C_n)=add(U' direct-sum W_n),
    C_n properly contained in C_{n+1},
    W_{n+1} not in C_n.

Consequently all W_n are pairwise nonisomorphic. Mutation cannot
terminate by turning W_n into a summand of U' or an ambient projective.
The core count stays constant at every finite step.

This does not assert that the lengths or dimensions of W_n tend to
infinity. Nor does finite Loewy length of A bound the length of this
chain: the finite extension generator changes at each step.

## The limit really deletes the summand, but loses finite approximation

Set

    C_infinity = union over n>=0 of C_n.

It is resolving and summand closed, because the C_n form an increasing
chain. The object U' is injective in it, since it is injective at every
finite stage.

It is also an injective cogenerator. For X in C_n, choose an inflation
into add(U' direct-sum W_n) with cokernel in C_n. Replace the W_n
summands in the target by their next exchange inflation into add U'.
The new cokernel belongs to C_{n+1}. Thus X has an inflation into
add U' with cokernel in C_infinity.

Hence

    Proj(C_infinity)=proj A,
    Inj(C_infinity)=add U'.                                     (5)

So a summand has genuinely disappeared at the infinite limit.

However, C_infinity has no finite extension-and-summand generator,
even if one allows arbitrarily long finite filtrations. Any finite
candidate G belongs to some C_N. Since C_N is already extension
closed and summand closed, every object obtained from G by extensions
and summands remains in C_N. It cannot generate W_{N+1}.

The established intrinsic finite-generation criterion therefore gives

    C_infinity is not contravariantly finite and is not dualizing. (6)

This conclusion does not use parity. It identifies the exact point
where the controlled deletion leaves the resolving PIC hypotheses.

## The deletion has wrong parity for every finite complete pair

Under the self-injective starting hypotheses above, the parity theorem
for good Wakamatsu modules gives

    |U| = s(A) modulo 2.

Deleting the single indecomposable summand W gives

    |U'| = |U|-1 != s(A) modulo 2.

Consequently U' is not good. There is no complete hereditary cotorsion
pair in finite A-modules with core add U', including a pair unrelated
to the original C. This conclusion is an application of the established
parity theorem; it does not rely on a proposed classification of pairs
with that core.

The nondualizing union above therefore realizes an absolute loss of
goodness after deletion. It is not merely a candidate awaiting a
different finite completion.

## The structural obstruction to a monotone repair

Suppose a contravariantly finite resolving category C* contains C and
has injective cogenerator U'. Then C* contains the entire mutation
union.

Indeed, if W_n belongs to C*, an admissible inflation of W_n into
add U' is a left add U'-approximation, by relative injectivity of U'.
Its minimal left approximation is the one used above. Removing
redundant target summands shows that its cokernel W_{n+1} belongs to
C*. Induction gives C_infinity subset C*.

Such a C* would have to strictly enlarge the whole union. Every finite
extension generator for C* must include an object outside C_infinity;
otherwise it lies at one finite stage and cannot generate the union.
Thus completing the mutation chain inside finite modules requires
new objects not obtainable at any finite mutation stage.

This is a structural conditional about monotone repairs containing the
original C. In the self-injective situation under discussion, the parity
argument in the preceding section rules out both such a repair and any
unrelated finite complete pair with core add U'.

For the self-injective counting problem, the finite stages have the
same positive even heart count if the initial heart is nonzero.
The limit (5) decreases the defect by one, but (6) prevents applying
the parity theorem there. Controlled mutation therefore gives an
infinite strict chain and an explicit approximation failure at the
deletion limit, not an odd-defect good module.

## A fixed-algebra finiteness reformulation

Fix a self-injective Artin algebra A. Consider isomorphism classes of
basic good Wakamatsu A-modules: each indecomposable summand occurs
exactly once, and arbitrary positive summand multiplicities do not
produce additional classes in this set.

**Corollary.** The following are equivalent:

1. Resolving PIC holds for A.
2. There are only finitely many basic good Wakamatsu A-modules up to
   isomorphism.
3. The only basic good Wakamatsu A-module is the basic projective
   generator A_0.

Indeed, every complete hereditary pair over a self-injective A has
all ambient projectives in its core: they belong to its resolving
left class, and ambient injectivity makes them relatively injective
there. Thus every basic good module contains A_0 as a summand.
If resolving PIC holds, its count is s(A), leaving no additional
summands. The module A_0 itself is good, for example through the
pair (proj A,mod A). This proves (1) implies (3), and (3) implies
(2) is immediate.

Conversely, if resolving PIC fails for A, choose a basic good core
U containing a nonprojective indecomposable summand W, and write
U=U' direct-sum W. The fixed complement U' still contains A_0.
The iteration above yields the basic good modules

    U' direct-sum W_n,       n>=0.

The W_n are pairwise nonisomorphic and none belongs to add U'.
Hence these are infinitely many distinct basic good modules.
This proves the contrapositive of (2) implies (1).

The corollary is an equivalent-strength reformulation for a fixed
self-injective Artin algebra, not a resolution of PIC. No analogous
claim is asserted here for arbitrary non-self-injective algebras.

## Relation to the completion literature

Enomoto's *Maximal self-orthogonal modules and a new generalization of
tilting modules*, arXiv:2301.13498v2, characterizes Bongartz completion
of a selforthogonal module by a finite cover of its perpendicular
category; see local TeX lines 572--622. That criterion does not
provide the missing finite completeness of the deletion limit.

The source
`references/items/arxiv/2604.10118v1/source/4PWT-___2.tex`,
lines 403--408, defines a left mutation of projectively Wakamatsu
tilting modules by the same shape of exchange sequence, assuming the
resulting module is again of the required class. Its later theorem
transports already-existing mutations through one-point extensions.
It is not used for the finite-completeness assertion proved here.

## Canonical implications

The monomorphic exchange supplies a good mutation at full Artin-algebra
scope. Over self-injective algebras it gives a strict infinite chain with
constant core count whenever a nonprojective good core summand exists.
Its union loses one core summand and all finite extension generation.
Parity excludes goodness of the deleted core through any other pair as well.
The finiteness of basic good modules is equivalent to fixed-algebra PIC
in the self-injective case; neither assertion has been resolved here.
