# The field of an infinite semibrick and the center of its pure filtrations

Date: 2026-12-22T02:11:41+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over **any** field k. Choose a maximal proper
wide interval I=[u,s] of corank at least two and a torsion class
t∈I. Use (𝒯,ℱ)=(Gen t,t^⊥) in all left modules, and H_t for
the large HRS heart with cohomology in degrees −1,0. Let Σ
be the infinite almost torsion modules at t with finite Hom
annihilator s, one per isoclass. By
[the interval classification](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md)
these are precisely the shifts back from one topological class
of simple envelopes. They form a semibrick of size κ=|k|^{ℵ₀}.

## The result

Let P be the full category of transfinite filtrations by Σ with
pure steps, with unions at limits. Then

* The center of P, i.e. the natural endomorphism ring of the
  identity, is a **finite field extension L of k**. Evaluation
  embeds L in the center of End_A(J) for every J∈Σ.
* L is isomorphic to End_A(K) for any K∈Σ of minimum
  endomorphism dimension. Such a minimum is finite and
  [L:k] divides the least common multiple of the endomorphism
  dimensions of the ordinary simples. Its k-isomorphism type
  is independent of t∈I.
* For the full set of infinite almost torsion modules at any
  one t, the pure filtration category is the finite product
  of the categories P for the different intervals through t
  in the statement. Its center is the corresponding product
  of fields.

We also give a finite test realizing the scalar action. In the
proof, no separability of the finite extension is required.
The distinction between the center and the whole endomorphism
ring of an arbitrary simple matters here.

## Finite tests with a division ring

We recall the input. By the
[annihilator theorem](2026-12-22-015310-the-finite-annihilator-of-every-infinite-almost-torsion-brick.md)
a minimum as above exists. Fix a minimizing K, put D=End_A(K)
and e=dimₖ D. For each finite B with a nonzero map to K,
Hom_A(B,K) is infinite-dimensional over D. All members of Σ
have the same finite submodules up to isomorphism.

For B⊆K nonzero, finite and D-stable, and a finite list of
finite Q∈t, we can take a finite D-stable X⊆K containing B
and any prescribed finite part, with the following properties.

1. For z∈B^m with left D-linearly independent coordinates,
   X^m/Az belongs to t.
2. For every extension of any listed Q by B^m, after pushout
   to X^m there is a torsion submodule surjecting onto Q.

These hold for all m simultaneously. This is the
[finite enlargement argument](2026-12-22-012045-varying-an-infinite-simple-with-its-finite-submodules-fixed.md)
with D in the independence condition. Here are details of the
changes. In the heart (Az)[1]→K^m[1] is epic since no nonzero
row over D kills the vector. For an independent tuple of
images in Ext¹(Q,K), the corresponding map Q→K^m[1] is likewise
epic. Thus K^m/Az in the first case and the extension middle
term by K^m in the second belong to 𝒯. Enclose the original
finite data in a finite t-submodule of the respective module
and include the projections of the resulting finite part of
K^m in a finite X′ with X′/B∈t. More explicitly take the
preimage in K^m in the first case, and the intersection with
K^m in the second. These contain B^m. So enlarging to (X′)^m
adds a torsion quotient to the finite t-submodule.

These tests hold on open neighborhoods in the finite k-spaces
of vectors and tuples of extension classes, restricted to the
independence loci. As in the enlargement argument, test Hom
into one finite cogenerator for a compact torsion subclass and
use linear cocycle representatives for the extensions. The
subspaces with their induced Zariski topology are Noetherian,
so use finite subcovers. Only bounded m occurs for independent
tuples. Also kill a basis of the kernel of Ext¹(Q,B)→Ext¹(Q,K)
at a finite stage. Use a common enlargement with torsion
quotients over each of these finitely many choices. Finally
one can make it D-stable by taking the sum of its translates
by D. This adds a torsion quotient since B is D-stable and
the quotient over B was in t. All earlier tests persist.
For general tuples of classes use row reduction over D to
independent images followed by zero images. It is valid on
both B and X, so the split coordinates give assertion 2.

In particular X/N∈t whenever 0≠N⊆B, by test 1 with m=1.
All nonzero maps X→K are injective on B. The list of Q's can
exhaust the positive labels at t over countably many steps.
Recall that these are the nonzero modules in t with every
proper submodule in t^⊥. They are bricks and each nonzero
object of 𝒯 contains one.

