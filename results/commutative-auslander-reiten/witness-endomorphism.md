# Endomorphism-ring diagnostic for the rational ARC witness

Date: 2026-10-27 10:47:49 JST
Agent: Codex
Status: verified-computationally over Q for the algebra identification and
finite invariants; proved/agent for the stated transfer obstruction and
presentation consequences. No independent audit or owner check was performed.

## Scope and outcome

Start with the recorded 112-dimensional left module Z over the
5376-dimensional rational algebra Λ. Its all-degree ARC properties retain
the provenance of the
existing audit.
This experiment does not re-audit that proof. It investigates the new
construction step of taking End(Z), then evaluating Z and Hom_Λ(Z,Λ)
over that ring.

Write E=(End_Λ Z)^op: the multiplication used below applies the left
endomorphism first and the right endomorphism second. Thus Z is a right
E-module and Hom_Λ(Z,Λ) is a left E-module.

The exact computation identifies E as the following local algebra on nine
generators a,b,c1,c2,c3,c4,d1,d2,d3:

    ab = ba;
    every ordered quadratic monomial other than ab, ba, ac1, ac2, ac3, ac4 is zero.

A basis is

    1, a, b, c1,c2,c3,c4, d1,d2,d3, ab, ac1,ac2,ac3,ac4.

In particular E is noncommutative: ac1≠0 whereas c1a=0.
The presentation is certified by actual endomorphisms of Z, not merely by
matching dimensions or a proposed multiplication pattern.

| Object or module | Exact result |
|---|---|
| E | dimension 15; radical powers have dimensions 15,14,5,0 |
| Center of E | dimension 10; radical powers have dimensions 10,9,0 |
| E modulo its commutator ideal | dimension 11; radical powers have dimensions 11,10,1,0 |
| Z as a right E-module | dimension 112; top dimension 62; socle dimension 96 |
| Ext_E^1(Z,E), for right E-modules | dimension 6378 |
| W, the left E-module defined below | dimension 19 |
| Ext_E^1(W,W), for left E-modules | dimension 1068 |
| Ext_E^1(W,E), for left E-modules | dimension 853 |

The computations exclude the direct End/Hom transfer for this fixed witness.
They do not exclude endomorphism-ring constructions from different modules
or further changes of algebra and module.

## Why W tests the associated Hom module

The existing triangular construction writes

    Λ=[[A,0],[F,A]],    Z=(X,Y;θ),
    dim X=1, dim Y=111, dim(F⊗_A X)=92.

The structure map θ is injective, A is symmetric, and
C=coker θ is the 19-dimensional module Ω_A^(-1)X. These inputs are
recorded in the
connecting-module construction.

Every Λ-endomorphism of Z preserves Y and the image of θ. Hence C has a
right E-action. The computation constructs that quotient action and sets
W=Hom_Q(C,Q), a left E-module. Symmetry of A gives a natural isomorphism
W≅Hom_A(C,A), compatible with precomposition by endomorphisms of C.
There is also a natural identification

    Hom_Λ(Z,(0,A)) ≅ Hom_A(C,A).

Indeed a map from Z to (0,A) is an A-map Y→A that kills im θ.
Since (0,A) is a direct summand of the left regular Λ-module,
W is a direct summand of Hom_Λ(Z,Λ). The positive first-Ext values in
the table therefore imply that Hom_Λ(Z,Λ) fails both self-Ext and
regular-target Ext vanishing over E. This is a failure at degree one;
no all-degree extrapolation from a vanishing window is involved.

The evaluation module Z over E was checked separately. Its failure of
regular-target vanishing is not substituted for the test of the associated
Hom module.

## The commutative rings obtained from E

The center is spanned by

    1, b, d1,d2,d3, ab, ac1,ac2,ac3,ac4.

Its radical squares to zero. The commutator ideal of E is spanned by
ac1,ac2,ac3,ac4. Thus its abelianization is commutative with basis
1,a,b,c1,c2,c3,c4,d1,d2,d3,ab and radical cube zero. Both assertions
also follow immediately from the certified presentation.

