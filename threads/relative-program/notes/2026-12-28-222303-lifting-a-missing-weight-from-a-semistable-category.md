# Lifting the splitting test from semistable categories

Date: 2026-12-28T22:23:03+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix a finite-dimensional algebra A over any field and a sincere
finite right module W. Work in ordinary composition coordinates. Put

    K = {x : x[L] ≤ 0 for all L ⊆ W}.

For p in K write J(p) for the abelian category of p-semistables
(weight zero with all submodules of nonpositive weight). Write W_p
for the sum of the p-tight submodules of W, those with weight zero.
Sums and intersections of tight submodules stay tight by modularity.
They are exactly the J(p)-subobjects of W_p. Call the following
condition on a nonzero rational x in K the test of
[claim 118](../CLAIMS.md#118-a-missing-stability-weight-forces-splitting-on-all-powers).

    v[L]=0 on x-tight L ⊆ W, v[Y]≥0 for every Y in J(x)
                       imply v ∈ ℝx.                                  (1)

A weight is covered if it belongs to the two-term silting fan,
and missing otherwise.

**Theorem.** Let p be a covered rational ray of the two-term silting
fan in K. If the pair J(p), W_p has a missing rational weight u
satisfying (1) internally, so does A,W. This holds without a
sincerity hypothesis on W_p.

In particular, start with any extreme ray of K. If covered, replace
the problem by the one in its semistable category on W_p.
The new module is sincere. Repeating this step, a missing extreme
ray at **any** stage suffices for the original splitting theorem.
More generally, if the left Hom-perpendicular of W_p is noncompact
at a stage with two simple types, the
[two-vertex argument](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#6-consequences-for-counting)
gives a missing ray there.

We use the following standard properties of a covered weight.
For a weight in the relative interior of a t-dimensional silting
fan cone, J is a module category over a finite-dimensional algebra.
The classes of its simples are independent in the original real
class space and span the annihilator of that cone. A presilting
presentation of a positive multiple of the weight evaluates
invertibly on all of J. See the
[completion hearts](../../brick-semibrick-bicompact/notes/2026-11-28-190530-almost-split-sequences-and-the-two-bricks-of-a-silting-ray.md)
and [the arbitrary-field fan argument, §1](../../brick-semibrick-bicompact/notes/2026-11-22-125002-king-moduli-prehomogeneous-presentations-and-representation-variety-characterizations.md).
For the independence one can use the completion heart of the
strict torsion class. The shifted semistables form the Serre
subcategory for the omitted vertices, and a length heart gives a
basis on the Grothendieck group. Thus for p as above restriction
of weights to J(p) is onto with kernel ℝp. At an extreme ray of K
the p-tight rows span the whole hyperplane, proving both that
a covered extreme ray is a fan ray and that W_p is sincere in J(p).

## A finite set of possible covered answers

For fixed W only finitely many covered rays satisfy (1). In fact,
(1) requires the classes of J(x) to span a hyperplane. Otherwise a
form vanishing on them all could be used in (1). Hence for covered
x there are precisely n−1 simple types in J(x), with n the original
number of simple types. Each must occur in W_x. Otherwise the missing
multiplicity, extended from the hyperplane to a linear form, violates
(1). The ordinary lengths of all these simples are therefore at most
the length of W. Their classes determine a line and there are only
finitely many possible lists. The cone K is pointed by a composition
series and sincerity of W.

## An obstruction on the smaller category

For a missing rational weight u over a finite-dimensional algebra B,
no single map of projectives of class a positive multiple of u
(target minus source) evaluates invertibly on **every** u-semistable.

Here are details including the field issue. Over an algebraic closure
the extended weight stays missing by
[fan descent](../../brick-semibrick-bicompact/notes/2026-12-22-113255-families-at-the-specified-rational-weight-over-any-field.md).
Use the projective class to extend the weight. Every geometric
semistable is defined over a finite extension and restricts to
a ground semistable. Indeed the extension back to the algebraic
closure of this restriction has a filtration by conjugate modules.
Use a composition series of the finite extension tensored with the
algebraic closure, allowing repeated factors for inseparability.
Semistability survives conjugacy and extensions. By the projective
pairing the inequalities then hold downstairs as well. Consequently
the alleged map evaluates invertibly on every geometric semistable,
by restriction adjunction and scalar extension.

Now pass to a basic algebra by Morita equivalence.
The [specified-weight theorem](../../brick-semibrick-bicompact/notes/2026-11-28-133104-stable-families-at-the-prescribed-missing-weight.md)
gives infinitely many geometric stable types of one dimension vector.
On that representation variety the determinant of the evaluation is
a semi-invariant of a positive multiple of the given weight. The
change of bases acts on the two projective evaluations by the
corresponding copies of the vertex basis changes, with the sign
chosen for the nonpositive-submodule convention. So its standard
affine open in the projective King moduli space is the entire space.
This is impossible since the projective moduli space of S-equivalence
classes would then be affine and zero-dimensional, yet contains
infinitely many stable points. For these moduli facts see
[§1.1 of the arbitrary-field fan argument](../../brick-semibrick-bicompact/notes/2026-11-22-125002-king-moduli-prehomogeneous-presentations-and-representation-variety-characterizations.md)
and the [determinant argument](../../brick-semibrick-bicompact/notes/2026-12-07-050200-tensor-nilpotence-bounds-all-slopes.md).

Apply this to B modelling J(p). For each covered ray q satisfying
(1) whose restriction is a positive multiple of u, choose one
u-semistable Y_q in J(p) which is not q-semistable in mod A.
Indeed otherwise restricting the projective evaluations of a
presilting presentation for q would contradict the obstruction.
Those restrictions are exact functors mod B → vector spaces,
hence are evaluations at projective B-modules. This follows by
evaluating at the regular module, using free presentations and
flatness, then taking the projective dual. Their natural
transformation is induced by a map of these projectives by Yoneda.
Its class pairs as the restriction of the original class.

## The endpoint

Choose a rational lift a of u and move along x = a + s p.
In addition to x ∈ K require the Y_q to be x-semistable. Include
also finitely many u-semistables witnessing (1) in J(p). Such a
finite list exists by covering the unit sphere modulo ℝu in the
subspace cut out by the tight equations by the open strict
negative tests. All these requirements hold for s large. Indeed
the inequalities with zero p-coefficient are precisely tests
on tight submodules of W and on J(p)-subobjects of the listed
modules. All remaining inequalities have strictly negative
p-coefficient. Ordinary submodule classes give just finitely many
rows, so there is a smallest rational s, since some submodule
of W has strictly negative p-weight.

At this endpoint let v pass the antecedent of (1). Its restriction
is a multiple of u, since all the internal tight rows are x-tight
and all the chosen tests still semistable. Thus v = b x + c p.
Some newly tight row L has p[L]<0. If it is from W, v[L]=0
directly. If it is from a listed module Y, both L and Y/L are
x-semistable, while v[Y]=0. So again v[L]=0. This forces c=0.
Consequently x satisfies (1), and it is missing by the choice
of the Y_q. This proves the theorem.

## Canonical implications

The test for a splitting family now lifts through a covered ray
without the vertex assumptions of
[the earlier reductions](2026-12-27-203506-extending-a-family-and-extending-a-weight.md).
In particular, in a least-rank example where the perpendicular
is noncompact but the test has no missing solution, every
extreme ray is covered and all its reduced perpendiculars are
compact.

In fact in such a least-rank example the numerical failure must
occur strictly inside the submodule cone. Write C for the cone
spanned by classes of submodules of W and F = FiltSub W. There is
a nonzero X with Hom(X,W)=0 and all submodule classes in C by
[the cone criterion](2026-12-27-195936-marked-quotients-and-a-reduction-of-the-submodule-cone.md#6-retaining-only-the-submodule-cone).
For **every** such X, its class is interior to C. Otherwise pick
an extreme ray p of K tight on X. Then X belongs to J(p).
In the hyperplane of p the face of C is generated by the classes
of J(p)-subobjects of W_p, since a nonpositive summand in an
equality must be tight. All J(p)-subobjects of X therefore pass
the reduced cone criterion, using the injection of class spaces.
Thus X belongs to FiltSub of W_p in J(p) by compactness. This
puts X in F, a contradiction. The same argument shows that every
submodule of X whose class is on the boundary belongs to F.
