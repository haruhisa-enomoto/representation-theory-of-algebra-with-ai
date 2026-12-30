Date: 2026-10-04T18:01:19+09:00
Agent: Codex, direct review of the audit findings and manuscript
Status: bounded audit of an audit; mathematical deductions below are proved/agent, not owner-checked

# Assessment of the full proof audit of the conceptual multiplicative-basis paper

The October 4 audit is a useful revision inventory, but **I would not use its
wording or proposed repairs verbatim as the source of truth**. Most objections
are well founded. Some identify actual false statements or references; some
describe correct arguments whose presentation needs expansion; several
overstate what is missing or mistake an implicit standing restriction for a
false assertion. Two proposed repairs need additional justification of their
own.

My assessment is **locally repairable findings, with corrections to the audit**.
The findings examined here do not establish a failure of the main
multiplicative-basis theorem. They also do not warrant certifying the present
manuscript as containing no false statements or no omitted arguments.
In particular, the source-extension lemma really has a wrong kernel count
under the ordinary meaning of support. Calling all ten ranges `SOUND` while
saying that no `ERROR` occurred is inconsistent with the audit's own definition
of `ERROR` as a false statement or invalid step. A repairable false statement
remains a false statement.

**All reported compression findings remain revision requirements.** An
auditor's need to reconstruct a step is evidence about the reader's burden.
Where an argument is partly present, the appropriate response is to make its
dependencies and transitions explicit. Mathematical recoverability does not
dispose of the exposition finding.

## Scope, sources, and conventions

The starting knowledge is representation theory of finite-dimensional
algebras, Auslander–Reiten sequences, graded modules, and basic Hochschild
deformation theory. The paper works with right modules and left-to-right path
composition, over an algebraically closed field unless a statement explicitly
has wider scope.

The object being assessed is the
[full proof audit](2026-10-04-171640-full-paper-proof-audit.md), including the
findings in all ten underlying reports, PA1–PA10. The manuscript is
Multiplicative bases and deformations of representation-finite algebras
at `b72bcb5b6`. Its 6914-line flattened reading copy has SHA-256
`12916153ac50eeabcb803e6549b554af84a61b499bef76bd63ba9248782d221d`.
That hash was checked, and the live TeX files had no difference from the
audited version at inspection. Source locators below refer to that version.

This review checks the objections and their proposed repairs against the
manuscript, including the definitions and proofs they use. It is not a second
line-by-line proof audit of every unflagged argument. The auditors' numerical
sweeps were not rerun, their programs were not certified, and literature
attributions were not independently checked. Their computation claims retain
their reported finite scope. For the coefficient-normalization issue only,
the existing [separate proof note](2026-10-04-090945-mesh-coefficients-normalize-to-one.md)
was also consulted; the argument is explained below rather than treated as
something already in the paper.

Here `A₀ = kP` is the normalized graded projective algebra, `P` its ray
category, and `C` its realized graded category of indecomposable modules.
The categorical degree is denoted `deg_J`. The lattice `L` records all
integer ray weights; `ℓ(r)` is the weight of a ray `r`. A character `χ ∈ L`
is positive when `χ(deg_J) > 0`, and primitive when it is not a proper
integer multiple. The residual characters are `χ_i`. The map `D_m` is the
linear change in mesh relations caused by arrow corrections of degree `m`.

The dispositions below mean:

- **Accept:** the auditor identifies a real correction or explanation to add.
- **Qualify:** retain the revision, but change its mathematical diagnosis or
  repair as specified.
- **No error established:** the cited statement is correct in context; retain
  the useful clarification without reporting it as false.

## Corrections that matter most for revision

### 1. The kernel-count objection is correct; its summarized counterexample is not

**PA2-1 — `scalar-normalization.tex:276–316`.** The kernel of the restriction
of scalar weights is indexed by connected components of the incidence
category obtained after annihilating the action on `M = rad T(s,−)` and
discarding zero-support objects. It need not be indexed by connected
components of the full subcategory on the support vertices.

The raw auditor gives the appropriate example: three objects `s,y,z`, arrows
`α:s→y`, `β:y→z`, **and `γ:s→z`**, with relation `αβ=0`.
There are no other nonidentity products. This is a directed thin category.
It is representation-finite: its radical-square-zero separated quiver has
the nonisolated path `y⁻—s⁺—z⁻—y⁺`, of type A₄. Splitting a module into top
and radical reduces it to representations of this path, which decompose into
interval representations, together with simple summands.

The full support of `M` is `{y,z}` and is connected by `β`, but `β` acts by
zero on `M`. The resulting incidence category has two isolated objects.
Weights on `α,β,γ` are independent, so restriction to the category on `y,z`
has kernel `(k*)²`, not `k*`.

