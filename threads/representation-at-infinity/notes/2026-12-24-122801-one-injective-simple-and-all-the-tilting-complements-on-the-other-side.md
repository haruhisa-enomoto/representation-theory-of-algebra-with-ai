# One injective simple and all the complements on the other side

Date: 2026-12-24T12:28:01+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Consider two very different operations.

* Start with an injective simple U on the left and take
  successive kernels of projective covers.
* On the right leave out the projective DU and look for
  all the indecomposable ways to complete the remaining
  projectives to a tilting module.

Here they give a forward and a backward sequence determined
by the **same** minimal resolution. The two sequences can
carry every compact metric homeomorphism in the limits of
their normalized Hom profiles, with the action reversed
between the two sides. Every member on either side is
indecomposable and has zero positive self-Ext. Even the
normalized dimension vectors converge on both sides.

## 1. Statement

Over any field there exist a finite-dimensional algebra A
and a one-dimensional injective simple left module U with

    RHom_A(U,A)=0.

In particular U violates Strong Nakayama, Generalized Nakayama
and Auslander–Reiten on the left. Let eA=DU and P=(1−e)A.
Then P is a projective Wakamatsu tilting right module which
is not tilting. Define

    Z_n=Ωⁿ U,                  M₀=eA,         M_{n+1}=Tr Z_n.

The transpose uses a minimal projective presentation with
no extra projective summands. The following hold.

1. The Z_n are nonprojective of infinite pd, with
   Ext^{>0}(Z_n,A⊕Z_n)=0. The M_n are **all** indecomposable
   tilting complements of the basic version of P, one of
   each pd n. There is an actual isomorphism Ω M_{n+1}≃M_n
   for every n≥0. For n≥1 the only nonzero positive regular
   Ext of M_n is U in degree n.
2. The Z_n and M_n are absolutely indecomposable. The Z_n
   are pairwise orthogonal bricks in the stable category,
   and the same holds for the M_n with n≥1. For i>0,

       Extⁱ(Z_m,Z_n) = k if m+i=n, zero otherwise,
       Extⁱ(M_m,M_n) = k if m=n+i, zero otherwise.

3. For some integer b>1 both |Z_n|/b^n and |M_n|/b^n
   converge to positive constants, with |−| denoting
   k-dimension. The corresponding scaled classes converge
   in the real Grothendieck group. In particular taking
   dimension vectors alone cannot see the next assertion.
4. Write h_X for N↦dim Hom(X,N)/|X| on the appropriate
   side, with pointwise convergence. Use s for normalized
   minimal syzygy. With Σ={0,1}^{ℤ²} and τ the horizontal
   shift, there are continuous affine embeddings of Prob(Σ)
   into the two profile spaces, denoted Φ and Ψ, such that

       s Φ=Φ τ,                         s Ψ=Ψ τ⁻¹.

   For each probability μ there exist n_j→∞ with, at
   every fixed integer h,

       h_{Z_{n_j+h}} → Φ(τ^h μ),       h_{M_{n_j+h+1}} → Ψ(τ^h μ).

   Thus both sets of limits contain a compact invariant
   copy of **every** compact metric homeomorphism. The
   indices matching the two sides are the actual transpose
   pairs. In particular both directions concern one step
   of ordinary syzygy.

All modules and the resolution are fixed before selecting any
dynamics. A and U are obtained by a tensor product. One factor
makes the maps to the regular module vanish. The other prescribes
the iterated kernels. We will choose the second factor to grow
fast enough that only a bounded part of the first resolution
is needed to any fixed accuracy.

## 2. Two sides of an injective simple

Here take any A and one-dimensional injective simple U as
in the first assertion. Choose a minimal left resolution W_n
of U, n≥0. Then

    0 → W₀* → W₁* → W₂* → ⋯

