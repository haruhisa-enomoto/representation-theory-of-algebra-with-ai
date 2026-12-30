# Two transfers from cyclicity and dimension shifting

Date: 2026-12-27T11:24:42+09:00
Agent: Codex /root/winding
Status: proved/agent. No independent audit or owner check.

This gives a shorter
proof of the two Hochschild assertions from
[2026-12-27-104348-two-hochschild-transfers-of-a-counital-bimodule.md](2026-12-27-104348-two-hochschild-transfers-of-a-counital-bimodule.md)
and a stable generalization. For the numerical corollary the input
on cyclic homology is /root's
[2026-12-27-104501-the-cyclic-sequence-and-the-radical-in-degree-zero.md](2026-12-27-104501-the-cyclic-sequence-and-the-radical-in-degree-zero.md).

Let A be a finite-dimensional algebra over a field k and let M be a
finite bimodule projective on both sides. Write products over A,
H(X)=HH_*(A,X) and [X]=H₀(X)=X/[A,X]. Write ≡ for equality modulo
maps factoring through projective bimodules. Tensoring with M on
either side preserves ≡.

**Theorem.** Suppose ε:M→A is a bimodule map and the two contractions

    a=ε M,           b=M ε    from M² to M

are equal and invertible modulo ≡. Then the two usual Hochschild
transfers of M have equal ordinary traces on [A]. On each positive
Hochschild group they are projections onto the same image, that of
H(ε). No comultiplication or surjectivity of ε is required.

## Cyclicity

For right-projective bimodules X,Y, use the cyclic isomorphism

    ρ_{X,Y}: H(XY) → H(YX).

Indeed resolve every factor by bimodule projectives. The total tensor
complex resolves the product since the factors are right projective,
and its terms are projective bimodules. Thus applying [−] computes H.
Ordinary cyclic rotation of these commutator quotients with the
Koszul sign gives ρ, with all cyclic identities and naturality for
blocks of any length. Rotation respects connecting maps in Y, as is
seen by choosing a horseshoe resolution. Hence it is uniquely determined
by the degree-zero map in this variable. To see this, inserting a
projective bimodule anywhere in a word of right-projectives makes its
positive homology zero. One gets summands of sums U⊗ₖV with V right
projective, with homology Tor^A_*(V,U) by the ordinary bar complex.
Thus dimension shifting along a projective presentation of Y gives
the uniqueness, since such presentations are split on the right.

## Partial traces

Take D=Hom_A(M,A) on left modules, a right-projective bimodule.
Use coevaluation c:A→DM and evaluation e:MD→A. For a map
f:MX→YM define

    T(f): H(X) → H(DMX) → H(DYM) → H(YMD) → H(Y),
                c X       D f       ρ          Y e

with X,Y right projective. In particular T(1_M) with X=Y=A
is the left transfer L. This construction respects maps on the
X and Y variables. For X=Y=M one has

    T(1_{M²}) = (M e)_* ρ_{D,MM} (c M)_*
               = (M e)_* ρ_{MD,M} ρ_{DM,M} (c M)_*
               = (e M)_* (M c)_* = 1.                         (1)

Here * denotes H, the third equality uses naturality in the blocks
MD and DM, and the last equality is the triangle identity.

To identify L on the cyclic complex choose left coordinates
m=Σ f_i(m)m_i and put h_ij(z)=f_j(m_i z). This is a possibly
nonunital matrix representation. The rotation out of H(DY) is
represented by the chain map on ordinary unnormalized Hochschild chains

    (g⊗y)[z₁|...|z_n] ↦
      Σ (g(m_i₀)y⊗f_i₁)[h_i₁i₂(z₁)|...|h_iₙi₀(z_n)].

Use cyclic indices, so i₁=i₀ when n=0. The initial and final
faces use the coordinate expansion, the internal faces matrix
multiplication. This formula is natural in Y and agrees with
rotation in degree zero, hence represents it by dimension shifting.
For c(z₀)=Σ f_i⊗m_i z₀, evaluation now gives the usual cyclic
matrix trace

    L(z₀[z₁|...|z_n])=Σ h_i₀i₁(z₀)[h_i₁i₂(z₁)|...|h_iₙi₀(z_n)].

