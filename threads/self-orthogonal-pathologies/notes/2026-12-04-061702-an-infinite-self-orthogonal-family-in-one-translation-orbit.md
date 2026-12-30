# An infinite self-orthogonal family in one Auslander–Reiten translation orbit

Date: 2026-12-04T06:17:02+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

**Theorem.** Over any field of characteristic zero there are a finite-dimensional algebra Γ of finite global dimension, an indecomposable right Γ-module V, and an integer L≥2 such that all forward Auslander–Reiten translates of V exist and the modules τᴸʲV, j≥0, are pairwise nonisomorphic and mutually self-orthogonal. Thus a single ordinary translation orbit, and in particular a single ordinary Auslander–Reiten component, contains an infinite self-orthogonal family.

The grading shift below places the component of degree a of X in degree a+t of X⟨t⟩. Cohomological shifts are written with square brackets.

## The graded syzygies and their extensions

Use the positively graded eight-vertex algebra R and graded Gorenstein-projective graph module Z of the 35-level construction. The degree-zero algebra is split semisimple, and R is supported in degrees 0 through 32. Write G_n for the cycle representing ΩⁿZ in its graded complete projective resolution. For n≥10 these are indecomposable without projective summands, the resolution tail is minimal, and ΩG_n=G_{n+1}. Set X_n=G_n⟨2−2n⟩. The module X_n is supported in [0,34]. Its jth projective term before any truncation is supported in [2j,2j+34], for every j≥0. These bounds follow by applying the term estimate of the 35-level construction at n+j and shifting by 2−2n. The ungraded Tate self-extensions of Z are k in cohomological degrees 0 and −1 and zero elsewhere. Minimality, indecomposability and Tate groups

Use the graded symmetric trivial extension S=R⋉(DR)⟨4⟩, where D is vector-space duality with reversal of grading. Its trace evaluates the dual component at 1 and is supported in degree four. In particular the graded Nakayama functor takes a projective generated at (i,c) to the projective at (i,c−4), naturally on maps. Both positive and negative internal degrees occur in S. The dual ideal has degrees −28 through 4.

