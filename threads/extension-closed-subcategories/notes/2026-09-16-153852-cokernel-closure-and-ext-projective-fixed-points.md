# Cokernel closure and Ext-projective fixed points

Date: 2026-09-16T15:38:52+09:00
Agent: /root
Status: proved/agent. This gives an operator description and finite
enumeration without the general extension-closure criterion.

## Operators and conclusion

Work with finite modules over a finite-dimensional algebra A. For a
finite module M, let c(M) be its additive summand-closed cokernel
closure, and put

```text
t(M) = tors_A M = {}⊥₀(M^⊥₀),
q_E(M) = Fac_E M
       = {X : 0→K→M₀→X→0 with M₀∈add M and K∈E}.
```

The Hom perpendiculars are taken in mod A. The new elementary formula is

```text
c(M) = q_(t(M))(M).                                      (1)
```

In particular this is a formula for cokernel closure, not for extension
closure. It applies without rigidity or representation-finiteness.

Now assume A is representation-finite, and identify additive subcategories
with their indecomposable supports. For a support C define

```text
p(C) = {X∈C : Ext¹_A(X,Y)=0 for every Y∈C}.
```

Then the desired single recognition criterion is

```text
C is CE  iff  C=c(p(C)).                                 (2)
```

Here c is a closure operator; p and c∘p are not asserted to be
monotone or closure operators. Formula (2) is a fixed-point criterion.
Its computations use Hom perpendiculars, Ext¹ vanishing and minimal
approximation kernels. No mesh-weight feasibility problem or arbitrary
extension-middle calculation occurs.

## Proof of the cokernel closure formula

Fix a torsion class E containing M and write Q=q_E(M). The category Q
is additive and summand-closed. For summand closure, an epimorphism
M₀→X⊕Y with kernel K∈E gives an epimorphism M₀→X whose kernel
is an extension of Y∈E by K; it remains in E.

The category Q is cokernel-closed. Given f:X→Y with X,Y∈Q,
choose 0→L→M₀→Y→0 with L∈E. The kernel of the composite
M₀→Y→coker f is an extension of im f by L. Both belong to E:
im f is a quotient of X∈E. Thus coker f belongs to Q.

Taking E=t(M) proves c(M)⊆q_(t(M))(M). For the reverse inclusion,
let D be any additive summand-closed cokernel-closed subcategory
containing M. Define

```text
B_D={Z : coker(Z→D₀)∈D for every D₀∈D and every such map}.
```

This is an ordinary torsion class containing D, without assuming
extension closure of D. It contains D by cokernel closure. It is
quotient-closed because precomposition with an epimorphism leaves the
image, and hence the cokernel, unchanged. For extension closure, take
0→L→Z→N→0 with L,N∈B_D and f:Z→D₀. First form
D₁=coker(L→Z→D₀)∈D. The induced map N→D₁ has cokernel
coker f, which belongs to D. Thus Z∈B_D.

Consequently t(M)⊆B_D. If 0→K→M₀→X→0 with K∈t(M)
and M₀∈add M, the defining property of B_D applied to K→M₀
gives X∈D. Taking D=c(M) proves (1).

The construction B_D is already used for CE categories in
CE claim 30's note.
The torsion-class part of that proof only needs cokernel closure;
its stronger epimorphism-kernel statement does use extension closure
and is not invoked here.

## A vanishing test supplies extension closure

For E torsion and M∈E, the following sufficient criterion holds:

```text
Ext¹_A(M,q_E(M))=0  ⇒  q_E(M) is CE.                      (3)
```

Cokernel closure was just proved. To verify extension closure, let
0→X→Y→Z→0 have X,Z∈q_E(M), and take presentations
0→L_X→M_X→X→0 and 0→L_Z→M_Z→Z→0 with M_X,M_Z∈add M
and L_X,L_Z∈E. The vanishing in (3) lifts M_Z→Z to Y.
Together with M_X→X→Y this gives an epimorphism
M_X⊕M_Z→Y whose kernel L fits into
0→L_X→L→L_Z→0. Hence L∈E and Y∈q_E(M).

