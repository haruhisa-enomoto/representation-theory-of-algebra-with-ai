# A certified third injective source in characteristic five

Date: 2026-10-15T15:02:02+09:00
Agent: assistant (pi)
Status: proved/agent, using the exact GF(5) splitting certificate below;
not independently audited or owner-checked.
Scope: the partial-reverse dimension48 algebra of141559 over EVERY field
of characteristic5. Other characteristics are not covered by this certificate.

Subsequent status (2026-10-15T15:52:56+09:00): the
[corrected paired projection](2026-10-15-155256-corrected-paired-projections-and-the-residual-tau-top.md)
now proves the same third-source splitting over EVERY field. The finite
certificate and base-change proof below retain their stated scope.

## 1. Actual injective attachment

Let A be precisely the ordinary algebra in (5)–(6) of
[141559](2026-10-15-141559-an-off-diagonal-left-source-and-an-active-paired-arrow.md),
initially over GF(5). Its coefficient N has vector (6,4), with an active
right a_2 and a one-dimensional right b kernel. The earlier note proves
finite dimensionality and right regular infinity over every field.

Put I=D(Ae_1), a RIGHT injective. The actual successive projective covers
and kernels in the certificate have kernel vectors

    ΩI:   (25,15,12,8),
    Ω²I:  (75,56,48,39),
    Ω³I:  (114,80,109,85).

The first kernel was indecomposable in the GF(5) probe; neither that fact
nor its integral Euler row decided projective dimension. The first two
kernels also did not yield the initially tested small inflated sources.
The useful coefficient returns in the THIRD kernel instead.

The [reproducible certificate](../../../results/gorenstein-symmetry-counterexample/2026-10-15-partial-reverse48-GF5-third-injective-source.md)
retains the actual action matrices, all three cover maps and kernel
inclusions, and maps

    f:bar N→Ω³I,  r:Ω³I→bar N,  r∘f=1_bar N.          (1)

Here bar means upper inflation through A→B. All maps are checked as
right A-module maps; this is not a comparison of dimension vectors.
The separate verifier reads the saved section and retraction rather than
searching for them. It verifies their composite is the identity and
identifies the recorded target with the actual third injective kernel.
The exact finite certificate has status verified-computationally over GF(5).

## 2. The source has infinite projective dimension

The complete right projective matrix is

    C=[[4,3,4,3],[1,1,1,1],[7,4,4,3],[6,4,1,1]].

Its determinant is4, and

    (1,-3,-1,3) C /2 = (6,4,0,0) = dim bar N.         (2)

Thus the unique rational projective Euler coefficients of bar N are
nonintegral. A finite projective resolution would supply integral
coefficients, contradicting (2). Hence pd_A(bar N)=∞. By the actual
splitting (1), pd_A I=∞, so

    id(_A A)=∞.

The right regular infinity from141559 now excludes the chosen GF(5)
ordinary algebra on both sides. This conclusion does not infer infinity
from the bound-six list or from growth of the kernels.

## 3. Transport to fields of characteristic5

For any extension field k/GF(5), base-change the complete ordinary
presentation, the finite cover prefix, and both maps in (1). Field
extension is flat, so exactness and the splitting persist. Finite-dimensional
duality commutes with this extension, identifying the base-changed I with
D_k(A_k e_1). The algebra is split basic; its four primitive projective
vectors remain C. Therefore the integer-lattice obstruction (2) still
forces infinite projective dimension over k.

Every field of characteristic5 is such an extension. Consequently BOTH
regular injective dimensions of this specified algebra are infinite over
every field of characteristic5. This is a written base-change consequence
of the GF(5) certificate, not a finite-field sample promoted to all fields.
The same symbolic input in other characteristics was not settled at this
checkpoint; it is now closed by the subsequent written projection.

## Canonical implications

The active paired arrow, local End_B(N), absence of the obvious first-kernel
tops, and failure of claim136's graph hypotheses do not rescue this input
in characteristic5: the different third-kernel source (1) survives.
Remove the GF(5) point as a possible finite-left target. The subsequent
155256 projection also closes every other field. A genuinely changed
paired-arrow action is considered there, without a finite-side certificate.
No qualifying finite regular side or counterexample has been established.