## Why the minimum is a field

Consider any sequence of nonzero finite D-stable B_i⊆K, with
X_i chosen as above for B_i and the first i labels. Take
arbitrary nonzero A-maps a_i:X_i→K. Include their images
in B_{i+1} along with the next term of an exhaustion of K.
We may also keep all B_i nested as ordinary submodules of K.
Use a_i on B_i as the transition into B_{i+1}, and denote
the union using these maps by J.

Then J belongs to Σ. Indeed it has exactly the finite submodule
types of K. Any quotient killing a nonzero z of J is torsion,
by applying test 1 to z at each late stage and using the map
on X_i. If J⊆Y∈ℱ and Y/J contains a positive label Q, the
preimage gives an extension represented over B_i for sufficiently
large i. Test 2 and the map on X_i produce a torsion submodule
of Y surjecting onto Q, impossible. This proves almost torsion.

Write x_i for the representative at stage i of a fixed nonzero
x∈J. If g∈End_A(J), for every sufficiently late i we have

    (gx)_i = c_i x_i     with c_i∈D.                            (1)

Indeed if the two vectors at that stage were D-independent,
the map J²→J given by (−g,1) would kill the pair, so its
composite from X_i² via a_i would factor through a member
of t by test 1. This would force that composite to vanish,
impossible on the second copy of B_i. Evaluating any finite
independent list of endomorphisms at x preserves independence
since J is a brick. By (1) its length is at most e. By
minimality the dimension is exactly e. For a basis of this
size the coefficients c_i form a k-basis of D at **every**
sufficiently late stage.

For such i the transition takes c_i x_i to c_{i+1} x_{i+1}.
The two maps a_i c_i and c_{i+1} a_i on X_i agree at x_i.
Since X_i/Ax_i∈t they agree everywhere. It follows that

    a_i D ⊆ D a_i                                               (2)

for every sufficiently late i of every such sequence.

Consequently, for any prescribed B, finite data and tests, we
can choose X as in the preceding section with

    a D ⊆ D a   for **all** a∈Hom_A(X,K).                       (3)

Otherwise start the construction at that B and include the
data and prescribed tests at every step. Each X_i also works
as an enlargement of the original B, since B⊆B_i. Test 2
for B follows by first pushing to B_i. We could therefore
violate (2) at every step.

On such an X, for any d∈D, precomposition by d is a left
D-linear operator on Hom_A(X,K) preserving every left D-line.
This space has dimension at least two over D. Such an operator
is multiplication by a **central** scalar. Indeed compare
independent vectors and their sum to get a common left
multiplier, then use D-linearity. Evaluation on the inclusion
X⊆K shows the multiplier is d itself, using faithfulness on
a nonzero vector. Thus D is a field L, and

    every A-map X→K commutes with L.                            (4)

This proves the finite test, with X as large as desired.

## Detecting maps into a pure filtration

We recall from [the filtration theorem](2026-12-22-010304-transfinite-filtrations-by-possibly-infinite-bricks.md)
that P is a hereditary Grothendieck category with Ext¹ equal
to ordinary module pure Ext¹. Its shift is closed under all
subobjects and quotients in H_t. Its exact sequences give
pure exact sequences in Mod A. Every object is a union of
countably dimensional subobjects in P.

Here is a detection fact. If Y is finitely presented in H_t,
M∈P and b:Y→M[1] is nonzero, write b at a finite stage
V[1] with V⊆M a finite ordinary submodule. For every sufficiently
large finite stage U⊇V there is an A-map U→K such that the
composite Y→U[1]→K[1] is nonzero. The system of finite stages
is ordered by inclusion. We use that the colimit of the shifts
is the shifted colimit, as in the filtration theorem.

Indeed the image is N[1] with N∈P and N⊆M pure. It is finitely
generated in the heart and has a simple quotient J[1], J∈Σ.
The map to N[1] factors through W[1] for some finite W⊆N.
In all sufficiently large U the two factorizations of b agree
in U[1], by finite presentation of Y. Purity gives an A-map
U→N fixing W. Lift U→M/N to M and subtract the lift from the
inclusion. Composing with N→J gives a map U→J whose shift
keeps the composite from Y epic.

