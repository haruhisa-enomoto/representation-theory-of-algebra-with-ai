# The two perpendicular equalities can persist over every scalar extension

Date: 2027-01-01T06:03:26+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional self-injective algebra over a
perfect field k. Suppose that 2-cluster tilting exists for
finite modules and that all rigid indecomposables have finite
orbits under W=τ₂ in the stable category. This includes the
infinite examples of Claim 107 over all their algebraic
extensions of the prime fields.

**Theorem.** One can choose a 2-cluster tilting subcategory
C over k such that over **every field extension** K/k,

    C_K = {X | Ext¹(C_K,X)=0} = {X | Ext¹(X,C_K)=0}.             (1)

One can also prescribe any finite W-stable rigid reservation
in the stable category. In the space of maximal W-stable rigid
sets of labels, the choices giving 2-cluster tilting at the
base and (1) everywhere form a dense countable intersection
of open sets. If k is algebraically closed one may require
in addition that C_K be 2-cluster tilting wherever A_K admits
any 2-cluster tilting subcategory.

When no finite 2-cluster tilting object exists, there are
continuum many simultaneous choices in each nonempty open
subset, even up to finite changes and k-linear equivalence.
For the algebras of [Claim 107](2027-01-01-023742-symmetric-algebras-with-infinite-two-cluster-tilting-over-precisely-the-algebraic-extensions.md)
this gives 2-cluster tilting over the base, but over every
transcendental extension both approximations fail while
both equalities persist.

We use the [individual presentation and completion
criterion](2027-01-01-055738-individual-rigid-presentations-over-arbitrary-fields-and-simultaneous-completions.md). As there,
use finite modules, viewing stable subcategories as containing
all projectives when lifted. Write P_K for closure of extensions
of scalars under finite sums and summands.

## Detecting new modules by old objects

Let P=add P₀ be a fixed finite W-stable rigid reservation,
including the projectives, and Z_P its common Ext¹
perpendicular. Over any extension the two perpendiculars
of P_K still agree by stable duality and W-stability after
base change.

**Lemma.** If X is in Z_{P_K} outside P_K, then some
finite Y∈Z_P has a map Y_K→X not factoring through P_K.

Suppose otherwise. Any finite k-module V over A admits an
exact sequence

    0 → Q → Y → V → 0,        Q∈P,       Y∈Z_P.

Take a universal extension, with the connecting map from
Hom(Q,P₀) onto Ext¹(V,P₀), using a basis, and use rigidity
and duality. More relevantly for maps *out of* V, the dual
universal sequence gives

    0 → V → Y′ → Q′ → 0,      Q′∈P,      Y′∈Z_P.

All maps V_K→X extend over Y′_K since Ext¹(Q′_K,X)=0,
so all factor through P_K. By induction adjunction this
implies that all maps V→Res X factor through P. Indeed any
map V_K→(P₀)_K is a finite K-linear combination of extensions
of k-maps, and the scalars can be moved onto the maps to X.

Put E=End_A(P₀). Then Hom_A(P₀,Res X) is a flat right E-module.
One detailed explanation is that Res X is the filtered colimit
of maps from members of P. Their category over Res X is filtered.
Use sums for pairs of objects. To equalize a pair of parallel
maps take the cokernel of their difference, then factor its
map to Res X through a member of P. The colimit maps onto
Res X because A∈P, and every element in the kernel is killed
at a later stage by the same cokernel argument.

Applying Hom from P₀ therefore gives a filtered colimit of
projectives. Write H=Hom_{A_K}((P₀)_K,X), the same module
over E but finite over E_K. With J=rad E, flatness gives

    Tor₁^{E_K}(H,(E/J)_K) = Tor₁^E(H,E/J) = 0,

