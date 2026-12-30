# The equal-class test in a lower torsion interval

Date: 2026-12-16T03:24:36+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Let B be any finite-dimensional algebra over an algebraically closed
field. Write [X] for the ordinary composition class of a finite module,
T(X) for the torsion class it generates and K={}^⊥N for the modules
with no maps to a fixed finite module N. Allow N=0.

**Theorem.** The following conditions on K are equivalent.

1. If X∈K and Y is arbitrary with [X]=[Y]≠0 then Hom(X,Y)≠0.
2. T(X) is functorially finite for every X∈K.
3. Both T(X) and K∩{}^⊥Y are functorially finite for all X∈K and
   all finite Y.

In particular K itself is functorially finite. Also every semibrick
in K is finite and left finite in mod B.

**Minimum rank consequence.** Among such pairs (B,K) with infinitely
many bricks in K, choose one minimizing the number of simples of B.
Every brick in K has only finitely many orthogonal partners in K.
Thus this minimum and the
[minimum for the two model hypotheses](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)
agree, and the minimizing pairs are the same. The condition on the
field and the rank minimization may be imposed over any one fixed
algebraically closed field.

## Preliminaries

Call 1 the equal-class test. Condition 2 implies 1 by taking an
interior chamber weight for T(X). If Hom(X,Y)=0 the weight is
strictly positive on X and strictly negative on nonzero Y. The test
passes to every smaller torsion class. Thus to deduce 3 from 1 it
suffices to prove 2 and functorial finiteness of K, applying the
latter also with N⊕Y.

