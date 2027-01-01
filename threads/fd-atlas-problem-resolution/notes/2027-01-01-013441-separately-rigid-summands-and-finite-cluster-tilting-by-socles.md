# Two terms with separately rigid summands and finite cluster tilting by socles

Date: 2027-01-01T01:34:41+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

Use the hypotheses and notation of the [individual criterion](2027-01-01-010703-individual-rigid-presentations-and-cluster-tilting.md).
In particular T is a Hom-finite Krull–Schmidt triangulated category with
D Ext¹(X,Y)≅Ext¹(Y,WX) for a triangle autoequivalence W. For a collection
S we write add S for closure under finite sums and summands. In this note
R denotes the additive closure of the **union** of all finite W-stable
rigid subcategories. It need not itself be rigid. If W² fixes all
isomorphism classes, R consists of all sums of individually rigid
indecomposables: for a rigid X we have Ext¹(X,WX)=0 by the duality, and
applying W gives Ext¹(WX,X)=0 as well.

## No compatibility required between the presenting summands

**Theorem.** Assume T has at most countably many indecomposable
isomorphism classes and W has finite orbits on them. T has a 2-cluster
tilting subcategory if and only if every object is a **summand** of
an object in R*R[1]. It is enough to test indecomposables. No pairwise
compatibility between any of the summands used in this test is needed.
One may equivalently use R*R since R is closed under shifts.

Necessity follows from the individual criterion. For sufficiency take
any nonrigid X≅WX. By the hypothesis and finite sums, write X as a
summand of M in a triangle

    U → M → V → U[1],         U,V∈R,

with inclusion i and retraction r. Choose a nonzero e:X→X[1].
If er is nonzero upon restriction to U, then there is a nonzero
map U→X[1] which is the pullback of e along a map U→X. At least
one indecomposable summand of U gives such a map. For a finite
W-stable rigid P containing this summand, the duality identifies a
nonzero dual composition through P[1] from X to WX[1]. Indeed
the dual map to pullback by f:U₀→X is postcomposition by Wf[1]
on Ext¹(X,WU₀). Since WX≅X this gives the required nonzero
self-extension through P[1].

Otherwise er factors through V by exactness, so e=eri itself
factors through V. Again at least one indecomposable summand gives
a nonzero composition, and belongs to P[1] for some finite W-stable
rigid P. In both cases the single-extension test in the individual
criterion applies. This proves the theorem.

For example let Γ be a finite-dimensional selfinjective algebra
over a countable field for which W² fixes the objects of its stable
category, with W given by the stable Serre functor followed by [−2].
This includes symmetric Γ with all stable periods dividing six.
Then Γ has a 2-cluster tilting subcategory precisely if every finite
module is a summand of a module E admitting an exact sequence

    0 → U → E → V → 0

with all indecomposable summands of U and V separately rigid.
Indeed a triangle in the stable module category comes from such a
short exact sequence up to isomorphism. Stable summands lift after
adding finite projective summands, which are rigid and can be added
by split exact sequences.

## A finite construction under a condition on the simples

Here the field is arbitrary. Suppose Γ is finite-dimensional
selfinjective. Assume W on the stable category permutes the
nonprojective simple modules up to stable isomorphism, and each
orbit of such simples is internally rigid. When W is the identity
this last assumption just means that there are no loops at the
corresponding vertices. No rigidity between distinct orbits is
required. Let l denote the Loewy length of Γ.

**Theorem.** There exists a finite 2-cluster tilting object T.
Every rigid object has at most as many distinct nonprojective
indecomposable summands as T, so every 2-cluster tilting subcategory
is of finite type.

Work in the stable category. Run through the simple orbits, repeating
the list l times. For each orbit P take the quotient of the current
module X by the sum of its simple submodules belonging to that orbit.
The inclusion of this sum is a right add P-approximation even before
passing to the stable category. It gives a triangle

    P₀ → X → Y → P₀[1],       P₀∈add P,     Hom(P,Y)=0,

by rigidity of the orbit. Projective simples may be discarded, or
included as separate one-term orbits trivial in the stable category.
In one run through all the simples, the original socle maps to zero
in the final quotient, since an image of a simple submodule at any
stage is simple or zero. Hence l runs give zero for **every** input,
with the same finite list of approximating subcategories.

Now reverse the list, starting with the zero category C. At the next
reverse step replace each indecomposable C in the current category
by C'' in a triangle

    P^C → C'' → C → P^C[1]

given by a minimal left add P[1]-approximation, and also take all
objects in add P. The additive closure R' of the result is finite,
W-stable and rigid by the universal extension calculation in the
individual criterion, §Reduction of an individual tester. The same
proof shows that **every** preceding X lies in R'*R'[1] whenever
its quotient Y lies in C*C[1]. There is no choice depending on Y in
this step.

The final finite W-stable rigid subcategory thus gives presentations
for all objects. As in the individual criterion this makes it
2-cluster tilting, and the inclusion of the projectives lifts it to
finite modules. Finally the [two-term presilting argument](2026-11-26-090416-infinite-tubular-precluster-tilting-and-completions.md#why-no-finite-addition-completes-p)
bounds the number of distinct indecomposable summands in any rigid
object of the stable category by the number in this finite cluster
tilting object.

More generally the reverse construction works in any T with the
displayed duality if a fixed finite sequence of right approximations
by finite W-stable rigid subcategories reduces **every** input to
zero by taking cones. The simple-orbit hypothesis supplies such a
sequence directly from the Loewy filtration.

## A finite detection test

Suppose W has finite orbits, with **no countability assumption**
on T. These are equivalent.

1. T has a finite 2-cluster tilting object.
2. For some finite list of W-stable rigid subcategories Pᵢ, each
   finite, every X≅WX with Ext¹(X,X)≠0 admits a nonzero
   self-extension factoring through one of the Pᵢ.
3. For some finite list of indecomposables in R, every object of T
   is a summand of an object in add M * add M[1], where M is the
   sum of the list.

Clearly 1 implies 3 by approximation triangles. The proof of the first
theorem gives 3 implies 2 by retaining the finitely many W-orbits
of the listed summands and their shifts.

For 2 implies 1, the induction on the dimension of self-extensions
in the individual criterion produces a rigid presentation for each
object. The countability assumption there is only used afterward,
to handle infinitely many reservations. Make just the finitely many
reservations needed to obtain a single finite W-stable rigid C
presenting all the summands in the Pᵢ at once.

Take any X with Ext¹(X,C)=0=Ext¹(C,X). Every map X→P with P in
a Pᵢ factors through C, by applying Hom(X,−) to a presentation
triangle C₁→C₀→P→C₁[1]. Thus every self-extension of X
factoring through a Pᵢ vanishes. The same argument applies to the
finite direct sum X' of the W-orbits of the summands of X. By 2,
X' is rigid. In particular the two-sided first perpendicular Z of
C is rigid, by applying this argument also to direct sums.

For X in Z take a triangle X→C₀→Y→X[1] from a left approximation.
Then Ext¹(Y,C)=0 by approximation and rigidity, and Ext¹(C,Y)=0
by the duality and W-stability. Thus Y belongs to Z and the last
map vanishes by rigidity of Z. This makes X a summand of C₀.
Therefore Z=C. The two perpendiculars coincide by duality, and C
is finite so has both approximations, proving 1.

In particular, in the countable case with W² fixing isomorphism
classes, a counterexample to Iyama's finite-type question in such a
stable category can be sought by two separate tests. One must show
that every object is a summand of an extension of sums of
individually rigid objects, and that no finite list of such objects
suffices. Arbitrarily large mutually rigid families guarantee the
second condition by the presilting bound.
