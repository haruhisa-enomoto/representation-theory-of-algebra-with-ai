# Finitely many categories of inverted maps or a strictly descending chain

Date: 2026-12-31T19:19:03+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Work over a basic finite-dimensional algebra A over an algebraically
closed field k. Use finite right modules. For a map f:P → Q of
finite projectives put

    J(f) = {X | Hom(f,X) invertible},      D(X) = {f | X in J(f)}.

Use the two-term homotopy category, so isomorphisms represent zero.
Conflations are triangles. Write [X] for the ordinary composition
vector. Fix a sincere S and consider the following poset under
inclusion.

    L(S) = {D(S ⊕ Y) | [Y]=m[S], m a positive integer}.

In words, besides S we may prescribe one further module of the
same composition vector as a sum of copies of S. Direct sums
let us prescribe any finite number of them.

There is a finite collection already in this poset. Each f in D(S)
gives the simple factors of S in the wide category J(f). Denote
their sum without repetitions by B(f). Then D(B(f)) belongs to
L(S) by using the factors with repetitions for Y. This includes
f=0 and D(B(0))=0. Only finitely many different B(f) occur.
Indeed the submodules of S in J(f) are determined by which of
the finitely many possible composition vectors give equal
dimensions under Hom(P,−) and Hom(Q,−). A maximal chain gives
the factors.

**Theorem.** The following are equivalent.

1. Every D(B(f)) has enough projectives.
2. Every D(B(f)) has enough injectives.
3. L(S) consists just of these finitely many D(B(f)).
4. L(S) satisfies the descending chain condition.
5. Each member of L(S) of rank one contains a nonzero rigid
   object. Rank means dimension of the span of the indices
   [Q]−[P].

By the [projective criterion](2026-12-31-184449-enough-projectives-among-the-maps-inverted-by-a-semibrick.md)
and [completion](2026-12-31-185635-the-two-closures-of-a-category-defined-by-inverting-maps.md),
(1) means functorial finiteness of all the torsion-free classes
Filt Sub B(f). In (2) use Filt Fac B(f). This result concerns
all the B(f) taken together. We do not identify the two individual
finiteness conditions at one chosen f.

If the conditions fail, a **single** D(S ⊕ Y) in L(S) of rank
one has no nonzero rigid object. Its two closures, its inversion
tests and the maps witnessing the failure are ordinary categorical
data. In particular no pencil of extensions is needed to carry the
failure from one category to another.

## 1. From the ends to the descending chain condition

Assume (1). For f in D(S) put B=B(f), V={}^⊥B. Use Hom for
perpendiculars. In the finite-length tilted heart

    H(V)=V^⊥[1] ∗ V

