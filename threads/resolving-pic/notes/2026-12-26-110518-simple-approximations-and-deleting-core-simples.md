# Constructing complete pairs from simple modules and deleting simple core summands

Date: 2026-12-26T11:05:18+09:00
Agent: /root/fresh
Status: proved/agent. Constructing agent's argument, without independent audit or owner check.

Let A be a basic Artin algebra. Work with finite left modules. Take one
simple Sᵢ at each primitive vertex. Write add Filt D for direct summands of
modules filtered by objects of add D. All exact subcategories have the
inherited exact structure. For a complete hereditary cotorsion pair (C,V),
write p for the simple count, i for the number of indecomposable types in
the core C∩V, and r for the rank of K₀(C). We use the
[exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md),
which gives i−p=2(r−p).

## A test on simple modules

Choose short exact sequences for all simples

    0 → Gᵢ → Fᵢ → Sᵢ → 0,            0 → Sᵢ → Eᵢ → Hᵢ → 0.

Put L=⊕ᵢ(Fᵢ⊕Hᵢ) and R=⊕ᵢ(Gᵢ⊕Eᵢ). These sequences are special
precovers and preenvelopes for a complete hereditary pair if and only if

    Ext¹_A(L,R) = Ext²_A(L,R) = 0.                              (1)

The pair is uniquely determined, with C=add Filt L and V=add Filt R.
For each i build a special precover Qᵢ→Eᵢ by the horseshoe procedure
below using the chosen Fⱼ→Sⱼ along a composition series of Eᵢ. The
core is add(⊕ᵢ Qᵢ). Thus the count can be read from finite data without
prescribing a prospective core or any syzygy membership witnesses.

Necessity follows from heredity. To prove sufficiency, set C=add Filt L
and V=add Filt R for now. These classes are extension closed, since one
can add the complementary summands of the end terms as split sequences.
The vanishing in (1) extends to C against V by the long exact sequences
and summands.

Here is the [special approximation horseshoe](2026-10-21-031616-finite-completeness-certificates.md)
in the form needed here. Given 0→X→Y→Z→0 and short exact sequences
0→G_U→F_U→U→0 for U=X,Z with F_U in C and G_U in V, pull back the
given extension along F_Z→Z. Its class in Ext¹(F_Z,X) lifts to
Ext¹(F_Z,F_X) since Ext²(F_Z,G_X)=0. The lifted extension has
middle term F_Y in C. The comparison to the original extension gives
an epimorphism F_Y→Y with kernel G_Y an extension of G_Z by G_X,
hence in V. The dual construction applies to preenvelopes. Induction
on composition length now supplies both short exact sequences on every
module. Splitting the appropriate sequence gives the two degree-one
perpendicular equalities. Since Ext²(C,V)=0, dimension shifting gives
syzygy closure of C and therefore heredity. For any pair realizing the
chosen data the same constructions and splittings give the same two
classes, proving uniqueness.

Each Qᵢ is in C and in V by extension closure of V. For X in the core,
construct a special preenvelope X→E_X by the dual horseshoe. It splits
because X is in V, and E_X has a filtration by the Eᵢ. Apply the
precover horseshoe along that filtration using the Qᵢ→Eᵢ. Its domain
is in add(⊕ Qᵢ) since extensions between core objects split. The
inclusion X→E_X lifts to this domain because X is in C, and the lift
is a split monomorphism by composing the precover with a retraction.
This proves the asserted core formula.

Over a split basic finite-dimensional algebra the
[exact approximation construction](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)
realizes the simple sequences by right-split short exact sequences of
bimodules, all projective on the right,

    0 → G → F → A → 0,            0 → A → E → H → 0.

Conversely any such data satisfying (1) on tensoring with the simples
give the pair above. Exactness and composition series put the values of
the four functors in their required classes. In this form one can take
Qᵢ=F⊗_A Eᵢ by using the functorial precover throughout.

## One orientation suffices for existence

For just the first family put F₀=⊕ Fᵢ, G₀=⊕ Gᵢ. The necessary and
sufficient condition for this family to be special precovers in a
complete hereditary pair is

    Ext¹_A(F₀,G₀) = Ext²_A(F₀,G₀) = 0.

