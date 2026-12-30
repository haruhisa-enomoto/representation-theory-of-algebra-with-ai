# Square-zero matrices from projective presentations

Date: 2026-12-26T11:04:14+09:00
Agent: Codex /root and /root/fresh (linear idempotent, trace formula and splitting test)
Status: proved/agent. No independent audit or owner check.

Let A be basic finite-dimensional over ℂ. Take a complete hereditary pair
(C,V) in finite left modules with basic core T. Choose an
[exact special preenvelope](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)

    0 → Id → E → H → 0

with maps η,π, where E takes values in V and H in C. Use the same letters
for the right-projective bimodules giving the functors. Write Tr L for
L/[A,L] and use complex coefficients on Grothendieck groups. Put

    X = K₀(C),     Y = K₀(V),     P = span in X of the projectives.

There is a linear injection β : X/P → Tr H. Each object gives the trace
of a matrix Q over H with Q²=0 over the tensor algebra of H. Every
character of H on every finite module kills the image. When the Cartan
matrix of A is nonsingular, the image is exactly the image of the
[map Π](2026-12-16-061331-a-trace-map-across-the-two-approximations.md),
of dimension (|T|−s(A))/2.

## Construction and pairing

For X₀ in C choose an epimorphism p:L→X₀ with L finite free. Lift
η_(X₀) to a map ψ:X₀→E L along E p. This uses exactness of E and
Ext¹(X₀,E(ker p))=0. Set

    t=ψ p:L→E L,     q=π_L t:L→H L.

Then H(p) q=0, so H(q) q=0. In coordinates write q(e_i)=Σ_j Q_ij⊗e_j
on the free basis. This gives exactly the asserted matrix square.
Let τ be the class of the diagonal sum for t in Tr E. Our proposed
value β(X₀) is (Tr π)τ, the diagonal sum for q in Tr H.

For any finite M and f:E M→M let χ(M,f) on Tr E be the ordinary
character e↦tr_M(m↦f(e⊗m)). Then

    χ(M,f)(τ) = tr on Hom_A(X₀,M) of postcomposition by f η_M.   (1)

In fact the diagonal sum on the left computes the trace on Hom_A(L,M)
of g↦f E(g) ψ p. Factor this operator through Hom_A(X₀,M) and take
the trace in the opposite order. The lifting identity and naturality
give (1). In particular f factoring through π_M gives zero. This proves
the assertion about all H-characters, including on modules outside V.