The audit summary instead writes only `k(s→y→z)/(αβ)`. **That abbreviated
example does not refute the statement**: without `γ`, `M(z)=0`, so its support
has just one object. Preserve the third arrow in any correction record.

Recommended manuscript change: index the kernel by the components of the
category `R` constructed in the proof. The downstream scalar-normalization
argument uses only that the kernel is a product of copies of `k*`, and the
later additive argument already refers to the support poset. This repairs the
lemma without changing those conclusions.

### 2. Linearity of the Hochschild comparison is a real proof obligation

**PA4-1 — `weights-and-parameters.tex:262–312`.** The proof constructs a
map `Ψ` from positive second Hochschild cohomology to a mesh-derivative
cokernel, and shows that an element mapping to zero is zero. To obtain the
claimed dimension bounds, the paper must establish that this is a linear
map. For an arbitrary set map, a trivial zero fibre does not even establish
injectivity. The auditor is correct about this logical distinction.

A suitable repair fixes linear right inverses on the images of the relevant
bar differentials, separately in each degree and weight. The first-order
module-action equation is linear in the algebra cocycle `μ`; after choosing
its solution linearly, each arrow-lifting equation is also linear in `μ`.
In a composition of two lifted arrows, terms containing two first-order
corrections vanish because `ε²=0`. The resulting mesh-error tuple is therefore
linear in `μ`. Transport along `1+εf` deals with changing `μ` by a coboundary.
Changing the chosen arrow lifts changes the tuple by `D_{q+1}`. These are
distinct verifications and should both appear.

The square-zero extension and Hom-freeness explanations should be supplied
at the same point. For `R=k[ε]/(ε²)`, lift a basis `f_i` of the original
module Hom space to maps `F_i` between the free lifted modules. A module map
with zero reduction is a matrix `εH`; the reduction of `H` is an original
module map and can be expressed in the `f_i`. This proves spanning. A
relation among the `F_i` first has all coefficients divisible by `ε`;
viewing it in the ambient free matrix module then makes the remaining
coefficients zero by independence of the `f_i`. Merely saying “reduce twice”
without this matrix argument would leave the crucial freeness step unclear.

Give `ε` internal degree `−q` and weight `−χ`. The corrections then give
`z_v ∈ C_{q+2}(τv,v)` of the asserted relative weight. The vanishing used
here splits into weight components. The paper already mentions square-zero
extensions at the end of `positive-deformations.tex`; the problem is an
insufficiently explicit application, not complete absence of that idea.

### 3. The modulo-four comparison needs a separate additivity argument

**PA6-8 — `integral-deformations.tex:111–157`.** The same distinction applies
to `Ψ₄`. The auditor correctly observes that the application to the
Bockstein map only needs the zero-fibre implication, together with coefficient
compatibility. Nevertheless the lemma states a natural injection on
cohomology and should justify that statement fully.

The suggested repair “transport along `1+εg`” proves invariance under a
coboundary. **It does not, by itself, prove additivity.** Also, one should
not copy the field-level argument by assuming that arbitrary surjections of
modules over `O=Z/4` have linear sections.

There is a direct repair. For two cocycles `μ,ν`, choose first-order action
and arrow corrections for each. The equations at first order are linear
over `O`, so the sums are permissible corrections for `μ+ν`; their mesh
errors are the sums of the two error tuples. Multiplying the corrections
by a scalar in `O` proves scalar compatibility. Choice-independence and
coboundary transport then give an `O`-linear map on cohomology. This needs
no simultaneous splitting over `O`. The zero-fibre argument now establishes
injectivity.

### 4. The changes of coefficient ring should be explicit, with their exact scope

**PA3-1, PA7-2, PA9-1.** These are substantive exposition findings.

For the general lifting proposition (`positive-deformations.tex:169–251`),
retain its stated split-semisimple degree-zero algebra `S`. Lift `S` through
the nilpotent ideal, using matrix units when `S` has matrix blocks. Then
split the algebra filtration as `S`-bimodules and the module filtrations as
right `S`-modules. These splittings exist because split semisimple `S` is
separable. They put the higher corrections in the relative normalized bar
complex actually used in the proof. Orthogonal vertex idempotents alone
explain only the special case `S=k^n`; restricting the theorem to that case
is unnecessary.

For the polynomial comparison (`deformation-refinements.tex:321–352`), the
paper already says to choose weightwise linear splittings and tensor them
with `K=k[t_i]`. Thus the auditor's phrase “only asserted” is too broad:
the mechanism is there. Its application still needs expansion. Obstruction
complexes are extended from `k`, the chosen splittings remain solutions
over `K`, and the degree filtration is finite. A lowest-degree argument
shows that lifted homogeneous maps form a free `K`-basis of every Hom
module. This is the missing justification behind `gr M = C⊗K`, and also
explains specialization. It is not an assertion that arbitrary projective
modules over a polynomial ring are free.

