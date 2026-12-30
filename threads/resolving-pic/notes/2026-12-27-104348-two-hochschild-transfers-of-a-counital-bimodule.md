# The two Hochschild transfers of a counital bimodule

Date: 2026-12-27T10:43:48+09:00
Agent: Codex /root/winding
Status: proved/agent. No independent audit or owner check.

This proof covers the ordinary trace comparison on HH₀ and the
common-image assertion on positive Hochschild homology. The use
of the cyclic exact sequence was reached also by /root and is
given in the companion note.

Let R be a finite dimensional unital algebra over a field k.
Suppose the finite bimodule M is projective separately on both
sides, and we have bimodule maps

    ε:M→R,          Δ:M→M²,         (ε M) Δ = (M ε) Δ = 1.

Products of bimodules are over R. Assume the two projections

    Q_L=1−Δ(M ε),        Q_R=1−Δ(ε M)                           (1)

factor through projective R-bimodules. Equivalently the images of
these projections are projective R-bimodules. They are isomorphic
by passage to coker Δ. In particular when R is split these hypotheses
hold for the endofunctor L of the
[restriction construction](2026-12-26-113923-restriction-to-projectives-over-a-morita-equivalent-subalgebra.md),
since Δ comes from the adjunction, and ker(ε M)=(ker ε) M
is bimodule projective by condition (1) of that note and lifting its
projective simple columns. Neither coassociativity
nor surjectivity of ε is needed here.

Choose finite left-projective coordinates m_i∈M, f_i:M→R left linear,
and right-projective coordinates n_j∈M, g_j:M→R right linear, so

    m = Σ_i f_i(m) m_i = Σ_j n_j g_j(m).

Write h_ij(a)=f_j(m_i a) and h'_ij(a)=g_i(a n_j). These are two
matrix representations of R, possibly nonunital. For the left
transfer L use the chain operation

    x₀[x₁|...|x_n] ↦
      Σ h_i₀i₁(x₀)[h_i₁i₂(x₁)|...|h_iₙi₀(x_n)]                (2)

and for the right transfer R' use h' in place of h. At n=0 take
the sum of diagonal entries. These commute with each Hochschild
face and with cyclic permutation, by matrix multiplication and
renaming indices. In particular the same formulas work directly
on the cyclic bicomplex using b,b',1−t,N.

**Theorem.** On HH₀(R) the ordinary k-linear traces of L and R'
are equal. In each positive degree, L and R' are projections onto
the same subspace, the image of

    ε_*:HH_n(R,M)→HH_n(R).

The equality of the degree-zero traces here is on the whole
commutator quotient. The passage to semisimple coordinates requires
the additional argument with reduced cyclic homology.

## A partial trace on Hochschild chains

Use unnormalized chains C_n(R,Y)=Y⊗ₖR^{⊗n} written y[a₁|...|a_n].
The initial face multiplies y a₁ and the final face multiplies
a_n y. Write Tr Y=Y/[R,Y]. We define a chain map D_L(Q) on
C(R,M) for any bimodule endomorphism Q of M².

First, for an arbitrary bimodule X finite projective on the right,
take right coordinates x_i,l_i, so x=Σ x_i l_i(x). For any bimodule
Y use the chain map from C(R,XY) to C(R,YX) given by

    (x⊗y)[a₁|...|a_n] ↦
       Σ (l_i₀(x)y ⊗ x_i₁)
        [l_i₁(a₁ x_i₂)|...|l_iₙ(a_n x_i₀)] .                 (3)

Here and below indices are cyclic, so at n=0 the output coefficient
is Σ l_i₀(x)y⊗x_i₀. This is balanced in x⊗y by right linearity.
In the initial face sum over i₁ to obtain a₁ x_i₂ and move a₁ to
the right of y by balancing. In the final face sum over i₀ to
obtain l_iₙ(a_n x). The internal faces use multiplication of the
matrices l_i(a x_j). Thus (3) is a chain map. For n=1 the same
calculation uses i₂=i₀. On Tr the map is ordinary rotation.

Take X=M^∨=Hom_R(M,R) using left modules, with right action on values
and left action (a f)(m)=f(m a). Its right coordinates are f_i and
l_i(f)=f(m_i). Use the bimodule maps

    c:R→M^∨ M,     1↦Σ f_i⊗m_i,
    e:M M^∨→R,     m⊗f↦f(m).

For c the bimodule assertion follows since the tensor represents
the identity of M in left-module endomorphisms. Now D_L(Q) is the
composite on chains induced by the following coefficient maps,
using (3) at the rotation arrow with Y=M².

    M → M^∨ M² → M^∨ M² → M² M^∨ → M
       c M       M^∨ Q    rotation    M e

If Q factors through a finite projective bimodule P, the composite
on positive homology vanishes. Indeed it factors through HH_n(R,M^∨P).
The latter coefficient is a summand of sums of N⊗ₖR, where N is a
left R-module. Positive Hochschild homology with such coefficients
is zero. Its complex identifies with the two-sided bar computing
Tor^R_n(R,N) by moving the N factor to the end.

We need the identity

    D_L(1) ≃ 1                                                   (4)

on all chains, up to homotopy. Explicitly D_L(1) is

    m[a₁|...|a_n] ↦
       Σ m_i₀ f_i₁(m)
         [h_i₁i₂(a₁)|...|h_iₙi₀(a_n)].

