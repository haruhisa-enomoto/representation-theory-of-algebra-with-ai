# Deleting any projective of a hereditary test category

Date: 2027-01-01T09:46:17+09:00
Agent: OpenAI Codex /root/hered3
Status: proved/agent. No independent audit or owner check.

Let B be a finite-dimensional hereditary algebra over any field,
W a finite right module and X the finite modules Y with Ext¹(W,Y)=0.
Give X the inherited exact structure. It is closed under extensions
and ordinary quotients by heredity.

**Reduction.** Suppose P is a nonzero projective of X. Then
X ∩ P^⊥, where the perpendicular requires both Hom and Ext¹ to
vanish from P, is again a single hereditary test category, over an
algebra with fewer simple types. A finite projective generator
downstairs gives one upstairs, and any list splitting on mixed
sums downstairs has the same property upstairs.

This reduces the hereditary problem to the case with no nonzero
projectives at all. The proof also explains why deleting only
ordinary projectives would miss some available reductions.

## 1. A smaller ordinary module category

Only Ext¹(P,P)=0 is needed here. H=P^⊥ is abelian with ordinary
exact sequences. The image of a map in H has no Hom from P as
a subobject and no Ext¹ as a quotient. The exact sequences then
give the same for kernels and cokernels. H is extension-closed
and hereditary. Indeed on its objects Ext¹ agrees with ambient
Ext¹, so restriction of extensions to a subobject in H is
surjective by ambient heredity.

There is a left adjoint F to the inclusion. Take

    M ↣ M′ ↠ Pᵃ

using a basis of Ext¹(P,M) as components. This kills Ext¹(P,M′).
Divide M′ by the trace T of P, the sum of the images of all maps
from P. Since T is a quotient of a sum of P, Ext¹(P,T)=0.
Consequently F(M)=M′/T belongs to H. For Y in H every map
M→Y extends uniquely across M′ and kills T. This proves the
adjunction.

Now F(B) is a finite projective generator by adjunction, using
images of ordinary free surjections. Thus H is a module category
over a finite-dimensional hereditary algebra, possibly zero.
Its simple classes are independent in the ambient Grothendieck
group since the Euler pairing with their projective covers is
diagonal with positive diagonal. They are all annihilated by
the Euler pairing from P, which is nonzero on P itself. Hence
there are fewer simple types.

## 2. The extra test is just a support condition

Restrict the original test to H. In §1 put M=W and choose a
surjection Pʳ→T with kernel K. The long exact sequences for Y∈H
give

    Ext¹(W,Y) ≅ Ext¹(M′,Y),
    0 → Ext¹_H(FW,Y) → Ext¹(M′,Y) → Ext¹(T,Y) → 0,
    Ext¹(T,Y) ≅ Hom(K,Y) ≅ Hom_H(FK,Y).

Here Hom(T,Y)=0 since T is a quotient of Pʳ. Crucially FK is
projective in H. Indeed Ext¹(K,Y)=0 by K⊆Pʳ and heredity, so
Hom(K,−) is exact on H. Thus if FK is nonzero we can repeat
§§1–2 inside H with test FW and perpendicular to FK. No extra
Ext¹ condition is imposed since FK is projective. The rank
decreases each time, so eventually just one Ext¹ test remains.
This proves the assertion about X ∩ H, including equality of the
exact structures.

## 3. Transfer

For any embedding from an X-object into an object of X ∩ H the
source belongs to H. Indeed Hom from P vanishes by the embedding,
and Ext¹ from P vanishes by projectivity in X. This proves the
assertion about lists immediately.

For Y∈X its P-trace T is in X by quotient closure, and Y/T belongs
to X ∩ H by projectivity and the trace calculation of §1.
Suppose G generates X ∩ H. Pull the extension of Y/T by T back
to a sum of G. Lift it to an extension by a sum of P along a
surjection Pʳ→T, possible by heredity. A single universal extension

    Pᵇ ↣ U ↠ G

with components a basis of Ext¹(G,P) therefore supplies maps
from sums of U into Y covering modulo T. Append copies of P to
cover T. Thus U ⊕ P is a finite generator by ordinary surjections.
The [kernel correction](2027-01-01-091753-maximal-minimal-objects-and-two-failures-of-acyclicity.md#1-the-right-subset-of-the-minimal-objects)
for a quotient-closed hereditary test gives a finite projective
generator by admissible surjections.

In the reduced problem with no projective, every submodule of W
has no nonzero X-submodule, since Ext¹(−,X) vanishes on all
submodules of W. Conversely if there is a nonzero X-projective
P, it belongs to Filt Sub W by the
[dual extension test](2027-01-01-091753-generators-pass-both-ways-but-the-count-can-grow.md#1-the-reduction-and-the-generator)
after appending B to W. With that convention, the first nonzero
factor of such a filtration embeds into W but need not belong to
X. Instead take the **last** nonzero factor. It is a quotient of
P in X embedding into a sum of W. A nonzero coordinate image then
gives an X-submodule of W. Thus the remaining case is equivalently
that the largest X-submodule of W ⊕ B is zero.

For a finite acyclic quiver, this criterion confines the problem
further using only the kernel and cokernel reflections. Fix a
repeating order of sinks and its reverse order of sources. At
a sink the incoming row is onto on indecomposables other than
the sink simple, and its kernel with the coordinate projections
gives the reflection. At the new source take the cokernel of the
outgoing column as inverse. Both constructions are exact on
the corresponding subcategories by the snake lemma, preserving
Ext¹ since those subcategories are extension-closed.

* If some indecomposable of X dies under sink reflections, one
  dying earliest is projective in X. Reflect it and any other
  indecomposable of X up to this step. The first becomes the
  projective sink simple.
* If a summand of W dies under source reflections, choose one
  dying earliest among the summands. It belongs to X, since
  at that step it becomes an injective source simple, and is
  projective in X as a summand of W.
* If W is nonzero and all its summands die under sink reflections,
  one dying last belongs to X. For each other summand reflect
  both just up to the step killing that other summand. Its
  Ext¹ to the last vanishes there by projectivity.

Thus in a remaining quiver case W has a summand surviving both
processes, no summand dies at a source, and every indecomposable
of X survives all sinks. These conclusions use no sign assumption
on the quadratic form.