For the integral cokernels (`characteristic-two-mesh-calculations.tex:351–397`),
extend the particular **unit-coefficient eliminations, path rewritings,
gauges and signed rotations** used in the proof to `O=Z/4`.
Do not claim that every theorem in Appendix A holds over an arbitrary ring:
the Dynkin classification and field dimension arguments are not what needs
base change. The tree models are already obtained from the reduction.

In signed meshes, the two incidences of an arrow-correction column have
opposite coefficients. Thus its cokernel relation identifies the two
rotated row paths with a plus sign, giving `uv=vθ(u)` in the twisted trace.
This is precisely the sign needed in the type-D calculation: the two
alternating words have equal class, so the long-arm relation kills twice
that class. Explicitly state why this calculation is valid over `Z/4`,
where reversing that sign could change the conclusion.

Finally record the two reductions

    coker D_m(E₄) ⊗_O F₂ ≅ coker D_m(C⁽²⁾),
    coker D_m(C⁽²⁾) ⊗_{F₂} k ≅ coker D_m(C).

The first uses the established free Hom modules and right exactness of
tensor product; the second is field extension. They respect component,
degree and weight. A retained integral cokernel is killed by two and has
one-dimensional reduction, hence is `O/(2)`. This argument, rather than
the nine sample computations, supports the unrestricted conclusion.

### 5. Connectedness and finite generation should not become new restrictions

**PA4-5 — `weights-and-parameters.tex:55–104`.** The formula

    W(P) ≅ Z^(n−1) ⊕ G_ab

uses a connected walk cover. The paper already reduces to connected `A`
and assumes it in `scalar-normalization.tex:20–21`; the proposition
explicitly invokes that section's deck group. It is therefore too strong
to declare the proposition false in its established context. The objection
does show that the restriction should be repeated locally, especially
because several intervening results are stated more generally.

For disconnected `A`, apply the formula blockwise, with one deck group
per connected component. The example `k×k` illustrates the failure of an
unqualified connected formula, not a failure of the argument under its
standing assumption.

Finite generation of `G` is automatic: `K` is explicitly a finite complex.
Moreover `W(P)` is finitely generated directly from its finite presentation
on rays. Thus there is **no extra finite-generation hypothesis to impose on
the algebras**. State the reason when invoking the double dual. The summary
“it also needs G finitely generated” obscures this distinction.

### 6. The primitivity sentence is wrong; the normalization theorem is not

**PA7-4 — `deformation-refinements.tex:303–305`.** The sentence claiming
integral primitivity permits rescaling “but not for this polynomial
assertion” should be replaced. If it means that the characters form part of
an integer basis, that condition implies rational independence and hence
the nonresonance used in the polynomial lemma. If it means only that each
character is primitive, it is insufficient even for the simultaneous
rescaling claim: `e₁,e₂,e₁+e₂` are individually primitive but dependent.

A precise replacement is:

> Rational independence implies the nonresonance needed here. The stronger
> condition that the characters form part of an integer basis also permits
> arbitrary prescribed nonzero rescalings over any field.

The existing polynomial proof invokes the stronger, established condition,
so this is a false explanatory sentence, not a failed parameter argument.

### 7. Two alleged false statements are correct when their qualifiers are retained

**PA4-6 — `characteristic-two-construction.tex:32–35`.** The actual text is
“In degree q, every term involving both θ_q and an earlier positive
correction vanishes.” This is correct: such a term has degree at least
`q+1`. The raw auditor's unqualified “these terms do not vanish” drops the
scope of the sentence. The lead summary acknowledges the qualifier but still
places the item in a false-statement table. Rewording to “has degree greater
than q and therefore contributes nothing in degree q” is clearer, but no
mathematical correction is involved.

**PA6-6 — `integral-deformations.tex:160–170`.** The proposition starts by
restricting its surjectivity assertion to positive internal degrees. Its
last sentence, “The assertion holds in each simultaneous integer weight,”
can naturally mean the weight decomposition of that restricted assertion.
It need not assert surjectivity in zero or negative degrees. Write
“in each weight χ with χ(deg_J)>0” to remove the ambiguity; do not report a
proved failure outside that range, which this audit has not established.

### 8. The standardness concern is real, but signed coefficients are not an obstruction

**PA1-6 — `main.tex:156–186`, `graded-category.tex:156–167`.** The paper's
coefficient-bearing mesh category needs an explicit identification with the
unit-coefficient convention when calling its property standardness. The raw
report's suggestion that coefficients can “only” be normalized to signs
goes beyond what the cited calculation proves. A signed normalization does
not prove an inability to normalize to ones.

