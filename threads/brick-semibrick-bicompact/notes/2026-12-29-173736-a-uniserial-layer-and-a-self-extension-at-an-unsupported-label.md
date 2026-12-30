# A proper subquotient and a self-extension at an unsupported label

Date: 2026-12-29T17:37:36+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the [support tests](2026-12-29-173736-independent-support-and-a-finite-walk-to-the-compatible-maxima.md) in the minimum model.
All labels under consideration are sufficiently long.

## Negative labels

If U is a negative label which is not supported as a singleton,
then there is a shortest negative label V in tors U different
from U. For W=Filt U one has a sequence

    0 → L → V → Q → 0,         0≠L∈W,

with Q a brick in t. Every nonzero map U→Q is epic and
noninvertible, and at least one exists. If m is the W-length
of L then

    dim V=m dim U+dim Q,             0<dim Q<dim U,
    (m−1)p(U)<p(Q)<m p(U).

Moreover the connecting map

    Hom(U,Q) → Ext¹(U,L)

is injective. In particular U has a self-extension.

To prove this, put E=tors U. The existence of V follows from
the support test. Any nonzero map from E to U is epic with
kernel in E. Indeed its nonzero image belongs to E, hence
receives a nonzero map from U, which must split the inclusion
in U by brickness. If the E-torsion-free quotient of the
kernel were nonzero, quotienting it out in the following
precise sense gives a contradiction: first divide the source
by the E-radical of the kernel. The resulting E-object is
an extension of U by that torsion-free quotient. A nonzero map
from U into it must split the extension by the same argument,
which would put the quotient in E as well. This proves the
kernel assertion.

Thus any member of E∩f shorter than V belongs to W, by taking
negative quotients and applying minimality inductively. The
[full evaluation](2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md)
of U in V has image isomorphic to a nonzero direct sum of U,
since V receives a nonzero map from U. Take a maximal W-submodule
L of V containing that image. It is proper since V is a negative
label different from U. Then Q=V/L belongs to E and to t.
It receives a nonzero map from U. If such a map has proper
image, its inverse image in V belongs to E∩f and is shorter
than V. It therefore belongs to W, contradicting maximality
of L. This proves the epimorphism assertion. Any nonzero
endomorphism of Q then becomes epic by precomposition with
one such epimorphism. Hence Q is a brick.

Every map U→V lands in L, proving injectivity as stated. The
self-extension follows by a filtration of L. Finally V properly
contains U, so 0<p(V)<p(U), proving the estimates.

## Positive labels

Dually take a positive label P which is not supported as a
singleton. With F=(K∩{}^⊥P)^⊥ there is a shortest positive
label X in F different from P. With W=Filt P there is a sequence

    0 → R → X → L → 0,              0≠L∈W,

with R a brick in f∩K. Every nonzero map R→P is monic and
noninvertible, at least one exists, and

    Hom(R,P) → Ext¹(L,P)

is injective. In particular P has a self-extension, and the
dual estimates hold.

Here are the details affected by K. Any nonzero map P→Y with
Y∈F is monic by the proper quotients of P. Its cokernel belongs
to F: if the cokernel had a nonzero subobject in K∩{}^⊥P, the
inverse image would lie in K∩F by extension closure of K.
It would therefore admit a nonzero map to P. The map cannot
kill the copy of P and so splits it off, a contradiction. Thus
every member of t∩F shorter than X belongs to W by taking a
positive sublabel. Choose a smallest R inside the kernel of the
full joint epimorphism X→P^h with X/R∈W. Here h=hom(X,P)>0
since X∈K∩F, and use the dual joint evaluation theorem.
Again R is nonzero by the label property of X.

