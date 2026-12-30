# Prescribing object images by a dg functor for radical cube zero

Date: 2026-12-24T07:21:08+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over k with J³=0 for
J=rad A. Suppose S=A/J is **separable** over k. Write D=Dᵇ(A-mod)
on finite left modules, q:D→T the Verdier quotient by any thick
subcategory containing the perfects, and 𝒯 the natural dg quotient.
Take a pretriangulated k-linear dg category 𝒞.

**Theorem.** For any ordinary k-linear triangle functor
F:T→H⁰(𝒞) there is a dg quasi-functor G:𝒯→𝒞 such that

1. G and F agree up to isomorphism on each object of T.
2. The isomorphisms can be taken natural on shifts of semisimple
   modules for their ordinary module maps and first extensions,
   simultaneously in all degrees.
3. Composing with any homological functor on H⁰(𝒞) and measuring
   any additive image size gives the same ranks on all arrows of T.

In 1–3 write G also for H⁰(G). If F is an equivalence and
T=D_sg(A), then G is faithful and essentially surjective.
For target the natural enhancement of D_sg(C) of any finite-
dimensional algebra C, G is then given by tensor with a finite
C-A-bimodule projective on each side, followed by a shift.
No fullness statement or natural isomorphism between F and G
on all of T is asserted.

## 1. Strictifying the action of S

We recall the elementary uses of separability. Use an element
Σ x_i⊗y_i of S⊗ₖ S with Σ x_i y_i=1 and
Σ sx_i⊗y_i=Σ x_i⊗y_i s for s∈S. For right S-actions,
averaging a map f gives

    v ↦ Σ f(v x_i)y_i.

It is right S-linear, and unchanged if it was already linear.
The same works for morphisms and homotopies in a k-linear dg
category with strict actions, or for morphisms with actions
in its homotopy category. Thus splittings as left S-modules
can be made bimodule splittings. Also S lifts to a subalgebra
of A. Indeed for a square-zero lifting problem choose a unital
k-linear lift u and write c(s,t)=u(s)u(t)−u(st) in the kernel.
It is an S-bimodule cocycle by associativity. Subtracting
h(s)=Σ x_i c(y_i,s) from u makes it multiplicative, since
sh(t)−h(st)+h(s)t=c(s,t) by the centralizing identity and
the cocycle equation. Lift successively through the radical
layers. Hence we can write A=S⊕L⊕W over S on both sides, with
W=J² and J=L⊕W.

Work in the homotopy category of homotopically projective
right dg 𝒞-modules, a model for the derived category, using
the Yoneda embedding for the target. Suppress q in the notation
for F. Realize F(S) by a dg module H with strict right S-action,
graded projective and homotopically projective for both actions
together. Here are the details. For a representable h giving
F(S), the action map h⊗S→h in the homotopy category splits
S-linearly by the separability element, with section
v↦Σ (v x_i)⊗y_i. The resulting idempotent on h⊗S lifts to
the homotopy category with strict S-action. Indeed maps there
on h⊗S compute exactly the S-linear homotopy classes after
forgetting S, by averaging representatives and homotopies.
Split this idempotent by [the telescope construction](2026-12-24-054449-recovering-every-rank-from-matrices-on-a-graded-generator.md#2-recovering-a-rank)
in dg modules with both actions. Sums, shifts and cones used
there preserve graded and homotopical projectivity, as h⊗S
has both properties. Forgetting S recovers the given summand
with its S-action. This proves the assertion about H.

Thus on every semisimple U the functor agrees naturally with
H⊗_S U by sums and summands. All comparisons below are made
using these identifications and the shift isomorphism of F.

## 2. The differential from the regular module

For L→A/J²→S, let −a:H→H⊗_S L be a closed degree-one
representative of the image of the connecting map, using the
[cone sign convention](2026-12-24-071341-ordinary-triangles-determine-the-ranks-and-arrays-for-radical-cube-zero.md#2-first-extensions-prescribe-the-first-part-of-a-differential).
It can be chosen right S-linear by averaging, since the sequence
has a right S-action. The same naturality argument as in that
calculation gives the images of all first extensions of
semisimple modules. In particular on W→J→L the image of the
connecting map is represented by −b, with

    b = (1⊗multiplication)(a⊗1_L) : H⊗_S L → H⊗_S W.

Let P be H⊗_S J with its internal differential and the extra
entry b from H⊗L to H⊗W. This is a dg module, and the
triangle on P given by the two layers identifies with the
one on F(J) using the identity on both ends. Indeed their
connecting maps agree. The isomorphism can be taken right
S-linear in the homotopy category by averaging. This preserves
the endpoint identities and so still gives an isomorphism
by the two-out-of-three property for maps of triangles.

Use this isomorphism for the image of the connecting map in
J→A→S. Its negative gives a closed degree-one map

    u:H → P

up to homotopy, with projection to H⊗L homotopic to a.
Choose a right S-linear representative. All modules here
are homotopically projective after forgetting S, by direct
sums, summands and cones. Average a homotopy for the projected
difference too, then lift that homotopy by the graded splitting
of P→H⊗L. Subtract its boundary from u to arrange projection
**exactly** a.

On Q=H⊗_S A take the internal differential with the extra
entry u on H⊗_S S, extended by right multiplication by A.
On QJ=P this gives exactly the differential already specified,
by the projection of u and J³=0. Thus the differential has
square zero by closedness of u. Also Q is acyclic, since in
the triangle for P→Q→H the connecting map is −u, corresponding
to the connecting isomorphism obtained by killing A under F.

## 3. The quasi-functor

The underlying graded Q is projective for A and 𝒞 together by
induction from S. Its reduction H is homotopically projective
with the S-action. By [the tensor description of dg diagrams](2026-12-24-062832-a-tensor-description-of-dg-diagrams-over-an-arbitrary-ground-field.md)
this gives a derived diagram on the natural enhancement of D,
computed on bounded tests by Q⊗_A−. On semisimple modules the
values are representable, hence also on all bounded tests by
finite filtrations, since 𝒞 is pretriangulated. It kills A
and therefore all perfects. On every first extension of
semisimple modules the connecting morphism is as prescribed,
by the differential modulo J², computing the connecting map
on the short exact sequence of tensor values. In detail its
graded splitting over S gives minus the off-diagonal entry.
This comparison works on shifts by the triangle structures.

Every two-layer module is obtained from such a connecting
map by a triangle, so has the required image up to isomorphism.
Every object of the singularity category is a shifted two-layer
module by taking a syzygy. Thus the diagram also kills every
object in the kernel of q. By [restriction to quotients](2026-12-24-063017-duality-by-taking-tails-of-complexes-of-vector-spaces.md#4-restriction-to-quotients-and-change-of-filter)
we have the desired quasi-functor G and statements 1 and 2.
Statement 3 follows by [the rank formula](2026-12-24-071105-a-rank-formula-for-arrows-between-two-layer-modules.md) since every
rank uses just the matrices in 2.

If F is an equivalence, G reflects isomorphism classes and is
essentially surjective by 1. In the singularity category case
the [splitting lemma](2026-12-24-071105-a-rank-formula-for-arrows-between-two-layer-modules.md#2-consequences-for-singularities)
gives faithfulness. The assertion on bimodules follows from
[the representation of quasi-functors](2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md)
using separability at the source alone.
