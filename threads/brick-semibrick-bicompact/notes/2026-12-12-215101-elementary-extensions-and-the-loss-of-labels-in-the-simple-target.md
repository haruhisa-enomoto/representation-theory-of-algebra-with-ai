# Elementary extensions and the loss of labels in the simple target

Date: 2026-12-12T21:51:01+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [simple locally finite target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B→F over an algebraically closed field k, with left modules and
k-duality D. Continue to write θ for a nonzero strict separator of
(t,f) at the cut. A stage S is as there, with S/B in t on the left
and its right dual in f. On mod S use the induced torsion pair.
Its relative simples restrict to B-relative simples, called labels,
positive in t and negative in f. Length |−| means dimension over k.

## Statement

The [elementary extension theorem](2026-12-12-191553-building-the-interval-limit-by-extensions-and-radical-quotients.md),
the [arrow refinement](2026-12-12-193619-a-refinement-by-single-arrows-and-a-one-sided-stopping-test.md)
and [simultaneous stopping](2026-12-12-194043-simultaneous-stopping-on-the-two-sides-of-the-interval-limit.md)
hold for an exhaustion of F, with no assumption about escape in
the original interval algebras.

At each stage S, choose any positive and negative labels T,U over S
for which Hom_S(τ_S T,U)≠0, minimizing |T|+|U|. These exist. Every
nonzero element of this Hom is epic, with corresponding map
T→τ_S⁻ U monic. It determines a step

    S ↪ W ↠ S',           W/S ≅ T⊗ₖD U = Homₖ(U,T),

in which S' is a strictly larger stage. The kernel I of W→S'
is in rad W. The labels admitting a W-action are exactly those
admitting an S'-action.

Whenever an S-label P of positive sign no longer lifts at S', there
is a proper surjection T→P. A negative label N lost at this step
embeds properly into U. Along any exhaustion by these minimal steps,
write d_S(X) for the sum
of the k-dimensions of the distinct S-simple factors of X,
counting each isotype once. Then

    Σ ( d_S(U) θ[T] − d_S(T) θ[U] )
       ≤ −θ[{}_B B] + θ[D(B_B)].                                   (1)

The lengths of both T and U tend to infinity.

## Obtaining a tensor at any stage

At a fixed stage S write t_S,f_S for the induced pair. For finite
M∈t_S and V∈f_S we have

    Hom_{Sᵉ}(M⊗ₖD V,F/S)
       ≅ Hom_{Sᵒᵖ}(D V,Ext¹_S(M,S))
       ≅ Hom_S(τ_S M,V)
       ≅ Hom_S(M,τ_S⁻ V).                                         (2)

This is the [stopping test](2026-12-12-193619-a-refinement-by-single-arrows-and-a-one-sided-stopping-test.md#choosing-a-stage-at-which-the-test-stops).
Here Hom_S(M,F)=0, and Ext¹_S(M,F) is a right F-module, hence
receives no nonzero right S-map from D V by the perpendicular
condition. This proves the first isomorphism. The dual of Ext¹_S(M,S)
is the quotient of τ_S M by an image from an injective, by the
projective resolution and Nakayama duality. All injectives are in
t_S by the regular module test, and all projectives are in f_S.
This gives the second isomorphism. The opposite calculation starting
from the same bimodule Hom gives the last one.

To see that (2) is nonzero for some inputs, take a sufficiently
narrow classical interval over S as in the
[proper enlargement](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md#every-stage-extends-properly).
Let C be its natural operator algebra, and let M be the classical
tilting generator of the lower chamber. Then C/S∈Fac M and its
image in F/S is nonzero. Take a left map M→C/S with nonzero
composite to F/S. The connecting class in Ext¹_S(M,S) is nonzero
by Hom_S(M,F)=0. With N=τ_S M this Ext is D N, and the class
vanishes on t_S N. Indeed t_S N belongs to the interval and
every map S→t_S N therefore extends to C. Push out and use the
pairing with t_S N→N as in the
[tensor generator proof](2026-12-12-191553-building-the-interval-limit-by-extensions-and-radical-quotients.md#tensor-generators).
Thus V=N/t_S N∈f_S is nonzero, and the quotient gives the desired
map in (2). This repeats the argument over the current stage.
We need no assertion that F/B itself is a sum of tensor images.

Choose the two inputs of (2) with nonzero Hom and smallest total
length. Restrict or descend a nonzero tensor map along a proper
nonzero t_S-submodule of M, or dually a proper nonzero f_S-quotient
of V. Either operation contradicts minimality. Thus M=T and V=U are
labels. In particular minimizing over labels gives the same minimum.
Every nonzero h:τ_S T→U is surjective since its image belongs to f_S,
and every nonzero T→τ_S⁻ U is injective by the dual argument.

## The step and the kernel

For the chosen h let α be the associated tensor map in (2). Take
S' to be the preimage in F of its image. Then S'/B is admissible
on both sides by extensions, so S' is a stage by the tensor square
test. It strictly contains S. Apply the
[pullback construction](2026-12-12-191553-building-the-interval-limit-by-extensions-and-radical-quotients.md#the-bimodule-extension-is-an-algebra)
to get W. To specify all the inputs, S→F is epic by cancellation,
K₀(proj S)→K₀(proj F) is an isomorphism, and all F-modules satisfy
the perpendicular tests. Thus τ_S T≄U by the projective
presentation argument there. The two units for T and D U are
isomorphisms, W is an algebra and its quotient map to T⊗D U
is a universal derivation over S. The kernel of W→S' is radical
by the same rank argument. Indeed the tensor proof transfers a
full chamber close to θ from S to W, bounding the rank by that of
S. The quotient S' already has that rank.

Any W-module restricting to a label has its action factoring
through S'. Use the sufficiently long labels with their faithful
S'-actions. Every fixed negative label embeds in all sufficiently
long such labels, and each positive one is their quotient. The
embedding is W-linear by the target test with negative long labels,
and the surjection by the source test with positive long labels,
since W/B is admissible. This proves the assertion, in particular
for T and U themselves.

For clarity, I identifies with ker α⊂T⊗D U as an S-bimodule.
The right S-map D U→Ext¹_S(T,S) from (2) is monic since its
dual after the canonical surjection from τ_S T is h. So I contains
no complete slice T⊗λ for λ≠0. Dually it contains no complete
slice v⊗D U for v≠0. Let Q=S'/S. For a primitive idempotent e
of S such that e U≠0, the module Q e is therefore a nonzero
quotient of a sum of copies of T. Filter by the images of
the summands, dropping zero increments. Every factor is a
nonzero quotient of T and has weight at least θ[T] by relative
simplicity. Summing over a complete orthogonal set of primitive
idempotents gives

    θ[{}_B Q] ≥ d_S(U) θ[T],       −θ[D(Q_B)] ≥ −d_S(T) θ[U],

with the second by duality. Now telescope on the two regular
modules, using S∈f and D(S_S)∈t at all stages. This gives (1).
One cannot use the absence of complete slices alone to put the
whole kernel in f on the left, since a submodule of a power of T
can project onto T without containing a complete slice.

## Loss of labels and exhaustion

For a positive S-label P, (W/S)⊗_S P=0. Thus the unit of
induction is surjective. Its kernel is the image of

    Tor₁^S(W/S,P) = T⊗ₖ Tor₁^S(D U,P) → P.

A lift exists if and only if the unit is injective, since a lift
splits it and an isomorphism transports the induced action. Thus
if P is lost, some map T→P is nonzero and necessarily surjective.
It is proper since T itself lifts. Take the opposite argument for
a lost negative label.

More precisely, if η:T→τ_S⁻ U is the map corresponding to α in
the opposite calculation of (2), a positive P is lost exactly when

    T → τ_S⁻ U → P

is nonzero for some choice of second arrow. Dually N is lost
exactly when some map N→τ_S T has nonzero composite with h. For
the second test, the unit on D N fails injectivity if and only
if some pushout of 0→S→W→T⊗D U→0 along an S-map S→N is nonsplit
on one copy of T. Dualize this pushout in Ext¹ and evaluate on
a:N→τ_S T. As in the pullback calculation, the pairing for the
copy indexed by λ∈D U and the map with value v∈N at 1 is
λ(h a(v)). This proves the second test and its opposite proves
the first.

Each fixed B-label eventually ceases to lift because the minimum
simple dimension tends to infinity. Thus the loss tests apply to
every label at some finite step.

Every strictly increasing infinite sequence of stages exhausts F
by the [uniqueness proof](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md#the-simple-epimorphic-target).
In particular every elementary step can be followed by more steps
and any infinite iteration is exhaustive. Since T and U are
S-modules their lengths are bounded below by the least S-simple
dimension, which tends to infinity. The arrow refinement applies
to each individual step since it uses the surjective derivation
and radical quotient with rank unchanged. The cocenter map is
surjective, again by Hom_S(T,U)=0. Thus the arrow and basis
conclusions of Claim 92 apply.

The two stopping tests apply as well. One may always choose a step
with T or U simple if the corresponding test fails, minimizing
the other input in (2) with the simple fixed. The pullback and
rank proofs still apply without the joint minimum, and both
slice tests still hold since the fixed input is simple.
The [simultaneous argument](2026-12-12-194043-simultaneous-stopping-on-the-two-sides-of-the-interval-limit.md)
uses only the signs of the regular modules, positivity of the
cost of a simple input and unimodular incidence. In particular
every infinite elementary sequence has infinitely many steps
with **both** inputs nonsimple over S, and one can choose an
exhaustion along which both tests hold at cofinally many stages.

## Canonical implications

Claim 92 can use the target F in all ranks without assuming escape.
When using the original R the escape hypothesis remains in force.
