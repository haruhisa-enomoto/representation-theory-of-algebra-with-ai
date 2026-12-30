# Simultaneous gaps in size and weight and nesting of largest stages

Date: 2026-12-16T09:44:54+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over algebraically closed k, with strict cut (t,f), tilted heart
h=f[1]*t and target F. For a negative label U and a positive label
P put

    d=dim Hom_B(U,P),      e=dim Ext¹_B(P,U).

Use ordinary k-dimension |−| and absolute weight p on t and f.
On h use the positive additive function
p(X)=θ[H⁰X]−θ[H⁻¹X]. Write S(X) for the
[largest stage admitting a label](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md).

## Conclusions

For **any** such labels with e>0 the absolute weights are unequal.
If p(U)>p(P) then S(U)⊆S(P), and if p(P)>p(U) then S(P)⊆S(U).

Now take both labels sufficiently long. If max(d,e)≥2 then

* both d and e are positive,
* the shorter label has strictly larger absolute weight,
* its largest stage acts on both labels and every B-map U→P is
  linear over this stage,
* if d≥2 then the larger dimension is **more than twice** the
  smaller one, and if e≥2 then the larger absolute weight is
  **more than twice** the smaller one.

All numerical and Hom or Ext assertions also hold without length
thresholds for an E-finite algebra and a strictly separated torsion
pair over algebraically closed k. In the stage setting, if U is
the shorter and is simple over S(U), for example, the entire
ordinary evaluation U^d→P is monic. Use the opposite assertion
when P is the shorter and simple at its own largest stage.

## Opposite extensions and stages

Let 0→U→E→P→0 be nonsplit. The torsion radical tE has image
zero or P in P. In the first case tE=0. In the second, fE is
a quotient of U in f, and cannot be U by nonsplitting. Thus E
belongs to f or t, as determined by the strict sign of θ[E].
In particular the weights cannot tie.

Suppose E∈f, so p(U)>p(P). Take a shortest nonzero f-quotient
X of E. It is a negative label and the induced U→X is nonzero,
hence monic. It is proper by nonsplitting. By the largest-stage
test X admits S(U), with U→X linear over it by the target in f.
Thus X/U is a nonzero S(U)-module and a quotient of P. Since the
unit P→S(U)⊗_B P is nonzero, P admits S(U). Duality handles E∈t.

## Two disjoint images in an abelian category

Here is the form of the
[two-copy argument](2026-11-28-174649-intersections-of-copies-of-a-brick.md)
we need without an ordinary dimension function. Work in a Hom-finite
k-linear abelian category with a strictly positive additive length,
possibly real. Suppose A is a brick, every nonzero map A→M is
monic, and a,b:A→M are independent. Suppose every subobject
of M of class [A] receives a nonzero map from A. Also, writing
I=aA∩bA, assume if I≠0 there is a nonzero map aA/I→bA/I.
Then I=0.

Indeed, if I≠0, write X=aA+bA. Use the quotient X→X/I and
the direct sum X/I=(aA/I)⊕(bA/I) to form two maps X→bA/I,
the projection to the second summand and the first projection
followed by the given nonzero map. Their pencil is generically
epic with kernel of class [A]. Such a kernel is isomorphic to A
by monicity and positivity. As in the
[quotient pencil](2026-12-16-093848-pencils-of-quotients-and-joint-injectivity-across-a-wall.md),
the generic null line on Hom(A,−) is represented by a homogeneous
polynomial family v:A→X of degree m with no common zero. All its
members are monic, and m>0 since the second map does not kill
the kernel of the first.

The inclusion I→X factors through v at the generic point.
The preimage is unique and gives a regular section of
Hom(I,A)⊗O(−m) on the whole projective line. Indeed the induced
matrix on Hom(I,−) has full column rank everywhere, so the
preimage is locally regular by a nonvanishing maximal minor.
This contradicts m>0.

## Applying the test twice

