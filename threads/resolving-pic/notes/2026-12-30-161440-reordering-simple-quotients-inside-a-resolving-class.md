# Reordering simple quotients inside a resolving class

Date: 2026-12-30T16:14:40+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be an Artin algebra, (C,V) a complete hereditary pair in finite
modules, and add T its core. Write p=s(A), i=|T|, r=rank K₀(C).
We use [2r=p+i](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).
All lengths below can be taken to be composition lengths. A special
precover means an epimorphism from C with kernel in V.

## A sufficient condition for i≤p

Partition the simple types into two sets J and K. Assume all J-simples
are in C. For each K-simple S suppose there are exact sequences

    0 → V_S → C_S → S → 0,        0 → L_S → D_S → V_S → 0

with C_S in C, V_S,L_S in V, and D_S projective over A and in V.
Suppose also that

    Hom(L_S,S')=0 for S' in K,        Ext¹(C_S,S')=0 for S' in J.   (1)

Then i≤p. There is no finiteness assumption on the residue fields.

The useful point is that the iterated precovers can be controlled even
when one step increases length. We give a bound on the number of steps
between visits to the two finite sets of boundary objects. We also
explain how to arrange part of (1) over an endomorphism algebra.

## Keeping one submodule of the starting object

From an indecomposable X in C take a simple quotient and pass to any
indecomposable summand of the minimal C-precover of its kernel.
Call the indecomposables in add(A⊕T) the boundary. Starting at X₀
outside the boundary, a path avoiding the boundary has at most
length X₀ steps.

Use the following data at each stage. Take Y⊆H⊆X₀ with H in C and
U=H/Y filtered by K-simples. The current object X is a summand of the
minimal C-precover of Y. Start with Y=H=X₀. We will strictly decrease
length Y.

For U there are sequences as above with C_U,V_U,L_U filtered by the
corresponding simple-input terms and D_U a sum of the D_S. Indeed for
an extension of U₂ by U₁ pull back to C₂ and lift this extension along
C₁→U₁ using Ext²(C₂,V₁)=0. The map of extensions has the desired
kernel by the snake lemma. Now lift D₂→V₂ to the new kernel by
projectivity and combine with D₁→V₁. The new kernel at this second
stage is an extension of L₂ by L₁. This proves both assertions by
induction, including the zero input. In particular (1) holds for U.

Lift the quotient H→U to H→C_U by orthogonality. Combine with
D_U→V_U to obtain

    0 → W → H⊕D_U → C_U → 0,           0 → L_U → W → Y → 0.

The first sequence puts W in C and the second gives a special precover.
We may write W=X⊕W₁, since a minimal precover splits off any precover.

Take the chosen simple quotient X→S' and extend it by zero on W₁.

* If S' belongs to K, the map on W kills L_U. Thus it is induced by a
  simple quotient of Y. Replace Y by the kernel and leave H unchanged.
  The kernel on W is an extension of the new Y by L_U. Composing a
  special precover of this kernel with the map to the new Y gives a
  special precover, since V is extension closed. The new chosen
  summand therefore occurs in the minimal precover of the new Y or
  belongs to add T. Here and below a redundant summand of a special
  precover belongs to C∩V. Minimal precovers respect finite sums,
  as is seen by taking projective covers of the restricted Hom
  functors, or by radicality of the maps into a minimal domain
  killed by the precover.
* If S' belongs to J, the map on W extends over H⊕D_U by (1).
  The part through D_U vanishes on X. Indeed any map from a
  nonprojective indecomposable to a simple factoring through a
  projective is zero, by projecting to indecomposable projectives
  and using Nakayama. So the restriction of the H-part to W is still
  the given quotient on X. Its restriction to W₁ factors through
  D_U, hence lifts through X→S'. A triangular automorphism of W
  identifies its kernel with the direct sum of W₁ and the chosen
  kernel on X.

  Replace H by the kernel of the H-part and Y by its intersection
  with this kernel. The H-part is onto on Y, so the quotient H/Y
  stays U and length Y decreases by one. The new H is in C since
  S' belongs to C. The kernel on W of the H-part belongs to C for
  the same reason. It is a special precover of the new Y with
  kernel L_U, so again the new object occurs in the required
  minimal precover unless it lies on the boundary.

This proves the path bound. All objects reachable from the boundary
have uniformly bounded length. For the first step out of the boundary
use the bound on the length of a precover of any Y given by length Y
times the maximum of the lengths of special precovers of simples,
using the first extension argument above for all simples. Thereafter
use the same bound on submodules of the object at that first step.

## Selecting finitely many tests over an infinite base

More generally, assume the lengths of the reachable objects are
uniformly bounded and there is a uniform bound on the number of
consecutive steps outside the boundary. These two hypotheses suffice
for i≤p.

Use the entire set of reachable indecomposable types. The radical on
this set is nilpotent by the Harada–Sai argument. For completeness,
if lengths are at most n, every product of 2^a−1 radical maps for
0≤a≤n has image length at most n−a. Split a product at the next
stage as g f h with f a single radical map and g,h products of the
preceding length. If the two previous images and the new image all
have the same positive maximal length, g f induces an isomorphism
im h → im g. Thus im h splits off the source of f and g onto im g
has a section through f. Indecomposability makes f invertible, which
is impossible.

Remove simultaneously every object X for which the sum of radical
images into X from the current set is proper. Iterate on the remaining
set. After a number of rounds bounded by the radical nilpotence index
nothing remains, since each survivor after a rounds is generated by
images of products of a radical maps. For every X select a simple
quotient killing that sum at the time of its removal.

From the boundary close under the chosen steps only, keeping all
indecomposable summands. This gives a finite set by finite branching
and the bound between visits. If i>p the rectangular rank observation
in the [one-sided test](2026-12-27-134948-one-sided-rank-tests-by-simple-subquotients.md)
gives a nonzero rational row relation z supported there. It annihilates
every column whose minimal C-precover has domain in the additive
closure of the set. Choose X in the earliest removal round meeting
the support. The chosen quotient kills every radical map into X from
the support. Taking the Hom-length difference between X and the
kernel of that quotient thus detects precisely the coefficient of X
times its positive residual division length. Both columns were
annihilated, a contradiction.

## A corner construction over an Artin base

We give the details in right modules over R=End_A(N), for a finite
basic N in C containing the projectives and the core up to summands.
Take A basic by Morita equivalence. Use e for the summand A and
h_M=Hom_A(N,M). Write σ_Z for the top of h_Z for indecomposable
Z in add N. Consider

    E = {Y : Ye belongs to C}.

This version of the [corner construction](2026-12-26-134205-two-corners-of-the-restriction-construction.md)
does not require a functorial choice. It is resolving by exact
evaluation. For a special precover C_M→M of M=Ye with kernel V_M,
pull h_{C_M}→h_M back along Y→h_M. The first arrow is epic by
orthogonality. The resulting precover has kernel h_{V_M} and its
source evaluates to C_M. Indeed for V₀ in V, h_{V₀} is right
orthogonal to E in every positive degree. A projective resolution
of an E-object evaluates to a resolution by objects of C and applying
Hom into V₀ computes exactly the complex obtained by testing the
original resolution against h_{V₀}. This is exact in positive degrees
by dimension shifting. In particular E is contravariantly finite.

One has rank K₀(E)−|N|=r−p. Modulo the classes of the σ_Z with Z
nonprojective over A, evaluation induces an isomorphism onto K₀(C).
The inverse uses h on C, which preserves exact sequences up to a
cokernel killed by e. The unit Y→h_{Ye} has kernel and cokernel
killed by e, and its image still belongs to E. These observations give
the two identities on the quotients. The removed classes are
independent by ordinary composition vectors.

For S the top of an indecomposable A-projective P, choose minimal
special C-precovers C_S→S and D_S→V_S with respective kernels V_S
and L_S. Here D_S belongs to add T since V is extension closed.
As above take the lift P→C_S and put

    B_P = ker(P⊕D_S → C_S).

Then B_P→P is the minimal right almost split map in C by the
[boundary calculation](2026-12-27-134948-a-boundary-formula-for-the-difference-of-the-traces.md).
For the simple σ_P take the special E-precover C'ₚ described by
pullback. It has presentations

    0 → h_{B_P} → h_{P⊕D_S} → C'ₚ → 0,
    0 → h_{L_S} → h_{D_S} → h_{V_S} → 0.

For the first sequence map h_P to σ_P by its top and use the induced
map to h_{C_S} on both terms of h_{P⊕D_S}. This lands in the pullback.
Surjectivity follows by lifting the σ_P component first and then the
difference in h_{V_S} via h_{D_S}. The kernel is h_{B_P} since the
map to h_{C_S} detects the top component. The second sequence uses
orthogonality. Its middle term is projective and right orthogonal to E.
Moreover h_{L_S} is generated by the h_T summands since L_S in V
has a special C-precover in add T.

In particular, when N contains B_P the module C'ₚ has projective
dimension at most one and

    Ext¹_R(C'ₚ,σ_Z)=0       for every indecomposable Z in add T.

Indeed B_P→P⊕D_S is an inflation in C, so its restriction to the
whole core summand splits, and the other summands of h_{B_P} have
no maps to these simples. Thus the two conditions in (1) at the
projective inputs hold automatically for J the nonprojective
core labels, provided no projective core label is needed to generate
the second kernel. There can still be other inputs in K.

## A test using just the original category

Suppose P and T have no common type, with P here denoting a projective
generator. In each B_Q for indecomposable projective Q remove the
summands in add T and call the result B_Q⁰. If

    every map T → B_Q⁰ factors through a projective for every Q,

then i≤p. Take N basic with add N=add(A⊕T), and J the σ_Z with
Z in add T. These simples are in E. Each h_{B_Q⁰} is generated by
the h_P with P projective, by the hypothesis and evaluation at
the summands of N. It has no maps to the J-simples. The core
summands of B_Q again split off the middle projective of the
presentation. Thus (1) holds for all the remaining labels. Apply
the sufficient condition to E and use its rank formula.

The opposite exact category gives the reverse inequality when it
meets the corresponding test. We do not know the required
factorization in general.