Induction from R to S is exact on a complete projective resolution of a Gorenstein-projective: after restriction its terms split into the original complex and the internal shift of its Nakayama image, which is exact by total acyclicity and duality. The ungraded Tate self-Hom of Z⊗_R S in degree p is the direct sum of the Tate self-Hom of Z in degrees p and −1−p, with the second space dualized. This follows by induction adjunction and the injective coresolution obtained by applying the Nakayama functor to the opposite tail of the complete resolution. Hence only degrees 0 and −1 occur. [Trivial-extension transfer and its proof](../../auslander-reiten-counterexample/notes/2026-11-28-141957-cyclic-covers-and-simultaneous-tachikawa-witnesses.md#simultaneous-gluing)

Consequently there is a finite set D₀ of internal displacements t for which Z⊗S has nonzero graded stable Hom to (Z⊗S)⟨t⟩[p] for some p. Indeed for each of the two cohomological degrees the ungraded Hom is finite-dimensional and splits into homogeneous parts. This also holds after passage to stable Hom: factoring a homogeneous map through an ungraded free module can be decomposed into factorizations through shifts of graded free modules. The graded induced module Y_n=X_n⊗_R S represents (Z⊗S)⟨2−2n⟩[−n] stably. Choose L≥2 with 4L greater than every absolute value in D₀. For indices n=10+2Lj, the internal displacement between two distinct indices has absolute value at least 4L. Their Y_n therefore have no stable maps in any shift between distinct members and no positive self-extensions. Each Y_n is nonprojective: it has the nonzero shifted stable identity inherited from Z by induction and reduction modulo the dual ideal. Ordinary positive graded Ext agrees with stable shifted Hom here.

## A finite square-zero extension keeping the syzygies

Use right modules as covariant diagrams on the graded covering category of R. Write R(x,y) for its path space from x=(i,c) to y=(j,b), namely e_i R_{b−c} e_j. Translation of a vertex by a number changes just its level. Write I=[−100,160] and J=[−100,120]. Let B be the full interval algebra of R on I. It has finite global dimension because its radical strictly increases the level. A graded resolution of any X_n, or X_n⟨−4⟩, restricts to a projective resolution over B. A generator in I gives its interval projective, while a generator above I restricts to zero. All generators start at level at least −4.

Define a B-bimodule U₀ by taking the shifted dual ideal on the indicated rows and columns:

    e_x U₀ e_y = D R(y,x+4)  if level(y) is in J,
    e_x U₀ e_y = 0          otherwise.

The actions are dual to composition, including translation by four on the input side. Killing the output levels above J is a quotient for the right action, and restriction to I uses interval convexity. Fix a vertex z at level 160 and let L_z be its simple right B-module. Set

    U = U₀ ⊕ ⨁_{level(d)>116} B e_d ⊗_k L_z,
    A = B ⋉ U.

The sum ranges over all vertices d of B with the indicated levels. The left B-action on U is faithful. For a path-space element from x to d with level(x)≤116, take the output vertex y=x+4 in J. Dualizing its action on U₀ evaluates the translated element on the identity at y, so detects it. A nonzero element with input level greater than 116 also has output level greater than 116 and acts nontrivially on e_d in the indicated left projective. Idempotent components reduce arbitrary elements to these checks. It follows that the elements of A annihilating U by multiplication on its left are exactly U.

For X equal to X_n or X_n⟨−4⟩, tensor its restricted B-projective resolution with U₀. At each y in J the resulting complex is the y-component of the full graded resolution tensored with (DR)⟨4⟩. Indeed a full projective generator x contributing at y must have level(x)≤level(y)+28≤148, so truncation has discarded no such generator. The identification respects the differentials. Outside J all these components are zero. The full tensor complex has zero higher homology by total acyclicity. Its degree-zero module is supported in [−32,66], by the bounds on X and the dual ideal. The extra summands of U are left projective and their tensors with X vanish since X_d=0 at all the added input levels d. Thus the tensor complex with U has no higher homology, and its degree-zero module is precisely the restriction of X⊗_R(DR)⟨4⟩. In particular inducing the B-resolution to A gives a finite projective resolution of the ordinary module N(X)=X⊗_B A.

For any two of the X_n, induction adjunction now gives

    Extᵖ_A(N(X_n),N(X_m)) ≅ Extᵖ_gr S(Y_n,Y_m)   for p≥0.

On the left one computes from the B-resolution of X_n into X_m⊕(X_m⊗_B U). On the right one computes from the full graded R-resolution into X_m⊕(X_m⊗_R(DR)⟨4⟩), using exact induction on these resolutions. The targets agree on I and are zero outside it, so the two Hom complexes agree term by term. The ordinary endomorphism ring of N(X_n) surjects onto End_B(X_n) by reduction modulo U. Induction splits the map and the kernel is square-zero, since every such endomorphism lands in N(X_n)U and kills that submodule. Hence N(X_n) is indecomposable. Reduction also recovers X_n. The selected indices give distinct modules since an isomorphism of the X_n would give an isomorphism of the nonprojective Y_n, contrary to stable orthogonality.

## Passing to finite global dimension

View B as the right A-module A/U. Set T=A⊕B and Γ=End_A(T), with multiplication by composition. Let f select the summand B. Then fΓf=B, the left B-module fΓ=Hom_A(T,B) is B⊕B, and Γf=Hom_A(B,T) has components U and B. Here Hom_A(B,A)=U by left faithfulness on U. Multiplication embeds Γf⊗_B fΓ into Γ: on each of the two source columns it identifies a copy of Hom_A(B,T) with the maps given by evaluation at 1, precomposed with A→B or with 1_B. Its image is ΓfΓ and the quotient Γ/ΓfΓ is B, from the upper-left entry A/U.

The ideal ΓfΓ has finite projective dimension as a right Γ-module. Resolve Γf over B and tensor with fΓ, which is projective on the right over Γ and free on the left over B. Thus the quotient also has finite right Γ-projective dimension, as does every finite module over that quotient because B has finite global dimension. For any finite right Γ-module W the multiplication map Wf⊗_B fΓ→W has finite-projective-dimension domain by the same resolution argument. Its kernel and cokernel are annihilated by f since evaluating at f gives an isomorphism. They are modules over the quotient, hence have finite projective dimension. Applying this to the finitely many simples proves that Γ has finite global dimension.

On projectives the functor H=Hom_A(T,−) embeds proj A fully faithfully in proj Γ because A is a summand of T. It thus embeds bounded homotopy categories of projectives fully faithfully. Apply it to the induced resolution of N(X). On the A-summand of T this recovers that resolution. On its B-summand the complex is the B-projective resolution of X tensored with U, since Hom_A(B,e_xA)=e_xU for every x. Both complexes are exact in positive homological degrees by the preceding calculation. Hence the perfect image is an ordinary Γ-module V(X) and the displayed resolutions give projective resolutions over Γ. Their differentials are radical: the original minimal maps strictly increase level in their path coefficients, and H preserves radical maps between the projectives in its image. The modules V(X_n) are indecomposable, and for the selected indices they are pairwise distinct and have mutually vanishing positive Ext by full faithfulness.

## Computing ordinary Auslander–Reiten translation

The first two projectives in the resolution of X_n are generated at levels in [0,36]. At each such vertex both its projective and its injective over A coincide, on their entire supports, with the corresponding modules of the full graded cover of S. For the projective, ordinary path coefficients move levels by at most 32 and the dual ones by −28 through 4. For the injective use the same bounds with the arrows reversed. The added left projectives at d>116 have no component at the input vertices in question, and their output z is outside the supports. All these supports and those of the projectives shifted down four lie well inside J. Thus the identifications preserve path multiplication, including maps of the projectives and their Nakayama images. In particular ν_A applied to the first presentation of N(X_n) is the map between projectives in the first presentation of N(X_n⟨−4⟩). This is precisely the degree-four graded symmetric identification for S at those vertices, with the identical maps after translation.

For a projective P of A there is a natural identification

    ν_Γ H(P) = D Hom_Γ(H(P),Γ) ≅ D Hom_A(P,T) ≅ Hom_A(T,ν_A P).

The first presentation of V(X_n) is minimal and is obtained by H from the corresponding presentation over A. The Nakayama image of its differential is consequently the first projective differential for V(X_n⟨−4⟩). Its kernel computes the ordinary Auslander–Reiten translate by DTr. The second syzygy is V(X_{n+2}): the tail beginning at term two of the R-resolution of X_n⟨−4⟩ is the resolution of G_{n+2}⟨2−2n−4⟩=X_{n+2}, and all the finite resolution functors above agree on those terms. We obtain for every n≥10

    τ_Γ V(X_n) ≅ Ω²_Γ V(X_n⟨−4⟩) ≅ V(X_{n+2}).

The right side is nonzero, so these are nonprojective at every forward step. Taking V=V(X₁₀) gives the assertion on τᴸʲV. In an ordinary almost split sequence connecting a nonprojective to its translate, the middle term is nonzero and its summands provide irreducible arrows, so the entire orbit lies in one connected component.

## Canonical implications

SOP-043 has an affirmative answer even for a single translation orbit over one algebra of finite global dimension. In particular an infinite self-orthogonal family need not disperse among distinct ordinary components after finitely many deletions. The finite intersections proved for [self-injective algebras](2026-12-04-035934-finite-intersection-with-stable-components-over-self-injective-algebras.md) give the boundary in a different ambient class.
