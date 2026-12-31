Date: 2026-12-31T18:43:14+09:00
Agent: Codex (lead, constructing argument)
Status: proved/agent. No independent audit, owner check or priority claim.

# Ordinary Auslander–Reiten holds throughout the normal-parameter family

Let A be finite-dimensional over any field, with a unital subalgebra
B = k[t]/(tᵐ), m ≥ 2. Assume tA = At, A free over B on one side and
g = gldim(A/tA) finite. Then **ordinary ARC holds for A on both sides**.
In fact if a finite module M has infinite projective dimension but
bounded self-Ext (vanishing in all sufficiently large degrees), then

    Ext¹_A(ΩʳM, ΩʳM) ≠ 0    for every r ≥ g.                       (1)

In particular in characteristic zero there is no ordinary ARC witness
anywhere over Tang's algebra from Claim 2, despite its numerical GARC
counterexample. The conclusion also holds for each finite cyclic grading
cover in Claim 9. We give the details since looking only at the marked
simple and its own syzygies leaves the ordinary question undecided.

## A bounded subsequence suffices

Over any finite-dimensional algebra C, if a finite module X satisfies

    Ext^{>0}_C(X,C) = 0,   Ext¹_C(X,X) = 0,   Ext^{≫0}_C(X,X) = 0,

then either X is projective or dim ΩʳX tends to infinity. This extends
the argument for self-injective algebras in
[the September note, §1](../../homological-implications/notes/2026-09-13-050726-one-noncyclotomic-factor-and-rigid-self-ext-detection.md).
Indeed for i > 0 and all r ≥ 0 ordinary dimension shifting in the two
variables gives

    Ext^i(ΩʳX,ΩʳX) ≅ Ext^{i+r}(X,ΩʳX) ≅ Ext^i(X,X).

The second shift uses exactly the regular-target vanishing. If X has
positive finite projective dimension its last minimal differential
gives nonzero Ext in that degree into C, so a nonprojective X has
infinite projective dimension.

Over an algebraically closed field there are only finitely many rigid
modules of bounded dimension. To recall the argument, the tangent space
of the module scheme at a representation modulo the change-of-basis
tangent space is Ext¹, by derivations modulo inner derivations. The
stabilizer is the open group of units in the endomorphism space. Thus a
rigid orbit has dimension equal to the tangent dimension and is open in
its closure, an irreducible component. There are only finitely many such
components in each dimension.

A bounded subsequence therefore forces two isomorphic syzygies since all
are rigid. The earlier, Y, is a nonprojective periodic module, of period
say h. An isomorphism Ω^{jh}Y → Y gives a nonzero class in Ext^{jh}(Y,Y)
for every j ≥ 1. Otherwise it extends to the preceding projective, making
Y a summand of a projective. The simultaneous shifts contradict eventual
vanishing. Over an arbitrary field extend to an algebraic closure. Ext
commutes with this scalar extension, nonprojectivity persists by faithful
flatness, and a minimal syzygy after extension is a summand of the
extended syzygy by minimality of projective covers. This preserves the
bounded subsequence argument.

## All modules have bounded syzygies

Write R = A/tA. Normality gives tⁱA = Atⁱ for every i, so left and
right multiplication by t have the same nilpotent Jordan type and
freeness holds on both sides. The alternating maps of right multiplication
by t and t^{m−1} resolve R over A on the left. For a finite right module M,
all Tor_j^A(M,R) have k-dimension at most dim M. The right R-action need
not be specified to bound dimensions. In

    Tor_i^R(Tor_j^A(M,R), A/rad A) ⇒ Tor_{i+j}^A(M,A/rad A),

a fixed length-g finite projective resolution of the left R-module
A/rad A bounds every diagonal by a constant times dim M. Thus all
minimal projective terms have bounded tops, hence bounded dimensions.
Their syzygies do too. This adapts the
[central Tor estimate](2026-12-01-093631-late-self-extensions-and-noetherianity-in-positive-characteristic.md#a-restriction-on-changing-the-finite-field)
to mere normality.

The bounded subsequence result gives ordinary ARC immediately. Also
the regular injective dimensions are g by
[gorenstein-symmetry-counterexample:20](../../gorenstein-symmetry-counterexample/notes/2026-12-01-091753-regular-dimensions-under-a-normal-truncated-polynomial-parameter.md).
For r ≥ g, ΩʳM has vanishing positive Ext into A. Simultaneous shifting
identifies its high self-Ext with that of M (shift in degrees > g).
Hence rigidity at any such r would force projectivity, proving (1).

## Finite cyclic covers

In the length grading of the family of Claim 2 the radical is the
positive-degree part and remains homogeneous modulo any positive integer.
Modules over the cyclic grading cover are cyclically graded modules.
Their underlying minimal projective resolutions are minimal after
forgetting the grading. Indeed the graded projectives are summands of
sums of shifts of the regular module, and their radicals are obtained
by multiplication by the homogeneous radical, since this ideal is
nilpotent and the quotient is a product of copies of k in degree zero.
Thus the same dimension bound applies. Moreover the regular injective
dimensions are at most g upstairs, since Ext with any shifted regular
target is a graded component of the corresponding ungraded Ext (the
morphism complexes split by the finite grading). This proves both ARC
and (1) for the covers.

## Canonical implications

The undecided ordinary ARC question for the specific algebra is settled
positively, uniformly for the whole normal-parameter class. This is
compatible with the failure of numerical GARC and of the general ARC
over other algebras.