the shifted Bᵢ[1] are simple by [the shifted simple argument](2026-12-31-184449-enough-projectives-among-the-maps-inverted-by-a-semibrick.md#2-what-one-approximation-does-to-the-shifted-simples).
Here and below the subobject is first in ∗.

Suppose f also inverts Y with [Y]=m[S]. Its V-free quotient Z
is filtered by submodules of individual Bᵢ. On those submodules
f evaluates injectively, and on Z surjectively since Z is a
quotient of Y. Thus each submodule in the filtration inverts f
by adding the dimension differences. Each nonzero factor must
then be a whole Bᵢ by simplicity. The V-part of Y therefore has
class in the span of the Bᵢ. In the length heart it can only have
shifted Bᵢ[1] as factors, by independence of the simple classes.
Since it admits no nonzero shifted subobject it vanishes. Thus
Y is filtered by the Bᵢ.

For any X we may [choose h in D(X)](2026-12-31-185635-the-two-closures-of-a-category-defined-by-inverting-maps.md#3-starting-with-any-module)
such that D(X) is already given by the simple factors of X in
J(h). Apply this with X=S ⊕ Y. By the preceding paragraph
those factors are just B(h), proving (3). Duality gives the same
from (2), and (3) implies (4).

If D(H) in L(S) has rank one and no nonzero rigid object, use
[the rank one theorem](2026-12-31-191457-rigidity-and-simultaneous-inversion-when-the-indices-span-a-line.md).
We may take H=S ⊕ Y. Start with any nonzero f there. Some X
inverting another nonzero member does not invert f. The classes
of the simple factors of H in J(f) span the common hyperplane.
Adjoin to copies of X enough of those factors to obtain X′
of class b[H], by the calculation in §3 there. Then D(H ⊕ X′)
is nonzero by simultaneous attainment and is strictly smaller.
It still has rank one and no nonzero rigid object. Repeat to get
a strictly descending chain in L(S). This proves (4) ⇒ (5).

## 2. Restricting a finite list of maps

We use [the rank calculation by traces of cokernels](2026-12-31-181816-the-torsion-pair-obtained-by-taking-traces-of-cokernels.md).
Denote the cone of indices for inverting X by C(X) and the cone
for surjection on X by R(X). The cones are closed rational
polyhedral. Rational points after positive scaling are attained
by actual maps, with simultaneous attainment of finite lists.
At a rational a denote by Fₐ,Tₐ,Jₐ the three classes for attainable
injection, surjection and bijection on modules, and put Uₐ={}^⊥Fₐ.
Recall

    Tₐ=Uₐ ∗ Jₐ,            X in Uₐ  iff  a in int R(X).

At f in D(S) the smallest face of C(S) containing its index is
C(B(f)), with span annihilating precisely the span of the Bᵢ.
This is [the face property of inversion](2026-12-31-181816-the-torsion-pair-obtained-by-taking-traces-of-cokernels.md#4-two-consequences-about-inversion).
The simple factors of S for J(f) and for Jₐ at that index are
the same, by equality of dimensions on submodules.

Here is an equivalent form of (5).

> There is a finite list of objects e in D(S) such that for
> every [Y]=m[S], the indices of the listed e inverting Y
> generate C(S ⊕ Y) as a cone. The list need not be rigid.

Indeed in rank one without rigidity take one further module
as in §1 for each nonzero listed e in the rank one category.
Adjoining them all still leaves a nonzero category by finite
simultaneous attainment, but none of the nonzero entries of
the list. Thus the displayed assertion implies (5).

Conversely, assume (5). For any extreme ray of C(S ⊕ Y) split
S ⊕ Y into its simple factors for a map on that ray and let H
be their sum with repetitions. Then D(H)=D(S ⊕ H) has rank one
by the face property. By (5) it contains a nonzero rigid e.
Such an e attains all possible ranks on its ray by openness of
the orbit. Its J(e) has independent simple classes by [§2 of the
rank one argument](2026-12-31-191457-rigidity-and-simultaneous-inversion-when-the-indices-span-a-line.md#2-when-one-map-suffices).
Thus Y and Sᵐ have the same multiplicities there. The simple
factors of S alone already cut out the ray. It is therefore an
extreme ray of C(S) too, and any rigid representative on it
inverts Y. One such representative per rigid extreme ray of
C(S) suffices. Sincerity makes all the cones pointed.

The finite list can be used in two smaller problems.

* **On a face.** Put B=B(f). For [Y]=m[B], pad B ⊕ Y by
  summands of B to have class a multiple of [S]. Inverting it
  implies inversion on S by filtration. Thus the sublist of
  maps inverting B works for B.
* **Inside a module category.** Suppose Jₚ=Filt B for a
  rational p in C(S), and Jₚ is a finite module category
  with independent simple classes in the ambient group.
  The list works for S inside Jₚ by restriction. Indeed
  Hom(P,−) there is exact and represented by an internal
  projective. For example, in a finite module category an
  exact finite-dimensional vector space functor is tensor
  by a projective left module by evaluation on a free
  presentation. Thus each e restricts to an internal map
  of projectives. Its index is the restriction of its index
  as a linear functional. For any internal [Y]=m[S] and
  rational internal index b for inverting S ⊕ Y, extend b
  to an ambient index c. Then p+εc inverts S ⊕ Y in the
  sense of attainable ranks for small positive rational ε,
  by [lifting inversion](2026-12-31-181816-the-torsion-pair-obtained-by-taking-traces-of-cokernels.md#4-two-consequences-about-inversion).
  Express this index by the list and restrict back. Since
  p restricts to zero, we have expressed εb by the internal
  list. This proves the claim, without needing rigidity to
  be preserved by restriction.

## 3. The induction and a maximal class

Assume (5), and induct on d=dim C(S) to prove (1) and (2).
In dimension zero the only maps are zero objects and the assertion
is immediate. On each nonzero proper face apply §2 and induction
to B. The zero face again gives the zero category. It remains to
handle the factors for the relative interior. We may thus replace
S by their direct sum without repetitions. This does not change
C(S), by the face property, and the finite list persists by §2.
Now the summands Sᵢ are simple in Jₐ at each interior direction
relative to C(S). Write V={}^⊥S. It suffices by duality to show
that V is functorially finite.

Take a compact rational section P of the pointed cone, one point
per nonzero ray. For rational x in P put

    M(x) = V ∩ Tₓ.

It contains every proper quotient of each Sᵢ, since these
quotients have no maps to S and surjections persist on quotients.
Some such quotient is nonzero since d>0 and S is sincere.
Call an additive function on classes uniformly positive on
a family if it bounds ordinary length from below by a fixed
positive multiple.

**Observation.** Suppose M(x) is maximal among the M(y) for
rational y in P. If a rational index v kills all Sᵢ and is
uniformly positive on M(x), then V is functorially finite.

Indeed M(x) ⊆ Uᵥ by quotient closure, since the Uᵥ-free
quotient has nonpositive value. Every Sᵢ belongs to Jᵥ and
is simple there. Its Uᵥ-free quotient cannot be proper and
nonzero, nor can the whole module belong to Uᵥ by value zero.
Thus

    M(x) ⊆ Uᵥ ⊆ V ∩ Tᵥ = M(x)

by maximality and v≠0. The heart H(Uᵥ) is length. Subtract
a sufficiently small multiple of ordinary length from v to
give it a positive integral size after rescaling. Hence Uᵥ
is functorially finite by bicompactness.

If Uᵥ is smaller than V, a nonzero member of V ∩ Fᵥ exists
by the torsion pair. Its shift has a simple quotient C[1]
in this heart, different from the Sᵢ[1]. These are simple
since Jᵥ[1] is Serre by size v. Hence C belongs to V.
Take a minimal projective presentation e of a minimal left
Uᵥ-approximation target of A. It is nonzero since Uᵥ is
nonzero. It evaluates surjectively on Uᵥ and invertibly on
C and S by [the approximation lemma](2026-12-31-184449-enough-projectives-among-the-maps-inverted-by-a-semibrick.md#2-what-one-approximation-does-to-the-shifted-simples).
Its index gives a strictly larger M, a contradiction.

## 4. A finite cover near the boundary

Suppose V is not functorially finite. For each nonzero proper
face G of C(S) take B as in §3. By induction Filt Fac B is
functorially finite. We recall the two finite tilt facts from
[§3 and §5 of the rank proof](2026-12-31-182128-finding-the-missing-end-by-evaluating-maps-between-projectives.md#3-sizes-on-hearts).

* There is a rational p in G with Tₚ=Filt Fac B, Jₚ=Filt B
  and Uₚ=Tₚ ∩ {}^⊥B functorially finite. The category Jₚ[1]
  is Serre in the finite module category H(Uₚ). This follows
  by giving the Bᵢ size zero and the other simples size one in
  the tilt at Tₚ, then tilting at the Serre subcategory Filt B.
* The internal left perpendicular to S in Jₚ is functorially
  finite. Indeed S is sincere there and the internal cone has
  dimension at most d−dim G. To see the bound, the span of G
  is the kernel of restriction to the internal classes. The
  span of C(S) is cut out by vanishing on the Sᵢ. Thus §2
  and induction apply. For clarity, Sᵢ are simple for one
  internal inversion test. Restrict a map at a relative
  interior index of C(S). Any internal submodule inverting
  that restriction is an ordinary submodule inverting the
  original map, so simplicity is preserved.

Thus some rational w killing all Sᵢ is uniformly positive
on V ∩ Fₚ. Indeed in H(Uₚ) the left perpendicular to S[1]
is functorially finite. Its torsion-free half is Filt Sub S[1]
inside the Serre subcategory Jₚ[1], so a single cogenerator
there still works. Tilt at this perpendicular and give the
Sᵢ[2] size zero and all other simples size one.
This size is uniformly positive on the perpendicular by finite
generation under quotients of sums and the absence of shifted
subobjects. Take its negative in ordinary coordinates, using
that X[1] for X in V ∩ Fₚ belongs to the perpendicular and
ordinary length is bounded by a constant times length in the
finite heart. This is the [two perpendiculars argument](2026-12-31-121313-a-hom-perpendicular-in-the-tilted-heart-controls-the-boundary.md#1-transport-across-one-regular-heart).

Choose a generator A_G of Uₚ under quotients of sums and put

    O_G = P ∩ int R(A_G).

Here A_G belongs to V since S is filtered by the Bᵢ. These
opens cover the relative boundary of P. In fact Uₚ ⊆ Uₓ for
x rational in the relative interior of G. Otherwise some member
of Uₚ has a nonzero Uₓ-free quotient, which is in Jₓ since
Tₚ ⊆ Tₓ. A simple quotient there receives a nonzero map
from some Bᵢ by the filtration in Tₚ, so is a Bᵢ. This
contradicts Uₚ ⊆ {}^⊥B. Use the interior property of R and
rational polyhedrality to obtain the assertion on all of G
in its relative interior.

Each z in O_G has a neighbourhood with **one rational v** killing
the Sᵢ and uniformly positive on M(y) for every rational y there.
Indeed z is uniformly positive on Uₚ, since we may subtract
a small multiple of ordinary length and still attain surjection
on A_G, hence on all its quotients of sums. For X in M(y) split
off its Uₚ-part. Its quotient in Fₚ is still in M(y), so y is
nonnegative there and w has a uniform positive bound there.
Thus a rational approximation to z+εw killing the Sᵢ works for
fixed small ε>0 and y sufficiently near z. The same estimate
works on a quotient-closed family in V whose surjection
requirements hold at z, even when z is real. Values at real
points follow by continuity on each individual closed rank cone.

## 5. Finite lists determine a maximal class

Write E=P ∖ ⋃ O_G. For a finite list Y in V let P_Y be the
part of P permitting surjection on Y. We claim

    P_Y nonempty   implies   P_Y meets E.                         (6)

Otherwise cover P_Y by finitely many neighbourhoods of §4
with indices v₁,…,vₗ. Keep only ones meeting P_Y. Each meets
it in a rational point by rational polyhedrality. As at the
start of the observation in §3, for any rational y in P_Y
in the j-th neighbourhood,

    M(y) ⊆ U_{vⱼ} ⊆ M(vⱼ),

normalizing vⱼ to P. In particular all vⱼ belong after
normalization to P_Y. Choose an inclusion-maximal M(vᵢ)
among this finite list. It is maximal among all M(x), since
any larger one contains Y and is in turn contained in one from
the list. Using the neighbourhood covering vᵢ gives a rational
index uniformly positive on it, contradicting §3. This proves (6).

In particular E is nonempty, and it is a finite union of rational
polytopes in the relative interior of P. Choose a vertex x of
its convex hull. Use for Y just the A_G with x in R(A_G).
Then

    P_Y ∩ E = {x}.

Indeed if z belongs to this intersection then x+ε(x−z) is
still in E for small positive ε. Outside a closed rank cone
at x we stay outside. For the other cones we are extrapolating
from a point of the cone through a boundary point, so cannot
enter the interior. Extremality forces z=x.

Consequently **every** rational y in P_Y satisfies M(y) ⊆ M(x).
For each X in M(y) apply (6) with X added to the list Y.
Thus M(x) is maximal, since a larger one would already contain
Y. Moreover x is the only point of P permitting surjection on
all of M(x). Any other point would be outside E, giving the
uniform bound excluded by §3.

## 6. A category of rank one

The classes in Jₓ have [S] in the interior of their cone inside
the hyperplane x=0. To see this, let c be nonnegative on Jₓ
with c(S)=0. It kills all Sᵢ, so x+εc stays in C(S) for small ε.
It also stays nonnegative on Tₓ. Indeed each class there is a sum
of classes in Jₓ and members of a fixed finite list in Uₓ by
[filtering the torsion part of an injective cogenerator](2026-12-31-180027-when-one-map-between-projectives-suffices-for-infinitely-many-modules.md#2-the-heart-of-a-pair-of-projectives).
This gives the surjection condition on Tₓ by the [rank formula](2026-12-31-181816-the-torsion-pair-obtained-by-taking-traces-of-cokernels.md#3-varying-the-two-projectives).
Indeed the optimal normalized cokernel dimension on each X
is the negative of the index on a quotient of X, which here
still belongs to Tₓ. For a real index this formula with some
quotient still holds by continuity and finiteness of the possible
composition vectors for the one X.

Uniqueness in §5 makes c proportional to x. This proves the
interiority by separation. In particular take H in Jₓ containing
S and finitely many modules with classes spanning x=0, with
[H]=b[S]. Subtract a small rational multiple of the prescribed
classes from [S] and clear denominators in a rational expression
for the remainder. Include enough copies to have b>1.

Now D(H) belongs to L(S) and has rank one. By (5) it contains
a nonzero rigid object, so H(Uₓ) is length by [the rank one
theorem](2026-12-31-191457-rigidity-and-simultaneous-inversion-when-the-indices-span-a-line.md#2-when-one-map-suffices).
The simple classes of Jₓ are then independent. Interiority
forces every simple type there to occur in S, so they are
just the Sᵢ. Hence M(x)=Uₓ by the torsion decomposition.
The index x is uniformly positive there by the finite generator
in §2 of the rank one theorem. This contradicts §3 and
completes the induction.

## Canonical implications

For a sincere W with non-functorially finite left perpendicular,
take [the sincere semibrick S inside W](2026-12-31-182128-finding-the-missing-end-by-evaluating-maps-between-projectives.md#2-choosing-the-first-modules-to-invert)
whose inversion cone permits injection on W. Its left
perpendicular is not functorially finite by §3 there. Thus
D(S) itself lacks enough projectives, and the theorem gives
a rank one D(H) in L(S) without nonzero rigid objects.
The [rank one theorem](2026-12-31-191457-rigidity-and-simultaneous-inversion-when-the-indices-span-a-line.md#3-obtaining-a-single-tensor-functor)
applies since [H] is a multiple of [S]. It gives the arbitrarily
long lists in the [extriangulated application](2026-12-31-182128-finding-the-missing-end-by-evaluating-maps-between-projectives.md#returning-to-extriangulated-categories).

This proof uses neither pencils nor a maximal collection of
infinitely many requests. It still uses convexity of the indices
of projective maps, the rank torsion pairs and tilted hearts.
In the last step the simultaneous splitting theorem uses two
scalar parameters. There is no hereditary hypothesis.
