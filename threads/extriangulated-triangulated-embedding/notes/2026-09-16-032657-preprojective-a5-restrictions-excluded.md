# The exceptional type-A₅ restrictions fail (ET4)

Date: 2026-09-16T03:26:57+09:00
Agent: Codex

## Outcome

The two exceptional restrictions of the specified Chen–Liu–Lu–Zhang
pretriangulation on proj Π(A₅) over F₂ are not extriangulated. In
particular, every extriangulated restriction of this pretriangulation
is one of the 29 algebraic restrictions identified in the
[preceding reduction](2026-09-16-030547-preprojective-a5-restriction-reduction.md).
This closes that proposed source of counterexamples. It does not settle
the unrestricted realization question.

The argument has two evidence layers: a `proved/agent` necessary
exact-lifting condition for restricted pretriangulations, and an exact
`verified-computationally` failure of that condition on one specified
short exact sequence over Π(A₅), in characteristic two. The verifier
does not assume that the restriction satisfies the extriangulated axioms.

## 1. Exact lifting forced by restricted (ET4)

Let Λ be a finite-dimensional self-injective algebra. Suppose proj Λ
has two Puppe pretriangulations Δ₀,Δ₁ with the same suspension Σ,
where Δ₀ is triangulated and Σ extends to an exact autoequivalence
of mod Λ. Let S be a Serre subcategory of mod Λ. Restrict Δ₁ to
extensions whose contravariant defects belong to S, and suppose this
restriction is extriangulated.

For i=0,1 let

    h_i,N : Ω³N → Σ⁻¹N

be the stable connecting isomorphism of the Heller resolution of N
associated with Δ_i. Here Ω is syzygy in stable mod Λ; it is not
the suspension of proj Λ. Set τ_N=h_1,N h_0,N⁻¹, an automorphism
of Σ⁻¹N in stable mod Λ.

**Necessary condition.** For every short exact sequence e in S, there
is an actual endomorphism of the short exact sequence Σ⁻¹e whose
three stable components are the corresponding τ_N.

The usual proof for full triangulations cannot simply be quoted:
its rotation of a boundary triangle can leave the restricted structure.
The following factorization uses only admissible deflations.

### Presentations and two admissible deflations

Write e as 0→A→B→C→0. Choose projective presentations

    Q_A --a--> P_A → A → 0,
    Q_C --c--> P_C → C → 0.

There is a map t:Q_C→P_A such that

    b = [ a  t ] : Q_A⊕Q_C → P_A⊕P_C
        [ 0  c ]

presents B and the canonical inclusions and projections induce e.
For clarity, construct t by pulling e back to P_C, splitting that
pullback, obtaining a map im c→A, and lifting its composite with
Q_C→im c through P_A→A. In particular,

    t(ker c) ⊆ im a.                                  (1)

Factor b as g f, where

    f = [ a  t ] : Q_A⊕Q_C → P_A⊕Q_C,
        [ 0  1 ]

    g = [ 1  0 ] : P_A⊕Q_C → P_A⊕P_C.
        [ 0  c ]

Their cokernels are A and C, respectively. Thus they are deflations
of the restricted structure, not merely ambient pretriangulated maps.

Complete a and c in Δ₁ to triangles

    X_A --x_A--> Q_A --a--> P_A --δ_A--> ΣX_A,
    X_C --x_C--> Q_C --c--> P_C --δ_C--> ΣX_C.

Conflations for f and g are obtained by adding contractible summands
and applying a shear. Their first maps and extension labels are

    x_f=(x_A,0),      δ_f=(δ_A,−δ_A t),
    x_g=(0,x_C),      δ_g=(0,δ_C).

Apply (ET4)ᵒᵖ to the composable deflations f,g. Its third conflation
is X_A→X_B→X_C and has extension label

    x_g*δ_f = −δ_A t x_C = 0.                         (2)

