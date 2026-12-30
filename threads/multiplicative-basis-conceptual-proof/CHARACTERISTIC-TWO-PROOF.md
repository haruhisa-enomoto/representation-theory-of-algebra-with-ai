Date: 2026-09-08T15:45:37+09:00
Agent: Codex
Status: proved/agent; fresh isolated correctness and source-dependency audit passed

# Normed multiplicative bases in characteristic two

## 1. The theorem and conventions

Let k be algebraically closed of characteristic two, and let A be a
finite-dimensional representation-finite k-algebra. If A is basic, it has a
basis containing its primitive identities, containing exactly one representative
of every nonzero ray, and satisfying

```text
b c=0 or one basis element, with coefficient one.
```

The intersection of this basis with every ordinary power of rad A is
a basis of that power. For arbitrary A, the same conclusion holds
after the explicit enlargement with A's original split matrix sizes described
in Section 7.

This argument assembles the characteristic-two proof from the linked mathematical
proofs at their exact scopes. It includes the final passage to the
given A, rather than only its homogeneous companion, an F2 model, or
a selected corner. It makes no claim of a shorter total proof until
the lengths and retained dependencies are assessed separately.

Use right modules, left-to-right products, and A(x,y)=e_xAe_y. A ray
is an orbit under units in the two endpoint local rings. Its
product is zero when a product of representatives lies in the
middle-radical ambiguity space, even if that vector product is nonzero.
The constructed basis is required to represent every ray; it need not
make every zero ray product a zero vector product.

The accepted external baseline is elementary finite-dimensional algebra and
homological algebra, ordinary Auslander–Reiten theory, elementary Morita theory,
and the specific Iyama associated-grading and realization results identified
in Section 8. The companion construction, characteristic-two correction calculation,
integral lifting, affine integration, and finite-type arguments cited below are
reconstructed proofs. A multiplicative-basis theorem, standardness theorem, covering
classification, or marked-algebra theorem for the unknown A is not an input.

## 2. The actual companion and its deformation parameters

Assume A basic. Let E=ind(mod A), J its categorical radical, C=gr_J E,
and let A0 be the opposite of the full projective corner of C.
The characteristic-free
[projective-ray comparison](notes/2026-09-07-151801-projective-ray-comparison-without-zero-detection.md),
Sections 1–6, gives:

1. add C≃mod A0; in particular A0 is representation-finite.
2. A0≅kP for P=ray(A), with a specified normed homogeneous ray basis.
3. The projective filtration on A has associated grading A0 and fixes
   the original primitive labels. It need not be the ordinary radical
   filtration on A.

Its scalar removal is the characteristic-free conditional argument in Part E
of [the general proof](COMPLETE-PROOF.md), applied to the already normalized
category C. It does not normalize the original characteristic-two category E.

Let H_Z consist of integer weights additive on nonzero ray products,
and let L=Hom_Z(H_Z,Z). Write ell(r) for the character of a ray
r and g for its positive categorical grading. The local endpoint rings
are k[q_x]/(q_x^N_x), and every endpoint Hom is a chain of rays
generated from at least one endpoint. These facts are proved in Section 2
of the projective-ray comparison from finite representation type and elementary
corner induction.

The positive Hochschild and mesh calculations supply a finite set I
of residual periodic components and characters chi_i∈L with these properties:

```text
HH²(A0)_positive = ⊕_(i∈I) k_(chi_i),
chi_i positive primitive, and the chi_i extend to an integral basis of L.
```

The exact statements and proofs are in Sections 1–3 of
[positive Hochschild restriction and primitive characters](notes/2026-09-07-190740-positive-hochschild-classes-and-projective-loop-support.md),
using [compatible weight lifting](notes/2026-09-07-183653-canonical-weights-and-marking-polynomials.md),
Sections 2–4. The characteristic-two mesh calculations, their normal forms,
and the binary classification are listed in Section 8 below.

