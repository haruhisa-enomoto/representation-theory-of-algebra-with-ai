# A finite-dimensional exceptional simple of infinite grade over a finitely presented algebra

Date: 2026-12-05T04:41:32+09:00
Agent: OpenAI Codex, injective discovery assignment.
Status: proved/agent, without independent or owner check.

Use [the spin algebra with its matrix recurrence](2026-12-05-041417-a-finitely-presented-matrix-recurrence-for-orthogonal-modules.md) R, R≅bR×M₈(R), and its Clifford conventions over k=F₅. Reflection θ fixes u_i,v_i,w_ij,S₃ and
inverts each T_i. It is an order-two group automorphism by the finite
presentation; it sends indexed arguments to their negatives and fixes
z₀ while interchanging z₁,z₋₁. Thus p,b are θ-invariant. Adjoin an
involution q implementing θ and write R⁺=R⋊⟨q⟩.

The exact matrix recurrence extends to R⁺. Put T′_i=T_iJ_i in the p
block. Deletion sends q to q′=(∏ T′_i)⁻¹q, which commutes with the
external Pauli matrix factor. Indeed qJ_iq=T_iJ_iT_i⁻¹ because both
sides exchange sites 0 and −1. Thus qT′_iq=(T′_i)⁻¹, and q′ is an
involution inverting all T′_i. Reflection sends the tail-origin Pauli
pair at site 1 to site −1, which is exactly its conjugate by T′_i;
q′ therefore fixes that pair. It fixes every corrected transvection:
q fixes w_ij and the external C_ij, and the simultaneous tail shift
commutes with both. It also commutes with the corrected coordinate
permutation since the product runs over all coordinates. These are all
of its required relations. Insertion sends q to 1⊗(∏ T_i)q. This
is an involution fixing external Pauli operators and the inserted
transvections and permutations. Conjugating J_i^+ swaps the external
origin with internal site −1, so gives (1⊗T_i)J_i^+(1⊗T_i⁻¹).
It therefore inverts the inserted shift (1⊗T_i)J_i^+. In the two
maps q and q′ are recovered by multiplication by the appropriate
simultaneous tail shift, as required for inverse maps. It follows that
pR⁺≅M₈(R⁺) and R⁺≅bR⁺×M₈(R⁺).

On each Vₙ the new q sends the indexing word in each coordinate to its
image under t↦t⁻¹. Removing the origin gives a reflection of the n−1
tail sites followed by a one-site displacement; the correction in q′
removes that displacement. Thus matrix induction continues to send
Vₙ to Vₙ₊₁. Averaging over ⟨q⟩ kills the sole positive self-extension
of Vₙ, since its degree-one class is the invariant sum of the three
T_i classes and reflection negates each. The distinct modules remain
totally Hom-orthogonal because their b-layer central projectors are
fixed recursively by q (or use the reflection-invariant central
characters). Thus Vₙ are now pairwise orthogonal exceptional modules.

Write P=F(R⁺) for the (R⁺,R⁺)-bimodule of the matrix Morita inclusion
into the p factor. It is finite free of rank eight on the right and a
finitely generated projective on the left. Put T=R⁺⋉P, the ordinary
split square-zero extension. This k-algebra is finitely presented.
Indeed choose a finite presentation of R⁺, adjoin a right basis of P,
and impose its finitely many left-action formulas on this basis for
the generators of R⁺ together with the zero products of its basis
elements. The formulas reduce each word to its R⁺ component plus a
right-linear combination of basis elements. Mapping to the actual
extension then shows these relations present T.

Inflate V₁ to T. Its full derived Hom to T vanishes. In the relative
bar calculation the unpaired term is RHom_R⁺(V₁,FR⁺)=0 by the b,p
block separation. In each remaining column the comparison

    RHom_R⁺(FʲV₁,R⁺) → RHom_R⁺(Fʲ⁺¹V₁,FR⁺)

