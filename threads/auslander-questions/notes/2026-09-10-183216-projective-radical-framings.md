# Framings of sums of projective radicals

Date: 2026-09-10T18:32:16+09:00
Agent: /root

Status: proved/agent. The classification and the exceptional-module bound
hold over every field. The bound for the whole class and its translation
orbits is stated over algebraically closed fields of characteristic five,
using the previously established old, coinduced and boundary bounds.
The global candidate bound and AUS-047 remain open.

Use the right-module algebra A=B[N] and notation of the
[construction note](2026-09-10-014446-three-graded-brick-attachment-and-controlled-framings.md).
Write P_a,P_b,P_c for the old projectives, C for coinduction from B,
and J=rad B. A framing is a triple (V,Y,f), with
f:V⊗N→Y. All direct sums and vector spaces below are finite.

## Statement

Over every field, there are exactly eight indecomposable A-modules
whose old restriction belongs to add(rad P_a⊕rad P_b⊕rad P_c):

    S_o;
    rad P_a, rad P_b, rad P_c;
    C(rad P_a), C(rad P_b), C(rad P_c);
    Z.

Here Z has new space k and old part rad P_a⊕rad P_c. Its arrow w
maps to a nonzero vector in soc P_a=S_b, and u maps to a nonzero
vector in soc P_c=S_a. Its old dimension vector is (5,5,4).
The two choices of nonzero scalars do not change its isomorphism class.

The almost split middle of Z has at most two indecomposable summands
over every field. Consequently every member of this eight-object list,
and every nonprojective member of its defined τ-orbit, has α≤2 over
algebraically closed fields of characteristic five.

The statement allows arbitrary multiplicities and arbitrary, ungraded
framings of the indicated old restrictions. It is not restricted to
one projective radical at a time.

## Replacing projectives by their radicals

First consider framings whose old part is B-projective. Every map
N→P to such a projective has image in rad P. Indeed N has dimension
three, whereas each indecomposable projective has dimension eight.
A map to an indecomposable projective whose image meets its top would
be surjective by Nakayama's lemma, and would split. This is impossible.
Apply this observation to each projective summand.

The operation

    (V,P,f) ↦ (V,rad P,f)                              (1)

is therefore defined on this entire framing category. It is full onto
the category with old part in add(rad P_a⊕rad P_b⊕rad P_c).
To see fullness, extend an old map rad P→rad Q to P→Q using
B-injectivity of Q. Its restriction is the original map, so it still
satisfies the framing equation. Every map of projectives preserves
their radicals. Density follows by viewing any framing into rad P
as a framing into P.

The kernel of (1) consists of maps with zero new component and old
component killing rad P. Such a map has image in soc Q. Since
soc Q⊂rad Q for all the old projectives, two kernel maps compose
to zero. Thus (1) has a square-zero kernel ideal. The induced
surjection on endomorphism rings has nilpotent kernel, so locality
is preserved and reflected. Isomorphisms lift as well: lifts of
mutually inverse maps have compositions equal to identities modulo
the nilpotent kernel, hence invertible. Accordingly (1) gives a
bijection on indecomposable isomorphism classes.

This argument is more general than the example: it works for a
self-injective old algebra without simple projective summands whenever
every attachment map into a projective lands in its radical.

## Classifying the projective-old-part category

For this candidate the indecomposables with projective old part are

    S_o, C(P_a), C(P_b), C(P_c), P_a, P_b, P_c, τS_o.    (2)

Here is a proof which does not presuppose finite representation type.
Split off S_o summands from M=(V,P,f). The adjoint framing map
V→Hom_B(N,P) is then injective: its kernel is precisely a split
S_o summand. The natural map M→C(P), with identity old component,
is an injective envelope. Its old part is essential because it is
all of P, and C(P) has no S_o submodule. Its cokernel is S_o^d.
Thus a noninjective indecomposable M has a minimal injective
copresentation

    0 → M → C(P) → S_o^d → 0.

Applying inverse Nakayama to the last two terms shows that τ⁻¹M
is a quotient of P_o^d. It is indecomposable and nonprojective.

The [generated-part proof](2026-09-10-021414-generated-parts-and-the-exceptional-thin-framing.md)
classifies Fac P_o into exactly five indecomposables:

    P_o, S_o, X_a, X_b, X_ab,

where X_a, X_b, X_ab have dimension vectors (1,1,0,0),
(1,0,1,0), (1,1,1,0), respectively, with their available new arrows
nonzero. One can also see this directly in the commutative diamond
o→a,b→c. A nonzero c-part splits off copies of its injective P_o;
with c-part zero, the two kernels in the new space decompose the
remaining generated fork representation into the four displayed forms.

Their minimal presentations give

    τX_a=P_a,  τX_b=P_c,  τX_ab=P_b.

For example the kernels of P_o→X_a and P_o→X_b are generated
at b and a, respectively; the corresponding Nakayama maps I_b→S_o
and I_a→S_o kill precisely the old projectives P_a and P_c.
For X_ab the kernel is S_c and the map is I_c→S_o, with kernel P_b.
The presentation of S_o has first projective term P_a⊕P_b, mapping
to P_o by u,w. Thus τS_o has old part P_c⊕P_a and new space k,
framed diagonally into their two socles. These four translates and
the four injectives give exactly (2).

Applying (1) to (2) gives the asserted eight radical-old-part forms.
In particular C(P_j) maps to C(rad P_j), because
Hom_B(N,rad P_j)→Hom_B(N,P_j) is an isomorphism. The only form
not already covered by old, coinduced or simple endpoints is Z.