More precisely, every supplied positive filtered module category with grading C
has an object-fixing normal form with one scalar mesh parameter lambda_i
per residual component. Independent component dilations change every nonzero
lambda_i to one. Its support is intrinsic, with labelled objects. Thus
there is a marking M(A)⊂I such that any other positive fibre with
the same C and marking M(A) has an object-fixing module-category
isomorphism with E. Restriction to the original projectives gives an
algebra isomorphism. This is the exact scope of
[intrinsic marking](notes/2026-09-07-150607-intrinsic-periodic-marking-in-characteristic-two.md)
and [binary forms](notes/2026-09-07-154130-binary-mesh-forms-and-split-prime-field-models.md),
Sections 2–6. It concerns this already realized C; no classification
of which abstract stable models can occur is required.

## 3. The integral coefficient group and coverage

Fix a positive primitive chi∈L. A nonidentity ray r is shiftable
if a ray r⁺ with the same endpoints and character ell(r)+chi exists.
It is unique and is a first endpoint action. Let G_chi be the
abelian group generated by the shiftable rays, imposing at every nonzero
product rs=t with shiftable t the masked row

```text
[t]=epsilon_L[r]+epsilon_R[s],
epsilon_L=1 exactly when r⁺s=t⁺,
epsilon_R=1 exactly when rs⁺=t⁺.                       (1)
```

An absent shifted input contributes zero. Identities give tautologies, and
unshiftable outputs give no equation. Homomorphisms from G_chi to a
coefficient ring are exactly the vertex-normalized chi-homogeneous cochains
satisfying Leibniz on nonzero ray products.

For the fixed table over R=Z_2 and F=F2, define V=G_chi/2G_chi.
Let T be the image in V of the full 2-primary torsion subgroup,
and let K be the span of [r]+[s] for active zero pairs:

```text
rs=0,        r q_y s≠0,        c_y=chi.               (2)
```

Let U_chi be the image in ordinary HH²(A_F)_chi of the indicator
cocycles of active zero-pair classes. Sections 1–3 of
[the exact coverage theorem](notes/2026-09-08-052404-the-exact-obstruction-to-zero-product-coverage.md)
prove

```text
0 → U_chi → HH²(A_F)_chi
  → Hom_F(T/(T∩K),F) → 0.                            (3)
```

The cohomology is ordinary Hochschild cohomology, relative only to the
split vertex algebra. Its proof uses the fixed integral companion and
the exponent-two Bockstein theorem; it does not infer a characteristic-two
conclusion from rational freeness. Those inputs are
[fixed-algebra integral lifting](notes/2026-09-08-021617-integral-lifts-over-the-fixed-ray-algebra.md),
Sections 2–7, and
[positive obstructions as Bocksteins](notes/2026-09-08-024021-positive-obstructions-are-bocksteins-of-derivations.md),
Sections 2–6. In particular the exponent is two, not an unspecified
power of two.

We will prove G_chi free. Then T=0 and (3) gives indicator
coverage for every residual chi_i.

## 4. Integral partial lifting

The complete proof is
[returning-arrow rectangles and integral partial lifts](notes/2026-09-08-154537-returning-arrow-rectangles-give-integral-partial-lifts.md),
Sections 2–7. Here is the full sequence of reductions, including the
independence of the freeness input.

First, the whole-output group G_whole is free by square truncation.
The square quotient preserves precisely the whole shiftable rays and their
nonzero-product masks. Its fine characters may split; each new character
is positive primitive and has square-zero local generators. The square-zero
case was proved by private mixed-contour elimination and the scalar weight
group of an actual ray-ideal quotient. That scalar group is free by
the reconstructed projective walk cover. In characteristic two its integral
ray table is matched to the independently realized characteristic-zero fibre;
there is no change-of-characteristic finite-type assumption. Exact interfaces:
[whole-output truncation](notes/2026-09-08-133610-loop-truncation-and-local-return-equations.md),
Sections 2–3; [square-zero lifting](notes/2026-09-08-115751-square-zero-characters-admit-integral-partial-lifts.md),
Sections 4–6; [arbitrary ray-ideal scalar groups](notes/2026-09-08-033956-unequal-endpoint-actions-contain-positive-obstructions.md),
Section 2.

