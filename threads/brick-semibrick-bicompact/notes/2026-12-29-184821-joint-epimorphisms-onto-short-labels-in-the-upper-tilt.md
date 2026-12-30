# Evaluation onto short negative labels in the upper tilted heart

Date: 2026-12-29T18:48:21+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use a sufficiently late genuine stage S of the original minimum
model B with torsion class K, so all finite S-modules restrict
into K. Use the restricted cut (t,f) on S. Let g⊇t be a
functorially finite torsion class giving a classical tilt

    G = g^⊥[1]∗g.

We use it at the [largest stage of a supported list](2026-12-29-175143-the-tilt-at-a-supported-list-on-its-largest-stage.md).
Take the strict cut on G given by

    t′=g^⊥[1]∗t,           f′=g∩f.

Write * for vector-space duality. Every negative label N for
this cut is an ordinary S-module in f, though it need not be
a negative label over S.

For every finite Y∈f′ such that every nonzero G-map Y→N is
epic in G, the simultaneous map

    Y → N ⊗ Hom_G(Y,N)*

is epic in G. This includes arbitrary short N. In fact the same
assertion holds for arbitrary Y∈G satisfying the given condition.
We use the [joint evaluation proof](2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md)
with the roles reversed. The points concerning signs and the
minimal relation are given below.

## The tests on G

Two nonzero f′-objects of the same composition class in G
admit a nonzero map in each direction. Indeed they are ordinary,
have the same S-class by the classical equivalence, and are in
f. Restriction to B and the oriented equal-class test give the
maps. They are S-linear by the target sign. This use of the
stage tests does not require full restriction for all modules.

For the two-copy argument, in the dual orientation, one needs
a nonzero map to N from a quotient of the tested source of class
[N], and a nonzero map between two equal-class subobjects of N.
The latter is covered by the preceding paragraph. For the former
it suffices to test the generic quotient in the pencil in the
two-copy proof, which specializes to N. The ordinary locus is
open in G. Indeed it is the right perpendicular of the torsion
class g^⊥[1] in G. Equivalently ordinary cohomology on this
locus can be tested by the two-term derived inverse of the
classical tilting equivalence: vanishing in degree minus one
is the injectivity of a linear map of fixed-rank spaces.
On the ordinary locus any module of that class has the same
S-class as N and thus admits a nonzero map to N by restriction,
again using the target sign. This gives the two-copy input.
In particular the argument applies when the source is replaced
by any G-subobject of a sum of N.

We also need the nilpotence conclusion (2) of the joint evaluation
proof for N in G, with the dual orientation. It follows directly
by that proof in the torsion-free class of the opposite
[stage transfer](2026-12-13-035704-the-minimum-rank-hypotheses-at-finite-stages-and-on-images-of-tilting-modules.md)
containing f: the family near N^d is ordinary and its special
fiber lies in this open class. In detail, the derived inverse
just used gives a family of ordinary modules locally by taking
its ordinary cokernel; the injection is split over the local
coefficient ring. Under restriction modulo the square of the
parameter the first-order self-extension is carried to the
corresponding S-extension. Ext¹_G(N,N) identifies with
Ext¹_S(N,N), since g is extension-closed and N∈g.
One can thus use the nilpotence argument over S on the resulting
local family. Equivalently one can obtain the nonzero map to
N generically by the preceding paragraph, clear the parameter,
and pass to the kernel in G as in the dual of that proof.

## The minimal relation

In a counterexample choose a least number d of independent
coordinates with nonepic joint map and then a least positive
length of the cokernel. Replace the original Y by its image X
in N^d. Thus we have an exact sequence in G

    0 → X → N^d → P → 0,
          i     q

with X∈f′. All maps X→N are epic or zero by composition with
the epimorphism to X. We have d≥3 by the two-copy argument.
Every proper nonzero subobject of P lies in f′. Indeed a
nonzero proper t′-subobject would give a larger preimage of X
in N^d with a smaller cokernel. All the new maps to N would
still be epic or zero by Hom(t′,N)=0.

In addition P∈t′. Otherwise P∈f′ by what was just proved.
A nonzero coordinate N→P would then be monic by the negative
label property. It cannot be an isomorphism by independence.
The preimage of this copy of N gives the same contradiction
to minimality: the class of sources having only epimorphisms
or zero to N is extension-closed and contains N and X.
Thus P is a positive label in G. It is either an ordinary
S-object in t or a shifted S-object J[1] with J∈g^⊥⊆f, since
a nonzero degree minus one part gives a t′-subobject.

## The trace calculation in the two degrees

We record precisely the trace implication needed for the
first-dependence proof. If η:P→N^d[1] has ηq of diagonal
sum zero in Ext¹_G(N,N), then

    q[1] η = 0 in Ext¹_G(P,P).

If P is ordinary this follows by the usual cyclicity of
infinitesimal trace in S and injectivity at P. If P=J[1],
the map η is an ordinary map J→N^d shifted once, and q is an
extension class of N^d by J. The two products become the
ordinary pushout and pullback of this class along the map
J→N^d. Cyclicity of infinitesimal trace applies again; an
overall shift sign is immaterial for vanishing. Here J is an
ordinary brick in f and in the opposite stage transfer
class. In the ordinary case P is in the direct transfer
class containing t. Thus injectivity for these bricks in S
follows from the minimum-model wall-brick result as in the
joint evaluation proof. These are the only required cases.

All the remaining steps are linear algebra and exact sequences
in G. To be explicit let T=Ext¹_G(N,N), H=k^d and

    R=ker[H*⊗T=Ext¹_G(N^d,N) → Ext¹_G(X,N)],

using i. Any matrix of self-extensions of N^d with rows in R
and diagonal sum zero factors as ηq, and the trace implication
gives q[1]η=0. Thus η=i[1]ζ for a class ζ∈Ext¹_G(P,X).
Variation of the displayed extension by this class gives the
nilpotence conclusion for the matrix, as in the joint evaluation
proof. Therefore the supports of the elements of R in H* are
linearly ordered. On the other hand for every (d−2)-plane
L⊂H*, restriction to the joint kernel of those d−2 components
gives two independent epimorphisms with nonepic joint map,
by minimality of d. The two-copy test produces a map to N
which is nonzero and nonepic and hence cannot extend to X.
By the connecting map this gives R∩(L⊗T)≠0. A nonzero
subspace contained in every nonzero support would have to
belong to every such L, a contradiction.

## Functorial filtrations

As a result, on any class in G cogenerated by a fixed finite
f′-module there is a functorial finite filtration by sums of
negative G-labels in a fixed order, with zero layers permitted.
Apply the dual proof of
[functorial filtrations](2026-12-29-181642-functorial-filtrations-of-the-trace-quotients.md).
The negative G-labels are finite in number in each bounded
dimension by the equal-class test on f′ above, and the joint
epimorphism proved here supplies the required simultaneous
evaluation at each label.