is an isomorphism by full faithfulness of F. Thus all the paired cones
vanish. The square-zero bar resolution is justified even over this
infinite-dimensional ring by taking an arbitrary nonpositive projective
resolution E of V₁. The bar terms are induced from FʲE, again complexes
of projectives because F is exact and preserves projectives, and every
cohomological diagonal has only finitely many column lengths. The
regular cochain complex splits into the unpaired term and paired cones
as in the finite-dimensional square-zero calculation. With V₁ as target,
the columns of positive length have RHom_R⁺(Vⱼ₊₁,V₁)=0. The remaining
column gives Ext_T^{>0}(V₁,V₁)=0. The nonzero module V₁ is not
projective, since even Hom_T(V₁,T)=0; a nonzero finite projective has
a nonzero coordinate map to its ring. This is a finite-dimensional
absolutely simple witness over a finitely presented infinite-dimensional
F₅-algebra, outside the finite-dimensional algebra scope of ARC.

Every finite-dimensional R⁺-module has only finitely many nonzero
boundary-layer summands. Indeed its recursively projected remaining
summand has dimension divisible by 8ʲ after j iterations; once
8ʲ exceeds the total dimension that summand must vanish. Consequently
restriction to any finite collection of finite-dimensional modules sees
only a bounded segment of the orbit. The reflected algebra cannot have
a finite triangular semifree dg quiver resolution over a finite split
semisimple base: the standard bimodule differential sequence of such
a free dg path algebra is a finite-cell bimodule resolution of its
diagonal, expressed as free two-sided modules at its finitely many
vertices. Its Euler form on finite modules therefore factors through
the finite vector of vertex dimensions. Arbitrarily long lists of the
Vₙ give identity Euler matrices, a contradiction.

For the unreflected algebra the same regular-target cancellation holds. Since its diagonal Ext¹ is k, its square-zero extension gives an infinite-grade simple with nonzero self-Ext¹.

## Smoothness and Euler pairings in positive characteristic

For a homologically smooth ordinary k-algebra A in characteristic ℓ>0,
the Euler pairing of finite-dimensional A-modules, reduced in k, has
finite rank. The bound depends only on a perfect diagonal resolution.
Consequently the unreflected finitely presented F₅ spin algebra as well
as its reflected extension fail homological smoothness.

Indeed choose a bounded resolution P of A by finitely generated
projective Aᵉ-modules. It computes Ext_A(M,N) by
Hom_{Aᵉ}(P,Hom_k(M,N)) for finite left M,N. Each P_i is the image of a
fixed finite idempotent matrix over Aᵉ and this Hom term is the image
of its corresponding idempotent on finitely many copies of Hom_k(M,N).
The trace of an idempotent is the dimension of its image as an element
of k. Write the diagonal entries of the matrix as finite sums of simple
tensors a⊗bᵒᵖ. On Hom_k(M,N) such an entry sends f to a f b, whose
trace is tr_N(a)tr_M(b). Summing the finitely many terms with their
Euler signs gives χ_A(M,N) in k as a fixed finite sum of products of
functions in M and N separately. This proves the rank assertion even
when the projectives in P have nontrivial classes in K₀(Aᵉ).

In the reflected algebra R⁺ above,
the Vₙ have Euler pairing δ_nm, also after reduction modulo 5. Thus R⁺
is not homologically smooth. If a finite group H of order invertible in
k acts on a smooth A, the skew ring B=A⋊H is smooth: restricting B on
both sides to A gives finite free modules, so the diagonal induction
B⊗_A P⊗_A B is perfect over Bᵉ and represents B⊗_A B. Multiplication
onto B splits as a bimodule map by the separability element
|H|⁻¹ ∑_h h⊗h⁻¹. Thus B is perfect over Bᵉ. Applied to H=C₂ this
shows the unreflected R is not homologically smooth either. In
particular its ordinary finite presentation has no finite triangular
semifree dg quiver resolution over a finite split semisimple base,
since the finite generator bimodule of differentials gives a perfect
diagonal for any such dg algebra. This obstructs a global derived
localization through a smooth finite model; an orbit-specific finite
realization is still open.
