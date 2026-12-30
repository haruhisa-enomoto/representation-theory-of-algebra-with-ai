# The one-sided algebra acts on the active positives and all stable factors

Date: 2026-12-29T18:48:21+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Take the [positive-side extremal rays](2026-12-29-164622-attainment-at-real-weights-and-extreme-rays-with-one-sided-lists.md)
for the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊂F and a sufficiently late one of their primitive generators a.
Use the notation of [the three exterior bricks](2026-12-29-171105-three-bricks-and-a-single-epimorphism-source-at-an-extreme-ray.md), so

    G=coker σ,   R=τG,    L=Fac G,    V=ker Ext¹_B(G,−),   W=V∩G^⊥.

Write D for k-duality. Let A be the preimage of the right
D(V^⊥)-radical of F/B. Thus A is the [one-sided algebra](2026-12-13-015418-images-of-tilting-modules-in-projectives-and-an-embedding-into-a-kronecker-category.md)
at the strict chamber with torsion class V. This same construction
uses the single presentation σ since D(V^⊥)=Fac DR. Put

    Y=A⊗_B G=im(G→F⊗_B G),              Z=ker(G→Y).

Then all active positive labels P and all W-simples admit A. The
semistable category W_A for the induced presentation is a full
subcategory of W closed under subquotients in W, and contains all
its simples. In particular it has rank n−1. If A has rank n+d,
then Y has d+1 distinct indecomposable summands. Neither equality
W_A=W nor equality d=0 is assumed here.

## The action

Recall the arguments for the one-sided algebra. We have V^⊥⊂f,
so A is finite by the right weight bound on quotients of DR.
The source sign on A/B gives

    (A/B)⊗_B V=0,       Hom_(Bᵒᵖ)(DR,F/A)=0.

The unit on G is epic by the first vanishing. The second
identifies with Tor₁^B(F/A,G)=0 by the projective resolution σ,
proving the description of Y. The same argument gives
Tor₁^B(A,G)=0 and that A⊗_B σ is a projective resolution. By
adjunction it is presilting since Y is a quotient of G. The
semistability test is the invertibility of Hom(σ,−), so W_A
is the inverse image of W. Restriction is full on all maps from
A-modules restricting to V, by the tensor vanishing above. The
same vanishing implies that every B-submodule in V is A-stable,
proving the subquotient assertion.

Let P be an active positive label. Take a long positive label T
with A-action and an epimorphism p:T→P over B. Such a T exists
since A lies in a finite genuine stage. Put K=ker p. We have
K∈V. Indeed each quotient K/K' has a-value a[T/K']−a[P]≥0.
Thus K is A-stable and P admits A. Since the W-simples occur as
W-composition factors of the active positives, this proves
every assertion on W_A. The count of summands follows from the
semistable rank theorem for the induced presilting.

In particular a nonzero proper extension from B to A need not be
chosen in order to lift these n−1 independent classes. No claim
that A itself is a genuine stage follows just from this lift.

## Evaluation of every partial inverse

Write σ:B₁→B₀. Induction to F makes σ split monic. Indeed
Tor₁^B(F,G)=0 by the same test as for A, and the projective dual
is epic since DR⊗_B F=0. For b∈B₀ mapping to Z, let v_b be the
unique solution in F⊗_B B₁ of

    (F⊗σ)v_b=1⊗b.

Then A is spanned over B by the coefficients

    (F⊗l)v_b,                  l∈Hom_B(B₁,B).

To see this, v_b has entries in A since A⊗G=Y and the differential
over A is injective. Conversely the maps

    DR=Ext¹_B(G,B) → F/B,             [l] ↦ (F⊗l)v_b mod B

exhaust Hom_(Bᵒᵖ)(DR,F/B)=Tor₁^B(F/B,G). Indeed this Tor space
maps isomorphically to Z by the connecting map, and v_b mod B
is the corresponding cycle. Their images span A/B by definition.
For any A-module C restricting to W the formula for their action
is therefore forced by the inverse of Hom(σ,C). More explicitly,
for x∈C let x l denote the map B₁→C formed using B→C, 1↦x.
Lift it uniquely through σ to u:B₀→C. Extending u by adjunction
gives

    ((F⊗l)v_b) x = u(b).

This explains the common formulas for all active modules without
identifying the one-sided algebra in F with an algebra inside
the finite universal localization at σ.

## How any extra rank must be seen in W

Use θ for the strict separator and p for its absolute value on
an object of either sign. Write the cut over A as t_A,f_A, and
h_A=f_A[1]∗t_A. There are d simple objects X_i[1] in h_A. For
each one the following hold.