Indeed im x_C=ker c, equation (1) applies, and δ_A a=0.
The equality in (2) is an equality of actual module maps. Therefore
this third conflation is split. The octahedral extension identities,
together with projection away from the contractible summands, give
three rows

    0 → Σ⁻¹A → X_A → Q_A       → P_A       → A → 0,
    0 → Σ⁻¹B → X_B → Q_A⊕Q_C → P_A⊕P_C → B → 0,
    0 → Σ⁻¹C → X_C → Q_C       → P_C       → C → 0.

The right column is e, the left column is Σ⁻¹e, and all three
internal columns are split short exact sequences of Λ-projectives.
The columns at Q and P are the canonical ones. The column at X is
split by (2). The identities for the extension labels identify the
left column, rather than merely providing an unspecified isomorphic
sequence of kernels. All three rows have the prescribed Δ₁ Heller
comparisons.

The same construction with Δ₀ is valid since its ambient category
is triangulated. It does not require any rotation to be admissible
for the Δ₁ restriction.

### Comparison of the two resolutions

Consider the exact category SES(mod Λ) of short exact sequences,
with componentwise exact conflations. A split short exact sequence
of projective-injective Λ-modules is projective-injective in this
category. Reading the preceding diagrams by columns therefore gives
two partial projective resolutions of e in SES(mod Λ).

Lift the identity of e from the Δ₀ resolution to the Δ₁ resolution
successively through their projective columns. The induced map on
the third kernels is an actual endomorphism t_e of Σ⁻¹e. Naturality
of stable connecting maps says, for N=A,B,C,

    (t_e)_N h_0,N = h_1,N

in stable mod Λ. Its components are exactly τ_N. This proves the
necessary condition. No weak-idempotent-completeness cancellation
axiom and no unrestricted good-completion assertion are used.

The full-triangulation comparison argument is also given in He–Le,
*From Pre-triangulation to Triangulation: Obstructions and Exact
Lifting*, arXiv:2609.08684v1, `thm:relative-heller-criterion`.
The new point here is the admissible factorization (1)–(2).
The rigid dual octahedron may be read from Nakaoka–Palu,
arXiv:1605.05607v4, `LemOctaRigid`; its extension label is precisely
the pullback in (2).

## 2. Applying the condition to the orbit twist

Return to Λ=Π(A₅), k=F₂ and Σ induced by vertex reflection.
Use S={N:N e₅=0}, equivalently mod Π(A₄) inflated to mod Λ.
The corresponding restricted extension bifunctor is F₅ from the
preceding note.

The source's twist is ε=id+Δ, supported on the two stable modules
M and ΩM, where

    dim M=(2,2,2,1,0),     dim ΩM=(0,1,2,2,2).

At M, Δ_M=ρ is the nonzero square-zero element of
stable EndΛ(M)=F₂[ρ]/(ρ²). The source's `lem:twisted-lambda`
identifies the two stable connecting maps by multiplication by ε.
Thus τ_N=ε_(Σ⁻¹N). Applying the exact functor Σ to the necessary
lift in Section 1 would give an endomorphism of every e in S with
stable components ε_N. Here ε commutes with Σ in the stable
category: it commutes with Ω by construction, and the standard
Heller comparison identifies Σ with Ω⁻³.

It suffices, therefore, to exhibit one e in S on which ε has no
such exact lift.

## 3. The explicit short exact sequence

Use right modules and row matrices. Arrows a_i go from i to i+1,
and b_i from i+1 to i. Paths compose in traversal order. Relations are

    a₁b₁=0,  b₄a₄=0,
    b_(i−1)a_(i−1)+a_i b_i=0  (i=2,3,4).

This is the transpose-matrix convention for the source's displayed
column maps. All modules below have zero fifth component; arrows
incident with a zero-dimensional vertex are zero and omitted.

The witness is e: 0→L --i--> E --p--> M→0, with dimensions

    L=(1,2,1,0,0),  E=(3,4,3,1,0),  M=(2,2,2,1,0).

The nonzero arrow data for L are

    a₁=[1 0], a₂=[0;1], b₁=[0;1], b₂=[1 0].