The paper's mesh-walk complex `K` supplies the explanation. Regard the mesh
coefficients as a multiplicative cellular 2-cochain. Arrow scales and scales
on translation edges form a 1-cochain; its coboundary multiplies the
coefficient at a triangle by

    φ(σa) φ(a) / φ(t_X).

The translation-edge scale is a rescaling of the whole mesh relation and
does not change its ideal. The lemma `mesh-walk-free` proves that `K` is
homotopy equivalent to a graph, so `H²(K;k*)=0`. Every coefficient system
can therefore be changed to ones. This works in every characteristic for
the quivers in question, with no use of the later standardness conclusion.

Include a short paragraph connecting these cochains to arrow and relation
scales. Merely writing `H²=0` would introduce another compressed transition.
For independence of the choice of almost split sequence, the reciprocal
scalings of its middle summands should be understood **modulo the
categorical radical**: off-diagonal changes contribute only higher radical
terms to the components. The raw report's sentence about automorphisms of
the middle term is otherwise too literal.

### 9. The basicness repair should pass through rays, not assume basis inverses

**PA7-5 — `main-theorems.tex:87–89`.** It is appropriate to explain why the
linearization `kQ` of the paper's finite ray category is basic. The raw
repair jumps from isomorphic projectives to inverse **basis morphisms**;
an isomorphism initially gives arbitrary linear combinations.

Instead, suppose two distinct primitive vertices have isomorphic
projectives. Choose inverse corner elements `f,g`. Their ray product is the
identity ray: `fg` is a unit, whereas the middle-radical insertion subspace
is radical. Apply the same argument to `gf`. The required identification
`Q ≅ ray(kQ)` in Definition `finite-ray-category` then gives inverse
morphisms in `Q`, contradicting skeletality. The primitive identities
therefore give pairwise nonisomorphic indecomposable projectives. This is
the desired basicness assertion and justifies the application as written.

### 10. The cubic quotient needs a visible verification of the new setting

**PA10-1, also PA5-7 — `local-ray-restrictions.tex:695–731`.** The auditor's
five checks identify an important place to expand. The present text already
discusses the ray ideal, surviving table, smaller dimension, and primitive
character. It is inaccurate to describe all these ingredients as absent.
Their interaction with the **new categorical grading and new weight
lattice** still needs an explicit account.

Write `A′=A₀/𝔞`, where `𝔞` is generated by cubes of the local generators
of character `χ`, and let `L′` be the weight lattice of its surviving ray
table. The manuscript's ideal argument identifies `𝔞` with controlled
endpoint layers of index at least three. List the required rays and show
that their layers are at most two; this establishes survival rather than
just asserting it. The displayed product table is the ray table because
endpoint chains truncate and positive homogeneous degrees distinguish a
product from a middle-radical insertion.

The smaller-dimensional induction, followed by scalar normalization, gives
a ray-preserving identification with `(A′)₀`. Transport its categorical
grading before invoking the Setting. Define `χ′=ℓ′(q′_x)`; the surviving
equality `q′_x f = f q′_z` gives `χ′=ℓ′(q′_z)`. It is positive because
`q′_x` is a nonzero radical ray for that new categorical grading.
Restriction of old integer weights gives a dual map `L′→L` taking `χ′`
to `χ`, so primitivity of `χ` implies primitivity of `χ′`.

Do not assume `L′→L` is injective. At the middle vertex a newly supporting
generator can only be its retained actual radical generator; its action on
the one-sided rays was already zero. Thus the needed one-sided types are
preserved. Conversely, every vertex supporting `χ′` had old local
character `χ`, by that dual map, and its cube was truncated. This verifies
that **every** newly supporting local ring has length at most three, not
just the two named endpoints. Steps 1–3 then force length four and give
the claimed contradiction. Include these checks as part of the proof.

## Complete disposition of the 65 numbered findings

All file paths in the tables are relative to
`paper/multiplicative-bases-via-deformations/`. Ranges indicate where the
argument is discussed, not a proposed extent of rewriting. Detailed entries
above govern any shorthand in these tables.

### PA1: introduction and graded reconstruction

