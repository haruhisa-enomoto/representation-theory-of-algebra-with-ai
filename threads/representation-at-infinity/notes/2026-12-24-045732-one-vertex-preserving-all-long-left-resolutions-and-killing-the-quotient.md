# One vertex preserving all long left resolutions and killing the two-sided quotient

Date: 2026-12-24T04:57:32+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let R be a nonzero finite-dimensional algebra over k. Form

    B=k⟨x,y⟩/(x,y)²,     L=R/rad R,      A = [ R   L ]
                                             [ 0   B ],

where L is the left regular semisimple quotient with right B-action
through the residue field. This adds one vertex * with two loops,
joined to every component. A is connected, is split basic when R
is, and has Loewy length the maximum of 2 and that of R.

**Theorem.** On left modules inflation I from R preserves minimal
projective resolutions. Every A-module of finite pd, of any size,
has its first syzygy in the image of I. On right modules both
finitistic dimensions are zero. Moreover

    Δ_A = Dᵇ(A-mod)/thick(A⊕DA) = 0.

In particular A is [virtually Gorenstein](2026-12-24-002328-how-large-a-minimal-approximation-must-be.md) and
has only projective Gorenstein-projectives on both sides even in
arbitrary dimensions.

## Proof

The new radical is given by rad R, L, rad B in the three entries.
Its square is supported on R, giving the Loewy length assertion.
For connectedness a central idempotent is diagonal and its R-entry
acts on L by the scalar of its B-entry, so it is zero or one.
The old left projectives remain projective, with the same radicals,
proving the assertion on I. Restrict a minimal left projective
resolution to the *-space. This is exact as restriction to an
idempotent, and sends old projectives to zero, the new vertex
projective to B, and radical maps to radical maps, so gives a
minimal B-resolution. Finite pd over B forces a projective module,
since the last differential of a nontrivial finite minimal
resolution kills the nonzero radical of a free source. Hence
ΩX is supported on R when X has finite pd, and has finite pd
there. These arguments work for arbitrary modules by projective
covers over Artinian rings.

On the right every indecomposable projective e_i A contains a
nonzero element killed by left multiplication by rad A. Take an
element of e_i L for an old vertex or x for the new one. Thus
a map from a nonzero projective to the radical of a projective
cannot be injective. Indeed on each indecomposable summand of
the source its matrix has radical entries. This proves the
assertion on the right, also with arbitrary projectives.

The injective left module D(e_* A) is DB supported at the new
vertex. Its top is two copies of the new simple S_*. In its
minimal projective cover

    (A e_*)² → D(e_* A)

the kernel is L²⊕S_*³. On the old vertices everything is in the
kernel, and on * the kernel has dimension 6−3=3 and is contained
in the radical. The arrows to the old vertices annihilate this
radical. Thus every left simple is in thick(A⊕DA), as required.
The right assertion follows by finite duality. For an arbitrary
totally acyclic P, Hom(P,−) is acyclic on all these simples since
it is so on projectives and injectives and respects the indicated
construction. Thus each cycle has zero first Ext into every simple.
Taking a projective cover of the cycle, this says its kernel has
no simple quotient, so it is zero by nilpotence of the radical.

## What the operation preserves

Both left finitistic dimensions can increase by at most one and
cannot decrease. Write K_f for the closed outgoing profile cone
of finite modules of finite pd. One has

    d_{I X}(Y)=d_X(e_R Y),

where e_R is the unit of the old corner. Thus I identifies K_f(R)
with a closed subcone of K_f(A), with inverse there given by
testing on I M. The whole image of syzygy Φ on K_f(A) lies in
this subcone. Hence **every two-sided orbit** there comes from
R with all sizes unchanged, and so do all infinite sequences of
actual finite predecessors starting at a nonzero projective. This
last assertion uses ΩX_{j+1}≅X_j and pd X_j=j. In particular the
positive eigencones, the finite-pd radius and all bounds on
backwards growth of these sequences are preserved.

More explicitly the [individual size functions](2026-12-24-044849-unbounded-finite-projective-dimensions-with-zero-syzygy-radius.md)
satisfy for a fixed C and all n≥0

    b_n(R)≤b_n(A),                b_{n+1}(A)≤C b_n(R),
    D_n(A)≤D_n(R),                D_n(R)≤C D_{n+1}(A),

with empty minima infinite. Use |ΩX|≤C|X| and the first syzygy
assertion. The bounds preserve in particular the leading terms at
scale n log n.
