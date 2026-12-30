Date: 2026-09-20T09:43:29+09:00
Agent: Codex (GPT-6), direct mathematical audit in the existing session
Status: no invalidating error or unresolved mathematical gap found in the replacement package at the scope below; claims remain proved/agent

# Correctness audit of the elementary replacement arguments

## Conclusion and scope

The new graded reconstruction, scalar normalization, integral weights,
finite deformation arguments, and dimension induction fit together. I found
no invalidating error in these replacements or in their use by the assembled
proof. The non-two conclusion can be reached before positive module lifting
and Hochschild comparison. The characteristic-two continuation can dispense
with layered ray lifting by the stated simultaneous induction.

There is one local clarification needed when the assembly is turned into a
standalone manuscript: its short explanation of graded indecomposable
classification must start from an ungraded direct-sum decomposition, not
assume that a graded indecomposable is already ungraded indecomposable.
The supporting proof supplies the valid argument, reproduced below. This
does not leave a gap in the proof package.

This is a direct mathematical audit, without subagents. It is not an isolated
review, owner verification, formal verification, or an exposition verdict.
No live TeX or mathematical proof text was changed. The record assumes the
reader knows finite-dimensional algebras, almost split sequences, graded
modules, and elementary homological algebra. Fields in the basis argument
are algebraically closed; modules are right modules.

The audited assembly is the September 20, 09:22:40 version at repository
HEAD `71d7b6a49`, with SHA-256
`81e56b8296e67beaad8e771258c7d255e2348ef6f35199760406695dc6222780`.
A copy was frozen in session scratch before the audit. The delta was taken
against the September 19 audit checkpoint `687928b7c`.

The [previous audit](2026-09-19-210800-correctness-audit-of-the-simplified-proof.md)
continues to provide its stated checks of the retained local, crown,
modulo-four and calculation arguments. This audit checks the new proofs
directly and revisits their interfaces with that retained material. It does
not claim a second recursive derivation of every old local exclusion, every
unbounded A/D calculation, or every stronger theorem in the claim catalog.
Superseded extension-closure and double-dual reconstruction proofs are not
inputs to the current route and were not separately recertified.

## Checked replacements

| Argument | Supporting proof and outcome |
|---|---|
| Graded meshes and both boundaries | [Radical layers](2026-09-20-090525-radical-layers-from-stable-monomorphisms.md), §§1–3: complement construction and simultaneous induction are valid. |
| Initial module-category reconstruction | [Socles and injective presentations](2026-09-20-082415-graded-realization-from-socles-and-injective-presentations.md), §§1–3: full faithfulness precedes recognition of injectives and density. |
| Finite type and selected modules on the cover | [Finite projection](2026-09-20-071836-scalar-normalization-without-covering-density.md), §§1–4: the nonabelian degree calculation and evaluation blocks are valid. |
| Scalar normalization | [Projective supports](2026-09-19-221013-scalar-normalization-by-projective-supports-and-free-generators.md), §§1–4, with the selected-module replacement: basis extension, automorphisms and free-generator descent are valid. |
| Integral and fine weights | [Object values](2026-09-19-222513-integral-weights-and-mesh-gradings-from-object-values.md), §§2–5: freeness, deck coinvariants and weight extension are valid with the new induction order. |
| Finite and polynomial flatness | [Finite flatness](2026-09-19-230622-finite-flatness-and-mesh-normal-forms.md), §§1–3: truncation, the matrix comparison, generic-fibre argument and Artinian length comparison are valid. |
| Normal forms and stronger rigidity | [Arrow corrections](2026-09-20-084339-direct-arrow-normalization-and-almost-split-vanishing.md), §§1–3: the known-grading and unknown-grading applications are correctly distinguished. |
| Extension vanishing | The same note, §4: the almost split factorization and the stronger bound on degrees are valid. The assembly needs only the weaker nonnegative-degree assertion. |
| Removal of early ray comparison | [Dimension induction](2026-09-20-080250-dimension-induction-removes-layered-ray-comparison.md), §§1–4: both dimension drops and final ray preservation are valid. |
| Early non-two conclusion | Assembly §3.4 and the changed calculation scope in §11: no later characteristic-two assertion is needed. The [alternative rigid-quotient route](2026-09-19-213834-rigid-quotients-remove-realization-away-from-two.md) also has a valid new presentation argument, conditional on the retained periodic calculations. |

## Detailed mathematical checks

### 1. Radical layers and reconstruction

For a radical monomorphism a stable under J² perturbations, a factorization
through the right almost split map is split monic: after invertible-block
elimination, any remaining source summand contributes only a J² component
to a and could be subtracted, contradicting stability. This argument works
with repeated indecomposable summands.

