# Durable claims: gorenstein-symmetry-counterexample

### 1. Cummings enlargements have two infinite regular injective dimensions

Status: proved/agent

Statement: Let C be a nonzero basic finite-dimensional algebra over an
algebraically closed field, U the sum of its simple right modules, and
E the product of one dual-number algebra per simple, acting on U through
its semisimple quotient in the corresponding components. Then
T=[[C,0],[U,E]] has id(_T T)=id(T_T)=infinity. In particular this holds
for the Cummings enlargement of the OpenAI finitistic-dimension example
and for its opposite.

Evidence: [Corner Ext and zero-finitistic-dimension argument](notes/2026-10-07-094556-square-zero-dual-regular-test.md).

Dependencies: none.

### 2. Evaluation cones decide each side of a square-zero extension

Status: proved/agent; not independently audited or owner-checked

Statement: Let B be a finite-dimensional algebra of finite global dimension
on both sides, X a finite B-bimodule, and R=B semidirect X with X^2=0.
Let K_r=cone(DX tensor_B^L X -> DB) and
K_l=cone(X tensor_B^L DX -> DB), using evaluation
(phi,x)(b)=phi(xb) and (x,phi)(b)=phi(bx), respectively.
Then id(_R R)<infinity iff K_r tensor_B^L X^a=0 for some a>=0;
id(R_R)<infinity iff X^a tensor_B^L K_l=0 for some a>=0.
All powers are derived, with X^0=B.

The same tensor-power conditions characterize right and left dual perfection
of the dg algebra B⋉X when X is a finite nonpositive B-bimodule complex
perfect over B^op⊗_k B. The differential preserves X, its multiplication
is zero, and the cones use the canonical graded evaluation maps.

Evidence: [Dual-regular-module specialization of Minamoto--Yamaura](notes/2026-10-07-094556-square-zero-dual-regular-test.md); [The dg inflation criterion, relative bar resolution, and actual dual cone](notes/2026-10-15-151114-single-columns-and-kronecker-dg-quotients.md).

Dependencies: none.

### 3. Anisotropic rank-two Euler forms force symmetric adjunction tests

Status: proved/agent

Statement: Let D be idempotent-complete with finite total Hom spaces,
dim_Q K0(D)_Q=2, every nonzero indecomposable of nonzero rational class,
and anisotropic rational Euler quadratic form. For every exact adjunction
F⊣G with counit ε and unit η, some F^aε is invertible if and only if
some G^bη is invertible. If either holds, either both functors are actually
nilpotent, or Fε and Gη are invertible and both kernel filtrations stabilize
at their first powers.

Evidence: [Actual orthogonals, adjoint images and the category of mortal objects](notes/2026-10-10-031320-rank-two-euler-form-and-adjunction-symmetry.md).

Dependencies: none.

### 4. All free graded Kronecker sources have symmetric intrinsic tests

Status: proved/agent; not independently audited or owner-checked

Statement: Over any field, let D be the perfect category of two exceptional
objects with any finite number r of forward homogeneous arrows, no reverse
arrows and zero differential. For every perfect-kernel adjunction F⊣R,
with actual counit ε and unit η, some F^aε is invertible if and only if
some R^bη is invertible. If r≥3, or r=2 with distinct arrow degrees,
this holds for every exact adjunction; if either test holds, either both
functors are nilpotent, or both tests hold after one iteration and both kernel
filtrations stabilize after one iteration. For r=2 with equal degrees, every perfect-
kernel endofunctor has a stabilized kernel filtration without assuming
an eventual test. No K0 condition is imposed. Additional seeds in
ordinary-algebra transfers are not decided by this intrinsic theorem.

For an ordinary Kronecker path algebra C and any finite nonpositive
C-bimodule complex X perfect over C^op⊗_k C, the split dg square-zero
extension C⋉X consequently has symmetric left/right dual perfection.
The differential of X need not vanish.

Evidence: [Unsigned cohomology and the two-degree polynomial argument](notes/2026-10-10-035351-graded-kronecker-orthogonality-and-adjunction-symmetry.md);
[tame kernel stabilization and the finite-type boundary](notes/2026-10-10-035739-tame-kronecker-kernel-stabilization-and-adjunction-symmetry.md); [Complex square-zero coefficients and the actual adjunction tests](notes/2026-10-15-151114-single-columns-and-kronecker-dg-quotients.md).

Dependencies: 2.

### 5. A finitely presented source has an exact asymmetric compact adjunction

Status: proved/agent, using the identified literature finite-presentation theorem

Statement: Let k be any field of characteristic different from 2 and G be the Abels upper triangular 4×4 group over Z[1/2],
with diagonal (1,2^a,2^b,1), modulo its central integral E14 subgroup,
and R=kG. Conjugation by diag(2,1,1,1) induces an epimorphism ψ:G→G
with central kernels N_n≅C_(2^n). The ordinary algebra R is finitely
presented. For e_n=|N_n|^−1Σ_(g∈N_n)g and P_n=R(e_n−e_(n+1)),
H=R_ψ⊗_R− and J=Res_ψ are exact compact adjoints on Perf(R), with
actual counit HJ→Id an isomorphism. The nonzero finitely generated
projectives P_n satisfy HP_0=0, HP_(n+1)=P_n, and JP_n=P_(n+1).
Every opposite eventual unit fails. All P_n have infinite k-dimension.
Every k-linear exact U:Perf(R)→D with finite-dimensional End_D(U R)
kills every P_n; the same holds after any fixed compact coefficient.
Over Q, R is not homologically smooth. R⊗E remains nonsmooth for every nonzero ordinary algebra E, every nonzero proper dg algebra E, and every nonzero smooth dg algebra E. Hence none can be a derived localization of a smooth encoder. No finite-dimensional asymmetric adjunction is asserted.

Evidence: [Abels source, exact adjunction and proper-target obstruction](notes/2026-10-10-085519-abels-finitely-presented-exact-compression.md);
[all-field central-commutator strengthening](notes/2026-10-10-090049-abels-all-fields-and-central-commutators.md);
[rational nonsmoothness and localization obstruction](notes/2026-10-10-090314-abels-source-nonsmoothness-and-derived-localization.md);
[all ordinary tensor coefficients and smooth dg coefficients](notes/2026-10-10-092927-ordinary-tensor-products-reflect-homological-smoothness.md);
[primary explicit presentation](notes/2026-10-10-092927-abels-primary-presentation-and-natural-filling.md).

Dependencies: none.

### 6. Cosyzygy monomorphisms give Wakamatsu counterexamples with prescribed positive pd and id one

Status: proved/agent; not independently audited or owner-checked

Statement: Let S be symmetric, N a basic nonprojective self-orthogonal
right module without projective summands, A=End_S(S⊕N), and
W=Hom_S(S⊕N,S), using basic source representatives. Write
0→C_n→I^n→C_(n+1)→0 for the minimal injective coresolution of A_A,
with C_0=A. For every n≥0, put B_n=[[A,0],[C_n,k]] and
T_n=jW⊕(I^n,k,C_n→I^n). Then T_n is Wakamatsu tilting but not
classical tilting, pd_(B_n)(T_n)=n+1, id_(B_n)(T_n)=1, and
|T_n|=|W|+1<s(B_n). Its end algebra E_n has right little finitistic
dimension at most two, id(_E_n T_n)=infinity, and both regular injective
dimensions infinite. Thus neither the full endpoint nor its natural
module supplies the required finite side for this GSC transfer.

Evidence: [Construction, all-degree Wakamatsu conditions and endpoint bound](notes/2026-10-10-145831-mixed-wakamatsu-dimensions-and-cosyzygy-monomorphism-lifts.md);
[infinite simple resolution and both endpoint regular dimensions](notes/2026-10-14-052642-finite-global-dimension-hosts-force-a-finite-end-algebra.md).

Dependencies: homological-implications:2; openai-homological-counterexample-audit:4.

### 7. Finite endomorphism-side injective dimension gives a direct self-orthogonal-module GSC test

Status: proved/agent; not independently audited or owner-checked

Statement: Over any field, let U_A be finite self-orthogonal, E=End_A(U),
d=pd(U_A)<infinity and t=id(_E U)<infinity. Then id(_E E)<=d+t.
If pd(_E U)=infinity, in particular if |U|>s(A), then id(E_E)=infinity;
E itself is an ordinary GSC counterexample. No Wakamatsu or faithful-
balance hypothesis is required. Universally over each fixed field,
GSC is equivalent to finite pd(_E U) for every U satisfying these mixed
hypotheses. This does not imply that an arbitrary such U is tilting.

If additionally id(A_A)<infinity, the same hypotheses unconditionally
give |U|<=s(A). If gl.dim A<infinity, the stronger conclusion
gl.dim E<=d+t holds, without any summand-count hypothesis. Thus no
finite-global-dimension host gives an asymmetric endomorphism algebra
by this mixed criterion. Finiteness of id(_E U) is not automatic for a
finite-pd self-orthogonal U; other GSC conversions are not excluded.

Evidence: [Regular coresolution, mixed-dimension equivalence and finite-id host restriction](notes/2026-10-10-153708-pretilting-endomorphism-transfer-and-finite-id-host-obstruction.md);
[strong generation and the finite-global-dimension end-algebra bound](notes/2026-10-14-052642-finite-global-dimension-hosts-force-a-finite-end-algebra.md). · [Morita contexts and a Frobenius-corner descent](notes/2026-12-08-131725-the-injective-cogenerator-test-in-a-two-by-two-morita-context.md)

Dependencies: boundedness-counterexample:80.

### 8. A proper projective support descends GSC asymmetry to a smaller corner

Status: proved/agent; not independently audited or owner-checked

Statement: Let R be finite-dimensional, e a non-full idempotent, and
C=eRe. If id(_R R)=n<infinity and DR belongs to thick(eR) inside perf R,
then id(_C C)<=n and id(C_C)=infinity. Thus the smaller corner is itself
a GSC counterexample.

Evidence: [Support lemma and proper-corner descent](notes/2026-10-10-165910-regular-support-descent-and-zero-pairing-bridge-obstruction.md), sections 1–2.

Dependencies: 7.

### 9. GSC failure has a finite certificate and specializes to prime fields

Status: proved/agent; not independently audited or owner-checked

Statement: An N-dimensional ordinary algebra with id(_A A)≤d and
id(A_A)=∞ over any field yields an N-dimensional counterexample with
the same finite-side bound over some finite field, of the same
characteristic when the original characteristic is positive. A
counterexample also exists over the prime field of the original
characteristic, allowing an increase of dimension by restriction of
scalars. A characteristic-zero counterexample would give counterexamples
over F_p for every sufficiently large p, with fixed dimension and finite-side
bound after descent to Q. The finite certificate consists of a projective
resolution of DA of length ≤d and a nonzero Ext_A^(d+1)(Y,A), for finite
right Y. No field, size, or dimension bound for finding one is asserted.

Evidence:
- [Finite splitting and cochain certificates, specialization, and scalar restriction](notes/2026-10-13-213906-finite-certificates-and-prime-field-specialization.md).
- [External statement comparison](../homological-implications/notes/2026-10-23-075749-october-literature-comparisons-and-citation-updates.md#gorenstein-symmetry-reductions): Tang, [hexagon:2610.00397v1](https://hexagonmath.org/2610.00397v1), reports the prime-field reduction with an exact-finite-dimension refinement. That refinement and the external proof remain unverified here.

Dependencies: none.

### 10. Unequal integral Cartan row lattices force both regular infinities

Status: proved/agent; not independently audited or owner-checked

Statement: Let A be finite-dimensional split basic over k, with primitive
idempotents e_i, and C_ij=dim_k e_iAe_j. Write L(C) for the integer
lattice generated by the rows. If either regular injective dimension is
finite, then L(C)=L(C^t). Equivalently, inequality of these lattices forces
both regular injective dimensions to be infinite. No nonsingularity
assumption on C is required; equality is only a necessary condition.

Evidence: [Smith factors and the actual injective dimension vectors](notes/2026-10-14-072344-cartan-lattices-close-the-initial-deletion-and-isolate-a-third-cosyzygy.md).

Dependencies: none.

### 11. Unitizers of right ideals in weakly symmetric algebras

Status: proved/agent; not independently audited or owner-checked

Statement: Let R be a finite-dimensional Frobenius algebra over any field with trivial Nakayama permutation. For every nonzero right ideal X, the algebra k·1_R+Ann_left,R(X) has either two infinite regular injective dimensions or two equal finite regular injective dimensions at most one.

Evidence: [Symmetric classification, zero-support socles and projective-source triangles](notes/2026-10-15-003150-symmetric-unitizer-exclusion-and-the-frobenius-trace-test.md);
[weakly symmetric Nakayama duality and the actual unitizer identification](notes/2026-10-15-005457-nakayama-support-and-weakly-symmetric-unitizers.md).

Dependencies: none.

### 12. A left-projective square-zero ideal forces regular-side descent

Status: proved/agent

Statement: Let R=B⋉X be a split square-zero extension of finite-dimensional
algebras with X projective as a left B-module. For right little finitistic
dimension f, one has f(B)≤f(R)≤f(B)+s(B), where s(B) counts simple types.
Finite id(_R R) forces finite id(_B B). If also id(R_R)=∞ then
id(B_B)=∞. Finite regular dimension need not descend without the algebra section, even when X is also projective over R on the left and X⊗_B X=0.

Evidence: [Induction, stabilized tensor supports and the regular dual cones](notes/2026-11-18-111020-left-projective-square-zero-ideals-preserve-finitistic-finiteness-and-force-descent.md) · [The nonsplit counterexample](../gorenstein-symmetry-proof/notes/2026-12-05-095619-which-finiteness-properties-descend-across-a-left-projective-square-zero-ideal.md).

Dependencies: none.

### 13. Adjoining one primitive vertex to the 336-dimensional algebra forces both regular dimensions to be infinite

Status: proved/agent

Statement: Over any characteristic-zero field, let R be the 336-dimensional five-vertex algebra. Every finite-dimensional A with eAe≅R and 1−e primitive has both regular injective dimensions infinite. The left dimension is still infinite with several additional types if all but one of their right projectives restrict to the thick subcategory generated by R and finitely many dual returning points. More generally, under the one-primitive hypothesis, for any old corner R, infinite left regular dimension follows if R has finite left modules Nⱼ of unbounded finite projective dimension and a perfect left complex B outside the bounded injective complexes with RHom_R(Nⱼ,B)=0 for every j.

Evidence: [The last new projective, point orthogonality and the induced point complex](notes/2026-12-02-023320-one-additional-primitive-vertex-cannot-repair-the-five-vertex-algebra.md), and [the earlier paired-source special case](notes/2026-11-18-121526-every-paired-source-over-the-five-vertex-core-has-two-infinite-regular-dimensions.md).

Dependencies: none.

### 14. Arbitrarily many primitives have finite right and infinite left injective dimension with only five infinite right primitives

Status: proved/agent

Statement: For r≥1 a connected ℚ-algebra of dimension 336+61r has r right primitive projectives of id three and r of id eight, with infinite left primitive id at the same 2r vertices. Its remaining 3r new projectives are injective on both sides. Exactly five original right primitive projectives have infinite id. The ideal-graded determinant is (1+y²)^r, and deleting all five original vertices gives regular id three on both sides.

Evidence: [The connected block construction, the exact dimension formulas and the opposite raising orbit](notes/2026-11-18-122539-arbitrarily-many-regular-summands-with-right-dimensions-three-and-eight-and-infinite-left-dimension.md).

Dependencies: none.

### 15. Shaul’s two-sided noetherian counterexample

Status: proved/literature

Statement: Over every field k of characteristic different from 2 there is a two-sided noetherian, non-Artinian k-algebra A with left regular injective dimension 1 and right regular injective dimension ∞. It admits a k-central dualizing bimodule of injective dimension at most one on both sides. Injectives generate the unbounded derived category of left A-modules and fail to generate that of right A-modules. Its big finitistic projective dimension is finite on the left and infinite on the right.

Evidence: [Shaul v1 proof and side conventions](notes/2026-11-25-233133-shaul-noetherian-gorenstein-asymmetry.md).

Dependencies: none.

### 16. Endomorphism enlargements of the Cummings algebra

Status: proved/agent

Statement: Let B be the Cummings enlargement of a basic finite-dimensional algebra C over an algebraically closed field, with leaf idempotents pᵢ and leaf rings Hᵢ=k[εᵢ]/(εᵢ²). For a finite right B-module X, End_B(B⊕X) has infinite left regular injective dimension if any Xpᵢ is Hᵢ-projective. This holds for every brick X when C has at least two simples. If X is generated by its leaf components and both regular dimensions of C are infinite, both regular dimensions of End_B(B⊕X) are infinite.

Evidence: [Leaf induction, brick supports and simultaneous repairs](notes/2026-11-25-234746-repairs-of-the-asymmetric-injective-generation-example.md).

Dependencies: none.

### 17. A mixed Cummings generator resolves the injectives at every original projective

Status: proved/agent

Statement: In the setting of claim 16 let G be the sum of B, the old-vertex right injectives Iᵢ=D(Bcᵢ), and the inflated old right simples Sᵢ. Over A=End_B(G), the right injective indexed by each old projective is projective, and each indexed by a leaf projective has projective dimension at most one. The left regular A-module has finite injective dimension exactly when every τ_B Iᵢ and τ_B Sᵢ has a finite add(G)-resolution preserved by Hom_B(G,−). Here τ_B Sᵢ is the right coinduction of τ_C Sᵢ from the old corner.

Evidence: [The leaf quotient, lifted maps and the two remaining translate families](notes/2026-11-25-234746-repairs-of-the-asymmetric-injective-generation-example.md#a-mixed-generator-with-a-partial-finite-side-construction).

Dependencies: 16.

### 18. Asymmetry of the mixed generator descends to the right-socle quotient

Status: proved/agent

Statement: For the algebra A=End_B(G) in claim 17, put O=C/soc(C_C). On either side, finite regular injective dimension of A implies finite regular injective dimension of O, and finite little finitistic dimension of O implies finite little finitistic dimension of A. Any violation of symmetry by A descends to O in the same orientation. Finite left regular injective dimension of A also implies finite left O-injective dimension of rad C.

Evidence: [Both descent implications and the finite-projective-dimension bounds](notes/2026-12-02-040858-both-regular-dimensions-of-the-mixed-cummings-generator-descend-to-the-socle-quotient.md) and [the quotient by the old simples and both corner restrictions](notes/2026-11-26-001720-a-socle-quotient-of-the-core-detects-asymmetry-of-the-mixed-generator.md).

Dependencies: 17, gorenstein-symmetry-proof:8.

### 19. Both socle quotients of the line simulator satisfy Gorenstein symmetry

Status: proved/agent

Statement: Let R have split basic directed finite-dimensional diagonal algebras B,E over a field, arbitrary off-diagonal bimodules, and both off-diagonal products zero. If B has at most three vertices, both R/soc(_R R) and R/soc(R_R) satisfy Gorenstein symmetry. This includes the ordinary line simulator for every lifted diagram and support interval in the rectified finitistic-dimension construction.

Evidence: [The two-vertex return after taking the socle quotient](notes/2026-11-26-002533-socle-quotients-of-the-line-simulator-satisfy-gorenstein-symmetry.md).

Dependencies: 2, 3, 4.

### 20. Regular injective dimensions over a normal truncated polynomial parameter

Status: proved/agent

Statement: If a finite-dimensional k-algebra A contains k[t]/(tⁿ), with n≥2, tA=At and A free on one side over the parameter ring, its two regular injective dimensions equal the corresponding dimensions of A/tA, allowing infinity. Tang's 387-dimensional extension-conjecture algebra has both dimensions ten in characteristic zero. For a finite free central algebra over any finite-dimensional commutative local k-algebra with residue k, the same equality with the special fibre holds for a Frobenius base; a non-Frobenius base forces both dimensions infinite.

Evidence: [Reduction of the two dual regular modules](notes/2026-12-01-091753-regular-dimensions-under-a-normal-truncated-polynomial-parameter.md).

Dependencies: none.

### 21. Each exterior factor must detect every returning quadric point

Status: proved/agent

Statement: Over the five-vertex rational algebra Γ, let K be any bimodule extension, in either order, of the original J and U⊗ₖB. For a nonzero exterior x=a e+b f+c h+d z with d²−c²−4ab=0 let Pₓ=Γe₄/Γx and Yₓ=DPₓ. If either B⊗ᴸPₓ or Yₓ⊗ᴸU vanishes at one such point over the algebraic closure, then both regular injective dimensions of Γ⋉K are infinite.

Evidence: [Point duality and graded endomorphisms of long tensor powers](notes/2026-12-01-091847-nonsplit-coefficients-and-a-return-after-two-tensor-products.md#two-necessary-conditions-on-the-multiplication).

Dependencies: 2.

### 22. A lower bound for the right regular dimension from the ideal grading

Status: proved/agent

Statement: Let Γ,J be the rational five-vertex algebra and bimodule of claim 21, and C,J₀ their matrices of corner dimensions in increasing right-path order. Suppose a Γ-bimodule K has J as a subquotient and dimension matrix L=J₀+uvᵗ with v=(1,4,6,4,1)ᵗ and u a nonnegative integer column. For A=Γ⋉K with K²=0, id(A_A) is infinite if (1,−1,1,−1,1)u≠0. Otherwise C⁻¹L has nilpotence index s∈{4,5} and id(A_A)≥s+2, allowing infinity.

Evidence: [Graded projectives at the two outer vertices](notes/2026-12-01-103343-a-lower-bound-for-the-right-regular-dimension-on-five-vertices.md#the-bound-for-a-fixed-dimension-vector).

Dependencies: none.

### 23. Regular dimensions after a second square-zero extension of the five-vertex algebra

Status: proved/agent

Statement: Let R be the rational 336-dimensional algebra Γ⋉J. For every finite sum Y=⊕ᵢ Uᵢ⊗ₖBᵢ of exterior products of ordinary left and right R-modules, both regular injective dimensions of R⋉Y are infinite. For Y=D(R/I) with I any two-sided ideal of R, both dimensions are infinite if I≠0 and zero if I=0. For each rational quadric point of claim 21 and every p≥0, Pₓ occurs as a left Γ-direct summand of Ext²ᵖ⁺⁶ over right R-modules from the inflated Yₓ to R.

Evidence: [The point summands, highest-weight Ext and the quotient test](notes/2026-12-01-104353-point-modules-in-high-regular-ext-and-a-second-square-zero-ideal.md).

Dependencies: none.

### 24. Lowering resolutions survive nonsplit square-zero algebra extensions

Status: proved/agent

Statement: Let B have finite global dimension d, let J be a finite B-bimodule, and put QX=X⊗ᴸ_B J. Suppose finite right B-modules M₀,…,Mₘ satisfy pd_B M₀=d and QM₀=0, and each QMᵢ for i>0 has precisely Mᵢ₋₁ in cohomological degrees −1 and 0. For every algebra extension S of B by J with J²=0 and these bimodule actions, the inflated Mₘ has projective dimension d+2m. In particular every such extension for the rational five-vertex Γ,J, including every algebra with the original path-length algebra as its radical associated graded, has both regular injective dimensions infinite.

Evidence: [The surviving last Tor class in the filtered bar complex](notes/2026-12-01-105130-the-lowering-resolutions-survive-nonsplit-algebra-extensions.md).

Dependencies: none.

### 25. A noninvertible twist of the dual forces an infinite right regular dimension

Status: proved/agent

Statement: For a finite-dimensional algebra R over a field and a unital endomorphism σ, put A=R⋉D(R_σ), twisting the right action of the regular bimodule before taking the field dual. If σ is an automorphism A is Frobenius, and otherwise id(A_A) is infinite. For split basic R, finite id(_A A) with noninvertible σ requires σ to kill a primitive idempotent. For Tang's rational 387-dimensional algebra and the rational 336-dimensional finitistic-dimension algebra all nonautomorphisms give both dimensions infinite.

Evidence: [The two evaluation maps and exact termination test](notes/2026-12-01-111922-twisting-the-dual-bimodule-forces-one-infinite-regular-side.md) and [the two vertex-map enumerations](../../results/gorenstein-symmetry-counterexample/endomorphism-twist-euler-tests.md).

Dependencies: none.

### 26. The regular dimensions of a twist along a triangular retraction

Status: proved/agent

Statement: Let R be lower triangular with finite-global-dimension diagonals B,C≠0 finite-dimensional over k, off-diagonal N and projection p:R→B. Let i be any unital section with new diagonal ρ:B→C, σ=ip and I=ker p. The left regular dimension of R⋉D(R_σ) is finite iff RHom_B(TᵃB,DI)=0 for some a, where T is inflation, the Serre functor over R, then restriction along i. Both dimensions are infinite if i is diagonal and N an exterior product, if C is a single split matrix algebra, or if B is split basic and thick(DN,Res_ρ DC) contains all but at most one simple.

Evidence: [The finite exceptional sequence](notes/2026-12-01-113858-when-the-successive-coevaluations-terminate.md), [the test with one omitted simple](notes/2026-12-01-114321-one-omitted-simple-in-a-triangular-retraction.md) and [the arbitrary section](notes/2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md).

Dependencies: 25.

### 27. A nonzero thick subcategory with zero Grothendieck classes is necessary

Status: proved/agent

Statement: In claim 26 put J=thick(DN,Res_ρ DC), let J₋ be generated by its inverse Serre translates, including J, and let E be generated by all its Serre translates. If the left regular dimension is finite, E intersects the left orthogonal of J₋ in a nonzero thick subcategory all of whose objects have zero class in K₀(B). In particular a B derived equivalent to a finite-dimensional hereditary algebra gives two infinite regular dimensions for every allowed N,C,i.

Evidence: [The Euler pairing and the conservative iterates](notes/2026-12-01-114321-one-omitted-simple-in-a-triangular-retraction.md#a-nonzero-thick-subcategory-whose-classes-all-vanish) and [the two orthogonality conditions for nonsplit sections](notes/2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md).

Dependencies: 26.

### 28. Exterior-product sums on the rational three-vertex phantom algebra

Status: proved/agent

Statement: In claim 26 take B to be the ordinary 25-dimensional rational Liu–Shen algebra and use the diagonal section. For every allowed C,ρ and every finite sum of exterior products N=⊕ᵢ Uᵢ⊗ℚ DKᵢ of ordinary modules, both regular injective dimensions are infinite. This includes every N for which the left B-module DN belongs to the thick subcategory of the Liu–Shen exceptional triple.

Evidence: [The functorial summand, its determinant and the ordinary modules in the exceptional subcategory](notes/2026-12-01-120736-the-old-summand-of-a-split-coefficient-on-the-phantom-algebra.md).

Dependencies: 26, 27.

### 29. The inverse Serre orbit of the coefficients must be finitely generated

Status: proved/agent

Statement: In claim 26 write ν for the old Serre functor and J=thick(DN,Res_ρ DC). If the left regular dimension is finite, for some a≥1 one has J⊆thick(νDN,…,νᵃDN). The inverse Serre closure J₋ equals thick(J,…,ν⁻⁽ᵃ⁻¹⁾J) and ν⁻¹J₋ is a proper subcategory of J₋. If J₋ admits a tilting object, its ordinary endomorphism algebra has finite right and infinite left regular injective dimension.

Evidence: [The iterated adjoint triangles, the endomorphism algebra, and two geometric tests](notes/2026-12-01-123117-finitely-many-inverse-serre-translates-must-generate-the-orbit.md).

Dependencies: 26, 27.

### 30. A terminal split quotient requires two-sided orthogonality

Status: proved/agent

Statement: In claim 26 take C to be split semisimple and write its primitive coefficient sequences as Hᵢ→Zᵢ→Kᵢ with epimorphisms qᵢ. If the left dimension is finite, some qⱼ is the projection L⊕Hⱼ→L for an exceptional L, with Hⱼ≠0, RHom(L,Hⱼ)=0 and RHom(Hⱼ,GⁿL)=0 for every n≥0, where G is right adjoint to T. One also has RHom(L,Zᵢ)=0 for every i≠j with Kᵢ≠0.

Evidence: [The return summand and the universal extensions by a killed ordinary module](notes/2026-12-01-124816-a-two-sided-orthogonality-test-and-an-ordinary-kernel-killed-in-one-step.md) and [the determinant on the orbit of the split kernel](notes/2026-12-01-125857-the-euler-determinant-on-the-orbit-of-a-split-kernel.md).

Dependencies: 26.

### 31. An ordinary coefficient can send a split kernel to a two-extension of class zero

Status: proved/agent

Statement: Let C be a finite-dimensional algebra of finite global dimension and ξ∈Ext²_C(F,V) a nonzero class between ordinary modules of equal dimension vector. In claim 26 one can choose a connected enlargement of C by two sinks when C is connected, and two ordinary coefficient epimorphisms, so the first transfer of the kernel H of a terminal split row L⊕H→L is the inflation of fib(F→V[2]) for ξ. If V is exceptional and RHom_C(F,V)=k[−2], this transfer is orthogonal to L in both directions.

Evidence: [The sink construction and the rational realization](notes/2026-12-01-133120-a-nonsplit-ordinary-row-sends-the-split-kernel-to-an-indecomposable-of-class-zero.md).

Dependencies: 26.

### 32. A nonzero comparison at a terminal projective simple creates a return

Status: proved/agent

Statement: In claim 26 let B be a one-point coextension of C by DM with simple projective L at the sink, and let L⊕H→L be a split coefficient with RHom(H,L)=0. Suppose every other quotient is inflated from C. Write U=ν_C⁻¹M and G for the right adjoint of the transfer. After taking the fiber of the component of the coevaluation at L with target L, its remaining components induce an old comparison f:U→E. If f≠0 then L[−1] is a direct summand of GL. If f=0 then Ind U[−1] is a direct summand of GL.

Evidence: [The Serre pairing and the rational enlargement](notes/2026-12-01-133824-when-a-correction-at-a-projective-simple-forces-its-own-return.md).

Dependencies: 26.

### 33. The first adjoint at a terminal simple injective

Status: proved/agent

Statement: In claim 26 suppose B is split basic and a split row L⊕H→L has L simple injective at l and RHom(H,L)=0. If any other quotient has a nonzero l component, GL has a summand L[−1]. Otherwise GL contains the radical of the projective cover of L as a direct summand. Here G is right adjoint to the transfer.

Evidence: [The source comparison and the rational realization](notes/2026-12-01-134628-a-source-terminal-sends-its-first-adjoint-to-an-ordinary-radical.md).

Dependencies: 26.

### 34. A cycle among coefficient quotients forces both regular dimensions to be infinite

Status: proved/agent

Statement: In claim 26 suppose the new diagonal is split semisimple, with ordinary coefficient epimorphisms qᵢ:Zᵢ→Kᵢ. Draw an arrow from nonzero Kⱼ to nonzero Kᵢ whenever precomposition with qᵢ from Extʳ(Kᵢ,Kⱼ) to Extʳ(Zᵢ,Kⱼ) fails to be surjective in some degree r. A directed cycle forces both regular injective dimensions to be infinite, including after arbitrary additions of rows over the same base.

Evidence: [The direct summand of the fiber and the rational three-cycle](notes/2026-12-01-142549-cycles-of-quotient-modules-in-the-regular-resolution.md).

Dependencies: 26.

### 35. Transfer iterates must have indecomposable summands of increasing size

Status: proved/agent

Statement: In claim 26 take B split basic and the new diagonal split semisimple. Write 𝓔 for the thick subcategory generated by all Serre translates of the coefficient kernels and quotients. If the left regular injective dimension is finite, then for every nonzero U in 𝓔 the largest total cohomology dimension of an indecomposable summand of TⁿU tends to infinity as n tends to infinity.

Evidence: [Uniform termination in bounded size and growth under the adjunction](notes/2026-12-01-143722-growth-of-indecomposable-summands-in-a-finite-regular-resolution.md).

Dependencies: 26.

### 36. Diagonal rescaling excludes triangular retractions on a rational quantum plane

Status: proved/agent

Statement: In claim 26 let the old diagonal be the Beilinson algebra of a three-generator skew polynomial algebra over ℚ, either directly or after adjoining a sink and then a source. Suppose the new diagonal is split semisimple and, in the enlarged case, the two added simples belong to the thick subcategory of coefficient kernels and quotients. Both regular injective dimensions are infinite for every such coefficient list.

Evidence: [The open rescaling locus, source-and-sink restriction and twisted Koszul resolution](notes/2026-12-01-150429-the-quantum-plane-excludes-all-coefficients-at-the-two-added-simples.md).

Dependencies: 26, 29.

### 37. Two further coefficients can kill every numerical class on the quartic product

Status: proved/agent

Statement: Over the specified 332-dimensional rational triangular retraction, keeping its two original coefficients, any one further ordinary coefficient gives two infinite regular injective dimensions. Two further coefficients suffice for nilpotence of the full adjoint action on classes. Finite left dimension requires a generically singular pencil c−zba in an added quotient at an old quartic vertex. The two specific further quotients in dimension 1,904 give two infinite sides for every pair of sources. For other old-supported modules of the same two dimension vectors, the second epimorphism must be nonsplit if left dimension is finite.

Evidence: [The quartic product and the pencil condition](notes/2026-12-01-153205-a-quartic-base-and-a-growing-regular-resolution.md), [the integral obstruction and sharp numerical realization](notes/2026-12-01-153344-the-number-of-coefficients-needed-on-the-quartic-product.md) and [the thin-submodule and cyclic-quotient obstructions](notes/2026-12-01-160441-thin-submodules-exclude-both-coefficient-sources-on-the-quartic-product.md).

Dependencies: 26, 34.

### 38. A first-affine-vertex quotient can force the terminal simple to return after four adjoints

Status: proved/agent

Statement: On the quartic product of claim 37 retain the original two coefficients and suppose every added quotient is Wᵢ⊠S₁(D). If some source meets l and the vector (u,v,w) of its Wᵢ satisfies 5u−17v+13w<0, then the fourth adjoint of L contains shifts of L and both regular dimensions are infinite. For two added quotients with W-vectors (6,2,0) and (9,5,3), both regular dimensions are infinite for every module structure and every pair of ordinary epimorphisms. In dimension 243,236 a nonsplit example of this type has an acyclic quotient graph and a ninth old matrix power divisible by six.

Evidence: [The fourth adjoint and the two excluded classes](notes/2026-12-01-165730-a-four-step-return-excludes-both-affine-source-quotient-classes.md), [the restrictions at the source](notes/2026-12-01-164229-two-quotients-at-the-affine-source-force-three-dimensions-at-the-terminal-vertex.md) and [the rational realizations](notes/2026-12-01-164419-nonsplit-coefficients-with-one-and-three-terminal-dimensions-over-the-rationals.md).

Dependencies: 26, 34, 37.

### 39. Independent coefficient quotients must form a semibrick with unit triangular Euler pairings

Status: proved/agent

Statement: In claim 26 with split semisimple new diagonal, let qᵢ:Zᵢ→Kᵢ be the ordinary coefficient epimorphisms, omitting zero quotients. Finite left regular dimension forces each End(Kᵢ)=k, Hom(Kⱼ,Kᵢ)=0 for j≠i, RHom(Zᵢ,Kᵢ)=k in degree zero, and the cross precomposition maps on all Ext groups to vanish. The sources and quotients admit a common ordering making (χ(Zᵢ,Kⱼ)) triangular with diagonal one. On every invariant rational subspace containing the quotient classes and killed by a power of the adjoint, inverse Serre has trace equal to their number. Both regular dimensions are infinite for any finite number of additional ordinary epimorphisms over the quartic product with its two original rows retained.

Evidence: [The redundant component and the four possible traces](notes/2026-12-01-173230-the-identity-component-and-the-trace-of-the-regular-adjoint.md).

Dependencies: 26, 34, 37.

### 40. A coupled coefficient can kill an injective and still return fourteen copies of a simple

Status: proved/agent

Statement: In the triangular construction with a split row at a simple injective L, any other finite-global-dimension coefficient block with Neₗ≠0 makes L[−1] split off GL. On the quartic product two arrow blocks can give GIᵤ=GIᵥ=0 and GL=rad Pₗ. In dimensions 410 and 982 the fourth adjoint of L contains at least seven copies each of L[−5] and L[−6]. For an added arrow P→U with RHom(TH,P) and RHom(Z₂,rad Pₗ) nonzero, its contribution to this return vanishes exactly when its first source is left orthogonal to rad Pₗ and the arrow induces an isomorphism on RHom(TH,−), assuming all new quotient components vanish at s and l.

Evidence: [The coefficient algebra of one arrow, the six rational examples and the fourth adjoint](notes/2026-12-01-175820-coupled-coefficients-kill-old-injectives-on-the-quartic-product.md).

Dependencies: 26, 34, 37.

### 41. Two rational arrow coefficients remove the fourth test and give thirty shifted copies in the fifth

Status: proved/agent

Statement: In each of two 344-dimensional rational algebras, GI₍₃,₃₎=0, GL=rad Pₗ and RHom(TⁿH,L)=0 for 0≤n≤3. At n=4 the last complex has cohomology dimensions 2,15,13 in degrees 6,7,8. In particular G⁵L contains thirty shifted copies of L. Over the fixed quartic product any nonempty finite list of the six indicated arrows Pᵢ(C)⊠Pⱼ(D)→Pᵢ(C)⊠E′ or arbitrary extensions Pᵢ(C)⊠P₃(D)→U→Y⊠S₁(D) gives two infinite regular dimensions for all compatible sources. Over the quartic factor every ordinary Y admitting a nonzero map to a projective satisfies Ext²(N_V,Y)≠0.

Evidence: [The affine endpoint, the two comparison degrees and the quartic pushout restriction](notes/2026-12-01-181705-an-arrow-removes-the-fourth-return-and-forces-a-fifth.md).

Dependencies: 37, 40.

### 42. An endomorphism coefficient kills the full homogeneous affine family

Status: proved/agent

Statement: Four rational algebras on the quartic product have G(L)=G(Pₗ)=G(j(Y⊠Rₜ))=0 for every bounded quartic complex Y and t∈ℚ, and both regular dimensions infinite. With any old-supported source radical and any triangular coefficients generating H and either L or Pₗ from their kernels and quotients, finite left dimension requires a nonzero old product complex whose entire forward Serre orbit is right orthogonal to the coefficients. This excludes C⊠V for V of unequal affine endpoint dimensions, and either indicated Kronecker projective pair over any single quartic projective.

Evidence: [The projection, the four ordinary algebras and the Serre orbit on the old vertices](notes/2026-12-01-184108-an-endomorphism-coefficient-kills-the-terminal-simple-and-its-radical.md) and [the restriction at a single quartic vertex](notes/2026-12-01-190149-varying-the-source-radical-in-a-projective-corner.md).

Dependencies: 26, 37, 40.

### 43. Independent sources of constant affine dimensions cannot terminate the projective corner test

Status: proved/agent

Statement: On the rational quartic product retain the original sink and nonsplit coefficient. Adjoin any nonempty finite list of independent source vertices with old-supported radicals. For any projective corner containing all source projectives, used as the dual of the other coefficient with split bimodule sequence, both regular injective dimensions are infinite if each radical has constant dimensions across each affine triple. The same conclusion holds if every radical is a direct sum of old injectives at affine endpoints whose projectives belong to the corner.

Evidence: [The corner formula and single injective construction](notes/2026-12-01-190149-varying-the-source-radical-in-a-projective-corner.md), [arbitrary numbers of independent source vertices](notes/2026-12-01-193256-several-independent-source-vertices-at-a-projective-corner.md) and [the polynomial tests](../../results/gorenstein-symmetry-counterexample/quartic-projective-corners.md).

Dependencies: 25, 26, 42.

### 44. A directed source algebra realizes arbitrary integral corrections on chosen module classes

Status: proved/agent

Statement: Given ordinary old modules with dimension columns J and any integral square matrix W of the corresponding size, a directed source algebra Λ of global dimension at most two and a bimodule X supported on those modules realize X DΛ⁻ᵗ Xᵗ=JWJᵗ in the projective corner formula, with DΛ the Cartan matrix. A rational algebra of dimension 39,364 so obtained has G₍*₎⁷=0, kills every pure source complex in one adjoint and has RHom(TⁱH,U)=0 for i=0,1,2. The fourth adjoint of the indicated projective contains twenty shifts of the inverse Serre generator of the source corner, and both regular dimensions are infinite.

Evidence: [The directed source quiver, module choices and fourth adjoint](notes/2026-12-01-193103-arrows-between-source-vertices-and-cancellation-in-the-regular-resolution.md) and [the class matrices](../../results/gorenstein-symmetry-counterexample/quartic-source-algebras.md).

Dependencies: 25, 26, 42.

### 45. The marked quartic two-extension excludes arbitrary source actions at the sink character

Status: proved/agent

Statement: Over any characteristic-zero extension of ℚ, retain the marked quartic product, sink and nonsplit coefficient of claim 37. Attach any nonzero split basic source algebra of finite global dimension by an ordinary bimodule. Use the dual of a projective corner containing all source vertices, with finite-global-dimension corner and split scalar character at the sink. Both regular injective dimensions are infinite. If the adjoint is nilpotent on classes, some RHom(TⁱH,U) is nonzero for 0≤i≤4. An ordinary example over ℚ₃₁, also realizable over a number field, first has a nonzero test at i=4.

Evidence: [Generation by the two-extension and the integral congruence](notes/2026-12-01-203016-the-marked-two-extension-excludes-all-scalar-source-corners.md), [the lifted receiver and sharp example](notes/2026-12-01-203118-a-characteristic-zero-receiver-attains-the-fifth-test.md) and [the split-kernel summand](notes/2026-12-01-203814-the-inverse-serre-generator-in-the-split-kernel.md).

Dependencies: 25, 26, 44.

### 46. Two exceptional modules on a gentle algebra delay the regular return

Status: proved/agent

Statement: In the indicated gentle algebra over ℚ there are exceptional modules F,V with the same class and a two-extension whose fiber W satisfies RHom(W,V)=0. With a sink attached through F, the 84-dimensional ordinary algebra has vanishing sink tests in its first three adjoints and G⁴P contains P[−4] and P[−7] for the designated projective. Keeping the nonsplit row and selecting any projective corner containing the new source gives two infinite regular dimensions for every ordinary section.

Evidence: [The gentle modules, donor and Serre generators](notes/2026-12-01-204354-a-gentle-two-extension-and-its-regular-resolutions.md) and [the rational module and corner computations](../../results/gorenstein-symmetry-counterexample/gentle-donors.md).

Dependencies: 25, 26.

### 47. Two-simple algebras with a scalar corner and a graded Frobenius corner satisfy symmetry

Status: proved/agent

Statement: Suppose a finite-dimensional positively graded algebra has degree-zero algebra k×k, one scalar diagonal corner, and the other corner has a homogeneous Frobenius form. Its regular injective dimensions are simultaneously finite or infinite. For every split basic two-simple algebra with diagonal corners k and k[t]/(tˢ), symmetry holds without any grading assumption or restriction on the off-diagonal modules.

Over characteristic zero the ungraded conclusion also holds for every split commutative local Frobenius second corner of dimension at most six, and for the stated mutual-syzygy construction from a pair of exact zero divisors in any dimension.

Evidence: [The faithful projective, second syzygy and graded Cartan identity](notes/2026-12-01-204354-graded-and-ungraded-tests-for-two-simple-algebras.md) and [the two-variable construction and length restriction](notes/2026-12-01-211541-a-two-variable-corner-with-mutual-first-syzygies.md).

Dependencies: none.

### 48. Gluing a tame corner to the five-vertex algebra with zero cross products gives two infinite sides

Status: proved/agent

Statement: Let B be the rational algebra of dimension 336 in claim 23. For arbitrary bimodules U,V, set A=[[B,U],[V,S]] with zero off-diagonal products. Both regular dimensions are infinite if S becomes self-injective of finite or tame representation type over the algebraic closure, or becomes derived equivalent there to a hereditary algebra of finite or tame type. For arbitrary B and symmetric S, finite left regular dimension of A implies that either B has finite left regular dimension or cone(DV⊗ᴸ_S V→DB) generates a proper subcategory of the perfect right B-complexes.

Evidence: [The two-parameter family in arbitrarily high degree and the symmetric corner test](notes/2026-12-01-204354-two-dimensional-families-in-regular-ext-and-the-choice-of-corner.md).

Dependencies: 2, 23.

### 49. Zero-product gluings of finite-global-dimension and split local Frobenius blocks satisfy symmetry

Status: proved/agent

Statement: Let B be split basic of finite global dimension and S a finite product of split local Frobenius algebras. For arbitrary bimodules U,V both regular dimensions of A=[[B,U],[V,S]] with zero off-diagonal products are finite or both infinite. If S is local of dimension greater than one, finiteness is equivalent to right S-projectivity of U, left S-projectivity of V and V⊗ᴸ_B U=0.

Evidence: [Derived tensor paths, the weighted Euler pairing and the opposite evaluations](notes/2026-12-01-210735-local-frobenius-blocks-in-a-zero-product-gluing.md).

Dependencies: 2.

### 50. Successive evaluation cones force the auxiliary Cartan matrix to be unimodular

Status: proved/agent

Statement: In the zero-product construction with B split basic of finite global dimension, fBf=S split basic Frobenius of rank r, U=D(fB) and V left S-projective, perfection of the first r remaining evaluation layers forces det Cartan(S)=±1. Finite left regular dimension therefore excludes every radical-square-zero oriented cycle. It also excludes any nonsemisimple S with a positive grading with semisimple degree zero extending compatibly to B and V. For a coefficient V=⊕ S f_i⊗ₖ W_i with dim f_i S f_i≥2 at every participating vertex, finite left dimension forces U right S-projective and V⊗ᴸ_B U tensor-nilpotent. The same conclusion holds for symmetric S when V has only one left projective type S j with dim jSj>1, allowing arbitrary commuting B-action.

Evidence: [The finite recurrence and cyclic covers](notes/2026-12-01-213548-successive-regular-layers-force-a-unimodular-corner.md), [exterior products and a rational ungraded corner](notes/2026-12-01-213826-an-ungraded-unimodular-frobenius-corner-and-its-remaining-evaluation.md), [projectivity on the old base and the coupled sink evaluation](notes/2026-12-01-214526-projectivity-on-the-old-base-forces-a-recurring-regular-summand.md), [the one-type obstruction and the column at the untouched vertex](notes/2026-12-01-214815-the-old-socle-action-and-a-coefficient-without-projective-old-summands.md), and [the 70-dimensional trial passing the first lattice test](notes/2026-12-01-211541-a-singular-cartan-test-and-the-odd-periodic-source-model.md).

Dependencies: 2.

### 51. Finite skew dual numbers with asymmetric regular dimensions already have an asymmetric base

Status: proved/agent

Statement: Let R be finite-dimensional, σ a noninvertible unital k-endomorphism, and A=R⋉J, where J is the regular right module with left action through σ. Then id(A_A)=∞. If id(_A A) is finite then id(_R R) is finite and id(R_R)=∞. For a proper idempotent σ both dimensions of A are infinite for every R. A finite strip of n conductor inclusions over ℚ has both dimensions n for n≥2, while each left regular summand off its initial block has dimension at most one.

Evidence: [Stabilization of the endomorphism and the projective resolution on the finite interval](notes/2026-12-01-211541-finite-skew-dual-numbers-and-the-boundary-of-a-conductor-strip.md).

Dependencies: none.

### 52. The mixed Cummings generator over a self-injective core has a finite right side exactly at radical square zero

Status: proved/agent

Statement: For the mixed generator of claim 17 and any split basic core, right regular finiteness is equivalent to termination of the two stated families of relative coresolutions indexed by the old projectives and simples. If the core is self-injective, right regular finiteness is equivalent to its radical squaring to zero. For any radical-square-zero core the mixed endomorphism algebra has finite global dimension.

Evidence: [Reflected inverse translates and the recurring quotient of an injective hull](notes/2026-12-01-211541-the-reverse-regular-resolution-of-the-mixed-cummings-generator.md).

Dependencies: 17, 18.

### 53. Stable injective rows exclude the short-sink constructions on the rational symmetric corner

Status: proved/agent

Statement: On the 33-dimensional rational symmetric corner with its Auslander–Dlab–Ringel base, every nonzero sink block of finite global dimension with column supported on the full projective vertices gives two infinite regular dimensions. The same conclusion holds for up to three independent scalar sinks with arbitrary old columns. More generally for a split connected nonsemisimple symmetric algebra the ADR construction with one simple sink at each of a nonempty subset of distinct full vertices cannot have finite left regular dimension. The projection coefficient and zero cross products are as in claim 50.

Evidence: [Stable rows and the six syzygy orbits](notes/2026-12-01-221528-stable-injective-rows-at-the-rational-frobenius-corner.md), [the positive Euler recurrence and the cycles at untouched vertices](notes/2026-12-01-221528-the-sink-row-in-a-regular-resolution-over-an-adr-algebra.md), and [a two-sink coefficient with zero Euler powers](notes/2026-12-01-221528-two-sinks-kill-all-iterated-euler-classes-but-preserve-an-exponential-return.md).

Dependencies: 50.

### 54. A symmetric auxiliary algebra gives symmetry for every zero-product gluing over a finite-global-dimension base

Status: proved/agent

Statement: Let B be finite-dimensional split basic of finite global dimension and S finite-dimensional split basic symmetric. For any finite bimodules U,V the algebra A=[[B,U],[V,S]] with zero cross products satisfies Gorenstein symmetry. If S has no field direct factor, finiteness on either side is equivalent to U right S-projective, V left S-projective and V⊗ᴸ_B U derived tensor-nilpotent over S.

Evidence: [The trace comparison, descent and isolated field cycles](notes/2026-12-01-222846-symmetric-traces-in-the-regular-resolution-of-a-zero-product-gluing.md).

Dependencies: 2.

### 55. Exterior coefficients force a finite opposite side at any split Frobenius corner

Status: proved/agent

Statement: For the same zero-product gluing with B split basic of finite global dimension and S split basic Frobenius, suppose V is a sum of S i⊗ₖ Wᵢ for primitive idempotents i and right B-modules Wᵢ. Finite left regular injective dimension forces U right S-projective and finite right regular injective dimension. On the 14-dimensional rational twisted D₄ corner there is an explicit projection bridge and exterior coefficient with Z=V⊗ᴸ_B U≅Z⊗ᴸ_S Z≠0, C_S=0 and K⊗ᴸ_S Z=0, while the first B-side evaluation after tensoring by U, namely K, is right S-nonperfect.

Evidence: [The cycle evaluations and the example at a moving leaf](notes/2026-12-01-223145-exterior-coefficients-and-a-return-at-a-moving-frobenius-vertex.md).

Dependencies: 2.

### 56. A finite left side and a stabilized category of derived tensor powers force a finite right side

Status: proved/agent

Statement: In a zero-product gluing with B split basic of finite global dimension and S split basic Frobenius, assume finite left regular injective dimension. Put H=(V⊗ᴸ_B U)⊗ᴸ_S− on perfect left S-complexes. If thick(HⁿS)=thick(Hⁿ⁺¹S) for any n≥0, then U is right S-projective and A has finite right regular injective dimension. On the rational twisted D₄ corner of claim 55, asymmetric dimensions in this orientation require V to use the central projective and at least two moving leaf projectives.

Evidence: [The stabilized category, its Serre functor and the opposite evaluation](notes/2026-12-01-224124-a-stabilizing-category-of-tensor-powers-forces-the-opposite-resolution-to-terminate.md).

Dependencies: 2.

### 57. Projective source attachments at the twisted D₄ host leave the first evaluation nonperfect

Status: proved/agent

Statement: For S the rational twisted D₄ algebra and E=End_S(S⊕H) of claim 55, let B=[[Δ,N],[0,E]] with Δ split basic of finite global dimension and N left Δ-projective. For U=D(fB), with f selecting S, the first remaining cone K is right S-nonperfect for every left S-projective V, and both regular dimensions are infinite. This also holds with a single simple sink at a full moving leaf, and for the specified nonprojective two-vertex source radical whose transfer cancels a proper injective row.

Evidence: [Source comparison, four independent classes and the nonprojective source](notes/2026-12-01-224444-regular-evaluations-at-source-blocks-of-the-twisted-d4-algebra.md).

Dependencies: 55.

### 58. A unimodular Frobenius corner realizes unbounded right tensor lifetimes with all finite left lifetimes at most one

Status: proved/agent

Statement: In an ordinary 6,668-dimensional rational zero-product algebra with U=D(fB), the transfer Z=V⊗ᴸ_B U has right perfect inputs first killed at every prescribed positive exponent; any left perfect input eventually killed dies at exponent one. The auxiliary Frobenius algebra has Cartan determinant one, every positive tensor power of Z is right nonperfect, and both regular dimensions are infinite. A second unimodular construction over ℚ preserves ordinary morphisms on an embedded three-Kronecker module category but misses exactly 15·16ⁿ⁻¹ first self-extensions of the indicated brick at each n≥1.

Evidence: [Asymmetric tensor lifetimes and the missed scalar maps](notes/2026-12-01-225627-one-sided-finite-lifetimes-in-a-rational-frobenius-corner.md) and [the Kronecker functor and first extensions](notes/2026-12-01-230150-a-kronecker-coefficient-preserves-maps-and-misses-first-extensions.md).

Dependencies: 56.

### 59. Finite regular dimension descends to every direct summand of a square-zero coefficient

Status: proved/agent

Statement: If R is finite-dimensional of finite global dimension and X=Y⊕Z as ordinary R-bimodules, finite regular injective dimension on either side of R⋉X implies finiteness on that same side of R⋉Y. If R⋉X has finite left and infinite right dimension, one cyclic word in the indecomposable bimodule summands of X gives the same asymmetric dimensions for an ordinary square-zero extension of a product of copies of R, using the prescribed bimodule at each edge.

Evidence: [The late Hom comparison and periodicity of the surviving words](notes/2026-12-01-231905-periodic-words-in-a-split-square-zero-coefficient.md).

Dependencies: 2.

### 60. A stabilizing invariant receiver transmits the late comparison to the quotient

Status: proved/agent

Statement: Suppose an exact endofunctor F of an idempotent-complete Hom-finite triangulated category with classical generator B induces isomorphisms on all graded maps from thick(FᴺB) to arbitrary targets. If D is right admissible, F-invariant and thick(FᵐD) stabilizes, the induced functor on the Verdier quotient satisfies the same eventual comparison. On the five-vertex core the connected nonsplit triangular coefficient of dimension-738 total algebra has every finite right tensor lifetime and conservative left tensor. The fixed new projective misses 80 dimensions on maps to the old projective. Making its comparison invertible at the 658-dimensional construction restores unbounded finite lifetimes on both sides.

Evidence: [The two ordinary bimodules and descent to the quotient](notes/2026-12-01-232227-coupling-the-receiver-to-the-five-vertex-coefficient.md).

Dependencies: 2.

### 61. Stabilization of tensor images over hereditary algebras

Status: proved/agent

Statement: For every split finite-dimensional hereditary algebra B, every perfect tensor endofunctor with the late outgoing graded Hom comparison of claim 59 has stabilizing thick images. For every proper perfect nonpositive dg B-bimodule, the split square-zero extension has symmetric dual perfection. In particular Gorenstein symmetry holds for every ordinary split square-zero extension over B, including wild hereditary bases of arbitrary rank. Any finite quiver algebra kQ/H with J^(l+1)⊆H⊆J^l for the arrow ideal J and l≥2 also satisfies symmetry, with arbitrary relations in degree l. More generally the conclusion holds for a finite nonnegative grading whose unwrapped cyclic cover in degrees below its top is derived equivalent to a split hereditary algebra. Over ℚ or an algebraically closed field, every decreasing sequence of singly generated thick subcategories in the bounded derived category of a split Dynkin or Euclidean quiver stabilizes without the Hom hypothesis.

Evidence: [Bounded lengths, admissible subcategories and the stable numerical image](notes/2026-12-01-233615-strict-derived-tensor-images-over-a-hereditary-base.md) · [Stable ranks two and three, cyclic components and their shifts](notes/2026-12-05-014840-the-two-regular-duals-over-hereditary-bases-with-at-most-four-simple-modules.md) · [Source and sink reflections and stabilization in all ranks](notes/2026-12-05-035400-reflections-and-fully-faithful-endofunctors-of-hereditary-length-categories.md) · [Finite covers and relations in top degree](notes/2026-12-05-035907-top-degree-quiver-relations-and-the-cyclic-hereditary-cover.md)

Dependencies: 59, 64.

### 62. Generator endomorphism algebras over quantum exterior algebras and their cyclic covers satisfy symmetry

Status: proved/agent

Statement: Let R be the four-dimensional algebra with x²=y²=0 and xy=qyx, or its cyclic cover on m≥3 colours with x,y advancing by one colour and the same quadratic relations at each colour. Over ℚ or an algebraically closed field and for every q≠0, End_R(R⊕M) satisfies Gorenstein symmetry for every finite module M. For the cover, if any transjective levels are marked, finiteness holds exactly when one of the signed gaps in the evidence note equals one or every gap equals two. With no transjective marks both regular dimensions are at most two. Over every field, take any finite tensor product of the four-dimensional factors and mark arbitrary external products of regular modules and rational two-dimensional point modules, including the regular generator. Both dimensions are finite exactly when replacing any subset of point factors by regulars preserves the marked set. Their finite value is twice the maximum number of point factors in a mark.

Evidence: [Point modules over arbitrary finite products](notes/2026-12-05-114355-regular-dimensions-for-point-modules-over-products-of-quantum-exterior-algebras.md) · [Local relative resolutions](notes/2026-12-01-233615-relative-resolutions-over-a-quantum-exterior-algebra.md) and [the cyclic gap criterion and its behavior under duality](notes/2026-12-01-233615-marked-levels-on-a-cyclic-quantum-exterior-algebra.md).

Dependencies: none.

### 63. A quadratic substitution preserves all simple first extensions to any prescribed finite depth

Status: proved/agent

Statement: For every N≥1 a rational quadratic algebra of global dimension two admits an ordinary exact tensor endofunctor J with strictly descending thick images at every step. It preserves all ordinary module maps and all first extensions on pairs of iterated original simples through the first N transitions. At transition N+1 a first self-extension changes from zero to dimension 8,001. Its ordinary square-zero extension has two infinite regular dimensions. For N=1 the base algebra has dimension 386 and the extension has dimension 9,650.

Evidence: [The matrix algebra presentation, the preserved extensions and both regular resolutions](notes/2026-12-01-233615-a-quadratic-substitution-preserving-first-extensions-of-simples.md).

Dependencies: 2.

### 64. Fully faithful derived endofunctors of hereditary length categories

Status: proved/agent

Statement: If W is a k-linear Hom- and Ext-finite hereditary abelian length category with finitely many simple types and scalar simple endomorphisms, every k-linear fully faithful triangulated endofunctor of Dᵇ(W) is an equivalence. Every exact endofunctor of W fully faithful on Hom and Ext¹ is an equivalence of W.

Evidence: [Rigid simple orbits, exceptional quotients and nonexact functors](notes/2026-12-01-234453-exact-homological-self-embeddings-of-hereditary-length-categories.md) · [Shifts on cyclic vertices](notes/2026-12-05-014840-the-two-regular-duals-over-hereditary-bases-with-at-most-four-simple-modules.md#comparing-shifts-at-cycle-vertices) · [Source and sink reflections and stabilization in all ranks](notes/2026-12-05-035400-reflections-and-fully-faithful-endofunctors-of-hereditary-length-categories.md)

Dependencies: none.

### 65. A graded Cartan test for generator endomorphism algebras of local radical-cube-zero Frobenius algebras

Status: proved/agent

Statement: Let R=k⊕W⊕ks have multiplication uv=F(u,v)s for u,v∈W and F nondegenerate, with s annihilating the radical, and let d=dim W≥3. Take the regular module, the simple module and pairwise Hom-orthogonal bricks of the separated d-arrow quiver with top/radical dimensions (aᵢ,bᵢ). For the endomorphism algebra of their sum, finiteness on either side requires ∑aᵢbᵢ=d, or ∑aᵢbᵢ=d+1 and aᵢ=bᵢ for every i. For a sum of the regular and any nonempty finite set of distinct thin points, both sides are infinite.

Evidence: [Graded Cartan obstruction](notes/2026-12-01-234328-regular-resolutions-at-a-wild-three-arrow-brick.md) and [seven exact rational examples](../../results/gorenstein-symmetry-counterexample/wild-regular-endomorphisms.md).

Dependencies: none.

### 66. A cyclic Frobenius construction leaves just one right injective of infinite projective dimension

Status: proved/agent

Statement: For each m≥3 a rational algebra of dimension 8m+34 has 2m+2 primitive injectives on each side. Exactly one right injective has infinite projective dimension, compared with m+2 on the opposite. The largest finite right value is m+3. Every quotient by an ideal generated by morphisms into or out of the marked simple summands still has two infinite regular dimensions. In the 8m+34 family every quiver cycle meets U, so making U a simple projective by quotient gives finite global dimension. A separate rational family has exactly one such right injective and seven on the opposite for every m≥3, with an opposite obstruction on a disjoint cycle. Its three-colour algebra has dimension 151. Quotienting by any subideal of the exceptional vertex trace leaves both regular dimensions infinite. At three colours two replacements have dimension 161 and the same Cartan Smith form. A three-layer chain gives finite regular dimensions and infinite global dimension. An extension with two simple socle factors has exactly ten infinite right injective projective dimensions and one on the opposite. More generally an infinite degree-zero Kronecker Hom projective dimension at a marked edge persists under changes on other edges and to the marked simples, for the targets in the first note.

Evidence: [Degree-zero restriction and the original construction](notes/2026-12-02-001428-a-one-sided-finite-approximation-at-a-nonbrick.md), [exact resolutions and parity](notes/2026-12-02-004220-one-remaining-infinite-injective-on-a-coloured-frobenius-algebra.md), and [rational calculations](../../results/gorenstein-symmetry-counterexample/nonbrick-edge-corrections.md), and [simple-vertex ideals](../../results/gorenstein-symmetry-counterexample/nonbrick-selective-trace-quotients.md), and [the acyclic quiver after deleting U](notes/2026-12-02-005735-every-quiver-cycle-of-the-one-exception-family-meets-the-same-vertex.md). [The bridge between two cycles](notes/2026-12-02-014654-one-infinite-injective-at-a-bridge-between-two-cycles.md). [Trace ideals and a 126-dimensional correction](notes/2026-12-02-020620-trace-quotients-and-periodic-summands-at-two-cycles.md). [The two 161-dimensional replacements](notes/2026-12-02-043700-two-bridge-replacements-of-dimension-161-with-different-regular-dimensions.md).

Dependencies: none.

### 67. Relative resolutions on coloured Frobenius algebras impose local Gorenstein symmetry restrictions

Status: proved/agent

Statement: Let E be the endomorphism algebra of the regular module, all simples, and finite lists of regular separated-quiver summands on the d-arrow coloured Frobenius cycle of claim 66 for m≥3 or its local folded version, d≥3. Finite left regular dimension of E gives finite left regular dimension of every nonempty Kronecker endomorphism algebra H and finite left H-injective dimension of both top and bottom. Any failure for E descends in the same orientation to one of the strictly smaller H, for every pattern of marked edges.

Evidence: [Local Serre criterion, descent and a ten-arrow realization](notes/2026-12-02-003527-relative-resolutions-and-the-serre-functor-at-a-marked-edge.md) and [the two six-arrow hyperplane examples](notes/2026-12-02-001201-relative-resolutions-for-two-regular-bricks-with-one-morphism.md) · [The action on each bottom](../gorenstein-symmetry-proof/notes/2026-12-05-041425-perfect-evaluation-through-a-coefficient-of-finite-derived-representation-type.md#semisimple-quotients-and-marked-kronecker-edges).

Dependencies: 66.

### 68. Finite regular dimension forces uniformity of eventual Ext vanishing for generators over symmetric algebras

Status: proved/agent

Statement: Let G contain the regular module of a finite-dimensional symmetric algebra R. If E=End_R(G) has finite left regular injective dimension, then in each fixed-dimensional algebraic module family the locus where Extⁱ_R(G,−) eventually vanishes is open and the vanishing bound is locally uniform. Over the rational Jørgensen–Şega ring every finite correction to R⊕M preserving eventual Ext vanishing against their N(1) gives two infinite regular dimensions.

Evidence: [Relative resolutions, consecutive gaps and the moving nonvanishing degrees](notes/2026-12-02-001201-relative-resolutions-and-late-ext-over-the-jorgensen-sega-ring.md) and [the 64 radical-section choices](../../results/gorenstein-symmetry-counterexample/js-loewy-repairs.md).

Dependencies: none.

### 69. Algebraic translates cannot realize strict tensor images under the late regular comparison

Status: proved/agent

Statement: Over a finite-dimensional base of finite global dimension, let F be a standard perfect tensor endofunctor satisfying the late outgoing comparison of claim 59. If, throughout that range, thick(Fᴺ⁺ⁱR)=gⁱ thick(FᴺR) for an element g acting by algebraic automorphisms in a finite-type algebraic group, then the images stabilize at N. The rational 15-dimensional quantum Beilinson algebra has a non-classically-generated forward weight orbit on which scaling has proper image and preserves all graded maps.

Evidence: [The adjunction unit and the closure of the two orbits](notes/2026-12-02-001247-algebraic-automorphism-orbits-in-the-regular-tensor-comparison.md) and [the weight modules and finite line constructions](notes/2026-12-02-001201-a-derived-quantum-weight-orbit-with-proper-forward-image.md).

Dependencies: 59.

### 70. Strict descent under the late regular comparison forces tensor-power cohomology to tend to infinity

Status: proved/agent

Statement: Suppose R and its enveloping algebra are finite-dimensional of finite global dimension, and X is a finite ordinary bimodule. If R⋉X has exactly one finite regular injective dimension, the total k-dimension of the cohomology of its n-fold derived tensor power X⊗ᴸ_R⋯⊗ᴸ_R X tends to infinity. More generally this growth holds for perfect bimodule complexes with the late outgoing comparison and strictly decreasing thick images.

Evidence: [The open adjunction-unit test on varieties of bimodule complexes](notes/2026-12-02-001751-growth-of-derived-tensor-powers-for-an-asymmetric-square-zero-extension.md).

Dependencies: 59.

### 71. A projective of infinite injective dimension requires a growing Nakayama orbit

Status: proved/agent

Statement: Suppose A is finite-dimensional over ℚ or an algebraically closed field with finite left regular injective dimension, and S=−⊗ᴸ_A DA on perfect right complexes. For each indecomposable projective P, either SᵖP≅P[h] for some p>0 and shift h, or the cohomological range of SⁿP tends to infinity. Periodicity gives finite injective dimension of P. The range is the width of the nonzero cohomology times its maximum k-dimension.

Evidence: [Rigidity, bounded projective models and cancellation](notes/2026-12-02-002132-rigidity-and-growth-in-the-nakayama-orbit-of-a-projective.md).

Dependencies: none.

### 72. Finite injective dimension of the old projectives at a semisimple sink

Status: proved/agent

Statement: Let H=[[B,0],[W,C]] with C semisimple and W a finite C–B-bimodule. All old left projectives H e_j for j in B have finite injective dimension precisely when B has finite left regular dimension and W is right B-perfect. In that case all new left projectives have finite injective dimension as well.

Evidence: [The comparison with the coinduced sink injectives](../gorenstein-symmetry-proof/notes/2026-12-05-041425-perfect-evaluation-through-a-coefficient-of-finite-derived-representation-type.md#semisimple-quotients-and-marked-kronecker-edges) · [The original single-sink calculation](notes/2026-12-02-004557-the-action-on-a-module-at-a-triangular-sink.md)

Dependencies: gorenstein-symmetry-proof:78.

### 73. A projection across one exceptional object cannot give asymmetric regular dimensions

Status: proved/agent

Statement: On the perfect category of a finite-dimensional finite-global-dimension algebra let F be an autoequivalence and Q a scalar exceptional object. The thick images of R_Q F, where R_Q projects to the left orthogonal of Q, stabilize at the first positive m with RHom(Q,FᵐQ)≠0. When the functor is represented by an ordinary bimodule, both regular dimensions of its square-zero extension are finite precisely when F preserves thick(Q,…,Fᵐ⁻¹Q), and both are infinite otherwise. For H=R_W U with W finitely generated admissible and U an autoequivalence, Hᵃε is invertible precisely when HᵃW=0. Under this condition with a>0, the opposite test holds exactly when U⁻¹W is in thick(W,…,Uᵃ⁻¹W). If the second U-translate of W equals its Serre image, both kernel filtrations stabilize at exponent two and the two eventual tests are equivalent. On a product of two Kronecker categories the equivalence holds for projection past every exceptional sequence of exterior helix objects, for product helix shifts and also for interchange of identical wild factors. On a smooth projective surface, compose an automorphism, line twist and shift with projection past line bundles on disjoint rational (−1)-curves, applying the projection last. Both tests hold exactly when the full orbits of these bundles up to shift form a finite mutually orthogonal collection.

Evidence: [The first nonzero morphism between translates and a rational blowup example](notes/2026-12-02-004557-growing-ideal-sheaves-and-boundary-projections.md#the-first-nonzero-morphism-between-translates-determines-the-stable-image) · [The admissible subcategory](notes/2026-12-05-050451-the-counit-for-projection-across-an-admissible-subcategory.md) · [Several exceptional curves](notes/2026-12-05-050451-projection-across-several-exceptional-curves.md) · [The second translate](notes/2026-12-05-061315-the-second-translate-of-an-admissible-subcategory.md) · [Two Kronecker helices](notes/2026-12-05-061315-projecting-across-exceptional-sequences-on-products-of-kronecker-helices.md).

Dependencies: 59.

### 74. Finite resolutions at a scalar vertex and the obstruction from old injectives

Status: proved/agent

Statement: Let A be split basic, f primitive with fAf=k, e=1−f, R=eAe and V=fAe. If the last nonzero degrees of Torᴿ(V,X) are unbounded over finite left R-modules of finite projective dimension, the simple right module at f has infinite projective dimension. In the five-vertex scalar context with V=S₄, zero reverse product and other bridge a nonempty finite sum of positive syzygies of returning points, right induction preserves the old projective dimensions 4+2j. For the 380-dimensional two-point extension, the scalar left injective detects infinite right dimension by the multiplicity of the last Tor group for every extension parameter.

Evidence: [The last projective over f, the multiplicity in the first syzygy of an injective, and the rational 735-dimensional calculation](notes/2026-12-02-015515-a-returning-simple-at-a-scalar-vertex-over-the-five-vertex-algebra.md) and [the opposite multiplicity condition and 380-dimensional family](notes/2026-12-02-022131-extremal-tor-multiplicities-and-a-two-point-extension.md), and [the support of the restricted maps](notes/2026-12-02-022229-where-the-product-at-a-scalar-vertex-must-land.md).

Dependencies: 21, 23.

### 75. Restriction to an idempotent with full socle support detects infinite projective dimension

Status: proved/agent

Statement: Let e be an idempotent of a basic finite-dimensional algebra A. If every simple composition-factor type of the left module Ae occurs in its socle, then the minimal projective cover P→X of any finite right module of finite projective dimension restricts at e to an isomorphism Pe→Xe.

Evidence: [The last nonzero restricted summand and the rational 66-dimensional algebras](notes/2026-12-02-022642-the-last-nonzero-projective-at-a-frobenius-corner.md).

Dependencies: none.

### 76. Finite complexes of interval syzygies distinguish the returning points

Status: proved/agent

Statement: Over ℚ every induced dual returning point complex of the 336-dimensional algebra is represented by a bounded complex of old projectives and syzygies of the four dual s-intervals at depths 0 through 11. If all but at most one new primitive type of an enlargement restrict on the right to sums of those intervals, the left regular injective dimension is infinite. The conclusion also holds for inflated successive extensions on one fixed edge. Endomorphism algebras of the regular module, the last simple and any chosen intervals have two infinite sides, as does each single-interval replacement by its first syzygy.

Evidence: [The bounded ordinary complexes and their fibre comparisons](notes/2026-12-02-030408-finite-syzygy-complexes-that-distinguish-every-returning-point.md), [the exterior filtration, the actual interval subcomplex and the four syzygy replacements](notes/2026-12-02-024003-four-intervals-generate-the-point-complexes-but-cannot-resolve-them.md), with [the exact rational Hom, Ext and Cartan calculations](../../results/gorenstein-symmetry-counterexample/interval-bridges.md).

Dependencies: 10, 13.

### 77. Four interval tests prescribe all Ext groups at the exceptional new vertex

Status: proved/agent

Statement: In a split basic enlargement of the rational 336-dimensional corner, suppose all additional right projective restrictions except type f have uniformly bounded Tor degrees against the lowering modules. Finite left regular injective dimension requires Extⁿ_A(S_f,Ae) over Γ to have a five-term linear projective resolution with equal multiplicities and invertible s coefficients for every n. If fAe=S₄, the last Ext into A is in degree four and equals Ext⁴_Γ(N₀,Γ)⊗_ΓeA as a right A-module. In the seven-object construction with new rows S₄ and K=Ω(DT₄), every endomorphism subcategory retaining all maps from old projectives has infinite left dimension if it retains a monomorphism from K to its cover or respects the return grading.

Evidence: [Interval orthogonality, the filtration by projective degree and the top Ext comparison](notes/2026-12-02-025451-the-four-interval-tests-determine-the-old-fibres-in-every-ext-degree.md) and [the obstruction for every selection of return maps containing a monomorphism](notes/2026-12-02-030031-no-injective-return-from-the-fourth-interval-syzygy-to-its-cover.md), and [graded subcategories and a mixed return with the same integral Cartan matrix](notes/2026-12-02-031923-graded-return-maps-and-the-second-extension-in-a-mixed-algebra.md).

Dependencies: 13.

### 78. Every radical-layer generator over the rational 336-dimensional algebra satisfies symmetry

Status: proved/agent

Statement: For the rational five-vertex algebra R, let G contain the indecomposable left projectives and any selection of their proper radical truncations. Its endomorphism algebra has finite global dimension exactly when no consecutive lengths at one vertex and no adjacent vertices at one length are both omitted. All other selections have both regular injective dimensions infinite.

Evidence: [Relative resolutions, graded Cartan determinants and triangular endomorphism algebras](notes/2026-12-02-030732-regular-dimensions-for-every-radical-layer-generator-of-the-five-vertex-algebra.md) and [the rational calculation for all twenty optional truncations](../../results/gorenstein-symmetry-counterexample/adr-thinnings.md).

Dependencies: none.

### 79. The socle map to the last interval excludes all deep syzygies

Status: proved/agent

Statement: Let R=Γ⋉J be the rational five-vertex algebra, S its last right simple, U=DT₄ and η:S→U the socle inclusion. For the lowering family N_j and every nonzero torsionless right W with WJ=0, some j∈{1,2} gives Tor_p^R(W,N_{p+j})≠0 for every p≥0. The map η cannot factor through a third or higher syzygy, or a positive syzygy of an inflated module. It also cannot factor through the second syzygy of an extension of two arbitrary sums of dual intervals. For A=End_R(R⊕S⊕U⊕Z) with torsionless Z containing neither S nor U as a summand, finite left regular injective dimension requires η to factor through add Z if Z has uniformly bounded Tor against the N_j.

Evidence: [The socle action, the stable syzygy of the interval quotient and the first Ext test](notes/2026-12-02-032734-the-socle-map-to-the-last-interval-excludes-all-deep-syzygies.md) and [the exact rational calculation](../../results/gorenstein-symmetry-counterexample/socle-probes.md), and [the universal approximation in degree two](notes/2026-12-02-034609-regular-dimensions-for-all-lines-of-terminal-interval-extensions.md).

Dependencies: 77.

### 80. Two independent returns resolve the projective at the last interval

Status: proved/agent

Statement: Over the rational 336-dimensional algebra R, with P₄ its last right projective, S its last right simple and U=DT₄, an absolutely indecomposable 22-dimensional right module W embeds into a projective and has zero positive Tor with every lowering module. There is an exact sequence 0→P₄⁴→W→U→0 staying exact under Hom_R(R⊕S⊕W,−). The projective at U in the resulting endomorphism algebra of R⊕S⊕W⊕U has left injective dimension exactly two. Every other primitive left projective has infinite injective dimension, and both regular injective dimensions are infinite. Both regular dimensions also stay infinite for every finite selection from the projective line of such W, with the seed syzygy, the universal projective extension of U and U each optional.

Evidence: [The independent return maps, projective kernel and two-sided obstruction](notes/2026-12-02-034129-two-independent-returns-resolve-the-projective-at-the-last-interval.md) and [the rational comparison and exact resolution](../../results/gorenstein-symmetry-counterexample/socle-probes.md), and [the class and Cartan matrix for every parameter](notes/2026-12-02-034609-regular-dimensions-for-all-lines-of-terminal-interval-extensions.md), and [the addition of the universal extension](notes/2026-12-02-035042-adding-the-universal-projective-extension-to-the-terminal-interval-family.md), and [adding old injectives and extensions through their quotients](notes/2026-12-02-040858-adding-old-injectives-and-extensions-through-their-quotients.md).

Dependencies: 79.

### 81. The endomorphism algebra of a Frobenius algebra and its partial socle quotient detects the opposite regular side of the quotient

Status: proved/agent

Statement: Let S be split basic Frobenius without semisimple factors, W a subset of its primitive left projective labels, and B the quotient by the sum of their socles. For E=End_S(S⊕B) on left modules, either regular injective dimension of E is finite exactly when the opposite regular injective dimension of B is finite. In the Ext¹ quiver of the left simples of S, the left little finitistic dimension of B is zero exactly when every marked vertex receives an arrow from a marked vertex. The right criterion uses outgoing arrows.

Evidence: [Relative projective resolutions, the arrow test, and a 26-dimensional quotient](notes/2026-12-02-041144-regular-dimensions-and-the-arrow-criterion-for-partial-frobenius-socle-quotients.md).

Dependencies: none.

### 82. Orthogonality outside the projective-injectives forces the reverse regular bound

Status: proved/agent

Statement: Let A be split basic, Ae its basic sum of indecomposable left projective-injectives, and f_i the remaining primitive idempotents. Put C=A/ᴸAeA. If id(A_A)=d<∞, asymmetry requires H^t(f_i C f_j)≠0 for some distinct i,j and 1−d≤t≤0. With precisely two omitted types, both must occur in each minimal resolution of a nonprojective indecomposable left injective. If C is a graded radical-square-zero two-cycle with nonpositive arrow degrees and zero differential, every two-summand basic presilting object generates and the opposite regular dimension is finite.

Evidence: [The finite-width test and the ordinary examples](notes/2026-12-02-043700-two-interacting-derived-corners-and-their-injective-resolutions.md) and [the local factors of the derived quotient](notes/2026-12-02-041144-orthogonality-after-quotienting-by-the-projective-injectives.md).

Dependencies: none.

### 83. Ordinary Yoneda algebras of finite sets of moving point ideals have two infinite regular dimensions

Status: proved/agent

Statement: Let T be a graded automorphism twist of k[x₁,…,x_d], d≥3, and I₁,…,I_m the ideals of finitely many distinct rational projective points, m≥1, each with infinite orbit. In D=End_T(T⊕I₁⊕⋯⊕I_m) take all homogeneous maps, with the nonnegative grading specified in the proof. For the sum L of the simple right modules at the degree-zero vertices, the ordinary Yoneda algebra Ext*_D(L,L) is finite-dimensional and both regular injective dimensions are infinite, even if several marked points lie in one orbit. Both dimensions are also infinite for the fixed point [1:0:0] of diag(1,2,3) over ℚ in the plane.

Evidence: [Resolutions over the twisted polynomial algebra and the signed Cartan calculation](notes/2026-12-02-041144-regular-dimensions-of-ordinary-yoneda-algebras-of-moving-point-ideals.md).

Dependencies: none.

### 84. Finitistic dimensions at individual colours and a fixed Frobenius algebra realizing all four finiteness conditions

Status: proved/agent

Statement: For the coloured Frobenius cycle with m,d≥3, choose all projectives and vertex simples and any finite lists of proper nonsimple edge modules. On each side finiteness of the little finitistic dimensions of all the nonempty Kronecker endomorphism algebras implies the same for the full generator endomorphism algebra. Over a single rational 15-dimensional Frobenius algebra, each split basic finite-dimensional rational algebra H admits such a generator whose endomorphism algebra matches H separately on both regular injective-dimension finiteness conditions and both little finitistic-dimension finiteness conditions. In this realization, deleting an active mark indexed by 1−h leaves finite right regular dimension exactly when Hh has finite injective dimension as a right hHh-module. If H has infinite right regular dimension, every deletion of a single auxiliary mark has infinite right dimension. A connected asymmetric input, if one exists, can be chosen with every single-mark deletion right-infinite.

Evidence: [The relative syzygy bounds, lifting and the three-arrow realization](notes/2026-12-02-043700-finitistic-dimensions-at-marked-edges-and-a-fixed-frobenius-host.md) · [Single-mark deletions and connected inputs](notes/2026-12-05-063744-single-mark-deletions-in-the-fixed-rational-frobenius-realization.md).

Dependencies: none.

### 85. Two regular extension groups obstruct Kronecker realizations of an algebra

Status: proved/agent

Statement: For every rational d-arrow Kronecker representation U, d≥3, with endomorphism algebra H the 336-dimensional five-vertex algebra or its opposite, Ext¹(U,U) has infinite injective dimension over H on each side. In the coloured construction with all simples marked, this edge forces at least two primitive injectives of infinite projective dimension on each side, independently of the other edges. If the simple passes at most one of the five translates passes. More generally finite injective dimension of Ext¹(U,U) for a regular Kronecker sum forces every sufficiently high indecomposable rigid top regular Ext with penultimate group in its additive closure to be faithful with scalar endomorphisms. This excludes the five-vertex algebra tensored with any finite-dimensional split local rational algebra on both sides. Its 260-dimensional faithful quotient by Ann(T) fails the action-cone test for every bounded complex on either side and its first two lowering modules have infinite projective dimension.

Evidence: [The two highest regular Ext groups and the reflection proof](notes/2026-12-02-045700-two-consecutive-regular-ext-groups-exclude-every-kronecker-realization-of-the-five-vertex-edge.md), [the faithful quotient and the Cartan kernels](notes/2026-12-02-050600-the-faithful-quotient-of-the-terminal-module-fails-the-action-test-modulo-five.md), and [the marked simple, point modules and the top-degree test](notes/2026-12-02-043700-the-top-regular-extension-obstructs-rectangular-kronecker-pencils.md).

Dependencies: 67.

### 86. Finitistic bounds for ordered products and Gorenstein symmetry for all ordered quadratic PBW algebras

Status: proved/agent

Statement: If R⊂A is unital, A is left R-projective and (rad R)A is an ideal, each big or little left finitistic dimension of A is at most the sum of the corresponding dimensions of R and A/(rad R)A. For a split basic quadratic PBW path algebra over any field with monochrome products zero, all strictly increasing colour paths as normal words and linear interchanges preserving multidegrees and endpoints, the two big finitistic dimensions are bounded by the sums of the respective monochrome bounds and hence by m(r−1) for m colours and r vertices. Gorenstein symmetry holds without a rank or colour restriction. The indicated 36-dimensional five-colour family has both regular dimensions four when all five optional coefficients are nonzero and both infinite otherwise.

Evidence: [Radical reduction and ordered products](notes/2026-12-12-091207-finitistic-dimensions-under-radical-reduction-and-all-ordered-pbw-colours.md) · [The multigraded restrictions, bounded bimodule syzygies and a four-colour family](notes/2026-12-02-043700-ordered-quadratic-pbw-algebras-with-at-most-four-arrow-colours.md) and [the five-colour family and its singular specializations](notes/2026-12-02-052300-regular-dimensions-in-a-five-colour-pbw-family.md).

Dependencies: 9.

### 87. Every nonconstant cyclic repetitive corner on the two five-vertex inputs has two infinite regular dimensions

Status: proved/agent

Statement: Let H be the rational 336-dimensional algebra or its 260-dimensional faithful terminal quotient. At each of m≥2 layers of the cyclic repetitive algebra of H retain any subset of primitive labels, allowing empty layers and requiring a nonzero corner. The corner is self-injective when all subsets agree and has both regular injective dimensions infinite otherwise.

Evidence: [The adjacent-layer conditions and the two finite graphs](notes/2026-12-02-052300-idempotent-corners-of-cyclic-repetitive-algebras-on-the-two-five-vertex-cores.md).

Dependencies: 74, 85.

### 88. Terminal transposes in a two-layer algebra force both regular dimensions to be infinite

Status: proved/agent

Statement: Let A be split basic over k, V=A⊕L₁⊕⋯⊕L_s with distinct indecomposable nonprojectives of right projective dimension one and s>0, and B=End_A(V). In the two-layer repetitive algebra of B keep the idempotent of A in the first layer and all vertices in the second. If each Ext¹_A(L_i,A) has infinite left projective dimension and the stable endomorphism ring of the added sum is k^s, both regular injective dimensions are infinite. With interacting summands a 75-dimensional rational example passes both integral crossing-degree comparisons and has an infinite summand in the third syzygy of a primitive injective. The unique nonzero Morita-context pairing on its fixed diagonal and crossing actions removes all simple summands there but preserves two infinite regular dimensions.

Evidence: [The relative resolutions, persistence under tensor products and the dimension-1,577 example](notes/2026-12-02-052300-two-repetitive-layers-from-a-generator-of-projective-dimension-one.md) and [The pencil, direct summand and coupled width-two family](notes/2026-12-02-053900-two-layer-pencils-and-the-third-syzygy-of-a-primitive-injective.md) and [all admissible return products](notes/2026-12-02-054900-all-return-products-on-the-two-layer-pencil.md).

Dependencies: 67.

### 89. Almost-split extensions can move the unique infinite primitive on one side

Status: proved/agent

Statement: For the specified rational exterior cover of period L divisible by three, with a nonempty set of pairwise nonadjacent point marks, the primitive injective projective dimensions at each mark are its next and preceding cyclic gaps in the two orientations. At period nine one almost-split middle term repairs the old infinite right injective while retaining the opposite failure and introducing an infinite right injective at the new vertex. Of all 512 subsets of its nine translates, 151 make both regular dimensions finite, and 361 leave both infinite. More generally, adjoining any finite list of even chains of any lengths on an exterior cover of period L divisible by three satisfies symmetry. For maximum marked length H all nonprojective chain summands in the injective tests have length at most 5H+L, or 4H+8 when L=9.

Evidence: [The marked relative resolutions and the exhaustive period-nine calculation](notes/2026-12-02-052300-isolated-infinite-injectives-at-an-exterior-beilinson-slice.md) and [the uniform length bound for arbitrary even chains](notes/2026-12-02-055100-regular-symmetry-for-all-even-chain-markings-of-the-exterior-slice.md).

Dependencies: none.

### 90. Mixed extensions against moving points of a rational quantum exterior cover have simultaneous eventual vanishing

Status: proved/agent

Statement: On the six-vertex symmetric three-generator quantum exterior cover at q=2, every module has eventually zero positive Ext against a given moving point in both orders or has nonzero Ext in unbounded degrees against every moving point in both orders. A generator obtained by adjoining finitely many marks from the stable thick subcategory of moving points, at least one nonprojective, has two infinite regular dimensions. So do all 128 generators formed from one specified moving point or it and its first syzygy together with any subset of the six simples.

Evidence: [The generic rank formula, the stable category and the simple-module corrections](notes/2026-12-02-053500-moving-points-and-generic-ranks-on-a-quantum-exterior-slice.md).

Dependencies: none.

### 91. The terminal regular extension and one arbitrary further vertex cannot repair the rational five-vertex algebra

Status: proved/agent

Statement: Let e,f,g be orthogonal idempotents summing to one in a finite-dimensional rational algebra, with eAe the 336-dimensional five-vertex algebra, f,g primitive, fAf=ℚ, eAf=0 and fAe its terminal right regular extension T. Both regular dimensions are infinite, for arbitrary remaining products. In particular End_R(R⊕T⊕W) has both regular dimensions infinite for every indecomposable right R-module W.

Evidence: [Eliminating the scalar summand and the third self-extension of T](notes/2026-12-02-052300-the-terminal-extension-and-one-further-vertex-cannot-repair-the-regular-module.md).

Dependencies: 74, 85.

### 92. Finite regular injective dimension descends past simple modules of projective dimension one

Status: proved/agent

Statement: For a finite-dimensional algebra A and an idempotent e, finite left regular injective dimension descends to eAe if every simple left A/AeA-module has A-projective dimension at most one. The conclusion also holds if these projective dimensions are finite and the derived idempotent quotient has finite total cohomology. In two 962-dimensional endomorphism algebras over ℚ, both regular dimensions are infinite despite the unimodular Cartan matrix and an epimorphism between added modules inducing isomorphisms on every positive lowering Tor group.

Evidence: [The descent argument, both explicit resolutions and the point-sensitive kernels](notes/2026-12-02-053800-descent-to-an-idempotent-corner-and-two-algebras-of-dimension-962.md).

Dependencies: 74, 76.

### 93. The two graded Cartan image tests agree even when the Cartan matrix is singular

Status: proved/agent

Statement: For a split basic finite-dimensional algebra with a homogeneous radical, degree-zero primitive idempotents and degree-zero semisimple quotient in an abelian grading, let C be the matrix of graded right projective columns and C* its degree-reversed transpose. Containment of im C* in im C implies equality. Thus either finite regular injective dimension forces identical integral group-ring spans for projective and injective columns, even when C is singular. A split summand of a syzygy can still represent a nonzero class modulo the projective span.

Evidence: [Stabilizing the images and the order-two summand](notes/2026-12-02-054400-the-two-graded-cartan-image-tests-are-equivalent-even-for-singular-matrices.md).

Dependencies: none.

### 94. A nonabelian grading gives a strictly one-sided Cartan obstruction

Status: proved/agent

Statement: Over any field there is a six-dimensional radical-square-zero algebra graded by the group ⟨t,x | txt⁻¹=x³⟩ whose right injective columns fail the graded projective-span test while all left injective columns pass. Both ordinary regular dimensions are infinite. In finite quotient gradings with x of order 6j+1, a fixed right injective requires at least 4j+1 projective terms in any finite Euler expression, while the left injective columns have expressions of uniformly bounded size. A 50-dimensional algebra has the same strict inclusion in the universal grading of its arrow presentation. Both its ordinary regular dimensions are infinite. A 59-dimensional three-vertex modification retains the selected one-sided test, but its left injective at the identified vertex has a simple summand in its first syzygy recurring twice every two degrees. The quiver and ordinary Cartan matrix alone force this doubling and infinite left regular dimension in every realization of that quiver. A different 59-dimensional presentation factors two arrows through the added vertex and retains the one-sided inclusion. A simple recurs in its third syzygy and both regular dimensions are infinite. In dimension 43 a left injective with an exact length-four resolution realizes the three-term group-ring coefficient of the inclusion, with one other left injective of infinite projective dimension.

Evidence: [The two quivers, the group-ring ideals and the finite-quotient lower bound](notes/2026-12-02-055100-a-nonabelian-grading-detecting-infinite-regular-dimension-on-one-side.md) and [the 50-dimensional universal grading](notes/2026-12-02-055300-a-one-sided-obstruction-in-the-universal-arrow-grading.md), [the length-four resolution](notes/2026-12-02-062754-a-length-four-resolution-realizes-the-nonabelian-cartan-coefficient.md), and [two factored arrows](notes/2026-12-02-063124-a-simple-recurs-in-degree-three-after-factoring-two-arrows.md).

Dependencies: 93.

### 95. A loopless node over a syzygy-finite complement preserves finite syzygy type

Status: proved/agent

Statement: Let A be split basic with a loopless vertex v at which all length-two passages vanish, and e=1−eᵥ. If all nth left syzygies over eAe belong to the additive closure of one finite module, all (n+2)nd left syzygies over A do as well. In particular a radical-square-zero complement gives finitely many indecomposable types in third syzygies on both sides and Gorenstein symmetry. Every realization of the three-vertex 59-dimensional quiver and its Cartan matrix has two infinite regular dimensions.

Evidence: [Syzygies over the source quotient and the projective restriction in the three-vertex quiver](notes/2026-12-02-060300-finite-syzygy-type-at-a-node-with-a-radical-square-zero-complement.md).

Dependencies: 89, 94.

### 96. Finite opposite regular dimension gives coherent predecessors of each sufficiently high syzygy

Status: proved/agent

Statement: If d=id(A_A)<∞ for a finite-dimensional algebra, every (d+1)st left syzygy starts an infinite projective coresolution in which each surjection onto the next cycle is a minimal cover. If ΩᵖS≅Sʳ with p≥1, r≥2 and S nonprojective indecomposable, some fixed power Sᵇ starts such a coresolution and id(_A A)=∞. A split basic counterexample of smallest dimension has no simple with ΩS≅Sʳ in either orientation.

Evidence: [Coherent predecessors and descent to the other corner](notes/2026-12-02-063248-coherent-predecessors-of-a-branching-simple-and-late-tor.md).

Dependencies: none.

### 97. The five-vertex algebra has unbounded finitistic dimension without a coherent projective coresolution

Status: proved/agent

Statement: Over characteristic zero the 336-dimensional algebra has no nonzero bounded-below acyclic minimal cochain complex of finitely generated projectives, on either side. Its rational lowering modules have arbitrarily large finite projective dimension. For the ordinary terminal right module their Tor with the mth lowering, m≥1, starts in degree m+1 and ends in degree 2m+4, with dimension one at both ends. In every unbounded-pd sequence over this algebra, some fixed distance from the final projective has unbounded dimension along each subsequence of diverging projective dimensions. Under any exact functor recovering consecutive right lowering modules as entire images of ambient regular cosyzygies, their indices must eventually be at least three apart. Under an exact section, even two increasing lowering modules cannot occur in order in an injective coresolution if the earlier one is the actual lift. For idempotent restriction any two such images force Tor with the crossing eA within a bounded distance of the terminal degree on every later probe. A lift of the whole sequence with bounded extra projective dimension cannot give a one-sided finite regular resolution. The original every-field selection witnesses also cannot be entire images when the composite Tor test against the selection base is bounded on the ambient injectives.

Evidence: [Lifting the Yoneda classes](notes/2026-12-05-101410-extension-classes-between-lowering-modules-and-exact-images-of-cosyzygies.md) · [The intervening injectives and the missing simples](notes/2026-12-05-101410-two-lowering-images-force-high-tor-on-every-later-probe.md) · [The terminal Tor groups, compactness and the two-term restriction](notes/2026-12-05-093300-terminal-betti-numbers-of-regular-cosyzygies-and-the-finitistic-dimension-witnesses.md) · [The exterior and Lie tests on a complex of projectives](notes/2026-12-02-064041-no-infinite-minimal-projective-coresolution-on-the-five-vertex-algebra.md), [the Tor formulas for the lowerings and their noninflated extensions](notes/2026-12-02-062754-first-and-last-tor-for-lowering-modules-and-jordan-extensions.md), and [the late branching in dimensions 355 and 387](notes/2026-12-02-063248-coherent-predecessors-of-a-branching-simple-and-late-tor.md).

Dependencies: 74.

### 98. A branching simple admits a single infinite chain of minimal syzygy predecessors

Status: proved/agent

Statement: A rational algebra of dimension 10,023 has a right simple S with Ω²S≅S² and a single infinite sequence Y₀=S, ΩYₙ₊₁≅Yₙ. Its first syzygy meets the old 8,917-dimensional corner and a nonzero product through that corner survives. For the two-vertex radical-square-zero block D with one arrow f→g and r≥2 arrows g→f, every algebra of the displayed form with eAh=I⊗S_f, hAe=De_g⊗K and eAhAe=0 has two infinite regular dimensions, for arbitrary old algebra, finite bimodule factors and admissible remaining product. For the connected line construction over either rational old algebra of dimension 8,917 or 17,834, both regular dimensions are infinite for every admissible initial row, line length, return module and specified product. In the 10,108-dimensional extension two simultaneous nonzero mixed products change a primitive right injective from infinite projective dimension to projective while preserving the predecessors.

Evidence: [Constructing the coresolution from an omitted simple](notes/2026-12-02-064041-a-branching-simple-with-a-single-infinite-chain-of-predecessors.md), [the two primitive injectives for all pairings and an extra vertex](notes/2026-12-02-064259-all-mixed-products-in-the-two-step-branching-construction.md), [the resolutions on arbitrary connected lines](notes/2026-12-02-065001-primitive-injectives-along-a-chain-attached-to-the-branching-simple.md), [the evaluation criteria for all initial rows](notes/2026-12-02-071414-evaluation-cones-for-injectives-on-attached-lines.md), and [the injective repaired by factoring an old arrow](notes/2026-12-02-071414-factoring-an-old-arrow-changes-an-infinite-injective-to-a-projective.md).

Dependencies: none.

### 99. Repairing the only infinite right injective on a wild exterior cover

Status: verified-computationally

Statement: The specified 683-dimensional rational endomorphism algebra has exactly one right injective of infinite projective dimension among its 42 primitive types. Its opposite has five, all at other labels. Adjoining the single 43-dimensional relative approximation kernel to the generator gives the originally exceptional injective projective dimension three. All five opposite failures persist and at least eight right injectives now have infinite projective dimension.

Evidence: [The generators, all 84 original dimensions and the rank-43 approximation](notes/2026-12-02-063124-repairing-the-unique-infinite-injective-on-a-six-vertex-exterior-algebra.md).

Dependencies: none.

### 100. Omitted simples with scalar projective endomorphisms over the rationals

Status: proved/agent

Statement: There are split basic connected rational algebras of dimensions 27,649 and 39,737, each with 41 simples, for which one vertex j satisfies eⱼLeⱼ=ℚ and Extⁿ_L(Sⱼ,L)=0 for every n≥0.

Evidence: [The graded ARC constructions and both complete Cartan matrices](notes/2026-12-02-071414-an-omitted-simple-with-a-scalar-projective-endomorphism-ring.md), and [the degree-zero Tate class under all abelian gradings in the displayed bases](notes/2026-12-02-073447-the-internal-degree-of-the-negative-tate-class.md).

Dependencies: none.

### 101. Three projective injectives on a branching algebra with equal integral Cartan lattices

Status: proved/agent

Statement: A connected 168,542-dimensional rational algebra has three specified projective right injectives, a right simple with Ω²S≅S² and a coherent chain of predecessors, and equal integral projective and injective Cartan lattices. The right injective at the first old mark and both injectives at the second old mark have infinite projective dimension for every associative choice of the two outer products on these bimodules. The two-corner argument also excludes the simultaneous 178,156-dimensional construction over the marked two-cycle.

Evidence: [Construction, dimensions and zero-product criterion](notes/2026-12-02-071613-three-projective-injectives-and-the-integral-cartan-test.md), [the independent omitted primitive](notes/2026-12-02-072059-the-second-omitted-injective-survives-matched-products.md), [nonzero compatible multiplications](notes/2026-12-02-072059-associative-products-preserving-three-projective-injectives.md), [restriction over an arbitrary Frobenius corner](notes/2026-12-02-072415-two-corner-restrictions-over-a-frobenius-marked-algebra.md), and [the simultaneous products](notes/2026-12-02-072415-two-independent-products-over-the-marked-two-cycle.md).

Dependencies: 100.

### 102. Relative injectives belonging to mutually self-orthogonal Frobenius modules separate in the singularity category

Status: proved/agent

Statement: For L=End_R(R⊕⊕Xᵢ) over a finite-dimensional Frobenius algebra, with the nonprojective indecomposable Xᵢ pairwise distinct and mutually Ext-orthogonal in every positive degree including on the diagonal, each corresponding primitive right injective lies outside the singular thick subcategory generated by the other such injectives. In any enlargement whose restricted projectives belong to that subcategory modulo perfects, this primitive still has infinite projective dimension.

Evidence: [Fully faithful comparison on deep syzygies and the separation argument](notes/2026-12-02-072059-the-second-omitted-injective-survives-matched-products.md).

Dependencies: none.

### 103. Directed extension groups and primitive dimensions for markings over Frobenius algebras

Status: proved/agent

Statement: A rational symmetric algebra admits indecomposables N,X with N self-orthogonal in positive degrees, Extⁿ(X,N)=0 for n>0, Extⁿ(N,X) nonzero in unbounded degrees, and Extⁿ(X,X) nonzero for every n>0. A third module forces both regular dimensions of End(T⊕N⊕X) infinite. On the two-sheet Frobenius algebra every finite marking in the thick subcategory generated by the two sheet modules that includes a nonprojective mark has two infinite regular dimensions.

Evidence: [The directed pair, detecting module and full mirror](notes/2026-12-02-071414-a-directed-tachikawa-pair-and-the-third-module-detecting-infinite-dimension.md) and [the complete primitive profile of a three-mark example](notes/2026-12-02-071414-a-cross-sheet-cone-and-all-primitive-injective-dimensions.md) · [The two boundary shifts and their primitive injectives](notes/2026-12-04-231849-two-boundary-shifts-and-the-primitive-injectives-of-their-endomorphism-algebras.md).

Dependencies: none.

### 104. A one-dimensional matching space excludes every return at a scalar marked vertex

Status: proved/agent

Statement: In the scalar construction at branching index two, suppose jLj=k and Hom_L(Dₖ(Lj),jL)=kh, where h is nonzero and h(Dₖ(Lj))Lj=0. For every finite return and associative outer multiplication, at least one of the right injectives at j and b has infinite projective dimension, and both regular dimensions are infinite. In the one-dimensional active satellite fibre, the b-injective is perfect precisely when the old evaluation cone Z is perfect over L, Zj is acyclic and RHom_L(Z,jL)=0. This settles every return on the rational 82-vertex host.

Evidence: [Arbitrary evaluation images and the one-mark obstruction](notes/2026-12-02-075313-proper-evaluation-rigidity.md), [the surjective case and split syzygy bounds](notes/2026-12-02-073802-the-evaluation-map-and-finite-projective-dimension-at-the-satellite.md), and [a nonsplit return of equal kernel and cokernel passing the integral Cartan test](notes/2026-12-02-075313-nonsplit-nakayama-return.md).

Dependencies: none.

### 105. Prescribed finite primitive injective dimension alongside a doubling simple

Status: proved/agent

Statement: For every n≥1 there is a connected split basic rational algebra of dimension 169,745+2n on 86+n vertices with a primitive right injective of projective dimension exactly n, at least n+3 finite primitive right injectives, nonzero products through both outer corners, and a simple S with Ω²S≅S² and a coherent infinite chain of predecessors. Both regular injective dimensions are infinite.

Evidence: [The source extension and explicit resolutions](notes/2026-12-02-075342-prescribing-finite-dimension-at-the-satellite.md).

Dependencies: 100, 104.

### 106. Primitive injective dimensions after marking Gorenstein-projectives

Status: proved/agent

Statement: For A=End_C(C⊕M) over a finite-dimensional Iwanaga–Gorenstein algebra C with M Gorenstein-projective, every old primitive injective has finite projective dimension on both sides. On a new label U, finiteness is determined by termination of right marked approximations of the stable Auslander–Reiten translate of U and, on the opposite side, left marked approximations of its inverse translate. If C has finite Cohen–Macaulay type, A has finite syzygy type on both sides and satisfies Gorenstein symmetry. For the stated rational 735-dimensional corner there are precisely five nonprojective indecomposable Gorenstein-projectives; adjoining any one or more gives global dimension at most twelve. If the suspension permutes the nonzero marking in the stable category, any violation descends in the same orientation to the strictly smaller stable endomorphism algebra of the marking.

Evidence: [The approximation criterion and finite-type case](notes/2026-12-02-075313-primitive-injectives-after-marking-gorenstein-projectives.md), [the five indecomposables and their stable shifts](notes/2026-12-02-075313-five-singular-objects-of-the-exterior-corner.md), and [two termwise closure criteria](notes/2026-12-02-075313-termwise-closures-of-primitive-resolutions.md). [Suspension-closed markings](notes/2026-12-02-082323-shift-closed-markings-and-the-smaller-stable-endomorphism-algebra.md).

Dependencies: none.

### 107. Two independent satellite matching maps still force infinite dimensions on both sides

Status: proved/agent

Statement: Adjoin two scalar vertices with the stated dual off-diagonal modules and zero inner products to the balanced rational 82-vertex algebra. At branching index two its matching space has dimension two, and the complete algebra with both matching maps active and full satellite return has dimension 173,352 and equal integral Cartan lattices. Every finite return and every associative choice of the outer products on this enlarged host gives two infinite regular injective dimensions. The same conclusion holds with a single additional scalar vertex, one incoming copy and two outgoing copies on the balanced host. On either rational two-sheet input, arbitrary positive multiplicities mᵢ,nᵢ at independent scalar satellites with Σmᵢnᵢ≥3 violate the full integral Cartan test for every return.

Evidence: [The two matchings, exact lattice test, and split syzygy at full rank](notes/2026-12-02-075759-two-independent-satellite-matching-maps.md) and [the arbitrary-multiplicity congruence](notes/2026-12-02-080204-cartan-obstruction-for-scalar-satellites-with-multiplicities.md). [A grading for the rectangular multiplicities](notes/2026-12-02-081932-a-grading-on-the-rectangular-satellite.md).

Dependencies: 101, 102.

### 108. Successive one-sided repairs at a moving point

Status: proved/agent

Statement: For every h≥1 the rational endomorphism algebra of the twisted Beilinson Frobenius generator and the first h dual truncations at [1:1:1] has exactly one right primitive injective of infinite projective dimension, at the last truncation. Every earlier point injective has projective dimension three, every opposite point injective has infinite projective dimension, and the three Frobenius labels are projective on both sides. Adding the next truncation preserves every earlier repair and every opposite failure. A line through the point avoiding its other translates leaves these point tests unchanged. In the singularity category the graded self-endomorphism dimensions of the last imperfect right injective are (h+1)² times 1,2,1 in degrees 0,1,2 and zero elsewhere. For h≥2, every nonzero elementary socle extension with all targets at that last mark leaves some right injective imperfect. Every extension by elementary socle relations between point marks has two infinite regular dimensions, for arbitrary sources, targets and classes. The single nonsplit class from first to last at h=3 has dimension 116 and all three right point injectives imperfect.

Evidence: [Successive point repairs](notes/2026-12-02-081932-successive-one-sided-repairs-at-a-moving-point.md) · [Adding a curve](notes/2026-12-02-081932-a-curve-through-the-moving-point.md). · [Singular self-maps of the last injective](notes/2026-12-05-042258-singular-self-maps-of-the-last-injective-in-the-moving-point-tower.md) · [All choices of sources and extension classes](notes/2026-12-05-042258-elementary-socle-extensions-at-the-last-moving-point-mark.md) · [The internal point-simple resolutions and graded Cartan obstruction](notes/2026-12-05-042943-all-elementary-relations-between-moving-point-marks.md)

Dependencies: 106.

### 109. Complete Beilinson markings at a moving point

Status: proved/agent

Statement: At every finite height the full Beilinson triple gives finite global dimension. The right point injectives have projective dimensions 3,…,3,5 and each opposite point injective has projective dimension six. Finite global dimension also holds after replacing a terminal interval of the triple by first syzygies, shifting the whole triple forward once, or replacing it by three consecutive twists of the ideal sheaf of the point.

Evidence: [Complete resolutions with line bundles](notes/2026-12-02-082323-three-line-bundles-complete-the-point-resolutions.md) · [Resolutions of the opposite injectives](notes/2026-12-02-082323-the-opposite-point-injectives-have-dimension-six.md) · [Replacing a terminal interval of bundles](notes/2026-12-02-082930-replacing-a-terminal-interval-of-the-beilinson-projectives.md) · [The shifted triple](notes/2026-12-02-082930-moving-all-three-line-bundles-one-degree.md) · [The ideal-sheaf construction](notes/2026-12-02-083533-three-ideal-sheaves-at-a-moving-point.md).

Dependencies: 108.

### 110. Periodic returns of point modules in the shifted Beilinson construction

Status: proved/agent

Statement: Over ℚ mark the three first cosyzygies of the Beilinson projectives together with a nonzero finite collection of point modules at each of finitely many rational points of the plane, assuming that the ordinary endomorphism algebra of their sum has finite global dimension. For any projective transformation, a complete orbit in the marked support forces both regular dimensions to be infinite. When the support contains no complete orbit the ordinary endomorphism algebra has finite global dimension. At the fixed point of the specified unipotent transformation both dimensions remain infinite for all curvilinear truncations on a single nonfixed rational projective line.

Evidence: [Proof of the orbit criterion](notes/2026-12-02-083810-complete-orbits-of-point-modules-in-the-shifted-beilinson-construction.md) · [A fixed point with moving tangent](notes/2026-12-02-083810-curvilinear-jets-on-a-moving-line-through-a-fixed-point.md). [The degree-two trace and arbitrary punctual marks](notes/2026-12-02-084139-a-degree-two-trace-for-arbitrary-punctual-modules.md).

Dependencies: 109.

### 111. An infinite family of stable bricks in the exterior corner

Status: proved/agent

Statement: The 630-dimensional rational exterior corner has a rational projective line of pairwise Hom-orthogonal stable bricks. Marking any r distinct members keeps all 41 old primitive injectives finite on both sides and gives exactly r infinite primitive projective dimensions on each side, one at each new injective. Its singularity category has the stated dg model on seven generators.

Evidence: [Seven generators and a pencil of stable bricks](notes/2026-12-02-081932-a-pencil-of-bricks-in-the-630-dimensional-algebra.md).

Dependencies: 106.

### 112. Gorenstein-projective markings over periodic complexes of Kronecker modules

Status: proved/agent

Statement: Let R be the rational two-arrow Kronecker algebra and let C be its tensor product with the radical-square-zero algebra on an oriented cycle of any length. For every finite Gorenstein-projective M the algebra End_C(C⊕M) satisfies Gorenstein symmetry. When a mark corresponds to a shifted line bundle, all sufficiently high syzygies lie in a single finite additive category.

Evidence: [Relative resolutions in the periodic Kronecker category](notes/2026-12-02-082323-periodic-kronecker-markings-and-their-relative-syzygies.md).

Dependencies: 106.

### 113. All selections of the three Beilinson bundles and their first shifts at height two

Status: proved/agent

Statement: At the rational moving point with the first two dual truncations retained, take any subset of the nine marks given by the three Beilinson projectives, their first syzygies and their first cosyzygies. Exactly 102 of the resulting ordinary endomorphism algebras have finite global dimension. The other 410 have infinite left and right regular injective dimension.

Evidence: [Classification of all 512 selections](notes/2026-12-02-084139-all-512-markings-by-three-bundles-and-their-first-shifts.md) and [the exact graded Cartan calculation](../../results/gorenstein-symmetry-counterexample/phased-repairs.md).

Dependencies: 109.

### 114. Which arrangements of lines and point jets give finite regular dimension

Status: proved/agent

Statement: At height h≥1 of the rational moving-point tower mark two neighboring twists on each of h+1 distinct lines through the point. Every right proper injective has projective dimension three except the last point, which has projective dimension four. Every opposite proper injective has projective dimension four. For any arrangement of at least two distinct rational lines, with twists 1 and 2 and complete point towers, the two regular dimensions equal four precisely when the marked points are all the pairwise intersections and each height is one less than the number of lines there. Otherwise both are infinite. Global dimension is infinite throughout.

Evidence: [Interpolation and the complete primitive resolutions](notes/2026-12-02-085119-resolving-all-injectives-with-lines-through-the-moving-point.md) · [Number of lines and the normalization quotient](notes/2026-12-02-085119-the-number-of-lines-and-the-graded-cartan-obstruction.md) and [ordinary resolutions and the line–conic comparison](../../results/gorenstein-symmetry-counterexample/transverse-curves.md). [Arbitrary arrangements](notes/2026-12-02-091302-the-regular-dimensions-for-an-arbitrary-line-arrangement.md).

Dependencies: 108.

### 115. The common conductor jet of two tangent rational branches

Status: proved/agent

Statement: Take two smooth plane curves of degrees one or two meeting only at a rational point of contact order two or four. Mark neighboring intrinsic twists on each and any selection of their common curvilinear jets that includes the full intersection. Both regular dimensions are exactly four. For the tangent line and conic with the stated ordinary branch twists, arbitrary finite curvilinear point markings omitting the full jet force both sides infinite.

Evidence: [A tangent line and conic](notes/2026-12-02-090704-the-jets-at-a-tangent-line-and-conic.md) · [The general contact calculation](notes/2026-12-02-090704-the-conductor-jet-of-two-rational-branches.md) · [The missing jet](notes/2026-12-02-090704-cartan-obstructions-to-omitting-the-intersection-jet.md).

Dependencies: 108.

### 116. The singularity category of the completed concurrent-line construction

Status: proved/agent

Statement: For m≥2 lines with the complete jet tower and the stated Beilinson stalk realizations, the graded singularity category is Dᵇ(coh ℙ²). The deck functor is pullback by the inverse projective transformation, twist by O(m−3), and shift by three. At m=3 the ordinary singularity category has the stated twisted periodic dg model. Of the 512 markings by three projectives in three phases, 343 have global dimension at most fifteen, all 168 nonempty markings that omit a projective type have two infinite regular dimensions, and the empty marking retains dimension four. Every finite collection of the specified invertible fixed-point Koszul bands gives two finite regular dimensions.

Evidence: [The conductor and singularity category](notes/2026-12-02-090704-the-singularity-category-after-completing-a-point-with-lines.md) · [Nongradable Koszul bands](notes/2026-12-02-091302-period-three-koszul-bands-at-a-fixed-point.md).

Dependencies: 106, 114.

### 117. Glued branch fibres and the first approximation kernel

Status: proved/agent

Statement: The stated three- and four-line algebras over ℚ have precisely one right and one left primitive injective of projective dimension four at different vertices. Adjoining the dual first-kernel summand gives algebras of dimensions 218 and 327 with precisely one infinite primitive injective on each side. Any further collection of punctual additions of Loewy length at most three, and any collection of curvilinear additions of arbitrary length, keeps both sides infinite. For three lines, shifting a pair of line marks on any one branch while retaining the original pair gives two regular dimensions four. Further adjoining a point jet of height at least two in any phase of absolute value at least two gives two infinite primitive injectives at that jet.

Evidence: [Glued fibres, kernels and shifted branches](notes/2026-12-02-092404-the-first-kernel-for-glued-branches.md) · [Complete local stalk and punctual tests](notes/2026-12-02-092404-punctual-changes-after-adjoining-the-kernel.md) · [Separated phases](notes/2026-12-02-092814-a-separated-shifted-point-has-two-infinite-injectives.md).

For the two phases of absolute value two, the conclusion holds for all triples of distinct lines through the point, including incidences with adjacent iterates. [Uniform graded residues](notes/2026-12-02-093849-the-residue-of-a-shifted-point-on-an-orbit-chord.md).

Dependencies: 108, 114.

### 118. Incidence equations and regular dimensions for fifteen point pencils

Status: proved/agent

Statement: In the stated rational concurrent-line family with arbitrary punctual marks and invertible punctual Hom matrix G, finiteness of either side requires dᵗG⁻¹d=m(m−1)/2 for point lengths d and m lines, along with the individual incidence conditions. For the specified fifteen point modules, 407 labelled incidence patterns pass both integral graded tests at arbitrary line counts. Of the 229,369 configurations on the specified fixed lines, exactly 51 have both regular dimensions four and all the others have both infinite. A separate 238-dimensional example intercepts the first forward orbit point and still has two infinite regular dimensions.

Evidence: [Incidence, the fixed census and its escaping summands](notes/2026-12-02-092814-the-two-regular-dimensions-for-a-fixed-list-of-point-pencils.md) · [Reproduction](../../results/gorenstein-symmetry-counterexample/pencil-markings.md).

Dependencies: 108, 114.

### 119. The two regular dimensions for point marks on the coordinate triangle

Status: proved/agent

Statement: On the ordinary twisted period-three Beilinson host with the stated diagonal automorphism, mark L(−2q), L(−q), L, or just L(−2q), L, on the coordinate triangle, and any finite number of distinct smooth rational skyscrapers. Both regular injective dimensions of the resulting endomorphism algebra are infinite for every distribution. The first grading passes exactly at twelve and thirteen points, respectively. Points off the component of q force a summand with unequal generic ranks on both sides. Point resolutions on the component of q admit the stated return and backward-orbit tests.

Evidence: [The full graded test and right resolutions](notes/2026-12-02-093849-proper-resolutions-on-the-coordinate-triangle.md) · [Opposite resolutions](notes/2026-12-02-093849-opposite-point-resolutions-on-the-coordinate-triangle.md).

Dependencies: 106, 116.

### 120. Point orbits on a cuspidal cubic in the twisted periodic algebra

Status: proved/agent

Statement: For the split cuspidal plane cubic in characteristic zero with a nontorsion multiplier on its smooth additive coordinate, mark three consecutive bundles L(−2q), L(−q), L and at least six distinct split smooth points. Both regular injective dimensions are infinite. At multiplier two and q of coordinate one, every marked right point injective is infinite and any finite set containing a nonzero marked coordinate produces an infinite opposite point injective.

Evidence: [Elementary modifications at the exceptional point and the two orbit obstructions](notes/2026-12-02-094041-reflected-point-orbits-on-a-cuspidal-cubic.md).

Dependencies: 116, 119.

### 121. Two infinite regular dimensions on invariant smooth plane cubics

Status: proved/agent

Statement: On any smooth plane cubic in characteristic zero invariant under the deck's projective transformation, take three consecutive invertible sheaves L(−2q), L(−q), L and any finite set of distinct split smooth point marks on the ordinary twisted period-three Beilinson host. Both regular injective dimensions are infinite, including the full graded-lattice case of twelve points. The proof at the numerical match gives a point summand at arbitrarily high relative degrees in both orientations, including when all the relevant orbits are periodic.

Evidence: [Propagation at smooth points and at two-torsion coincidences](notes/2026-12-02-094515-point-summands-survive-on-smooth-plane-cubics.md).

Dependencies: 116, 119, 120.

### 122. Higher-rank bundle evaluations and point-free markings on an elliptic cubic

Status: proved/agent

Statement: For the stated four- and five-bundle collections on a smooth elliptic cubic in characteristic zero, with bundle ranks (1,3,3,1) and (1,2,4,2,1) and the specified degrees, every marked point has infinite primitive injective projective dimension in both orientations. The two full graded tests pass at 23 and 22 points, respectively. For line bundles of extreme degrees zero and two, with m pairwise distinct intermediate degree-one lines and b distinct points, the full test passes exactly at m+b=13. For any projective return automorphism preserving the cubic, every marked point has two infinite primitives when b>0, even at an intercepted orbit point. At m=13,b=0 all fifteen bundle primitives have infinite projective dimension on both sides.

Evidence: [Higher-rank bundle evaluations in both orientations](notes/2026-12-02-095703-higher-rank-evaluations-on-an-elliptic-cubic.md) · [A third-kernel summand with no point marks](notes/2026-12-02-100624-thirteen-intermediate-line-bundles-without-point-marks.md) · [Any number of intermediate lines with point marks](notes/2026-12-02-101014-point-resolutions-with-arbitrarily-many-intermediate-line-bundles.md).

Dependencies: 116, 119, 121.

### 123. A divisor-class obstruction for individual point injectives

Status: proved/agent

Statement: For the twisted period-three Beilinson algebra marked by phase-zero bundles and split points on a smooth invariant plane curve E, suppose the graded Cartan matrix is nonsingular, as holds for geometrically stable bundle marks. Two point injectives finite on the same side require 2p∼2q as divisors on E. On an elliptic cubic at most four point primitives per side can be finite, and on a plane curve of degree at least four at most one per side can be finite. The deck may be any projective automorphism preserving the curve.

Evidence: [Unfolding the finite resolution and retaining its divisor class](notes/2026-12-02-101309-divisor-classes-obstruct-finite-point-primitives.md).

Dependencies: 106, 116, 119.

### 124. Resolutions at the singular point of a rational nodal cubic

Status: proved/agent

Statement: On the identity period-three plane host, mark the split node of an integral rational plane cubic in characteristic zero. With invertible sheaves of degrees zero and two and distinct intermediate degree-one lines, the node injective is infinite on both sides. With the two adjacent normalization bundles ν_*O(a), ν_*O(a+1), the regular dimensions are four on both sides and the two bundle labels have primitive dimensions (3,3) on the right and (4,4) on the left. Among normalization bundles with the stated branch or smooth jets this is the unique marking with a finite side.

Evidence: [Invertible sheaves](notes/2026-12-02-102509-the-point-injectives-for-invertible-sheaves-at-a-node.md) · [Normalization bundles and the two branch evaluations](notes/2026-12-02-102509-normalization-bundles-resolve-the-node-on-a-cubic.md).

Dependencies: 106, 116, 119.

### 125. The arithmetic genus determines a Cartan pairing on punctual marks

Status: proved/agent, with 24 direct-summand splittings verified-computationally

Statement: For a split rational integral plane curve of degree D, mark two consecutive normalization bundles and phase-zero punctual sheaves on the identity period-three host. If either regular dimension is finite and the punctual Hom matrix G is invertible, the length vector l satisfies lᵗG⁻¹l=(D−1)(D−2)/2 and l+GᵗG⁻¹l equals the vector of incoming Hom dimensions from one normalization bundle. On an otherwise smooth quartic with a split ordinary triple point, exactly its three tangent double jets pass the integral comparison among all curvilinear point markings. The triple-point simple in every phase then has infinite proper resolution and coresolution dimensions. On the specified rational quartic every tangent jet injective is infinite on each side for every normalization twist.

Evidence: [The genus formula, the triple point and the shifted-simple tests](notes/2026-12-02-102509-the-arithmetic-genus-and-jets-on-a-normalized-rational-plane-curve.md) · [Two relative kernels for all tangent jets](notes/2026-12-02-103441-the-three-tangent-jet-injectives-on-a-rational-quartic.md).

Dependencies: 106, 116, 119.

### 126. A moving point with opposite primitive dimensions three and infinity

Status: proved/agent, with three graded free resolutions verified-computationally

Statement: In the rational 1,581-dimensional period-four threefold construction the sixteen old injectives have finite projective dimension on both sides. At the point and the fibre of its universal second extension, the right projective dimensions are respectively three and infinity and the opposite dimensions are both infinite. After adding three consecutive ambient bundles at any free point orbit, the point dimensions remain three and infinity, and all three right bundle injectives are infinite. Adjoining the recurring I_p(−1) gives two infinite sides again. With the untwisted point ideal alone, the right injectives at I_p, O(−1) and O(−2) are infinite and the opposite point injective is infinite for every free orbit.

Evidence: [Construction, primitive tests and the torus specialization](notes/2026-12-02-103209-a-moving-point-and-its-second-extensions-on-projective-three-space.md) · [Opposite bundle recurrence](notes/2026-12-02-104451-the-missing-bundle-returns-in-the-opposite-point-resolution.md) · [Three right ideal recurrences](notes/2026-12-02-104451-a-returning-point-ideal-in-the-right-bundle-resolutions.md) · [Adjoining the point ideal](notes/2026-12-02-104451-adjoining-the-ideal-of-the-moving-point.md) · [The ideal primitive](notes/2026-12-02-111804-the-point-ideal-primitive-and-the-missing-line.md) · [The missing line returns](notes/2026-12-02-111804-the-fourth-right-kernel-contains-the-missing-line.md) · [Opposite infinity with the ideal](notes/2026-12-02-105125-opposite-point-infinity-with-the-untwisted-point-ideal.md).

Dependencies: 106.

### 127. A fixed-point obstruction to resolutions at a moving point

Status: proved/agent

Statement: In the rational period-four construction at a point with infinite projective orbit on projective three-space, mark the point and the fibres of the evaluations of any finite collection of distinct nonzero subspaces of its second self-extension space. Both regular dimensions are infinite. When all subspaces are planes and at least one is marked, every new primitive injective is infinite on both sides. Finiteness of any separated punctual approximation tower transfers to a sufficiently long even period at a fixed point.

Evidence: [Transfer and the scalar tangent character](notes/2026-12-02-103349-testing-separated-point-resolutions-in-a-longer-even-period.md) · [Individual primitive tests for arbitrary planes](notes/2026-12-02-103525-each-partial-plane-injective-has-infinite-projective-dimension.md).

Dependencies: 106, 126.

### 128. Cuts at one or two omitted stalks and finite global dimension with both ideals

Status: proved/agent

Statement: For the stated point and universal second-extension fibre markings on the period-four Beilinson algebra of projective three-space, the return grading is a square-zero extension of a finite-global-dimension algebra. With exactly one of the four stalk projectives omitted, the derived square of the return bimodule factors as an exterior tensor product and the regular dimensions have symmetric finiteness. Under the square-zero endpoint and finite-global-dimension cut hypotheses, omitting two stalks also forces symmetric finiteness: the derived square factors through an admissible four- or six-arrow Kronecker quotient. Marking both I_p(−1) and I_p as well as O(−3), O(−2), O(−1), the point and its universal fibre gives finite global dimension for any rational point and any projective return. The same holds after also marking O.

Evidence: [Disk layers, the derived quotient and the return bimodule](notes/2026-12-02-111804-cutting-the-periodic-algebra-at-one-missing-stalk.md) · [The modified Koszul coresolution](notes/2026-12-02-111804-finite-global-dimension-after-adjoining-both-ideal-twists.md) · [The two-stalk localization](notes/2026-12-02-114009-two-omitted-stalks-give-an-admissible-kronecker-quotient.md).

Dependencies: 2, 3, 58, 106, 126.

### 129. A hypersurface equation and deformation of the projective return

Status: proved/agent

Statement: On the rational four-periodic threefold, mark the point, its universal second-extension fibre K, and unshifted Cartier hypersurface line bundles through that point. If one marked hypersurface contains the others scheme-theoretically near the point, the right K injective is infinite for every projective return. If the linear terms span at most two cotangent directions, the opposite point injective is infinite as well. More generally, for fixed marks of sheaf amplitude [−1,0], generic infinite projective dimension at a fixed injective idempotent specializes to every return.

Evidence: [The hypersurface class in the second fibre](notes/2026-12-02-113527-a-marked-hypersurface-equation-survives-in-the-second-fibre.md) · [Flatness and specialization](notes/2026-12-02-113527-varying-the-projective-return-preserves-infinite-primitive-dimension.md).

Dependencies: 106, 126.

### 130. Twenty-two finite right injectives and one infinite right injective on the quadric

Status: proved/agent, with the stated graded Cartan comparisons verified-computationally

Statement: On the rational four-periodic threefold mark the four ruling bundles O_D(a,b), a,b∈{−1,0}, on a smooth split quadric, a free-orbit point p on D, and its universal second-extension fibre K. Adjoining any one of the six shifts −3,−2,−1,1,2,3 of the point or K gives two infinite regular dimensions for every projective return with free orbit at p. For the point shifted by two, if σ⁻¹p is on D, exactly 22 of the 23 right injectives have finite projective dimension. The right point and shifted point dimensions are two and five, the right K dimension is infinite, and the opposite point dimension is infinite. Every subset of the twelve shifts containing both k[2] and K[2] gives two infinite dimensions. In the 23-label incidence case, adjoining any indecomposable finite-length sheaf supported at p in any integer shift, or replacing K by it, also gives two infinite dimensions.

Evidence: [All punctual sheaves and shifts, including replacements](notes/2026-12-05-105122-all-punctual-sheaf-additions-and-replacements-on-the-quadric.md) · [Finite ruling-bundle resolutions](notes/2026-12-02-113527-the-four-ruling-bundles-and-the-point-on-a-split-quadric.md) · [Restriction to the old generator and the incidence locus](notes/2026-12-02-114740-relative-perfection-and-the-twenty-two-finite-injectives-on-the-quadric.md) · [The six shifts of each mark](notes/2026-12-02-114902-every-single-point-or-fibre-shift-on-the-quadric.md) · [The 2,048 comparisons with both translates](../../results/gorenstein-symmetry-counterexample/single-quadric-shifts.md).

Dependencies: 106, 126, 129.

### 131. Four ideal twists can give finite global dimension or two infinite regular dimensions

Status: proved/agent, with rational character evaluations verified-computationally

Statement: On the rational four-periodic threefold let the return move the point p. Mark I_p(d),…,I_p(d+3), d≥0, the point, and its universal second-extension fibre. The ordinary endomorphism algebra has finite global dimension. At d=1, adjoining the single ambient structure sheaf makes both regular injective dimensions infinite. The three twists I_p(1), I_p(2), I_p(3) with that same structure sheaf, point and fibre also have two infinite regular dimensions.

Evidence: [The relative trace, its support, and the two scalar calculations](notes/2026-12-02-115833-four-consecutive-ideal-twists-with-and-without-the-structure-sheaf.md) · [The three-ideal transfer on both sides](notes/2026-12-02-121156-the-three-ideal-transfers-concentrate-on-the-moving-point-ideal.md).

Dependencies: 2, 106, 128.

### 132. The first relative kernel repairs the old injective and supplies a new infinite one

Status: proved/agent, with nine composition ranks and 50 graded matrix pairs verified-computationally

Statement: In the ruling-bundle construction, also mark the fibre X of k⁹→K[2]. If the free orbit meets the quadric at just p and σ⁻¹p, the right K primitive has projective dimension three, the right X primitive and the opposite point primitive have infinite projective dimension, and both graded Cartan comparisons are integral. In the same geometry the opposite point stays infinite after marking any finite collection of the longer universal point complexes containing one of length at least three as defined in the evidence note.

Evidence: [The right approximations at K and X](notes/2026-12-02-120418-marking-the-first-kernel-repairs-the-fibre-and-introduces-an-infinite-injective.md) · [The opposite point and longer complexes](notes/2026-12-02-120418-the-opposite-injective-after-marking-the-first-kernel-and-longer-point-complexes.md).

Dependencies: 106, 126, 129.

### 133. Two infinite regular dimensions on the embedded-point quadric

Status: proved/agent, with two graded comparisons verified-computationally

Statement: On the rational four-periodic threefold mark the four ruling bundles, the point, E=O/(I_D I_p)(−1), the fibre T of the basis map E³→k[2], and I_p(−1), I_p, O(1). For every free return the full graded Cartan comparisons are integral, the right point has projective dimension three, the right O(1) injective has infinite projective dimension, and the opposite point has infinite projective dimension. The stated cyclic return additionally has seven infinite opposite geometric primitives. Without the ambient ideal and line marks, a strong collection of smooth and embedded ruling lines on the blown-up quadric precludes either finite regular side in the point and T construction of the evidence note.

Evidence: [The right ambient recurrence](notes/2026-12-02-121006-a-five-step-return-after-adjoining-two-ideals-and-an-ambient-line.md) · [Two opposite point fibres](notes/2026-12-02-121006-the-opposite-point-resolution-with-the-embedded-quadric-and-two-ideals.md) · [Bulk line bundles and the point-column identity](notes/2026-12-02-121006-the-embedded-point-extension-and-line-bundles-on-the-blown-up-quadric.md) · [Opposite infinity at every free return](notes/2026-12-02-122834-the-five-step-return-forces-infinite-opposite-point-dimension.md) · [The cyclic return](notes/2026-12-02-122834-individual-infinite-primitives-at-an-involution-on-the-embedded-quadric.md).

Dependencies: 106, 129.

### 134. Every summand in the syzygies of an injective must grow on a finite regular side

Status: proved/agent

Statement: Over any field, if a finite-dimensional algebra A has finite right regular injective dimension, then for each b there is an h(A,b) such that every nonzero summand of ΩⁿM has vector-space dimension greater than b for n>h(A,b) and every finite right module M of finite injective dimension. Here the resolution is minimal. Thus bounded summands at arbitrarily high stages in an injective resolution by projectives force both regular dimensions to be infinite. For a generator endomorphism algebra, the failure of a right marked approximation to cover maps from τ⁻¹U computes the dual of the first Ext into the right projective at U.

Evidence: [Quotients of syzygies and Noetherianity](notes/2026-12-02-132121-every-syzygy-summand-of-an-injective-must-grow-on-a-finite-regular-side.md) · [The special case of a recurring summand](notes/2026-12-02-122834-an-injective-resolution-cannot-feed-a-returning-syzygy-on-just-one-side.md) · [The opposite projective detected by a right approximation](notes/2026-12-02-122834-the-five-step-return-forces-infinite-opposite-point-dimension.md).

Dependencies: none.

### 135. Point syzygies on the fork product and all single-support markings

Status: proved/agent; graded comparisons verified-computationally for all 64 subsets

Statement: In the rational four-phase fork times Kronecker construction, the uniform algebra has regular dimensions six and admits a complete projective resolution in which five syzygies send the point at t to the point at 2t for t∈ℚˣ. Marking the central fork injective tensored with the point at 1 makes both an ordinary right and an ordinary left primitive injective have infinite projective dimension. Among the 64 subsets of the six fork indecomposables tensored with that same unshifted point, exactly 16 yield two finite regular dimensions and the other 48 yield two infinite dimensions.

Evidence: [The five maps and the primitive entrances](notes/2026-12-02-132445-five-syzygies-double-the-parameter-of-a-point-on-the-fork-product.md) · [All point markings](../../results/gorenstein-symmetry-counterexample/moving-dynkin-point-markings.md).

Dependencies: 106.

### 136. Growing transjective syzygies with a fixed or a moving Ext target

Status: proved/agent

Statement: Over ℚ the twice-repetitive fork times a wild Kronecker algebra, with the four uniform marks and the central fork injective tensored with the simple source injective, has a primitive injective reaching exponentially growing indecomposable summands every six syzygies. Tensoring the coefficient with a second Kronecker factor and using its point at 1, doubled by the return, gives an eight-step sequence growing at pairwise disjoint supports. Both algebras have two infinite regular dimensions. More generally, a flat deformation of an earlier syzygy on a curve rules out a finite regular side if infinitely many late syzygies map nontrivially modulo projectives to its distinct fibres.

Evidence: [The six-step sequence](notes/2026-12-02-133143-a-primitive-injective-with-exponentially-growing-preinjective-summands.md) · [The eight-step sequence](notes/2026-12-02-133143-an-injective-reaches-growing-modules-at-pairwise-disjoint-supports.md) · [The deformation argument and the Euler pairing](notes/2026-12-02-133143-deforming-an-earlier-target-detects-both-infinite-sides.md) · [Uniform dimensions seven and ten](notes/2026-12-02-133143-uniform-marks-on-the-twofold-repetitive-fork.md).

Dependencies: 106, 134.

### 137. A rational cubic transfer with infinite forward orbit and finite adjoint closure

Status: proved/agent; finite Hom tables verified-computationally

Statement: A 22-dimensional rational algebra of global dimension two has an exact finite bimodule functor F and absolutely indecomposable modules Vₙ of total dimension 6·3ⁿ⁻¹ (n≥1), with F(Vₙ)≅Vₙ₊₁. Distinct levels are mutually Ext-orthogonal in every degree, also after deforming either one within the open neighbourhood in the evidence. The full derived right adjoint has a finite additive closure starting at V₁. The direct square-zero extension by the 66-dimensional bimodule has every primitive injective of infinite projective dimension in both orientations. Among the 4,096 generator enlargements by the twelve specified bulk and orbit modules, 1,152 have finite global dimension and 2,944 have both regular dimensions infinite. For the triangular 32-dimensional framing coefficient, one rational module separates every pair of orbit indices in the first-extension test of the evidence. Between distinct indices the ordinary degree-two class has a proper two-extension representative, also after adjoining the unframed radical of the initial projective.

Evidence: [The coefficient algebra and its orbits](notes/2026-12-02-133539-a-22-dimensional-coefficient-with-growing-rigid-eigenvalue-orbits.md) · [The right adjoint and the four boundary objects](notes/2026-12-02-133539-the-derived-right-adjoint-of-the-cubic-induction-functor.md) · [The square-zero extension](notes/2026-12-02-133539-cubic-induction-as-an-ordinary-bimodule-and-the-88-dimensional-extension.md) · [The twelve possible additional marks](notes/2026-12-02-134349-all-4096-bulk-and-orbit-markings-of-the-cubic-extension.md) · [A single detector for all framed orbit indices](notes/2026-12-02-144754-one-finite-framing-module-separates-all-the-cubic-orbits.md) · [The surviving proper two-extension](notes/2026-12-02-150432-a-proper-two-extension-between-distinct-framed-cubic-orbits.md).

Dependencies: none.

### 138. A primitive cyclotomic return, bulk Ext, and a constructibility obstruction

Status: proved/agent

Statement: On the source-extended periodic three-vertex diagram over the rational cubic coefficient, a primitive right injective reaches the cyclotomic modules under successive two-step transfers. The three original marked projectives from the first vertex have infinite injective dimension. Any asymmetry after this external source addition would descend to the old algebra in the same orientation. More generally, if id(A_A)≤d over an algebraically closed field, two modules have eventually stably isomorphic syzygies precisely when their dth syzygies are stably isomorphic, a constructible condition in algebraic families. This excludes the finite right regular side for the finite-projective-dimension markings retaining the full parameter family specified in the evidence.

Evidence: [The two-step transfer](notes/2026-12-02-135100-a-two-step-return-for-cubic-induction-in-an-ordinary-module-category.md) · [The primitive entrance](notes/2026-12-02-135100-a-source-whose-primitive-injective-enters-the-cyclotomic-resolution.md) · [Ext into the three bulk projectives](notes/2026-12-02-135100-the-bulk-projectives-detect-triple-growth-in-the-cyclotomic-resolution.md) · [Eventual stable isomorphism and cubic monodromy](notes/2026-12-02-135100-eventual-stable-isomorphism-in-algebraic-families-of-syzygies.md) · [Descent across the source](notes/2026-12-02-135429-both-regular-finiteness-conditions-for-an-external-source.md).

Dependencies: 106, 137.

### 139. Three independent dimension differences are necessary for a finite side in the cubic species

Status: proved/agent

Statement: Let Θ be the two-vertex square-zero species over the three-vertex rational cubic coefficient with arrows F and identity. Mark its projectives, arbitrary finite families of the two induced module types, and indecomposable coefficient diagrams (U,M; a=0,b=f:M→U). Either finite regular dimension of their ordinary endomorphism algebra forces the vectors dim U−dim M of the last family to span ℚ³. The two homogenizer-arrow diagrams and the two specified nonprojective relation diagrams, in any combination with induced marks, thus give two infinite sides. For two consecutive nonzero projective-arrow diagrams, either terminal simple and any subset of the two labels built from the specified three-generator relation module, in addition to the six projectives, the algebra has finite global dimension precisely when both arrows are scalar multiples of the homogenizer, and has two infinite sides otherwise. Every subset of the eighteen connected monomial flags on the projectives, with only the six projectives fixed, gives two infinite sides.

Evidence: [The two specialized Cartan rows](notes/2026-12-02-135652-three-dimension-vectors-are-necessary-in-the-cubic-square-zero-species.md) · [The nonprojective diagrams](notes/2026-12-02-135429-two-nonprojective-coefficients-detect-one-or-both-cubic-relation-spaces.md) · [The full two-arrow family including the relation labels](notes/2026-12-02-141628-adding-both-relation-labels-to-the-two-arrow-cubic-family.md) · [Connected monomial submodules](notes/2026-12-02-141628-connected-monomial-submodules-of-the-cubic-projectives.md).

Dependencies: 93, 137.

### 140. Square-zero symmetry for bimodules projective on one side

Status: proved/agent

Statement: Let B be a split basic finite-dimensional algebra and X a finite bimodule with C_X=MC_B for a nonnegative integral matrix M, using left-projective columns. If either regular injective dimension of B⋉X is finite, all powers of M are entrywise bounded. Over any field, if X is projective on either side over an arbitrary finite-dimensional B and B⋉X has asymmetric regular injective dimensions, then B has the same finite side and the same infinite side. If B is Iwanaga–Gorenstein and X is a progenerator on one side, either regular dimension of B⋉X is finite exactly when X is invertible, in which case both equal the regular dimension of B.

Evidence: [Power-boundedness](notes/2026-12-02-142311-power-boundedness-and-symmetry-for-one-sided-projective-square-zero-ideals.md) · [Descent in both orientations and the progenerator criterion](notes/2026-12-04-144513-one-sided-projective-square-zero-coefficients-over-an-arbitrary-base.md) · [Split extensions of self-injective algebras](notes/2026-12-08-125137-a-cycle-test-for-flat-graded-tensor-correspondences.md)

Dependencies: 12, 70, 93.

### 141. A reflection orbit of exponential, deformation-separated modules on a finite Gorenstein algebra

Status: proved/agent

Statement: For each m≥3 and interval length d≥3, a rational finite directed algebra B admits an ordinary bimodule T inducing a derived autoequivalence and modules Vₙ of layer dimensions (aₙ,bₙ), starting at (1,0) and iterating (a,b)↦(ma−b,a). Distinct levels are Ext-orthogonal, and each fixed-size affine deformation misses the central support of every sufficiently late level. For A=B⋉T both regular dimensions are finite and Torⱼᴬ(B,V₀)≅Vⱼ for every j≥0. The ordinary reflection has no preimage of V₀, while its derived inverse takes V₀ to a shifted simple.

Evidence: [The graded coefficient, reflection and orbit](notes/2026-12-02-142311-reflection-on-a-finite-window-of-the-deformed-kronecker-algebra.md) · [The derived inverse and the ordinary resolution](notes/2026-12-02-142311-the-derived-predecessor-and-both-regular-sides-of-the-reflection-algebra.md).

Dependencies: none.

### 142. A unilateral reflection on an affine chart of an ordinary finite coefficient

Status: proved/agent

Statement: On the two-arrow rational reflection interval with the specified two splitting relations, the chart with u and λ₁+λ₂ invertible is the finite-support direct sum of copies of finite k[h,h⁻¹]-modules indexed by n≥0. The ordinary finite reflection bimodule acts there by shifting n to n+1. Its full square-zero extension has two infinite regular dimensions at every interval length d≥1, with the chart assertion for d≥2. The balanced two-arrow modification has a terminal projective with nonzero Ext in every degree ≥2 from one module on the final two layers, and both regular dimensions are infinite. For the collapsed-parameter and single-ideal modifications of the original reflection over d≥3, both are infinite as well.

Evidence: [The affine classification and the two-layer calculation](notes/2026-12-02-143701-a-unilateral-affine-reflection-and-the-two-layer-obstruction.md) · [The missed extension at the balanced boundary](notes/2026-12-02-144227-an-extension-in-every-degree-at-the-balanced-reflection-boundary.md) · [Collapsing a parameter and altering a single weight](notes/2026-12-02-143701-two-changes-at-the-first-weight-of-the-kronecker-reflection.md).

Dependencies: 59, 93, 141.

### 143. Regular asymmetry descends in the same orientation to a strongly connected block

Status: proved/agent

Statement: For an arbitrary finite-dimensional triangular matrix algebra over a field, if exactly one regular injective dimension is finite, at least one of its diagonal algebras has the same finite side and infinite opposite side. Consequently a basic counterexample already has a counterexample corner on a strongly connected component of its ordinary quiver. The connecting bimodule has no projectivity hypothesis.

Evidence: [The one-sided descent, the bimodule Tor test and the reduction](notes/2026-12-02-144754-regular-asymmetry-descends-to-a-strongly-connected-component.md).

Dependencies: none.

### 144. A square-zero return across one hereditary layer satisfies symmetry

Status: proved/agent

Statement: For a split unimodular base with left Cartan matrix D, the square-zero graded Cartan test for a bimodule of numerical tensor action T is equivalent to (D⁻¹−TᵗD⁻¹T)Tᵏ=0 for some k. In particular consider two phases with a common directed finite-global-dimension coefficient on d+1 identical hereditary layers and lower block Toeplitz Cartan matrix. Suppose one link and its derived right adjoint are conservative, and the link preserves the constant horizontal plane invertibly in class. If the return fixes this plane pointwise and its first d derived evaluations agree with evaluation on the next input layer, then the two-phase square-zero algebra satisfies Gorenstein symmetry.

Evidence: [The graded criterion, the unique numerical last row, and conservativity](notes/2026-12-02-150432-when-a-return-across-one-hereditary-layer-forces-symmetry.md).

Dependencies: 2, 93.

### 145. A strongly connected 1-Gorenstein algebra with sparse growing Tor

Status: proved/agent

Statement: For the pure four-layer rational m-arrow reflection, m≥2, taking the dual reflection bimodule as square-zero ideal yields a strongly connected algebra A with both regular dimensions one. For the initial affine module V₀ the positive Tor groups with the coefficient quotient are nonzero precisely in degrees 5n−1, n≥1, and equal the successive modules on the negative-root sequence. All new quiver arrows have the same ordered primitive endpoints. Replacing the ideal by any proper subbimodule containing its bimodule radical gives two infinite regular dimensions.

Evidence: [The endpoint generators, derived reflection, Tor and arbitrary top deletions](notes/2026-12-02-150432-the-dual-reflection-gives-a-one-gorenstein-algebra-with-sparse-tor.md).

Dependencies: 2, 93, 141.

### 146. A rational exact transfer with a trace bound excluding every affine predecessor

Status: proved/agent

Statement: A 2,548-dimensional split directed rational algebra with 16 primitive vertices admits an exact ordinary bimodule functor F and absolutely indecomposable Xₙ of dimension 8(2·3ⁿ⁻¹+1), n≥1, with FXₙ≅Xₙ₊₁. For every finite-dimensional object Y in its specified framed affine category and every m≥1, FᵐY and X₁ are mutually Ext-orthogonal in every degree over the ordinary algebra. On nonzero central character c, every nonzero affine object satisfies c=dim V/dim W≥1 and the transfer multiplies c by three.

Evidence: [The trace relation, exact transfer, and projective-line tilting realization](notes/2026-12-02-152123-a-finite-coefficient-with-a-trace-bound-and-no-affine-predecessor.md) · [The dimension from the word-bundle splittings](../../results/gorenstein-symmetry-counterexample/trace-distinct-sections.md).

Dependencies: none.

### 147. All scalar-vertex stalk choices in an exact two-phase transfer satisfy symmetry

Status: proved/agent

Statement: Let B be split directed and F an exact endofunctor acting naturally on vertex i as r_i≥1 copies of its input there. On the two-phase square-zero algebra with links F and the identity, take both projectives at every coefficient index and independently select either, neither or both phase stalks of its coefficient projective. The endomorphism algebra of their sum satisfies Gorenstein symmetry. This remains true with a one-point source extension when its projective is added and the old chosen modules are inflated. For the trace-bound initial module, any proper subset of both-phase projective stalk pairs leaves the specific source projective at infinite injective dimension; all pairs give the source injective finite projective dimension.

Evidence: [Triangular decomposition by coefficient vertex and the scalar blocks](notes/2026-12-02-152542-projective-stalk-markings-descend-to-scalar-two-vertex-algebras.md) · [The source primitive and tests for paired marks](notes/2026-12-02-152542-the-new-source-and-its-terminal-frame-tests.md) · [All eight nonzero generic coordinates](notes/2026-12-02-153628-the-generic-word-ranks-and-the-source-primitive.md).

Dependencies: 93, 143, 146.

### 148. Affine transport tests and the infinite source projective

Status: proved/agent using a finite word-rank certificate over ℚ(c)

Statement: In the rational trace-bound coefficient, the twelve adjacent transport flags detect exactly the affine modules by properness of both canonical phase cuts. For any horizontal paths chosen in either color at both twists, together with vertical s₀ flags at any subset of the eight layer-color positions, the source projective has infinite injective dimension and the source injective has infinite projective dimension. The same primitive has both infinities when the six adjacent transports have distinct finite zeroes avoiding the orbit and both terminal vertical s₀ flags are used. Separately, any graded enlargement of the phase projectives capable of finite regular dimension must span all four generic V-rank differences at degree specialization 1/3. Freely adjoining any number of independent width-two and width-three operators preserves infinitude of the source projective for all doubled horizontal and vertical transport choices. Eight mixed flags remove every single-layer proper two-cut witness and give the primitive row a nonzero nilpotent component, but it still has a persistent component.

Evidence: [Detection by both cuts and the generic-rank condition](notes/2026-12-02-153628-point-supported-marks-and-the-modules-detected-by-all-transports.md) · [The invariant rows for all horizontal path and vertical flag selections](notes/2026-12-02-154432-all-horizontal-path-flags-and-vertical-transports-leave-the-source-projective-infinite.md) · [Six different zeroes and the two terminal vertical flags](notes/2026-12-02-160319-six-distinct-sections-and-the-dimension-of-the-trace-coefficient.md) · [Arbitrary higher-width free operators](notes/2026-12-02-163741-free-width-two-and-three-operators-do-not-terminate-the-source-row.md) · [The mixed derivative flag](notes/2026-12-02-163741-a-mixed-derivative-flag-kills-part-of-the-source-row.md).

Dependencies: 93, 146.

### 149. A two-layer ordinary return fixes the entire affine chart and passes both square-zero Cartan tests

Status: proved/agent

Statement: On the specified depth-two rational two-Kronecker coefficient there is an ordinary return bimodule U whose first output evaluates the last input layer and whose derived tensor fixes every u-invertible module. The two-phase square-zero algebra coupling this return to reflection on the growing binary-form modules passes both square-zero graded Cartan tests, has a singular transfer on K₀ and has two infinite regular dimensions. Keeping the displayed right rows and their affine action also excludes asymmetry for arbitrary compatible left actions. In the specified two-cut right-row extension model, either extension order at the distinguished right row makes the full derived return conservative, even allowing the other three rows to depend on the section arrows separately. A second integral table admits six individual ordinary right modules all killing the same nonzero module. A nonzero product of two affine self-extensions factors through that module, excluding any two-sided realization naturally preserving those extensions.

Evidence: [The ordinary bimodule, its two pushouts, the numerical test and its right rows](notes/2026-12-02-154810-an-ordinary-two-layer-return-with-both-reciprocal-comparisons.md) · [The cyclic Serre test for the specialized moment coefficient](notes/2026-12-02-154810-the-serre-translates-of-the-root-plane-detect-all-euler-isometries.md) · [The hereditary incidence argument for all dimension multiples](notes/2026-12-02-160319-the-two-cut-right-row-detects-every-ordinary-module.md) · [Conservativity on all bounded complexes](notes/2026-12-02-163118-the-two-cut-row-excludes-bounded-complex-kernels.md) · [Six right modules and an affine Yoneda product](notes/2026-12-02-164748-six-ordinary-right-rows-and-an-obstructing-affine-extension-product.md).

Dependencies: 59, 144.

### 150. An isometric ordinary transfer killing the full Liu–Shen phantom

Status: proved/agent using the rational seed resolutions and finite characteristic-zero determinantal calculation

Statement: An ordinary two-phase square-zero transfer between the 25-dimensional Liu–Shen algebra and a second three-vertex algebra is Euler-isometric at each link and kills the nonzero five-term phantom generator. After taking an external Kronecker reflection it carries a growing orbit shifted by two at every full turn. Both regular dimensions are infinite. With its specified forward link, no Euler-isometric ordinary return has a nonzero persistent unshifted module orbit over a characteristic-zero field.

Evidence: [Both links, the ordinary obstruction and its rank gap](notes/2026-12-02-154810-an-isometric-two-phase-transfer-killing-a-nonzero-complex.md) · [Ten row-plane charts](../../results/gorenstein-symmetry-counterexample/phantom-return-planes.md).

Dependencies: 2, 28.

### 151. An additive reflection with no bounded derived predecessor

Status: proved/agent

Statement: An ordinary bimodule over a directed rational algebra carries absolutely indecomposable modules of successive horizontal dimensions (n,n−1) to their successors in degree zero. No bounded complex maps to any shift of the first module. In the one-arrow coefficient of depth at least three the first module is mutually Ext-orthogonal in all degrees to the positive translates of every affine module. In a depth-two two-arrow coefficient the horizontal functor is Kronecker reflection and χ(Xₙ,Xₚ)=p. Over a 560-dimensional, 12-vertex coefficient one can obtain the growing orbit, all-degree affine Ext separation, an Euler isometry on the full Grothendieck group and exclusion of X₁[k] as a direct summand of every positive derived image simultaneously. Its affine category is semisimple with precisely the Xₙ as simples. Every Xₙ has zero first self-Ext. Its second and third self-Ext each have dimension at least 3(n−1), forcing infinite left regular injective dimension for every square-zero transfer advancing these roots, even after a fixed number of links. The direct 1,456-dimensional square-zero algebra has both regular injective dimensions infinite. A second ordinary bimodule has a singular transfer of rank eight, dimension 2,272 and right projective dimension three. The resulting 2,832-dimensional algebra and its 1,728-dimensional initial corner have both regular injective dimensions infinite. All rowwise extensions of the same eight reflection rows by the specified corrections, in either order, still detect every nonzero bounded complex.

Evidence: [The one-arrow coefficient, trace and projective resolutions](notes/2026-12-02-163118-additive-framed-weyl-reflection.md) · [Kronecker reflection at each layer and the depth-two Euler form](notes/2026-12-02-163118-additive-weyl-kronecker-boundary.md) · [The intrinsic frame spectrum and its Ext groups](notes/2026-12-02-163741-the-intrinsic-frame-weight-and-its-opposite-extensions.md) · [The Euler-isometric projective-line realization](notes/2026-12-02-163741-an-euler-isometric-additive-reflection-with-no-summand-predecessor.md) · [The affine category and the moving boundary object](notes/2026-12-02-164748-the-semisimple-affine-category-and-a-family-on-two-layers.md) · [Unbounded second and third self-Ext](notes/2026-12-02-165058-unbounded-second-and-third-self-extensions-on-the-additive-orbit.md) · [Generic nonconservativity and horizontal reconstruction](notes/2026-12-02-172033-a-finite-counit-requires-boundary-data-on-generic-and-positive-fibres.md) · [New relative tables and the Euler orthogonal](notes/2026-12-02-172033-two-relative-return-tables-and-the-root-orthogonal-euler-form.md) · [Two tables excluded by their actual rows](notes/2026-12-02-172033-two-integral-comparison-tables-fail-the-ordinary-row-test.md) · [Fibre and projective-dimension tests on six tables](notes/2026-12-02-174757-generic-fibre-inequalities-for-balanced-right-rows.md) · [The ordinary 1,600- and 2,272-dimensional bimodules](notes/2026-12-02-180103-an-ordinary-split-realization-of-the-eight-vertex-return.md) · [Both orientations of ordinary row extensions](notes/2026-12-02-180631-all-rowwise-extensions-of-the-eight-vertex-return-are-conservative.md) · [The 1,728-dimensional corner](notes/2026-12-02-174645-the-eight-vertex-corner-and-its-width-one-ideal.md) · [Finite lifetimes at regular horizontal parameters](notes/2026-12-02-190355-mortal-ordinary-regular-transitions-are-first-jets.md) · [Two regular blocks in the corner](notes/2026-12-02-181457-two-regular-block-transition-cones-in-the-eight-vertex-corner.md) · [Uniform lifetimes within each horizontal layer](notes/2026-12-02-174757-uniform-finite-lifetimes-on-horizontal-kronecker-layers.md) · [Two-term exceptional deletions after adding a regular strip](notes/2026-12-02-174757-the-two-norm-one-classes-after-adding-a-regular-row.md).

Dependencies: 2, 144.

### 152. An ordinary root-preserving return annihilating a boundary module

Status: proved/agent

Statement: On a split directed six-vertex rational coefficient, an ordinary return fixes the growing positive modules of a Kronecker reflection and its derived tensor kills a nonzero regular module supported on two layers. The alternating transfer passes the full reciprocal integral Cartan condition. The return can be chosen indecomposable, with right module structure depending on both independent input ideals. For the reflection discarding the independent degree-two arrow, both regular injective dimensions are infinite. The right adjoint at a fixed regular module has a shifted summand that survives every iterate under the hypothesis of finite right dimension. On a separate framed Weyl coefficient a pair of ordinary right rows gives the successive vertex dimensions and annihilates every two-layer regular first jet.

Evidence: [The saturated coefficient, the actual bimodule and the nonsplit extension](notes/2026-12-02-172033-an-ordinary-two-sided-return-preserving-the-roots-and-killing-a-module.md) · [Two-sided first jets on longer windows](notes/2026-12-02-183648-an-ordinary-two-sided-first-jet-transfer-between-full-windows.md) · [Jet-annihilating successor rows](notes/2026-12-02-190355-ordinary-horizontal-successor-rows-killing-regular-jets-on-the-corner.md) · [The first-jet rank obstruction](notes/2026-12-02-190355-a-first-jet-obstruction-to-lifting-the-horizontal-successor.md) · [The two jet-annihilating rows](notes/2026-12-02-172033-two-ordinary-rows-killing-first-jets-of-every-regular-parameter.md) · [An indecomposable return](notes/2026-12-02-174757-an-indecomposable-return-sensitive-to-both-extra-ideals.md) · [The missing arrow in the right adjoint](notes/2026-12-02-173806-a-forgotten-extreme-arrow-forces-infinite-right-regular-dimension.md) · [Replacing the independent arrow by regular strips](notes/2026-12-02-180103-regular-boundaries-in-place-of-the-central-arrow.md).

Dependencies: 93, 149, 151.

### 153. One ordinary transfer has arbitrary finite lifetimes and an invertible counit on a growing sequence

Status: proved/agent

Statement: For each d≥2 there is a connected directed rational algebra and an ordinary bimodule whose derived tensor first kills the module Mₘ at step m+1, for every m≥0. The same functor takes an ordinary module Zₘ to one copy of Zₘ₊₁ in degree zero. Its right adjoint returns Zₘ₊₁ to Zₘ with invertible counit. The dimensions at the spatial levels s are binomial(m+s+d−1,d−1). A split summand of the right adjoint on Mₘ defeats every uniform counit exponent. The square-zero algebra has both regular injective dimensions infinite.

Evidence: [The two contraction strings](notes/2026-12-02-190355-a-directed-pbw-interval-with-both-adjoint-strings.md) · [The single-copy growing sequence and its actual right adjoint](notes/2026-12-02-190355-a-rectangular-return-with-a-single-growing-constituent.md).

Dependencies: 2, 93.

### 154. A singular charge obstructs right finiteness after a global Euler-isometric correction

Status: proved/agent; the four-level rank and degree matrices are also verified-computationally over ℚ

Statement: Every nonnegative pure spatial and vertical translation on the balanced characteristic-zero Weyl rectangle is a derived Morita equivalence at every charge, including infinity. An ordinary modified transfer over a directed rational algebra acts by an integral Euler isometry and has infinite right regular injective dimension because its singular fibre sets the vertical operator to zero while all later fibre functors are conservative. This right obstruction persists under graph-relative changes at infinity. The displayed split realization also has infinite left dimension. More generally, for a generically invertible graph family, a nonzero perfect complex killed in a fibre has either a nonzero second self-extension or a nonzero self-map of degree −1.

Evidence: [Equivalence of the pure translations](notes/2026-12-02-194630-pure-translations-are-equivalences-at-all-charges.md) · [Koszul continuation and the singular charge](notes/2026-12-02-185158-koszul-continuation-and-the-charge-wall-of-the-weyl-rectangle.md) · [The globally Euler-isometric realization](notes/2026-12-02-185525-a-globally-isometric-charge-transfer-with-a-singular-fibre.md) · [The generic fibre Euler comparison](notes/2026-12-02-190355-charge-shift-and-the-ordinary-rectangular-wall.md) · [Constraints on deformation at a singular fibre](notes/2026-12-02-190609-a-singular-kernel-at-a-generically-invertible-translation-must-fail-to-deform.md).

Dependencies: 2, 59, 93.

### 155. Two zero-class cones distinguished by an ordinary Euler-isometric transfer

Status: proved/agent; fifteen rational Ext triples and the class action are verified-computationally

Statement: At one fibre of a flat pencil of 25-dimensional rational algebras there are two indecomposable zero-class complexes with cohomology in degrees −1 and 0. One lifts across the pencil and the other fails to lift to first order. An indecomposable ordinary bimodule acts by the inverse Serre matrix, detects the first complex and kills the second while both its cohomology modules survive every iterate. Its 1,556-dimensional square-zero algebra has two infinite regular dimensions. No ordinary exceptional module with terminal dimension one is right perpendicular to its lower cohomology module. A different compactification has a nonzero phantom on every fibre and a perfect translation on its exceptional complement whose counit becomes invertible after one further step; its kernels stabilize at that step.

Evidence: [The two cones and their ordinary detector](notes/2026-12-02-194403-an-ordinary-transfer-detects-which-cone-lifts-across-a-singular-fibre.md) · [An indecomposable bimodule](notes/2026-12-02-200530-an-indecomposable-realization-of-the-singular-pencil-transfer.md) · [The actual forward and adjoint summands](notes/2026-12-02-200530-a-split-summand-in-the-adjoint-of-the-indecomposable-pencil-transfer.md) · [Rational calculation](../../results/gorenstein-symmetry-counterexample/singular-phantom-pencil.md) · [The obstruction at terminal dimension one](notes/2026-12-02-195811-the-fifth-arrow-excludes-all-exceptional-sink-one-rows.md) · [The family with a persistent phantom](notes/2026-12-02-194630-a-nonconstant-family-with-a-persistent-phantom-and-an-actual-projection.md).

Dependencies: 2, 59.

### 156. Negative Hochschild cohomology and higher brackets at an isolated localization

Status: proved/agent

Statement: For a perfect graph functor in a smooth proper family of split directed algebras over an equal-characteristic-zero curve, assume generic equivalence, derived base change for both adjoints and a localization with nonzero kernel at a closed fibre. Over its completed trait the parameter annihilates the identity of the kernel category only to order ν≥2. The fibre kernel has nonzero degree −1 Hochschild cohomology and nonformal Hochschild cochain Lie algebra. In every minimal model some bracket of arity 3 through ν+1 contributes to the unit modulo nilpotents.

Evidence: [The relative centre and higher deformation brackets](notes/2026-12-02-194630-the-hochschild-deformation-of-an-isolated-admissible-wall.md).

Dependencies: none.

### 157. A single three-layer brick separates the two connecting classes

Status: proved/agent; module, Ext and Yoneda dimensions verified-computationally over ℚ

Statement: On the singular pencil fibre there is an ordinary brick N of dimension (4,5,4) for which RHom(W₁,N)=0 and RHom(W₀,N) has dimension one in degrees 1 and 2 alone. The two corresponding thin modules themselves have identical Ext into N. For the original L,Y,Z row multiplicities all ordinary right filtrations and all left actions give infinite right regular dimension. Keeping the original last edge, a different brick of dimension (9,4,1) contains a nonsplit extension with a source that admits no filtration by ordinary hyperplane modules. The two constructions together give a complete replacement right-row table with the same integral isometry and the same selective killing.

Evidence: [The two cancelling Yoneda products](notes/2026-12-02-201941-a-selective-three-layer-brick-by-cancellation-of-two-yoneda-products.md) · [All original row filtrations](notes/2026-12-02-201318-the-adjoint-on-all-right-row-extensions-of-the-three-detectors.md) · [The fixed-edge extension](notes/2026-12-02-201602-a-nine-dimensional-source-that-joins-the-fixed-edge.md) · [The complete right modules](notes/2026-12-02-202029-a-complete-right-module-table-using-the-three-layer-brick.md) · [Exact certificates](../../results/gorenstein-symmetry-counterexample/singular-phantom-pencil.md).

Dependencies: 2, 155.

### 158. Twisted duals over a Cummings algebra satisfy Gorenstein symmetry

Status: proved/agent

Statement: Let H be the Cummings enlargement of a nonzero split basic finite-dimensional algebra over any field, with a dual-number vertex attached at every old simple. For every unital endomorphism σ, the square-zero extension H⋉D(H_σ) is Frobenius if σ is an automorphism and has both regular injective dimensions infinite otherwise.

Evidence: [Supports of perfect complexes of finite injective dimension and the evaluation cone](notes/2026-12-04-130751-twisted-dual-algebras-over-cummings-enlargements.md)

Dependencies: 25.

### 159. The unit cone for an exact realization of a Cummings algebra

Status: proved/agent

Statement: For the Cummings algebra H of a nonzero split basic algebra C, let −⊗_H U be exact into finite right modules over a finite-dimensional algebra B of global dimension g, with H→End_B(U) an isomorphism. If cone(H→RHom_B(U,U)) is a bounded complex of injectives up to isomorphism on the left over H, then gl.dim C≤g. When g=2, an explicit three-layer realization makes Ext¹_B(U,U)=0 for every such H.

Evidence: [The periodic leaf, the three-layer realization and the old-module Ext comparison](notes/2026-12-04-130751-the-unit-cone-of-a-cummings-algebra-in-a-smooth-host.md)

Dependencies: none.

### 160. The two adjoints on the three-layer table and its replacements

Status: proved/agent with four rational minor tests verified-computationally

Statement: Every compatible left action on the rational three-layer table of claim 157 gives two infinite regular injective dimensions. Two replacements preserve its dimension vectors and allow an ordinary right adjoint on the (9,4,1) brick with no summand isomorphic to that brick. For their first two rows the right dimension is infinite for all actions when the F-filtered parts of lengths 7 and 20 are taken from the indicated category of nilpotent triples. Five transverse self-extensions and a brick of dimension 27 break this lifting obstruction. The 27-dimensional-brick table forces the left dimension infinite for every action and both dimensions infinite on the quadratic chart specified in the evidence.

Evidence: [The two primitive calculations, quotient modules and lifting argument](notes/2026-12-04-131154-the-adjoint-for-all-actions-on-the-three-layer-table-and-two-replacements.md) · [Transverse extensions and the quadratic action](notes/2026-12-04-133117-transverse-self-extensions-and-the-quadratic-actions-on-a-new-brick.md) · [Rational determinants](../../results/gorenstein-symmetry-counterexample/singular-phantom-pencil.md)

Dependencies: 2, 157.

### 161. An ordinary bimodule with a strict increase of the derived kernel and invertible Euler action

Status: proved/agent

Statement: For each m≥1 there is a rational finite-global-dimension base algebra and an ordinary bimodule with invertible Euler-isometric derived tensor action such that some perfect complex first vanishes at the (m+1)-st tensor. For m=1 the base has dimension 25 and the first image is W₁⊕W₁[1], where W₁ is a nonzero fibre of a two-extension. The split realization has both regular dimensions infinite.

Evidence: [The pullback, pushout and cyclic construction](notes/2026-12-04-133117-an-ordinary-transfer-with-a-strict-increase-of-the-derived-kernel.md)

Dependencies: 157.

### 162. Two actual regular cosyzygies with disjoint top cycles and a degree-two tensor return

Status: proved/agent

Statement: Over every field a 71-dimensional triangular algebra has two second right regular cosyzygy summands with stable endomorphism algebra the Kronecker algebra, nonzero first self-Ext and zero higher self-Ext. Their first Ext bimodule Q, acted on through the corresponding projective corner, satisfies Q⊗Q=Tor₁(Q,Q)=0 and Tor₂(Q,Q)≅Q over the triangular algebra. Every nonzero module filtered by these summands has a nonzero first self-extension. Both summands have infinite projective dimension.

Evidence: [The minimal coresolutions, Frobenius action and Cartan obstruction](notes/2026-12-04-135305-two-regular-cosyzygy-summands-with-a-kronecker-endomorphism-ring.md)

Dependencies: none.

### 163. Transfer through a two-arrow Kronecker category and a wild input diagram

Status: proved/agent with the specified rational minor and module tests verified-computationally

Statement: A perfect tensor transfer on an ordinary finite-global-dimension base which factors through the bounded derived category of the split two-arrow Kronecker algebra has eventually stable kernels, as does its adjoint. The corresponding square-zero extension has symmetric regular finiteness. In the rational three-vertex pencil, a three-arrow input realizes every triple (Id,U,V) of finite matrices as summands. The fixed returns in the evidence still have eventually stable kernels, including the ones with both tested vertical maps singular.

Evidence: [The projective line, ordinary coefficients and wild diagram](notes/2026-12-04-140035-one-and-two-arrow-factorizations-and-three-arrow-returns.md) · [Rational replay](../../results/gorenstein-symmetry-counterexample/singular-phantom-pencil.md)

Dependencies: 59, 161.

### 164. Predecessors and eventual kernels for twisted duals

Status: proved/agent

Statement: Write A=R⋉D(R_σ) for split basic R and a nonautomorphism σ. If id(_A A)<∞, the perfect complexes whose iterated transfer by D(R_σ) stays perfect and is eventually zero cannot be generated by finitely many objects all of finite injective dimension. If R is Iwanaga–Gorenstein with nonsingular rational Cartan matrix, the bounded derived category of im σ must contain a nonzero thick subcategory all of whose objects have zero ordinary Grothendieck class. This excludes every finite-dimensional hereditary base. A connected rational construction realizes an infinite-injective-dimension perfect predecessor of a nonzero terminal projective.

Evidence: [Restriction, Nakayama and the class on the image algebra](notes/2026-12-04-140035-the-eventual-kernel-of-a-restriction-and-nakayama-transfer.md) · [The three-step injective and a predecessor in the connected construction](notes/2026-12-04-140035-a-nonprojective-crossing-and-an-infinite-injective-dimension-predecessor.md)

Dependencies: 2.

### 165. A twisted dual whose regular comparison cones stay perfect at every iterate

Status: proved/agent

Statement: Over ℚ a connected 1,534-dimensional algebra A=R⋉D(R_σ) with σ noninvertible has all restricted primitive projectives perfect. Every iterate of every evaluation cone testing id(_A A) is perfect. A cone at a simple projective contains a translate of itself after five tensors and has nonzero class at every iterate. Both regular injective dimensions are infinite. The infinite dimensions and perfection of all iterates persist for any number of independent scalar intermediate vertices with arbitrary relations on their two-arrow products, and for the two-arrow Kronecker return at any two rational points and any admissible product rank.

Evidence: [Nakayama invariance on the core and the two inverse Cartan entries](notes/2026-12-04-140320-all-regular-comparison-iterates-are-perfect-in-a-1534-dimensional-algebra.md) · [All ranks and the Kronecker calculation](notes/2026-12-04-141607-quadratic-returns-through-scalar-vertices-keep-a-regular-cone-alive.md) · [A direct summand after five tensors](notes/2026-12-04-141607-gorenstein-asymmetry-descends-to-the-degree-zero-quotient.md#removing-a-direct-summand-over-a-possibly-singular-base)

Dependencies: 2, 164.

### 166. Asymmetry descends to the degree-zero quotient when it has finite right projective dimension

Status: proved/agent

Statement: Let A be a nonnegatively graded finite-dimensional algebra over any field and B=A₀ its quotient. If B has finite projective dimension as a right A-module, finite left regular injective dimension descends from A to B. If A also has infinite right regular injective dimension, then B does too. In particular a least-dimensional counterexample over its field with finite left dimension admits no nonzero split square-zero ideal of finite right projective dimension.

Evidence: [The internal-degree filtration of the bar complex and descent of the two dimensions](notes/2026-12-04-141607-gorenstein-asymmetry-descends-to-the-degree-zero-quotient.md)

Dependencies: none.

### 167. Nilpotent ideals projective over the extension algebra

Status: proved/agent

Statement: Let I be a nilpotent right-projective ideal in a finite-dimensional algebra A over any field, B=A/I and V=I/I². If I also has finite left projective dimension, A and B have the same regular finiteness on each side, without a section. If B is Iwanaga–Gorenstein, id(A_A)<∞ is equivalent to pd(_B V)<∞ and implies finiteness of both regular injective dimensions of A. Finiteness on the left suffices as well if I²=0, if B is symmetric, or, for split basic A, if rank_ℚ C_B≤2. If Iᵐ=0 for m≥2, a section of A/Iᵐ⁻¹→B suffices for symmetry over an Iwanaga–Gorenstein B. For symmetric B the quotient always has an algebra section. Whenever A→B has an algebra section, any asymmetry of A descends to B with the same orientation.

Evidence: [Inflated perfect complexes, the section over a symmetric quotient and a nonsplit example](notes/2026-12-04-143844-nonsplit-extensions-by-a-projective-right-ideal.md) · [The penultimate quotient and a deformation-independent Ext obstruction](notes/2026-12-04-152007-the-penultimate-quotient-and-a-cocycle-independent-regular-ext-test.md) · [Perfection on the opposite side and reflection in both directions](../gorenstein-symmetry-proof/notes/2026-12-04-181301-projective-radical-products-through-a-vertex.md)

Dependencies: none.

### 168. Cyclic bimodules giving isomorphisms on derived endomorphisms

Status: proved/agent

Statement: Let R_i be a finite cycle of finite-dimensional algebras over a field and P_i an ordinary (R_i,R_(i+1))-bimodule that is projective on the right and perfect on the left. If each canonical right action R_(i+1)^op→RHom_(R_i)(P_i,P_i) is a quasi-isomorphism, then each P_i induces a Morita equivalence. A finite cycle of fully faithful functors on perfect categories is also a cycle of equivalences if every functor takes the regular module to a two-term complex of projectives up to shift.

Evidence: [Morita equivalences, finite conductor strips and the two-term case](notes/2026-12-04-144513-finite-cycles-of-conductor-maps-and-derived-endomorphism-isomorphisms.md)

Dependencies: none.

### 169. Proper resolutions for an endomorphism algebra marked at every simple

Status: proved/agent

Statement: Let S be split basic symmetric without semisimple blocks, T=S/rad S, C=S/soc S and Z a finite projective-free S-module. Put E=End_S(S⊕T⊕Z), U=C⊕Ω⁻¹Z and V=DC⊕ΩZ, using projective-free syzygies. The left regular dimension of E is finite exactly when V has a finite Hom_C(U,−)-exact add(U)-resolution. The right dimension is finite exactly when U has a finite Hom_C(−,V)-exact add(V)-coresolution. For S=B⋉DB and Ω⁻¹Z a sum of modules induced from Gorenstein-projectives X_j, finite left dimension forces finite proper add(B⊕⊕X_j)-resolutions of every left projective radical of B.

Evidence: [The relative criteria, Ext obstruction and the two Auslander–Reiten examples](notes/2026-12-04-144513-relative-resolutions-after-marking-all-simples-of-a-symmetric-algebra.md) · [Integral Laurent span calculation on the 7,708-dimensional base](../../results/gorenstein-symmetry-counterexample/adjacent-orbit-mark-spans.md)

Dependencies: none.

### 170. Sections of projective-ideal extensions over Frobenius quotients

Status: proved/agent

Statement: Let A be split basic with a nilpotent right-projective ideal I and Frobenius quotient B. Put V=I/I². If the graph of the multiplicities of the projectives e_jB in e_iV is acyclic after collapsing Nakayama permutation orbits, then A→B admits an algebra section. The same conclusion holds if the right-projective support of V lies in a corner of B of finite global dimension. This includes every weakly symmetric quotient and every connected radical-square-zero oriented cycle. Without the two support hypotheses, a 44-dimensional cubic-ideal extension passes both integral Cartan tests and has a noncentral first-order deformation and both regular dimensions infinite.

Evidence: [The support criteria and the noncentral extension](notes/2026-12-04-151109-sections-over-frobenius-quotients-and-a-noncentral-cubic-ideal.md)

Dependencies: 167.

### 171. Cubic projective ideals over central Frobenius thickenings of cycles

Status: proved/agent

Statement: Let I³=0≠I be a right-projective ideal of a finite-dimensional algebra A. Suppose B=A/I is free over a central commutative local Frobenius k-algebra T with residue k, and the two T-actions on I/I² coincide. If the fibre of B is a connected split radical-square-zero cycle or a split cyclic Nakayama algebra of Loewy length three with its vertex count coprime to three, then the regular injective dimensions of A are both one or both infinite.

Evidence: [Fibre Ext, stable Hom over the cycle and the section-free criterion](notes/2026-12-04-152007-the-penultimate-quotient-and-a-cocycle-independent-regular-ext-test.md)

Dependencies: 167.

### 172. Completing two Kronecker injective tests by complementary projectives

Status: proved/agent

Statement: Let A be split basic over any field, e+f=1, B=eAe the three-arrow Kronecker algebra, and (eAf)(fAe)=0. Assume thick(fA)=thick(D(Ae)) and that the old restrictions of the new right injectives are sums of the two cokernels of the projective maps given by b and (a,c), with both types present. Both regular dimensions are infinite. More generally the full ordinary right perpendicular is zero in all cardinalities for any split finite-global-dimension B under the same product and thick-subcategory hypotheses if the old restrictions are sums of mutually Hom-orthogonal split bricks, each having a positive self-extension.

Evidence: [Evaluation cones, the relative bar calculation and the two graded Cartan comparisons](notes/2026-12-04-160018-the-two-kronecker-modules-after-completing-the-missing-injectives.md)

Dependencies: none.

### 173. Four injective tests with bounded defect and a Weyl-algebra perpendicular

Status: proved/agent

Statement: Over any field of characteristic zero there is a 30-dimensional finite-global-dimension algebra and a sum T of four of its seven primitive right injectives whose ordinary right perpendicular is equivalent to the modules over the first Weyl algebra. There are no nonzero finite objects in it, yet finite bricks of unbounded dimension have total Ext from T equal to two. Over ℂ every split completion on the indicated three-vertex corner with zero old cross product, both specified injective restrictions and thick(fA)=thick(D(Ae)) has zero full ordinary right perpendicular, even with arbitrary interaction between the two restriction types. Over ℂ, with the indicated old corner and every new injective restriction of dimension (u₀,u₁,u₂) satisfying u₀−2u₁+u₂=0, finite left regular dimension forces one primitive right injective to detect every nonzero old-supported Weyl module, for arbitrary off-diagonal products. Under one-sided matching D(Ae)∈thick(fA), zero off-diagonal products and finite left fAf-projective dimension of fAe, the full injectives detect all nonzero ordinary modules supported on e.

Evidence: [Polynomial modules, the induced complex over the Weyl algebra and the isotropic Euler class](notes/2026-12-04-160935-weyl-modules-with-bounded-defect-and-the-missing-injectives.md) · [One-sided matching and the two adjoints](notes/2026-12-04-162616-one-sided-matching-over-the-weyl-corner.md) · [Cartan classes for arbitrary returning products and a 72-dimensional algebra](notes/2026-12-04-164924-cartans-of-completions-of-the-weyl-corner.md) · [The primitive integral obstruction and a nonzero complementary fibre](notes/2026-12-04-171549-integral-weyl-ranks-and-a-terminal-vertex.md)

Dependencies: 172, gorenstein-symmetry-proof:33.

### 174. High syzygies with a radical-square-zero complementary corner

Status: proved/agent

Statement: Let A be basic over any field, B=eAe, f=1−e, J=rad(fAf), L=eAf and N=fAe. Suppose LN=J²=LJ=JN=0. If the right little finitistic dimension of B is d<∞ then that of A is at most d+2+t, where t is the maximum of zero and the finite projective dimensions of the complementary simple right A-modules. Finite syzygy type also passes from B to A. If B has global dimension d, all (d+2)nd syzygies belong to the additive closure of ΩᵖS for complementary simples S and 0≤p≤d+1. The left-handed versions hold as well.

Evidence: [Projective covers and the old component of a syzygy](notes/2026-12-04-171549-high-syzygies-over-a-radical-square-zero-complement.md)

Dependencies: none.

### 175. Injective syzygies in a two-vertex Weyl completion

Status: proved/agent

Statement: Over ℂ fix the four-vertex homogenized Weyl corner with a terminal vertex, the length-three two-cycle Nakayama complement, and the marked crossing bimodule specified in the evidence. For every returning bimodule and compatible product with zero product back into the old corner, finite left regular dimension forces nonsingular Cartan and prevents a nonzero Weyl chart of finite free vertex ranks from being perpendicular to all injectives. A connected ordinary example of dimension 149 passes the integral Cartan tests for rank one at all six vertices and has infinite regular injective dimension on each side.

Evidence: [The family and the direct summand of an injective syzygy](notes/2026-12-04-175638-injective-syzygies-in-a-two-vertex-weyl-completion.md) · [The algebra and the two infinite dimensions](notes/2026-12-04-175638-a-149-dimensional-weyl-completion-with-two-infinite-sides.md)

Dependencies: 173, gorenstein-symmetry-proof:29.

### 176. Shaul’s ring cannot transfer asymmetry through a singularity equivalence

Status: proved/agent

Statement: For Shaul’s asymmetric two-sided noetherian ring over any field of characteristic different from two and any finite-dimensional algebra B over any field, every triangle functor from the ordinary right singularity category of Shaul’s ring to the small singularity category of B is zero. Its left singularity category and either naturally graded singularity category admit no fully faithful additive embedding into that target. The bounded derived category of finitely generated modules on either side admits only zero triangle functors into the bounded finite derived category of B.

Evidence: [The periodic generator and the two endomorphism rings](notes/2026-12-04-181301-shauls-ring-has-no-finite-dimensional-singularity-realization.md) · [The tensor obstruction for a finite-dimensional middle algebra](notes/2026-12-04-181301-separable-equivalence-and-the-dimension-of-the-diagonal.md)

Dependencies: 15.

### 177. Unbounded finite projective dimensions under nonsplit square-zero deformations

Status: proved/agent

Statement: Let J be the ideal in any square-zero extension of a finite-dimensional algebra Γ over a field, and put T=J⊗ᴸ_Γ−. Suppose finite left modules Nₘ have pd_Γ Nₘ≤d=pd_Γ N₀, TN₀=0, and TNₘ for m>0 has homology Nₘ₋₁ in degrees zero and one only. Then pd Nₘ=d+2m over every extension class. In a nonsplit rational algebra of dimension 368 one reflected family changes from finite to infinite projective dimension in every member while the other has dimensions 4+2m. All five primitive injectives on each side have infinite projective dimension. Every characteristic-zero radical-filtered deformation of the original 336-dimensional algebra still has unbounded finite projective dimensions on both sides.

Evidence: [The filtered bar calculation](notes/2026-12-04-190528-finite-projective-dimensions-through-nonsplit-square-zero-extensions.md) · [The five-vertex algebra and primitive Ext groups](notes/2026-12-04-190528-a-nonsplit-rational-five-vertex-algebra-of-dimension-368.md) · [A recurring fourth syzygy for every reflected module](notes/2026-12-04-190528-the-reflected-modules-have-infinite-projective-dimension.md) · [All left coefficients at the terminal point](notes/2026-12-04-190528-arbitrary-left-coefficients-at-the-terminal-return.md)

Dependencies: none.

### 178. Surviving primitive injectives for ordinary products of two return arrows

Status: proved/agent

Statement: Over the rational 336-dimensional core Γ⋉J, consider any square-zero extension by L⊗M inflated from finite left and right Γ-modules. Every primitive right injective has infinite projective dimension if M has zero derived tensor with one returning exterior point or with all sufficiently high dual lowering modules. The conclusion allows arbitrary ordinary extension classes with nonzero products of two old returns. A 400-dimensional algebra satisfies the second condition and its coefficient detects every exterior point.

Evidence: [The universal product and the 1,104-dimensional algebra](notes/2026-12-04-191259-two-return-products-at-an-acyclic-exterior-point.md) · [The dual lowering family and the 400-dimensional algebra](notes/2026-12-04-191259-a-four-hundred-dimensional-algebra-and-the-dual-lowering-family.md)

Dependencies: 21, 177.

### 179. Both regular dimensions for indecomposable return bimodules with generalized terminal columns

Status: proved/agent

Statement: Let R=Γ⋉J be the rational five-vertex algebra of dimension 336. In A=Γ⊕J⊕U assume each left column of U is a reflected Lie module with trivial sl₂ action and nilpotent central action. Allow arbitrary commuting right action and bimodule product J⊗_ΓJ→U, with JU=UJ=U²=0. Both regular dimensions are infinite. Two such algebras of dimensions 400 and 464 have indecomposable U, a nonzero product, graded Cartan determinant one, and detect every exterior point and infinitely many dual lowering modules. In dimension 464 the reflected modules of index m≥2 have projective dimension 2m+5 and last projective (Ae₄)².

Evidence: [Arbitrary right actions on the terminal columns](notes/2026-12-04-194931-two-regular-dimensions-for-generalized-terminal-columns.md) · [The two indecomposable bimodules and their resolutions](notes/2026-12-04-194931-two-indecomposable-return-bimodules-detecting-both-families.md)

Dependencies: 21, 177.

### 180. Three right modules detect every kernel in the double return

Status: proved/agent using the indicated exact rational matrix calculations

Statement: Over ℚ or any extension field, let Γ and J come from the five-vertex 336-dimensional algebra. If K⊂J⊗_ΓJ is a Γ-subbimodule and Nₘ⊗ᴸ_ΓK=0 for the original right lowering modules at m=0,2,3, then K=0. In the 1,104-dimensional ordinary truncated tensor algebra Γ⊕J⊕(J⊗_ΓJ) the right and reflected lowering modules of indices 3a, 3a+1, 3a+2 have respective projective dimensions 4+5a, 6+5a, 6+5a for every a≥0.

Evidence: [The two socle columns and the truncated bar](notes/2026-12-04-200950-three-lowering-tests-detect-every-kernel-in-the-full-double-return.md) · [The exact rational matrices](../../results/gorenstein-symmetry-counterexample/double-return-detection.md)

Dependencies: 21.

### 181. A fixed penultimate syzygy and its almost split sequences

Status: proved/agent using the indicated exact rational calculations

Statement: For the right lowering modules Nₘ over the rational 336-dimensional algebra, Ω^(2m+3)Nₘ is W⊕(e₀R)ᵐ for every m≥0, with W fixed indecomposable of projective dimension one. Marking its almost split sequence and the first two terms of its injective copresentation gives a nonprojective pd-one second syzygy in endomorphism algebras of dimensions 882, 916 and 3,345. Each has infinite left regular dimension. The final almost split sequence brings one primitive right injective from infinite projective dimension to two, while two further primitive injectives have infinite projective dimension there. For every generator containing the incoming almost split sequence terms and the indicated injectives but omitting W, adding W preserves finiteness of each regular side separately. A further finite marking can always achieve finite global dimension. Marking the outgoing sequence forces the pd-one module to have syzygy depth exactly two.

Evidence: [The penultimate syzygy and the two repairs](notes/2026-12-04-210011-a-fixed-penultimate-module-and-the-injectives-at-its-almost-split-sequences.md) · [The exact rational Hom and Cartan matrices](../../results/gorenstein-symmetry-counterexample/marked-penultimate.md) · [Regular dimensions and finite completions of the marking](notes/2026-12-04-212717-the-two-regular-dimensions-after-marking-the-penultimate-module.md)

Dependencies: 21.

### 182. Cartan blocks for inverse images of marked morphisms modulo projectives

Status: proved/agent

Statement: Let F be split basic with J²=0 for J=rad F. In the endomorphism algebra of the regular left module and three projective-free marks take all maps involving F and the inverse image of a subcategory of the stable marked maps containing the identities. Let C₀ be the resulting stable matrix of Hom dimensions with targets in rows, U,V the multiplicities by marked rows of tops and radicals, and R_ab=dim e_a J e_b. The matrix of Hom dimensions in the marked and regular frames has blocks C₀+V Uᵗ, U+V in the first row and (UR)ᵗ, (I+R)ᵗ in the second.

Evidence: [Factorizations through the regular summand and the block calculation](notes/2026-12-04-215710-two-complementary-pencils-and-a-sixty-one-dimensional-terminal-host.md)

Dependencies: none.

### 183. Cycles through scalar vertices with zero crossing products

Status: proved/agent

Statement: Over any field let B have diagonal A×kʳ with arbitrary finite-dimensional A, crossing modules f_iBe=N_i and eBf_j=DU_j, and all crossing products zero. Finite left regular dimension is equivalent to finite left regular dimension of A, right A-perfection of all N_i,U_j, and the following graph condition. In the graph with edges i→j for RHom_A(N_i,U_j)≠0, every directed cycle is a whole connected component consisting of its cycle edges. On each such edge N_i is exceptional over k and U_j is a shift of N_i⊗ᴸ_A DA.

Evidence: [The two evaluations and the splitting of the Nakayama coevaluation](notes/2026-12-04-225147-finite-regular-dimension-after-adjoining-scalar-vertices-with-zero-products.md)

Dependencies: gorenstein-symmetry-proof:42.

### 184. Repairing the exceptional injective of a symmetric endomorphism algebra

Status: proved/agent

Statement: Let S be split basic symmetric, M indecomposable nonprojective with Extⁱ_S(M,M)=0 for all i>0, and H=End_S(S⊕M). For every finite family Y of finite right H-injective dimension, End_H(H⊕Y) has both regular dimensions infinite and an indecomposable right module of projective dimension one with an infinite minimal projective coresolution. For the family consisting of the a-th through (a+2r)-th syzygies in steps of two of the primitive right injective I at M, the old row at I has projective dimension a, the first r new injectives have projective dimension two, and the last new injective is the only one of infinite projective dimension. A rational instance at a=r=0 has dimension 20,304. For arbitrary additional marks, finite projective dimension of the injective at the t-th syzygy mark requires some restricted mark X with Extᵃ_S(M,X)≠0 for a≥t+2. A mixed mark of infinite injective dimension with regular dual of projective dimension one preserves the projective coresolution and leaves the new I-row infinite. At both boundary shifts of the directed rational pair of claim 103, adjoining the coinduced mark with I makes all old right injectives projective and both new ones infinite. In the two-boundary construction no positive multiples of the two imperfect injectives are isomorphic in the singularity category.

Evidence: [The singular morphisms, primitive rows and rational host](notes/2026-12-04-225527-a-projective-coresolution-and-the-last-injective-after-finitely-many-repairs.md) · [Restrictions on arbitrary marks and the two mixed examples](notes/2026-12-04-230824-the-socle-preimage-and-a-test-for-repairing-a-marked-injective.md) · [The directional pair at both boundary shifts](notes/2026-12-04-231849-two-boundary-shifts-and-the-primitive-injectives-of-their-endomorphism-algebras.md) · [Syzygy heights after restriction to the symmetric algebra](notes/2026-12-05-042258-separating-the-singular-images-of-two-primitive-injectives.md)

Dependencies: 103.

### 185. A one-sided socle loop in a projective cover

Status: proved/agent

Statement: Let B be split basic, e=1−f, fBf=k[σ,β]/(σ,β)², X=fBe and Y=eBf. Suppose XY=kσ and βX=0, and put Y°={u∈Y : uβ∈rad(eBe)Y+Yσ}. The right regular injective dimension is infinite. If Y° annihilates a nonzero vector of Xe_i, then the right injective D(Be_i) has infinite projective dimension. This detects all three old injectives of a 49-dimensional algebra over every field whose Cartan determinant is one and whose radical-matrix kernels have no nonzero summand generated by a subspace of the complementary radical.

Evidence: [The radical coordinate of the projective cover and the ordinary example](notes/2026-12-04-231252-a-one-sided-socle-loop-and-the-projective-covers-of-the-old-injectives.md)

Dependencies: none.

### 186. Ordinary realization of the two regular dimensions from any proper connective dg algebra

Status: proved/literature for ordinary replacement preserving both perfection tests. The Serre and graded applications are proved/agent.

Statement: For a proper dg algebra Q over any field with nonzero cohomology concentrated in [−d,0], at most d scalar triangular extensions and changes of perfect generator produce an ordinary finite-dimensional algebra A over the same field. The right dual DQ is perfect exactly when DA is right perfect, and the same equivalence holds on the left. Thus a proper enhanced subcategory with a silting generator, preserved but not covered by an ambient Serre autoequivalence, gives an ordinary Gorenstein symmetry counterexample. For any locally finite nonnegatively graded B with B₀=S=kʳ perfect on both sides in finite graded projectives, there is an ordinary finite-dimensional algebra with finite left regular dimension exactly when the total graded right Ext from S to B is finite-dimensional, and with the opposite test for the right regular dimension.

Evidence: [Tang v2, §3, ordinary replacement](notes/2026-12-15-072115-audit-of-tang-v2-on-gorenstein-symmetry.md#serre-functors-and-ordinary-realization) · [The two perfection tests, the shifted universal extension and the Serre criterion](notes/2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md) · [Tang’s two-degree case, §6](https://hexagonmath.org/2610.00397v3) · [The full graded regular Ext without Koszulity](notes/2026-12-04-234701-the-total-graded-regular-ext-of-the-augmentation-simples.md) · [A proper relative quotient and its injective test](notes/2026-12-08-134539-a-proper-derived-quotient-with-one-injective-dimension-test.md) · [Two-term quotients at reflexive marks](notes/2026-12-08-134539-the-comparison-for-directed-duplicates-of-a-reflexive-mark.md) · [A brick with nonzero return and the finite marked census](notes/2026-12-08-141659-the-return-pairing-for-a-nonsimple-reflexive-duplicate.md)

Dependencies: none.

### 187. Arbitrary trace quotients of undersized projective-injective Wakamatsu tilting modules

Status: proved/agent

Statement: Given a nonzero proper connective dg algebra Q over a characteristic-zero field and a positive odd m, there exist a finite-dimensional Γ and a projective-injective Wakamatsu tilting module eΓ with Γ/ΓeΓ≅H⁰Q and derived quotient quasi-isomorphic to Q⊗k[u]/u², with u in degree −m and du=0. The dual of this derived quotient is perfect on precisely the same sides as DQ. Both regular dimensions of Γ are infinite. For Q=B ordinary, Torᵢ^Γ(B,B) is the regular B-bimodule in the degrees divisible by m+1 and zero otherwise.

Evidence: [The Frobenius cover, both trace quotients and their Ext comparisons](notes/2026-12-04-234604-arbitrary-trace-quotients-of-undersized-wakamatsu-tilting-modules.md) · [General dg coefficients and noninvertible actions](notes/2026-12-04-235746-proper-dg-coefficients-in-the-derived-wakamatsu-quotient.md)

Dependencies: none.

### 188. Total regular Ext at a graded corner and the orbits of marked point ideals

Status: proved/agent

Statement: Let B be locally finite and nonnegatively graded with split semisimple degree zero and perfect augmentations on both sides, and suppose Be and eB are perfect over R=eBe on their respective sides. With proper derived quotient and both total regular Ext tests finite for R, both tests for B are finite exactly when the cone of B→RHom_R(Be,Be) is proper. For an ordinary stratifying quotient Q=B/BeB of arbitrary growth, a finite test descends on the same side to R and Q. If the tests agree for R and for Q, they agree for B. For a finite-dimensional ordinary quotient, perfection of the corner augmentation alone makes the derived quotient proper. At a single residual graded vertex, the two Ext tests on the derived quotient agree under the perfect augmentation hypotheses. For the graded endomorphism algebra of a Zhang-twisted polynomial ring marked by finitely many distinct homogeneous prime ideals of height at least two and nonempty Proj, both tests are finite exactly when all marks are periodic, assuming perfect augmentations. The same periodicity test holds for positive nonterminal syzygies of Cohen–Macaulay projective prime quotients, under the positive grading and perfect augmentation hypotheses. A single fixed rational point can have both regular dimensions infinite for the ordinary Yoneda algebra despite finiteness for the realization retaining the higher operations. For finite nonperiodic point supports in a polynomial twist with arbitrary fixed finite-dimensional algebra coefficients, the conductor rules out either finite regular test when the augmentations are perfect, even without the ambient summand. Under two-sided graded noetherianity the full graded χ condition is equivalent to that condition at every primitive corner. A conductor with a proper two-sided closure also gives an obstruction without noetherianity of the subalgebra.

Evidence: [The two corner actions, the periodic cover and the simple resolutions](notes/2026-12-04-235300-graded-regular-ext-after-deleting-a-corner-with-proper-derived-quotient.md) · [The stratifying triangle, marked primes and the line through a fixed point](notes/2026-12-05-054237-both-regular-ext-tests-at-a-stratifying-ideal-and-for-marked-subvarieties.md) · [Derived deletion and mixed syzygy levels](notes/2026-12-05-061238-derived-deletion-and-mixed-syzygy-levels-at-moving-subvarieties.md) · [One residual vertex and the ordinary quotient](notes/2026-12-05-061238-one-residual-graded-vertex-and-finite-dimensional-ordinary-quotients.md) · [Two nonsplit marks with infinite crossing spaces](notes/2026-12-05-061238-infinite-crossing-spaces-in-the-quotient-of-two-nonsplit-marks.md) · [The conductor and its coinduced dual](notes/2026-12-08-141659-moving-point-conductors-over-finite-dimensional-algebra-coefficients.md) · [The ambient-free point-ideal determinant](notes/2026-12-08-141659-the-hilbert-determinant-of-moving-point-ideals-without-the-ambient-summand.md) · [The individual corners and scalar blowups](notes/2026-12-08-144409-graded-chi-at-the-individual-vertex-corners.md) · [Arbitrary nonperiodic defects](notes/2026-12-08-144409-conductors-and-moving-defect-varieties-without-noetherianity-of-the-idealizer.md)

Dependencies: 186, 198.

### 189. Dual perfection descends from a derived endomorphism algebra containing the regular module

Status: proved/agent

Statement: Let G=R⊕V be a right complex over a dg algebra R, with E=RHom_R(G,G) proper and connective over a field. DE is right perfect exactly when V and DR are right perfect over R. DE is left perfect exactly when DG is left perfect over R. Therefore every asymmetry descends to R in the same orientation. Over a perfect field it suffices that per(E) admit a silting generator. For ordinary R and V with Extⁱ_R(V,R⊕V)=0 for all i>0 one has id(E_E)=max(id(R_R),id(V_R)), allowing infinity.

Evidence: [Restriction, both regular duals of the quotient and finite dg models](notes/2026-12-05-000500-both-dual-perfection-tests-for-a-connective-derived-endomorphism-algebra.md) · [Arbitrary marks on a triangular extension and an ordinary nonreflexive example](notes/2026-12-05-000934-triangular-descent-for-the-derived-endomorphisms-of-a-nonreflexive-mark.md) · [The growth obstruction on the two-sheet Ringel–Zhang algebra](notes/2026-12-05-000934-the-betti-growth-of-a-nonreflexive-ringel-zhang-mark.md)

Dependencies: 186.

### 190. Total graded regular Ext over a finitely presented monomial algebra

Status: proved/agent

Statement: Let B be a finite quiver algebra modulo finitely many zero paths, with positive arrow weights and finite resolutions of the augmentation S by finitely generated graded projectives on both sides. Total graded Ext from S to B is finite-dimensional on the right exactly when it is on the left. More generally, for any locally finite positively graded algebra with split semisimple degree zero and such resolutions, finite right total Ext makes all high internal truncations of the left regular dual of S left-orthogonal to every sufficiently positive shift of the right regular module, with a bound independent of the truncation.

Evidence: [The uniform bound, the quotient of perfects and the suffix decomposition](notes/2026-12-05-004017-the-two-graded-regular-ext-tests-for-monomial-algebras.md)

Dependencies: 186.

### 191. Forward Serre translates in graded stable categories and along a smooth anticanonical curve

Status: proved/agent

Statement: In the stable category of finite graded modules over a positively graded Frobenius algebra with semisimple degree zero and a primitive degree-zero frame, Hochschild finite generation (Fg) puts every module in the thick closure of finitely many strictly positive internal translates and also in that of finitely many strictly negative translates. A rigid generator then generates a two-sided Serre-invariant thick subcategory whenever it generates a forward-invariant one. In the stable category of finite graded modules over a positive weighted quantum complete intersection over any field, a rigid module G belongs to the thick closure of finitely many positive Serre translates of G. Over finite fields the same holds for every G. Forward Serre invariance of a finitely generated thick subcategory is two-sided on a smooth projective surface with a smooth integral effective anticanonical divisor and on the nondegenerate complex elliptic Sklyanin plane. For a perfect presilting generator this implication holds on every projective pure curve for the ambient dualizing tensor, and on any smooth projective geometrically integral surface with a nonzero section of a nonzero signed power of the canonical bundle or with positive-dimensional reduced Picard variety. On any projective curve over a field algebraic over a finite field every bounded coherent complex lies in the thick closure of finitely many of its positive twists by a line bundle. In a graded Koszul Frobenius algebra of common parameter at least two, any presilting collection of shifted graded simples generates an admissible subcategory. The same holds for N-Koszul algebras of parameter at least N. In the graded stable category of a basic Frobenius algebra with semisimple degree zero and all projective socles in degree two, every thick subcategory generated by a presilting object is admissible. For an arbitrary multigraded Frobenius algebra with a neutral primitive frame, a strictly forward Serre-invariant thick subcategory generated by a presilting object must have a summand whose projective-free syzygy dimensions tend to infinity. In the ordinary ungraded stable category strict forward invariance is impossible.

Evidence: [Collections of graded simples](notes/2026-12-05-091115-admissibility-for-presilting-collections-of-graded-koszul-simples.md) · [Graded Hochschild operators](notes/2026-12-05-084510-graded-hochschild-operators-and-both-serre-directions.md) · [The finite bimodule complex for a quantum complete intersection](notes/2026-12-05-004453-positive-serre-translates-of-graded-quantum-complete-intersection-modules.md) · [A strict rational orbit with no finite generator](notes/2026-12-05-004453-a-strict-serre-orbit-without-a-finite-generator-in-dimension-eight.md) · [The curve restriction](notes/2026-12-05-004453-both-serre-directions-along-a-smooth-anticanonical-curve.md) · [The hereditary category at Frobenius parameter two](notes/2026-12-05-004453-admissibility-for-graded-frobenius-algebras-of-parameter-two.md) · [Positive twists on projective curves and specialization of presilting generation](notes/2026-12-05-030044-positive-twists-on-curves-and-inverse-serre-invariance-on-surfaces.md) · [Finite Nakayama orbits and syzygy dimensions](notes/2026-12-05-042258-serre-orbits-of-graded-frobenius-modules-with-bounded-syzygies.md)

Dependencies: 186.

### 192. The cubic operation and the regular duals of a two-stage dg algebra

Status: proved/agent

Statement: Let Q have H⁰=P split basic and H⁻¹=L as its only cohomology over a field. Perfection of the dual for the formal algebra P⊕L[1] implies perfection on the same side for every cubic Postnikov class. If P has finite global dimension and L is right P-projective, left-dual perfection is independent of the class, with the reverse statement on exchanging sides. For P the radical-square-zero algebra on 0→1→2→3, the two duals are perfect together or nonperfect together for every L and class. A nonzero class can change both sides from infinite to finite, including with a proper module of infinite projective dimension. A nonsplit cubic value in the radical of a two-dimensional coefficient over 0⇉1→2→3 gives a wild four-vertex hereditary derived category, and every further proper split square-zero coefficient still has symmetric dual perfection. A different cubic gives an eleven-dimensional core outside piecewise hereditary type, with indecomposable perfect complexes of arbitrarily large width. In its Jordan-block one-point extension, every finitely generated thick subcategory preserved forward by Serre and meeting the marked homogeneous tube in a nonzero pure old object is preserved in both directions. With arbitrary positive gap, invertible negative cohomology and any Postnikov class, dual perfection on each side is exactly that of the degree-zero algebra. For a split basic Iwanaga–Gorenstein base and a negative layer projective on both sides, every class has the same two perfection tests as its formal square-zero algebra and these tests agree.

Evidence: [The bar filtration, sided projectivity and the nine-dimensional example](notes/2026-12-05-004809-the-cubic-operation-and-the-two-regular-tails.md) · [The Dynkin reduction, the two primitive evaluations and exterior-product coefficients](notes/2026-12-05-004809-all-two-stage-algebras-over-the-radical-square-zero-four-vertex-line.md) · [The nonsplit cubic and its hereditary core](notes/2026-12-05-014840-a-nonsplit-cubic-operation-with-a-wild-hereditary-four-vertex-core.md) · [Presilting modules and the marked tube](notes/2026-12-05-020753-presilting-modules-and-serre-closure-in-the-marked-homogeneous-tube.md). · [Projective lifts through an invertible negative layer](notes/2026-12-05-042258-dual-perfection-for-a-two-stage-dg-algebra-with-invertible-negative-cohomology.md)

Dependencies: 186.


### 193. Local degree-zero cohomology and triangular components of a proper dg algebra

Status: proved/agent

Statement: For a proper connective dg k-algebra A with local H⁰(A), every nonzero compact presilting module is a finite sum of copies of a single shift of A. Perfection of DA on either side makes it a shift of the regular module on both sides. For a proper triangular dg algebra with a proper crossing bimodule, asymmetric perfection of the dual descends in the same orientation to a diagonal algebra. Any asymmetric proper connective dg algebra therefore has a strongly connected component on at least two indecomposable summands of a basic silting generator with asymmetric dual perfection. If A is proper connective, 1=e+f and fAe is perfect as a right eAe-module or eAf as a left eAe-module, asymmetry descends to eAe or its derived idempotent quotient. For f primitive in basic H⁰(A) it descends to eAe. A split square-zero extension of a product of ordinary split local factors also satisfies symmetry for every coefficient. The same holds for proper connective dg local factors and a proper connective square-zero coefficient.

Evidence: [The minimal filtration and the two triangular restrictions](notes/2026-12-05-030044-local-degree-zero-algebras-and-triangular-components-of-a-proper-dg-algebra.md) · [A perfect crossing and the residual algebra](notes/2026-12-05-070603-one-sided-perfect-crossings-of-a-proper-connective-dg-algebra.md) · [Perfect evaluations on local blocks](notes/2026-12-08-134539-square-zero-extensions-of-products-of-local-algebras.md)

Dependencies: none.

### 194. The derived quotient after marking a family of injectives

Status: proved/agent

Statement: Let F be Frobenius, G=F⊕M a self-orthogonal generator stable under the Nakayama functor up to additive closure, and H=End_F(G). For any sum N of indecomposable summands of M, remove the old F-labels by derived quotient from End_H(H⊕D Hom_F(N,G)). The quotient is proper and connective. If add N is Nakayama-stable, its dual is right perfect exactly when it is left perfect. With all nonprojective summands marked, the dual is perfect on both sides. In particular the symmetry conclusion holds for all partial markings over symmetric F.

Evidence: [The two stable Hom diagonals and the bimodule between them](notes/2026-12-05-032626-the-derived-quotient-after-adjoining-injectives-to-a-frobenius-endomorphism-algebra.md)

Dependencies: 193.

### 195. Presilting lifts and regular duals under central Frobenius deformations

Status: proved/agent

Statement: Let R be a finite-dimensional connective graded-commutative augmented dg algebra with local H⁰, residue field k and DR a shift of R. A proper connective dg R-algebra perfect over R has dual perfect on exactly the same sides as its derived fibre over k. The same holds for the endomorphism algebra of any perfect presilting object. For a tensor product with any finite nonpositive augmented dg factor with nilpotent augmentation ideal and residue k, every perfect presilting object is the split lift of a presilting object in the fibre.

Evidence: [Duals under base change and lifting the reduction isomorphism](notes/2026-12-05-042258-presilting-lifts-and-dual-perfection-in-central-frobenius-deformations.md)

Dependencies: none.

### 196. Total regular Ext in graded global dimension at most two

Status: proved/agent

Statement: Let Γ be locally finite nonnegatively graded with Γ₀=kʳ, perfect augmentation on both sides in finite graded projectives, and left augmentation simple projective dimensions at most two. The total graded regular Ext from the augmentation has finite dimension on the right exactly when it does on the left, for arbitrary relations and socles. In any finite graded dimension, if all right simple regular duals are finite-dimensional and concentrated in a common cohomological degree, duality permutes the shifted simples on both sides. This also holds in dimension three when all right simple projective dimensions are three, the graded left socle has at most linear cumulative growth and the right regular Ext is finite.

Evidence: [Biduality and deletion on the finite side](notes/2026-12-05-042943-total-regular-ext-is-symmetric-in-graded-global-dimension-two.md) · [The opposite vertex-deletion criterion](notes/2026-12-05-042258-total-regular-ext-after-deleting-a-vertex-of-graded-projective-dimension-one.md) · [The linear socle growth bound](notes/2026-12-05-081020-linear-socle-growth-in-the-graded-dimension-three-bidual.md)

Dependencies: 186, gorenstein-symmetry-proof:19.

### 197. Conservative surface correspondences and square-zero extensions

Status: proved/agent

Statement: Let X,Y be smooth connected projective surfaces over an algebraically closed field of characteristic zero with every curve of nonnegative self-intersection. A Fourier–Mukai kernel supported in dimension at most two with at least one surface component, all such components dominating both surfaces, has conservative transform and both adjoints conservative. For an endofunctor of this form each eventual adjunction test is equivalent to the functor being an equivalence. The ordinary 183-dimensional Beilinson square-zero extension for the quadratic Cremona correspondence has two infinite regular dimensions.

Evidence: [The support argument and ordinary Beilinson bimodule](notes/2026-12-05-042258-conservative-surface-correspondences-and-the-quadratic-cremona-bimodule.md)

Dependencies: 2.

### 198. Vertex deletion and triangular decomposition for total graded regular Ext

Status: proved/agent

Statement: Let A be locally finite and nonnegatively graded with A₀=kʳ and perfect augmentation on both sides in finite graded projectives. If its total right regular Ext is finite and the simple at p has no positive graded self-extension in any shift, the total right regular Ext of B=(1−p)A(1−p) is finite, and finite total left regular Ext of B implies the same for A. Its maximum simple projective dimension is at most max(d_A, pd S_p+pd L_p−1), using the right and left simples. For a triangular algebra with both diagonal blocks satisfying this symmetry, the whole algebra satisfies it. In particular a smallest counterexample has strongly connected arrow quiver and every vertex has a positive self-extension in some shift.

Evidence: [Deleting an exceptional simple](notes/2026-12-05-045206-total-regular-ext-after-deleting-a-simple-with-no-positive-self-extensions.md) · [The two diagonal blocks](notes/2026-12-05-045206-total-regular-ext-over-triangular-graded-algebras.md)

Dependencies: gorenstein-symmetry-proof:19.

### 199. Serre orbits in partial socle quotients of symmetric trivial extensions

Status: proved/agent

Statement: For every split basic finite-dimensional R over a field, the quotient of R⋉DR by the sum of any chosen vertex socles satisfies Gorenstein symmetry. More generally this holds for partial vertex-socle quotients of a split basic symmetric algebra with a nonnegative grading, a primitive degree-zero frame and a nonzero positive part on each marked nonsemisimple block. Both regular dimensions transfer through an exact stable equivalence of symmetric algebras matching the marked simples up to common shift. For the trivial-extension base, if either regular dimension is finite, every marked simple and every signed Serre translate in the repetitive category has finite projective and injective dimension over R. For R of finite global dimension, the positive and negative tests decide both regular dimensions within at most the number of simple R-modules many iterations of the corresponding derived tensor. With all vertices marked, a base of infinite global dimension gives two infinite regular dimensions, and over a base of finite global dimension a single iteration suffices. The gendo-symmetric End_T(T⊕Q_W) also satisfies symmetry for every partial socle quotient Q_W of T=R⋉DR. If every mark has incoming and outgoing positive Ext among the marks, the dimensions are finite exactly when the positive Ext out of each mark is a single one-dimensional group in degree dᵢ at a mark πi, with SEᵢ≅E_{πi}[dᵢ] and π a permutation.

Evidence: [All marks and the gendo-symmetric comparison](notes/2026-12-05-093639-the-full-socle-quotient-and-the-gendo-symmetric-reduction.md) · [The cyclic cover and the stable comparison](notes/2026-12-05-092318-marked-socle-quotients-of-graded-symmetric-algebras.md) · [The arbitrary base and a connected example](notes/2026-12-05-091115-gorenstein-symmetry-for-partial-socle-quotients-of-symmetric-trivial-extensions.md) · [The generated images and the finite window](notes/2026-12-05-091115-the-generated-images-of-simultaneous-coevaluation-at-marked-simples.md) · [The evaluation on each marked simple](notes/2026-12-05-045916-serre-orbits-and-positive-extensions-in-partial-socle-quotients-of-trivial-extensions.md)

Dependencies: 2, 59, 70, 81.

### 200. The Loewy layers of total regular Ext in graded dimension three

Status: proved/agent

Statement: Let A be locally finite and nonnegatively graded with A₀=kʳ, perfect augmentations of projective dimension at most three, graded left socle of at most linear cumulative growth, and finite total right regular Ext. Its total left regular Ext is finite if every right simple regular Ext module is killed by (A₊)², or if every vertex occurs in the last nonzero term of a minimal graded projective resolution of some finite-dimensional graded right module. Without either additional hypothesis, the finite left modules with finite total regular Ext form the heart of the truncation-closed image under regular duality. Its simple objects have exactly r internal-shift orbits and their vertex Hilbert vectors form a Laurent-unimodular matrix.

Evidence: [Standard truncations, the simple objects and the two Loewy layers](notes/2026-12-05-050359-the-bidual-and-the-loewy-layers-of-finite-regular-ext-in-graded-dimension-three.md) · [The linear socle growth bound](notes/2026-12-05-081020-linear-socle-growth-in-the-graded-dimension-three-bidual.md)

Dependencies: 196.

### 201. Square-zero comparisons for transforms through curves and over curve fibrations

Status: proved/agent

Statement: On a smooth projective variety over an algebraically closed field, the two eventual adjunction tests agree for a perfect-kernel endofunctor whose output factors through the direct sum of pushforwards from finitely many smoothly embedded projective curves, with arbitrary input functor and its required adjoints. In particular every perfect kernel on a smooth projective curve has symmetric tests. Over any field the tests also agree for any perfect relative kernel on the fibre product of a smooth projective curve fibration with itself over a base automorphism, where the total space and base are smooth projective. A finite-global-dimension tilting model with ordinary coefficient gives Gorenstein symmetry for its square-zero extension.

Evidence: [Curve factors and the bounded ranks](notes/2026-12-05-050451-adjunction-tests-for-transforms-factoring-through-smooth-curves.md) · [Finite orbits on the arithmetic model of the fibration](notes/2026-12-05-050451-square-zero-comparisons-over-a-smooth-curve-fibration-and-a-base-automorphism.md)

Dependencies: 2, 59, 61.

### 202. Bounded homogeneous dimensions force symmetry of total regular Ext

Status: proved/agent

Statement: Let Γ be locally finite and positively graded with Γ₀=kʳ and perfect augmentations on both sides in finitely generated graded projectives. If total right regular Ext is finite, each left augmentation simple with at most linear cumulative growth of its graded regular Ext has finite total regular Ext. The tests agree for semiprime two-sided Goldie Γ with dim Γₙ=O(n+1), including GK dimension at most two, and for Γ with a regular normalizing sequence whose quotient has bounded homogeneous dimensions. A positive homogeneous central element with bounded homogeneous kernel and cokernel also suffices. For proper connective Q with DQ left-perfect, a right X∈thick(DQ) is right-perfect when for each proper Y the sum of dim Hom(X,Y[i]) over 0≤i≤n is O(n+1).

Evidence: [Transport of the Hom bounds and the criterion for individual vertices](notes/2026-12-05-052154-bounded-graded-components-and-the-growth-of-individual-simple-resolutions.md) · [Growth of individual regular Ext and Goldie localization](notes/2026-12-05-075740-linear-cumulative-regular-ext-and-graded-goldie-algebras.md)

Dependencies: 134, 186.

### 203. Adjunctions and square-zero extensions over gentle algebras

Status: proved/agent

Statement: On the bounded derived category of a finite-dimensional gentle algebra of finite global dimension over an algebraically closed field, let F ⊣ G be any exact adjunction with counit ε and unit η. Some Fᵃε is invertible exactly when some Gᵇη is invertible. Over every field, every ordinary split square-zero extension by a finite bimodule satisfies Gorenstein symmetry when its base becomes derived equivalent to such a gentle algebra over the algebraic closure. The two dual-perfection tests also agree for proper perfect nonpositive dg coefficients. In the product of the two- and three-arrow Kronecker categories over an algebraically closed field, any right-adjointable exact functor has a uniform exponent on the objects it eventually kills that have finite support over the projective line and bounded total graded self-Hom.

Evidence: [Uniform exponents on the fibres of a wild Kronecker family](notes/2026-12-05-061315-a-uniform-bound-for-complexes-supported-on-wild-kronecker-fibres.md) · [Orthogonal curves and the parameter spaces of bands](notes/2026-12-05-054958-adjunctions-and-square-zero-extensions-over-gentle-algebras.md)

Dependencies: 2, 59.

### 204. Higher products on two negative cohomology groups and two vertices

Status: proved/agent

Statement: Let C be a proper connective dg algebra over any field with H⁰(C)=k². If its negative cohomology is concentrated in degrees −s and 2−r(s+1), s≥1 and r≥3, then DC is right-perfect exactly when it is left-perfect. More generally the same holds in a strictly unital two-vertex minimal model with negative generators and outputs, zero radical binary products and a single radical operation of arity r from generators to outputs, with arbitrary compatible negative degrees. In the strongly connected nonformal case the dual is perfect precisely for a cubic form B(x,x′)w on words xyx′ with a forward arrows, one reverse arrow y, one forward output w and nonsingular B.

Evidence: [The Cartan obstruction and the cubic resolution](notes/2026-12-05-070603-higher-products-on-two-negative-cohomology-groups.md) · [Triangular models and the two restrictions of the crossing module](notes/2026-12-05-070603-the-two-module-tests-for-higher-products-on-a-triangular-pair.md)

Dependencies: 193.

### 205. Square-zero extensions from a hereditary corner and marks on the wild Kronecker edges

Status: proved/agent

Statement: For an Iwanaga–Gorenstein algebra B with split hereditary corner H=eBe and Torᵢᴴ(Be,eB)=0 for i>0, B⋉D(Be⊗_H eB) satisfies Gorenstein symmetry. Finite right little finitistic dimension of B suffices for the finite-left implication in place of the Gorenstein hypothesis, and for H of split Dynkin type every failure descends to B in the same orientation. Over a split basic base R of finite global dimension, R⋉C satisfies symmetry if one action on C factors through a homological quotient derived equivalent to a split hereditary algebra. In particular R⋉D(radˢ R) satisfies symmetry for any bound acyclic quiver with no path of length s+2. For a representation W of the split d-arrow Kronecker quiver, d≥3, let C=End(W). The left C-module Ext¹(W,W), acted on in the target, has finite projective dimension exactly when both vertex spaces do. For the trivial extension of the d-arrow Kronecker algebra, the endomorphism algebra of the regular module and any finite family of nonsimple indecomposable nonprojective marks satisfies symmetry when each occupied edge endomorphism ring has finite little finitistic dimensions on both sides. This includes every pair with stable maps zero in at least one direction, over trivial extensions of all split Kronecker algebras. The standard wild embedding with equal regular coordinate spaces can produce asymmetry only by descent from its coordinate endomorphism ring.

Evidence: [One action through a hereditary derived category](notes/2026-12-05-100006-a-square-zero-coefficient-with-one-action-through-a-hereditary-derived-category.md) · [The hereditary-corner transfer](notes/2026-12-05-071241-a-square-zero-extension-induced-from-a-hereditary-corner.md) · [The ordinary coefficient and its multiplication](notes/2026-12-05-071241-the-graded-coefficient-for-marks-on-opposite-kronecker-edges.md) · [Vertex modules and their rank functions](notes/2026-12-05-071241-projective-dimension-of-a-kronecker-self-extension-over-the-endomorphism-ring.md) · [Triangular markings and the degree-zero algebra](notes/2026-12-05-073227-triangular-marks-over-the-trivial-extension-of-a-hereditary-algebra.md) · [Equal coordinate modules](notes/2026-12-05-073227-bass-number-growth-for-equal-kronecker-coordinate-modules.md)

Dependencies: 61, 67.

### 206. Total graded regular Ext for a free product over its vertex algebra

Status: proved/agent

Statement: For the free product of finitely many locally finite positively graded algebras over their common degree-zero algebra kʳ, with perfect augmentations on both sides in the factors, any asymmetric finiteness of total regular Ext descends to a factor. For finite-dimensional factors, unbounded homogeneous dimensions of the free product force infinite first regular Ext on both sides even without perfect augmentations. If Γ has perfect augmentations and a regular normalizing sequence of length c with such a finite-factor product as quotient, the total tests agree and unbounded homogeneous quotient dimensions force infinite regular Ext in degree c+1 on both sides.

Evidence: [General factors](notes/2026-12-05-081020-descent-of-one-sided-total-regular-ext-to-a-free-product-factor.md) · [Finite factors and the cube incidence algebra](notes/2026-12-05-081020-graded-free-products-and-the-first-regular-extension.md)

Dependencies: 202.

### 207. Realizing the dual of an ideal by deleting an idempotent from a marked symmetric algebra

Status: proved/agent

Statement: For any two-sided ideal K in a split basic algebra R, the extension R⋉D(K) is an ordinary idempotent quotient of a marked symmetric trivial extension Λ. Multiplication Λf⊗_(fΛf)fΛ→ΛfΛ is an isomorphism. For K=rad² R and a quiver with an arrow, no choice of auxiliary markings makes the deletion homological. The relative Tor groups are nonzero arbitrarily late for every marking if the quiver has an oriented cycle, and also when all auxiliary vertices are marked if there is any arrow. If the Cartan matrix of R/K is asymmetric, the perfect category of R⋉D(K) has no fully faithful k-linear exact embedding into the perfect category of any partial vertex-socle quotient of a split basic symmetric algebra.

Evidence: [The triangular realization, one-loop failure, and Cartan pairing](notes/2026-12-05-100006-idempotent-quotients-of-marked-symmetric-algebras-realize-duals-of-ideals.md) · [The Tor groups for arbitrary auxiliary markings](notes/2026-12-05-100006-higher-tor-for-all-auxiliary-markings-of-a-radical-square-quotient.md)

Dependencies: 199.

### 208. Tensor kernels for the dual of a radical power

Status: proved/agent

Statement: Let I be an ideal of a split basic R and J=rad R with IJ⊆JI. The perfect right complexes killed by derived tensor with DI are generated by the projectives eⱼR with Ieⱼ=0. For I=Jˢ, s≥1, finite left regular dimension of R⋉DI requires such a vertex, and finite right dimension requires a vertex with eᵢI=0. If the first corner on the right is semisimple and R has finite global dimension, finite left dimension implies finite right dimension. For s=2 the first kernel over a finite-global-dimension R is admissible. On at most two simple labels, one finite side forces J^(s+1)=0, and R⋉D(Jˢ) satisfies symmetry for s=1,2,3. For bound acyclic R it also holds at s=2 if either support of J² has at most two labels. For every s≥3, already on a hereditary base the second kernel need not be generated by any subset of the original projectives.

Evidence: [Two simple labels and the highest projective term](notes/2026-12-05-101838-the-duals-of-radical-powers-on-two-simple-labels.md) · [The quotient with two surviving labels](notes/2026-12-05-101838-descent-of-adjunction-tests-through-admissible-subcategories-killed-by-a-power.md) · [Radical-valued maps and the support of the evaluation cone](notes/2026-12-05-101410-the-first-tensor-kernel-for-the-dual-of-a-radical-power.md) · [Kernel stabilization and the higher example](notes/2026-12-05-101410-stabilized-tensor-kernels-and-a-second-kernel-outside-the-vertex-projectives.md)

Dependencies: 59.

### 209. Descent through an admissible subcategory killed by a power of an endofunctor

Status: proved/agent

Statement: For an enhanced adjunction F⊣G on a smooth proper perfect category, let L be an admissible subcategory killed by Fʳ for some r≥1. A defect with precisely one of the eventual unit and counit tests finite descends in the same orientation to the adjunction induced by Fʳ on the quotient by L. If the quotient is derived equivalent to a split hereditary algebra, the two tests agree. In finite Grothendieck rank, successive such deletions reduce any defect to one with no exceptional object killed by a power of the remaining functor. Even for an ordinary coefficient over a split hereditary base, semisimplicity of both first adjoint kernels and finiteness on both sides allow a nonadmissible second kernel.

Evidence: [The quotient comparison, powers and one-point extensions](notes/2026-12-05-101838-descent-of-adjunction-tests-through-admissible-subcategories-killed-by-a-power.md) · [The Kronecker perpendicular without a classical generator](notes/2026-12-05-101838-semisimple-first-adjoint-kernels-and-a-nonadmissible-second-kernel.md)

Dependencies: 59, 61.

### 210. A projective-injective realization of the predecessor sequence of a branching simple

Status: proved/agent, with the specified integral classes verified-computationally

Statement: In the branching constructions of claims 98 and 101, adjoining D(eB) to the left regular generator gives a minimal injective coresolution by projectives restricting to the full prescribed sequence, with its maps. In the completion of the 168,542-dimensional host the lifted module is simple. In the two-step family of claim 98 with upper factor I injective, write d=dim End(I) and r for the number of backward arrows. For d>1 the branching simple in the completion satisfies Ω³S≅S^{r(d−1)} and both regular dimensions are infinite for every return and every compatible pairing. For d=1 its projective dimension is one. Over the 27,649-dimensional scalar base every faithful partial completion has both regular injective dimensions infinite, for every r≥1, every finite return and every compatible pairing. For the independently defined reduced one-arrow algebra with pAg=0, a finite left side requires the right-linear map μ:jW→jL to be onto, to kill j(soc_left W)j, and to have no bimodule summand carrying μ whose right rows all belong to thick(jL). A nonsplit pullback gives projective dimensions at most one at the mark and both satellites, with every paired injective projective, but the old right injective at U0_0 is imperfect. Arbitrary direct additions killed by μ preserve the two infinite dimensions of this pullback. For r≥2 it persists in left-projective triangular enlargements with pure positive returns supported on the original base. If the mixed maps generate the full marked projective, the right injective at g has infinite projective dimension. In the original 10,023-dimensional two-step input both sides stay infinite in every faithful subalgebra of the completion with the prescribed paired injectives and old corner.

Evidence: [A nonsplit return with three simultaneous repairs](notes/2026-12-05-142438-a-nonsplit-return-repairing-the-marked-injective-and-both-satellites.md) · [All faithful one-arrow completions and the marked socle condition](notes/2026-12-05-134654-both-regular-dimensions-for-every-faithful-scalar-one-arrow-completion.md) · [The one-arrow case with pAg≠0](notes/2026-12-05-132838-the-one-backward-arrow-with-a-nonzero-map-to-the-satellite.md) · [The one-arrow regular return and the necessary complement](notes/2026-12-05-130505-the-regular-return-and-the-necessary-complement-with-one-backward-arrow.md) · [All faithful partial completions, triangular enlargements and the one-arrow identity return](notes/2026-12-05-125649-both-regular-dimensions-for-all-faithful-partial-completions-at-the-scalar-vertex.md) · [Partial completions and the marked syzygies](notes/2026-12-05-115204-the-branching-simple-and-the-old-injectives-in-partial-completions.md) · [All pairings over the scalar base and the marked primitive](notes/2026-12-05-113407-both-regular-dimensions-for-every-return-at-the-scalar-marked-vertex.md) · [The scalar envelope and its two integral classes](notes/2026-12-05-111209-the-two-integral-obstructions-at-a-scalar-injective-envelope.md) · [The realization and the Cartan obstruction to finite projective dimension](notes/2026-12-05-105254-a-projective-injective-realization-of-a-branching-predecessor-sequence.md) · [The three syzygies, reciprocal grading and faithful deformations](notes/2026-12-05-105254-the-branching-simple-in-the-injective-completion-and-its-graded-obstruction.md)

Dependencies: 98, 101.

### 211. Cartan restrictions on homological ring epimorphisms preserving simple rank

Status: proved/agent

Statement: Let A→B be a homological ring epimorphism of finite-dimensional split algebras, with A basic, B of finite left A-projective dimension and equally many simple types. The restriction multiplicity matrix T is unimodular and C_A=T C_B Tᵀ for the basic Cartan matrices. The two algebras have equal vector-space dimension. A proper epimorphism strictly lowers the basic Cartan trace. It is impossible if every primitive corner of A has dimension ≤2, or if these dimensions are ≤4 and the graph joining i,j when both opposite off-diagonal corners are nonzero is triangle-free.

Evidence: [The Cartan congruence, the restricted simples and consequences for categorical returns](notes/2026-12-05-105440-homological-ring-epimorphisms-preserving-the-number-of-simple-modules.md)

Dependencies: none.

### 212. Marking the starting module and its projective-injective cosyzygies

Status: proved/agent

Statement: For the full completion on the 27,649-dimensional scalar base with arbitrary return and pairing, or the completion of the original 10,023-dimensional two-step host, adjoining any finite set of the terms of the prescribed cosyzygy sequence to the right regular generator leaves both regular injective dimensions infinite. For the starting module in each of the two-step examples and for the genuine simple in the 168,542-dimensional host, adjoining this module alone makes the corresponding projective have dominant dimension exactly three. Adjoining at least two consecutive cosyzygies gives dominant dimension exactly two at each marked position. For the selective completion of the 168,542-dimensional rational host, both its quotient by the trace of the genuine simple and the algebra obtained by marking that simple have two infinite regular dimensions. This holds for every branching multiplicity r≥2 in the specified two-sheet family.

Evidence: [The socle trace and the two signed Cartan rows](notes/2026-12-05-124338-the-socle-trace-of-the-genuine-branching-simple.md) · [The first failed self-extension, the minimal envelopes and persistence of the Cartan obstruction](notes/2026-12-05-115204-marking-any-finite-set-of-the-projective-injective-cosyzygies.md).

Dependencies: 210.

### 213. Repair of all original injectives and an obstruction at the added vertex

Status: proved/agent

Statement: Over ℚ the 27,649-dimensional input has a faithful partial completion with infinite right regular injective dimension in which every original right injective is perfect, every paired injective is projective, and the right injective at g and simple at f both have projective dimension one. For the diagonal returns through any auxiliary algebra on an input of infinite left regular injective dimension, making all original injectives perfect forces the right injective at f to have infinite projective dimension, for every mixed pairing. With the auxiliary block attached at the original marked vertex, each unpaired auxiliary injective also has infinite projective dimension on this rational input. A different return is itself perfect, has perfect derived evaluation cones at every original vertex and detects opposite infinity through a paired row, while every original injective has infinite projective dimension in the ordinary completion.

Evidence: [A perfect return with simultaneous perfect evaluation cones and unbounded Tor](notes/2026-12-05-125857-simultaneous-perfect-evaluation-cones-with-a-perfect-return-and-unbounded-tor.md) · [Extension classes and the necessary evaluations](notes/2026-12-05-125649-derived-evaluations-for-arbitrary-positive-return-modules.md) · [The diagonal return, the finite-global-dimension auxiliary algebra and the graded resolution at f](notes/2026-12-05-123024-a-diagonal-return-repairs-all-original-injectives-and-detects-opposite-infinity.md)

Dependencies: 210.

### 214. Endomorphism algebras of perturbed point modules over two quantum exterior factors

Status: proved/agent

Statement: In a face-closed rank-two marking of claim 62 with at most one strip in each orientation at each slope, arbitrary separate socle perturbations of the strips give both regular dimensions at most four. For the directed family of linear perturbations with all box vertical strips present, every nonempty finite set of linear marks gives infinite regular injective dimension on both sides, for every first slope and every nonzero first parameter when the second parameter has infinite order. The largest right and smallest left indices already have imperfect primitive injectives if there is no contact or the flat horizontal strip is present. At nonzero first slope a simultaneous reflection of the two index sets and specified additional vertical slopes gives an anti-isomorphism.

Evidence: [The first-degree-zero corner and the two exposed injectives](notes/2026-12-05-132314-the-exposed-injectives-for-moving-linear-quantum-strips.md) · [The filtered socle deformations, contact criterion, endpoint injectives and reflection](notes/2026-12-05-124338-endomorphism-algebras-of-perturbed-point-strips.md)

Dependencies: 62.

### 215. Regular dimensions for the kernel of the action on a faithful projective

Status: proved/agent, with the specified Cartan data verified-computationally

Statement: For L split basic and Q right-projective faithful, form the two-copy algebra with crossings DL and ker(DQ⊗ₖQ→DL) and zero crossing products. If the rational Cartan radicals agree, a finite regular side requires dim End(Q)≤2 and, at dimension two, Q≅νQ. Independently of the radical hypothesis, when Q=tL≅D(Lt) is primitive the regular dimensions are both infinite for dim tLt>2, both zero for dim tLt=2 and L local, and both one in the remaining cases. Both sides are infinite for L=[ℚ,U;0,B], Q the new scalar projective and B the 27,649-dimensional input, whenever U is faithful projective and ν_B U is perfect.

Evidence: [The graded Cartan form and the scalar extension](notes/2026-12-05-133342-the-graded-cartan-comparison-for-a-faithful-action.md) · [The two-term evaluations, endomorphism rings and repeating syzygies](notes/2026-12-05-125857-regular-dimensions-for-the-kernel-of-the-action-on-a-faithful-projective-injective.md)

Dependencies: none.

### 216. The forty finite primitive injectives and the single infinite one at the scalar marked vertex

Status: proved/agent

Statement: The 27,649-dimensional rational scalar base has, on each side, forty primitive injectives of projective dimension one and a single injective of infinite projective dimension at the omitted label j. The sum of the forty corresponding projectives is faithful. An enlargement preserves left omission at j and gives a faithful primitive projective tL≅D(Lt) with dim tLt=2. For an algebra with an omitted left simple at j, no surjection onto the regular dual from a sum of D(iL)⊗ₖyL can have its kernel embedded on the left in copies of D(H) for H⊂jL. On the rational scalar base this obstruction also allows any right-perfect cokernel.

Evidence: [The primitive dimensions, faithful extensions and support of a possible kernel](notes/2026-12-05-125857-primitive-injective-dimensions-and-faithful-projectives-of-the-scalar-input.md)

Dependencies: none.

### 217. Left mutation at an exceptional object followed around its Serre orbit

Status: proved/agent

Statement: In a Hom-finite enhanced idempotent-complete triangulated category with finite total Hom and Serre autoequivalence S, let Q be exceptional over k and H an exact autoequivalence. For F=L_Q H, where L_Q is left mutation at Q, the eventual unit and counit tests agree. Their first positive exponent is the least n≥1 with SHⁿQ≅Q[d] for some d and RHom(HʲQ,Q)=0 for 1≤j<n. For the two-copy algebra of claim 215 with L of finite global dimension and Q a faithful scalar primitive projective, this decides both regular dimensions with H=S². On a linearly oriented path with m≥2 vertices and Q its faithful source projective, both dimensions are finite precisely for even m, with first double-crossing exponent m/2.

Evidence: [The adjunction, the Serre orbit and the directed line](notes/2026-12-05-133342-the-two-adjunction-tests-for-mutation-at-an-exceptional-object.md)

Dependencies: 59.

### 218. A simple omitted on the left with arbitrarily late first occurrence on the right

Status: proved/agent

Statement: The 816-dimensional rational ARC algebra Γ has an indecomposable self-orthogonal N₀ with Extⁱ(N₀,Γ)=0 for i>0 and infinite Gorenstein-projective dimension. For L_m=End_Γ(Γ⊕ΩᵐN₀)ᵒᵖ there is a unique nonprojective marked type j. Its left simple is absent from the entire left regular injective resolution. For one constant c≥0 independent of m, the first occurrence of its right simple in the injective coresolution of the original right projectives is exactly m+c. In the full right regular coresolution the first degree is between m−1 and m+c for m≥2. Marking any nonempty finite selection of syzygy heights gives two infinite regular dimensions and infinite right little finitistic dimension. For an interval of heights 0 through m with m≥1 the upper left simple is exceptional and has one-dimensional Ext into the projective at height one exactly in degrees m+2+2t for t≥0.

Evidence: [Finite selections and both interval endpoints](notes/2026-12-05-142502-marking-a-finite-selection-of-syzygies-and-their-boundary-simples.md) · [Restriction to the imperfect injective and the derived bidual of each syzygy](notes/2026-12-05-133717-a-one-sided-omitted-simple-and-its-first-occurrence-on-the-other-side.md)

Dependencies: none.

### 219. A reflexive exceptional simple with arbitrarily delayed opposite regular extensions

Status: proved/agent

Statement: For every H≥1 there is a split basic rational algebra with twelve simples and a nonprojective reflexive simple left module S whose ordinary regular dual is the corresponding right simple S′. Both simples have zero positive self-Ext. All positive regular Ext of S vanish, while those of S′ vanish through H and some later group is nonzero. A further iteration adds one primitive and four dimensions, shifts every positive opposite regular Ext degree up by one, and preserves the left vanishings. The ambient algebras have both regular dimensions infinite. For the original 816-dimensional module the singular endomorphism dg algebra is formal with graded algebra ℚ[η]/η² in degrees 0 and −1. Its positive Tor with its regular dual vanishes. In the associated tensor construction with either canonical or arbitrary balanced contraction, the right regular dimension is infinite. In the canonical scalar contraction the objects Y with Hom in sufficiently negative degrees from S vanishing in the singularity category are exactly the bounded objects induced from the old corner, up to singular isomorphism.

Evidence: [Induction and the two-vertex quotients](notes/2026-12-05-141818-singular-induction-and-two-vertex-quotients-at-the-exceptional-simple.md) · [The simple, its regular dual and iteration](notes/2026-12-05-135441-a-scalar-exceptional-simple-with-delayed-opposite-regular-extensions.md) · [The singular endomorphisms and the Tor comparison](notes/2026-12-05-135441-the-singular-endomorphisms-and-the-two-crossings.md) · [All balanced choices of multiplication](notes/2026-12-05-135441-all-pairings-with-the-regular-dual.md)

Dependencies: 218.

### 220. Enlargements of the 816-dimensional corner and markings by its original injectives

Status: proved/agent, with the integral lattice data verified-computationally

Statement: An ordinary algebra containing the 816-dimensional rational Γ as an idempotent corner with at most two additional primitive projective types has both regular dimensions infinite. In each orientation the old injective/projective lattice quotient is ℤ/4⊕ℤ/4⊕ℤ/2. Marking any subset of the eleven original right injectives together with the regular generator also gives two infinite sides. For a=Q_pp+C_pp+P_pe the 956-dimensional two-copy corner with diagonal Γ,aΓa and zero crossing products has equal full integral Cartan lattices, but the old injectives at P_ep on the right and Q_ep on the left have infinite projective dimension. For Γ^⊗m the same lattice method requires at least half the difference between 11ᵐ and the constant coefficient of (2z⁻²+z⁻¹+5+z+2z²)ᵐ additional types on either finite side.

Evidence: [The two integral lattices and both imperfect injectives](notes/2026-12-05-135718-the-number-of-new-projectives-required-by-the-816-dimensional-corner.md) · [Every marking by original injectives](notes/2026-12-05-135849-projective-resolutions-after-marking-any-of-the-eleven-original-injectives.md)

Dependencies: none.

### 221. Regular extension growth at a split semisimple stratifying quotient

Status: proved/agent

Statement: Let eCe=Γ be a corner of a split basic algebra with CeC stratifying and C/CeC a product of r copies of k. If every added eCq has bounded positive Ext into Γ and the left regular dimension of C is finite, the old high regular Ext dimensions in each projective column are nonnegative integral combinations of finitely many shifts of the r corresponding Tor dimension sequences. In particular the unbounded source–target support is a union of at most r Cartesian products. On the 816-dimensional rational Γ six independent limiting growth rows force r≥6. Even with unbounded upper Ext, an imperfect original right injective as a summand of a lower crossing forces the corresponding old projective to have infinite injective dimension over the enlargement. In any enlargement of Γ whose lower crossings restrict freely at the dual-number vertex Q_pp, an upper crossing containing the ARC witness or a syzygy thereof forces its new projective to have infinite injective dimension.

Evidence: [The old and new projective tests](notes/2026-12-05-141840-injective-crossings-and-the-new-injectives-at-a-dual-number-corner.md) · [The dimension comparison, terminal block and six source and target types](notes/2026-12-05-135849-six-regular-extension-growth-conditions-at-a-stratifying-quotient.md)

Dependencies: none.

### 222. A fully faithful endofunctor and dual perfection

Status: proved/agent

Statement: Over any field k, a GSC counterexample exists exactly when some proper enhanced idempotent-complete triangulated k-category with a silting generator admits a fully faithful enhanced exact endofunctor with proper essential image. On the localized ARC odd-cycle chart, every bounded object of finite total dimension whose thick closure contains its image under insertion has zero root cohomology. For an enhanced endofunctor T of per B, the stationary colimit gives such a strict image if the limit of the graded endomorphisms of TⁿB is finite and connective and each TⁿB lies outside thick(Tⁿ⁺¹B). The five-vertex lowering bimodule has infinite-dimensional colimit endomorphisms on a fixed raising module.

Evidence: [The shifted dual bimodule and the root obstruction](notes/2026-12-08-101726-a-fully-faithful-endofunctor-and-the-two-regular-duals.md) · [The stationary colimit and the hereditary test](notes/2026-12-08-105101-square-zero-realization-from-a-stationary-colimit.md) · [The raising summands](notes/2026-12-08-121738-the-persistent-raising-summands-in-the-colimit-of-the-five-vertex-bimodule.md) · [Right adjoints fixing a silting generator](notes/2026-12-08-125137-a-fully-faithful-left-adjoint-with-an-invariant-silting-generator-on-the-right.md) · [Hereditary ambient categories](notes/2026-12-08-125137-fully-faithful-endofunctors-of-proper-silting-subcategories-in-a-hereditary-derived-category.md) · [The ordinary signed successor](notes/2026-12-08-125137-the-secondary-euler-pairing-of-the-ordinary-signed-successor.md) · [The proper part of the polynomial arrow pair](notes/2026-12-08-134539-the-proper-category-of-two-polynomial-objects-with-one-arrow.md) · [The self-blowup and its infinite tails](notes/2026-12-08-134539-a-toric-self-blowup-and-exceptional-sheaves-on-infinite-tails.md) · [Line diagrams and projective helices](notes/2026-12-08-134539-insertion-in-a-line-diagram-and-a-graded-projective-helix.md) · [The proper root section](notes/2026-12-08-134539-the-root-links-and-compressed-doubling-operators-on-the-ordinary-signed-window.md) · [Uniform lifetimes and a stabilizing graph lift](notes/2026-12-08-134539-uniform-finite-lifetimes-and-a-stabilizing-lift-of-the-signed-successor.md) · [Derivative of the auxiliary weighted class](notes/2026-12-08-141659-the-signed-successor-on-the-entire-two-variable-auxiliary-product.md) · [Admissible quotients on the signed source](notes/2026-12-08-144409-admissible-quotients-of-the-signed-window-preserving-the-marked-objects.md)

Dependencies: 186.

### 223. A locally finite asymmetric algebra and the conductor in a finite singularity category

Status: proved/agent

Statement: Over every field there is a locally finite, residually finite-dimensional algebra of left regular injective dimension one and infinite right regular injective dimension, all of whose finite-dimensional quotients satisfy symmetry. Arbitrarily late right regular extensions are detected by one-dimensional simples. Over ℚ, the entire base of its skew square-zero presentation embeds in the degree-zero singular endomorphisms of one module over a forty-dimensional algebra. Double suspension realizes every finite-support crossing, and each single map from the twice-suspended module to the module vanishes on all but finitely many of the specified coordinates.

Evidence: [The conductor and its quotients](notes/2026-12-08-101726-a-locally-finite-conductor-and-its-finite-dimensional-quotients.md) · [The two syzygy sequences and the boundary crossing](notes/2026-12-08-101726-both-conductor-rays-in-the-singularity-category-of-a-forty-dimensional-algebra.md)

Dependencies: none.

### 224. Fully faithful functors on finite graded modules with cohomology of one parity

Status: proved/agent

Statement: Let A be locally finite, nonnegatively graded with A₀=kʳ and perfect right augmentation in finitely generated graded projectives. A fully faithful exact k-linear endofunctor of the derived category of graded right modules of finite total cohomology that commutes with the internal shift permutes the augmentation simples up to internal and cohomological shifts if all their images have cohomology in a common parity. With both augmentations perfect, finite total right regular Ext in a common homological parity gives one-dimensional simple regular duals up to shifts and finite total left regular Ext. Without a parity assumption, finite total right regular Ext also implies left finiteness if all but at most one simple label have distinct shifted simple duals. This last criterion also holds for internally positively graded connective dg algebras with split semisimple internal degree zero and perfect augmentations on both sides. For ordinary graded algebras with these two perfect augmentations, one finite total regular dual also forces the other to be finite whenever the latter has cohomology of a single parity for each fixed input simple, internal weight and output label.

Evidence: [The inverse Euler pairing and bounded powers](notes/2026-12-08-103024-fully-faithful-functors-on-finite-graded-modules-and-the-inverse-euler-matrix.md) · [The quotient with one remaining simple orbit](notes/2026-12-08-121738-regular-duals-matching-all-but-one-orbit-of-augmentation-simples.md) · [The reciprocal Euler matrices](notes/2026-12-08-131725-gorenstein-symmetry-for-the-quadratic-duals-of-directed-square-complexes.md)

Dependencies: none.

### 225. Regular dimensions of split and nonsplit extensions at a character of infinite grade

Status: proved/agent

Statement: Let B be split basic, S its right character with zero regular Ext in all degrees, J its character ideal, and U a nonzero finite left module. The split extension by U⊗S has finite left regular dimension precisely when J and U have finite left injective dimension, RHom(U,U)=k, and RHom(U,B)=0. For an exceptional S, a finite-injective-dimension left module I surjecting onto J with kernel U defines a square-zero lift. Its left regular dimension is finite precisely when the inclusion generates RHom(U,I)=k, and then equals id I. For B=End_R(R⊕M) with R Iwanaga–Gorenstein and M a nonprojective scalar module satisfying Extⁱ(M,M⊕R)=0 for i>0, the character ideal at M always has infinite left injective dimension. Over the 27,649-dimensional rational algebra with a polynomial omitted character S, every square-zero extension by U⊗S has both regular dimensions infinite, for arbitrary U and arbitrary extension class.

Evidence: [The split coefficient and the 205-dimensional ARC input](notes/2026-12-08-105101-split-character-extensions-and-the-two-regular-dimensions.md) · [The nonsplit lift and a rational Frobenius example of dimension 828](notes/2026-12-08-105101-lifting-a-character-ideal-and-the-828-dimensional-frobenius-algebra.md) · [The singular Serre translate over a Gorenstein base](notes/2026-12-08-105101-the-serre-translate-of-an-exceptional-singular-object.md) · [The lift on the original corner](notes/2026-12-08-111828-the-character-lift-on-its-original-corner-and-the-second-nakayama-translate.md) · [All coefficients at the polynomial character](notes/2026-12-08-111828-square-zero-extensions-supported-on-the-polynomial-character.md)

Dependencies: none.

### 226. Both regular injective dimensions from the links of a finite directed cube complex

Status: proved/agent

Statement: Let X be a finite nonpositively curved cube complex with parallel edges of each square coherently oriented. The finite-dimensional quadratic dual of its positive path category has one basis vector per cube. Its left regular injective dimension is the maximum of h(W)+q(W)+1 over outgoing cube faces with nonzero reduced cohomology of their links in the ascending vertex link. Here q is the top degree of that reduced cohomology and h is the maximum length, possibly infinite, of a descending path from the top of the cube avoiding its hyperplanes in the universal cover. A directed graph on the finitely many cubes computes h by cycle reachability and longest paths. Reversing orientations gives the right regular dimension. Over any field, finiteness on either side implies finiteness on both. It forces the incoming and outgoing links within each nontrivial strongly connected component to be simplices, with O((n+1)^d) paths modulo squares of length n there, for d=dim X. If the fundamental group is residually torsion-free nilpotent and one side is finite, every opposite face W with nonzero reduced integer Euler characteristic of its link has sector length at most (r−1)d+|W|, for r vertices and dimension d. The same conclusion uses r from a finite cover with that group property.

Evidence: [Symmetry and growth in all dimensions](notes/2026-12-12-070424-gorenstein-symmetry-for-directed-nonpositively-curved-cube-complexes.md) · [The two cube resolutions, the link groups and the finite graph](notes/2026-12-08-111828-regular-injective-dimensions-and-links-of-directed-cubes.md) · [Commutation of periodic paths and the central algebra](notes/2026-12-08-114710-periodic-directed-paths-on-virtually-special-cubical-homology-manifolds.md) · [Transport in dimension two](notes/2026-12-08-131725-gorenstein-symmetry-for-the-quadratic-duals-of-directed-square-complexes.md) · [The universal-cover endpoint bound and contractible fibres](notes/2026-12-08-134539-opposite-regular-euler-series-at-individual-lifted-cubical-endpoints.md)

Dependencies: 198.

### 227. Silting generators and fully faithful functors on graded zigzag algebras

Status: proved/agent

Statement: For a connected finite loopless zigzag over F₂ with socle degree L≤0, a silting generator exists exactly when each simple directed cycle without immediate backtracking has degree sum strictly less than its length, including length-two cycles on distinct parallel edges. For a tuple of lifted twists with the same graded zigzag Hom algebra, an injective induced map on the free fundamental group gives formality. Proper image of this group map would then give a fully faithful endofunctor with proper image. On every connected loopless graph of free rank at least two, an injective group map from such a tuple is an automorphism with an inner power, and the changes of path length and Euler signs along cycles are trivial after a power of the substitution. A noninjective map forces the graded Euler determinant of the output on scalar characters to vanish identically. An explicit six-object configuration over F₂ with trivial group map and the correct graded Hom algebra has a nonzero triple Massey product and generates the perfect category of the ordinary four-leaf star zigzag. There is a strict fully faithful functor between the cyclic doubles associated with the two ribbon orders on a theta graph in the ordinary base grading. A pair of zero-product cycles rules out silting on this source in every specified regrading and finite sheet cover.

Evidence: [The cycle inequality, covering category and homogeneous formality](notes/2026-12-08-114710-silting-and-formality-for-graded-zigzag-configurations.md) · [Finite covers and the full cycle lattice](notes/2026-12-12-073407-finite-covers-and-the-graded-euler-determinant-of-a-zigzag.md) · [The Hermitian incidence form](notes/2026-12-08-114710-unitary-local-systems-on-subdivided-graphs-and-the-graded-euler-form.md) · [Winding, first homology and the path-length test](notes/2026-12-08-121738-winding-numbers-and-preservation-of-path-length-in-graded-zigzags.md) · [The six objects and their triple product](notes/2026-12-08-114710-a-ternary-massey-product-on-the-six-vertex-zigzag.md) · [The formal three-object inclusion](notes/2026-12-08-170451-a-strict-fully-faithful-inclusion-between-two-graded-theta-graph-algebras.md) · [The zero-product cyclic words](notes/2026-12-08-170451-negative-hochschild-homology-of-a-covered-cycle-of-zero-products.md)

Dependencies: 222.

### 228. Total graded regular extensions of skew polynomial algebras

Status: proved/agent

Statement: Let R be locally finite nonnegatively graded with R₀=kʳ and both augmentations perfect in finitely generated graded projectives. For a unital graded endomorphism σ and a positive-degree variable t, R[t;σ] has finite total right regular Ext exactly when σ is an automorphism and R has that finiteness. Left finiteness descends to R and also forces σ invertible if R has finite total right regular Ext. With σ the augmentation and a positive σ-derivation δ vanishing on R₀, R[t;σ,δ] has infinite total right regular Ext if R₊≠0 and Ext¹_R(R₀,R) vanishes in high internal degrees on the right. Its left regular Ext is infinite if R is infinite-dimensional with finite total left regular Ext.

Evidence: [The two skew-polynomial tests and the derivation at the augmentation](notes/2026-12-08-114710-regular-ext-of-graded-skew-polynomial-algebras-and-reset-derivations.md) · [Tensor correspondences and their edge Hilbert series](notes/2026-12-08-125137-a-cycle-test-for-flat-graded-tensor-correspondences.md)

Dependencies: 202.

### 229. Gorenstein symmetry at a semisimple stratifying quotient

Status: proved/agent

Statement: Over any field, let e be an idempotent of a finite-dimensional algebra A. If eAe is Iwanaga–Gorenstein, A/AeA is semisimple, and multiplication Ae⊗ᴸ_(eAe)eA→AeA is a quasi-isomorphism, then A satisfies Gorenstein symmetry. There is no perfection assumption on either adjacent eAe-module.

Evidence: [The old injectives, the two perfect quotients and deletion of perfect columns](notes/2026-12-08-121738-gorenstein-symmetry-at-a-semisimple-stratifying-quotient.md)

Dependencies: none.

### 230. The two regular duals of a pullback from a symmetric algebra

Status: proved/agent

Statement: Let E→Z be a stratifying quotient of a finite-dimensional symmetric algebra with fixed symmetrizing form, U→Z any map of finite-dimensional algebras, and K=cone(U→Z). In the pullback B=E×_Z U the cone of B→DB is the inflated complex M=cone(DK→DZ→Z→K), where DZ→Z is induced by the form on E. Its right B-perfection is equivalent to M being right U-perfect and M⊗ᴸ_U Z being E-perfect by inflation. The opposite test is the left-handed version. If the image of DZ→Z is radical, E-perfection in these tests is equivalent to vanishing. Vanishing of DZ→Z forces the map U→Z to be a one-sided split surjection whenever the corresponding regular dimension of B is finite. The tensor square of the rational symmetric scalar ARC quotient supplies a nonzero two-dimensional radical image. If the noninherited simple Z-modules restrict semisimply to U, any asymmetry already occurs on the corner of U obtained by retaining the simple labels omitted by those restrictions. This descent also holds for every f when the trace image is radical. For a module X over a symmetric K with stable endomorphism algebra k, End_K(K⊕X) admits such a symmetric stratifying cover given a nonprojective scalar homological quotient of a split basic symmetric algebra. Over ℚ there is a nonsplit restricted simple for which the comparison is perfect on exactly one side and its remaining derived tensor is nonzero. A second nonsplit rational mark of dimension three passes the tensor test on exactly one side, where its comparison is imperfect. For a single stable-brick boundary with finite projective dimension on the tensor-vanishing side, any asymmetry descends to U. When a marked action retains the entire old block as a separate summand, for a connected stable marking algebra as in the construction only the full boundary and the diagonal product can have a finite regular side; both pullbacks are symmetric. For a directed stable endomorphism algebra, a symmetric stratifying cover exists also in the presence of nonzero projective-factor maps in either direction, given such a cover of the directed quotient with zero induced trace and no inherited primitive.

Evidence: [The comparison complex, tensor test, and two socle lines](notes/2026-12-08-121738-the-trace-map-and-regular-duals-in-a-pullback-from-a-symmetric-algebra.md) · [The inherited projectives, semisimple restrictions and corner descent](notes/2026-12-08-125137-inherited-projectives-and-smaller-corners-in-symmetric-pullbacks.md) · [Stable brick centralizers](notes/2026-12-08-131725-a-symmetric-homological-cover-of-the-centralizer-of-a-stable-brick.md) · The nonsplit marked restriction · [Polynomial self-extensions of the nonsplit fork](notes/2026-12-08-134539-a-three-dimensional-nonsplit-mark-passing-only-the-left-tensor-test.md) · [The Serre image of the perfect mark](notes/2026-12-08-134539-finite-projective-dimension-of-a-restricted-stable-brick-mark.md) · [Retention of the entire old summand](notes/2026-12-08-141659-keeping-the-entire-old-block-in-a-marked-centralizer.md) · [Interacting stable marks and a symmetric cover](notes/2026-12-08-141659-symmetric-covers-and-mixed-blocks-for-a-connected-stable-endomorphism-algebra.md) · [Split lifts of passing comparisons and the two inherited columns](notes/2026-12-08-154230-split-lifts-of-a-passing-marked-comparison-and-the-two-old-columns-of-the-polynomial-fork.md) · [The directed cover](notes/2026-12-08-163813-symmetric-stratifying-covers-of-directed-stable-endomorphism-algebras.md) · [The three consecutive syzygies](notes/2026-12-08-163813-the-fifteen-dimensional-marked-corner-of-three-successive-syzygies.md)

Dependencies: none.

### 231. A polynomial self-extension test for pullbacks from centralizers of truncated polynomial modules

Status: proved/agent

Statement: Given a nonprojective scalar homological quotient of a finite-dimensional split basic symmetric algebra, each centralizer of a linear operator with Jordan form consisting of blocks of sizes m and 1, m≥2, is a homological quotient of another symmetric algebra. For a commuting U-action set H=ker(t)/im(tᵐ⁻¹). If H has zero entire left regular dual, the tensor vanishing needed for finite left regular dimension of the pullback holds exactly when its self-Ext is polynomial on the two-extension from tᵐ⁻¹:W/tW→ker(t). Finiteness also requires right U-perfection of the comparison complex. For every m≥2 the designated class cannot freely generate the self-Ext of any enhanced exact image of the marked simple. In particular the tensor test always fails when H has zero entire regular dual.

Evidence: [The symmetric algebra, its comparison and the Yoneda class](notes/2026-12-08-125137-a-symmetric-homological-cover-of-a-centralizer-and-its-polynomial-test.md) · [Torsion after inverting the two-extension](notes/2026-12-08-131725-torsion-in-the-singularity-category-of-a-truncated-polynomial-centralizer.md)

Dependencies: 230.

### 232. A finite regular side for a square-zero extension by the dual of an algebra map target

Status: proved/agent

Statement: For any map f:A→R of finite-dimensional algebras over any field, the split extension A⋉DR has two infinite regular injective dimensions unless f is a projection onto a block factor. For a projection A=R×A′, it is T(R)×A′. The same criterion for dual perfection holds with DR in any nonpositive cohomological degree. For the doubled split symmetric stratifying cover of R with zero induced trace, likewise a pullback along f has a finite regular side only when f is a block projection.

Evidence: [The relative bar resolution, the direct factor and the doubled cover](notes/2026-12-08-134539-a-square-zero-extension-by-the-dual-of-an-algebra-map-target.md)

Dependencies: none.

### 233. Deleting a vertex from a directed distance algebra through its tiled order

Status: proved/agent

Statement: A counterexample given by a finite integer quasimetric d with positive finite off-diagonal distances descends at every point x to an explicit ordinary counterexample on one fewer vertex, with the same finite side. Its (i,j) component is the quotient of the degree-d(i,j) principal ideal in k[t] by the degree-d(i,x)+d(x,j) ideal, with matrix multiplication. For the distance algebra the individual injective Betti multiplicities on each side are the reduced Betti numbers of explicit finite subposets of its periodic distance poset. A gap of max d consecutive internal degrees in all these Betti numbers for a row above its starting degrees certifies finite projective dimension of that row.

Evidence: [The order, the stratifying quotient and bar resolution](notes/2026-12-08-141659-a-smaller-algebra-and-the-individual-betti-numbers-of-a-directed-distance-algebra.md)

Dependencies: none.

### 234. A proper dg algebra whose dual is perfect on exactly one side

Status: proved/agent

Statement: Over every field there is a finitely generated proper enhanced category whose right Serre functor exists and has proper essential image. Equivalently a proper dg algebra has exactly one perfect regular dual. This realization has infinite-dimensional HH₋₁, and therefore admits no silting generator. It does not settle the ordinary Gorenstein symmetry conjecture. An explicit finite connective specialization of every finite signed model preserves the nonperfect side. With consecutive Serre translates shifted by −1, only the terminal duals still need a perfection proof. A strict right Serre example can be generated by one exceptional object and its Serre translate. A directed connective specialization makes all nonterminal duals shifted projectives, but one entire segment alone has two infinite sides. The strict example also has a presentation with positive cohomology only in degree one. A periodic ordinary marked algebra detects the remaining connective test. For the eight primary cones of the 651-dimensional window, separating all the crossing maps into nonpositive degrees gives two infinite sides. At period two, the fourteen arrow marks give two infinite ordinary sides for every choice of shifts and every outer graph lift, by a rational rank bound at the quadratic mark. After linearizing the quadratic pencil and marking its translates on four layers, binary and ternary products generate every graph-free positive degree-one boundary coefficient. The ordinary total cohomology algebra of every finite generator of the strict example has infinite right regular dimension. A formal proper dg example with asymmetric dual perfection would resolve ordinary GSC. For an ordinary rational compactification of dimension 43,241 with a Serre-invariant primary kernel, both period-two identity phases make the graph coefficient dual perfect on each side over the graph-free part. The residual evaluation and its tensor powers remain open. For any proposed ordinary cohomology model there is a finite-arity trace-pairing test for each Serre row. On source-only boundary marks, a single return kernel over the old smooth algebra computes every ordinary graph transfer. Even after tensoring with any nonzero proper enhanced category, including a phantom, neither this example nor its compact localization kernel can be an enhanced retract of a proper category with a silting generator.

Evidence: [Traces with coefficients and tensor factors](notes/2026-12-12-085325-traces-with-coefficients-after-tensoring-the-strict-category-with-a-phantom.md) · [The arrow category, the four tests and the strict localization](notes/2026-12-08-144409-one-perfect-dual-of-a-proper-dg-algebra-from-the-signed-localization.md) · [The root traces, the localization sequence and the retract](notes/2026-12-08-144409-infinite-negative-hochschild-homology-on-the-signed-serre-subcategory.md) · [Specialization, shearing and the terminal-row test](notes/2026-12-08-151322-a-connective-specialization-preserving-the-infinite-regular-side.md) · [Two different bimodules on the marked ray](notes/2026-12-08-151322-regular-and-crossed-edges-between-the-marks-of-the-signed-ray.md) · [An exceptional object and its successor](notes/2026-12-08-154230-a-strict-right-serre-functor-on-a-category-generated-by-two-exceptional-objects.md) · [Directed filtrations and terminal mutations](notes/2026-12-08-154230-a-directed-specialization-with-one-remaining-dual-for-each-serre-segment.md) · [The amplitude-one presentation](notes/2026-12-08-161101-a-strict-serre-example-with-positive-cohomology-only-in-degree-one.md) · [A cycle of exceptional generators](notes/2026-12-08-161101-a-directed-cycle-of-exceptional-generators-for-the-strict-serre-example.md) · [The ordinary periodic realization](notes/2026-12-08-161101-a-periodic-ordinary-realization-of-the-connective-dual-test.md) · [The 64 primary-cone pairs](notes/2026-12-08-161101-the-eight-primary-cones-and-their-repeated-scalar-extensions.md) · [The cubic products for all parities](notes/2026-12-08-163813-nine-scalar-extensions-survive-the-cubic-products-at-every-parity.md) · [Translated pencils and the four-layer fibre](notes/2026-12-08-170451-translated-linear-primary-pencils-generate-the-positive-boundary-classes.md) · [Field-uniform construction and ordinary cohomology](notes/2026-12-08-173137-a-proper-dg-algebra-with-one-perfect-dual-over-every-field-and-its-ordinary-cohomology.md) · [The graded Calabi–Yau window](notes/2026-12-08-173137-a-calabi-yau-compactification-of-the-strict-affine-chart-with-serre-stable-boundary.md) · [The ordinary rational compactification](notes/2026-12-08-173137-an-ordinary-compactification-of-dimension-43241-with-invariant-primary-kernel.md) · [Perfection of the graph coefficient dual](notes/2026-12-08-173137-the-dual-of-the-first-graph-coefficient-is-perfect-in-both-period-two-residues.md) · [Finite-arity trace comparison](notes/2026-12-08-175025-testing-ordinary-dual-perfection-by-finitely-many-higher-products-on-a-serre-row.md) · [The return kernel over the old algebra](notes/2026-12-08-175025-a-single-return-kernel-over-the-old-corner-for-all-ordinary-graph-transfers.md)

Dependencies: none.

### 235. Regular dimensions for an extension by a semisimple matrix quotient

Status: proved/agent

Statement: For an inclusion A⊂B in a finite product of split matrix algebras, put X=A^⊥ under the trace pairing. Finiteness of each regular dimension of A⋉(B/A) is equivalent to a one-sided perfection condition on X and a finite support-and-cycle test using the derived multiplications of B over A. If B is a single matrix algebra and the inclusion is not a homological epimorphism, the finite-left criterion is exactly right perfection of X and invertibility of A→RHom_{right A}(X,X). The dimension then equals pd(X_A). Opposite actions give the finite-right criterion. All such extensions over an Iwanaga–Gorenstein base satisfy symmetry. In a finite-left example every imperfect mark is supported on the labels of imperfect right injectives, and the injectives have prescribed multiplicities of the marks in the singularity category.

Evidence: [The layer recurrence, trace pairing and injective approximations](notes/2026-12-08-144409-extensions-by-the-quotient-of-a-product-of-matrix-algebras.md) · [The Gorenstein base, singular supports and exceptional marks](notes/2026-12-08-151322-matrix-quotients-over-gorenstein-bases-and-the-support-of-imperfect-marks.md)

Dependencies: none.

### 236. A simple of infinite grade and its two-periodic opposite over the same algebra

Status: proved/agent

Statement: Over every field there is a finite-dimensional ordinary algebra with a right simple of infinite grade and polynomial self-extensions on one generator of degree two whose opposite left simple is two-periodic Gorenstein-projective. Unitizing the balanced square of its augmentation ideal gives a right scalar ARC module with infinite projective dimension and injective dimension exactly one. On a polynomial input the balanced square embeds the original perfect category fully faithfully in the bounded derived category, replacing one projective by its opposite extension, and its derived tensor square is itself. For the rational 39,737-dimensional input the final unitized algebra has infinite regular dimension on both sides. Over every field the scalar can have any prescribed positive injective dimension. A second construction over ℚ realizes unbounded finite injective dimensions of self-orthogonal modules of infinite projective dimension over a fixed centralizer.

Evidence: [The substitution, both complete resolutions and the scalar of injective dimension one](notes/2026-12-08-154230-a-polynomial-simple-with-two-periodic-opposite-and-a-scalar-of-injective-dimension-one.md) · [The two dimensions in the rational construction](notes/2026-12-08-161101-a-square-zero-extension-tested-on-one-prescribed-injective.md) · [Tensor powers over any field](notes/2026-12-08-170451-a-scalar-of-prescribed-injective-dimension-over-every-field.md) · [The fixed centralizer and its syzygies](notes/2026-12-08-170451-finite-injective-dimensions-along-the-syzygies-of-a-rigid-brick.md)

Dependencies: none.

### 237. A rank-one coefficient tested on one prescribed injective

Status: proved/agent

Statement: Let pAp=k and W be a nonzero right A-module. The extension A⋉D(Ap⊗ₖW) has finite right regular dimension exactly when the cone C of the right representation A→Endₖ(W) has finite right injective dimension and either RHom_A(D(Ap),C)=0 or W has finite right injective dimension with RHom_A(D(Ap),W)=0. Infinite right projective dimension of W forces infinite left regular dimension of the extension. Attaching a projective-injective vertex to an exceptional module gives a second one-sided test using its representation cone.

Evidence: [The two possible nonzero transfers](notes/2026-12-08-161101-a-square-zero-extension-tested-on-one-prescribed-injective.md) · [The projective-injective attachment](notes/2026-12-08-161101-a-projective-injective-attachment-at-an-exceptional-module.md)

Dependencies: 2.

### 238. Simple multiplicities in a strict localization of a connective chart

Status: proved/agent

Statement: For a locally finite connective dg chart with finite-dimensional split degree-zero cohomology, let a fully faithful exact endofunctor preserve objects of finite total cohomology. If the essential image is local for a further localization with nonzero compact kernel, the total-cohomology simple multiplicity matrix has exponentially growing powers. A functor preserving a complete flag by the simple labels also cannot give such a localization. On a k-linear triangulated category with a bounded t-structure, a finite-dimensional algebra module heart and finite-dimensional maps in each shift between simples, every fully faithful k-linear triangulated endofunctor preserving the heart is an equivalence if either the simple maps vanish above degree two or the ordinary global dimension of the heart is at most two. This holds for every rank, including singular multiplicity matrices. If simple maps vanish above degree three, every successor-closed submatrix of spectral radius μ>1 also has eigenvalue μ⁻¹, excluding expansion with rank one. Over a finite-dimensional algebra of global dimension at most two, every fully faithful exact k-linear endofunctor of finite modules inducing isomorphisms on first extensions is an equivalence if ordinary second extensions between iterated simple images remain bounded in dimension.

Evidence: [Growth, flags and the homogeneous special fibre](notes/2026-12-08-163813-simple-multiplicities-in-a-fully-faithful-functor-on-a-connective-chart.md) · [Ordinary second extensions and the inverse Euler matrix](notes/2026-12-12-103034-fully-faithful-functors-preserving-a-directed-heart-with-at-most-five-simples.md) · [Fixed quotients of projectives and the stabilized image](notes/2026-12-12-104357-fully-faithful-functors-preserving-a-module-heart-in-extension-degrees-at-most-two.md) · [The degree-three inequality](notes/2026-12-12-140700-a-reciprocal-eigenvalue-for-a-fully-faithful-action-in-three-extension-degrees.md)

Dependencies: none.

### 239. Finitistic dimensions and the two missing primitive Serre duals

Status: proved/agent

Statement: If a full subcategory of Dᵇ(mod A) contains per A and admits a left Serre dual for A, its cohomological supremum bounds the little right finitistic projective dimension of A. The dual bound holds on subcategories containing thick(DA). For the fixed centralizer of a positive-self-orthogonal stable brick over a symmetric algebra, adjoining any single indicated syzygy to the regular generator gives an ordinary endomorphism algebra with exactly one primitive obstruction on each side. They occur at different labels. Deleting any subset of the first syzygy arrows on a finite interval leaves infinite dimensions at its two opposite endpoints. A deletion repairs its indicated interior injective to projective dimension one.

Evidence: [The bounds and the exact primitive profile](notes/2026-12-08-170451-finitistic-dimensions-detect-two-different-missing-primitive-serre-duals.md) · [The interior projective presentation and both endpoints](notes/2026-12-08-175025-deleting-consecutive-syzygy-maps-repairs-interior-injectives-and-leaves-both-endpoints.md)

Dependencies: 236.

### 240. An idempotent corner from a supported injective coresolution

Status: proved/agent

Statement: Let R be finite dimensional and let P_e and P_f be right projective frames with P_e isomorphic to the Nakayama image of P_f. If P_f has a finite injective coresolution in the additive closure of the Nakayama image of P_e, and this latter image is not R-perfect, the corner on e and f has finite right and infinite left regular injective dimension. More generally, a positive power of the ambient inverse Nakayama functor preserving the perfect subcategory generated by P_e, with all intermediate iterates defined, suffices for the existence of an ordinary counterexample if the Nakayama image of P_e is imperfect. The stable-brick centralizer tested here fails the required perfection at the second transfer. For more general central incidence presentations over a commutative local Frobenius base, a nonzero first transfer in a passing construction with the imperfect quotient already forces the incidence algebra itself to be asymmetric. Central truncated-polynomial frames also satisfy rank and length constraints at every label. In the remaining simultaneous-vanishing case the trace-orthogonal matrix space must give a surjective evaluation. In particular a coisotropic incidence algebra with the indicated marked frame fails.

Evidence: [The supported coresolution and the corner](notes/2026-12-08-173137-a-corner-with-a-strict-left-serre-functor-from-a-supported-injective-coresolution.md) · [Evaluation at a frame](notes/2026-12-08-173137-evaluation-at-an-idempotent-frame-and-the-next-regular-dual-test.md) · [The two-sided incidence map and its first transfers](notes/2026-12-08-175025-the-transfer-and-modular-obstructions-for-a-two-sided-incidence-map.md)

Dependencies: 222, 237.

### 241. A strict inclusion for graded trivial extensions of cyclic Nakayama algebras

Status: proved/agent

Statement: Over F₂ the shifted trivial extension of the length-three truncation of the oriented three-cycle with primary degree sum one embeds on perfect categories, fully faithfully and with proper essential image, in the corresponding five-cycle extension with primary degree sum equal to the duality degree d. For d≤0 both categories admit silting generators. The inclusion lifts to every finite cyclic cover. For a returning six-label tuple with the prescribed auxiliary grading, the graded determinant is zero or a signed Laurent monomial. A zero determinant forces the two y-cycles to have zero auxiliary weight. Over F₂ at duality degree −4 all 1,431 contracted triples of the specified word forms through five differential edges have a nonzero identity Massey product.

Evidence: [A fifteen-dimensional ordinary host and three generating complexes](notes/2026-12-08-173137-a-strict-fully-faithful-transfer-between-two-truncated-cyclic-nakayama-doubles.md) · [The winding alternatives and contracted triples](notes/2026-12-08-175025-the-laurent-determinant-and-contracted-massey-triples-on-six-cyclic-labels.md)

Dependencies: none.

### 242. A single-divisor compact graph and the first tensor of its regular-dual error

Status: proved/agent

Statement: The sum of the two window indices carries the compact graph on the polynomially stabilized shrinking chart to a compactification with a single divisor at infinity, with both affine comparisons and the actual counit. Ramification separates the normal coefficient into a cyclic sequence of invertible boundary bimodules. Its shifted wrap has right-perfect dual. A nonzero first tensor of the evaluation error with this wrap survives every further power. Thus one-sided perfection requires only right-perfection of that error and its annihilation by the first tensor. For every placement of the returning graph sector at least one first tensor is nonzero, so the separated construction has both regular dimensions infinite. The ordinary total cohomology algebra on the common consecutive boundary-window marking also has two infinite regular dimensions. Its ungraded seam coefficient is conservative by the signed window Cartan matrix and the overlap of consecutive twist windows.

Evidence: [The compact graph with a single divisor](notes/2026-12-08-175025-one-divisor-compactification-of-the-polynomially-stabilized-graph.md) · [Ramification, the invertible bar summand and the surviving rows](notes/2026-12-08-175025-ramifying-the-single-divisor-reduces-the-dual-test-to-one-tensor.md) · [The nonzero row at every placement](notes/2026-12-08-175606-the-returning-sector-obstructs-every-rotation-of-the-ramified-regular-dual.md) · [The ungraded normal coefficient](notes/2026-12-08-175606-the-ordinary-cohomology-of-the-common-ramified-boundary-window-has-two-infinite-sides.md)

Dependencies: 234.

### 243. The generation time of the image of a right Serre functor

Status: proved/agent

Statement: On any idempotent-complete triangulated k-category with finite total graded Hom spaces, for any fixed G the supremum of the levels relative to G on the image of a right Serre functor equals the supremum in the whole category. A right Serre functor with proper essential image cannot factor through any strongly generated triangulated category. For perfect right complexes of a nonzero finite-dimensional algebra A with DA right-perfect, the supremum on the bounded injective complexes relative to A is 1+gl.dim A. On the field-uniform torus-character example of claim 234 and its successive exceptional scalar enlargements, every nonzero polynomial in the Serre action has infinite rank on HH₋₁. No positive Serre power factors by enhanced functors through a category with finite-dimensional HH₋₁. The action cannot decompose as a direct sum of finite-dimensional operators, so no perfect generator of these examples has formal derived endomorphism algebra.

Evidence: [Ghosts, coghosts and truncated resolutions](notes/2026-12-12-073000-the-generation-time-of-the-image-of-a-right-serre-functor.md) · [Insertion on traces and the arrow triangles](notes/2026-12-12-080327-the-action-of-all-serre-powers-on-negative-hochschild-homology.md)

Dependencies: 234.

### 244. The injective class at a sink with hereditary complement

Status: proved/agent

Statement: Over an algebraically closed field, delete a sink of a finite-dimensional bound quiver algebra and suppose the remainder is hereditary. Every exceptional complex on the class of the sink injective with one-dimensional total sink cohomology belongs to a full exceptional sequence. On three vertices over any field every exceptional triple containing such an object is full. Hence a fully faithful endofunctor there acting as Serre on classes and taking the simple projective at that sink to a shifted module is an equivalence.

Evidence: [Rigid kernels and the exceptional sequence in their perpendicular](notes/2026-12-12-084317-the-injective-class-at-a-sink-with-hereditary-complement.md)

Dependencies: self-orthogonal-pathologies:63.

### 245. A proper wide copy of the whole module category

Status: proved/agent

Statement: Over any field some split directed algebra of global dimension two on three vertices has a fully faithful exact linear endofunctor of its finite module category with proper image given by inverting two arrows. It induces isomorphisms on first extensions. All three simple images have the same positive dimension at every vertex, and ordinary second extensions between the iterated simple images grow exponentially. On a longer line with one extra source there is a single split directed algebra with a proper exact fully faithful endofunctor preserving all first extensions and inducing isomorphisms on second extensions between simples through every iteration. For any fixed pair of finite modules the second extensions between their iterated images are bounded in dimension. Its simple multiplicity matrix is strictly positive and again has rank one. For every r≥10, a split directed algebra on r labels can instead realize any r by r matrix with integral entries between N and 1.1N, N≥10, including unimodular examples, by a proper wide self-embedding preserving first extensions. In this construction the second self-extensions of every iterated nonzero image grow exponentially. There are also examples over every field simultaneously having a positive unimodular matrix of arbitrarily large spectral radius, isomorphisms on first extensions and on second extensions between simples under every iterate, and bounded second extensions along the iterates of each fixed pair.

Evidence: [Matrix units, arrays of arrows and the four control matrices](notes/2026-12-12-112521-a-proper-wide-copy-of-an-entire-three-vertex-module-category.md) · [Assignments to relations and a uniform change of presentation](notes/2026-12-12-114347-preserving-second-extensions-of-simples-through-arbitrarily-many-iterations.md) · [Control by a source and the dependence spaces of all intervals](notes/2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md) · [Simultaneous evaluation on two paths](notes/2026-12-12-152133-a-proper-wide-self-embedding-with-a-positive-unimodular-multiplicity-matrix.md) · [Extra coordinates and the two outside parts](notes/2026-12-12-153914-unimodular-expansion-preserving-second-extensions-of-simples-under-every-iterate.md)

Dependencies: none.

### 246. Forward extensions and unimodularity for the compact graph method

Status: proved/agent

Statement: In a dg-enhanced category with finite total maps, a bounded finite-length heart with finitely many scalar simples and directed first extensions cannot admit a heart-preserving fully faithful triangulated endofunctor with an expanding rank-one multiplicity matrix unless the forward alternating tail from degree four is positive on the vector of row sums. In particular 5-Calabi–Yau is excluded. Independently, suppose π ⊣ j is a compact-preserving localization onto a locally finite connective chart with finite-dimensional split H⁰ and π is onto on compact classes. For compact-preserving ambient G₀ᴸ ⊣ G₀ ⊣ F₀ with F₀ j≅j f and invertible counit G₀ F₀ j→j, the induced action of f on finite-total classes, if defined, must be unimodular.

Evidence: [The filtered mapping complex and the two compact comparisons](notes/2026-12-12-144358-forward-extension-counts-and-the-unimodular-class-test-for-a-compact-graph.md)

Dependencies: none.

### 247. A unimodular matrix of pairwise orthogonal exceptional modules

Status: proved/agent

Statement: For r≥11 and a unimodular integer matrix T of size r with entries in [N,1.1N] for N≥2, over any field there is a smooth locally finite connective dg algebra with split directed finite-dimensional H⁰ on r labels, having exceptional modules with dimension columns T, orthogonal to one another in every degree. The localization to the r scalar labels is an isomorphism on compact classes and has nonzero compact kernel. Such T exist for arbitrarily large N.

Evidence: [The last extensions and the two endpoint complexes](notes/2026-12-12-150008-orthogonal-exceptional-modules-with-arbitrarily-large-unimodular-dimension-matrix.md)

Dependencies: none.

### 248. An invariant two-term complex with expanding multiplicities

Status: proved/agent

Statement: Over any field an exact linear endofunctor of the 17-Kronecker module category with rows (1,1) and (4,5) on multiplicities preserves up to natural chain homotopy equivalence a two-term complex Homₖ(X₁,Y₀)² → Homₖ(X₀,Y₁)² whose differential uses precomposition and postcomposition by the arrows. The corresponding extra generators in degrees −1 and −2 reproduce their own differential after matrix substitution and elementary contractible cancellations.

Evidence: [The two matrix arrangements and Schur complement](notes/2026-12-12-160500-a-two-term-complex-preserved-by-an-expanding-kronecker-substitution.md)

Dependencies: none.

### 249. A transfer from relation assignments to a degree-three dg comparison

Status: proved/agent

Statement: For a split directed algebra and an exact fully faithful module endofunctor with positive multiplicities preserving first extensions, assume the indicated partial relation assignments compute second extensions of simples and admit the normalized pullback at the regular and dual regular modules. Then a submodule J of the degree-two cycles in the start of the diagonal resolution induces onto J plus the full extra projective part of the substituted cycles, for a suitable choice of comparison. For the splitting one may instead replace the simple-pair hypothesis by injectivity on raw assignments modulo variations at A,DA, automatic for the displayed free-quiver embedding with individually readable relation symbols. A two-term quasi-isomorphism with the indicated projection on cycles suffices to lift the action to a fully faithful functor on the derived category of a smooth connective dg algebra with this heart and no maps between simples above degree three.

Evidence: [Stabilizing the identities, splitting the projectives and the lift](notes/2026-12-12-162238-from-assignments-on-relations-to-a-two-term-comparison-in-degree-three.md) · [An alternative via representations of the free quiver](notes/2026-12-12-175053-a-free-quiver-argument-replaces-all-simple-endpoint-checks.md) · [The whole transfer using one reduced diagonal](notes/2026-12-12-182446-a-single-reduced-diagonal-proves-the-transfer.md)

Dependencies: 245, 247.

### 250. A path criterion for a fully faithful lift in degree three

Status: proved/agent for the original criteria. Tang’s alternative is proved/literature.

Statement: In the setting of claim 249 suppose the first multiplicity row is all ones and each later row is a positive multiple of it plus the corresponding unit row. Single matrix entries from the source and to the terminal vertex, together with the indicated finite path arrays at a middle vertex, suffice for the two-term comparison. With terminal common multiplicity one and at least 24 common coordinates at the middle vertex, the one-coordinate variant suffices as well. In particular under these conditions the given self-embedding of the module category lifts to a fully faithful endofunctor with proper image on the derived category of a smooth locally finite connective dg algebra with this heart.

Alternatively, in Tang’s five-level setting with the splitting and count hypotheses of §7, six common coordinates at c suffice if the single-entry arrow paths and the four freely prescribed coordinates with the self term and scalar term of v2 TeX lines 1028–1039 are available. This gives the same two-term comparison.

Evidence: [Tang v2, §7](notes/2026-12-15-072115-audit-of-tang-v2-on-gorenstein-symmetry.md#from-the-ordinary-presentation-to-the-dg-action) · [Tang v1, §7, hypotheses and audit](notes/2026-12-13-183306-audit-of-tang-on-gorenstein-symmetry.md#one-family-of-paths-for-both-coefficients) · [The coefficient permutation and elimination of projective pairs](notes/2026-12-12-162840-a-source-a-terminal-vertex-and-the-two-term-comparison-for-extra-arrows.md) · [A simpler criterion with single old paths](notes/2026-12-12-175722-one-coordinate-paths-suffice-for-the-two-extra-degrees.md)

Dependencies: 248, 249.

### 251. A proper self-embedding of the full derived category of a smooth connective algebra

Status: proved/agent

Statement: Over every field there is a smooth degreewise finite connective dg algebra L, triangular semi-free on finitely many generators of degrees 0,−1,−2 over a product of vertex fields, with split directed finite-dimensional H⁰L on 17 vertices, and a fully faithful endofunctor of D(L) given by a dg matrix representation on a finite sum of unshifted right vertex projectives. It preserves the heart and finite-total objects and misses every simple. Its simple multiplicity matrix is positive unimodular with arbitrarily large spectral radius, first row all ones and remaining rows positive multiples of that row plus their corresponding unit rows.

Evidence: [Incoming and outgoing paths, the assignment calculation and the matrices on the line](notes/2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md) · [A direct choice of lengths and coefficients over 𝔽₂](notes/2026-12-12-165623-finite-choices-of-coefficients-and-lengths-over-the-two-element-field.md) · [A shorter construction by separating the two lengths](notes/2026-12-12-174028-two-lengths-of-equations-store-the-coefficient-matrices-directly.md) · [The two lengths over every field](notes/2026-12-12-180256-recording-row-dependencies-by-the-inverse-of-one-minor.md) · [One matrix category for the whole presentation](notes/2026-12-12-180846-a-single-matrix-presentation-for-the-ordinary-part-of-the-gorenstein-symmetry-proof.md) · [A complete choice with 21 vertices and the length checks](notes/2026-12-12-185252-a-presentation-with-21-vertices-and-relations-of-lengths-at-most-eight.md) · [One common auxiliary slot on 17 vertices](notes/2026-12-12-191727-one-auxiliary-slot-for-all-intervals-of-a-17-vertex-presentation.md)

Dependencies: 245, 249, 250.

### 252. Compact generation for the expanding matrix action

Status: proved/agent

Statement: For the fully faithful functor of claim 251 the kernel of its left adjoint is generated by finitely many compact three-term twisted complexes of vertex projectives. The local subcategory consists exactly of objects with every cohomology module in the ordinary image. Projective duality gives the compact localization on the opposite side too.

Evidence: [Middle exactness, completion of the matrices and generation](notes/2026-12-12-164145-compact-generators-of-the-localization-kernel-for-the-expanding-matrix-action.md) · [The five-level matrix presentation](notes/2026-12-12-180846-a-single-matrix-presentation-for-the-ordinary-part-of-the-gorenstein-symmetry-proof.md#compact-tests-for-the-new-presentation) · [Recognition by injections and surjections](notes/2026-12-12-182911-two-localizations-of-the-same-three-layers.md#recognizing-the-second-image)

Dependencies: 251.

### 253. A compactification with tilting kernel

Status: proved/agent

Statement: Any triangular semi-free dg algebra on finitely many generators of degrees 0,−1,−2 over a finite product of vertex fields, with directed degree-zero arrow quiver, admits a compact localization from a smooth proper directed connective dg algebra with three layers. Its compact kernel has a tilting generator given by the link cones shifted by their layer indices. This applies to the chart of claim 251.

Evidence: [The relative resolution, the links and the degree calculation](notes/2026-12-12-164306-a-three-layer-compactification-with-a-tilting-generator-of-its-kernel.md)

Dependencies: 251, 252.

### 254. A compact graph with the actual counit for the expanding chart

Status: proved/agent

Statement: For the chart of claim 251 and compactification in claim 253 let π ⊣ j be the localization and f the fully faithful matrix action on the chart. A perfect window bimodule induces an adjunction G₀ ⊣ F₀ on the window satisfying F₀ j ≃ j f and having invertible counit G₀ F₀ j → j.

Evidence: [Tang v2, §4, roofs and correction](notes/2026-12-15-072115-audit-of-tang-v2-on-gorenstein-symmetry.md#three-layers-and-the-lifting-argument) · [Correction by one cone using Tang v1, §4](notes/2026-12-13-183306-audit-of-tang-on-gorenstein-symmetry.md#the-three-layers-and-the-correction-by-one-cone) · [The overlap, the two integral class equations and the counit](notes/2026-12-12-164453-a-common-finite-graph-on-the-three-layer-window.md) · [A second proof by correcting the graph on the compact kernel](notes/2026-12-12-170003-lifting-the-graph-by-a-correction-supported-on-the-compact-kernel.md) · [Correction one projective at a time](notes/2026-12-12-174120-correcting-the-graph-one-projective-at-a-time.md) · [Both localizations and the graph on the same window](notes/2026-12-12-182911-two-localizations-of-the-same-three-layers.md) · [Deriving the two lifting facts by triangles](notes/2026-12-12-185953-two-finite-arguments-for-the-graph-on-the-three-layers.md)

Dependencies: 251, 252, 253.

### 255. Gorenstein symmetry fails over every field

Status: proved/literature for existence over each field and the little finitistic dimensions. The uniformity assertion remains proved/agent. Owner check pending.

Statement: For each field k there exists an ordinary associative unital finite-dimensional k-algebra R with id(_R R) finite and id(R_R) infinite. Equivalently DR is perfect as a right R-module and nonperfect as a left R-module. The same R satisfies findim(_R R) ≤ id(_R R) and findim(R_R) = ∞ for the little finitistic dimensions.

Uniformity. One finitely presented ℤ-algebra works after tensoring with every field. The dimensions over the fields and the finite regular injective dimensions can both be chosen independent of the field. The ℤ-algebra need not be finite as a ℤ-module.

Evidence: [Enomoto, Theorem A and Corollary B](https://hexagonmath.org/2612.01488v1) · [Tang’s variant, v2](https://hexagonmath.org/2612.01633v2) · [Proof audit of v2](notes/2026-12-15-072115-audit-of-tang-v2-on-gorenstein-symmetry.md) · [Audit of v1](notes/2026-12-13-183306-audit-of-tang-on-gorenstein-symmetry.md)

[The construction, strict Serre inclusion and ordinary realization](notes/2026-12-12-164804-a-finite-dimensional-counterexample-to-gorenstein-symmetry-over-every-field.md) · [The two-element field](notes/2026-12-12-165623-finite-choices-of-coefficients-and-lengths-over-the-two-element-field.md) · [Graph lift using only K₀](notes/2026-12-12-170003-lifting-the-graph-by-a-correction-supported-on-the-compact-kernel.md) · [Field extensions and a terminating specification](notes/2026-12-12-170814-a-terminating-specification-by-four-finite-tests-on-the-three-layer-window.md) · [Uniform finite list of multiplication tables](notes/2026-12-12-171142-one-finite-list-of-multiplication-tables-for-all-fields.md) · [One object witnesses strictness through ordinary realization](notes/2026-12-12-181653-one-omitted-object-gives-strictness-through-passage-to-an-ordinary-algebra.md)

Dependencies: 186, 234, 251, 252, 253, 254, 256.

### 256. Four finite adjunction tests for an ordinary counterexample

Status: proved/agent

Statement: Take a three-layer window as in claim 253 with no constant terms in generator differentials. Write Yᵢ for its repeated vertex simples and call a complex local if the links act by quasi-isomorphisms. For an adjunction G ⊣ F given by a finite dg bimodule, suppose all FYᵢ are local and all counits GFYᵢ→Yᵢ are invertible. If some GYᵢ is nonlocal or some unit Yᵢ→FGYᵢ is noninvertible, a finite-dimensional algebra with finite left and infinite right regular injective dimensions can be constructed by finite operations. An enumeration of window and bimodule data satisfying these finite tests terminates over each prime field. No particular search run is claimed.

Evidence: [Detection by the repeated simples, the four tests and termination](notes/2026-12-12-170814-a-terminating-specification-by-four-finite-tests-on-the-three-layer-window.md)

Dependencies: 186, 234, 251, 253, 254.

### 257. Invariant Euler forms and arbitrary Cartan groups

Status: proved/agent. No independent audit or owner check.

Statement: In the five-level presentation with q≥13 line vertices and sufficiently large slot parameter, fix the ordinary self-embedding and its simple multiplicity matrix T. Every integral E with TᵗET=E occurs as the Euler pairing on the simples for a smooth connective lift with generator degrees 0 through −3 and fully faithful action on D(L). For either sign ε the resulting connected split basic ordinary algebra R can be chosen with the Cartan determinant and cokernel of E+ε(ET)ᵗ. The original seventeen-vertex construction without the extra degree has Cartan corank 15. Over each field every finitely generated abelian group occurs as the Cartan cokernel of such an R with finite left and infinite right regular injective dimension. For a finite group either determinant sign is possible.

Evidence: [Realization, the orthogonal Euler lattices and the integral forms](notes/2026-12-16-103736-prescribing-the-euler-form-and-the-ordinary-cartan-group.md)

Dependencies: 249, 250, 251, 252, 253, 254, 255.

### 258. Duality for a tensor algebra and the conormal of a split flag

Status: proved/agent. No independent audit or owner check.

Statement: Let L be smooth dg over a field, Θ its inverse dualizing bimodule, g=Q⊗− left adjoint to fully faithful f=P⊗− on left D(L), with Q left-perfect and P its left-module dual. For any integer d the tensor algebra T=T_L(ΘP[d−1]) is smooth. The localization Θ_T[d]⊗− takes induced objects IX to I(gX). Its fully faithful right adjoint v lifts f, with essential image determined by the underlying L-module, and v[d] is right Serre on D_fd(T). In characteristic zero for L of finite type the derived stack of T-modules perfect over the base is the pullback, along X↪X⊕fX, of the (2−d)-shifted conormal to forgetting the first term of an arrow. In the GSC applications f and v give open immersions with only the zero object in all iterated images on geometric points.

Evidence: [The two dual maps, the flag and the open immersions](notes/2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md)

Dependencies: none for the general theorem. The applications use 251, 252, 257.

### 259. The two directions of vanishing in the left singularity category

Status: proved/agent. No independent audit or owner check.

Statement: For any finite-dimensional R of finite left regular injective dimension, use the enhanced left singularity category. Let 𝒯 consist of Y with Hom(X,Y[i])=0 for i≫0 for each X and 𝒜 of X with Hom(X,Y[i])=0 for i≪0 for each Y. Then 𝒯 is the idempotent-complete quotient of bounded finite injective complexes by perfect complexes. The functor X↦D RHom(X,−)|𝒯 identifies 𝒜 with finite-total right dg modules on 𝒯. The projection identifies the kernel of DR ⊗ᴸ_R − on bounded finite left complexes with 𝒜.

Evidence: [Evaluation, biduality and the two quotient maps](notes/2026-12-16-105550-the-two-directions-of-vanishing-in-a-singularity-category.md)

Dependencies: none. The positive vanishing criterion and the presilting lifting argument come from the Gorenstein symmetry proof thread.

### 260. The singularity subcategory and all powers of the Nakayama functor

Status: proved/agent. No independent audit or owner check.

Statement: For the ordinary R of the simplified proof or claim 257, write ν=−⊗ᴸ_R DR on perfect right complexes and h=Θ_T[d]⊗ᴸ_T− from claim 258 for its original dg algebra, embedding and shift. For each n≥1 the opposite of the perfect right quotient by thick(νⁿR) is ker(hⁿ on per T) up to idempotent completion. For n=1 it is already complete, is 𝒯 of claim 259, has K₀=0 and is generated by the induced three-term tests. For d sufficiently large the minimum highest self-map degree of its classical generators is two. For N=DR ⊗ᴸ_R − there are bounded finite left complexes W₁≠0,W₂,… with NW₁=0 and NW_{n+1}≃W_n. Every bounded finite member of ker Nⁿ has zero Euler vector.

Evidence: [The intrinsic localization, its generators and the infinite sequences](notes/2026-12-16-105550-recovering-the-quotient-by-injectives-from-the-tensor-algebra.md)

Dependencies: 252, 253, 254, 255, 257, 258, 259. The lower bound uses the degree-one exclusion in the Gorenstein symmetry proof thread.

### 261. A coherent projective category with Serre functor given by the twist and shift

Status: proved/agent. No independent audit or owner check.

Statement: For the five-level A,F put B=T_A(F A) in internal degrees ≥0. B is graded left coherent of finite left global dimension. Its finitely presented graded left modules modulo finite-dimensional ones are the increasing union of copies of A-mod along F, with (1) induced by F. This Hom-finite abelian category has no simple objects, no nonzero projectives or injectives and no proper nonzero Serre subcategory. Its ordered K₀ is ℤⁿ with nonzero positive classes given by (1−1/λ)x_p+Σ_{i≠p}x_i>0, where λ>1 is the largest multiplicity eigenvalue. It is a bounded heart in a full triangulated category 𝒱 in perfect complexes on an iterated projective bundle, with Serre functor (1)[d] for sufficiently large d and no classical generator.

Evidence: [The path algebra, the irrational half-plane and two ascending unions](notes/2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md)

Dependencies: 251, 258, 260. The ambient geometric realization uses Orlov.

### 262. A pseudo-Anosov shifted Serre functor with explicitly bounded destabilizing subobjects

Status: proved/agent. No independent audit or owner check.

Statement: For claim 261 with sufficiently large matrix parameter, write p for the source coordinate and r for the sum of coordinates at stage zero. The charge (r−λp)+i(r−p/λ) gives a locally finite Bridgeland stability condition on 𝒱 with the indicated heart and support relative to (p,r). Subobjects of each fixed object above any positive phase bound occur at a bounded stage. The shifted Serre functor (1) is pseudo-Anosov with stretch λ and translates an isometrically embedded line by log λ. One semistable phase contains the finite-dimensional modules over the free algebra on n generators as a Serre subcategory.

Evidence: [The one-step error bound, finite-stage filtrations and the geodesic](notes/2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md)

Dependencies: 251, 261.

### 263. The torus bundle linking form, periodic points and categorical entropy

Status: proved/agent. No independent audit or owner check.

Statement: For the five levels put g=[[1,1],[σ,1+σ]] on the two coordinates of claim 261 and let λ be its larger eigenvalue. With invariant Euler form N times the elliptic pairing, the m-fold embedding and sufficiently large even shift yield ordinary connected split basic asymmetric algebras R_m with Cartan cokernel ℤ^{n−2} ⊕ ℤ²/N(g^m−I)ℤ², for n chart vertices. Here N≥1 is arbitrary in claim 257. On torsion put b_C(x,y)=zᵗy mod ℤ for C z=x over ℚ in left Cartan coordinates. Then N b_C pulls back the linking form of the mapping torus of g^m. The exponential rate of torsion order is log λ, equal to the categorical entropy of f on D_fd(L) at t=0. Varying the lift and presentation realizes any perfect symmetric bilinear pairing on the torsion of any finitely generated abelian Cartan cokernel over each field, retaining either determinant sign in the finite case.

Evidence: [The integral pairing, cyclic covers and realization of linking forms](notes/2026-12-16-111717-periodic-points-torsion-linking-and-entropy-in-the-ordinary-cartan-group.md)

Dependencies: 257, 258, 261, 262.

### 264. Reflection in the complete resolution of the quotient of a graded trivial extension

Status: proved/agent. No independent audit or owner check.

Statement: For any nonzero finite-dimensional R let l_j,u_j be the lowest and highest internal degrees of Ω^j R in its minimal complete resolution over the graded trivial extension R⋉DR, on the right. For m≥0 one always has l_{−m}=1−u_{m+1}. The other identity u_{−m}=1−l_{m+1} for every m is equivalent to Gorenstein symmetry for R. If n=id(_R R) is finite then l_m/m and u_m/m tend to 1/(1+s₊) and 1/(1+s₋) for the upper and lower Serre dimensions on perfect right complexes. If id(R_R) is infinite then u_{−m}=0. For finite n the stable subcategory whose graded pieces have finite right projective dimension is the union of the thick closures of consecutive weight shifts of R. Each successive quotient is per right R modulo thick(DR_R), and a classical generator of the union exists exactly in the Gorenstein case.

Evidence: [The two support extrema, their speeds and their categorical meaning](notes/2026-12-16-112708-reflection-of-a-complete-resolution-over-a-symmetric-algebra.md)

Dependencies: none for the general statement. The relation with the constructed examples uses 260, 261.

### 265. A connected Koszul coordinate algebra and the two poles of its Hilbert series

Status: proved/agent. No independent audit or owner check.

Statement: With the five levels of claims 261–262 the source corner D of the homogeneous algebra is graded left coherent, Koszul with a quadratic Gröbner basis and finite free on the left over S=k⟨u,c₁,…,c_σ,e⟩/(e u). Its coherent projective category is 𝓗. The charge of a finitely presented graded left D-module M is given by evaluating (t⁻¹−σ−2+t)H_M(t) at λ and its conjugate for the real and imaginary parts. The same charge on qgr S admits no Harder–Narasimhan filtration of any nonzero object. In any Veronese of D, the quadratic relations on any degree-one subspace generating a subalgebra over which that Veronese is left finite have a common nonzero annihilating left contraction.

Evidence: [The words, the two evaluations, the split category and the Kronecker degeneration](notes/2026-12-16-114129-one-forbidden-pair-of-letters-and-the-two-poles-of-the-hilbert-series.md)

Dependencies: 251, 261, 262. The zeta comparison also uses 263.

### 266. A criterion on finite-valued functors and the telescope obstruction

Status: proved/agent. No independent audit or owner check.

Statement: Let 𝓔 be a proper idempotent-complete enhanced k-linear triangulated category with a bounded length heart having finitely many scalar simples and directed first extensions. For any fully faithful enhanced exact endofunctor φ, restriction on exact functors to per k is a Verdier quotient without completion iff φ admits the compact adjunction of claim 254 on the finite window of its Koszul dual. A proper image then gives ordinary Gorenstein asymmetry. Equivalently the action on classes is unimodular and the associated smashing localization has compactly generated kernel. If only the latter condition fails, the failure of the telescope conjecture transfers to an ordinary algebra of finite global dimension. With the lift and a proper image, each quotient 𝓔/φᵐ𝓔 for m≥1 is nonzero, idempotent complete, has zero nonconnective K-theory and admits a conservative exact functor to per k. No t-exactness of φ is needed.

Evidence: [Restriction, compact tests in both directions and detection with zero K-theory](notes/2026-12-16-115112-the-quotient-on-finite-valued-functors-and-the-telescope-obstruction.md)

Dependencies: 253–255 for the window and gluing arguments. The application uses 251–252.

### 267. The derived Nakayama functor is a Verdier quotient on bounded finite complexes

Status: proved/agent. No independent audit or owner check.

Statement: For the ordinary examples of claims 255, 257 and 263 with sufficiently large shift, every positive power of DR ⊗ᴸ_R − is a Verdier quotient of the bounded derived category of finite left modules onto itself, without completion or a right adjoint there. Its m-th kernel is D_fd(T)/vᵐD_fd(T) for the tensor algebra of claim 258. These strictly increasing nonzero kernels each have a classical generator and zero nonconnective K-theory. The functors induced by identity and Nakayama from the left singularity category to the opposite right one are both Verdier quotients. Their two kernels recover one another by finite right dg modules via the pairing in the singularity category.

Evidence: [Finite approximation, dualizing the ambient localization and the two quotient maps](notes/2026-12-16-115823-two-complementary-quotients-and-nakayama-on-the-bounded-category.md)

Dependencies: 258–260, 266.

### 268. Opposite tails, the bidual defect and intrinsic Gorenstein-projectives

Status: proved/agent. No independent audit or owner check.

Statement: For any finite-dimensional R of finite left regular injective dimension, write 𝒮 for its left singularity category and N=DR ⊗ᴸ_R −. For bounded finite left complexes Z,X the cone of the natural comparison RHom_𝒮(Z,X)[−1]→D RHom_𝒮(X,NZ) is RHom_R(Z,fib(X→X**)) for the derived regular dual. The Gorenstein-projectives in 𝒮 are precisely the left orthogonal of the targets in claim 259. If N is a Verdier quotient on the bounded category, they are also the right orthogonal of the sources there.

Evidence: [The comparison triangle and derived biduality](notes/2026-12-16-120843-a-comparison-triangle-for-opposite-tails-of-singular-maps.md)

Dependencies: 259, 267 for the application.

### 269. Recovering the embedding from the first positive self-extension group of an ordinary module

Status: proved/agent. No independent audit or owner check.

Statement: In the examples of claim 267 there is a finite left module M=⊕ M_i generating the left singularity category, with Ext_R^{>0}(M,R)=0 and no Gorenstein-projective summand. The opposite stable endomorphism algebra is A=H⁰L, the first nonzero positive self-extension degree is d−1 and the dual of this group is F(A) as an A-bimodule. The two module sides of the smooth dg algebra T in claim 258 give the two singularity categories as perfects modulo finite objects. T is recovered by connective truncation of the opposite enhanced singular endomorphism algebra of M. For T₀ the multiplicity matrix of F, the right d-th syzygy of D M_j agrees after further simultaneous syzygies, stably, with the sum of Hom_R(M_i,R) with multiplicities (T₀)_{ji}.

Evidence: [Both quotients, all graded maps, reconstruction and the decomposable dual](notes/2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md)

Dependencies: 251, 258–260, 267–268.

### 270. A whole stability component and wild categories at every occupied phase

Status: proved/agent. No independent audit or owner check.

Statement: At the stability condition of claim 262 every rank-two lattice charge of positive imaginary part occurs on absolutely stable objects of unbounded first self-extension dimensions. Each nonempty slice admits fully faithful exact embeddings of finite-dimensional modules over free algebras on arbitrarily many generators, preserving simple objects. The entire connected component among locally finite stability conditions is one free orbit of the universal cover of GL₂⁺(ℝ). Every charge in it factors through the same two coordinates and fails the support property on full K₀. The quotient by the complex action is the half-plane with half the standard hyperbolic metric. In 𝓥 for the original Euler parameters all numerical autoequivalences act by ± powers of g, and the further quotient by component-preserving autoequivalences is a hyperbolic cylinder of core length log λ.

Evidence: [Seven maps, class differences, the metric and the numerical action](notes/2026-12-16-121804-stable-objects-at-every-charge-and-the-full-connected-component.md)

Dependencies: 251, 257–258, 261–262.

### 271. A punctured torus, ordered composition factors and a Markov partition

Status: proved/agent. No independent audit or owner check.

Statement: In the five-level example let z_i be the common multiplicities in reverse order away from the source, s_j their partial sums, σ their sum and g the torus automorphism of claim 263. Puncture the torus at (−s_j/σ,0) for j from 0 through n−2. In a free basis the resulting outer action has a positive representative whose words are both the ordered rectangle crossings in an explicit Markov partition and the factors of vertex composition series for the simple images under F. K₀ of the coherent heart with twist is integral first homology with this action. Filling gives the rank-two projection and the central charge is a period. The extra n closed paths over the closed torus fixed-point count are exactly the excess periodic codings at the marks. For normalized Euler form and even shift the ordinary Cartan torsion order for the m-th iterate is tr(T₀ᵐ)−n.

Evidence: [Shears, cuts, flags, periods and the boundary correction](notes/2026-12-16-122322-a-punctured-torus-for-the-entire-multiplicity-matrix.md)

Dependencies: 251, 257, 261–263, 265. Recovery from an ordinary module uses 269.

### 272. Localizing invariants and the surface contribution to singular K-theory

Status: proved/agent. No independent audit or owner check.

Statement: For the ambient category and locally finite connective T of claim 269, let Ē denote a localizing invariant with the split vertex contributions removed. Then Ē(T)≃ΣĒ(R) and Ē(Dᵇ(R-mod))≃ΣĒ(D_fd(T)). Thus HH_i(R)≃HH_{i+1}(T) for i>0, with a reduced mixed-complex equivalence including degree zero. The nonconnective K-theory spectrum of the singularity category splits as ΣK(R,rad R) and the cofiber on copies of K(k) of the transpose Euler matrix of D_fd(T). In the surface family this cofiber is K(k) smashed with the stable cofiber of N times intersection after 1−(−1)^d gᵐ on the desuspended reduced suspension spectrum of the punctured torus.

Evidence: [Two projections to the vertex summands and their cofibers](notes/2026-12-16-123419-the-surface-summand-of-singular-k-theory-and-a-suspension-of-hochschild-chains.md)

Dependencies: 257–258, 263, 266–267, 269, 271.

### 273. Based loops, free loops and higher operations at fixed heart and Euler pairing

Status: proved/agent. No independent audit or owner check.

Statement: Over every field one can tensor the initial enhancement with any smooth locally finite connective augmented dg algebra B with H⁰B=k, keeping the embedding on the heart, and obtain an ordinary connected split basic counterexample. Its input Euler matrix is scaled by χ RHom_B(k,k). For any based simply connected finite CW complex X one can keep this scale equal to one and realize C_*(ΩX;k) as a homotopy retract of the connective opposite enhanced singular endomorphisms of every M_i of claim 269. Its degree r homology occurs with multiplicity at least (T₀)_{ji} in D Ext_R^{d−1+r}(M_i,M_j). Desuspended reduced free-loop chains with rotation are a summand of the ordinary Hochschild mixed complex of R, and the relative K-theory of the based loop algebra is a retract of Σ K(R,rad R). This permits arbitrary Cartan cokernel at the same time. One can force nonformality at every marked vertex or arbitrarily large exponential lower bounds on ordinary Hochschild homology growth.

Evidence: [Tensoring, the finite lift, two splittings and examples](notes/2026-12-16-123608-changing-the-topology-while-keeping-the-self-embedding-fixed.md)

Dependencies: 257–258, 260–262, 266–267, 269, 272. Uses the cited loop models and trace comparisons in the Auslander–Reiten counterexample thread.

### 274. Poincaré duality and a product of singularity categories

Status: proved/agent. No independent audit or owner check.

Statement: For B the based loop algebra of a simply connected closed oriented smooth manifold Y of dimension a, adding a to the shift in claim 273 gives exactly T⊗B as the smooth algebra. In the new singularity category the old singularity category tensored with D_fd(B) and D_fd(T) tensored with per B / D_fd(B) embed mutually orthogonally. The remaining quotient is the tensor product of the two quotients, up to idempotent completion. An object belongs to the image of Gorenstein-projectives precisely when its fibre at the augmentation does in the original singularity category. This holds for the whole second embedded subcategory. The two vanishing subcategories tensor respectively with per B and with D_fd(B).

Evidence: [Shift, quotient, orthogonality and the fibre test](notes/2026-12-16-124341-poincare-duality-a-product-formula-and-a-test-for-gorenstein-projectivity.md)

Dependencies: 258–260, 267–269, 273. Uses Brav–Dyckerhoff’s result on a Poincaré complex.

### 275. The whole finite periodic category and its Serre duality

Status: proved/agent. No independent audit or owner check.

Statement: Take Y=S^{p+1} in claim 274, p≥1. Write t for its based-loop generator of degree −p. In the new ordinary singularity category the objects with t² invertible form a thick subcategory of the Gorenstein-projectives equivalent to the T⊗k[t,t⁻¹] modules perfect over the Laurent factor. Its right Serre functor (v⊗id)[d+p] represents the pairing against every singular object. Left Serre duals of an object there, whether sought in this subcategory, the stable Gorenstein-projectives or the entire singularity category, exist precisely as preimages of this functor. Each nonzero object has only finitely many successive left duals. For the extension JZ of a finite T-module the number is the largest m with Z∈vᵐD_fd(T). The thick category generated by the finitely many simple images already has a right Serre functor with proper image.

Evidence: [Laurent extension, the signed bimodule dual and detection of left duals](notes/2026-12-16-124643-the-periodic-category-of-the-sphere-has-one-sided-serre-duality.md)

Dependencies: 258, 268–269, 273–274.

### 276. Exponential Auslander–Reiten growth at every fixed syzygy period

Status: proved/agent. No independent audit or owner check.

Statement: For every field and p≥1 there is a connected split basic ordinary counterexample whose finite left Gorenstein-projectives contain indecomposables G_{i,m} of least ordinary syzygy period p indexed by simples of A and m≥0. The relative Auslander–Reiten translate is G_{i,m+1} and the corresponding triangles are Auslander–Reiten in the full singularity category. None starts at G_{i,0}. The vectors λ^{−m} dimvec G_{i,m} converge to ρ(S_i) times a single nonzero vector for the rank ρ and stretch λ of the coherent heart. The Gorenstein-projectives are not covariantly finite on the left or contravariantly finite on the right. For sufficiently large p and a different residue of the shift, A-mod embeds fully faithfully and extension-closed in the stable Gorenstein-projectives.

Evidence: [Periodic images of the heart, almost split sequences, a Perron limit and the missing approximation](notes/2026-12-16-124905-periodic-syzygies-with-exponentially-growing-auslander-reiten-translates.md)

Dependencies: 258, 261, 273–275. The torus interpretation uses 263 and 271.

### 277. Projective schemes of subobjects at fixed ambient central charge

Status: proved/agent. No independent audit or owner check.

Statement: In the coherent heart of claim 262 the schemes of subobjects and flags of fixed numerical classes in a fixed object are projective. Each transition on these schemes is open and closed and the schemes eventually stabilize. For every lattice charge x of positive imaginary part and every projective k-scheme W of finite type there is an absolutely stable object X of charge x and a numerical class y of arbitrarily small positive rank and smaller phase such that the subobject scheme Gr_y(X) is W, including its nilpotents. Its geometric subobjects are semistable. This permits Hall convolution with finite numerical support over finite fields and realizes all projective point-count sequences by such products at fixed ambient charge.

Evidence: [The transition on Artin families and a stable extension with a controlled Grassmannian](notes/2026-12-16-125749-every-projective-scheme-occurs-inside-a-stable-object-of-any-given-charge.md)

Dependencies: 251, 261–262, 270. The projective scheme construction builds on the cited results of Reineke and Hille.

### 278. Infinite predecessors, scalar approximation and the continuous factor

Status: proved/agent. No independent audit or owner check.

Statement: For a strictly positive exact fully faithful matrix substitution F preserving first extensions on all modules over a split basic directed algebra A with at least two vertices, the intersection of all iterated images is restriction along a ring epimorphism A→E with vanishing first self-Tor. It contains no nonzero endofinite object. E is a unital limit of rings Morita equivalent to A, with nilpotent radical and simple infinite-dimensional quotient. Its unique normalized Sylvester rank has kernel the radical and completion the algebraic von Neumann continuous factor over k. Normalized ranks of fixed matrices on FᵐX approach this rank exponentially, uniformly in nonzero finite X. The five-level case has nonzero radical, hence the epimorphism to the simple quotient has nonzero first self-Tor. The dual projective and heart orders for unimodular multiplicities have the heights and widths of the surface rectangles as their states up to scale in that example.

Evidence: [The tower, a self-reproducing path, the rank estimate and the completion](notes/2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md)

Dependencies: 251, 261, 271 for the application. The comparison with the conditional operator and rank constructions in brick-semibrick-bicompact:150,154 is motivational.

### 279. A full-measure family of infinite bricks and extensions split on every finite submodule

Status: proved/agent. No independent audit or owner check.

Statement: For the substitution of claim 278, infinite paths visiting a chosen sink infinitely often have full measure for the Perron prefix measure. Their tail classes give continuum many pairwise Hom-orthogonal infinite bricks over A, simple over E and its simple quotient. F acts by prepending an edge up to tail equivalence. Each brick is an increasing union of finite rigid bricks. For every ordered pair of the infinite bricks, including equal members, the first extension group has dimension |k|^{ℵ₀} and is unchanged under restriction from the simple ring. Every such extension splits on each finite submodule of its source. In the torus model these are backward itineraries on the vertical intervals.

Evidence: [Prefix replacement, the finite columns and the product modulo the direct sum](notes/2026-12-16-131001-infinite-bricks-on-a-full-measure-set-of-backwards-itineraries.md)

Dependencies: 271, 278.

### 280. A continuous dimension formula for the asymptotic of each graded Hom

Status: proved/agent. No independent audit or owner check.

Statement: Let 𝓜 be the continuous factor from claim 278. There is an exact enhanced functor Ψ from 𝓥 of claim 261 to per 𝓜 taking the twist to a Morita equivalence scaling ranks by 1/λ. For X in 𝓥, Y in the coherent heart, λ^{−m} dim Hom(X,ΦᵐY[i]) converges exponentially to ρ(Y) dim_𝓜 H^{−i}Ψ(X)/ρ(r), where r is the right Perron column with sum one. Only a bounded range of degrees contributes. In the torus family the Euler sum of these dimensions of Ψ(X) equals N(1−(−1)^d/λ) Re Z(X)/λ. Thus all pairs of nonzero heart objects have graded Hom growth rate log λ in this direction.

Evidence: [Rank of the differentials, the Morita equivalence and Euler characteristic](notes/2026-12-16-131114-a-functor-to-the-continuous-factor-and-the-leading-term-in-every-cohomological-degree.md)

Dependencies: 258, 261–263, 269, 278.

### 281. An exact Calabi–Yau dg algebra with the Leavitt algebra of the embedding in degree zero

Status: proved/agent. No independent audit or owner check.

Statement: In the large-shift example the intersection of the essential images of all vᵐ on D(T) is D(B) for smooth connective B with invertible Θ_B[d] and H⁰B=E of claim 278. Giving a return isomorphism X≃vX presents D(𝓛) for a smooth connective dg algebra with an exact (d+1)-Calabi–Yau structure. This is a compact localization at one map in Π_{d+1}(T). Its degree-zero cohomology with the orbit grading is the Leavitt algebra L_A(Q) for Q the right-module dual of F A, with weight zero E. No nonzero modules over either dg algebra have degreewise finite-dimensional cohomology.

Evidence: [The successive quotients, the exact class and the two gradings](notes/2026-12-16-131837-restoring-invertibility-and-an-exact-calabi-yau-algebra-of-the-orbits.md)

Dependencies: 258, 260, 269, 278, 280. Keller’s exact completion theorem and the Chen–Zhengfang Wang Leavitt presentation as cited there.

### 282. The graph algebra controls a full derived subcategory and the simple quotient is purely infinite

Status: proved/agent. No independent audit or owner check.

Statement: Let P be the ordinary Leavitt path algebra of the positive multiplicity graph, D the Leavitt algebra in claim 281. Then JD=DJ for J=rad E, it is nilpotent and nonzero for the example, and D/JD is purely infinite simple. Both D and D/JD contain P and are flat as right P-modules, also modulo P. On modules where each vector has prefix support only on paths returning to a chosen sink of A infinitely often, the P-action extends uniquely to both larger rings. Restriction gives equivalences even on full subcategories of the unbounded derived categories having such cohomology.

Evidence: [The filtered modules, vanishing off scalar columns and compression to a vertex](notes/2026-12-16-132111-where-the-graph-alone-determines-the-modules-and-all-derived-maps.md)

Dependencies: 278, 281.

### 283. Periodic itineraries yield circle local systems and a drop in extension dimension

Status: proved/agent. No independent audit or owner check.

Statement: In the Leavitt algebra of the embedding, modules whose weight-zero restriction is a direct sum of the path simples of claim 279 are multiplicity spaces on infinite orbits and k[u,u⁻¹]-modules on finite orbits. Their simples have projective dimension one over this ring, the graph algebra and the simple quotient. For every pair the first extension dimension is countably infinite for a periodic source and |k|^{ℵ₀} otherwise. Exactly the periodic sources are finitely presented. The count fixed by m steps on those tail classes is tr(T₀ᵐ) minus the trace with the sink deleted, equivalently one plus the difference of two torus fixed-point counts in the five-level example.

Evidence: [Return isomorphisms, two resolutions and the zeta function](notes/2026-12-16-132234-circle-local-systems-finite-presentation-and-the-periodic-count.md)

Dependencies: 271, 278–279, 281–282. Graph-module precedents and precise sources as cited in the note.

### 284. The two graded singularities of the ordinary square-zero extension

Status: proved/agent. No independent audit or owner check.

Statement: For Λ₀=A⋉F(A) with square-zero ideal in degree one, the graded left singularity category is Dᵇ(𝓗) and the graded right singularity category is per(right E). The former has no classical generator and the latter has the inflated right regular A as a tilting generator. Its ungraded singular dg endomorphisms are formal with Hⁱ=D_{−i} for the Leavitt algebra D of claim 281. Both regular injective dimensions of Λ₀ are infinite. More generally a graded quotient by induced objects of a dg square-zero extension computes the colimit along the tensor endofunctor on any preserved thick subcategory.

Evidence: [Internal shifts, the graded quotient calculation and purity](notes/2026-12-16-133220-the-two-singularities-of-a-square-zero-extension-give-the-two-limits.md)

Dependencies: 140, 261, 278, 281.

### 285. Exchange of dual arrows and the Calabi–Yau completion of the Leavitt localization

Status: proved/agent. No independent audit or owner check.

Statement: For smooth L and perfect bimodule X, put Y=X^![d−1], the shifted bimodule dual. The (d+1)-Calabi–Yau completions of T_L(X) and T_L(Y) have one common presentation over L with both arrow gradings. For X=Θ_L P_f[d−1] and g=Q⊗− left adjoint to fully faithful f, one has Y=Q and normal form ⊕ X^a Q^b. The orbit algebra 𝓛 of claim 281 is the (d+1)-Calabi–Yau completion of the localization of T_L(Q) parametrizing Z≃fZ, independent of d before completion. In characteristic zero the two moduli stacks before completion have shifted dual linear fibres over the stack of L-modules.

Evidence: [Rotated coevaluations, the common pushout and localization](notes/2026-12-16-133508-exchanging-the-two-sets-of-arrows-in-one-calabi-yau-completion.md)

Dependencies: 258, 266, 281.

### 286. The graph K-theory is the quotient of the surface contribution by a fixed spectrum

Status: proved/agent. No independent audit or owner check.

Statement: For the m-th iterate let D_m be the ordinary Leavitt algebra and P_m its graph algebra. Both P_m→D_m and D_m→D_m/rad D_m are nonconnective K-equivalences and these rings are smooth. K(D_m) is the cofiber of 1−(T₀ᵐ)ᵗ on the vertex copies of K(k). In the normalized even-shift family of ordinary counterexamples there is a cofiber sequence K(D₁)→𝓢_m→K(D_m), where 𝓢_m is the surface summand of singular K-theory. On torsion of π₀ the second map is Fix(gᵐ)→Fix(gᵐ)/Fix(g), with kernel generated by differences of punctures.

Evidence: [The flat localization, comparison of K-theory sequences and the two relation lattices](notes/2026-12-16-133916-closing-the-orbits-filling-the-punctures-and-the-first-fixed-point-group.md)

Dependencies: 263, 271–272, 278, 281–282. Vogel’s tensor algebra theorem and the localization and dévissage references there.

### 287. Ordinary Ext¹ along a periodic Auslander–Reiten sequence of translates reads arbitrary finite matrix recursions

Status: proved/agent. No independent audit or owner check.

Statement: For any integer linear representation of a weighted finite automaton on pairs of letters, the five-level presentation with finitely many extra definitions realizes its matrices D_h(ξ) on words of length h. For a single ordinary Gorenstein-asymmetric R, a sequence G_m of relative Auslander–Reiten translates of least syzygy period two, and an affine-linear family of fixed-dimensional targets N_ξ, the Ext¹ dimension series from G_m to N_ξ is an explicit rational function plus a fixed nonzero rational multiple of the nullity series of D_h(ξ). The same numbers are Hom dimensions from a brick in the coherent heart to the twists of a simple. Each N_ξ for ξ≠0 has a single indecomposable nonprojective summand, and these distinguish [ξ]. Matrix parameters of arbitrary sizes also give the formula.

Evidence: [The letter definitions, the block recursion, the ordinary cone and the rank series](notes/2026-12-16-134942-reading-a-finite-automaton-by-ordinary-first-extensions.md)

Dependencies: 250–252, 261, 269, 274–276, 278.

### 288. Transcendental limits along periodic translates on arbitrary computably enumerable unions of closed sets

Status: proved/agent. No independent audit or owner check.

Statement: For any computably enumerable list of finite polynomial systems over ℤ there is a fixed Gorenstein-asymmetric R over any chosen field, a sequence of relative Auslander–Reiten translates G_m of syzygy period two, and an affine-linear family of fixed-dimensional N(x). Exactly on the union of the zero sets the coefficients λ^{−m} dim Ext¹_R(G_m,N(x)) have a transcendental limit and the dimension series has the unit circle as natural boundary after meromorphic continuation. Elsewhere the series is a common rational function and the limit is in ℚ(λ). The corresponding ranks in claim 278 are transcendental on the union. In one line this happens exactly at parameters algebraic over the prime field, even for indecomposable targets after removing projective summands on an open set.

Evidence: [Matrices on paired words, the norm argument and the two dense sets of parameters](notes/2026-12-16-135410-a-linear-family-in-which-algebraic-parameters-give-transcendental-growth-constants.md)

Dependencies: 278, 287.

### 289. Rationality between periodic Gorenstein-projectives can be undecidable

Status: proved/agent. No independent audit or owner check.

Statement: Over ℚ and separately over each finite field there are a fixed Gorenstein-asymmetric algebra R, a fixed G and a computable list Z_e of ordinary indecomposable Gorenstein-projectives, all of the same least syzygy period. For relative Auslander–Reiten translation τ, rationality of the series of dim Ext¹_R(τ^{2m}G,Z_e) and algebraicity of its leading coefficient after normalization by λ^{2m} are each Σ⁰₂-complete on the list. In the other case the series has the unit circle as natural boundary after meromorphic continuation. Over ℚ the Z_e can all have one fixed dimension.

Evidence: [The periodic cone, field descent, selectors and reduction](notes/2026-12-16-140017-rationality-between-periodic-gorenstein-projectives-can-be-undecidable.md)

Dependencies: 275–276, 287–288.

### 290. Gluing along the singularity category recovers an ordinary algebra of finite global dimension

Status: proved/agent. No independent audit or owner check.

Statement: For a finite left module M over a finite-dimensional R with Ext_R^{>0}(M,R)=0, put Γ=End_R(R⊕M)ᵒᵖ and T=τ_{≤0}REnd_{D_sg(R)}(M)ᵒᵖ. Then per Γ is the homotopy pullback of Dᵇ(R-mod) and per T over D_sg(R). The algebra Γ has finite global dimension iff M and Hom_R(M,R) generate the respective singularity categories and D_fd(T)⊂per T. For M of claim 269 these conditions hold and per Γ recovers the original smooth proper ambient category over Dᵇ(R-mod).

Evidence: [The comparison on maps, lifting a roof and the two generation tests](notes/2026-12-16-140631-gluing-along-the-singularity-category-recovers-an-ordinary-endomorphism-algebra.md)

Dependencies: 259, 267, 269. Comparisons with Kalck–Yang and Booth as cited there.

### 291. Two finite support tests, higher translation on the omitted vertices and the degrees of failure

Status: proved/agent. No independent audit or owner check.

Statement: In a finite-global-dimension algebra Γ, suppose injective resolutions of marked projectives use only marked injectives. Then the marked corner has finite left regular injective dimension and its right one is finite iff projective resolutions of marked injectives use only marked projectives. For Γ of claim 290 in the examples, the first test holds, every omitted projective occurs in the second, and D Ext^d_Γ(−,Γ) on supported modules on the omitted vertices is exactly F, with every other regular Ext zero. Replacing M by Ω^a M keeps the first test, shifts all omitted terms in the second by a and gives eventual global dimension a plus an explicit constant in this derived equivalence class.

Evidence: [The two supports, the multiplicities and the syzygy formulas](notes/2026-12-16-141033-two-finite-tests-on-the-vertices-of-an-algebra-of-finite-global-dimension.md)

Dependencies: 267, 269, 290.

### 292. The expanding functor is a power of ordinary syzygy over a symmetric algebra

Status: proved/agent. No independent audit or owner check.

Statement: For Γ of claim 291 in the examples, put Δ=Γ⋉DΓ, A=Γ/ΓeΓ and h=d+1. Then Δ/ΔeΔ=A, Ω^h X≃F X ordinarily for every A-module X, and Ext^{mh+l}_Δ(X,Y)≃Ext^l_Γ(Fᵐ X,Y) for 0≤l≤d, m≥0 and every inflated Γ-module Y. Inside the stable category the objects whose sufficiently late h-fold syzygies are annihilated by e form the extension-closed coherent category 𝓗 with Φ=Ω^h. Its nonzero objects never satisfy the corresponding backwards condition. The dimensions in claim 287 are also ordinary extension dimensions in degrees mh+d from one simple over Δ.

Evidence: [The grading, the quotient by the marked vertices and the two directions](notes/2026-12-16-141312-the-coherent-category-inside-a-symmetric-stable-category.md)

Dependencies: 261, 264, 287–288, 290–291.

### 293. An arbitrarily large ratio of backward to forward growth for a simple over symmetric algebras

Status: proved/agent. No independent audit or owner check.

Statement: Under test (I) of claim 291, add a source with radical (Γe)^r and form the symmetric trivial extension. The forward projective multiplicities for each omitted simple X are unchanged. The backward injective multiplicities are also unchanged for every such X iff id(R_R)<∞, R=eΓe. For any X with some inverse Serre iterate leaving the omitted support, the liminf and limsup n-th root growth of the n-th cosyzygy dimensions, divided by r, both tend to √(dim R) as r→∞. The same holds for adjacent sums of Ext dimensions from the new simple to X, whereas all Ext in reverse vanish. In claim 292 this gives an arbitrarily large imbalance with fixed forward rate λ^{1/(d+1)} for every omitted simple.

Evidence: [The one-point extension, inverse Serre steps and degreewise growth bounds](notes/2026-12-16-141551-detecting-asymmetry-by-growth-of-one-simple-over-symmetric-algebras.md)

Dependencies: 291–292.

### 294. The irrational rotation, the cut orbit and relative surface homology

Status: proved/agent. No independent audit or owner check.

Statement: The substitution of claim 271 is conjugate to y↦y−1 on the circle of circumference λ split on the orbits of the marked cuts. The scalar ultramatricial algebra in E/J of claim 278 is exactly its intersection with the locally constant rotation crossed product on a common conull representation, obtained by cutting one orbit. The ordered K₀ of E identifies with relative first homology of the marked torus, paired by intersection with the coherent heart. In the original construction an element has rank 1/(σλ²) outside the projective rank lattice, so E/J is not von Neumann regular even before the variants of claim 287.

Evidence: [The induced rotation, path operators, forbidden crossings and the rank](notes/2026-12-16-142120-the-substitution-is-an-irrational-rotation-with-split-orbits.md)

Dependencies: 261, 271, 278.

### 295. Neither adjoint to the finite embedding and failure of compactness in every power

Status: proved/agent. No independent audit or owner check.

Statement: With the fixed five-level embedding and sufficiently many auxiliary copies, no positive power vᵃ on D_fd(T) has a left or right adjoint. The sum of the simples has no right approximation by its image. On D(T) both adjoints exist. For any nonzero perfect Z over L, vᵃ of its induction is not compact, and ker hᵃ on per T is not right admissible. On all modules the successive projection fibres are semiorthogonal and the limit of the projections is the projection to the intersection from claim 281.

Evidence: [The first two vertices, tensor lengths and the simple test](notes/2026-12-16-143525-where-the-two-adjoints-cease-to-be-finite.md)

Dependencies: 257–258, 269, 281, 291.

### 296. CM-free counterexamples and a contraction for complete resolutions

Status: proved/agent. No independent audit or owner check.

Statement: For any fixed power of the five-level embedding and either the original or prescribed Euler form construction, with sufficiently many auxiliary copies and sufficiently large shift, every finite Gorenstein-projective on either side of R is projective. This allows every Cartan group of claim 257. On the right eventual regular Ext vanishing forces finite projective dimension, and every nonzero right singular object has countably infinite-dimensional maps to the semisimple quotient in every shift. On the left the test for sources of eventual negative vanishing needs only DR as target. More generally the Gorenstein-projective category in the tensor realization is the quotient by finite-total objects of a category defined by an eventual isomorphism of two complexes for each simple.

Evidence: [The categorical test, the surviving third column and the strict contraction](notes/2026-12-16-144210-a-contraction-for-complete-resolutions-and-cm-free-counterexamples.md)

Dependencies: 257–259, 268–269, 274, 295, gorenstein-symmetry-proof:45.

### 297. The precise domain and image of Serre duality modulo finite objects

Status: proved/agent. No independent audit or owner check.

Statement: For smooth connective locally finite U with localization Θ_U[c]⊗− ⊣ v preserving perfects, v t-exact, preserving finite-total objects and v[c] right Serre there, [P] in per U / D_fd(U) has a right Serre dual precisely when vP is perfect. It is [vP][c−1]. It admits m successive left Serre duals precisely when sufficiently negative cohomology lies in the heart image of vᵐ. In the examples the left dual is detected by eventual negative vanishing from DR and every nonzero induced perfect of claim 295 lacks a right dual.

Evidence: [The two truncations and the actual map forced by representability](notes/2026-12-16-144716-the-domain-and-image-of-serre-duality-in-the-singularity-category.md)

Dependencies: 258, 269, 274, 295.

### 298. Classification of the Gorenstein-projectives after the Poincaré product

Status: proved/agent. No independent audit or owner check.

Statement: With the initial CM-free parameters of claim 296 and B=C_*(ΩY;k) for a based simply connected closed oriented smooth manifold of dimension a, the entire stable finite left Gorenstein-projective category of the product is the category of coherent T-representations in per B / D_fd(B). These are exactly the classes perfect over B. Their right Serre duals v_B[d+a−1] pair against the entire singularity category and nonzero objects have only finitely many successive predecessors. For the sphere of dimension p+1 this is precisely the Laurent category of claim 275, so every projective-free finite Gorenstein-projective is periodic with period dividing 2p, or p for p even or characteristic two.

Evidence: [The coefficient quotient, lifting finite diagrams and the Serre functor](notes/2026-12-16-144903-all-gorenstein-projectives-as-representations-with-loop-space-coefficients.md)

Dependencies: 258, 269, 274–276, 296–297.

### 299. Separating relative translation growth from the two ends of a complete resolution

Status: proved/agent. No independent audit or owner check.

Statement: In claim 298 with one-step F and c=d+a>2, write V=v_B and G(W) for the projective-free representative of W. Uniformly over W, j∈ℤ and m≥0, dim G(Vᵐ W[j]) is comparable to λᵐ dim G(W[j]). The latter dimension before the λᵐ factor is comparable to a fixed window of maps in degrees near j from B to the vertex objects in per B / D_fd(B). The two ends of the complete resolution thus measure negative cohomology of the coefficient object and its B-dual. The relative translation rate is λ times the (c−2)-th power of the negative syzygy rate. A product of r spheres gives indecomposable examples with translation growth of order λᵐ m^{r−1}.

Evidence: [Uniform estimates on the ordinary dimensions](notes/2026-12-16-145252-separating-ordinary-growth-into-the-matrix-and-the-loop-space-coefficients.md)

Dependencies: 269, 297–298.

### 300. Cubic algebras as six-manifold coefficients and asymmetric growth on both sides of an Ext pair

Status: proved/agent. No independent audit or owner check.

Statement: For any rational connected standard graded commutative Frobenius algebra of socle degree three, a simply connected closed spin six-manifold gives the coefficient category in claim 298 with maps on the graded modules given contravariantly by Tate Ext along i+2r, for homological degree i and internal change r. Taking the Jorgensen–Şega algebra gives indecomposable Gorenstein-projectives P,Q over an ordinary rational counterexample with positive Ext(P,Q) zero, reverse Ext exponentially large, positive syzygy dimensions of P bounded and negative ones exponential. There is an indecomposable with the two growth directions reversed. In each fixed positive degree, Ext(P,τᵐQ) eventually vanishes and Ext(Q,τᵐP) grows at least as (λ φ^{d+4})ᵐ up to a positive factor for φ the golden ratio and τ relative translation.

Evidence: [Wall realization, total degrees of the Tate maps and the linear part of the resolution](notes/2026-12-16-145604-a-six-manifold-for-a-cubic-algebra-and-asymmetric-complete-resolutions.md)

Dependencies: 266, 273, 298–299.

### 301. One step computes all stability filtrations and each moduli scheme has a projective exhaustion

Status: proved/agent. No independent audit or owner check.

Statement: For the five-level A,F with the separate auxiliary definitions, the ordinary Harder–Narasimhan filtration of F X computes that of X in the coherent heart and every equal-phase subobject of each factor already occurs there. Over algebraically closed k of characteristic zero, at every positive-rank numerical class x the semistable objects have a separated S-equivalence moduli scheme locally of finite type. It has an exhaustion U_j⊂C_j⊂U_{j+1} by open finite-type and closed projective subschemes, hence projective reduced irreducible components. For primitive x there is a universal stable family.

Evidence: [Path closures, the quotient annihilating the first image and gluing King moduli](notes/2026-12-16-151230-one-step-stability-and-a-projective-exhaustion-of-the-moduli.md)

Dependencies: 251–252, 261–262, 270.

### 302. Entire projective Kronecker components of unbounded dimension at each charge

Status: proved/agent. No independent audit or owner check.

Statement: Over an algebraically closed field of characteristic zero M(x) of claim 301 has open and closed connected projective n-arrow Kronecker moduli components of sizes (m_j,w_j) for all j sufficiently large, with (m_j,σm_j+w_j)=g^j x. Their dimensions grow as λ^{2j}, and they are smooth and stable for primitive x. They have different full classes. Over any field the equal-slope Kronecker categories embed as Serre subcategories of a single phase. Between two such components at i<j, Ext¹ from earlier to later is nonzero, while in reverse it is nonzero just for adjacent indices.

Evidence: [The two rigid objects, open families, dimensions and the two extension formulas](notes/2026-12-16-151415-projective-kronecker-components-at-one-charge-and-the-extensions-between-them.md)

Dependencies: 261–262, 270, 296, 301.

### 303. A returning Hall commutator gives unbounded projective components in the full class of one simple

Status: proved/agent. No independent audit or owner check.

Statement: In the coherent heart start with W₀=S_o and take arbitrary nonsplit extensions of S_p by Φ⁻¹W_{j−1} to obtain W_j. These are absolutely stable of the same full class e_o, with disjoint isomorphism types at distinct steps. Over algebraically closed fields of characteristic zero they form smooth projective rational connected components, successive projective bundles with dimensions d_j of order λ^j. For i<j first extensions from step i to j have dimension d_j+j−i−1 and in reverse d_i+n+1. Over a field of size Q, iterating the Hall commutator with [S_p] after inverse twist gives exactly the sum of each step with coefficients one, of support size Q^{d_j+O(j)}.

Evidence: [The unimodular pair, extension spaces, projective bundles, Hall products and mixed extensions](notes/2026-12-16-152238-one-hall-commutator-and-projective-bundles-in-the-full-class-of-one-simple.md)

Dependencies: 261–262, 296, 301–302.

### 304. First returns and the quiver on its own moduli spaces

Status: proved/agent. No independent audit or owner check.

Statement: For P=S_p and D=S_o the graded algebra of maps F^i P→P is free on first returns in the multiplicity graph. The positive-degree Ext¹(F^i P,D) form a free right module on decorated first returns. Extensions of sums of F^i P (1≤i≤j) by sums of D receiving no maps from these F^i P are exactly representations generated at the source of the resulting finite acyclic quiver, preserving maps and first extensions. The components of 303 are its quiver flag varieties. The relative Ext¹ bundles together with the structure sheaf form a strong exceptional sequence with this path algebra.

Evidence: [First returns and the quiver](notes/2026-12-16-153418-first-returns-and-the-quiver-on-its-own-moduli-spaces.md)

Dependencies: 302, 303.

### 305. A fixed full lift at every charge and a range of quiver stability tests

Status: proved/agent. No independent audit or owner check.

Statement: Over algebraically closed fields of characteristic zero, at every positive-rank numerical charge some single full K₀ lift has infinitely many stable moduli components of unbounded dimension, with smooth irreducible opens growing as λ^j. This holds for every class (a−b)e_p+b e_o and its twists with a,b positive. For 13b below the position-size bound in (2) these families with their semistable limits are whole projective connected components of acyclic quiver moduli type, smooth and stable for coprime a,b. The stability test in this range and explicit absolutely stable points work over every field.

Evidence: [Fixed lifts and quiver stability](notes/2026-12-16-154216-a-fixed-full-lift-at-every-charge-and-exact-quiver-stability.md)

Dependencies: 262, 270, 301, 302, 303, 304.

### 306. The first maps missed by the heart and the first negative cohomology at infinity

Status: proved/agent. No independent audit or owner check.

Statement: For the fully faithful substitutions in the note, the realization of the bounded derived category of the union heart in the union of the finite dg categories is an equivalence iff the derived algebra of infinite predecessors is concentrated in degree zero. Its first negative group in degree −h detects the first nonsurjective comparison from Yoneda extensions in degree h+1. A finite descending chain computes the test. For the original transfer with the specified directed counts before or after sufficiently shifted tensor completion, from every other simple to the source simple Yoneda Ext² in the union heart vanishes while the triangulated degree-two space has the arbitrarily large auxiliary multiplicity.

Evidence: [First negative cohomology at infinity](notes/2026-12-16-160302-the-first-maps-missed-by-the-heart-and-negative-cohomology-at-infinity.md)

Dependencies: 249, 250, 251, 258, 261, 278, 281 for the examples.

### 307. Iterating adjoints exchanges properness and smoothness

Status: proved/agent. No independent audit or owner check.

Statement: For an adjoint pair G ⊣ F on a smooth proper enhanced category with a generator, the stationary colimit under F is proper iff that under G is smooth. Equivalently after a finite number of iterations the counit tower G^r F^r admits the repeating summand and zero complement of the theorem. This summand computes maps in the first colimit and the diagonal in the second. In the ordinary embedding setting, properness of the bounded derived category of the union heart is equivalent to homological smoothness of the ordinary predecessor ring. Under the image tests in §5 and unimodularity this would suffice to lift a strict embedding to Gorenstein asymmetry.

Evidence: [Iterating adjoints](notes/2026-12-16-160906-iterating-adjoints-exchanges-smoothness-and-properness.md)

Dependencies: none for the duality. 261, 266, 278, 306 for applications and context.

### 308. Dimension zero, countable projectives and coherence of the predecessor ring

Status: proved/agent. No independent audit or owner check.

Statement: For the rings E and E/rad E of 278, normalized additive module dimension continuous on directed unions is unique on each side. Modulo dimension zero, induction from the scalar path matrices and restriction are inverse equivalences on modules and on unbounded derived categories. Non-finitely generated countably generated projectives are classified by dimension in (0,∞]. In the five-level examples both rings have finite global dimension yet are neither left nor right coherent. One right kernel is an explicit infinite direct sum of prefix projectives.

Evidence: [Dimension on all modules](notes/2026-12-16-162231-dimension-on-all-modules-and-failure-of-coherence-on-both-sides.md)

Dependencies: 278, 294.

### 309. Opposite path simples and the directed Tor pairing

Status: proved/agent. No independent audit or owner check.

Statement: All paths of lines on the multiplicity spaces and all paths of covector lines give unique simple quotients of induced path modules over E, on opposite sides. On each side isomorphism is equality of tails. All opposite Tor groups are uniformly finite and Tor_h requires the right label to be at least h places after the left eventually in the directed order. Degree one agrees over A. Two constant paths give nonzero first Tor in the original five-level example.

Evidence: [Simple modules on all paths and finite Tor](notes/2026-12-16-163339-simple-modules-on-all-paths-and-finite-tor-between-opposite-paths.md)

Dependencies: 278, 279, 294.

### 310. Tensor nilpotence of the graph quotient, successive layers and cyclic invariants

Status: proved/agent. No independent audit or owner check.

Statement: For a directed base with n vertices and positive multiplicities both the zero-weight and the orbit extension of the scalar graph, also after reducing the larger ring modulo its radical, have quotient bimodule flat on both sides with nth tensor power zero. Induction and restriction give inverse equivalences on the resulting successive Serre and derived quotients. Simple modules with nonzero restricted socle correspond to graph simples. For the two oriented tensor algebras in §3 every simple is reached on the indicated side. The four graph inclusions are quasi-isomorphisms on Hochschild mixed complexes weight by weight.

Evidence: [Tensor nilpotence of the graph quotient](notes/2026-12-16-164741-a-tensor-nilpotent-extension-of-the-scalar-graph-and-its-successive-quotients.md)

Dependencies: 278, 281, 282, 286.

### 311. Finite coefficient modules and a nondegenerate zeta pairing over the orbit algebra

Status: proved/agent. No independent audit or owner check.

Statement: The orbit modules finitely generated over the indicated one-sided tensor algebras form Hom-finite length Serre subcategories of perfect modules, equivalent to finite coefficient modules over the opposite tensor algebras modulo nilpotent edge actions. All have class zero among perfect modules. The derived tensor of an opposite pair is the cone of one minus return on their coefficient tensor over A. Its alternating determinant gives a rational-function pairing on the two length-category Grothendieck groups with zero radicals in arbitrary characteristic. Inductions of individual closed paths suffice to separate classes.

Evidence: [The zeta pairing](notes/2026-12-16-165136-a-nondegenerate-zeta-pairing-when-all-ordinary-euler-numbers-are-zero.md)

Dependencies: 281, 282, 309, 310.

### 312. One opposite simple detects arbitrary matrices and global Milnor fibres

Status: proved/agent. No independent audit or owner check.

Statement: Two loops already at the sink give a fixed right simple of the orbit algebra. For any finitely generated k-algebra Λ and square matrix M over Λ there is a fully faithful exact embedding of finite Λ-modules into the opposite coefficient category preserving all subobjects, whose derived pairing with that simple on Z is the two-term complex of M on copies of Z. This realizes f=1 scheme-theoretically for every homogeneous f by affine-linear finite coefficient families of absolutely simple fibres. In a fixed sphere example the test is one minus a return between stable maps of periodic Gorenstein-projectives via the square of relative Auslander–Reiten translation.

Evidence: [Two loops at the sink](notes/2026-12-16-165758-two-loops-at-the-sink-one-return-map-and-the-global-milnor-fibre.md)

Dependencies: 258, 275, 276, 277, 310, 311.

### 313. Partial Yoneda finiteness and the two Novikov directions

Status: proved/agent. No independent audit or owner check.

Statement: For a fully faithful exact embedding with the generator condition, finite-dimensionality of all Yoneda extensions through degree r in the union heart is equivalent to FP_{r+1} for the ordinary predecessor diagonal and to eventual vanishing of the change-of-ring maps (1) through r. With first extensions preserved, r=2 reduces to Tor₂^A(E,E)=0, which holds for the original five levels. For positive multiplicities the diagonal is perfect over the ring of opposite orbit weights. Its positive-direction Novikov homology vanishes and its negative-direction vanishing is equivalent to properness of the bounded derived heart. For the three-vertex example only degree three in the latter homology is nonzero.

Evidence: [Two Novikov directions](notes/2026-12-16-170833-yoneda-finiteness-partial-diagonals-and-the-two-novikov-directions.md)

Dependencies: 245, 261, 278, 281, 306, 307.

### 314. Forced backward maps in degree two and a lower bound on the ordinary diagonal

Status: proved/agent. No independent audit or owner check.

Statement: For any lift of the five-level embedding or a positive power to a bounded heart with finite maps concentrated through degree three, every simple other than the source maps in degree two to the source, with excess over degree three constant and positive. None of these degree-two maps are Yoneda in the union heart. Its ordinary predecessor ring E is FP₃ and has bimodule projective dimension at least four. For split directed bases and exact fully faithful F with right generator tensor powers, if E is smooth its bimodule projective dimension equals the Yoneda dimension of the union heart.

Evidence: [The two ends of the Euler form and the dimension of the diagonal](notes/2026-12-16-172023-backward-maps-are-forced-and-the-ordinary-diagonal-needs-at-least-four-steps.md)

Dependencies: 238, 257, 306, 307, 313.

### 315. A degree-three lift is a periodic partial diagonal

Status: proved/agent. No independent audit or owner check.

Statement: For split directed A and a fully faithful exact F preserving first extensions with right generator tensor powers, a proper enhanced fully faithful lift of F^l with heart A-mod and no heart maps above degree three exists iff a finite projective bimodule complex X in homological degrees 0,…,3 has H₀=A, H₁=0 and Γ^l X≃X. Equivalently the analogous complex over E exists invariant under the l-th Morita shift. Any such complex is realized by the reduced diagonal of a triangular dg matrix lift, respectively its reduction at infinity. Every such complex over E for the original embedding has H₂≠0. Over finite fields boundedness of (8) suffices for some l. Unimodularity, proper ordinary image and the recognition tests of §5 suffice with any period to produce Gorenstein asymmetry.

Evidence: [Realization, descent and the tests for powers](notes/2026-12-16-172423-a-fully-faithful-lift-through-degree-three-is-a-periodic-partial-diagonal.md)

Dependencies: 249, 252, 266, 281, 306, 307, 313, 314.

### 316. Uniform vanishing times and the first nonzero Novikov degree

Status: proved/agent. No independent audit or owner check.

Statement: Under the hypotheses of claim 313, finiteness of Yoneda groups through degree r gives a uniform bound, independent of both modules, for eventual death of a degree r+1 class in the iterated system. The finite complex X dual to the truncated mapping complex from A to DA detects finiteness in degree r+1 by H_{r+1}(J₀ X)=0. For positive multiplicities the first infinite Yoneda degree j, when it exists, gives first nonzero homology in degree j+1 for the negative-direction Novikov completion, of at least continuum dimension.

Evidence: [The next homology of the truncated diagonal](notes/2026-12-16-173631-the-first-infinite-yoneda-degree-and-the-first-novikov-homology.md)

Dependencies: 307, 313.

### 317. The same matrix and a proper enhancement with every third Yoneda space infinite

Status: proved/agent. No independent audit or owner check.

Statement: In the five levels add the radical-annihilated arrow o→q and its encoding of §2. The lifted self-embedding through degree three and the ordinary asymmetric algebra exist over every field, with unchanged vertex multiplicities and recognition tests. For every pair of nonzero objects of the union heart all lower extensions are finite but Ext³ has countably infinite dimension, with increments of order λ^{2m}. E is FP₃ and fails FP₄ as a bimodule, with first nonzero negative-direction Novikov homology in degree four. In general for the split relation comparison of §1, restriction to the stabilized submodule J_max detects exactly the third extension classes surviving in the union.

Evidence: [Persistence of the triple and growth in the union](notes/2026-12-16-173843-one-socle-arrow-makes-every-third-yoneda-space-infinite.md)

Dependencies: 249–252, 313, 315, 316.

### 318. A ring of correspondences on all periodic paths

Status: proved/agent. No independent audit or owner check.

Statement: For a split directed A and right projective C of positive multiplicities, finite bimodules with a rule M C→C M modulo nilpotent iteration give a length category of equivariant E-bimodules closed under derived tensor in the bounded sense. It includes the homologies of every perfect bimodule complex with a Morita translation isomorphism. Its integral Grothendieck ring is that of the scalar pair graph under (2). It acts on based closed words of every length by matrix product operators, with the shift acting by rotation. The images span every rotation commutant, simultaneously at finitely many lengths subject only to the finite-field constraints of §5. Traces jointly detect classes in characteristic zero and determinants in all characteristics.

Evidence: [Correspondences and periodic operators](notes/2026-12-16-174806-correspondences-and-matrix-product-operators-on-closed-paths.md)

Dependencies: 271, 281, 310, 311, 313, 315.

### 319. The center of the correspondence ring is Laurent over the rational Witt ring

Status: proved/agent. No independent audit or owner check.

Statement: For claim 318 with positive multiplicities other than the single loop, the center over any field k is W_rat(k)[u,u⁻¹], where W_rat(k) is the Grothendieck ring of finite-dimensional vector spaces with automorphisms and u is the Morita translation. In characteristic zero the description extends after tensoring with k. In the scalar graph ring the positive central classes with positive inverses are exactly rotations with a one-dimensional scalar return.

Evidence: [Bounding the rotation distances and classifying the central systems](notes/2026-12-16-175041-only-rotations-and-scalar-returns-are-central.md)

Dependencies: 311, 318.

### 320. Finite length without the shift and a period detected by traces

Status: proved/agent. No independent audit or owner check.

Statement: Restriction of the two length categories to E on the corresponding side preserves finite length, bounded by the dimension of the finite input, and gives finite-dimensional Hom computed by (4)–(5). Over algebraically closed k each simple restricts to a multiplicity-free orbit, of size the gcd of positive degrees admitting nonzero trace. Opposite Tor over E is the invertible part of the finite return. Equivariant correspondences have finite E-bimodule length on restriction, correcting a remark in the note for claim 318. E has center k and length at most dimₖ A over both Eᵉ and Dᵉ.

Evidence: [Restriction, simple periods and the underlying bimodules](notes/2026-12-16-175435-forgetting-the-return-preserves-finite-length-and-a-trace-gcd-counts-the-summands.md)

Dependencies: 278, 311, 318.

### 321. All third Yoneda groups between nonzero objects are infinite in the five levels

Status: proved/agent. No independent audit or owner check.

Statement: In the original five levels with a terminal auxiliary sum using the permitted binary names, all lower Yoneda groups in the union heart are finite and every third group between nonzero objects has countably infinite dimension. The new contributions at stage m have order λ^{2m}. E is FP₃ and fails FP₄ as a bimodule. Its first negative-direction Novikov homology occurs in degree four with dimension at least continuum. Every periodic partial diagonal of length three over E has nonzero H₂ of finite length but not finitely presented, including H^{−1} of each corresponding derived predecessor ring.

Evidence: [The overlap of a padded equation with itself](notes/2026-12-16-180609-a-padded-equation-forces-infinite-third-extensions-in-the-five-levels.md)

Dependencies: 249–252, 313–318, 320.

### 322. The dimension of a stable Tor image measures the surviving extensions

Status: proved/agent. No independent audit or owner check.

Statement: With positive multiplicities as in the note and Yoneda finiteness below b, dimensions contributed to Ext^b in the union from F^m X,F^n Y divided by the product of their dimensions converge uniformly and exponentially, as m,n independently grow, to the normalized Eᵉ-dimension γ_b of the stable Tor image. Its transition kernel has dimension (1−λ^{−2})γ_b and measures the new contributions for m=n. In claim 321, γ₃≥(dimₖ H)²/(λ²−1)>0.

Evidence: [Two independent exponents and the surviving image](notes/2026-12-16-180826-a-dimension-formula-for-the-first-infinite-yoneda-degree.md)

Dependencies: 278, 308, 313, 316, 318, 321.

### 323. Periodic subobjects in the pro-category and projective finiteness

Status: proved/agent. No independent audit or owner check.

Statement: For positive multiplicities and exact fully faithful F, the finite return category of claim 311 is equivalently the orbit modules finitely generated over E, or the objects of Pro 𝓗 embeddable into a coherent object with a specified twist isomorphism. Underlying maps after forgetting the returns correspond. Both underlying objects have finite length. FP_{r+1} on the E side is equivalent to finite Ext through degree r into all coherent objects on the pro side, tested on the dual regular. For normalized finite data finite presentation is eventual invertibility in (4).

Evidence: [Return maps and the pro-category](notes/2026-12-16-181819-periodic-subobjects-of-coherent-objects-and-the-predecessor-algebra.md)

Dependencies: 261, 311, 313, 318, 320.

### 324. A criterion for the lift using only the coherent heart and twist

Status: proved/agent. No independent audit or owner check.

Statement: With the hypotheses of claim 323, periodic bounded complexes in D(Pro 𝓗) having finite-total maps into every coherent object correspond to periodic perfect complexes over E and to perfect complexes fixed by the derived left adjoint over A. They match graded maps between the first two even on forgetting returns. For F preserving Ext¹ the pro-diagonal on 𝓗 ⊠ 𝓗ᵒᵖ represents Yoneda extensions. A lift through degree three for F^l exists exactly when it admits the periodic correction of §4 with finite maps confined to degrees zero through three.

Evidence: [Periodic complexes, descent and the pro-diagonal](notes/2026-12-16-182221-periodic-complexes-in-the-pro-category-and-a-geometric-lift-criterion.md)

Dependencies: 313, 315, 318, 323.

### 325. One correction measures the failure in both degrees

Status: proved/agent. No independent audit or owner check.

Statement: For any lift of claim 324, the cokernel of realization in degree two and its kernel in degree three are the two pieces of Hom from H₂ of the pro-correction to the exterior pair, by (1). The corresponding H₂ over E has the presentations (2)–(3) with kernel the actual third Tor and its stable image respectively. In claim 321 the pro-correction in degree two and a single periodic simple factor each have countably infinitely many independent maps into every nonzero coherent object of the pair category.

Evidence: [The exact sequences on the pro and predecessor sides](notes/2026-12-16-182452-one-finite-length-correction-controls-both-defects-of-realization.md)

Dependencies: 313, 315, 316, 320–324.

### 326. Exact faithful point functors and the first-return series

Status: proved/agent. No independent audit or owner check.

Statement: In the setting of claim 323 with at least two vertices, the sink gives at least continuum many exact faithful point functors on 𝓗 with scalar endomorphisms and pairwise zero intertwiners. Their representing pro-objects are simple and have no higher Ext into coherent targets. For constant choices a,b the first Ext between pro-points is L_{ab}[[x]]/L_{ab}[x] in first-return words. Higher Ext vanish. Every invariant extension comes from the finite return category, with the one scalar ambiguity in the self case.

Evidence: [Paths through a sink and series of extensions](notes/2026-12-16-182857-exact-point-functors-and-the-series-of-first-extensions.md)

Dependencies: 261, 283, 304, 311, 323, 324.

### 327. Bounded ranks on both sides of a correspondence

Status: proved/agent. No independent audit or owner check.

Statement: In an equivariant correspondence the cyclic left and right modules generated by an element have finite length simultaneously, exactly for bounded ranks of its expanded coefficient matrices. Such elements of E form a two-sided ideal I(E) contained in the radical, nonzero in the five levels. One has I(Eᵉ)=I(E)⊗I(E)ᵒᵖ. The top homology of every periodic partial diagonal lies in this ideal on every projective coordinate. Over algebraically closed fields its simple bimodule factors are exterior products of periodic one-sided simples.

Evidence: [Row and column supports and the simple factors](notes/2026-12-16-183105-bounded-ranks-on-both-sides-and-the-top-homology.md)

Dependencies: 278, 310, 315, 318, 320, 323.

### 328. Bounded ranks or exponential growth on periodic words

Status: proved/agent. No independent audit or owner check.

Statement: In the k-linear correspondence ring over algebraically closed k, positive multiplicities and λ>1, the maximum periodic-word rank over a bounded window of lengths has order Λ^m for 1≤Λ≤λ on each nonzero class. The bounded case is characterized in §2 by exterior products. Rates filter by two-sided ideals, are dense even on idempotents, and are computable with decidable boundedness under the effectiveness assumptions of §4. For a periodic partial diagonal the top homology has bounded ranks while its Euler class has full rate in characteristic zero.

Evidence: [Opening, joining and closing the transition products](notes/2026-12-16-183353-ranks-on-periodic-words-are-bounded-or-grow-exponentially.md)

Dependencies: 318–320, 323, 327.

### 329. The universal Nakayama localization and its one approximation test

Status: proved/agent. No independent audit or owner check.

Statement: For any finite-dimensional R of finite left regular dimension, every bounded finite complex is a direct summand of a derived Nakayama image. This functor and its opposite are smashing localizations on stable ind-completions, equivalences exactly when the right dimension is finite. The tower (1) generates the pro-kernel. Eventual factorization of each transition into a fixed level through a bounded kernel object is equivalent to a fully faithful bounded quotient. Unimodularity, automatic for nonsingular Cartan matrix, then gives the Verdier quotient before completion.

Evidence: [The adjoint on truncations and compact generation](notes/2026-12-16-184613-nakayama-localization-for-every-algebra-of-finite-left-regular-dimension.md)

Dependencies: 266, 267.

### 330. Duality on the bounded category and its two representability tests

Status: proved/agent. No independent audit or owner check.

Statement: For finite-dimensional R with separable semisimple quotient, 𝓑=Dᵇ(R-mod) is smooth and perfect kernels on 𝓑 correspond contravariantly to bounded finite R-bimodule complexes. Diagonal duality becomes k-duality. Its dual diagonal is (X,Y)↦RHom_R(DR⊗ᴸ_R X,Y), corepresentable in Y for all X iff the left regular dimension is finite, representable in X for all Y iff the right one is finite. For T=REnd_R(S) on the sum of the simples, finite left dimension gives Θ_T⊗−≃Ind(Nᵒᵖ) with fully faithful right adjoint restricting on D_fd(T)=per(R)ᵒᵖ to right Serre.

Evidence: [Exterior kernels, the two tests and the positive algebra model](notes/2026-12-16-185839-recovering-the-inverse-dualizing-bimodule-from-the-ordinary-dual.md)

Dependencies: 329.

### 331. The quotient by the whole expanding category is intrinsic

Status: proved/agent. No independent audit or owner check.

Statement: With the hypotheses of 330 and a=id(_R R)<∞, inverting N on Dᵇ(R-mod) gives a nonzero smooth category up to summands, with opposite inverse dualizing functor Nᵒᵖ. Finite-total objects on the opposite side are the opposites of the perfects staying perfect under all N^m. Identifying Nᵒᵖ[d] with the identity as in §3 gives an exact (d+1)-Calabi–Yau dg algebra with no nonzero finite-total modules for d outside [0,a]. In the large-shift examples the colimit is the ambient quotient by the full union with coherent heart, and the indicated perfects are its common orthogonal upstairs.

Evidence: [Reflection into the intersection of images, return and identification](notes/2026-12-16-190122-inverting-nakayama-removes-the-entire-expanding-heart.md)

Dependencies: 261, 267, 281, 329, 330.

### 332. Closure under inverse Serre is equivalent to formal gluing

Status: proved/agent. No independent audit or owner check.

Statement: For a proper enhanced idempotent-complete 𝓒 with Serre equivalence Σ and any thick 𝓤, glue the completed quotient by 𝓤 to the finite-valued right modules on 𝓤 along their completed singularity category. The canonical comparison from 𝓒 is fully faithful iff it is an equivalence iff Σ⁻¹𝓤⊂𝓤. For any id(_R R)<∞ the union obtained by inverting left Serre on per R glues along D_sg(R)^idem. The opposite pair glues iff id(R_R)<∞. One-sided gluing also occurs inside smooth proper categories over every field.

Evidence: [The criterion, lifting a roof, the increasing union and the two vertex tests](notes/2026-12-16-190554-formal-gluing-in-one-direction-and-inverse-serre.md)

Dependencies: 259, 290, 291.

### 333. A tensor square-zero change in maps and a test for smoothness after gluing

Status: proved/agent. No independent audit or owner check.

Statement: With the hypotheses of the replacement theorem, the comparison generates the new category, preserves all localizing invariants and changes its diagonal by a bimodule of zero derived tensor square. If the old ambient category is smooth proper, the pullback is smooth iff proper. In that case its inverse Serre preserves the closed part. For the closed part per R and surjective restriction, the precise condition is finite left regular dimension and perfection of the comparison cofibres in §2. Even two finite dimensions alone do not suffice for an arbitrary embedding.

Evidence: [The induced bimodule, bar triangle, detection of perfection and example](notes/2026-12-16-191334-the-square-zero-change-in-maps-under-formal-gluing.md)

Dependencies: 290, 332.

### 334. The opposite gluing detects biduality on all maps and all proper objects

Status: proved/agent. No independent audit or owner check.

Statement: In the large-shift examples the pullback (1) over the opposite of the right singularity category is neither proper nor smooth. The change on maps has dual RHom_R(W_{rY},W_{NrX})[−1], for W the fibre of derived biduality. The full subcategories of proper sources and targets are the images in (3), recovering the stable finite Gorenstein-projectives by quotient. In the CM-free cases they are the two indicated orthogonal sums.

Evidence: [The two formal gluings and the classification by proper objects](notes/2026-12-16-191452-gluing-over-the-opposite-singularity-measures-derived-biduality.md)

Dependencies: 267–269, 296, 329, 332, 333.

### 335. The two formal punctures and a large supply of nonalgebraizable objects

Status: proved/agent. No independent audit or owner check.

Statement: In the large-shift construction the formal neighborhoods of the unions 𝓤_∞ and 𝓥 are the inverse limits along N and H respectively. In each case the open category is the colimit along the other functor. After removing the eventually perfect or eventually finite-total towers, each completed puncture needs at least the dominating number of thick generators. In the first puncture an object recovers the smooth algebra of infinite predecessors by connective truncation, with a dual space of dimension |k|^{ℵ₀} in the first positive degree d−1.

Evidence: [The two tables of functors, growth obstruction and mapping triangle](notes/2026-12-16-192312-two-formal-punctures-and-unrestricted-growth-of-predecessors.md)

Dependencies: 261, 267, 269, 281, 331, 332.

### 336. Separate finite rank inequalities force a periodic partial diagonal

Status: proved/agent. No independent audit or owner check.

Statement: For finite-field data as in 315, prescribed invariant Euler matrix and projective sizes as in (1), existence of a periodic partial diagonal within the bounds on all iterates over some finite extension is equivalent to the separate generic rank inequalities (3) up to a computable uniform index. The periodicity comes from a Frobenius intersection. Over arbitrary fields the same finite inequalities detect indefinitely bounded trajectories over extensions. For rational input they decide existence with those bounds after reduction at almost every prime.

Evidence: [The parameter dynamics, uniform stopping and arithmetic criterion](notes/2026-12-16-193021-independent-pencil-ranks-force-periodic-lifts-over-finite-fields.md)

Dependencies: 315 and the Hrushovski–Lang–Weil corollary cited in §1.

### 337. Least third extension dimensions and existence of an enhancement of a union heart

Status: proved/agent. No independent audit or owner check.

Statement: For a sequential union of split directed module categories under exact fully faithful Ext¹-preserving embeddings over an algebraically closed field, a bilinear Euler form determines an intrinsic function on the pair category by (1)–(2). Finiteness is equivalent to geometric existence of a proper enhanced category with this bounded heart, Euler form and heart amplitude at most three. All minima on the original heart are simultaneously attainable after field extension. In the positive stationary invariant case over an algebraic closure of a finite field, finiteness is also equivalent to periodic realizability with equality at every iterate on any fixed finite list of coefficients.

Evidence: [The intrinsic rank function, simultaneous attainment and periodic realization](notes/2026-12-16-193753-the-least-third-extension-dimensions-of-a-union-heart.md)

Dependencies: 315, 324, 336.

### 338. Amplification gives a truncated Euler maximum on ordinary quotients

Status: proved/agent. No independent audit or owner check.

Statement: In 337 amplify the partial diagonal n times at a finite stage with an unrestricted last matrix. The least normalized third dimension over n equals the maximum over bimodule quotients of the truncated diagonal Euler characteristic through degree two minus the prescribed character. It is also a dual tropical F-polynomial of the associated matrix space. Taking the supremum over stages gives the same quotient formula on the pair category using the pro-diagonal. This bounds the unamplified function from below.

Evidence: [The formula and functorial maximizing kernels](notes/2026-12-16-193944-a-tropical-quotient-formula-for-the-amplified-third-dimension.md)

Dependencies: 323, 324, 337 and the noncommutative rank theorem cited in §1.

### 339. Harder–Narasimhan area from the two-term elimination

Status: proved/agent. No independent audit or owner check.

Statement: Under the two-coordinate hypotheses of §2 the hyperbolic charge has Harder–Narasimhan filtrations exactly when the determinant weights of all quotients of each iterated simple self-pair are bounded, vertex by vertex. The maximum for a pair sums the positive determinants of its filtration factors. For a self-pair this is twice the area of the polygon. The pure two-term block of the five-level elimination realizes the rank bound simultaneously on all pairs of iterated simples over every field, proving stability of the simple orbits.

Evidence: [The quotient formula, stability criterion and periodic matrix](notes/2026-12-16-194543-harder-narasimhan-polygons-from-the-elimination-in-the-counterexample.md)

Dependencies: 262, 338 and the five-level path prescriptions and elimination in Parts 1 and 3 of the simplified construction.

### 340. Finite second extensions suffice for the whole lift under the path hypotheses

Status: proved/agent. No independent audit or owner check.

Statement: For the embeddings in the note, finiteness of Ext² in the union, vanishing of Tor₂^A(E,E) and existence of a beginning of the diagonal with the projective kernel and inverse-image condition (1) are equivalent. Under the scalar units, multiplicities and two path prescriptions of Part 1, they are also equivalent to realization of the union as a bounded heart with finite degree-two maps, and to an enhanced fully faithful lift of F itself through degree three. The Euler matrices then include χ+BJ for every invariant χ and all sufficiently large B divisible by the exchange sizes. With degree four every invariant χ occurs.

Evidence: [The equivalence, stabilization and application of the elimination](notes/2026-12-16-194933-what-the-identities-among-relations-have-to-prove.md)

Dependencies: 257, 313, 315, 316, 339 and the path elimination of Part 3 of the simplified construction.

### 341. Arbitrary polynomial pairings as the actual second and third extensions

Status: proved/agent. No independent audit or owner check.

Statement: Keep the original A,F and the same Serre subcategory of one semistable phase equivalent to finite modules over the free algebra on 17 generators. For any square matrix over that algebra tensored with its opposite, there is a fully faithful degree-three lift whose second and third maps on this subcategory are exactly the kernel and cokernel of the matrix acting on the pair. These are also the ordinary Ext² and Ext³ of the quotient modules over the finite-global-dimension resolution of the resulting asymmetric corner. Any finite list of choices can use the same Euler form of the lift and the same shift.

Evidence: [The local matrix, Schur comparison and exact Ext formulas](notes/2026-12-16-195709-prescribing-the-middle-extensions-on-a-fixed-serre-subcategory.md)

Dependencies: 257, 258, 262, 290, 291, 315 and Parts 1–3 of the simplified construction.

### 342. The self-embedding acts by elliptic real multiplication under an exact faithful functor

Status: proved/agent. No independent audit or owner check.

Statement: Over an algebraically closed field the five-level union heart admits an exact faithful functor to the tilt of coherent sheaves on any elliptic curve at θ=1−1/λ. It takes the twist to the spherical twist around O followed by tensoring with any prescribed line bundle of degree −σ, and has numerical action 4σ(−p,b) in rank-degree coordinates. It extends to conservative t-exact enhanced functors on the derived heart, dg matrix unions and the large-shift union, with thickly generating image. Over ℂ the target heart identifies with holomorphic bundles on a noncommutative two-torus.

Evidence: [The two modifications, path equation, fixed vectors and elliptic functor](notes/2026-12-16-200714-an-exact-faithful-functor-to-an-irrational-tilt-of-any-elliptic-curve.md)

Dependencies: 258, 261, 262, 314, the scalar units and single path prescription in Part 1 of the simplified construction, and the results of Seidel–Thomas and Polishchuk cited in the note.

### 343. An elliptic family of periodic two-term blocks

Status: proved/agent. No independent audit or owner check.

Statement: Under 342, taking Hom after translation and a degree-zero twist gives a family K_z of bimodule complexes over E², for E the elliptic curve. Substitution takes K_z to K_{g⁻¹z}. Off the explicit exceptional divisors the matrix is the elliptic triple Massey product (5) between path entries. Ordered bases of large prime torsion give finite orbits and hence invariant pure two-term blocks. Their ranks on a finite list of pairs measure the phase polygons of their elliptic images.

Evidence: [Conjugation, the Szegő matrix and the rank formula](notes/2026-12-16-201006-elliptic-szego-kernels-give-periodic-blocks-for-the-fully-faithful-lift.md)

Dependencies: 339, 342 and the conjugation and Massey product references cited in the note.

### 344. Stable pairs recover both elliptic parameters and the exact period

Status: proved/agent. No independent audit or owner check.

Statement: One can choose the functor in 342 so that the degree-zero ranks of 343 on two projective planes of stable modules of class (1,1) at p,o determine (x,y)∈E². Their images include varying triples of line bundles of degrees −2 and −3 and are unstable. The family is injective on isomorphism classes of kernels. Its exact periods under Γ are the periods under g, with periodicity precisely on torsion pairs.

Evidence: [Modifications of O³ and the two incidence tests](notes/2026-12-16-201423-stable-incidence-detects-both-elliptic-parameters.md)

Dependencies: 262, 342, 343.

### 345. An abelian surface of marked enhancements with hyperbolic return times

Status: proved/agent. No independent audit or owner check.

Statement: The square-zero extensions (1) give proper enhanced categories with the same marked union heart, Euler form and heart amplitude at most three. An equivalence inducing Φ^l from z to z′ exists iff z′=g^l z. On the initial finite stage the exact lift periods of F are the periods under g, and all torsion parameters yield ordinary asymmetric algebras. The reduced partial diagonals vary algebraically with uniformly bounded projective sizes, with unbounded periods and, over ℂ, very general aperiodic points even on the same lists.

Evidence: [Square-zero enhancement, marked rigidity and fixed point counts](notes/2026-12-16-201606-an-abelian-surface-of-marked-enhancements-and-their-periods.md)

Dependencies: 315, 342–344.

### 346. Orthogonal projections onto relations in a complex self-embedding

Status: proved/agent. No independent audit or owner check.

Statement: Over ℂ there is a directed finite-dimensional input with positive unimodular wide self-embedding, bounded second extensions on iterates of every fixed pair, finite recognition and the path data of claim 340. In its presentation the tests on an interval are orthogonal projections onto the entire relation space. Restriction along nested intervals gives compatibility of assignments with all line identities. This yields the ordinary GSC counterexample by claim 340.

Evidence: [The projection construction and the second extensions](notes/2026-12-20-193501-orthogonal-projections-onto-relation-spaces-in-a-complex-counterexample.md)

Dependencies: 340.

### 347. Rigid rational matrices and a multiplication table on three active slots

Status: proved/agent. No independent audit or owner check.

Statement: For fixed numbers of based tensor factors and prescribed rational matrices on their subproducts, a fixed finite system of quadratic equations over ℂ has a representation generating the full matrix algebra after adjoining auxiliary factors. It includes the prescribed matrices extended by identities and is infinitesimally rigid with arbitrary multiplicities. The system is independent of dimensions and entries. Applied to the line category this gives another input for 340 in which the residual errors on line products are ordinary Hochschild cocycles.

Evidence: [Rigid operators and the multiplication table](notes/2026-12-20-195644-reading-the-multiplication-table-with-three-tensor-factors.md)

Dependencies: 340, 346.

### 348. A lifting criterion using only entries that read single arrows

Status: proved/agent. No independent audit or owner check.

Statement: In 340, with the same multiplicities and scalar units, the path prescriptions can be replaced by (1) and (2) of the note with sufficiently many spare common positions. These read one old arrow at a time in a single entry and apply to both 346 and 347. The Euler assertion uses the divisibility for the four exchanges of the note.

Evidence: [Two triangular coordinate changes inside the two-term elimination](notes/2026-12-20-200605-a-change-of-basis-replaces-the-paths-that-read-themselves.md)

Dependencies: 340.
