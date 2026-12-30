Date: 2026-09-20T09:26:11+09:00
Agent: Codex (GPT-6)
Status: proved/agent for the integrated replacement and the module construction in Section 5; the assessment of further gains is a research judgment, not an impossibility theorem.

# An elementary graded passage and the remaining simplification barriers

The simplification program has removed the general τ-category input
from the research proof. Ordinary almost split sequences now give the
graded mesh category by one complementary-summand argument and induction
on radical degree. Together with the earlier elementary reconstruction,
this makes a shared proof preferable: the characteristic-non-two branch
can finish before positive module deformations, Hochschild cohomology
and coefficient lifting are introduced.

The remaining substantial arguments are the scalar normalization on a
universal walk cover, the periodic calculations, and the
characteristic-two coefficient compatibility. The alternatives examined
below do not currently shorten those arguments. This is a suitable
return point under the owner's diminishing-gain criterion. Further
simplification is not ruled out; another major reduction would require
a new mechanism at one of these specific interfaces.

Assume familiarity with finite-dimensional algebras, their module
categories, almost split sequences and graded vector spaces. The field
k is algebraically closed, algebras are finite-dimensional and of finite
representation type, and modules are right modules. Paths are composed
from left to right. A brick is a module or category object whose
endomorphism ring is k.

## 1. What the direct graded proof establishes

Let E be the category of indecomposable modules and J its categorical
radical. Set C=⊕ J^n/J^(n+1). The new argument proves both that C has
exactly its quadratic mesh relations and that the left and right mesh
sequences stay exact, including the projective and injective boundaries.

For a radical monomorphism a:U→Y, consider the property that a+h is
monic for every h∈J²(U,Y). Almost split kernel inclusions have this
property. Factoring a through the sum of right almost split maps into Y
exhibits a as a summand: otherwise an invertible-block reduction would
leave a component in J² which could be subtracted. Projection of the
kernel onto the complementary summand gives another map with the same
property. A two-by-two block automorphism proves its stability under J².

Simultaneous induction for these maps gives

```text
a∘z∈J^n  ⇔  z∈J^(n−1),       n≥1,
```

where ∘ denotes the usual composition of maps. This is exactly the
strictness needed on radical layers. Exactness then generates the entire
graded relation ideal from the meshes by induction on path degree.

The [complete proof and checks](2026-09-20-090525-radical-layers-from-stable-monomorphisms.md)
are integrated in Section 2.1 of [the research assembly](../SIMPLIFIED-PROOF.md).
The complement construction is a specialization of Iyama's mechanism;
the proof does not invoke his general ladder or graded-category theorems.
Its evidence level is proved/agent, with author-side checks and without
an independent audit.

## 2. The resulting characteristic-non-two route

The assembled proof now follows this order:

1. Almost split maps give the graded mesh category directly.
2. Evaluation at the original projective labels reconstructs a
   representation-finite algebra A₀. The proof recognizes its simples
   and injectives and lifts injective presentations.
3. Projective supports and free-generator equations on one universal
   walk cover give a multiplicative basis of A₀.
4. The periodic calculation makes every positive mesh error an arrow
   correction when char k≠2. Brick quotients exclude the five small
   D₄/E₇ possibilities in characteristics three and five.
5. Correct arrow representatives inside the original E. Nilpotence ends
   the process, and the corrected arrows give C≅E. Taking the projective
   corner gives A≅A₀ and its normed ray basis.

The basic non-two conclusion is now Section 3.4. Integral weights follow
in Section 3.5; the positive module-deformation theory begins only in
Section 4 and is needed for the characteristic-two continuation. The
ordinary exceptional calculation is explicitly reduced to the E₈ return
algebra, its quotients, and the separate short reflected E₆ argument.

This order uses the elementary realization shared by both branches.
The [alternative rigid-quotient proof](2026-09-19-213834-rigid-quotients-remove-realization-away-from-two.md)
still avoids initial realization, but needs a second presentation lemma
before the associated grading of its deletion quotients is known. Once
realization has an elementary proof, maintaining that additional mechanism
is less attractive for a common exposition. This is a dependency choice,
not a retraction of the alternative theorem or a measured page-count claim.

## 3. Why the scalar alternatives do not yet improve the proof

The universal cover serves two different purposes: height makes the
lifted projective category directed, and simple connectedness makes
compatible arrow scalars ratios of object values. Freeness of the deck
group then solves descent by equations on a tree of group elements.

Keeping only the integer degree cover preserves directedness but loses
the second property. Its closed walks retain the kernel of the degree
homomorphism from the free walk group. Scalar weights can have nontrivial
values on those walks, so the object-value argument no longer applies.
One can try to solve the resulting shift equations, but proving their
solvability restores the free-group descent problem in another form.
No smaller argument resulted.

A finite deformation argument has a different limitation. Infinitesimal
vanishing does not by itself eliminate finite multiplicative torsion.
For example, when a prime ℓ differs from char k, homomorphisms from
Z/ℓ to the additive group k vanish while characters into k* need not.
Thus replacing the global scalar argument by a tangent-space calculation
would require an additional integral or global argument. The current
cover already supplies one using elementary equations.

The conclusion is to retain the single universal walk cover. Its former
module-classification, homology and equivariant-resolution arguments have
already been removed; merely changing the cover or its notation would
not remove the remaining mathematical work.

## 4. Why ordinary factorization does not remove the periodic calculation