| Finding | Source | Disposition and revision |
|---|---|---|
| PA1-1 | `main.tex:202–205` | **Qualify.** The corollary states an equivalence with `mod kP`; scalar normalization already identifies `A₀≅kP`. Thus the asserted equivalence is a consequence, not false. Name that identification. For `Γ_{A₀}≅Γ_A`, explain both the arrows (`rad C=C_{>0}` and `rad² C=C_{≥2}`) and the translation, using the evaluated almost split meshes. The raw repair only explicitly accounts for the arrows. |
| PA1-2 | `graded-category.tex:270–321,431–446` | **Accept compression.** Identify the image of the right mesh map with the positive-degree radical using `right-radical-surjection`; its cokernel is exactly the simple top. Include the projective boundary. This is needed for the global-dimension argument. |
| PA1-3 | `graded-category.tex:309–317` | **Accept.** With components `v_a a`, the kernel vector is `(F_a/v_a)_a`. Applying the first mesh map gives `F_a=H u_a v_a σa`, which is the displayed conclusion. Correct the intermediate vector rather than changing the conclusion. |
| PA1-4 | `graded-category.tex:233–262` | **Accept explanation.** Mention invariance under the block changes, that both `b,c` are radical as components of the radical kernel inclusion, and that induction is simultaneous over all monomorphisms satisfying the perturbation hypothesis. |
| PA1-5 | `graded-category.tex:378–386` | **Accept explanation.** Identify the adjunction isomorphism with restriction `f↦fe`. Explain that applying the exact functor `(−)e` makes the multiplication map an isomorphism, so its kernel and cokernel are killed by `e`. |
| PA1-6 | `main.tex:156–186`; `graded-category.tex:156–167` | **Qualify.** Add the coefficient-normalization argument in §8 above and choice-independence modulo radical terms. Signed normalization does not show that all-one normalization is impossible. |

### PA2: rays and scalar normalization

| Finding | Source | Disposition and revision |
|---|---|---|
| PA2-1 | `scalar-normalization.tex:287–316` | **Accept the error; correct the audit's example.** Use components of `R`, and retain `γ:s→z` in the witness. Also distinguish the source `s` from a morphism variable in the same lemma. Define `U_r=U(f)` for `f∈r` at its first earlier use. |
| PA2-2 | `scalar-normalization.tex:138–143,203–204,318–335,352–353` | **Accept.** State the isomorphism from `L` to the deck-graded covering category: `g x̃↦(x,g)`, with Homs identified by `g⁻¹h`. State finiteness, directedness, thinness and representation-finiteness at the exhaustion stages, and full faithfulness of restriction for modules supported on a fixed finite set. |
| PA2-3 | `scalar-normalization.tex:357–374` | **Accept ambiguity, not a demonstrated sign error.** Specify the twist and the direction of the chosen module isomorphisms. Compute the induced map on representables before fixing the object-ratio convention. The existence of object values is unaffected. Do not reverse the displayed ratio merely because the opposite convention is also possible. |
| PA2-4 | `scalar-normalization.tex:268,296–297` | **Accept explanation.** Cite passage to idempotent corners and fully faithful inflation for quotients when inheriting finite representation type. |
| PA2-5 | `scalar-normalization.tex:27–29` | **Accept.** Attach triangles only for arrows ending at a nonprojective vertex. Only then is the mate defined. |
| PA2-6 | `projective-rays.tex:82–90` | **Accept ambiguity.** Name the ray-transversal corollary as the basis construction having the stated distributive scope. Do not suggest that scalar normalization has that wider scope. |

### PA3: mesh corrections and module lifting

| Finding | Source | Disposition and revision |
|---|---|---|
| PA3-1 | `positive-deformations.tex:156–159,193–206` | **Accept.** Supply the relative algebra and module splittings, including matrix blocks for the general statement; see §4 above. |
| PA3-2 | `mesh-deformations.tex:233` | **Accept.** The brick hypothesis concerns object quotients of `C`, not the filtered category `ind(mod A)`. Invoke the already established realization through `mod A₀` at lines 167–169. The raw report's observation that `ind(mod A)` is not additive is secondary: one could apply the lemma to `mod A`, but that would still not give the needed statement about `C`. |
| PA3-3 | `positive-deformations.tex:113–120` | **Accept compression.** Evaluate the mesh resolution at projectives; its simple top evaluates to zero at a nonprojective label. The radical-image property makes the resulting right map right almost split. This supplies the asserted graded almost split sequence. |
| PA3-4 | `positive-deformations.tex:34–39` | **Qualify.** The rooted quotient form is indeed in the cited proposition's proof, and residual components are D/E. There is no wrong model for an actual residual component. Name the D/E restriction and the relevant step of the proof, or put the form in its statement. Calling `p_i` a row-error representative also avoids the correction-space ambiguity. |
| PA3-5 | `mesh-deformations.tex:207–219` | **Accept explanation.** Lift a complete orthogonal system and make arrow corrections in the corresponding corners. In the category application use the existing identity morphisms, so the resulting functor preserves labels. |

### PA4: weights and algebra normalization