For completeness that composite stays epic to a sufficiently
large finite stage inside J. Take an exhaustion starting with
a nonzero finite submodule containing the image of U, with
successive quotients in t. The shifts have epic transitions
and colimit J[1]. The cokernels of the maps from Y form an
epic system with zero colimit. Its first object is finitely
generated, so one transition out of it is zero, proving the
assertion. Embed that late finite module in K by equality
of finite submodule types. Its shifted map to K[1] is nonzero,
so the composite is nonzero as required.

## Constructing the central action

Fix one X as in (4). Every M[1] with M∈P is generated in H_t
by X[1]. This holds for simples by their equal annihilator.
It passes up the filtration, since maps from X lift over pure
steps in Mod A, and it passes to unions.

For a finite row f:X^m→M the kernel of f[1] in the heart is
stable under the diagonal action of each d∈L. To check this,
take Y finitely presented and a:Y→X^m[1] killed by f[1].
Represent f at a finite stage V of M. At a large enough stage
the composite is already zero by finite presentation of Y.
If f[1] d a≠0, the detection fact would now give an A-map
from a further stage to K for which that composite stays
nonzero. This contradicts (4) on the row to K, since the
original composite is zero. The test by all Y suffices
because they generate the heart.

Apply this stability also to the row consisting of **all**
maps X[1]→M[1]. Maps from any finitely presented Y into this
coproduct factor through a finite subsum, so the kernel is
stable. The row is epic. Thus we obtain a unique action of
L on M[1] making every map from X[1] equivariant. This is
natural in M, and on K it is the given field by (4).
It is unital, so faithful at every nonzero M.

## Computing the whole center

Evaluation on K maps the center of P onto L. If a natural
endomorphism η vanishes at K it vanishes on every J∈Σ.
Indeed the pushout and pullback actions of η on Ext¹ in P
agree by naturality on the middle object of an extension.
Use a nonzero pure extension of K by J and invertibility
of any nonzero endomorphism of J.

Suppose η is nonzero somewhere. By the union property it is
nonzero on some countably dimensional object M of P. Write
η_M as M↠N↪M, with N nonzero. Choose a simple J outside the
at most countably many types in a pure filtration of M. This
is possible since κ is uncountable. Subobjects and quotients
inherit filtrations with only these same factors. In particular
Hom(J,M/N)=0. A simple subobject S⊆N gives an injection

    Ext¹_P(J,S) → Ext¹_P(J,N)

since Hom(J,N/S)=0. The first space is nonzero by the
annihilator theorem. By heredity, pushing along M↠N gives
a surjection on Ext¹_P(J,−), and pushing along N↪M gives an
injection by the same Hom vanishing. Thus pushing along η_M
acts nontrivially on Ext¹_P(J,M), contradicting η_J=0.
This proves the center assertion.

Since some member has endomorphism dimension dividing the
least common multiple in the statement, evaluation of the
field proves the divisibility. The transport formula preserves
the endomorphism rings of the simple types throughout I,
so the field up to k-isomorphism is independent of t.

## Splitting into groups

We give the argument for transfinite filtrations, since
pairwise vanishing of first extensions between simples alone
would not suffice. Let J be a simple of one group and M a
pure filtration by the other groups. There is a nonzero finite
U⊆J belonging to every other finite annihilator, by
[incomparability](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md)
and [simultaneous enlargement](2026-12-22-011906-finite-hom-tests-and-pure-extensions-between-infinite-simples.md).
For each other group take a finite source in its annihilator
mapping nontrivially to J, and enlarge the images with torsion
quotients. There are only finitely many groups. Thus
Hom_A(U,M)=0 by the filtration. Exhaust J starting at U with
successive quotients in t. Every stage likewise has zero Hom
to M, so the telescope gives PExt¹_A(J,M)=0.

Now decompose objects along a pure filtration. At a successor
step split off the previous summands for the groups different
from that of the new simple. Indeed the projection to their
sum extends across the new step by the vanishing just proved.
Its kernel gives the new summand in the simple's own group.
At limits take unions. Maps across distinct groups are zero
by the filtrations or the simple-subobject test on images.
This proves the product decomposition and hence the formula
for its center.
