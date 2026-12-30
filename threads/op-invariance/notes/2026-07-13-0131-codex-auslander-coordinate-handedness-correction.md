Date: 2026-07-13 01:31 JST
Agent: codex
Type: correction

# Handedness correction for the Auslander coordinate-ideal dictionary

## Outcome

Under the repository convention

```text
A-modules are right modules,
Gamma = End_A(G)^op,
I_C = Gamma e_C Gamma,
B_C = Gamma/I_C,
```

the correct coordinate-ideal dictionary is

```text
C is Q-closed/right rejective
  iff (I_C)_Gamma is projective
  iff Ext^2 in mod-Gamma of ((B_C)_Gamma,Gamma_Gamma) vanishes;

C is S-closed/left rejective
  iff _Gamma I_C is projective
  iff Ext^2 in Gamma-mod of (_Gamma B_C,_Gamma Gamma) vanishes.       (1)
```

The opposite handedness in Sections 5--6 of
`2026-07-12-2157-codex-iyama-rejective-audit.md`, Sections 3 and 7 of
`2026-07-13-0110-codex-auslander-moduli-discreteness-and-smoothness-obstruction.md`,
and the corresponding sentence in
`2026-07-13-0125-codex-signed-mesh-campaign-synthesis.md` is a translation
error.  This note supersedes those side labels.  The geometric obstruction,
Ext calculation, and left/right enumerator equality themselves are unchanged.

## 1. Where the opposite enters

Iyama's category-to-ring correspondence uses the category algebra itself:

```text
mathcal C  ->  mathcal C(M,M),
Gamma_Iyama -> pr Gamma_Iyama,
```

and Theorem 3.2(2) says that a right rejective subcategory corresponds to an
idempotent ideal which is projective as a **left** module over
`Gamma_Iyama`; see `CHAIN.tex`, lines 881--891 and 913--916.

For `mathcal C=add_A(G)` in the repository convention, however,

```text
Gamma_Iyama = mathcal C(G,G) = End_A(G) = Gamma^op.                  (2)
```

Thus Iyama-left over `Gamma_Iyama` means right over the repository's
`Gamma`.  Taking opposites in the left-rejective statement gives the second
line of (1).  The earlier audit correctly identified `add_A(G)` with
projective left `Gamma`-modules but then inadvertently applied Theorem 3.2
as though Iyama's ring were that same `Gamma`, rather than `Gamma^op`.

This also agrees with the independent trace proof in
`2026-07-11-1533-grade-defect-a2-obstruction.md`: the trace inclusion for a
Q state is a monic right approximation and its coordinate ideal is
projective as a right `Gamma`-module.

Consequently formulas (5.1)--(5.2) of the 2026-07-12 audit must be read with
Q attached to right-projective coordinate ideals and S attached to
left-projective coordinate ideals.  Since (5.2) asserts equality of the two
enumerators, swapping their displayed order does not alter the OP
reformulation.

## 2. Corrections to the moduli note

The defect spaces in Section 3 of the 2026-07-13 moduli note should be

```text
D_Q(C) = Ext^2 in mod-Gamma of ((B_C)_Gamma,Gamma_Gamma),
D_S(C) = Ext^2 in Gamma-mod of (_Gamma B_C,_Gamma Gamma).            (3)
```

Accordingly, Proposition 7.1 should say:

```text
Q = coordinate points in the right-projective-kernel open loci
    of the right regular quiver-Grassmannians/right-module Quot schemes;

S = coordinate points in the left-projective-kernel open loci
    of the left regular quiver-Grassmannians/left-module Quot schemes.     (4)
```

Proposition 7.2 as written uses right multiplication on the left regular
Grassmannian, so it directly treats the S-side locus in (4).  The Q-side
statement is its exact dual: left multiplication acts on the right regular
Grassmannian.  Both actions fix every two-sided ideal, since for a unit `u`

```text
Iu=I=uI.
```

In the hereditary `A2` fixed-locus computation,

```text
ka is left-projective  -> extra noncoordinate S-side fixed point,
kb is right-projective -> extra noncoordinate Q-side fixed point.         (5)
```

The `A2` non-Q coordinate quotient `B=T_1` in Sections 2 and 6 is a right
`Gamma`-module.  Its calculation

```text
Ext^1_Gamma(T_1,T_1)=Ext^2_Gamma(T_1,T_1)=0,
Ext^2_Gamma(T_1,Gamma) != 0
```

therefore supports the corrected Q-side statement in (1), rather than
requiring any change to the example.

## 3. What remains valid

Only the Q/S side labels above change.  The following conclusions of the
moduli note remain valid verbatim after that relabelling:

- coordinate quotient families have locally constant vertex support;
- corank-one coordinate quotients are isolated smooth points even when the
  corresponding Q or S condition fails;
- standard Quot self-obstructions do not detect the universal-coefficient
  projectivity condition;
- projective-kernel loci are open;
- natural unit actions fix all two-sided ideals;
- noncoordinate projective fixed ideals already occur for hereditary `A2`;
- the Boolean virtual-Euler pushforward equality is OP itself.

The synthesis sentence saying that Q and S occupy the "left/right"
projective-kernel loci must therefore be read as "right/left".  No other
claim in that synthesis is changed by this correction.

## Proposed ledger changes

- If the Auslander coordinate-ideal interface is later recorded, use (1):
  Q corresponds to right-projective coordinate ideals and S to
  left-projective coordinate ideals under
  `Gamma=End_A(G)^op` for right `A`-modules.
- Attach the same corrected sides to the Ext-defect bundles and
  projective-kernel moduli loci.
- Keep all geometric obstruction conclusions and OP itself at their prior
  statuses.