Let W0 be free on the ordinary B arrows modulo the all-B essential
whole path comparisons. Private one-sided-variable elimination in G_whole makes
its nonlocal part a direct summand; ordinary local loops are independent
coordinates. Hence W0 is free before any general G_chi claim.

Call an ordinary nonlocal B arrow returning if it has a primitive
reverse, permitting an unshiftable reverse. Primitive-return chains give at most
one such arrow into and out of each vertex. Their graph R
is a disjoint union of oriented paths and cycles. Every arrow of
a whole B primitive-return path returns. The essential-contour theorem and its
opposite then give each all-B essential whole relation the rectangle form

```text
a epsilon=delta beta,
```

where a,beta are nonreturning ordinary arrows and delta,epsilon are nonempty
returning paths. The source and target uniqueness theorem makes the graph H
of these relations on nonreturning arrows a union of oriented paths and
cycles as well.

Eliminate the H-path coordinates. Each H-cycle leaves one relation

```text
m c_S-n c_T,       m,n positive integers,
```

where c_S,c_T are the arrow sums of two R-cycles. The R-cycles
have disjoint arrow sets, so their sums are independent basis coordinates
before imposing these rows. Positive categorical degree supplies a positive
rational solution of all weighted incidence equations. Each connected component
of their quotient therefore has rank one. Since W0 is independently
free, each component is a free rank-one group.

For a high primitive local generator q_x, its unique ordinary cyclic
path is exactly one entire R-cycle; an ordinary q_x is instead a
separate free coordinate. The corresponding class maps to the primitive chi
in the original weight lattice. Its positive coefficient in its rank-one
component must therefore be one. Consequently all high primitive cycle
classes are basis coordinates in W0, allowing repetitions.

For supporting local lengths at most three, the exact cubic presentation is

```text
G_chi ≅ (W0/⟨c_x-c_y for original three-dimensional B Homs⟩) ⊕ free.
```

It follows from the primitive-cycle presentation and elimination in
[independent return coefficients](notes/2026-09-08-144106-nondeep-returns-split-off-from-cubic-coverage.md),
Section 7, and [the scalar-cycle comparison](notes/2026-09-08-151514-cubic-coefficients-as-scalar-weights-with-cycle-identifications.md),
Section 4. Its differences identify repeated basis coordinates, so the
cubic group is free.

Finally, Sections 3–5 of the independent return-coefficient theorem show
that the original G_chi is a direct summand of the sum of
the fine-character groups of its cubic truncation, with a split free
kernel indexed by nondeep-return bases. This handles all original local
lengths and nondeep returns. Every summand of that cubic sum is free,
so G_chi is free in full generality. By (3), U_(chi_i)=HH²(A_F)_(chi_i)
for every residual component i.

## 5. Choose an associative family covering every marking

For a ray r let U_r be its endpoint subbimodule. The actual
span product gives an associative stem operation r*s by U_r U_s=U_(r*s),
or zero. On a nonzero P-product the stem is rs. On an
active zero pair it is the single endpoint-socle ray r q_y s.
Mixed insertions between cochains supported on these zero stems vanish.

The [affine normed-family theorem](notes/2026-09-08-045217-affine-zero-product-families-and-primitive-critical-characters.md),
Sections 1–3, gives an equivalence relation on active zero pairs such
that its class indicators mu_E are an integral basis of the
zero-stem-supported cocycles. The full associative family is

```text
r ⋅ s = rs                       if rs≠0 in P;
r ⋅ s = T_E (r*s)                if (r,s) belongs to E;
r ⋅ s = 0                        otherwise.          (4)
```

Every T_E is independent. Its coefficient ring is a polynomial ring:
the only linear associativity equations identify coefficients in one class,
and all quadratic insertions vanish. Each indicator is homogeneous of one
positive character. Every scalar fibre over k is a positive deformation
with the prescribed ray transversal and graded module category C, by
[positive deformation lifting](notes/2026-09-07-163622-positive-deformations-and-a-multiplicative-candidate.md),
Sections 2–4, and the projective-ray comparison. The zero-stem and
insertion assertions used to obtain (4) are proved in
[zero-ray product spans](notes/2026-09-08-041036-zero-ray-products-have-one-dimensional-spans.md)
and [first middle insertions](notes/2026-09-08-044232-two-local-diagrams-bound-opposite-endpoint-controls.md).