We use two consequences of the test from the
[cone and separation argument](2026-11-18-183353-arbitrary-targets-and-integral-weights-in-the-smaller-perpendicular-algebra.md#a-cone-with-integral-coverage).
Every integral weight nonpositive on all submodules of N is covered
by the two-term silting fan, since otherwise there are two different
stable bricks of the same vector in K at a common weight. For any
finite semibrick S in K there is an integral weight stabilizing all
of S and strictly negative on every nonzero submodule of N. The
separation argument uses the vanishing from S to the proper submodules
of members of S and to N. Every semibrick in K has independent
classes by applying 1 to disjoint positive sums, so it is finite.

We use that a torsion class is functorially finite exactly when it
is Fac P for a finite P, equivalently its torsion-free class is
Sub I for a finite I. In particular, a torsion class which is a
finite extension product of classes Fac Pᵢ is functorially finite.
Dually the same holds for a torsion-free class expressed as a
finite extension product of classes Sub Iᵢ. For clarity, Sub Iᵢ
has right approximations. To approximate Y, embed Y in a finite
injective J and pull its inclusion back along a map Iᵢ^m→J given
by a basis of Hom(Iᵢ,J). Any map into Y from a submodule of a
power of Iᵢ factors through this pullback by injectivity. Classes
with right approximations are closed under extension products,
by the [pullback construction](../../asai-bicompact/notes/2026-11-18-111145-projective-labels-and-mixed-maps-in-global-dimension-three.md).
Here A*B denotes extensions with subobject in A and quotient in B.

## Two passages to a corner

Take a basic algebra Γ, a nonempty list S of distinct ordinary
simples and the complementary idempotent e. The exact restriction
e to eΓe has fully faithful left and right adjoints L and R, with
eL=eR=1. Put C={}^⊥I for a finite Γ-module I and put
C'={}^⊥(eI). Then X∈C' precisely when LX∈C.

First suppose C satisfies 1 and S⊂C. Then C' satisfies 1. Indeed
if Hom(X,Y)=0 and [X]=[Y]≠0, then Hom(LX,RY)=0 and

    [LX]−[RY] = Σ cᵢ[Sᵢ].

Move positive terms to the right and add the missing negative terms
on the left. All new source summands belong to C. There is still
zero Hom by the adjunction vanishings Hom(LX,Sᵢ)=Hom(Sᵢ,RY)=0 and
disjointness of the added simple types. This contradicts 1 for C.
If C'=Fac P, then

    C∩{}^⊥S = Fac LP.

In fact, for Z on the left the counit LeZ→Z is epic, since its
cokernel is supported on S and Z has no such simple quotient.
Its kernel has a filtration by S, so LeZ∈C. Thus eZ∈C' and
right exactness of L gives the assertion. The other inclusion
follows from LP∈C and adjunction.

Second, without assuming S⊂C, if C satisfies 2 then C' satisfies 2.
Indeed for X∈C' write (LX)^⊥=Sub J. If Hom(X,Y)=0 then LY embeds
in a finite power of J by full faithfulness, so Y embeds in a
finite power of eJ. Conversely Hom(X,eJ)=0 by adjunction. Thus
X^⊥=Sub(eJ). This is the
[perpendicular transfer](2026-11-18-183353-arbitrary-targets-and-integral-weights-in-the-smaller-perpendicular-algebra.md#finitely-generated-torsion-classes-inside-k).

## Two torsion classes in finite hearts

For a functorially finite U⊆K use the finite tilted heart
H=U^⊥[1]*U, equivalent to a module category of the same rank.
Write its canonical sequence at Z as

    0 → V[1] → Z → W → 0,        V∈U^⊥, W∈U.

In the ordinary class group [Z]=[W]−[V], via the bounded-heart
isomorphism. Two consequences of 1 for K will be useful.

* The unshifted U taken oppositely in Hᵒᵖ is a functorially finite
  torsion class satisfying 1. Indeed U is torsion-free in H and
  embeds there into powers of the U-torsion radical of an ordinary
  injective cogenerator. The ordinary cokernel is in U. For X∈U,
  Hom_H(Z,X)=Hom_B(W,X), and equal heart classes give
  [W]=[X]+[V]. Use Hom_B(W,V)=0 and apply 1 with source W.
* The class J(K)=(K∩U^⊥)[1] in H is a left perpendicular to a
  finite object and satisfies 1. Take the perpendicular to the
  sum of N[1] and the preceding H-cogenerator of U. Vanishing to
  the latter forces W=0, and N∈U^⊥. For M[1]∈J(K) one has
  Hom_H(M[1],Z)=Hom_B(M,V). Equal classes give [M]+[W]=[V].
  Now apply 1 with source M⊕W.

In either assertion the Hom formula follows by the canonical
sequence and the vanishing of negative ordinary extensions.

## Induction, first part — finitely generated classes

Induct on the number of simples, starting in rank zero. Assume the
whole theorem on conditions 1–3 at smaller rank. For now assume 1
in the current rank. We prove 2 at this rank before proving
functorial finiteness of K.

Take a nonzero X∈K. The class T(X) is generated by a finite
semibrick S⊂K. Here is a direct argument. A nonzero D in T(X)
with all proper submodules in X^⊥ is a brick and a quotient of X,
since some map from X is nonzero and every such map is epic.
Every member of T(X) is filtered by such D, by taking a shortest
nonzero submodule in T(X) and passing to the quotient. At fixed
length the distinct D are orthogonal so there are only finitely
many by 1. Take for S the maximal types under the quotient order.
Any nonzero map between two D is epic, so S is a semibrick.

Choose an integral weight η stabilizing S with all nonzero
submodules of N strictly negative. It is covered. The class U
defined by nonnegative weight on all quotients is functorially
finite and contained in K. Each member A of S is simple in
H=U^⊥[1]*U. Indeed a subobject is unshifted, say W∈U. The map
W→A has kernel in U^⊥. If nonzero its image is all of A by
stability. Its kernel then has nonnegative weight, forcing it to
vanish since U^⊥ has strictly negative weights on nonzero objects.

Use the first corner passage in the opposite heart with C=Uᵒᵖ
and the simples S. By induction C' is functorially finite.
Consequently (U∩X^⊥)ᵒᵖ is functorially finite there by the
formula for Fac LP, since S^⊥=X^⊥ in mod B. Thus there is a finite
I∈U∩X^⊥ such that every member of U∩X^⊥ embeds into a power of I
in H. Such a monomorphism has ordinary kernel in U^⊥. It follows
that in mod B

    X^⊥ = U^⊥ * Sub I * U^⊥.

For the inclusion into the product first take the U-torsion
decomposition of a member of X^⊥, then use the kernel and image
of the indicated map on its torsion part. The reverse inclusion
is immediate. The product criterion proves 2.

## Induction, second part — a finite perpendicular

We may assume N≠0. Write f=K^⊥. Every nonzero E∈f whose proper
quotients belong to K embeds in N, since some map E→N is nonzero
and every such map is monic. Call these objects f-relative.
Their lengths are bounded by that of N, so the nonzero proper
quotients of all f-relative objects use only finitely many
ordinary vectors.

Choose a rational weight strictly positive on these quotient
vectors and strictly negative on all nonzero submodule vectors of N.
An obstruction to strict separation gives equal nonzero classes
by taking integral sums on either side, with zero Hom from the
quotient side in K, contradicting 1. Add a nonnegative multiple of
ordinary length until a nonzero submodule of N first attains value
zero. This gives a rational weight ξ, covered after scaling, with
the positive tests still strict. We allow ξ=0.

Put U=T_ξ, using strict positivity on all nonzero quotients.
Then U is functorially finite and U⊆K. Take a shortest nonzero
submodule S of N with ξ[S]=0. It is stable and is f-relative,
since its proper nonzero quotients belong to U. Moreover

    Hom_B(S,E)=0 for every f-relative E not isomorphic to S.

A nonzero map must be monic since E∈f. If proper, the quotient
E/S has strictly positive weight by construction, contradicting
ξ[E]≤0. This is the reason for the positive tests before moving
the weight.

In H=U^⊥[1]*U the object S[1] is simple. Indeed a nonzero quotient
is V[1] for V∈U^⊥. The ordinary map S→V has cokernel in U and
cannot be zero. Its image cannot be a proper quotient of S, so
the map is monic. Its cokernel has weight ξ[V]≤0 and is zero.

Delete S[1] in the algebra of H and use C=J(K). As 2 has already
been proved in this rank whenever 1 holds, it holds for C. The
second corner passage gives 2, hence 1, for C'. By induction write
C'=Fac P. We claim C=Fac LP.

For M[1]∈C the counit Le(M[1])→M[1] is epic, since M[1] has no
map to S[1]. Its kernel is filtered by S[1]. Ordinary cohomology
gives Le(M[1])=M'[1] for an extension

    0 → S' → M' → M → 0,                  S'∈Filt S.

In particular M'∈U^⊥. In fact M'∈K. Otherwise a nonzero f-quotient
has an f-relative quotient E, by taking a shortest nonzero
f-quotient. The map M'→E is nonzero on S' since M∈K, hence
Hom(S,E)≠0. This forces E≅S, impossible by
Hom_H(Le(M[1]),S[1])=0. Thus e(M[1])∈C' and the counit proves
the claim by right exactness of L.

Write LP=G[1]. A heart epimorphism G[1]^m→M[1] as above has
ordinary cokernel in U. The U-torsion decomposition now gives

    K = U * Fac G * U

in mod B. The product criterion proves functorial finiteness of K
and completes the induction.

## Orthogonal partners at minimum rank

Take any brick D∈K. Use U=T(D), now known to be functorially
finite. In H=U^⊥[1]*U the object D is simple. A nonzero heart
subobject is unshifted and gives an ordinary map W→D with kernel
in U^⊥. Since W∈T(D) there is a nonzero map D→W, and the composite
to D cannot vanish. Thus the heart subobject splits and is all of D.

Delete D in the algebra of H. The corner class C' for C=J(K)
satisfies 2 by the second passage. For every brick A in K
orthogonal to D, A[1]∈C and both its Hom and first Ext to D
vanish in H. Indeed the latter is Hom_B(A,D). Hence A[1] lies
in the image of L by the
[projective presentation criterion](../../brick-conjectures/notes/2026-09-29-062036-hom-perpendiculars-as-torsion-classes-in-smaller-algebras.md#an-elementary-corner-lemma).
Full faithfulness yields distinct bricks of C' for all such A.
Minimality gives the finiteness assertion. Conversely every pair
under the two model hypotheses satisfies 1 and is a finite
perpendicular. This proves the minimum rank comparison.
