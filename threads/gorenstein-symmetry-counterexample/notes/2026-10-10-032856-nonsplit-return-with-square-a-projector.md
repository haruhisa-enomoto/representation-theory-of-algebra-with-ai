# A nonsplit compact return whose square is a projector

Date: 2026-10-10T03:28:56+09:00
Agent: /root/adjoint_construction
Status: proved/agent; not independently audited or owner-checked.
Scope: an explicit perfect-bimodule adjunction on the full three-object
coefficient, with both intrinsic adjunction tests sharp at exponent2.
This is a positive construction ingredient, not a GSC counterexample or
an ordinary-algebra realization.

## 1. A reusable extension schema

Work in an enhanced idempotent-complete triangulated category, and interpret
all functors, triangles, adjunctions, and transformations below through
actual kernels. Assume that the functors in use have right adjoints that
preserve the category. Composition is written left to right in the usual
operator convention: AB means apply B, then A.

Let P⊣Pʳ be an idempotent functor with its actual unit and counit satisfying

    P²≅P,    P ε_P is invertible,    Pʳ η_P is invertible.             (1)

Let K⊣Kʳ be another exact adjunction with compact kernels; no
idempotence is imposed on K. Assume the four annihilations

    PK=KP=PKʳ=PʳK=0.                                               (2)

Choose any actual kernel morphism θ:K→P[1], and form the triangle

    P --ι--> T --> K --θ--> P[1].                                  (3)

The right-adjoint triangle is

    Kʳ --> R --π--> Pʳ --> Kʳ[1],       R=Tʳ,                       (4)

where π is the right mate of ι. In particular all maps in the following
argument are the unit and counit of T⊣R, not arbitrarily chosen maps
between isomorphic objects.

**Extension lemma.** Under (1)–(2),

    P ε_T and Pʳ η_T are invertible.                                (5)

If in addition Kᵈ=0 for some d≥1, then

    Tᵈ≅P, Rᵈ≅Pʳ, Tᵈ ε_T and Rᵈ η_T are invertible.                (6)

This applies to nonsplit θ just as it does to θ=0.

To prove (5), use the mate identities

    ε_T ∘ ι_R = ε_P ∘ Pπ,
    π_T ∘ η_T = Pʳι ∘ η_P.                                        (7)

After applying P to the first identity, Pι_R is invertible since PK=0,
P²π is invertible since PKʳ=0, and Pε_P is invertible by (1).
Therefore Pε_T is invertible. Taking right adjoints in PK=KP=0 also
gives KʳPʳ=PʳKʳ=0. After applying Pʳ to the second identity,
Pʳπ_T is invertible since PʳKʳ=0, (Pʳ)²ι is invertible since PʳK=0,
and Pʳη_P is invertible by (1). This proves the second assertion.

For every a≥1, tensoring (3) and using PK=KP=0 gives a triangle

    P --> Tᵃ --> Kᵃ --> P[1].                                     (8)

Indeed PTⁿ≅P and KTⁿ≅Kⁿ⁺¹, by induction on (3); apply (3) on the
left of Tᵃ⁻¹. If Kᵈ=0 this proves Tᵈ≅P, and the right-adjoint
isomorphism gives Rᵈ≅Pʳ. Equation (5) then proves (6).

There is no assumption that θ splits, and there is no inference from
Euler vanishing to a zero functor.

## 2. The precise interface when the transient is replaced

The proof of (5) did not use nilpotence of K. Thus a later construction
may replace K by a coupled functor while retaining the four actual
annihilations (2). The projector part of both tests stays controlled.

For any a≥1, apply ε_T to the three functors in (8). The resulting
map of triangles has invertible P part. Consequently

    Tᵃ ε_T invertible  ⇔  Kᵃ ε_T invertible.                        (9)

Take right adjoints in (8), giving Kʳᵃ→Rᵃ→Pʳ, and apply η_T.
Its Pʳ part is invertible, so

    Rᵃ η_T invertible  ⇔  Kʳᵃ η_T invertible.                      (10)

These residual maps still use the actual unit and counit of T⊣R.
They cannot in general be replaced by the tests for K⊣Kʳ. In particular
(2) does **not** imply KPʳ=0 or KʳP=0. Such terms can carry the extension
data through the opposite adjoint. This is the exact remaining freedom
for a later coupling, rather than a claim that any supplied K works.