In the complement step, the kernel inclusion i=(b,c) is radical. Writing
h=q i with q radical and using the displayed block automorphism changes
its first component to b+h. The second component of the transformed map
onto the original target differs from a by J² and is still monic. Hence
b+h is monic. This proves precisely the property required for simultaneous
induction, without assuming stability of the isomorphism class of a.

The induction gives a⁻¹Jⁿ=Jⁿ⁻¹. I checked the signs in the kernel vector
(v,u−z), the use of c in J, degree one of the graded sequence, and the
projective boundary where the right map is already monic. Duality gives
the injective boundary. Splitting a relation by its final arrows then
proves generation of the entire graded ideal by meshes; this step uses
the strict sequence, not merely the vanishing of quadratic mesh values.

For reconstruction, the right mesh resolutions imply gl.dim Γ≤2. The
opposite sequences imply Hom(T,Γ)=Ext¹(T,Γ)=0 when Te=0. Applying those
vanishings to the kernel and cokernel of (Me)⊗eΓ→M proves full faithfulness
on projectives without presupposing realization.

The simple labels give all simples of eΓe. Full faithfulness identifies
the socle of each evaluated injective label. Its essential simple socle
gives an embedding into the specified injective module; only then are equal
dimensions used to conclude it is an isomorphism. Finally the kernel of a
map between Γ-projectives is a second syzygy and hence projective. Applying
the exact functor (-)e to a lifted injective presentation proves density.
There is no circular appeal to abelianness of the graded category.

### 2. The scalar argument and integral consequences

Homogeneous transfer uses cancellation, not commutativity, in the deck
group. Projection onto degree g_i⁻¹g_j is a bimodule retraction, and the
induction–restriction splitting proves finite representation type even
with repeated object labels. It is not asserted to be an algebra retraction.

Evaluation on the lifted projectives is fully faithful: a downstairs Hom
decomposes into deck components; components of different degree land in
different lifted projective blocks. A map preserving those blocks has only
the identity component. This proves exactly the selected-family assertion
used later and does not require essential surjectivity on the cover.

In the finite-poset lemma, two upper-support components in the same old
component really give infinitely many nonisomorphic fixed-dimension
representations, by comparing the two scalar equations at the removed
vertex. For a thin projective support, its faithful quotient has nonzero
compositions wherever the corresponding one-dimensional actions compose,
so it is an incidence category. The poset lemma therefore applies.

Extremal-vertex extension both normalizes the new products and splits the
restriction of scalar-weight groups. A finite convex exhaustion supplies
compatible bases; the scalar group is an actual product of copies of k*,
and is divisible. Its action on a finite set of module classes has finite
abelian divisible image, which is trivial. This is the reason each selected
module is invariant; no algebraic-group action or module-gradability
theorem has been assumed.

Height makes the whole Hom between the endpoints of an arrow concentrated
in degree one. Thus the induced automorphism scales the actual arrow,
not just its radical class. Mesh relations give compatible weights on the
walk triangles, and simple connectedness gives object ratios. The final
equations f(gx)=a_g(x)f(x) are consistent because a free group's orbit graph
is a Cayley tree. Direct substitution verifies the direction of the basis
rescaling and deck invariance.

The integral argument first proves a split free presentation for U(L).
Only after this does it use k*-characters to show that the kernel of
U(L)→Z^(objects) is zero. This order is necessary: characters alone would
not detect arbitrary p-torsion in characteristic p. A nonzero coordinate
of a free group is detected over every infinite field, including an
algebraic closure of a finite field.

The explicit inverse verifies the deck-coinvariant formula
W(P)=Z^(n−1)⊕Π_ab. Extending object values with a fixed deck homomorphism
gives simultaneous mesh weights; the minus sign on projective objects
accounts for the opposite category. The residual paths wind once around
their distinct periodic circles, so their characters are primitive and
independent. The one-period displacement is a retained calculation input.

### 3. Finite deformations, normalization and Ext

The cutoff N+1 matters: C→gr B proves m^N B=0 before the first-arrow
presentation is used. Each additional cutoff relation then has zero suffix,
and contributes no extra nonzero relation column. The contextual-relations
argument proves exactness at the arrow term. From ZH=I and ZH_B=I+K one
gets H_B=H+HK≥H, while the graded surjection gives the reverse bound.
This proves flatness and the zero left kernel.

For polynomial coefficients the chosen path list spans by finite reduction
without denominators. Its independence over the fraction field kills every
polynomial relation. The Artinian version is a separate length argument:
m^N B⊆nB gives m^(eN)B=0, and Nakayama plus equal lengths gives freeness.
It neither treats Z/4 as an F₂-algebra nor asserts finite global dimension
over Z/4.