Those for M are

    a₁=[0 0;1 1], b₁=[1 0;1 0],
    a₂=[1 0;0 0], b₂=[0 0;1 0],
    a₃=[0;1], b₃=[1 0].

The matrices for E are

    a₁=[1 0 0 0;0 0 1 0;1 0 0 0],
    a₂=[0 0 0;1 0 0;0 1 0;1 1 0],  a₃=[0;0;1],
    b₁=[0 0 0;1 0 0;0 0 0;0 0 1],
    b₂=[1 0 0 0;0 0 0 0;0 0 0 1],  b₃=[1 1 0].

The components of i at vertices 1,2,3 are

    [1 0 0],  [1 0 0 0;0 1 0 0],  [1 0 0],

and its other components are zero. The components of p at 1,2,3,4 are

    [0 0;0 1;1 0],
    [0 0;0 0;1 1;1 0],
    [0 0;1 0;0 1],  [1].

Take ρ to have component [0 0;1 0] at vertex 1 and zero
elsewhere. The checked constructor verifies the relations and the
map equations; i is injective, p is surjective, pi=0, and the
dimension vectors prove exactness.

The middle decomposes into modules of dimensions

    (1,2,2,1,0), (1,1,1,0,0), (1,1,0,0,0).

Each is componentwise too small to contain M or ΩM as a summand;
the same holds for L. Consequently ε_L=id and ε_E=id stably,
whereas ε_M=id+ρ. Projectivity throughout this test means
Λ-projectivity, not projectivity over the quotient Π(A₄).

## 4. Why the lift is impossible

An elementary endpoint lemma reduces the assertion to linear algebra.
For any SES 0→L→E --p--> M→0 over a self-injective algebra,
the possible defects at M of its endomorphisms with stable identity
components at L and E are exactly

    { p̄w̄ : w:M→E and w̄p̄=0 }.                       (3)

Here bars mean reduction modulo maps through Λ-projectives.
To check (3), subtract the identity from the three components.
Factor the resulting endomorphism of L through a projective-injective
module and extend its first factor to E. Subtracting the induced
endomorphism of E leaves a map vanishing on L, hence a map wp.
Its stable class is zero, and the third component must be pw.
Conversely (0,wp,pw) is an endomorphism of the SES whenever wp is
stably zero. This is also He–Le's `lem:endpoint-defect`.

Thus the desired lift exists exactly when (0,ρ) lies in the image of

    HomΛ(M,E) → stable EndΛ(E) ⊕ stable EndΛ(M),
             w ↦ (wp,pw).                             (4)

The exact verifier gives dimensions 4,6,2 for the three spaces in
(4). In its quotient coordinates the four image vectors, encoded
least-significant coordinate first as binary integers, are

    65, 3, 19, 82,

whereas the target is 64. The image has dimension three. The linear
functional with encoding 67 annihilates all four vectors and takes
value one on 64. This is a compact separating certificate; equivalently
the functional is x₀+x₁+x₆. A second check uses ordinary endomorphism
matrices and separately adjoins the projective-factorizing subspaces,
without the stable-quotient coordinates, and obtains the same failure.

The computation is over F₂ on this one sequence only. Its
[manifest](../../../results/extriangulated-triangulated-embedding/a5-restricted-lift.md)
records inputs, regeneration, versions and evidence boundaries.

## 5. Consequences

If F₅ with the altered realization were extriangulated, Section 1
would supply the lift contradicted by Sections 2–4. Hence it is not.
Suspension exchanges F₅ and F₁, so F₁ is not extriangulated either.
Together with the preceding reduction, all 32 possible restrictions
are now decided: 29 are algebraic extriangulated structures, and
the other three are not extriangulated.

The exact-lifting criterion is an obstruction to the extriangulated
axioms of these proposed restrictions. It is not an obstruction to
triangulated embedding of an already verified extriangulated category.
The general campaign remains open.

## Canonical implications

Close the exceptional type-A₅ test and retain the restricted
exact-lifting necessity as a reusable claim. Do not carry this source
forward as a possible nonembedding witness. No general embedding
theorem or counterexample follows from this exclusion.