These commutative rings lie in classes already known to satisfy ARC.
For the radical-cube-zero statement, the exact literature assertion is
in Huneke–Leuschke, *On a conjecture of Auslander and Reiten*,
[arXiv:math/0305001v2](https://arxiv.org/abs/math/0305001v2), local TeX
`references/items/arxiv/math-0305001v2/source/arxiv-source.tex`, lines
147–156, crediting Huneke–Şega–Vraciu. The radical-square-zero case is
also stated at lines 129–135. No assertion that arbitrary centers or
abelianizations preserve ARC witnesses is made.

The endomorphism-ring transfer theorem for cotilting modules does not
apply to Z. In particular Z is not faithful: three upper primitive
idempotents act by zero. A Wakamatsu tilting module must admit an
embedding of the regular module into a finite sum of its copies, and is
therefore faithful. Cotilting modules satisfy this condition. The exact
definitions and transfer theorem were checked in Divaani-Aazar,
Mahin Fallah and Tousi, *Cotilting invariance of the Auslander–Reiten
conjecture*, [arXiv:2507.20458v2](https://arxiv.org/abs/2507.20458v2),
local source `references/items/arxiv/2507.20458v2/source/Cotilting_invariance_ARC.tex`, lines
337–348 (main theorem), 398–438 (tilting, Wakamatsu tilting and cotilting
definitions). Self-orthogonality alone does not supply those hypotheses.

## Exact certificate and replay

Program:
[witness_endomorphism.py](../../experiments/commutative-auslander-reiten/witness_endomorphism.py).
Backend: Python QPA, qpa-rust 0.2.1, exact rational arithmetic. All
Hom, endomorphism radical, quotient, dual, projective-cover and Ext
operations use that engine. There is no random sampling.

Generate from the existing source artifacts:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/commutative-auslander-reiten/witness_endomorphism.py
```

Replay the self-contained certificate:

```bash
uv run python experiments/commutative-auslander-reiten/witness_endomorphism.py \
  --verify data/commutative-auslander-reiten/witness-endomorphism.json
```

The local, untracked artifact is
`data/commutative-auslander-reiten/witness-endomorphism.json`.
At this checkpoint it is 70,472 bytes, SHA-256
`b96a47a733cbc63d2205fb724347d986f5578314f71f41c750ae1c42ce347e70`.
Regeneration changes timestamp metadata; replay does not require a hash
allowlist or matching QPA Git revision.

The certificate contains the source witness's arrow matrices, the
92-to-111 structure-map data, nine endomorphism generators with 146
nonzero entries in total, source-file hashes and the result table.
The generator entries have zero-based row and column indices and exact
rational strings. The source witness retains its documented opposite-
quiver convention; the verifier converts it to QPA row actions. Zero-
dimensional vertex spaces are handled explicitly.

The replay checks:

1. each proposed generator is a genuine Λ-endomorphism, by checking
   its vertex maps against all arrow actions;
2. the nine generators satisfy the displayed presentation on Z;
3. the fifteen displayed basis words give linearly independent maps
   in the QPA-computed 15-dimensional End space, proving the algebra
   identification;
4. the center and abelianization invariants, the stability and dimension
   of the 92-dimensional subspace, the 19-dimensional quotient and its
   dual, and the stated first-Ext dimensions.

Generation and certificate replay both passed. A negative control
replaced the generator a by a+1; the replay rejected it with
`RelationNotSatisfiedError`. This tests certificate validation, not an
independent mathematical audit or an independent software implementation.

Generation uses the previously recorded source files
`data/auslander-reiten-counterexample/arc-5376-witness.json` and
`data/auslander-reiten-counterexample/arc-super-connecting/witness112.json`.
Their regeneration instructions remain in their owning thread's
construction records. Replay needs only the new certificate and the
tracked verifier, not those original files. The source witness's
all-degree counterexample proof remains a separate dependency.

## Canonical implications

The direct endomorphism-ring step for the fixed rational witness produces
a noncommutative local algebra, and both its center and abelianization
fall into known positive commutative classes. The natural associated
Hom module already fails at first Ext. These results close these exact
tests and provide an explicit intermediate algebra for later constructions.
The commutative Artinian campaign remains active and unresolved.
