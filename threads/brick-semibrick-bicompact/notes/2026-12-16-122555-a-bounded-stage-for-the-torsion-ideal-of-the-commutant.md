# A bounded stage for the torsion ideal of the commutant

Date: 2026-12-16T12:25:55+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the minimum model of the
[uniform bound theorem](2026-12-15-232025-uniform-bounds-on-tensor-images-and-faithfulness-on-finite-diagrams.md)
over algebraically closed k. In contrast to the
[calculation for the interval quotient](2026-12-16-122000-commuting-left-and-right-endomorphisms-of-the-interval-quotient.md)
we use the **simple** target B⊂F and make no escape assumption.
In this note put

    M=F/B,       C=End_{Bᵒᵖ}(M),      E=End_B(M).

On a left B-module, write t for the torsion radical for the
large torsion class lim→ t as well as for the original class.

## Statements

C and E are mutual commutants and inverse limits of finite-dimensional
algebras, containing B and Bᵒᵖ respectively. The quotient C/B is a
nonzero right F-module. C preserves every left torsion submodule
of a finite power of M and acts compatibly with all B-maps among
such submodules. It preserves every A/B for A a stage in F.

The left torsion radical J=tC of the left B-module C is a
two-sided ideal in C. There is a **finite** stage A_r strictly
containing B with

    J M = A_r/B.                                                     (1)

In particular all elements of J have uniformly bounded rank on M.
Equivalently A_r/B is the sum of the images of the B-bimodule maps

    T⊗ₖD U → M,            T∈t,  U∈f,  U embeddable in (DF)^m,       (2)

where T,U are finite, D is k-duality and m is finite but unbounded.
In (2) the last condition means that U embeds into a left F-module,
or that U→F⊗_B U is monic.

For each a∈A_r there is a c∈C acting on M/(A_r/B) by left
multiplication by a. It can be chosen so that

    x ↦ ax+B − c(x+B)            from F to M                        (3)

takes values in A_r/B. The image of a in C modulo the ideal of
finite-rank operators is unique under the requirement that (3)
have finite rank. This gives an embedding of A_r into that quotient
over B. All statements have right analogues.

## The two actions without a first Tor assumption

As before we have M⊗_B F=0=F⊗_B M. Thus the two boundaries
Tor₁^B(M,M)→M are **surjective**. They agree up to sign by
the bar calculation in the interval quotient note, which uses
only the algebra structure and the inclusion of B. This suffices
for commutation by passing both actions through the same quotient
of Tor₁. The preservation, faithfulness and inverse limit
arguments there also apply unchanged. In particular the
commutation conclusion holds for any injective ring epimorphism
of k-algebras.

Right B-maps M→F vanish by the torsion signs, and right B-maps
F→B vanish by the core condition. Thus applying Hom_{Bᵒᵖ}(F,−)
to the short sequence for M gives

    C/B ≅ ker(Ext¹_{Bᵒᵖ}(F,B) → Ext¹_{Bᵒᵖ}(F,F)).                   (4)

Indeed Hom_{Bᵒᵖ}(F,M) consists of sums of maps induced by C
and left multiplications followed by the projection, by evaluating
at 1. The latter space comes from End_{Bᵒᵖ}(F) by fullness of
restriction, and the overlap consists exactly of B. This proves
(4), including stability under the right F-action. Nonvanishing
will follow from (1), since no nonzero left multiplication from B
has finite rank on M. Otherwise the corresponding right ideal
of F would be finite dimensional.

## The ideal and its support

Every finite left torsion submodule T of C is preserved by
left C-multiplication. Choose finitely many test vectors on
which evaluation embeds T into a finite power of M. Adjoin
any one further vector to the list. C preserves the evaluated
submodule in both cases, so the operator given by multiplying
a member of T on the left agrees on the extra vector with the
unique member of T prescribed by the original list. This proves
the assertion, and stability under right C-multiplication of the
sum J follows by left B-linearity.

For every m∈M the map T→M evaluating on m is left B-linear.
Now Hom_B(T,M) is finite dimensional by the inclusion into
Ext¹_B(T,B) since Hom_B(T,F)=0. Hence T M is finite dimensional.
Taking a basis of T, evaluation defines a right B-map from M
to a finite power of T M with image W. This is a finite right
quotient of F, thus W∈D f and D W embeds into DF. The original
action factors through a bimodule map T⊗ₖW→M. This proves one
inclusion in the description by (2).

Conversely, for U as in (2), D U is a quotient of a finite sum
of copies of F on the right by duality on a finite target. More
explicitly, the injection U→F⊗_B U allows all functionals on U to
be realized by maps F→D U evaluated at 1. An embedding in any
F-module gives this injection by adjunction, and a finite U
embedding there also embeds into finitely many copies of DF
by separating its elements with linear forms. In fact the images
of right B-maps M→D U already span D U. For any h:F→D U the
right F-ideal (ker h)F is all of F since it has finite codimension
and there are no nonzero finite-dimensional right F-modules.
Writing 1=Σ x_i y_i with x_i∈ker h, the maps z↦h(x_i z)
descend to M and their images span im h. Precomposing (2) with
these maps gives left B-maps T→C and proves the reverse inclusion.

For the uniform bound on (2), use the proof of the
[fixed-stage test](2026-12-15-232025-uniform-bounds-on-tensor-images-and-faithfulness-on-finite-diagrams.md#one-stage-for-all-modules-in-each-test).
The proof for embeddings into powers of F works verbatim for
embeddings into any left F-module. Indeed maps from B to such
a module extend across any stage by the action, and its shift
belongs to the large heart. The final cancellation uses only an
ordinary embedding. This gives one finite stage containing JM
modulo B. The space JM has both signs since it is the sum of
the images in (2). Its preimage is a subalgebra as the tensor
square over B of JM vanishes, so multiplication modulo the
preimage vanishes on its square. It is strictly larger than B
by the [elementary step](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md)
at B, whose second input is a negative label and embeds into F.
This proves (1).

## Lifts

For a∈A_r write a+B=Σ c_i(x_i+B) with c_i∈J. The map
h:F→M given by h(z)=Σ c_i(x_i z+B) is right B-linear with
image in A_r/B. Thus z↦az+B−h(z) descends to c as required.
The assertion about the quotient by finite rank follows by
composing the actions on F/A_r. Its injectivity follows from
the absence of nonzero finite-dimensional right ideals in F.

## Canonical implications

This identifies a finite part of the action of the commutant.
The bound is for tC, and does not by itself bound all finite-rank
operators in C or all tensor images with unrestricted inputs.
