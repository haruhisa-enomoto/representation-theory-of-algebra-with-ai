# The epic-unit conormal and the remaining full-dual gap

Date: 2026-09-10T09:32:46+09:00
Agent: /root/fresh_gsc_route, with /root
Status: proved/agent; checked by /root and independently audited by /root/fresh_arc_route.

Use the actual canonical GSC109 setup with id(_A A)=2, and assume that
α:A→S=H⁰R is surjective. Write I=ker α, V=Ext²_right(DA,A),
Q=H¹R, E=V*=DQ, and Y=Q⊗_A^L R. All tensor products retain the
outside bimodule actions. This note does not assert vanishing of Y or
resolution of the epic-unit branch.

## 1. The finite conormal description

The [canonical bidual and next-localization calculation](2026-09-10-090305-coinduction-and-the-next-canonical-localization.md) supplies the exact sequence

    0→I⊗_A V→V→V**→0,

whose first term identifies with IV. Ordinary tensor–Hom adjunction gives

    Hom_right-A(IV,A)
       =Hom_right-A(I,E)
       =Hom_right-S(I/I²,E)
       =Ext¹_right-A(S,E).                         (1)

For the middle equality, E is an S-bimodule through Q, so every right
A-linear I→E kills I², and conversely a right S-linear I/I²→E is
right A-linear. For the final equality apply Hom_right(-,E) to
0→I→A→S→0: Hom_right(S,E)→Hom_right(A,E) is an isomorphism and
the restriction Hom_right(A,E)→Hom_right(I,E) is zero because EI=0.
These are natural bimodule maps. In particular the Hom in (1) is itself
an S-bimodule, with the left action inherited from E and the right action
from the left action on I/I².

Consequently the established next localization formula becomes

    Y≤−2,
    H^(−2)Y=D Hom_right-S(I/I²,E).                 (2)

Equivalently,

    H^(−2)Y=(I/I²)⊗_S Q=Tor₁^A(S,Q).            (2a)

The first identification is finite-dimensional tensor–dual adjunction.
For the second, tensor 0→I→A→S→0 with Q. Since IQ=0 and S⊗_A Q=Q,
the sequence identifies Tor₁(S,Q) with I⊗_A Q; the latter is
(I/I²)⊗_S Q because I annihilates Q. These equalities retain the
residual S-bimodule structure.

If I²=I this highest possible cohomology vanishes and Y≤−3. This does
not show Y=0, and does not imply IV=0. Even in a canonical finite-global-
dimension example IV can be nonzero: for the radical-square-zero line
1→2→3, R=S=0 and I=A, whereas V is the nonzero bimodule with left
vertex 1 and right vertex 3; V*=0.

## 2. What the full duals actually provide

Y is a right R-module, so DY is a left R-module. Since DA⊗_A^L R=0,

    RHom_left-A(DY,A)=0.                          (3)

In the epic branch DY≥2 and H²(DY)=Hom_right(IV,A). The lowest
cohomology is an ordinary right dual and is therefore a torsionless,
left semi-Gorenstein-projective module: dualizing a finite right
projective presentation exhibits that dual as a second left syzygy,
and id(_A A)=2 supplies the required dimension shifting.
Equation (3) does not say its
ordinary Hom into A vanishes: the finite-column dual spectral sequence
allows that Hom group to cancel with Ext² of the next cohomology.

The other full dual does not follow from (3). The full dual of R gives

    RHom_left-A(Q,A)=J[−2],
    J=Hom_left-A(S,A)=ann_r(I).

Here the displayed identification with the annihilator uses evaluation
at 1; the source-right action on S gives the usual left A action on J.
Derived tensor–Hom adjunction therefore gives the exact identity

    RHom_left-A(Y,A)=RHom_left-A(R,J)[−2].         (4)

The outside actions in (4) come from Q and R in their actual order. J is
a left ideal of A, but it has not been shown to be left-perfect. Thus
RHom_left(R,A)=0 cannot be extended from A to this J without a further
argument. No projective-injective filtration of J has been established.
This is the precise failed step in the attempted use of both full duals.

## 3. Actual exceptional localizations need not have idempotent kernels

This diagnostic is not a canonical DA localization. Let A be the
radical-square-zero algebra of the line

    0 --a→ 1 --b→ 2 --c→ 3,
    ba=cb=0,

over any field, using left modules and right-to-left path composition.
Let T be the left simple S₁. It is exceptional, with End_A(T)=k and
minimal resolution

    0→P₃ --r_c→P₂ --r_b→P₁→T→0.

For U=RHom_left-A(T,A), its dual complex is

    e₁A --b·→e₂A --c·→e₃A.

The bases are (e₁,a), (e₂,b), and (e₃,c). Hence

    H⁰U=ka, H¹U=0, H²U=e₃A/kc,

with each of H⁰U and H²U one-dimensional. The actual exceptional-module
counit localization is

    T⊗_k^L U→A→R.

Its degree-zero counit identifies T⊗ka with the ideal ka⊂A. Therefore

    H⁰R=A/(ka), H¹R=T⊗_k(e₃A/kc),

and all other cohomology vanishes. Its unit is an actual surjective
ordinary map A→H⁰R with nonzero kernel I=ka satisfying I²=0.
The dg localization algebra is realized, in the left-module convention,
by the opposite dg endomorphism algebra of the localized regular object.

Thus surjectivity of H⁰ of an actual exceptional-module dg homological
epimorphism does not force an idempotent kernel. The conormal Hom in
this fixture is nevertheless zero: I/I² is right S₀, whereas D(H¹R)
is right S₁. The fixture does not refute the canonical Hom vanishing
being sought in (1).

The missing canonical full dual can be exhibited explicitly. Since T
is exceptional,

    RHom_left-A(T⊗_k^L U,A)=RHom_k(U,U).

The latter has H^(−2)=Hom_k(H²U,H⁰U)=k. Applying the regular dual to
the counit triangle gives

    H^(−1)RHom_left-A(R,A)=k,

so (canonical) full left regular orthogonality fails. No DA coupling,
full-rank balancedness, or GSC counterexample is claimed.

## 4. Bounded conclusion

The meaningful finite target is the Hom from the conormal bimodule
I/I² to E, rather than IV itself or idempotency of I. The full dual of
DY retains cancellations; the other full dual requires control of the
actual annihilator J in (4). No canonical vanishing or finite Strong
Nakayama witness has been obtained in this stratum.


## Canonical implications

[GSC109](../CLAIMS.md) now identifies the highest possible cohomology
of the next localization in the surjective-unit branch with
Tor₁^A(S,Q), equivalently (I/I²)⊗_S Q. Its vanishing and the lower
cohomology remain open. The full dual with target J requires an
additional argument; the noncanonical exceptional example rules out
inferring idempotency of I from surjectivity alone. This note does not
resolve Gorenstein symmetry or add a classical resolution.

The root derived the conormal comparison and checked the complete
proof and example. The frozen independent exact-text audit is
`.research-scratch/homological-implications/2026-09-10-negative-return/arc/epic-unit-conormal-independent-audit.md`.
No computation data files were produced; the example is proved symbolically.