By Section 4, for each i∈I at least one F2 indicator mu_(E_i)
has nonzero image in the one-dimensional HH²(A_F)_(chi_i). Choose one.
These classes E_i are distinct, since their characters chi_i are distinct.
In (4) set all other parameters to zero and rename T_(E_i)=t_i.
We obtain an associative polynomial family with independent parameters t_i
of correction weights chi_i.

Its marking coordinates F_j(t) are polynomials over k, homogeneous
of weights chi_j. The construction in Section 6 of
[homogeneous marking polynomials](notes/2026-09-07-183653-canonical-weights-and-marking-polynomials.md)
uses fixed homogeneous linear splittings for module, morphism, and mesh
corrections, tensoring with the parameter ring. Apply that argument directly
over k[t_i]. It uses no special binomial relation of the earlier
middle-parameter family. All procedures are finite in categorical degree and
divide by no parameter polynomial.

Independence of the chi_i implies that the only monomial in the t_i
of weight chi_j is t_j. Thus F_j=a_j t_j. Its tangent coefficient
is nonzero because mu_(E_j) has nonzero ordinary Hochschild class and
projective restriction identifies that class with the mesh parameter. Scalar
extension preserves the nonzero indicator class. Hence

```text
F_j(t)=a_j t_j,       a_j∈k*, for every j∈I.           (5)
```

This is a statement about the entire family, not only its tangent map.
It rules out higher powers and mixed parameter terms. Every marking is
therefore realized by the corresponding binary fibre of (4). Its product
coefficients remain zero or one regardless of the values a_j. The
object-fixing classification uses only which mesh parameters are nonzero.

## 6. The basis of the original basic algebra

Set t_i=1 when i∈M(A), and t_i=0 otherwise. Denote that fibre
by B. Formula (4) says that its displayed ray-labelled basis contains
the primitive identities and has every product zero or exactly one
basis element, with coefficient one.

The fibre has graded module category C and marking M(A) by (5).
The object-fixing binary classification in Section 2 gives an algebra
isomorphism B≅A after restriction to the original projectives. An algebra
isomorphism transports endpoint-unit orbits, so the transported basis contains
exactly one representative of every nonzero ray of A. The projective
labels make its identities the designated primitive identities.

For each pair of primitive endpoints, intersections with two-sided ideals
are members of the uniserial endpoint subbimodule chain. Every ray transversal
is therefore adapted to every two-sided ideal, as proved in the
projective-ray comparison, Section 2. In particular its intersection with
(rad A)^n is a basis for every n≥0. This concludes the basic
theorem. It does not identify A with kP when its marking is
nonempty; some zero P-products in (4) can have nonzero vector products.

## 7. Original nonbasic matrix sizes

For arbitrary A over the same k, choose its basic algebra B and
retain its actual split semisimple block sizes n_i. Elementary Morita
theory identifies A with the rectangular block enlargement having block
(i,j) equal to Mat_(n_i×n_j)(e_i B e_j).

For every basic basis element b∈e_i B e_j and indices
1≤alpha≤n_i, 1≤beta≤n_j, take its single-entry block matrix
E_(i,alpha;j,beta)(b). These matrices form a basis. Their multiplication is

```text
E_(i,alpha;j,beta)(b) E_(l,gamma;m,delta)(c)
 = 0                                      if (j,beta)≠(l,gamma),
 = E_(i,alpha;m,delta)(bc)                 otherwise.
```

The basic normed rule makes the latter zero or one basis element.
The matrices E_(i,alpha;i,alpha)(e_i) are the primitive identities. Each
primitive endpoint corner is the corresponding basic corner, so its ray
transversal is preserved. Radical powers are the same block enlargement
of (rad B)^n; thus radical adaptation is preserved as well. The sizes
n_i are those of the original A, not arbitrary Morita-equivalent sizes.

