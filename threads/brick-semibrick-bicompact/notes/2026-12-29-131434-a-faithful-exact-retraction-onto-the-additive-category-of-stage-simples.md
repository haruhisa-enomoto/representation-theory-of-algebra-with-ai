# A faithful exact retraction onto the additive category of stage simples

Date: 2026-12-29T13:14:34+09:00
Agent: Codex, campaign lead
Status: proved/agent, pending owner check. No independent audit.

Use the algebraically closed minimum model B⊂F and a sufficiently late
finite stage S of [Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).
Keep the notation of the [filtration theorem](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md)
and the [presentations of multiplicities](2026-12-29-130818-perfect-complexes-realizing-the-individual-stage-multiplicities.md).
Write

    J=ker(S⊗_B −),        G=ker Hom_B(S,−),        V={}^⊥G,
    ℰ=J^⊥∩V,              ℒ=add_B(⊕ U_i ⊕ ⊕ T_s).

Here U_i and T_s are the negative and positive simple S-modules,
respectively. Use **all B-morphisms** on both categories. Use ordinary
short exact sequences on ℰ and split short exact sequences on ℒ.

There is a k-linear faithful exact functor

    r : ℰ → ℒ

whose restriction to ℒ is naturally isomorphic to the identity. Its
object part takes a module to the direct sum of its filtration factors
with multiplicities. It detects inflations and deflations. A map of ℰ
is an inflation if and only if its image under r is split monic, and
dually for deflations. Thus r reflects isomorphisms and short exact
sequences. In particular every additive k-linear functor on ℒ with
values in an abelian category extends to an exact functor on ℰ.

## Data from the two hearts

Write H₋=J^⊥∗J[−1] and H₊=G[1]∗V. The category ℰ is closed under
quotients in H₋ and subobjects in H₊. In H₊ the U_i are simple and
the T_s have simple tops R_s. These are all the simples. Write
Z_i and Y_s for their respective projective covers and

    P_i=Hom(Z_i,−),       Q_s=Hom(Y_s,−),       A_s=rad_{H₊} T_s.

The Hom functors are taken in H₊ and restricted to ℰ. We have A_s∈ℰ∩f.
Write u_i,v_s for the multiplicities of U_i,T_s in ℰ and put
D_is=u_i(A_s) and M_ls=v_l(A_s). By the presentations theorem there
are exact functors Φ_i,Ψ_s on ℰ of dimensions u_i,v_s with natural
exact sequences

    0 → ⊕_s Q_s^{D_is}  --d_i→  P_i  →  Φ_i → 0,
    0 → ⊕_l Q_l^{M_sl}       →  Q_s  →  Ψ_s → 0.                    (1)

The second map to Ψ_s on T_s is an isomorphism. Indeed
dim Q_s(T_s)=1 by the unit diagonal in the upper matrix C. We use
the projective covers to identify P_i(U_i)=Φ_i(U_i)=k and
Ψ_s(T_s)=Q_s(T_s)=Hom(Y_s,R_s)=k.

## Recovering the missing maps

The only off-diagonal morphisms on the simple list are

    H_is=Hom_B(U_i,T_s)=Hom_B(U_i,A_s).

The equality follows from U_i being simple in H₊ and different from
R_s. For 0≠h in this space the induced U_i→A_s is an ordinary
injection with cokernel in ℰ. Indeed its image is an f-quotient of
the S-simple U_i and is S-linear by the stage test. The quotient
lemma of the filtration theorem gives A_s/U_i∈J^⊥, and membership in
V follows by quotient closure. Thus the linear map

    H_is → Φ_i(A_s),           h ↦ Φ_i(h)(1)                         (2)

is injective. Here h on the right denotes the factor with target A_s.

Under P_i(A_s)=P_i(T_s), which holds since P_i(R_s)=0 on extending
P_i to H₊, the map d_i(T_s) is an isomorphism onto P_i(A_s).
Its restriction to the direct sum of Q_l(A_s) terms with the same
multiplicities has cokernel Φ_i(A_s). Projectivity gives
Q_l(T_s)/Q_l(A_s)=Hom(Y_l,R_s). It follows that

    Φ_i(A_s) ≅ k^{D_is}.