is exact, where * is Hom into the regular module. W₀=Ae
and the positive W_n belong to add A(1−e), because
eA=k e and U is the simple top of Ae. Its successive
cokernels are the M_n starting with M₀=W₀*. This proves
all complement assertions by
[the grade cutoff](2026-12-24-122038-the-grade-of-a-quotient-counts-how-many-degrees-lift-to-modules.md#5-one-complement-in-each-degree)
for C=k. In particular each short step is a projective
cover on the right by minimality, and dualizing the finite
resolution again gives the assertion about regular Ext.
Degree-zero maps among the M_n modulo add P are the maps
between the k[n]. For n≥1 no nonzero scalar identity
factors through projectives, proving the stable assertion.

For the other side all positive regular Ext vanish by
dimension shifting. Syzygy is fully faithful on the
stable maps here. In fact for Ext¹(X,A)=0, stable maps
Ω X→Ω Y calculate Ext¹(X,Ω Y), by extending maps
through projectives across the cover of X. This is also
the stable Hom from X to Y, by the cover of Y. No syzygy
Z_{n+1} has a nonzero projective summand, as its projection
would extend across the cover of Z_n and split a nonzero
projective inside its radical. Thus the stable endomorphism
rings k give indecomposability. There are no maps U→Z_j
for j≥1 by the embedding in a projective, and the other
direction gives zero stably by injectivity of U. This
proves the stable orthogonality. The positive Ext formula
follows using stable maps from higher syzygies, valid by
the same Ext vanishing. A nonzero finite-pd module cannot
have all regular cohomology zero since its last minimal
term gives a nonzero top Ext. Thus all Z_n have infinite pd.

The endomorphism rings of all these indecomposables have
residue field k, since the ideal of maps through projectives
on each nonprojective lies in the radical and M₀ is simple
of dimension one. Extending the field preserves the Hom
spaces by scalar extension and preserves nilpotence of the
radical ideal. This proves absolute indecomposability.

## 3. Building the algebra

Take K and S the one-dimensional injective simple of
infinite grade given by
[the two orders of a cycle](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md). Fix a minimal
resolution D_i of S and choose constants C₀,r with

    |D_i|, |D_i*| ≤ C₀ r^i.

Such an exponential bound follows by using free covers
and their kernels at each step. Use
[the three-simple construction](2026-12-24-122544-every-polynomial-substitution-in-one-syzygy-with-two-simples-and-radical-cube-zero.md#5-the-forward-orbit-of-one-simple)
to choose H and a one-dimensional injective simple N
with the integer b there greater than r. Put

    A=K⊗ₖ H,                         U=S⊠N.

This is a one-dimensional injective simple by tensoring
the dual right projectives. With Q_j the minimal resolution
of N we take

    W_m=⊕_{i+j=m} D_i ⊠ Q_j.

The usual tensor differential gives a resolution by exactness
over a field. It is minimal since each differential lands in
the radical on one factor. The regular dual is the tensor
of the two dual complexes, exact since the first is exact.
The sums are finite in every degree. This proves the
hypothesis of §2.

Recall the data of the second resolution. There are finite
representations V_n=T^n V of the free algebra, |V_n|=b^n|V|,
and the old two vertices of H, numbered 0,1, with

    Ω^{n+1} N=X(V_n),             Q_{n+1}=H e₀ ⊗ V_n^b ⊕ H e₁ ⊗ V_n^a,

where a counts the variables including h of that construction.
The integer a here is independent of n. In particular for j≥1

    [Q_j]=b^{j−1}[Q₁]

already in the split projective group, and similarly after
dualizing. For j≥2 the differential Q_j→Q_{j−1} is given by
fixed matrices of polynomials on V_{j−2}. Indeed it is the
kernel inclusion of §3 of that construction preceded by the
cover using the specified tops. The blocks on V_{j−1}
are read by substituting T on V_{j−2}. Any fixed finite
window of differentials sufficiently far along is therefore
given by fixed polynomials on the earliest input for the
window.

## 4. Sizes and dimension vectors

It follows that [W_m]/b^m and [W_m*]/b^m converge in the
real projective groups by summing the terms with i fixed
and j=m−i. The tail i>t is bounded in dimension after
scaling by

    C₁ ∑_{i>t} (r/b)^i,

including the term j=0 by increasing C₁. Each of the two
limits has positive total dimension from its i=0 term.
In the ordinary Grothendieck groups,

    [Z_{m+1}]+[Z_m]=[W_m],             [M_m]+[M_{m−1}]=[W_m*]   (m≥1).

Thus both scaled sequences of module classes converge. For
instance [M_m]/b^m is obtained by subtracting 1/b times
the preceding scaled value from [W_m*]/b^m. The absolute
value of this coefficient is less than one, giving limit
b/(b+1) times the limiting projective class after passage
to the ordinary group. For Z the factor is 1/(b+1).
Both limiting dimensions are positive.

## 5. Reading all tests with a controlled error

Write d_X(Y)=dim Hom(X,Y). For a fixed left target Y and
a fixed right target Y' we have

    d_{Z_m}(Y)     = dim ker[Hom(W_m,Y)→Hom(W_{m+1},Y)],
    d_{M_{m+1}}(Y')= dim ker[Y'⊗_A W_{m+1}→Y'⊗_A W_m].                 (2)

The second equality uses Hom(W_j*,Y')≃Y'⊗_A W_j. Hence the
same single differential suffices for the two calculations.

Choose μ in Prob(Σ). By
[the simultaneous convergence theorem](2026-12-24-122256-one-exact-tensor-operation-with-a-finite-starting-module-and-universal-limits.md),
take q_j tending to infinity with

    r_{V_{q_j+h}}/|V_{q_j+h}| → J(τ^h μ)

for every fixed integer h, using the embedding J there.
Take n_j=q_j+1 in the statement. First use m=n_j. Divide
both dimensions in (2) by b^m. Discard the rows and columns
belonging to i>t in §3. The change in a kernel dimension
is bounded by the discarded source and target dimensions
together. Thus by §4 the scaled error on each test tends
to zero with t uniformly in m.

For fixed t and m large, every remaining block of (2)
is given by constant matrices and action polynomials on

    V_{m−t−1}=V_{q_j−t}.

Indeed the smallest second-factor differential index needed
is m+1−t, and the terms themselves have the stated projective
form. Maps involving D_i use only fixed matrices and the
tensor signs, which can be taken to depend just on i. For
Hom one can transpose the full scalar matrix to use input
ranks. The tests on these truncated blocks divided by b^m
are thus fixed linear combinations of normalized matrix
ranks on this input, since |V_{m−t−1}|/b^m=b^{−t−1}|V|.
They converge to continuous affine functions of μ. The
error just proved, independent of μ, shows the same for
the untruncated tests. Dividing instead by |Z_m| and
|M_{m+1}| uses only the fixed positive limits of §4.
We obtain continuous affine maps Φ,Ψ as in §1.

For m=n_j+h the identical calculation uses τ^h μ, giving
all the simultaneous limits. Normalized syzygy is continuous
at these points, since the successive size ratios tend to
b for Z and to 1/b for M under Ω. This uses
[syzygy on profiles](2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md). The identities for
the action of s follow at once.

## 6. Nothing is lost on either side

The left profiles at targets S⊠Y read

    d_{Z_m}(S⊠Y)=d_{Ω^m N}(Y)

by (2), since Hom_K(D_i,S) is k at i=0 and zero otherwise.
This follows from the minimal resolution and injectivity
of S. Thus the normalized limits recover the normalized
profiles on the second factor, up to a fixed known positive
scalar, by §4 and the exact dimensions of X(V_{m−1}).
By [the reading of the original tuple](2026-12-24-122544-every-polynomial-substitution-in-one-syzygy-with-two-simples-and-radical-cube-zero.md#4-reading-the-original-tuple)
these recover Jμ.

On the right take Y'=D S⊠Y'' for any right H-module Y''.
Here D S is the k-dual of the simple, so its tensor with
the positive D_i is zero. In (2) we read the kernel of

    Y''⊗_H Q_{m+1} → Y''⊗_H Q_m.

In particular for m≥1,

    d_{Ω^m N}(D Y'') = |Y''⊗_H Q_m| − |Y''⊗_H Q_{m+1}|
                              + d_{M_{m+1}}(D S⊠Y'').

Indeed the left hand side is the dimension of the cokernel
of that map. The first two terms divided by b^m are fixed
constants. Hence the same recovery works here as well.
This proves injectivity of both continuous maps from the
compact space of probabilities. The
[embedding of all compact metric homeomorphisms](2026-12-24-115605-every-compact-metric-homeomorphism-in-the-limits-of-one-sequence-of-syzygies.md#3-from-the-shift-to-every-compact-metric-system)
and its application to the inverse homeomorphisms finish
the proof.

In this example the infinite family of counterexamples to
tilting-complement finiteness is specified completely by the
choice of one omitted projective. The freedom in the limits
does not come from choosing among different complements at
any particular projective dimension.