In the minimum model choose ε>0 so that every f-module with
p<ε belongs to K. Indeed negative labels outside K embed in a
fixed finite module by the
[exterior bound](2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md#finite-and-exterior-labels).
Their positive p therefore has a positive lower bound if there
are any. Now use the filtration by negative labels and extension
closure of K. For long labels p(U),p(P)<ε. Thus all ordinary
equal-class tests used below hold in both directions within t
or within the part of f with p<ε, by
[Claim 109](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md).
In E-finite type this precaution is unnecessary.

If d≥2, suppose first |U|<|P|, the other orientation following
by duality. Nonzero maps U→P are monic, and the two-copy argument
applies. Its subobject test uses U∈K, and its quotient test for
nonzero intersection uses proper quotients of U, in t. Under
duality subobjects of DP in DU of the required class correspond
to quotients of U of class [P], in t. The intersection test then
concerns submodules of P in f. For this latter test use that all
B-maps U→P are linear over a fixed stage with simples in K on
the long tails, as in Claim 116. The kernels in U and the duals
of the two quotients by the intersection are modules over this
stage, so belong to K on the original side. The two disjoint
images cannot sum to the ambient brick. Thus the strict factor
of two holds. Claim 116 gives e>0 and the strict reverse order
of p. Equal dimensions are excluded by monicity or epicity.

Suppose e≥2, and by duality assume p(U)>p(P). Take independent
extensions with middle terms E₁,E₂ in f. These belong to K and
have equal class, so there exists a nonzero map E₁→E₂. Its
composite U→E₁→E₂→P must be nonzero. Otherwise it induces two
scalars on the ends, necessarily zero by independence, and
Hom(P,U)=0. This proves d>0. The two independent maps U→E₂,
the given inclusion and the one through E₁, have disjoint images
by the ordinary test. Every nonzero map U→E₂ is monic, the
subobject test uses equal class with U, and if the intersection
is nonzero both quotients in the test belong to t. In the dual
orientation the original middle terms are in t. The intersection
test then concerns ordinary submodules of P. In this case P and
U lift to the fixed stage above, all extensions between them
lift by [Claim 97](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md),
and the maps of middle terms are stage-linear by their source
in t. Hence the submodules in the test belong to K. We obtain
|U|<|P|, since equality would give E₂≅U² with quotient P≅U.

Finally apply the two-copy argument in h to A=P and M=U[1].
A nonzero map is monic since its extension middle belongs to f.
Every proper subobject of U[1] lies in t. Indeed its degree −1
cohomology embeds into U with quotient in f, so is zero or all
of U, the latter forcing the whole subobject. Every nonzero
subobject of P lies in t and maps onto P in ordinary modules,
so its heart quotient lies in f[1]. Thus the two tests hold by
ordinary equal class, since classes in h give ordinary derived
classes and the p of all terms tested is below ε. This reasoning
also applies to the opposite heart by shifted duality. The two
images are disjoint, and their sum is proper by brickness.
Therefore p(U)>2p(P).

## Linearity even for one ordinary map

Take the stage of the shorter label, which acts on both by the
first assertion. For d≥2 all maps are linear over it by the
[cone lifting lemma](2026-12-15-233518-lifting-through-the-torsion-radical-and-finiteness-of-the-double-centralizer.md).
Suppose d=1 and e≥2, with |U|<|P| by choice of orientation.
Write a:U→P for a nonzero map. For any nonzero ξ∈Ext¹(P,U)
choose an independent second class. Nonzero maps between the
middle terms in both directions give, by the composite argument
above, both a lift of a into the middle of ξ and an extension
of a out of it. Thus a*ξ=0=a_*ξ, with pullback and pushout
respectively.

For π:P→C=P/aU the pushout vanishing gives b:P→C with
connecting class ξ. By the pullback vanishing ba lifts through
π to U→P, necessarily a multiple of a. Thus ba=0 and b factors
through C by a nonscalar endomorphism since ξ≠0. The cone lifting
lemma rules out failure of stage linearity, which would make C
a brick. Dualize for the other orientation. If the shorter label
is simple over the stage, the final evaluation assertion now
follows by ordinary semisimplicity of a sum of its copies.