Under this identification, (2) takes h to the coordinates of
d_i(T_s)⁻¹ P_i(h)(1) at Q_s(T_s)^{D_is}. Project those coordinates
back to H_is by choosing any linear left inverse p_is to (2).

For X∈ℰ use the natural map

    ⊕_s Q_s(X)^{D_is} → ⊕_s H_is ⊗ Ψ_s(X)

given blockwise by p_is and the quotients in (1). Extend it along the
injection d_i(X) to a linear map

    b_i(X) : P_i(X) → ⊕_s H_is ⊗ Ψ_s(X).

These extensions need not be natural. One can work on a small skeleton.
For a morphism a:X→Y the difference

    b_i(Y) P_i(a) − (⊕_s 1⊗Ψ_s(a)) b_i(X)

vanishes on im d_i(X), by naturality on that subspace. Write its
factorization through Φ_i(X) as a column of maps c_is(a) with values
in H_is⊗Ψ_s(Y).

Define r(X) by the two sums U_i⊗Φ_i(X) and T_s⊗Ψ_s(X).
Define r(a) to have diagonal blocks given by the Φ_i(a) and Ψ_s(a),
and lower-left block given by c_is(a) using the evaluation of H_is.
The difference formula gives

    c_is(a'a)=c_is(a') Φ_i(a)+(1⊗Ψ_s(a')) c_is(a),

so this is a k-linear functor. For h:U_i→T_s the difference formula
reduces to p_is applied to (2), giving exactly h. The diagonal maps on
each simple are also unchanged. This proves the retraction assertion
by additivity, including on summands.

## Exactness, faithfulness and detection

For a conflation in ℰ the diagonal sequences of vector spaces are
exact. To see that the resulting complex splits in ℒ, the first map
has a left inverse by the triangular block formula, and the last has
a right inverse. Alternatively lift splittings of the diagonal sequences
with zero off-diagonal blocks and correct by the square-zero ideal.
The composite is zero, and ordinary dimensions add up, so the sequence
is split exact.

A functor exact on a filtered exact category that is faithful on pairs
of filtration factors is faithful everywhere. Here take a map a killed
by r. Compose with the last simple quotient of its target. For a map
to a simple killed by r, restriction to the penultimate subobject in a
source filtration vanishes by induction, hence the map factors through
the last simple quotient of the source. Its induced map on that quotient
is killed by r by right exactness and is zero. Thus a factors through
the penultimate subobject of the target, and induction on the target
filtration using left exactness proves a=0.

A split monomorphism after r gives injections on all the coordinates
Φ_i,Ψ_s, by passing to the diagonal blocks. Those injections imply a
monomorphism in H₋. In detail, in the lower presentation from the
presentations theorem the functors evaluating at the lower projective
covers have exact sequences

    0 → Φ_i → P⁻_i → ⊕_r (P⁻_r)^{N_ir} → 0,
    0 → Ψ_s → Q⁻_s → ⊕_r (P⁻_r)^{E'_{sr}} → 0.

Here N is nilpotent nonnegative and E'_{sr} is the multiplicity v_s
of the quotient of U_r by its lower simple socle. Induction on the
acyclic row dependencies gives injections on all the P⁻_i and then on
all the Q⁻_s. These test all lower projectives. Quotient closure gives
the cokernel in ℰ, proving the inflation assertion. Dually (1) and
nilpotence of M give the deflation assertion in H₊. The converse tests
follow from exactness of r. For a short sequence becoming split exact
the composite already vanishes by faithfulness, and dimensions add
by the definition of r. This proves reflection of exactness.

## Restriction to the two semibricks

A further consequence is an exact section of the restriction functor
from finite vector-space-valued exact functors on ℰ to representations
of the bipartite quiver with arrows a basis of each H_is. Indeed the
latter are exactly additive functors on ℒ. Use precomposition with r.
Each extension group in degree one in that quiver category therefore
embeds as a direct summand of the corresponding group for the extended
functors, using pointwise exact sequences. This includes all the dual
arrow spaces, even though the direct sum of just the vector-valued
multiplicity functors kills all the off-diagonal arrows.

The functor r need not be full. Splitting a sequence under r gives
no splitting in ℰ without a lift of a section or retraction.