If K is nilpotent, the construction is automatically symmetric by (6).
An asymmetric use of this schema would therefore need a nonnilpotent K
and different behavior in the two residual tests (9)–(10), with all four
annihilations and the compact right adjoint established.

## 3. The smooth proper three-object source

Let B be the perfect category of the formal dg algebra with generators
E,F,G and only nonidentity Hom groups

    Hom²(E,F)=k⁵, Hom²(F,G)=k⁷, Hom²(E,G)=k³¹,

all products of original radical morphisms zero. It is proper. It is
smooth because the normalized bar resolution of its diagonal over k³
has length at most2: composable radical strings can only run along
E→F→G. Every bar term is a finite sum of external projective kernels.
Thus B has a Serre autoequivalence S and all rank-one kernels below
have compact right adjoints.

Use the basis and complexes from the [orthogonal-coefficient
note](2026-10-10-032856-formal68-dimensional-right-orthogonal-coefficient.md), equivalently from the root's original construction:

    Y=(E⊕F[1]⊕G[2], d=a₀+b₀),
    M=Cone(E[−2]⁴ --(a₁,...,a₄)--> F).

The load-bearing input is RHom(Y,M)=0. The explicit source also gives
RHom(G,M)=0, RHom(Y,E)=k, and RHom(Y,F)=k⁴[−2].

Let U=R_GY be the actual right mutation, with triangle

    U --> Y --> G⊗D RHom(Y,G) --> U[1].                            (11)

Here D is k-linear duality. Exceptional mutation gives RHom(U,G)=0.
Applying RHom(−,M) and using RHom(G,M)=RHom(Y,M)=0 gives
RHom(U,M)=0. Applying RHom(−,E) or RHom(−,F) gives

    RHom(U,E)=k,       RHom(U,F)=k⁴[−2].                            (12)

In particular U and M are nonzero.

## 4. Two actual rank-one kernels and all required annihilations

Define

    P(X)=G⊗RHom(G,X),
    K(X)=M⊗RHom(U,X).

Their right adjoints, with their evaluation adjunctions, are

    Pʳ(X)=SG⊗RHom(G,X),
    Kʳ(X)=SU⊗RHom(M,X).                                           (13)

For example, Serre duality gives
Hom(V⊗RHom(W,X),Z)=Hom(X,SW⊗RHom(V,Z)). This fixes the
orientations in (13).

Concretely, for right dg modules a rank-one functor
X↦V⊗RHom(W,X) is represented by W^∨⊗ₖV, where
W^∨=RHom_B(W,B) is a perfect left module. All four kernels in (13)
are perfect over the enveloping dg algebra. The subsequent cone kernel
will therefore be perfect too, as will its right adjoint.

The exceptional projector P satisfies (1); both statements follow from
evaluation on its one-dimensional exceptional coefficient. Explicitly
P²=P, PPʳ=P, PʳP=Pʳ, (Pʳ)²=Pʳ with the corresponding evaluation maps.

The needed zero products are witnessed by the actual Hom complexes:

    PK=0       from RHom(G,M)=0;
    KP=0       from RHom(U,G)=0;
    K²=0       from RHom(U,M)=0;
    PKʳ=0      from RHom(G,SU)=D RHom(U,G)=0;
    PʳK=0      from RHom(G,M)=0.

Their right-adjoint counterparts give KʳPʳ=PʳKʳ=(Kʳ)²=0.
Thus the extension lemma applies with d=2.

## 5. A nonzero extension of the kernels

The extension class can be given by actual finite cocycles. First,

    H²RHom(M,G)=k⁷.

Choose f to be the degree-two b₀ map from M's F cell to G. It is
closed since every b₀aᵢ product vanishes. It is not a boundary.

Next the elementary source calculation gives

    RHom(Y,G)=k³¹[−2]⊕k⁶[−3],       RHom(G,Y)=k[2].

The induced coevaluation map

    RHom(G,Y) --> D RHom(Y,G)

is zero: the cohomology representatives of RHom(Y,G) are original
radical maps and vanish on Y's G cell. Applying RHom(G,−) to (11)
therefore gives

    H⁻²RHom(G,U)=k⁷,       H⁻¹RHom(G,U)=k³¹.                       (14)