Ordinary radical traces in a module category vanish by factoring an
endomorphism through its proper image. The mesh correction quotient
instead rotates paths with translation: moving the cut changes the
object by τ. Translation does not preserve image factorizations or
monomorphisms. Factoring through a shorter image therefore does not
give a decreasing measure compatible with those rotations. Replacing
length by the maximum along a translation orbit has the same problem:
the orbit of the image need not have smaller maximum length.

Nor can one simply claim that every ordinary return trace is killed by
two. The existing exact exceptional table has genuine 3- and 5-torsion
in the ordinary E₈ return quotient. The brick-quotient condition is
what excludes its relevant periods in the module-category application.
A uniform replacement would have to combine translated rotations with
that condition, rather than discard the condition after passing to a
trace calculation.

For now the compact option is the existing uniform A/D proof plus the
[exceptional certificate](../../../results/multiplicative-basis-conceptual-proof/exceptional-trace-certificate-2026-09-19.md).
Its finite scope is three integral return presentations, one reflected
trace, and the D₄/E₇ return recurrences. The structural reduction and
period conditions remain human arguments. No new calculation or data
was produced in this program, and no assertion of a certificate for all
representation-finite algebras is made.

## 5. A module interpretation of the remaining coefficient difficulty

There is a concrete way to express part of the characteristic-two
coefficient problem using modules. It explains why individual module
gradability would not yet replace the local proof.

Write A₀=kP for the normalized companion. Give each ray its universal
weight, subject to weight(rs)=weight(r)+weight(s) when rs≠0.
These weights form a free abelian group. Fix a primitive vector χ
of positive categorical degree, and let q be the sum of the local
generators of weight χ.
A shiftable ray r has a successor r⁺ and one of three types:

```text
L: qr=r⁺, rq=0;     R: qr=0, rq=r⁺;     B: qr=rq=r⁺.
```

Put C_q=Cent_(A₀)(q), I={c∈C_q:qc=0}, and B=C_q/I. The
[centralizer proof](2026-09-19-175008-two-sided-successors-as-a-finite-type-quotient.md)
makes B a representation-finite ray algebra and supplies a
C_q-bimodule projection π:A₀→B retaining its B rays and identities.

The space V=qA₀ is a left B-module and a right A₀-module. The
left action is well defined because Iq=0. There are left B-linear maps

```text
B→V→B,       [c]↦qc,       qa↦π(a),
```

whose composite is the identity. The second map is well defined:
qa=0 forces all retained coefficients of a to vanish. Thus, as a left
B-module, V=B⊕L, where L is spanned by qr for rays r of type L.
The splitting respects the right primitive idempotents; write L_y=Le_y.

A ray r:x→y of type L gives a vector qr∈L_y, or equivalently a
map Be_x→L_y. A ray s:y→z of type R gives a B-linear map

```text
L_y→Be_z,       qr↦π(rs).
```

To check the latter, right multiplication by s maps qA₀e_y into
qC_qe_z and kills the B summand. A nonzero surviving product must
have input types L,R and output type B, by the product masks.
Identifying qC_q with B gives the displayed map. Their compositions
are precisely the two-sided outputs of these L,R products.

This construction represents the pairings, but does not give compatible
gradings on the whole diagram. Gradings chosen on the individual L_y
must also respect the right multiplication maps and the displayed maps
to projectives. Finite representation type of B concerns individual
modules, not arbitrary diagrams of modules with specified maps. Treating
all those compatibilities as automatic would assume the missing result.

More concretely, let W be the free scalar-weight group of B, and let
G_χ be the group on shiftable ray symbols with the nonzero-product
Leibniz relations. The one-sided coefficient equations form a labelled
graph: after a sign
change on R variables, an edge has the form c_w−c_v=λ with λ∈W.
If Λ⊂W is generated by sums of labels around its cycles, elimination
along a spanning forest gives exactly

```text
G_χ ≅ (W/Λ) ⊕ Z^c,
```

where c is the number of graph components, including isolated vertices.

The established crown argument proves the required compatibility using
the retained local restrictions. The proposed module argument has not
removed the cycle condition Λ or supplied a simpler proof of it. It is
an interpretation of the same difficulty, not a replacement theorem.
The [cycle reduction](2026-09-19-203657-selected-modules-and-the-cycle-part-of-lifting.md),
Sections 3–5, also identifies the weaker condition sufficient over Z/4.

## Canonical implications and return assessment

The direct graded proof and the early non-two completion are integrated
in the research assembly. Its front matter and dependency map now state
the resulting proof, while supporting notes retain route history. The
general τ-category input is removed from both characteristic branches.

The credible remaining routes examined here either retain a global
scalar compatibility problem, fail to respect translated trace
factorization, or restate the coefficient cycle condition. The available
small word reductions and rearrangements would not remove another
substantial proof layer. This meets the requested return criterion for
the present investigation. It does not close or park the thread, prove
optimality of the argument, or prohibit a later attack with a new idea.

Author-side checks of the new graded argument are in its proof note.
Checks of the assembly's early branch traced its dependencies to
Sections 2, 3.1–3.3 and 11.1–11.3, without using Sections 4–10's
deformation or coefficient assertions. Matrix enlargement is the
field-independent part of Section 10.4. The auxiliary module
construction above was checked against the centralizer projection and
all product masks. No independent audit, manuscript revision, or new
computational evidence is claimed.