## 8. Proof inputs and source boundary

The links below are mathematical proof inputs, not substitutes for proof
checking. Their indicated sections, and the dependencies actually used there,
are part of this assembled argument.

| Input | Exact proof location and scope |
| --- | --- |
| Graded module category and projective rays | [Projective-ray comparison](notes/2026-09-07-151801-projective-ray-comparison-without-zero-detection.md), §§1–6; characteristic-free, actual A. |
| Scalar removal for a normalized category | [General proof](COMPLETE-PROOF.md), Part E; conditional on the already normalized category and its constructed periodic structure. |
| Positive mesh correction spaces | [Type A](notes/2026-09-07-131959-type-a-periodic-obstructions-in-characteristic-two.md), [type D](notes/2026-09-07-134233-exact-characteristic-two-type-d-mesh-obstructions.md), [type E](notes/2026-09-07-140953-exact-characteristic-two-exceptional-mesh-obstructions.md), and [deletion-brick refinement](notes/2026-09-07-173938-exact-deletion-brick-boundary-for-residual-models.md); explicit characteristic-two calculations, no imported table. |
| Normal form and binary parameters | [Intrinsic marking](notes/2026-09-07-150607-intrinsic-periodic-marking-in-characteristic-two.md); [binary forms](notes/2026-09-07-154130-binary-mesh-forms-and-split-prime-field-models.md), §§2–6; fixed realized C and original projective labels. |
| Polynomial lifts and compatible weights | [Positive deformation lifting](notes/2026-09-07-163622-positive-deformations-and-a-multiplicative-candidate.md), §§2–4; [weight lifting and polynomial normalization](notes/2026-09-07-183653-canonical-weights-and-marking-polynomials.md), §§2–4,6. |
| Ordinary positive HH² and primitive characters | [Hochschild restriction](notes/2026-09-07-190740-positive-hochschild-classes-and-projective-loop-support.md), §§1–3; fixed field and realized companion. |
| Integral reduction and Bocksteins | [Fixed integral algebra](notes/2026-09-08-021617-integral-lifts-over-the-fixed-ray-algebra.md), §§2–7; [exponent two](notes/2026-09-08-024021-positive-obstructions-are-bocksteins-of-derivations.md), §§2–6; [coverage](notes/2026-09-08-052404-the-exact-obstruction-to-zero-product-coverage.md), §§1–3. |
| Whole-output freeness | [Square-zero lifting](notes/2026-09-08-115751-square-zero-characters-admit-integral-partial-lifts.md), §§4–6; [whole-output truncation](notes/2026-09-08-133610-loop-truncation-and-local-return-equations.md), §§2–3. |
| Returning cycles and contour geometry | [Primitive returns](notes/2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md), §§3–5,7; [two branches](notes/2026-09-08-063855-two-branches-and-uniqueness-of-controlled-contours.md), §§3–6; [essential alternatives](notes/2026-09-08-115751-square-zero-characters-admit-integral-partial-lifts.md), §§1–3, with its explicit local dependencies. |
| Cubic presentation and general transport | [Independent return coefficients](notes/2026-09-08-144106-nondeep-returns-split-off-from-cubic-coverage.md), §§2–5,7, using [cubic presentation](notes/2026-09-08-140605-cubic-truncation-isolates-local-return-equations.md); [cycle elimination](notes/2026-09-08-151514-cubic-coefficients-as-scalar-weights-with-cycle-identifications.md), §§2,4. |
| Final integral saturation | [Returning-arrow rectangles](notes/2026-09-08-154537-returning-arrow-rectangles-give-integral-partial-lifts.md), §§2–7; no new external source or diagram. |
| Normed fibres | [Affine zero-product families](notes/2026-09-08-045217-affine-zero-product-families-and-primitive-critical-characters.md), §§1–3,5, with the zero-span and insertion proofs cited in Section 5 above. |

