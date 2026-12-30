# Uniqueness at the least weight of a lost label

Date: 2026-12-16T04:33:41+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model and its simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊂F over algebraically closed k with the strictly separated cut
(t,f), and the largest stages S(X) of the
[one-label calculation](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md).
Take a stage A. Say that a label is lost at A if it does not admit
an A-action over B. Only finitely many
composition vectors occur in this set by the action on the tail. Use p(X)=|θ[X]| on
modules belonging to t or f. Use |X| for ordinary dimension.

## A unique pair

Let N be a negative label lost at A. Among exact sequences of the
form

    0 → N → X → P → 0,                      X negative, P positive,  (1)

with X and P labels admitting A there is at most one up to
isomorphism. In fact for any (1), without the action hypotheses,

    S(N) ⊆ S(X),             S(N) ⊆ S(P).                          (2)

For a negative label N of minimum p among **all** labels lost at
A there is exactly one (1) among all pairs of labels. It satisfies

    hom_B(N,X)=ext¹_B(P,N)=1,                                   (3)
    hom_B(X,P)=1 and Hom_A(X,P)=0     if N belongs to K.

Here K is the fixed torsion class of the minimum model. The latter
condition holds at all sufficiently late minima on an exhaustion.

Every nonsplit extension of P by N is isomorphic to (1).
Specifically, the following two minima and their equality cases
hold.

* Among Y∈f properly containing N with Y/N∈t, the least ordinary
  dimension is |X|, with equality only for (1).
* Among T∈t with p(T)≤p(N) and Ext¹_B(T,N)≠0, the least
  ordinary dimension is |P|, with equality only at P up to
  isomorphism.

Consequently among negative labels different from N receiving
a nonzero map from N, X is the unique shortest. Moreover its
composition vector is coordinatewise at most that of any such
label. Use all opposite statements at a positive label of minimum lost p,
interchanging embeddings and surjections. On an increasing
exhaustion of F there are infinitely many distinct labels
satisfying one or the other result, since both signs occur at
unbounded sizes, every label is eventually lost and their
absolute weights tend to zero.

## Proof

