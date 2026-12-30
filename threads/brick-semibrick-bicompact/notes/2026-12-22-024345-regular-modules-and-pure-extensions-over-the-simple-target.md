# Regular modules and pure extensions over the simple target

Date: 2026-12-22T02:43:45+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

In this note B is the finite-dimensional algebra of the
[minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over an algebraically closed field k, with the indicated strict
cut (t,f), H the large HRS heart, 𝒯=Gen t, ℱ=t^⊥ and F the
simple operator algebra. No global E-finiteness of B or escape
of the original interval simples is assumed.

Use the term regular module as in D. J. Fieldhouse,
[Regular rings and modules](https://doi.org/10.1017/S144678870000923X),
J. Austral. Math. Soc. 13 (1972), 477–491, p. 477. It means a
module all of whose submodules are pure. Compare Wisbauer,
Foundations of Module and Ring Theory, §37.1–3 with the ambient
category all modules (local derivative lines 15810–15914).
This terminology is independent of regular components of an
Auslander–Reiten quiver. We use Reg F for this full category of
left modules. Put κ=|k|^{ℵ₀}.

## The comparison

1. The algebra obtained from the action on **one** simple
   G[1] of H by the [pointed module construction](2026-12-22-023544-uniform-detection-and-algebras-of-operators-on-infinite-semibricks.md)
   at B is F itself, canonically over B.
2. F-Mod restricts to a definable subcategory of B-Mod, and
   purity of F-sequences is equivalent to purity on restriction.
   Restriction preserves pure-injective envelopes and induces
   isomorphisms on all pure extension groups.
3. Under restriction Reg F is exactly the category C of M∈ℱ
   such that all subquotients of M[1] in H are shifts and all
   short exact sequences on these subquotients are pure as
   ordinary module sequences. It is hereditary Grothendieck,
   and

       Ext¹_C(M,N) = PExt¹_F(M,N) = PExt¹_B(M,N).

   The [projectivity dichotomy](2026-12-22-024052-projective-objects-in-the-category-with-pure-heart-subquotients.md) applies verbatim,
   with C in its module category case precisely when F is von
   Neumann regular. Thus if F is not regular, every nonzero
   source and nonzero countably dimensional target in C have at
   least κ independent pure first extensions. For all countably
   dimensional sources and targets in C with target nonzero
   the dimension is zero for projective sources and κ otherwise.
4. F is von Neumann regular iff the countable product of copies
   of **one** simple F-module is regular. In that case F-Mod
   restricted to B is minimal nonzero definable, and every
   coherent functor on B-modules is either zero on all sufficiently
   long labels or has dimension at least a fixed positive multiple
   of the dimension on all sufficiently long labels of either sign.

## One simple and restriction

Recall the [simple correspondence](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md)
and [closure under subobjects and quotients](2026-12-12-235028-subobjects-quotients-and-two-lengths-in-the-tilted-heart.md).
Every simple is a shifted simple F-module. For such a G,
faithfulness gives an embedding F→∏_{g∈G} G by evaluation,
and this is still monic on shifting, since the F-cokernel
belongs to ℱ. Also F/B∈𝒯. Thus F is exactly the preimage of
the torsion radical modulo the copy of B in this product.
The algebra structure is determined by right multiplications
as in the pointed construction. Equivalently it is obtained
by the uniquely solvable finite systems there since the
finite annihilator of G is t. For this last equality use that
every nonzero finite module in f has a nonzero map to G by
the simple correspondence, then take the f-quotient.

Let S range over the finite stages of F containing B, with
S/B∈t. The restriction image of F-Mod consists precisely of
the modules Y satisfying

    Hom_B(S,Y) → Hom_B(B,Y)   bijective for every S.           (1)

For necessity use the given action and Y∈ℱ. For sufficiency
take the compatible maps out of all S to obtain the unique
map out of F at each prescribed value on 1. Precomposing with
right multiplications gives associativity and the original
B-action on restriction. Each condition in (1) is the vanishing
of two coherent functors, proving definability.

A pure F-sequence stays pure by filtered colimits of split
sequences. For reflection tensor it over B with right F-modules
and use the tensor identification over F by ring epimorphy.
A pure-injective F-module remains pure-injective over B by
the finite solvability criterion for systems of linear equations.
Indeed a system with B-coefficients is a system over F. Thus
a pure-injective envelope over F stays one by full faithfulness
and left minimality. Pure-injective resolutions now compute the
same pure Ext on both sides.

## Recognizing all of C

If M∈C and b:V[1]→M[1] is epic from the shift of a finite
submodule, any nonzero composite into M[1] from an object of
the small heart can be detected on a simple after passing to
a sufficiently large finite stage. Here one may allow b to be
arbitrary. We spell out the special case needed for (1).

For m∈M take a B-map B→M with value m on 1 and a fixed S.
The map B[1]→S[1] is epic in the small heart since S/B∈t.
Write K for the kernel. If the composite K→B[1]→M[1] is
nonzero, its image is N[1] with N⊆M pure and N[1] finitely
generated. Take a simple quotient J[1] of N[1]. The map
K→N[1] factors through U[1] for a finite U⊆N. In a sufficiently
large finite V⊆M containing U and m the two factorizations
of K→M[1] agree at V[1], by finite presentation of K.
By purity there is a B-map V→N fixing U. Lift V→M/N to M
and subtract the lift from the inclusion. Composing with N→J
gives a map V→J for which K→B[1]→V[1]→J[1] is nonzero.
This contradicts (1) for J. We have proved extension to S
for M, with uniqueness by M∈ℱ. Thus every M∈C belongs to F-Mod.

Now all H-subobjects and quotients come from F-modules,
and purity is reflected. If every submodule is pure, the
induced inclusions in all subquotients are pure by the
tensor test on nested submodules and by pushout. This proves
C=Reg F. The [closure and heredity argument](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md#closure)
applies. To specify its hypotheses here, regular modules are
closed under subobjects, quotients, sums, direct limits and
pure extensions by §37.1 cited above or that argument in
ordinary modules. Cyclic regular modules give a generating
set and have at most countable dimension over k. Filter by
such modules, applying the telescope to the restricted Hom
functor over the finite-dimensional B. Its projective
dimension is at most one, also after transfinite extensions.
Between these restricted functors all extensions are pure
extensions, which stay in Reg F by (1) and purity, or the
pure Ext comparison. Thus the degree-two Yoneda products
vanish in Reg F as in the cited proof. This proves 3 up to
projectivity.

## Projectives

Here is a direct proof for this model. If M is nonzero finitely
generated in Reg F, it is so over F by submodule closure.
Present it as an increasing list of relations on finitely many
generators, with finite initial presentations M_i surjecting
onto M. Such a sequence suffices by countable dimension of F.
For every nonzero countably dimensional N∈Reg F the spaces
Hom_F(M_i,N) decrease. The telescope of finitely presented
modules computes pure Ext, exactly as in the projectivity
dichotomy. Failure of stabilization gives κ independent classes.

If they stabilize, every map M_i→N factors through M for some
i. Every map M_i→F does so too, since maps F→N separate
elements by simplicity of F. By [the generator theorem for F](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md#consequences)
a finite sum of M_i maps onto F, so a finite sum of M does as
well. Its quotient F is regular as a module. This implies von
Neumann regularity of the ring. For example Fx⊆F is pure
with finitely presented quotient, hence split. Conversely
over a von Neumann regular ring every module is flat, so
Reg F is the whole module category. In the stabilization
argument every map M_i→M_i also factors through M in that
case if one knows all maps to N do and M_i is projective.
Indeed M_i then embeds as a summand of a finite free module.
Thus M≅M_i is projective.

The internal finite presentation, heredity reduction and
countable-source parts of the dichotomy now follow by the
same proofs, using these finite presentations in the telescope.
Also F embeds as a module in a countable product of copies
of one simple G by faithfulness and countable dimension of G.
Thus regularity of that product implies regularity of F.

## Finite tests under regularity of F

Let E be a coherent functor on left B-modules, given by a
finite presentation by Hom functors from finite modules.
On F-modules it is obtained from the corresponding presentation
after induction of the two sources to F. If F is regular these
sources are finite projectives and the map between them splits
into an isomorphism and zero maps. Thus E there is naturally
the image of an idempotent matrix on a finite power of the
underlying module. This is zero on all F-modules or nonzero
on every nonzero one by simplicity. This proves minimality
since definable subcategories are given by coherent vanishings.

All the splittings just used hold on extending scalars from B
to one sufficiently late finite stage S. Indeed choose finite
presentations of both sources over B. Present the map using
lifts on generators. Projective splittings of the presented
modules over F amount to choices of generalized inverses for
the relation matrices. After those are chosen, split the map
on the resulting summands by another generalized inverse.
The finitely many matrices and their identities are defined
at S. Consequently E on **all** S-modules is represented by
the same idempotent matrix, using induction to S. If the matrix
is nonzero, a finite sum of left and right multiples of its
entries gives 1 over F. Enlarge S to include all witnesses.
Thus on a finite S-module X the rank of the idempotent is at
least dimₖ X divided by the number of terms in that expression.
Every sufficiently long label has an action of S, proving 4.