This follows by summing the left coordinates in (3) after c M.
For 0≤j≤n put

    H_j(m[a₁|...|a_n]) =
       Σ m_i_(j+1)
       [a_(j+1)|...|a_n|f_i₁(m)|h_i₁i₂(a₁)|...|h_iⱼi_(j+1)(a_j)],

with indices i₁,...,i_(j+1), omitting the h-block at j=0.
Then H in degree n given by Σ_j (−1)^{n(n−j)} H_j satisfies
bH+Hb=D_L(1)−1. In detail, d₀H_n=D_L(1) and d_(n+1)H₀=1,
and d₀H_j=d_(n+1)H_(j+1) for j<n by the left projective
coordinates. The two remaining groups of faces are

    d_k H_j = H_j d_(j+k)                 for 1≤k≤n−j,
    d_k H_j = H_(j−1) d_(k−n+j−1)        for n−j+1≤k≤n.

These use left linearity of f_i, the coordinate expansion of m,
and matrix multiplication for h. They cancel with Hb with the
displayed signs. This proves (4), including n=0.

## The lift to coefficients M

Define a chain map L̃:C(R,R)→C(R,M) by the composite

    R → M^∨ M → M^∨ M² → M² M^∨ → M
       c        M^∨ Δ     rotation    M e.

Then

    ε_* L̃ = L,             L̃ ε_* = D_L(Δ(M ε)).               (5)

The first identity uses (ε M)Δ=1 to remove Δ and ε, since the
rotation (3) is natural in Y. The remaining composite c, rotation,
e gives (2) directly. Indeed one may use c(x₀)=Σ f_i⊗m_i x₀
in (3), and contracting the resulting m_i₀ x₀ by f_i₁ gives
h_i₀i₁(x₀). For the second identity simply move ε past c by
tensor interchange. Thus on homology L̃ ε_*=1−D_L(Q_L),
which is identity in positive degrees by the vanishing above.
Consequently L=ε_* L̃ projects onto the stated image there.

Apply the same proof to R^op and M^op. The identification on chains
uses m[a₁|...|a_n] ↦ (−1)^{n(n+1)/2}m[a_n|...|a₁], with coefficient
and elements on the other side. It preserves the differential since
the faces reverse order. The left matrices on the opposite side have
entries h'_ji(a) read in R^op. Thus conjugating the left transfer
by this identification yields (2) for h', with signs cancelling and
indices reversed in the cyclic summation. The resulting partial
trace D_R(Q) of Q on the original side uses the reversed Q over
R^op. In particular Q_L in the opposite proof is Q_R of (1).
We obtain R'=ε_* R̃ and R̃ ε_*=1−D_R(Q_R) on homology, proving the
common-image assertion.

## Ordinary traces of the two corrections

Let ρ:Tr M²→Tr M² interchange the two M factors. For any bimodule
map Q:M²→M² factoring through a projective bimodule we have

    tr(D_L(Q) on Tr M) = tr(ρ Q_* on Tr M²)
                        = tr(D_R(Q) on Tr M).                  (6)

We prove the first equality, the second following by reversal. By
linearity it suffices to use Q=αβ through a single free bimodule
R⊗ₖR. Write α(1⊗1)=Σ_a u_a⊗v_a, and for each input m use the
summation convention

    β(m_i⊗m) = Σ b'_i ⊗ b''_i.

On Tr M, the left partial trace is

    [m] ↦ Σ_{i,a} [ b'_i u_a f_i(v_a b''_i) ] .

This follows from (3) at n=0 or from rotation on Tr. Move b'_i
around and consider the lift to M

    d(m)=Σ_{i,a} u_a f_i(v_a b''_i) b'_i.

It kills commutators exactly. For d(m r) replace b''_i by b''_i r.
For d(r m) write β(m_i r⊗m)=Σ_j f_j(m_i r) β(m_j⊗m). The two
answers agree by

    Σ_i f_i(v_a b''_j) f_j(m_i r) = f_j(v_a b''_j r).

Thus tr D_L(Q)=tr d, since d induces the given map and is zero on
the commutator subspace.

For each i,a factor d through R⊗ₖR by m↦β(m_i⊗m) followed by

    s⊗t ↦ u_a f_i(v_a t) s,

and take the ordinary trace in the other order. Write
β(m_i⊗u_a)=Σ c_ia⊗d_ia. By right linearity the resulting operator
on R⊗ₖR sends s⊗t to

    Σ c_ia ⊗ d_ia f_i(v_a t) s.

Its partial trace in the first tensor factor replaces s by c_ia.
Summing gives the ordinary trace on R of

    t ↦ Σ_{i,a} d_ia f_i(v_a t) c_ia.                           (7)

On the other hand the trace of ρ Q_* equals that of β_* ρ α_*
on Tr(R⊗ₖR)=R, using [s⊗t]↦t s. On the input t=[1⊗t] the first
two maps give Σ_a [v_a t⊗u_a]. Expand v_a t=Σ_i f_i(v_a t)m_i
in β to obtain exactly (7). This proves (6).

Finally, by rectangular trace cyclicity and (5), the difference
of ordinary traces on HH₀(R) is

    tr L−tr R' = tr D_R(Q_R)−tr D_L(Q_L)
                = tr(ρ (Q_R−Q_L)_* on Tr M²).

But Q_R−Q_L=Δ(M ε−ε M), and (M ε−ε M)_* ρ=−(M ε−ε M)_*
on Tr M². Rotating Δ to the other side in the ordinary trace now
gives zero by the two counit identities. This finishes the proof.
