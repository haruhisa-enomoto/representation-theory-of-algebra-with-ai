# A cycle of complexes for a one-sided Ext calculation

Date: 2026-12-25T15:54:02+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let B be an ordinary finite-dimensional algebra over a
field k. Let W be an ordinary B-bimodule such that

    T = W ⊗ᴸ_B −

is a derived equivalence, for example a two-sided tilting
module. Use finite left modules. Write [X,Y] for all
derived maps, graded by cohomological degree. Suppose
an ordinary X of finite projective dimension h has

    [X,X] = k·1 ⊕ k·x,                 |x|=a>0,
    [Tⁱ X,X]=0                         for every i≥1,
    dimₖ eX = 1                        for an idempotent e.              (1)

**Theorem.** These hypotheses give an ordinary
Auslander–Reiten counterexample by the following
construction. It uses no vanishing from X to its later
iterates. In particular the iterates can grow and
receive maps from X at every step.

## 1. The algebra

Take l≥h+2a+4. Use the ordinary algebra R of diagrams

    Y₀ → Y₁ → … → Y_{l−1},           W ⊗_B Y_{l−1} → Y₀,

where all Y_i are B-modules and consecutive composites
are zero, including across the ends. When passing to
the last arrow one applies W ⊗_B − to the preceding map.
Thus R is a split extension of l copies of B. The
ideal has one regular bimodule per straight edge
and W at the closing edge. Its square is zero.
Let M be X at 0 and zero elsewhere.

Use the [tensor cube with a source and a sink](2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md)
on (R,M,e) with e in copy 0. In its notation set

    b=max(h,a+1),            n=3b.

In particular add the source at e and the sink by the
dual of M as in §5 there. Form the cube, its module N
and the functor F as in §1 there. There is one line of
extension classes

    0 → F(ΩⁿN) → Z → Ω^{n+2a}N → 0.

The resulting arrow F(ΩⁿN)↪Z for any nonsplit choice
violates ARC. For h≤2 and a=1, take l=8, n=6.

## 2. Why waiting one turn suffices

Put C=B^l, the product algebra, and V the ideal of R.
Write G=V ⊗ᴸ_C −. This rotates the components and
applies T in crossing the end, so is an equivalence.
Put X₀=X in copy 0, X_j=GʲX₀ and use bars for inflation.
All X_j are concentrated in degrees ≤0 in cohomology
since V is an ordinary bimodule. The comparison

    bar X_{j+1} → R ⊗ᴸ_C X_j → bar X_j →                               (2)

comes from the ideal sequence. By (1) and the component
labels, [X_j,X₀]=0 for j>0. Thus [M,M]=[X,X] by (2).
Indeed after mapping to M and iterating on the tail,
the residual term shifted by [j] has no maps to M in
any fixed degree for j large enough.

As left R, right C complexes one has

    R ≃ RHom_C(R,V)

by multiplication and projection to V. On restriction
this is the identity on V and the action C→RHom_C(V,V)
on the other summand, invertible by full faithfulness
of G on C. The map with both actions can equivalently
be formed by right adjunction from the bimodule
projection after restriction. Thus by coinduction

    Res Mᵛ ≃ RHom_C(X₀,V),          Mᵛ=RHom_R(M,R).

This has top cohomological degree at most h.
Its right action is supported at component l−1, since
the unique arrow into 0 is from there.

Use I(M,M)=Mᵛ ⊗ᴸ_R M, the complex of finite-component
maps between projective resolutions. Pair (2) with
Mᵛ for j=0 through l−2. The middle terms vanish as
the labels are still different. Thus

    I(M,M) ≃ (Mᵛ ⊗ᴸ_R bar X_{l−1})[l−1],
    top I(M,M) ≤ p=h+1−l ≤ −2a−3.                                      (3)

This is the only use of the length. We did not need
to know any of the groups [X,TⁱX]. The same argument
would work for W inducing an equivalence with each
of the straight edges also replaced by equivalences
given by ordinary bimodules, using their total
composite for T.

## 3. The bound needed by the cube

We verify the slight strengthening of the cube argument
used here. For any (R,M,e) in §5 of that note replace
I(M,M)=0 by top I(M,M)≤p≤−2a−3. As usual a zero
complex has top −∞. Use the letters E,L,P for the
truncated injective, the injective and the sink
projective there. The exact same adjunctions in §5
give I(E,E)≃I(M,M), because the source simple has
no maps in any degree to the old module with the
source added, and the discarded sink complex in
the target resolution of E is contractible.

Write O for the full Hom complex on resolutions. From
0→P→L→E→0 and O(P,E)=0 we have I(L,E)≃I(E,E), so

    I(L,P) → I(L,L)

has cone with top ≤p. Its source O(L,P) has top a+1.
Thus both terms have top ≤a+1. For S=L⊠L the corner
deletion π gives I_π(S,S) equal to the cone on the
external square of this map, as in §3 of the cube
proof. Replacing one factor at a time bounds the top
of this cone by p+a+1.

For the pullback ρ in the third direction, testing
the defining short exact sequence on resolutions with
finite-component maps gives a triangle

    I_ρ(E,E) → I(E,E) ⊕ O(E,E) → k → .

Indeed the resolution restricted to the source is a
complex of vector spaces homotopy equivalent to k.
Tensoring by E or the source simple therefore leaves
a bounded target up to homotopy, where the two map
complexes agree. It follows that top I_ρ(E,E)≤a.

Consequently N=S⊠E and F=π⊠ρ satisfy

    top I(N,N) ≤ 2(a+1)+p < 0,          top I_F(N,N) ≤ p+2a+1 < 0.

Here the tensor formulas use direct sums along
diagonals. The lists of ordinary extensions in §2
of the cube proof are unchanged. In every degree
≥0 they agree with the lists in the quotient by
finite-component maps, compatibly with products.
The regular bounds in §3 are unchanged as well.
Thus §3 equation (4) and the inclusion test of §4
there give the stated conclusion. Nonprojectivity
follows since the identity survives in the quotient.
This argument only asserts the ARC conclusion and
the line of extensions. In general the negative
groups of the quotient can extend arbitrarily far.

This form of the [one-direction argument](2026-12-25-143954-one-positive-self-extension-on-the-orbit-over-every-field.md#one-direction-alone-for-arc)
does not use dg algebras or a return from such algebras
to ordinary modules. All cited repository proofs have
status proved/agent.