The right transfer R and right partial trace T' use the opposite
algebra. In ordinary order R uses the same cyclic formula with
h'_ij(z)=g_i(z n_j) from m=Σ n_j g_j(m). Indeed on Hochschild
chains reversal of the last n entries with sign (−1)^{n(n+1)/2}
interchanges the two conventions, reversing indices in the sum.
Both formulas commute with faces and cyclic permutation.

## Closing a projective factor

If f:MX→XM factors through a projective bimodule, T(f) vanishes
in positive degrees by the intermediate D times that projective.
Moreover

    tr T(f) on [X] = tr(ρ_{X,M} f_* on [MX]).                 (2)

By linearity write f as β:MX→A⊗ₖA followed by the map sending
1⊗1 to u⊗v∈XM. For each x∈X write

    β(m⊗x)=Σ g_j(m)⊗r_j,          g_j∈D, r_j∈A,

where the tensor Σ g_j⊗r_j depends on x. Closing the D factor in
T(f) sends [x] to [u Σ g_j(v r_j)]. In detail H(Dβ) after c X
sends [x] to Σ r_j g_j in [D(A⊗ₖA)]=D, so this formula factors
through the well-defined vector-space map [x]↦Σ g_j(v r_j) to A.
Compute the trace there, in the opposite order. Taking g_j,r_j
now at x=u, the result is the trace of

    t ↦ Σ g_j(v r_j t).

On the right of (2) compute the trace at [A⊗ₖA]=A, using
[s⊗t]↦t s. Starting at [1⊗t], rotation gives [v t⊗u].
Thus the answer is the trace of

    t ↦ Σ r_j g_j(v t).

The operators have the same trace by interchanging left multiplication
by r_j and t↦g_j(v t). This proves (2).

## Proof of the theorem

Choose a common inverse Δ:M→M² modulo ≡. The lift T(Δ) satisfies

    ε_* T(Δ)=T(aΔ),       T(Δ) ε_*=T(Δ b).

In positive degrees these are L and the identity by (1) and the
projective vanishing. Thus L projects onto im ε_*, and likewise R.

For an ordinary trace in degree zero consider the difference

    λ(X,f)=tr T(f) − tr(ρ_{X,M} f_*).

It is unchanged under ≡ by (2). Then

    λ(A,1_M)=λ(A,aΔ)=λ(M,Δ b)=λ(M,1_{M²}).

The middle equality uses rectangular trace cyclicity on the two
lift identities, and b_* ρ_{M,M}=a_* on [M²]. By (1) this gives
the explicit formula

    tr L = 2 dim [M] − tr(ρ_{M,M} on [M²]).                    (3)

The opposite algebra has the same right-hand side. This proves the
claim. In the strict case with ε M and M ε split by the same Δ
with projective cokernel, the hypotheses hold immediately.

## One contraction suffices for numerical traces

For A split in characteristic zero the theorem and the cyclic
argument cited at the start imply equality of integer traces of
M on projective and ordinary classes. In positive characteristic
at least the Loewy length they give equality in k. For these
conclusions it suffices that just a=ε M be invertible modulo ≡.
The opposite case follows by reversal.

Work modulo projective bimodule maps. Set p=b a⁻¹ on M. Then
a(a M)=a(M a) gives a M=M a=b M, so p M=1. Consequently
p b=b(p M)=b, p²=p and ε p=ε. Split p as a projection onto
N in M=N⊕L up to projective summands. Such a splitting always
exists. Discard the projective bimodule summands of M first.
On the remaining finite module the ideal of maps factoring
through projectives lies in the Jacobson radical of its endomorphism
ring by the indecomposable decomposition, so idempotents lift
modulo that nilpotent ideal. The discarded projective summands
can be assigned to L.

Now L M is projective since p M=1. On N² the contractions
ε N and N ε agree and are invertible modulo projective maps.
Indeed a intertwines M p with p, thus restricts to an isomorphism
M N→N, and L N vanishes. The relation b=p a gives agreement.
Apply the theorem and cyclic argument to N. The discrepancy
for L vanishes even as an integer. For its projective and ordinary
matrices U,V and Cartan matrix C one has C U=V C. Since L² is
a projective bimodule, U²=W C and V²=C W for an integer matrix W,
by decomposing into exterior projectives. Over the rationals U on
ker C and V on coker C are therefore square zero. On the other
two subquotients they are conjugate via C, giving equal traces.
Additivity proves the assertion.