| Finding | Source | Disposition and revision |
|---|---|---|
| PA4-1 | `weights-and-parameters.tex:277–312` | **Accept.** Prove linearity, square-zero lifting, Hom freeness and homogeneous choices as in §2 above. |
| PA4-2 | `weights-and-parameters.tex:222–240` | **Accept compression.** Expose the stronger consequence of the graph reduction: the disjoint periodic core circles extend to a free basis of the fundamental group. Identify the character of the lifted closed walk with the corresponding signed element of `G_ab`, not just an unspecified coordinate. |
| PA4-3 | `weights-and-parameters.tex:152–154,184` | **Accept.** Mesh relations are homogeneous for the proposed weight, and every categorical-degree projective corner has dimension at most one. Thus its ray line is weight-homogeneous and restriction to rays is well defined. |
| PA4-4 | `weights-and-parameters.tex:69–91` | **Qualify while retaining expansion.** An additive argument is already written explicitly, including `U(T)=U(T′)⊕Z^{components}`. Explain that the poset-weight lemma applies to the universal old weights, and expand the identification with coinvariants. It is not an unsupported use of a multiplicative-only lemma with no additive argument at all. |
| PA4-5 | `weights-and-parameters.tex:57–62,220` | **Qualify.** Restate connectedness locally; finite generation is automatic, not a new hypothesis. See §5 above. |
| PA4-6 | `characteristic-two-construction.tex:32–35` | **No error established.** The qualifier “in degree q” makes the sentence correct. Clarify that mixed terms have higher degree. |
| PA4-7 | `characteristic-two-construction.tex:94–98` | **Accept precision.** Say “normalized S-relative two-cocycles.” Associativity already implies the cocycle condition, and “its class” presupposes it. Explicit relative normalization makes the application of the theorem unambiguous. The constructed indicator cocycles have this property. |

### PA5: local ray geometry

| Finding | Source | Disposition and revision |
|---|---|---|
| PA5-1 | `primitive-ray-equations.tex:226–232` | **Accept compression.** Prove transitivity of return partnership among the relevant vertices and handle the shared vertex of local length two separately. The raw sketch supplies the right route using the comparison maps and nonzero first actions; “the same return description” is not enough exposition. |
| PA5-2 | `primitive-ray-equations.tex:179–189` | **Accept explanation; no new hypothesis needed.** The reverse `h` is already chosen generating. State `h q_x=q_y h` to justify cyclicity at both endpoints and the Hom-length bounds. Unused hypotheses or the repeated generation argument do not make the lemma false. |
| PA5-3 | `primitive-ray-equations.tex:117–119` | **Accept.** Write the exclusions of `(L,B)` and `(B,R)` for two-sided output, and explain why a surviving left action makes the first factor shiftable. |
| PA5-4 | `local-ray-geometry.tex:400–402` | **Accept.** Point explicitly to the repeated-label/matrix-enlargement clause in the representation-transfer lemma. |
| PA5-5 | `primitive-ray-equations.tex:244–250` | **Accept precision.** Say that the selected roots have primitive local weight, as required by the preceding lemma. |
| PA5-6 | `local-ray-geometry.tex:17–39` | **Qualify.** The global field convention and strong-induction organization are present. Repeat the field and relevant standing induction hypothesis where reuse would otherwise be confusing. The three conclusions are simultaneous; using `W(ray A)` in the third does not create circularity when the second establishes associativity. |
| PA5-7 | `integral-partial-lifts.tex:77–127`; `local-ray-restrictions.tex:706–731` | **Accept explicit applicability checks.** The centralizer quotient is already shown basic, finite type and smaller. The cubic quotient needs the new character's positivity and the other checks in §10 above. |

### PA6: integral coefficient equations and the Bockstein argument

