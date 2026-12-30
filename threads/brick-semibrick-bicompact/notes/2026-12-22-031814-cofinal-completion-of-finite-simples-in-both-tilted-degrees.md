# Cofinal completion of finite simples in both tilted degrees

Date: 2026-12-22T03:18:14+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field, with n ordinary simple types.
All torsion pairs (t,f) in this note are in mod A. Write h_t
for the tilted heart f[1]∗t in the bounded derived category,
and P(t), N(t) for the two lists of finite modules B for which
respectively B or B[1] is simple in h_t. These account for
all simple objects by the canonical cohomology sequence.
They form a semibrick pair, in particular

    Hom(P(t),N(t)) = Ext¹(P(t),N(t)) = 0.

For the two vanishings use respectively negative extensions
in the heart and Hom between distinct simples.

## Approximation theorem

For every t there are increasing and decreasing sequences
of functorially finite torsion classes with union and
intersection t, respectively. Every term c of both sequences
can be required to satisfy

    P(t)⊆P(c),     N(t)⊆N(c).                                  (1)

Moreover P(c), N(c) converge in membership to P(t), N(t).
Thus all the extra simples of the completing hearts tend
to infinity in dimension. The finite-length part of h_t
is exactly the Serre subcategory generated in each h_c by
the prescribed simples, as the **same** full subcategory
of the derived category with the same exact structure.

### Two simple tests

For B∈t the criterion B∈P(t) is that every nonzero map
X→B with X∈t be surjective with kernel in t, assuming B≠0.
Indeed every subobject of B in h_t is in degree zero and
the condition means these maps are epimorphisms in h_t.
For 0≠D∈f the criterion D∈N(t) has two parts.

* Every proper quotient of D lies in t.
* Every nonsplit extension of X∈t by D has middle term in t.

For necessity a nonzero map D→Y in f gives a monomorphism
D[1]→Y[1] with ordinary map monic, and this excludes nonzero
f-quotients of proper quotients. A nonsplit extension gives
an epimorphism X→D[1] in h_t, hence its middle term lies
in t by taking the cone. Conversely every nonzero heart
quotient of D[1] has form Y[1] and comes from a map D→Y
with cokernel in t. The map is monic by the first test and
its extension splits by the second, since Y∈f. The cokernel
must be zero.

### Retaining the prescribed simples

Let ℒ be the finite-length part of h_t. It is Serre and
equals the subcategory with ordinary cohomologies in W for
a wide interval through t. The torsion class t∩W in W is
functorially finite by the [length criterion](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md#which-intervals-give-length-categories).
By the [finite algebra and adjoint argument](2026-12-22-031710-wide-restriction-on-subquotients-of-a-tilted-heart.md#a-finite-algebra-for-the-finite-length-part)
each X∈t has a subobject X° in h_t with

    X°∈t,    Hom_{h_t}(X°,ℒ)=0,    coker_A(X°→X)∈t∩W.        (2)

One uses the kernel in h_t of the largest quotient in ℒ.
It need not be a submodule in mod A.

Take a finite list of objects of t to be included in an
approximation from below. Enlarge the list so its torsion
closure contains all proper quotients of all D∈N(t). This
is possible since N(t) is finite and all finite objects
of t in a given dimension range have filtrations by a fixed
finite list of bricks in t. Use [Claims 9–10](../CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction)
and divide any nonbrick by an endomorphism image, using the
image and cokernel. Let X be the sum of the enlarged list.
Set

    c = tors_A(X°, t∩W).

Then c⊆t contains X by (2). It is functorially finite. Indeed
t∩W has a finite generator in W, which suffices in the
displayed formula by exactness of inclusion. Now apply the
finite generation criterion of Claim 9.

Fix B∈P(t). There are no maps X°→B. Every nonzero map
Y→B with Y∈t∩W is surjective with kernel in t∩W by the
test and wideness. This surjectivity and kernel property
with kernel required only in c passes to quotients of the
generators, then to filtrations. For the latter take the
first nonzero map on a filtration step. The other factors
remain in the kernel filtration. Since B∈t∩W this proves
B∈P(c).

Fix D∈N(t). The proper quotient test holds by construction.
Consider a nonsplit extension of Q by D with Q a quotient
of X° or Y∈t∩W. Pull it back along the given epimorphism.
If the pullback splits, the generator lifts to the middle
term. Its image meets D nontrivially, since otherwise the
original extension would split. Hence the cokernel of the
lift is a proper quotient of D and the original middle term
belongs to c. For X° this covers all cases by

    Ext¹_A(X°,D) = Hom_{h_t}(X°,D[1]) = 0.

For Y and a nonsplit pullback its middle term is in t by
the test at t and in W by extension closure. It surjects
onto the original middle term. This proves the assertion
on the factors for a filtration of Q∈c. To pass to the
whole filtration restrict the extension to the first factor.
If nonsplit, use its middle term and the remaining factors.
If split, divide by a lifted section of the first factor.
The resulting extension of the remaining quotient is still
nonsplit, since pulling back recovers the original extension.
Induction proves the second test, hence D∈N(c).

Now include successively the bricks in t and a generator
of each preceding c. This gives the increasing sequence.
Use ordinary duality on finite modules for the decreasing
one, interchanging the two degrees by a shift. The common
simples generate exactly the same extension closure in each
heart, since extensions are triangles in the ambient derived
category. This proves the assertion about the Serre subcategory.

For convergence use the simple tests, or their dual forms.
Each failure at t is witnessed by finitely many membership
and nonmembership conditions on finite modules. They persist
eventually along either sequence. Finiteness of brick types
in bounded dimension gives the assertion on dimensions.

## Moving a whole wide interval

For any wide interval J=[a,b] with W=b∩a^⊥ there are
sequences of wide intervals with the **same** W and with
both endpoints functorially finite, increasing to a,b in
both endpoints and dually decreasing to them. For the
increasing sequence apply (1) at a. The shifts by one of
the simples of W are simples of h_a since W[1] is Serre.
For each approximation a_i, their extension closure W[1]
is still Serre. Its corresponding interval is

    [a_i,b_i],     b_i = a_i ∨ tors_A W

by the [Serre formulas](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md#the-correspondence).
Thus b_i is functorially finite and increases to b. Duality
gives the other sequence. Under identification with tors W
all points of these intervals approximate their counterparts
in J simultaneously. Indeed a point corresponding to d in
tors W is the join of the lower endpoint with tors_A d,
or dually is determined by the upper endpoint and the
restricted torsion-free class. This also proves the same
statement for every subinterval, with its associated
subcategory unchanged.