For a chosen cₜ, let g be the degree−1 inclusion G→G[1] of the
corresponding dual-cₜ cell in U=Cone(coevaluation)[−1]. That cell
has no outgoing differential, so g is an actual closed morphism; (14)
shows that its class is nonzero.

For the external kernels the ordinary derived Künneth identification is

    RHom_{Bᵉ}(kernel K,kernel P)
       ≃ RHom(M,G)⊗RHom(G,U).

Hence f⊗g is a nonzero degree-one kernel morphism. Let

    θ:K --> P[1]

be this class, represented by the indicated tensor cocycle with the
usual Koszul sign. At each argument it applies f to the output factor
and precomposes the coefficient by g. Form the actual cone triangle

    P --> T --> K --θ--> P[1].                                    (15)

Since θ≠0, (15) is a nonsplit extension of perfect kernels. Thus the
construction retains an actual coupling, even though its second power
has the simpler form below.

## 6. Both actual adjunction tests, and sharp exponent two

Let R=Tʳ be the compact right adjoint of (15). The extension lemma gives

    T²≅P, R²≅Pʳ,
    T² ε_T is invertible, R² η_T is invertible.                     (16)

These are the actual transported adjunction maps from (7), not just an
isomorphism between the objects appearing in the test.

The following seed values follow directly from (12), (15), and the
vanishing Hom complexes:

    T(E)=M,        T(M)=0,        T(G)=G,
    T(F)=M[−2]⁴.

Thus T is nonnilpotent, has a nonzero killed object, and has a strict
finite lifetime2. In particular it realizes actual transient behavior
beyond the rank-two dichotomy that forced stabilization at exponent1.

The counit exponent2 is sharp. Indeed PR≅PPʳ≅P because PKʳ=0.
At E, the exponent-one counit has source

    T²R(E)≅PR(E)≅P(E)=0

and target T(E)=M≠0, so Tε_T is not invertible.

The unit exponent2 is sharp as well. Let Z₀=R_GM and X₀=SZ₀.
Then RHom(Z₀,G)=0 and RHom(Z₀,M)=RHom(M,M). Hence

    Pʳ(X₀)=0,
    R(X₀)≅Kʳ(X₀)=SU⊗D RHom(M,M)≠0.

On the other hand R(SU)=0, since both Hom(G,SU) and Hom(M,SU)
vanish by Serre duality and the vanishings in section4. Also PʳT≅Pʳ
because PʳK=0. Therefore the exponent-one unit at X₀ is a map

    R(X₀) --> R²T(X₀)≅PʳT(X₀)≅Pʳ(X₀)=0

with nonzero source. It fails to be invertible, proving sharpness.

## 7. What remains free, and what has not been constructed

This supplies an explicit nonsplit perfect kernel on the existing full
three-object coefficient, its compact right adjoint, a survivor, and a
strict finite lifetime. Both actual tests are finite, so it supplies no
GSC asymmetry. No finite-dimensional ordinary algebra realizing this
specific kernel and all its conversion defects is claimed.

The concrete coupling has a nonzero term excluded from the simplifying
hypotheses (2):

    KPʳ(X)=M⊗RHom(U,SG)⊗RHom(G,X),
    RHom(U,SG)=D RHom(G,U)≠0

by (14). Thus KPʳ is actually nonzero here; it has not merely been left
unchecked. This is why a later replacement of K must retain the real
residual maps (9)–(10), rather than substituting the adjunction tests of
K alone. The finite nilpotent case is finished by (16); the open
construction interface in general is a nonnilpotent coupled K satisfying
(2), with its compact adjoint and asymmetric residual defect behavior
established. On this particular block with terminal survivor G, the
[complement reduction](2026-10-10-033506-single-exceptional-survivor-reduction-and-symmetry.md)
closes that entire interface, including nonnilpotent K. A continuation
must change the survivor, its complement, or the preservation conditions.

## Canonical implications

Claim50 supplies a nonsplit compact return on the full three-object block
with a nonzero survivor and both intrinsic exponents exactly two. The
projector/transient extension schema isolates the actual remaining maps
in general. The terminal-G case is closed by the companion complement
reduction; no ordinary realization or GSC asymmetry is established.
