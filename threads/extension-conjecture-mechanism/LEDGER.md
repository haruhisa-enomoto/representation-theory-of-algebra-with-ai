# Why a simple at a loop can have bounded self-extensions

Status: dormant (owner status audit 2026-12-30; last work 2026-12-01)
Active mode: none (dormant)
Last updated: 2026-12-13T08:12:38+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)

## The mechanism

In a minimal resolution, testing against one simple counts just one indecomposable projective. Tang’s marked simple has infinite projective dimension already on restriction to k[t]/(t³). From degree nine on, its minimal resolution uses all six other projectives, with multiplicities 1,2,3,3,2,1. Each subsequent term contains zero copies of its own projective. [Where the resolution goes](notes/2026-11-30-215547-scalar-deformation-and-the-minimal-resolution.md#where-the-minimal-resolution-goes)

One can see the change happen in a flat family. At parameter zero the algebra is the tensor product of its finite-global-dimension quotient with k[t]/(t³), and the scalar self-extensions repeat forever. At nonzero parameter the ordinary resolution couples these two factors. On the marked self-Ext cochains the coupling becomes differentiation of polynomials, times a degree-three operator pairing six basis vectors with the other six. In characteristic zero every polynomial has an antiderivative, and only the constants in the two parities survive. In particular the scalar degree-one extension lifts and the scalar degree-two periodicity class does not. At other vertices unpaired vectors account for the continuing resolution. [Deformation and proof](notes/2026-11-30-215547-scalar-deformation-and-the-minimal-resolution.md)

A general obstruction explains why the special fibre matters: if a vertex simple has no self-extension above degree one over the quotient, central truncated-polynomial thickening cannot give it bounded self-Ext. The historical [refutation and proof audit](../extension-conjecture-proof/LEDGER.md) owns Tang’s theorem. This thread owns the structural deductions and comparison family.

The left and right regular injective dimensions are ten throughout this family. The regular modules are controlled by reduction to the special fibre, whose minimal Koszul resolution ends in degree ten. [Gorenstein symmetry counterexample, claim 20](../gorenstein-symmetry-counterexample/CLAIMS.md#20-regular-injective-dimensions-over-a-normal-truncated-polynomial-parameter)

Tang's algebra has Cartan determinant 3⁷. Each nonempty vertex corner has determinant divisible by three because every vertex space is free over k[t]/(t³). For a corner of an algebra of finite global dimension, there is a specific pair of modules for which a sufficiently long gap in Tor would force every simple resolution of the corner to terminate. [The determinant and the corner Tor criterion](../cartan-determinant-counterexample/notes/2026-12-01-094916-consecutive-tor-vanishing-at-a-corner.md)

## Ordinary and generalized Auslander–Reiten

The marked simple violates numerical GARC. Its first self-extension stays nonzero on restriction to the scalar subalgebra, and this detection survives every syzygy. Thus none of these modules witnesses failure of ordinary ARC. Whether some other module over this specific algebra violates ordinary ARC is undecided here. The same syzygies have bounded dimensions but infinitely many indecomposable summand types, so the example lies outside the Ω-finite case of Extension. [Proof](notes/2026-11-30-215653-projective-dimension-and-the-auslander-reiten-conditions.md)

In the cyclic grading cover modulo m≥9 the lifted simple has no positive self-extension and has nonzero degree-ten Ext into the regular module. After ten or more syzygies precisely one positive self-extension survives, in degree one. It has internal weight zero in the complete resolution and persists in every such cover. [Claim 9](notes/2026-12-01-093807-ordinary-and-stable-self-extensions-in-a-cyclic-cover.md)

## Changing the characteristic

A separate [F₂ example](../fd-atlas-problem-resolution/notes/2026-12-13-081238-tang-no-loop-audit.md#field-scope-and-further-consequences) has a three-dimensional simple whose entire resolution terminates. The Frobenius twist keeps the loop over F₂(v) as well. The deformation problem below concerns an elementary algebra with a one-dimensional simple.

The same integral presentation over any field of characteristic p≥5 gives a loop whose first self-extension after degree eight occurs in degree 2p. The marked syzygies have least eventual period 2p. The comparison giving this period makes the full Yoneda algebra left and right Noetherian, although both Noetherian conditions fail in characteristic zero. More generally, over a field algebraic over a finite field, every finite module over a free central truncated-polynomial deformation with finite-global-dimension fibre has eventually periodic syzygies. [Claims 7–8 and their proofs](notes/2026-12-01-093631-late-self-extensions-and-noetherianity-in-positive-characteristic.md)

## Auslander’s condition on vanishing of cohomology

Keep the marked simple S fixed and take its r-th syzygy as target. Ext from S is nonzero in degree r and zero above r+10, although the target dimensions stay bounded. Thus there is no Auslander bound for this simple. Taking the direct sum of source and target also gives arbitrarily late finite last self-extensions inside the same algebra. Over a finite field the same argument forces the syzygy dimensions of any infinite-projective-dimension GARC witness to tend to infinity. [Moving the last extension](notes/2026-11-30-225618-moving-the-last-extension.md)

## Owner direction

On 2026-11-30, following the audit of hexagon:2611.01451v1, the owner wrote:

> Good. MAke thread about this extension conjecture, and try to "simplify and conceptualize" what is happening. We human need more than "counterexample exist". We need theory explaining "why counterexample can exists".

Interpretation (agent): explain which features produce finite marked self-Ext, which features ensure an infinite ambient resolution, and how these tests interact in an ordinary algebra.

## Current opportunity

The finite-fibre Ext groups and the higher differential can be read separately. A remaining structural question is how to recognize this degree-three differential directly from the multiplication in a central cubic deformation, before constructing a Koszul resolution. The flat comparison gives two algebras with the same quotient on which such a criterion must give opposite answers. [Claims 1–2](CLAIMS.md)

For the elementary positive-characteristic Extension question over 𝔽ₚ(v), coefficients (vʲ−1)/(v−1) would keep every positive pair cancellable. Tang's scalar commutator forces successive coefficients to differ by one. An ordinary algebra realizing the required twisted commutator and square-zero differential is missing. [The coefficient recurrence](notes/2026-12-01-093631-late-self-extensions-and-noetherianity-in-positive-characteristic.md#a-restriction-on-changing-the-finite-field)