Arrow corrections inside a category with known associated grading remove
the current mesh errors; all new cross terms occur in higher degrees.
The corrected arrows generate every filtration step, so the resulting
surjection is strict and the associated-graded identity proves it is an
isomorphism. For the stronger rigidity assertion without known associated
grading, the final ideal-generation lemma is essential: independence of
the quadratic rows gives I∩m³=mI+Im, and nilpotence applies Nakayama on
both sides. The five forbidden quotient applications retain their nonempty
mesh rows and do not assume that object deletion commutes with grading.

The Ext¹ proof uses a factorization through the right almost split map.
Its map on kernels has degree −d−2 and hence is zero in the claimed range;
the induced section would contradict nonsplitting. For higher Ext, minimal
graded covers increase each normalized syzygy shift by at least two.
Dimension shifting therefore gives vanishing for d>−2n. The main assembly
only needs d≥0 and can use the weaker shift estimate.

### 4. Dimension induction and final recovery

The current companion's scalar group W(P) is established directly, without
using the original ray multiplication. Freeness for a different ray algebra
is not applied at the current dimension.

For the centralizer quotient, a highest nonzero power of q belongs to its
annihilator ideal. Thus the quotient has strictly smaller dimension; if
q=0 the quotient is zero. Its finite type and its displayed ray table are
established before applying induction. For the cubic quotient, the preceding
endpoint-return argument gives a nonzero cube, so this quotient is also
strictly smaller. The retained geometric truncation proof gives its surviving
ray table without the removed layered argument. Induction and scalar
normalization identify it with its own companion, justifying the local
companion-scope application. The surviving local character maps to the old
primitive character and is therefore primitive itself.

For the final family, unchanged endpoint actions alone would not suffice.
The stronger check is present: r n is proper for n in the middle radical,
and every correction vanishes with a proper input. Thus (r n)s and the
outside endpoint actions are unchanged. The entire middle-radical subspace
defining the ray product is preserved. Each changed zero-pair value lies
inside that subspace. This proves ray preservation for every scalar fibre.

The normal-form maps are filtered; the same-support comparison rescales
arrows. Consequently their associated map fixes each one-dimensional
homogeneous projective line, up to scalar. Recovery therefore gives the
specified initial-form ray bijection, not merely an abstract bijection.
It transfers W(P) to W(ray(A)) and closes the simultaneous induction.

The modulo-four construction still identifies its selected projective corner
with SP. The new Artinian flatness theorem is not substituted for that
identification. Its comparison, Bockstein and indicator arguments retain
their earlier hypotheses under the new weight construction.

## Local clarification for integration

Assembly §4, immediately before §4.1, compresses the graded classification
into decomposing an ungraded isomorphism. To avoid assuming the conclusion,
use the complete argument already in the arrow-normalization note, §4:

Let X be graded indecomposable. Decompose its underlying module as a sum
of the normalized M_i, with inclusion and projection maps. Taking their
homogeneous parts expresses id_X as a finite sum of degree-zero composites
through shifts of individual M_i. End_gr(X) is local, so one composite is
invertible. It exhibits X as a graded direct summand of a shift of one M_i.
The latter is ungraded indecomposable, so this summand is the whole module.

This supplies the needed classification before the syzygy argument. It is
an expansion of supplied evidence, not a new theorem or an unresolved
obstruction. The assembly's audit header also needs a current-scope pointer;
the old audit alone did not cover these replacements.

## Retained calculations and verification boundary

The new ordinary exceptional shortcut is valid: the quotient maps
R₅→R₄→R₃ preserve the commutator and arm-power subspaces. The two extra
E₈ generators contain x⁴ and vanish in both smaller targets. The twisted
E₆ calculation is still separate. Odd-primary traces in characteristics
three and five still require the brick-deletion exclusions.

The periodic reduction, uniform A/D identities, exceptional word reductions,
and retained local factorization exclusions remain mathematical inputs.
Their hypotheses and changed uses were checked; they were not all recomputed.
The crown proof, modulo-four proof, live manuscript sources, and exceptional
verifier have no changes since the previous audit checkpoint. The certificate
hash is still
`9f3fd27f82fda84523f396856384e5a7e014705eb7550dae06a1560e3ffbcb6d`.
Its successful replay belongs to the previous audit; no new replay or new
computational certificate is claimed here. No data files were produced.

## Canonical implications

The elementary replacement package now has this direct correctness audit in
addition to its author's checks. Claims remain proved/agent. The current
research proof is suitable for manuscript integration at that evidence level,
with the local graded-classification expansion above. This audit supplies no
new exposition verdict and does not alter the live TeX or owner direction.