The specialized literature endpoint is Osamu Iyama's tau-category machinery.
The associated-grading and mesh inputs are *τ-Categories I: Ladders*,
Algebras and Representation Theory 8 (2005), 297–321, DOI
[10.1007/s10468-005-0968-5](https://doi.org/10.1007/s10468-005-0968-5),
Theorems 5.2 and 9.2 and the pairing in 9.2.1. The local derivative
is `references/derived/text/iyama-tau-categories-i.txt`, lines 1017–1059 and
1723–1803; source images of the load-bearing statements are available in
`references/derived/pages/iyama-tau-categories-i/`.
The single-arrow specialization is supplied separately by the dimension-growth
proof for almost split sequences in Part A, Section 7 of
[the general proof](COMPLETE-PROOF.md).

The realization input is *The relationship between homological properties
and representation theoretic realization of artin algebras*, Transactions
of the AMS 357 (2005), 709–734,
[arXiv:math/0307392v1](https://arxiv.org/abs/math/0307392v1), Theorem 3.3,
implication (5)⇒(3),(6). The versioned source is
`references/items/arxiv/math0307392v1/source/TAU4new.tex`, with definitions at
385–407 and theorem at 678–699. Its actual proof also uses its
§§2–3, Iyama I's ladder arguments, *τ-Categories II: Nakayama Pairs and
Rejective Subcategories*, and *τ-Categories III: Auslander Orders and
Auslander–Reiten Quivers*. Local derivatives are respectively
`references/derived/text/iyama-tau-categories-II.txt` and
`references/derived/text/iyama-tau-categories-iii.txt`. The homological branch
also reaches Fossum–Griffith–Reiten, *Trivial Extensions of Abelian
Categories*, Lecture Notes in Mathematics 456 (1975), §3, available as
`references/derived/text/fossum-griffith-reiten-trivial-extensions-abelian-categories.txt`.
Checking independence requires inspecting these used proof branches, not
only matching the realization theorem's statement.

At FGR Proposition 3.3's omitted-proof citation, the needed finite-projective
transpose sequence has the following direct proof. For a finite right module
N over a finite-dimensional algebra Lambda, choose a finite projective
presentation Q1→Q0→N→0. Put T=Tr N and let K be the image of
Q0*→Q1*, where * means duality into Lambda with the module side switched.
Dualize

```text
0 → N* → Q0* → K → 0,
0 → K → Q1* → T → 0.
```

Projective biduality and naturality identify the induced map with evaluation
and give

```text
0 → Ext¹_(Lambda^op)(T,Lambda) → N → N**
  → Ext²_(Lambda^op)(T,Lambda) → 0.
```

Indeed, the second dual sequence identifies the cokernel of Q1→K* with
Ext¹(T,Lambda), and Ext¹(K,Lambda) with Ext²(T,Lambda). The first identifies
K* with the kernel of Q0→N**, proving the displayed sequence. Compatible
presentations give the specialization used in FGR's symmetry proof. The
Tor–Ext identity used in the homological branch follows termwise from
Hom(Q*,I)=I⊗Q for finite projectives Q and injectives I. Detection of a
nonzero final projective in a minimal resolution follows by tensoring with
the semisimple quotient. These elementary proofs supply the exact source
endpoints required here; their scopes are detailed in the
[isolated source audit](notes/2026-09-08-165705-isolated-characteristic-two-proof-and-source-audit.md).

The characteristic-two local reductions do retain explicit finite-type
exclusions: crowns, stars, and the fixed tree families in the linked
contour and proper-product proofs. These are actual diagram arguments
whose factorization checks are supplied there. The argument does not
claim to avoid all cleaving-style reasoning. It imports no old ray-shape
catalogue, fold-isolation theorem, or characteristic-two standard-form theorem.
The ADE mesh calculations also remain part of the proof. There is
no computer search or computational proof certificate.

The [fresh isolated audit](notes/2026-09-08-165705-isolated-characteristic-two-proof-and-source-audit.md)
checked the entire used characteristic-two argument and the recursive source
chain, including the elementary source endpoints above, and found no
mathematical gap or circular normalization dependency. Its precise inspection
scope and resolved packet omissions are recorded there. This is agent proof
checking, not owner checking or formal verification.