| Finding | Source | Disposition and revision |
|---|---|---|
| PA6-1 | `integral-partial-lifts.tex:326–338` | **Accept compression.** Expand the local-input cases at supporting and nonsupporting vertices. At a nonsupporting source generated by the other endpoint, a nonzero source action has exponent at least two and lies in the endpoint socle. Distinguish zero products from products with unshiftable output. |
| PA6-2 | `integral-partial-lifts.tex:180–200` | **Accept compression.** Explain the type of a replaced segment through the first left-sided arrow, additivity inside the two-sided prefix, and the type of the remaining suffix when applying the factor-path lemma. |
| PA6-3 | `integral-partial-lifts.tex:401–407` | **Accept compression.** Specify `X_a↦[a]`, `Y_b↦[b]`, and the existing map on `W_χ`. Derive the path and endpoint-power coefficient formulas inside `G_χ` to prove that the maps really are inverses. |
| PA6-4 | `integral-partial-lifts.tex:259–270` | **Accept correction to the explanation.** Two-sidedness gives endpoint cyclicity; survival of the reverse product supplies a different hypothesis. State generation and primitive local weight, and check that the remaining factor is generating left-sided. |
| PA6-5 | `integral-deformations.tex:226–232` | **Accept.** Record `χ_i(deg_J)=2s_i>0` and the integer-basis property before applying the partial-lifting theorem. |
| PA6-6 | `integral-deformations.tex:160–170` | **No error established in context.** Make the inherited positive-degree restriction explicit in the weight sentence; see §7 above. |
| PA6-7 | `integral-partial-lifts.tex:150–158` | **Accept.** Propagate the surviving source action to identify the first non-two-sided arrow as left-sided, and use the surviving target action and product table to show the remaining nonidentity suffix is right-sided. |
| PA6-8 | `integral-deformations.tex:121–143` | **Accept, with a stronger repair than the auditor gives.** Coboundary transport and additivity are separate; use the linear first-order equations over `Z/4` as in §3 above. |
| PA6-9 | `integral-partial-lifts.tex:97–103` | **Accept explanation.** When retained factors have discarded product, that product is zero in the quotient because it lies in the quotient ideal. Mention this case of the bimodule-retraction identity. |
| PA6-10 | `integral-deformations.tex:53,96` | **Accept.** Lift a basis of the integer ray-weight group to mesh weights to give the selected modules compatible simultaneous weights. Cochain weight decompositions alone do not explain the weighted module construction being asserted. |

### PA7: the final construction and deformation refinements

| Finding | Source | Disposition and revision |
|---|---|---|
| PA7-1 | `deformation-refinements.tex:35–40` | **Accept compression.** Construct strict filtered projective covers, use induced filtrations on kernels, and identify their associated gradings with the chosen graded syzygies. Explain why the lift of the projective second graded syzygy is an isomorphism. |
| PA7-2 | `deformation-refinements.tex:321–352` | **Accept expansion, qualify “only asserted.”** The tensor-splitting mechanism is already present; supply Hom freeness, finite termination and specialization as in §4 above. |
| PA7-3 | `deformation-refinements.tex:309–310` | **Accept.** Cite the selected binary family equation, or say “a family satisfying the hypotheses of” the criterion. The criterion assumes a family and does not construct it. |
| PA7-4 | `deformation-refinements.tex:303–305` | **Accept.** Replace the false primitivity/nonresonance contrast as in §6 above. |
| PA7-5 | `main-theorems.tex:87–89` | **Accept the missing explanation; repair the repair.** Derive basicness through the rays of inverse corner elements, as in §9 above. |
| PA7-6 | `deformation-refinements.tex:228–236` | **Accept.** Use uniqueness to identify evaluated corner modules with the selected lifts defining `Ψ`, and give `ε` degree `−q` and the appropriate opposite weight. This makes the constructed corner cocycle homogeneous as required. |

### PA8: Appendix A

| Finding | Source | Disposition and revision |
|---|---|---|
| PA8-1 | `periodic-mesh-calculations.tex:109` | **No error established.** “Signed preprojective coefficients” already names the convention about to be defined. “These specify the signed coefficients used above” improves the order of definition without changing signs. |
| PA8-2 | `periodic-mesh-calculations.tex:151` | **Accept compression.** Display the central Schur complement `2−Σ p_i/(p_i+1)` and the endpoint inverse entry for each path block. Do not discard the suggestion because the calculation is standard. |
| PA8-3 | `periodic-mesh-calculations.tex:191` | **No error established, as the auditor also says.** Giving the vertex shifts makes the orientation change explicit. No orientation theorem needs replacement. |
| PA8-4 | `periodic-mesh-calculations.tex:249–251` | **Accept explanation.** Split the derivative by periodic component and dispose of components without arrows separately; they have no positive-length row paths. |
| PA8-5 | `periodic-mesh-calculations.tex:251,572–574` | **Accept.** State that gauge changes induce invertible changes on the derivative's source and target and preserve the brick property. Make the coefficient convention explicit when using deletion examples. |
| PA8-6 | `periodic-mesh-calculations.tex:436` | **Qualify.** Rerooting requires the omitted orientation-change isomorphism; it is not an invalid ordinary-trace argument. The auditor's middle-rooted two-arm proof is a clean repair: the returns are `x,−x`, and fixed-arm powers have zero ordinary trace. This case has identity twist, so no equivariance with a nontrivial twist needs to be imposed on a rerooting map. |
| PA8-7 | `periodic-mesh-calculations.tex:484–500` | **Accept both parts.** Replace “loop arrow” by the appropriate `ε_j`; it is a loop only for period one. Also expand the direct rotation-and-arm reduction for odd quotients. The raw report notes this compression; calling the whole repair “wording only” loses it. |
| PA8-8 | `periodic-mesh-calculations.tex:290` | **Accept typo.** “a entire” becomes “an entire.” |