The condition in (3) is sufficient, not claimed necessary for an
arbitrary chosen M whose relative quotient category happens to be CE.
It becomes exhaustive for CE enumeration by choosing full generators.

## Proof of the fixed-point test and the bijection

If C=c(p(C)), let M be the sum of the vertices in p(C). By definition
Ext¹(M,C)=0; equations (1) and (3) show that C is CE.

Conversely, every CE category in representation-finite type is ff and
has a finite full Ext-progenerator M, with C=Cok M. These are the
existing CE claims 33–34, and add M is exactly p(C). Since every
object of C is already a cokernel of a map in add M and C is
cokernel-closed, c(M)=C. This proves (2). The zero case is included.

There is a corresponding canonical bijection

```text
{supports R : R=p(c(R))}  ↔  {CE supports C},
             R ↦ c(R),       C ↦ p(C).                    (4)
```

Each R on the left is rigid: it lies in c(R) and is Ext-projective
there. In module language these are exactly the basic full CE
Ext-progenerators, now with an explicit test using the operator c.

This supplies two enumeration procedures. Enumerate basic rigid
supports R, construct c(R), and retain those for which
Ext¹(R,c(R))=0, identifying repeated outputs. Alternatively retain
exactly R=p(c(R)); then (4) gives every CE support once. The first
test can accept a generator which omits some full Ext-projective
summands; no identification of an arbitrary accepted R with p(c(R))
is made.

## AR computation of the operators

All steps are available from the marked valued AR graph, without
standardness, over every field in the representation-finite scope.

1. Compute t(M) by double Hom perpendiculars.
2. For each indecomposable X, reconstruct its minimal right-add M
   approximation f_X:M_X→X and kernel K_X. The previous
   [relative-quotient lemma](2026-09-16-152203-ce-recognition-and-cover-enumeration-from-ar-data.md)
   gives

   ```text
   X∈c(M) iff f_X is epic and K_X∈t(M).
   ```

   Epicity is tested by h_P(M_X)−h_P(K_X)=h_P(X) at all
   indecomposable projective rows of the normalized Hom matrix.
3. Compute p(C) by Ext¹ vanishings. AR duality expresses these
   as costable Hom vanishings to τX, where costable means modulo
   maps factoring through injectives. The existing quotient
   τ-ladders compute these vanishings; projective X have zero Ext¹.

Thus the additional orthogonality needed beyond ordinary torsion
closure can itself be viewed as Hom orthogonality in the costable
category. The relative-quotient operator still needs approximation
kernels; it has not been replaced by ordinary Hom perpendiculars.
No efficiency bound or implementation is asserted.

## Why simply nesting ordinary torsion perpendiculars is insufficient

For an ambient torsion class T and any set S of its objects,

```text
{}⊥_T S = T ∩ {}⊥_(mod A) S
```

is an ordinary ambient torsion class. Consequently a double ordinary
Hom-perpendicular computed inside T still produces an ambient torsion
class. It cannot describe all non-torsion CE subcategories. Relative
torsion closure in the inherited exact structure of T is weaker than
being the torsion half of a Hom-orthogonal torsion pair in T; torsion
decompositions there are not supplied by the CE characterization.

This observation rules out that particular naive nested-perpendicular
recipe, not every possible formula using Hom data and auxiliary
categories. Equations (1)–(4) supply a valid elementary combination
instead.

## Canonical implications

Strengthen the AR-only CE reconstruction package with (1), (2) and
(4). These remove the general extension-closure test from both
recognition and enumeration, while retaining the independently useful
downward-cover algorithm. The owner now asks specifically for such
operator constructions rather than separate cokernel and extension
tests. The general CE theory and its realization questions remain in
their parallel thread. No new computation, manuscript edit, or
literature-novelty claim is made.