* X_i lies in V^⊥ on restriction and has a[X_i]<0.
* Its additive multiplicity w_i in h_A, viewed as an integral
  weight over A, is strictly negative on some W-simple in f and
  strictly positive on some W-simple in t. It is nonnegative on
  all active positives and strictly positive on at least one.
* For each active positive or W-simple U,

      ∑_i |w_i[U]| p(X_i) < p(U).

In particular putting p_min=min{p(X_i)} when d>0, there must be
active positives P and W-simples R₊,R₋ of opposite signs with
all three costs strictly above p_min.

Indeed apply the [one-sided rank calculation](2026-12-13-070112-extra-rank-and-projective-objects-at-a-one-sided-enlargement.md)
at the full upper chamber of V. For clarity, V contains t and
all sufficiently long labels, and is contained in 𝒦. It has a
classical tilting generator since it contains DB. Moreover the
tilt has the regular tests needed for the one-sided calculation:
V has zero maps to B for sufficiently late a, by the strict
negative test on all submodules of B. The chamber at V has the
ray a on its closure and one may place a point of its interior
arbitrarily close to a in direction. The right one-sided algebra
at this point is exactly A. Thus X_i∈V^⊥ and there are nonzero
A-modules Q_i in f_A restricting to V such that Q_i[1] is
injective in h_A and

    −w_i[U] = hom_A(U,Q_i)                 for U∈f_A.

Every nonzero B-module in V receives a nonzero map from some
W-simple. For one in L, take a simple subobject in the heart
L^⊥[1]∗L. This can only be the exterior ordinary simple U₀ of
that heart because Hom(W[1],L)=0. There is a surjection C→U₀
with C∈W by the three-brick result, so one gets a nonzero map
from C. For a general object of V use its nonzero L-radical or
its membership in W when this radical vanishes. In all cases
restrict to the first step of a W-composition series on which
the map is nonzero. This gives the required W-simple.

Apply this to Q_i. The W-simple that maps nontrivially to it
is in f and admits A. The map is A-linear by the source test,
so w_i is strictly negative there. Since the stable factors of
every active positive have A-actions, all their W-composition
relations persist over A. Each W-simple in f occurs in at least
one such relation and the active positives have nonnegative
w_i-values. Hence w_i is strictly positive on a W-simple in t.
The active positives span the same (n−1)-space as all W-simple
classes even over A, proving strict positivity on some active.

Finally use the filtration in the one-sided rank proof by the
signed tail and the X_i[1]. Each of these objects U, with its
appropriate sign shift, has a nonzero tail constituent. Indeed
otherwise for U positive all its cohomology would be in degree
minus one, and for U negative it would restrict into V^⊥
by extension closure. This proves the strict inequality.

## The rank loss on passing to the smallest enlargement

Apply the [smallest enlargement of rank n](2026-12-29-184821-the-least-enlargement-of-rank-n-on-one-side.md) to
A. Write C for the algebra obtained and let

    r = rank of (w_i[U]) with U ranging over the W-simples.

Then C⊗_B σ is a two-term presilting whose additive closure
contains at least 1+r indecomposable types. Its semistable category
has rank at most n−1−r and embeds fully by restriction in W. In
particular if d>0 the original ray splits over C. The conclusions
hold despite not asserting that C/B has the left sign.

Indeed A⊗_B σ is a resolution whose Nakayama kernel restricts
into f. To see this last claim, its weak positive class is the
inverse image of V by adjunction, contains t_A, and has as right
perpendicular the inverse image of V^⊥ by stability of V-submodules.
Thus extension to C is presilting by the [two-term tensor test](2026-12-29-164622-the-largest-common-stage-and-the-sign-of-projected-coordinates.md)
since C/A∈t_A. Even without a resolution over C its semistable
category is the inverse image of W by evaluation. This restriction
is full, using first the ring epimorphism A→C and then fullness
of restriction from A on V.

The span of all summand classes of A⊗_B σ is the annihilator of
W_A and has dimension d+1. The kernel on projective classes from
A to C is the span of the d weights w_i as in the one-sided
count, since the w_i vanish on C and the full-rank map factors
induction B→C. Its intersection with the summand span has
dimension d−r by definition. The induced classes therefore span
dimension 1+r, proving the estimates.

In particular the rank of the semistable category can drop by
passing to C only through the disappearance of B-semistables.
The affected classes include one stable of each sign whenever
d>0. This does not show that r=d.