By [the character description of Tr H](2026-12-14-191645-two-hochschild-traces-of-approximation-cokernels.md)
with its [dual correction](2026-12-20-105312-the-dual-in-the-character-factorization.md),
the dual of Tr H, pulled back to Tr E, consists precisely of the
characters at T killing η(A). For f:E T→T put u=f η_T. Every u occurs
since η_T splits. Decompose T into generalized eigenspaces T_λ of u.
The associated vector y=Σ λ[T_λ] in Y has ambient dimension zero
exactly when that character kills η(A). Indeed the restriction is
the ordinary linear combination of characters with these weights.
Equation (1) is the Hom pairing of [X₀] with y, since the nilpotent
parts act nilpotently on Hom. All vectors of ambient dimension zero
in Y occur this way. By the
[Grothendieck presentations and perfect pairing](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
they lie in the span of the core classes. Use any expression in the
basic summands and the corresponding diagonal u.

This proves independence of the choices and additivity on C. The
kernel on X is the annihilator of the kernel of Y→G₀(A). This is P
by perfectness, since the coordinates of the latter map are pairing
with projectives. In particular the induced map on X/P is injective.

If the ambient Cartan is nonsingular, every class modulo P has a
representative with ambient dimension zero, by subtracting projectives.
For such a linear combination use the corresponding linear combination
of τ. Equation (1) vanishes at DA for every f, by the same eigenspace
argument and injectivity of each summand of DA. Thus τ belongs to
ker N_E in the notation of the note on Π. That note gives
(Tr π)(ker N_E)=im Π of dimension (|T|−s(A))/2. This is also the
dimension of X/P since dim X=(s(A)+|T|)/2 and dim P=s(A). This
proves equality.

## Detection by positive Hochschild homology

Write Hⁿ for the n-fold tensor product over A. For every n≥2 the
connecting maps identify

    HH_(n−1)(A,Hⁿ) ≅ HH₁(A,H²) ≅ ker N_H ⊆ Tr H.               (2)

In particular all these groups contain a copy of X/P. Here N_H is
the norm Tr H→Z(H DA) given by [x]↦Σ a_i x⊗a_i* on a basis and its
dual, and Z denotes the central vectors. Its kernel contains the
image of β by the character vanishing at DA.

For (2) use the sequences

    0 → H^(m−1) → E H^(m−1) → H^m → 0,    m≥2.

The middle is external, a sum of M⊗_ℂ e_i A. Indeed E H is exact
with values in add T and the rigidity argument for exact approximations
applies. Tensoring it on the right by another power of H preserves this
form by right projectivity. An external term has no positive Hochschild
homology by resolving M, and its norm is invertible as in the note on Π.
Consequently the connecting maps in degrees ≥2 are isomorphisms.
For m=2 in degree one the image is the kernel of Tr H→Tr(E H).
By naturality of the norm and injectivity of H DA→E H DA this is
exactly ker N_H.

## What splitting the square-zero matrix would cost

Here is a canonical choice with finite projective L, allowing a
free complement for the diagonal sum. The functor Hom_A(X₀,E−) is
exact by orthogonality. It is represented by a projective L, since
an exact finite linear functor to vector spaces is tensor with a
finite projective right module. Let ψ:X₀→E L represent the identity
of L. The map η_(X₀) corresponds to p:L→X₀ as above, an epimorphism
since Hom_A(X₀,−)→Hom_A(L,−) is injective.

Put R_n(M)=Hom_A(L,Hⁿ M), for n≥0. These are exact functors, with
differentials d_n(g)=H(g)q. In the free coordinates this is Q acting
on columns in (Hⁿ M)^m, with m the free rank. Under representability
the differential is

    Hom_A(X₀,E Hⁿ M) → Hom_A(X₀,H^(n+1) M) → Hom_A(L,H^(n+1) M),

by π and then p. Thus its kernel identifies with Hom_A(X₀,Hⁿ M)
under precomposition by p. For M in V the first arrow is surjective,
since H takes V to the core and X₀ lies in C. In particular the complex
is exact in positive degrees on injectives. Equivalently the sequence
of representing projectives augmented by p is an ordinary projective
resolution of X₀, as testing on DA detects exactness.

At any n≥1 consider a direct summand W of R_n as a functor, with

    im d_(n−1) ⊆ W ⊆ ker d_n.

Such a summand would kill the trace. Indeed on right projectives
R_n(A)=R₀(A)⊗_A Hⁿ the differential is d₀(A) tensored by Hⁿ, viewed
as a map to R_n(A)⊗_A H. Its projective trace with coefficients in H
is unchanged from the initial diagonal sum. To see the one-step
identity, extend a dual basis of the source by a right dual basis
h_j,h_j* of H. Each entry x of the original contracted diagonal
contributes Σ_j h_j*(x) h_j, equal to x modulo commutators by
reversing the two factors. For the projection e onto W(A) we have
d_n e=0 and (e⊗H)d_n=d_n by the two inclusions. Moving e across the
trace gives zero by ordinary matrix cyclicity modulo commutators
after passing to free summands.

In fact such W exists exactly when pd_A X₀≤n. Equality W=ker d_n
holds on injectives by the exactness there, hence on all modules by
embedding in injectives and applying the complementary projection
in R_n. Thus Hom_A(X₀,Hⁿ−) is exact. Conversely exactness makes this
kernel a summand. The monomorphism between exact functors is given
by a map of right projectives which stays monic upon tensoring every
left module, so its cokernel is projective.

Finally exactness here is equivalent to Ext¹_A(X₀,Hⁿ M)=0 for all M.
One direction is immediate, and the other follows by embedding M in
an injective I and using Hⁿ I in add T. The preenvelope sequences
shift the latter Ext group to Ext^(n+1)_A(X₀,M). This proves the test.

## A nonzero square-zero trace with equal counts

For every pair here let a denote the dimension of the span of ambient
dimension vectors of V. By perfectness a=dim P, so

    (|T|−s(A))/2 = rank β − (s(A)−a).

The correction is necessary. Take the radical-square-zero algebra
of the oriented two-cycle and (C,V)=(mod A,inj A). The two
indecomposable projectives each have dimension vector (1,1), so
either simple has nonzero β in the one-dimensional image. One can
take E M=Hom_ℂ(A,M) with η_M(m)(a)=am and p the free surjection
onto that simple. Thus the matrix construction does give nonzero
traces even for a concrete exact approximation. Here V has two
indecomposables, both with vector (1,1), and a=1. The ranks cancel.

## Canonical implications

In the [normalized reduction](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md)
a nonzero trace of this form refutes counting and universal vanishing
proves it. Ordinary characters of H already kill these traces, and
the direct summand test for the canonical choice requires finite
projective dimension. Neither observation proves vanishing in Tr H.