using the extended resolution of the second argument.
Since k is perfect, E/J is separable and rad E_K=J_K.
Consequently H is projective by minimal resolution. This
implies X∈P_K by evaluation on the summand A_K, a
contradiction. This proves the lemma. Compare the analogous
Tor argument in [the filtered colimit test](../../auslander-questions/notes/2026-09-11-234508-countable-approximation-categories-and-geometric-limits.md#finite-modules-over-extension-fields-in-a-filtered-colimit-closure).

## A finite enlargement

Suppose X is an arbitrary finite module over A_K. Starting
with P, either X belongs to P_K or we can enlarge P by
finitely many W-orbits over k, preserving rigidity and
ensuring that some member of the extended reservation
has nonzero first Ext to X. Only X∈Z_{P_K} needs proof.

Use the lemma to get a Y giving a nonzero map to X after
scalar extension and passage to the reduction Z_{P_K}/[P_K].
Over k, complete P to a 2-cluster tilting subcategory C
by the individual criterion. The image of C in the
triangulated reduction Z_P/[P] is 2-cluster tilting.
For this reduction and the compatibility of extensions
see [the reduction argument](2027-01-01-030542-infinite-families-equal-to-both-higher-perpendiculars-over-every-field.md#reductions).
Write Σ for suspension in the reduction.

In that reduction Y has a triangle

    C₁ → C₀ → Y → Σ C₁

with Cᵢ from C. The triangle persists in the reduction
over K. Indeed the inherited exact structures are respected
and approximation sequences defining suspension stay
approximation sequences, by flatness and the definition
of P_K. Thus either (C₀)_K or (Σ C₁)_K maps nontrivially
to X in the reduction. Call the corresponding object
over k D. Then the first Ext from (ΣD)_K to X is nonzero.
The object ΣD belongs to a W-stable rigid subcategory of
the reduction, namely ΣC or Σ²C. Suspension commutes with
W up to isomorphism because W preserves P. Lifting back,
P and representatives of ΣD together with their W-orbits
are jointly rigid, since first extensions in the reduction
are the original ones. The rigid orbit assumption gives
a finite enlargement. This proves the assertion.

## All extensions at once

Suppose first k countable. Work with the W-orbits of
indecomposables which are internally rigid. For each
ordinary finite tester over k require a presentation
by the selected labels, as in the individual criterion.
For each finite tester X over a fixed algebraic closure
of k(t₁,t₂,…) require either membership in the extended
reservation or a nonzero first Ext from it. Each condition
is enforced by adding finitely many labels to any given
finite compatible reservation. Use the completion theorem
for the first list and the finite enlargement for the
second. All are open conditions in the space of maximal
sets and are dense by protecting finite absences with
witnesses of incompatibility, as in the preceding note.

Successive enlargement through both lists gives a
2-cluster tilting subcategory at the base and (1) over
that algebraic closure, using W-duality for the other
perpendicular. This gives (1) everywhere. Matrices for
each X descend to a finitely generated subextension,
which embeds in the chosen algebraic closure. Membership
in the extended additive closure reflects to that subfield
by the linear factorization test on the identity. The Ext
tests are likewise preserved and reflected on each object.
Thus the countable conditions are also necessary for
simultaneous success. When k is algebraically closed, add
the countable list from the preceding note to obtain
approximations wherever they are possible.

If k is uncountable it already has infinite transcendence
degree over the prime field. By [the scalar extension
theorem](2027-01-01-055415-cluster-tilting-coherence-and-arbitrary-field-extensions.md) every
2-cluster tilting subcategory ascends to every extension.
To see the countable intersection assertion even over an
uncountable perfect k, descend A and the rigid labels to a
countable perfect subfield F of infinite transcendence degree.
Here are details when k is not algebraically closed.

The rigid classes form a countable set by open orbits
over the algebraic closure and reflection of isomorphism.
Take F containing coefficients for representatives of all
of them, as well as structure constants for A, and close
under p-th roots in positive characteristic. There are no
extra rigid labels over F. An indecomposable over F that
is rigid and splits over k would already split over F,
since the summands over k are rigid with models over F.
An isomorphism descends by the determinant criterion
since F is infinite. Rigidity, compatibility and W agree
on those labels. Every 2-cluster tilting subcategory
now reflects to F and conversely ascends, proving the
claim.

Finally suppose no finite 2-cluster tilting object exists.
After any finite reservation a completion has infinitely
many cyclic orbits. By [independent changes on cycles](2027-01-01-054055-independent-changes-on-infinitely-many-higher-auslander-reiten-orbits.md)
there are at least two such completions, differing on
some label outside the reservation. Since both sets are
maximal one can add two incompatible labels, one on each
branch. Interleave this splitting with the countable list
of requirements to obtain continuum many simultaneous
solutions. For uncountable k use the same construction over F.
The argument on equivalence and finite changes in the linked
note applies to this family as well.