To see R∈K fix a [stage](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
S over B all of whose finite modules lie in K upon restriction.
The long X admits it. The obstruction to stability of R is
a B-map

    (S/B)⊗_B R → X/R

induced by multiplication. But S/B is fixed in t and has no
maps to the sufficiently long positive P, hence none to its
extension closure. The obstruction vanishes since its source
is a quotient of a sum of S/B as left modules. Thus R belongs
to K and, lying in F, admits a map to P.

For a nonzero map R→P with nonzero kernel R₀, the quotient
X/R₀ would belong to t∩F, hence to W by minimality of X.
This contradicts the choice of R. Thus all the nonzero maps
are monic. The other conclusions follow as on the first side.

## In particular

Every sufficiently long rigid label on either side is supported
as a singleton. The result also forces an unsupported label
to have a strict same-sign successor of dimension strictly
between two consecutive positive integer multiples of its own
dimension. This uses no ambient rank bound.

## The shortest exact sequences have rigid quotient maps

In the negative case the maps satisfy

    hom(V,Q)=1,        hom(L,U)=1,           ext¹(Q,U)=1.

The unique class of Q by U has injective products on Hom(U,Q)
both by pullback and by pushout. In particular the W-top of L
is simple. Dually in the positive case

    hom(R,X)=1,        hom(P,L)=1,           ext¹(P,R)=1,

with simple W-socle and the corresponding injective products.

Here are the details for the negative case. Every nonzero map
V→Q is epic: either it factors through the given quotient or
its restriction to L already has a nonzero map from a
composition factor U to Q, which is epic. The kernel Z has
class m[U]. It lies in W. Indeed the E-radical of Z is in W
by the minimality of V, and the remaining quotient has class
a nonnegative multiple of [U]. If nonzero it receives a map
from U by the equal-class test, a contradiction.

Use a rational stabilizing weight w as in (1) of the
[one-sided support tests](2026-12-29-173736-independent-support-and-a-finite-walk-to-the-compatible-maxima.md) with S={U},
clearing denominators. This weight exists also for unsupported U.
One has w[Q]>0 since Q is a proper quotient of U. The weight
is covered: one may use that w is strictly negative on K^⊥
and the [integral coverage](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md#preliminaries).
For a two-term presilting differential of its class, Hom into
each member of W is invertible by the semistability test.

If V admitted two independent maps to Q the resulting sequence
on the projective line would read

    0 → Z_bundle → V⊗O → Q⊗O(1) → 0,

with every kernel fiber in W. Thus the same presilting test
gives an isomorphism of the corresponding two vector bundles
obtained by taking Hom into Z_bundle: it is an isomorphism on
every fiber. Equality of their degrees gives w[Q]=0 by the
displayed sequence. This proves hom(V,Q)=1.

Write η for the extension of Q by L. The map

    Hom(L,Q) → Ext¹(Q,Q),               a ↦ a_*η

is now injective by the initial long exact sequence. For any
nonzero λ:L→U, which is epic in W, the class λ_*η thus has
injective pushout on Hom(U,Q), a nonzero space. The
[mixed products theorem](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md)
gives ext¹(Q,U)=1 and injectivity of the opposite product.
Since every nonzero λ produced a nonzero class, hom(L,U)=1.

For the positive version use (2) of the support tests, which
also gives a covered weight: K^⊥ lies in its designated negative
class. For a nonzero map R→X take the cokernel C. The same
filtration argument shows the map is monic. The C-quotient in
F belongs to W by the minimality of X. The remaining
K∩{}^⊥P-subobject has class a nonnegative multiple of [P],
and must vanish by the oriented test. Thus all cokernels
are in W. Apply the dual bundle argument, then the dual
mixed-products test with R,P in K.

## A uniserial layer and the neighboring brick

In fact L is uniserial in W in both statements above. For the
negative statement represent Ext¹(Q,−) on W by J, possible by
Hom(Q,W)=0 and the finite module form of W. The proof of
[uniseriality for a single brick](2026-12-29-120841-bricks-after-removing-a-full-negative-trace.md#the-representing-object-on-any-antichain)
applies in the opposite direction. The ingredients there for a
single brick are precisely Hom(Q,U)=0, extension dimension one,
both injective products, and the equal-class test on the
extension middles, all of which lie in K here. More explicitly
the single-simple socle assertion there is automatic, and the
comparison of two same-class subobjects applies dually to
two same-class quotients of J. Hence J is uniserial, and all
extensions corresponding to its quotients, including the
zero quotient, have brick middles.

The map J→L of the displayed sequence is epic. Otherwise its
image would give a proper submodule of V which is an extension
of Q by this W-image. This submodule would belong to E∩f,
hence to W by minimality of V. This contradicts Q∉W. The
assertion about L follows and the same argument dualizes for X.
In particular hom(U,V)=1, since every map U→V lands in L.

Put H=V/U. This is a brick by the quotient assertion for J,
and belongs to t. In the sequence

    0 → U → V → H → 0

one has

    hom(U,V)=hom(V,H)=ext¹(H,U)=hom(U,H)=1.

Indeed pullback on Hom(U,H) is injective by hom(U,V)=1.
For m>1 every map U→H lands in the uniserial subobject L/U
since the extension by that subobject, pushed out to its
simple top, has injective pullback on Hom(U,Q). Thus
hom(U,H)=1 by the simple socle. For m=1 use H=Q and
the epic form of the mixed-products test. The needed kernels
belong to K since they are in f with p=p(U)+p(Q)<2p(U).
In both cases use the mixed-products test for H and U and
the resulting pushout injectivity to conclude. In particular
the maps U→H are properly monic for m>1 and properly epic
for m=1. The dual conclusions hold for X, using its kernel
of the quotient onto P.