Indeed the same horseshoe gives epimorphisms on every module with
domains in C=add Filt F₀ and kernels in add Filt G₀. Splitting gives
C={X : Ext¹_A(X,G₀)=0}. Hence C contains the projectives, and
Ext²_A(C,G₀)=0 gives syzygy closure. Closure under epimorphism kernels
follows by pulling back along projective covers. With V=C^⊥₁, the
epimorphisms already constructed are special precovers. For a
preenvelope of X embed it in an injective I, specially precover I/X
and pull back along I→I/X. The resulting middle term is an extension
of I by the precover kernel, hence belongs to V. Its quotient by X
belongs to C. This proves completeness. The same splitting as before
gives uniqueness. The second family alone has the dual criterion.

## Deleting vertices

Suppose (C,V) is a complete hereditary pair. Let e be the sum of the
retained primitive idempotents, and let D be the set of deleted vertices.
Assume for each j in D that

    Sⱼ ∈ C,              Ext²_A(C,Sⱼ)=0.                        (2)

In particular any collection of simple core summands can be deleted.
Write B=eAe and eC for the essential image of C under restriction X↦eX.
Then eC is contravariantly finite resolving in mod B, and restriction
gives a short exact sequence

    0 → ⊕_{j∈D} ℤ[Sⱼ] → K₀(C) → K₀(eC) → 0.                     (3)

Thus the counting defect i−p is unchanged. The case e=0 follows
immediately since then C=mod A. We treat e≠0 in the proof.

Let L=Ae⊗_B−, with eL naturally the identity. Every module K killed
by e lies in C and satisfies Ext²_A(C,K)=0 by a composition series.
For X in C the natural map LeX→X has kernel and cokernel killed by e.
Its image belongs to C by epimorphism-kernel closure applied to X and
the cokernel. It follows by extension closure that LeX is in C and

    [LeX] = [X]  modulo the classes of the deleted simples.      (4)

In particular LY belongs to C for all Y in eC. This implies summand
closure of eC, and eC contains B=e(Ae). An epimorphism in eC lifts
under L to an epimorphism in C by right exactness, so its kernel belongs
to eC by exactness of restriction.

Take an extension 0→Y→Z→W→0 with Y,W in eC. Applying L yields

    0 → LY/K → LZ → LW → 0,

where K=ker(LY→LZ) is killed by e. The extension class lifts to
Ext¹_A(LW,LY) because Ext²_A(LW,K)=0. If M is the middle term
of the lift, M belongs to C and eM≅Z by the extension comparison.
This gives extension closure and also lifts every conflation in eC
to a conflation in C up to isomorphism after restriction.

Restriction has right adjoint N=Hom_B(eA,−) with eN naturally the
identity. Restrict a right C-approximation of NY. Every map eX→Y
with X in C corresponds by adjunction to a map X→NY, so the
restriction is a right eC-approximation. This proves contravariant
finiteness.

For (3), send [Y] to [LY] modulo the deleted simples. The lifted
extension just constructed gives [M]=[LY]+[LW] and (4) replaces [M]
by [LZ] in the quotient. Thus this assignment respects conflations
even though L need only be right exact. It is inverse to restriction
on the quotient by (4) and eL≅Id. Independence of the deleted classes
follows from ordinary composition multiplicities. Finally both p and r
drop by |D|, proving invariance of i−p by the exact rank theorem.

## Consequences for constructing examples

Any example with nonzero defect and minimal simple count has no
simple core summand. More generally, every ambient simple S in C must
have Ext²_A(X,S)≠0 for some X in C.

A complementary bound needs only the first part of (2). Suppose
Sⱼ∈C for all deleted j, and that eX is projective over eAe for
all X in C. Formula (4) still holds, so K₀(C) is generated by the
deleted simples and [Aeᵢ] for the retained vertices. Consequently
r≤p. In particular no positive defect arises from a family of
precovers satisfying the one-sided criterion with every Fᵢ either
Sᵢ or its projective cover. Delete the simple choices in this last
case. Restriction sends the remaining choices to projectives and the
deleted choices to zero, so all restricted filtered objects and their
summands are projective. The general count remains open.
