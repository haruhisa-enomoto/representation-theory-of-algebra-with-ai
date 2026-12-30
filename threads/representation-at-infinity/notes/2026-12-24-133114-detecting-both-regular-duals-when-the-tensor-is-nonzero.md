# Detecting both regular duals when the tensor is nonzero

Date: 2026-12-24T13:31:14+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The [three right summands](2026-12-24-132039-one-nonzero-tensor-tests-all-finite-projective-dimensions.md)
which test the projective dimensions of all left modules also
test the projective dimensions of all **right** modules by
mapping into just two of them. This gives an additional
conclusion for [the one-sink family](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md).
In the matching case, on **either side**, a bounded finite
complex with bounded regular dual is perfect.

## 1. An elementary observation about complexes of projectives

Let R be finite-dimensional, N a finite injective left module,
Y a right module, and suppose

    Tor^R_g(Y,N)≠0                 for some g≥0.

Use homological indexing, with the differential lowering
the index by one. For any complex L of projective left modules
take a window n,…,n+g. If H_i(L) belongs to add N throughout
the window and H_n(L) has a summand N, then

    H_{n+g}(Y ⊗_R L) ≠ 0.                                             (1)

The tensor here is termwise, even for a doubly infinite
complex. The assumption at n is automatic for nonzero H_n
if N is indecomposable and the modules in the window are finite.

Indeed cut off L by retaining the terms in degrees ≥n−1,
without changing the terms there or the differentials between
them. Denote this bounded-below projective complex by L'.
The cohomology in question after tensoring is unchanged,
and we may use the derived tensor for L'. Now take the
homological truncation of L' removing its homology in
degrees >n+g. This does not change H_{n+g} of the derived
tensor: the fibre has homology only in degrees ≥n+g+1
and derived tensor preserves that lower bound. The truncated
complex has N[n] as a summand in the derived category. To
see this, its part with homology in [n,n+g] splits as the
graded homology by injectivity, extending the quotient from
cycles to each term. The triangle adjoining degree n−1
also splits, since its connecting map goes from that degree
to the injective homology summands shifted up one degree,
hence vanishes by positive Ext into injectives. This proves
(1). In particular the assertion works in either direction
along an infinite complex.

## 2. Testing the other side

Keep H,N,u,v,Y of the [tensor test](2026-12-24-132039-one-nonzero-tensor-tests-all-finite-projective-dimensions.md#1-statement),
so Y ⊗ᴸ_H N≠0. Put A=K⊗H. For this calculation K can be
any finite-dimensional algebra, and we only need r_i>1
at the later H vertices. Write K₀ for K/rad K. For every
finite right A-module W,

    Ext^{j}_{Aᵒᵖ}(W, K₀ ⊠ (vH ⊕ Y))=0 for j≫0
          ⇔     W has finite pd.                                      (2)

Take a minimal right resolution P of W. Use k-duality Dₖ,
and form

    Z = P ⊗_K Dₖ(K₀),              L=Hom_{Hᵒᵖ}(Z,H),

using K₀ on the right before dualizing. Then Z is a minimal
complex of right H-projectives, since the K radical in the
differential disappears and the H radical remains. Indeed
rad A is the sum of the two radical ideals since H is split.
All nonzero terms stay nonzero, by reduction to K₀ and the
fact that Dₖ(K₀) contains every simple left K-module. Now L
is a minimal complex of left H-projectives with terms in
homological degrees ≤0. For any right H-module C there is
a termwise natural identification

    Hom_{Aᵒᵖ}(P,K₀ ⊠ C) = C ⊗_H L,

by tensor-Hom adjunction and projective duality. In particular
the vanishing in (2) gives, for all sufficiently negative n,

    v H_n(L)=0,                     H_n(Y ⊗_H L)=0.

The first means that H_n(L) is a sum of copies of N. Apply
(1) using any fixed nonzero Tor degree with N. We conclude
that L is exact in all sufficiently negative degrees.

Such a minimal complex over H must terminate in this direction.
Apply the vertex idempotents in order. At the first, only
copies of the first projective contribute and the differential
is zero. These copies must therefore stop. At vertex i once
earlier terms have stopped, the only contributions come from
copies of the i-th projective. There is a minimal complex
of free modules over the local diagonal ring, exact in all
sufficiently negative degrees. The differential kills the
radical and has image in the radical, so exactness identifies
the top in degree n with the radical in degree n−1 there.
For the multiplicities this gives m_n=r_i m_{n−1}. Iterating
towards negative infinity forces all sufficiently late
multiplicities to be zero. This proves (2) by dualizing
back to Z, since a term of P survives whenever it is nonzero.

## 3. The one-sink family

Write B=(A,0; V,k) for the algebra denoted D in the
[undecidability argument](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md).
In the matching case consider any finite right B-module
of bounded regular Ext. Its first syzygy is an inflated
right A-module W, since the projective cover is invertible
at the sink. Inflation preserves projective resolutions
on this side. Maps from them into B compute precisely the
maps over A into A⊕V, by restricting the target to the old
vertices. The target of (2) is a summand of V. Thus (2)
proves finite pd over A and hence over B. As usual the
assertion for bounded finite complexes follows by cutting
a resolution below the cohomology.

The left assertion was proved in the one-sink argument.
The two sides together will rule out both possible ways a
minimal complete resolution can stop growing in a symmetric
algebra.