For (2) a stage admitting N admits X by the negative version of
the quotient test for largest stages. The inclusion is linear over
it by the target in f, so the quotient P admits the stage as well.
If X,P admit A and N is lost, the map X→P in (1) cannot be
A-linear. Apply the [lifting lemma for cones](2026-12-15-233518-lifting-through-the-torsion-radical-and-finiteness-of-the-double-centralizer.md#lifting-a-morphism-between-cones)
to any two such projections, taking A as its stage and working
over B. For a single map between labels both hypotheses of that
lemma follow from failure of A-linearity. Its proof of fullness
and uniqueness has no length threshold. The cones in the tilted
heart are both N[1]. Lift an isomorphism and its inverse to
commutative squares. By uniqueness the squares are inverse, as
required.

There is at least one (1) allowing all labels. Indeed N embeds
into a longer negative label and its cokernel belongs to t.
Consider any sequence

    0 → N → Y → T → 0,             Y∈f,   0≠T∈t.                 (4)

If T has a nonzero proper t-submodule, pull back along it. If Y has
a nonzero proper quotient in f, project Y onto it. The latter
quotient still contains N, since a zero map on N would give a
map from T to f, and a nonzero map from N into f is monic. The
inclusion of N in the quotient cannot be onto, as that would
split (4) and put T in f. The new cokernel is a quotient of T,
so lies in t. Each operation strictly decreases |Y| and |T|,
and both terms are replaced by subquotients. At termination
we have (1). Notice that this argument only gives subquotients
in general.

Both p(X) and p(P) in (1) are strictly smaller than p(N), since
p(X)+p(P)=p(N). For a minimum as in the statement both admit A,
so uniqueness applies to every terminal pair. This proves the
first minimum and the composition-vector comparison. Any nonzero
map N→X is an embedding with t-cokernel, hence gives (1) up to
isomorphism by the minimum. Since N and X are bricks its Hom
space has dimension one. If N belongs to K then the further
conclusions are the
one-dimensionality assertion of the lifting lemma, since the
nonzero kernel belongs to K. In the opposite case of the theorem,
with positive lost label, the analogous application concerns
cokernels in K. For small enough p all labels belong to K by the
[exterior bound](2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md#finite-and-exterior-labels).

For the second minimum, take a nonsplit extension with T as
indicated and middle Y. It cannot belong to t since θ[Y]≤0.
Hence Y→fY gives a sequence (4) on projecting, by the same
argument as for the proper quotients above. Its right term is a
quotient of T. Thus |T|≥|P|, with equality only if the original
sequence is already (1). Taking T=P shows every nonzero
extension class gives (1). All three terms are bricks, so
these classes are proportional. This proves the Ext assertion.

## A formula using only surviving labels

Let r be the minimum lost p at A, or infinity if no label is
lost. Then

    r = min { p(X)+p(P) : X negative, P positive, both labels
              admitting A, Hom_B(X,P) ≠ Hom_A(X,P) }.             (5)

The minimum of an empty set is infinity. Take any non-A-linear
map a as in (5). It is epic or monic since the image is either
all of P or belongs to f, and the latter forces a monomorphism.
In the epic case its kernel H∈f has p(H)=p(X)+p(P). No nonzero
A-submodule of X can be contained in H by the second lifting
condition in the proof of the cone lemma. In a filtration of H
by negative labels the first factor therefore cannot lift to A,
since its embedding in X would be A-linear by the target in f.
Thus r≤p(H) and equality requires H itself to be a label.
Dually in the monic case use the last factor of the cokernel.
This proves one bound in (5). The opposite bound follows from
(1) at a minimum or the dual sequence.

In particular the non-A-linear arrow maps attaining (5), up
to isomorphism of source and target, correspond bijectively to
the lost labels of minimum p. Use kernels for epimorphisms and
cokernels for monomorphisms. The uniqueness is the commutative
square argument, without a length hypothesis.

## Cost of an elementary step

Use an [elementary step](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md)
S↪W↠S' with its single surjective W-derivation

    δ:W → Homₖ(U,T),       ker δ=S,

where U is the negative input and T the positive one. Now take
only S-labels and loss on passing from S to S'. Tests and proofs
above apply over S, in particular the cone lemma by the same
extension comparison for the chain S⊂S'⊂F. For this use of (5)
one only needs existence of (1) and the two lifting conditions.
The labels admitting W are precisely those admitting S', and
maps between them are W-linear exactly when S'-linear.

The least weight lost at this step satisfies

    r ≥ p(U)+p(T),       with equality iff δ is inner.           (6)

At equality every label lost at that weight is the kernel or
cokernel of an implementer a:U→T for δ. At sufficiently late
steps along an elementary exhaustion there is then just one
such label up to isomorphism and the opposite extension space
Ext¹_S(T,U) vanishes by the
[trace test](2026-12-13-061221-opposite-yoneda-products-and-lifting-self-extensions-at-an-elementary-step.md).

Indeed for any non-W-linear S-map X→P in (5), its commutator
derivation factors through δ by a nonzero W-bimodule map
Homₖ(U,T)→Homₖ(X,P). This gives nonzero W-maps X→U and T→P,
by the tensor formula. They are monic and epic respectively.
Thus p(X)≥p(U) and p(P)≥p(T), with equality only at isomorphisms,
by relative simplicity. At equality in (6) there is therefore
a non-W-linear S-map a:U→T. Its commutator is a nonzero scalar
multiple of δ since the external tensor is a brick over the
enveloping algebra. Conversely an implementer for δ is S-linear
but not W-linear, so equality follows from (5). All implementers
give the same lost label up to isomorphism when Hom_W(U,T)=0.
Along the tail of an elementary exhaustion U and T are long
B-labels, and a is a B-map which fails S'-linearity. The uniform
length assertion in the cone lemma gives the vanishing, since
Hom_W(U,T)=Hom_{S'}(U,T).

This controls the first weight lost at a stage, without ruling
out further losses or a step with strict inequality in (6).