### PA9: Appendix B

| Finding | Source | Disposition and revision |
|---|---|---|
| PA9-1 | `characteristic-two-mesh-calculations.tex:351–397` | **Accept.** Supply the exact integral rewritings and reduction identities in §4 above. Preserve the sign-free twisted rotation; numerical examples do not replace this argument. |
| PA9-2 | `characteristic-two-mesh-calculations.tex:148–186` | **Accept compression.** Expand the recurrence verification and identify the invariant-coordinate bases for folding. Reindex the line from `1,…,M` to `−N,…,N` explicitly. On the antisymmetric short-leaf vector the recurrence starts at `1,0` and alternates `1,0,−1,0,…`; combine it with the invariant part to obtain the displayed short-leaf block. This is an all-rank argument; the tests through rank 15 are corroboration only. |
| PA9-3 | `characteristic-two-mesh-calculations.tex:342–343` | **Accept.** Replace undefined `C₂` by `C⁽²⁾`. |
| PA9-4 | `characteristic-two-mesh-calculations.tex:203–206,301–326` | **Accept notation cleanup.** Rename the two words currently called `c,d` so they do not compete with mesh coefficients and path degree. |

### PA10: Appendix C

| Finding | Source | Disposition and revision |
|---|---|---|
| PA10-1 | `local-ray-restrictions.tex:695–731` | **Accept compression, qualify the claim of absence.** Several checks are already sketched. Expand their connection and add positivity and the control of all newly supporting vertices; see §10 above. |
| PA10-2 | `local-ray-restrictions.tex:391–393,442–446,534–545` | **Accept.** Spell out why a nonzero primitive-character action forces generation at that endpoint, why the reverse product needed by the cyclic-corner lemma is nonzero, and why that lemma supplies a primitive reverse. Nonzero action alone should not be substituted for these hypotheses. |
| PA10-3 | `local-ray-restrictions.tex:29–31` | **Accept explanation.** The conclusion follows from endpoint chains and positivity: a generating ray has least degree in its Hom. The preceding construction of homogeneous categories alone does not justify “in particular.” The conclusion itself is correct. |
| PA10-4 | `local-ray-restrictions.tex:462` | **Accept terminology correction.** Use “radical generator.” Its eventual weight is `3χ`, so it is not a generator of primitive character. No return-product formula needs alteration. |
| PA10-5 | `local-ray-restrictions.tex:580` | **Accept.** When `x=z`, the generating local ray `f` is the identity and has no endpoint type under the definition. Deal with that case first, and call `f` two-sided only for distinct endpoints. |
| PA10-6 | `local-ray-restrictions.tex:119–123,244–248,348–372,537–547` | **Accept the missing checks.** Explain the listed incomparabilities and reverse comparisons, name the radical generator in the strengthened star argument, and remove or justify the announced representation-transfer application. Keep these as proof explanations rather than treating finite diagram counts as their replacements. |

## How to use the audit for revision

The first revision pass should correct the literal kernel count, coefficient
vector, domain of triangle attachment, brick referent, family reference,
primitivity sentence, undefined notation, and the two local type/terminology
slips. The connectedness and positive-degree restrictions should be made
locally explicit without adding unsupported restrictions to theorem scope.

The next pass should supply the arguments carrying the main logical load:
linearity and square-zero Hom freeness, compatible relative splittings,
integral sign and reduction calculations, the two maps identifying the
coefficient group, and the cubic quotient's new setting. The other compression
and explanation findings should then be integrated at their use sites. The
positive-deformation completeness and polynomial-family expansions remain
necessary for Section 12 even though the basis theorem no longer depends on
that section.

The audit's separation of the two characteristic branches is consistent with
the cited dependencies. The non-two basis proof uses Part I and Appendix A.
The characteristic-two argument uses the induction hypothesis on the
centralizer quotient and the cubic quotient, both at strictly smaller
dimension. The findings reviewed here reveal no circularity in that
organization. This is a dependency assessment of the flagged arguments,
not a renewed certification of every calculation in either branch.

The original report should be read with three standing corrections: its
`SOUND` labels do not mean every sentence is true; its compression findings
remain actionable even where the mathematics is recoverable; and its raw
repair sketches require the amendments above. Subject to those corrections,
it provides a sound basis for a targeted manuscript revision.

## Canonical implications

This report corrects the interpretation of the current proof-audit record.
It does not change the evidence status of the main results, which remains
`proved/agent`, and it does not certify a revised manuscript. The manuscript
has not been edited. The prior audit is retained with its original provenance;
this report supplies the current dispositions of its findings. No algebra
computations or `data/` outputs were produced in this review.