For completeness the same argument recognizes finite injective
dimension intrinsically: id_A M is finite if and only if its old
restriction is B-projective, and then id_A M≤1. Restriction sends
A-injectives to B-injectives, and B is self-injective; this proves
necessity. The displayed injective copresentation proves sufficiency.

## A general middle-count estimate

For an almost split sequence of finite modules over a k-algebra,

    0 → L --a→ E=⊕_(i=1)^r E_i --b→ M → 0,

count all indecomposable summands with multiplicity. Write a_i,b_i
for its component maps. Then

    r−1 ≤ dim_k Hom(L,M).                              (3)

Indeed the r maps b_i a_i sum to zero. If
Σ t_i b_i a_i=0 with t_i∈k, exactness gives
diag(t_i)a=az for an endomorphism z of L. Consequently
a_i(t_i−z)=0 for every i. Each a_i is nonzero, so t_i−z cannot be
a unit. End(L) is local; subtraction of any two such elements
shows that (t_i−t_j)1 belongs to its radical. A nonzero scalar
multiple of the identity is a unit, so all t_i are equal.
The full mesh relation is the only scalar relation, proving (3).
The same argument applies in the graded category. No algebraic
closure or split endomorphism-ring hypothesis is needed.

## The graded map bound for Z

Give each old P_j generator degree −1. The old part of Z is then
generated in degree zero and supported in degrees 0,1,2. Give its
new space degree one; u and w land in the old socles in degree two.
This is a grading for Z.

We prove

    dim_k Hom_gr A(τZ,Z)≤1.                            (4)

The old projective cover of rad P_j, in this grading, has its three
generators in degree zero and its relation generators all in degree
one. This is the elementary linear presentation of the radical of
the exterior algebra: the three square relations and three pairwise
anticommutativity relations generate the kernel of the three-generator
cover. To check generation directly, these relations reorder the
distinguished initial generator and subsequent arrow word into the
usual nonempty exterior monomials; repetitions vanish. The resulting
quotient has the seven basis monomials of rad P_j. The calculation
respects the cyclic vertex grading and works also in characteristic two.

The minimal cover P₀→Z adds P_o with generator degree one to the
old cover. Its kernel has the old linear relation generators and
exactly two further minimal generators in degree two: at a and b,
the new u and w vectors minus old lifts of their socle images.
These two generators are independent modulo the old relation module
because their new-arrow components are independent. They generate
the whole remaining kernel: any vector in the old restriction of
P_o is generated by u,w, so subtracting their relations leaves an
old relation. There are no further minimal generators. Thus P₁ has
old projective generators in degrees one and two, with precisely
one degree-two generator at each of a,b.

Apply ν_A to P₁→P₀ and put T=τZ=ker(ν_A P₁→ν_A P₀).
At old vertices a,b in degree two, the source consists just of
the two socles arising from those two degree-two generators; the
target is zero. Hence

    dim T_(a,2)=dim T_(b,2)=1.                          (5)

At the new vertex in degree one, the source is also k². The old
degree-one relation generators contribute no new space in degree
one: I_a and I_b have their new coordinate one degree below their
old socle, and I_c has it two degrees below. The target at this
vertex and degree is the single S_o coming from P_o in P₀.
Each of the u,w relations induces a nonzero coordinate map to it,
since its P_o component is the corresponding new arrow with unit
coefficient. Thus

    dim T_(o,1)=1,

and both its u and w maps to the one-dimensional spaces in (5)
are nonzero. After choosing bases its new coordinate is the kernel
of (1,1):k²→k.

The injective envelope J₀ of Z consists of I_a⊕I_b, with both
old socles in degree two. The old part is P_c⊕P_a generated in
degree −1. The inclusion of Z is the old radical inclusion and
the one-dimensional diagonal in the new degree-one space k².
Both diagonal coordinates are nonzero.

By the defining Hom formula for graded indecomposable injectives,
(5) gives Hom_gr(T,J₀)≅k². Its two coordinates can be measured
as the scalars on T_(a,2),T_(b,2). Since both new-arrow maps of
T at degree one are nonzero, the corresponding two coordinates
of the image of T_(o,1) are nonzero scalar multiples of these
two scalars. To land in the fixed diagonal of Z imposes one
nontrivial linear equation on them. Additional conditions, if any,
can only reduce the space. This proves (4).

The classification already proves Z indecomposable. Its grading
and the checked Gordon–Green forgetful theorems allow us to compute
its ordinary middle count in the graded category; see the
[graded-framing proof](2026-09-10-084150-two-operator-framings-have-indecomposable-middle-terms.md)
for the source locators and field scope. Equations (3) and (4)
give α(Z)≤2 over every field, including all projective middle
summands and their multiplicities.

## Scope and canonical implications

The old and coinduced forms are bounded by the construction note
and Claim 18; S_o is already a two-middle boundary endpoint.
Together with (4), this controls the entire eight-object class
over algebraically closed characteristic five. The complete
projective/injective boundary and the usual translation identity
extend the bound to each defined nonprojective τ-orbit.

This adds a class explicitly excluded by Claim 23's separated-radical
condition. It does not remove that condition for arbitrary old
restrictions: an injective summand of rad Y on the separated quiver
need not, by anything proved here, come from a direct summand
rad P_j of Y. General mixtures, other old restrictions, and orbits
not meeting a controlled class remain unresolved.

The diagnostic over F₅ used QPA 0.1.0 after the Python smoke check.
For the graded Z it returned dim Hom_gr(τZ,Z)=1 and two middle
summands of dimension fifty each. It is motivation only; none of
the theorem relies on this finite check. The scratch scripts are
`radical_framing_probe.py` and `graded_radical_pair_probe.py` under
`.research-scratch/auslander-questions/2026-09-10-quadratic-framing/`.
Both completed. No new numerical claim or data/ artifact is promoted.
