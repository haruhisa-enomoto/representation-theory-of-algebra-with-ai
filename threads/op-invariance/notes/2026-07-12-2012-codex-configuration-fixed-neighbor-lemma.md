Date: 2026-07-12 20:12 JST
Agent: codex
Type: proof

# Configuration lemma for fixed vertices; the cyclic residue has four hookless and three double-hook shapes

Continuation of the corank-4 campaign after the HPR audit
`2026-07-12-1956-codex-hpr-periodic-component-audit.md`.

## 1. Exact configuration input

Riedtmann's construction starts with `ZDelta` and a configuration `C`.  It
adds a projective-injective vertex `c*` and arrows

```text
c -> c* -> tau^{-1}c
```

for every `c in C`; an admissible group `G` stabilizing `C` gives the finite
AR quiver.  A combinatorial configuration satisfies

```text
(a) for every x, some c in C has k(ZDelta)(x,c) != 0;
(b) k(ZDelta)(c,d)=0 for distinct c,d in C.
```

Exact local source: C. Riedtmann, *Configurations of ZD_n*, J. Algebra 82
(1983), 309--327, local extraction
`references/derived/text/riedtmann-configurations-zdn.txt`, lines 18--91
(construction and conditions).  The same definition is used for all Dynkin
tree classes.  Nonvanishing of compositions along sectional paths is ARS,
*Representation Theory of Artin Algebras*, Theorem VII.2.4, local OCR
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
lines 11780--11825; Corollary VII.2.6 excludes sectional cycles.

## 2. Fixed-neighbor configuration lemma

**Lemma CF.**  Let `Gamma=(ZDelta)_C/G` be a representation-finite
self-injective AR quiver.  Suppose `u` is tau-fixed in `Gamma`, and the
image of a configuration vertex `c in C` is a 2-cycle neighbor of `u`.
Then the image of `c` is also tau-fixed.

Proof.  Choose a lift `x` of `u` and, after moving `c` by `G`, an arrow
`c -> x`.  Since `[tau x]=[x]`, there is `h in G` with

```text
h x = tau x.
```

The mesh rotates `c -> x` to `tau x -> c`.  Since `C` is `G`-stable,
`h c in C`, and applying `h` to the first arrow gives `h c -> tau x`.
Thus there is a two-path

```text
h c -> tau x -> c.                                  (CF-path)
```

If `tau c != h c`, this path is sectional, hence has nonzero composition.
If `h c != c`, this contradicts configuration orthogonality (b).  If
`h c=c`, it is a sectional cycle, excluded by ARS Corollary VII.2.6.
Therefore `tau c=h c`, and in the quotient

```text
[tau c]=[h c]=[c].
```

So `[c]` is tau-fixed. ∎

**Consequence.**  The fixed-center/nonfixed-neighbor mechanism of the 96
local hookless patterns cannot occur at a projective-injective insertion:
the configuration vertex `rad P` lies in the same neighbor tau-orbit and
Lemma CF would fix that orbit.  This is a genuine exclusion for every
standard representation-finite self-injective algebra, including twisted
Möbius/type-D quotients.  It does NOT yet handle a strictly projective wall
in a non-self-injective algebra.

## 3. Exact local shape compression of the cyclic residue

Relabelling the 96 constrained hookless patterns of
`2026-07-12-2110-claude-cyclic-obstruction.md` gives only FOUR structural
types.  In the notation `(E; P; tau|_D)` they are:

```text
F1: E={0<->1, 0<->2, 3->1};       P={3}; tau0=0, tau2=1.

F2: E={0<->1, 0<->2, 1->3,3->2}; P={3}; tau0=0, tau1=2,
    with tau2 either outside D or tau2=1.

A:  E={0->1,0->2,1->3,2->3,3->0};
    P={1}; tau0=1, tau3=0.
```

Thus there are three fixed-center types (`F1`, the two `F2` tau options)
and one ascent type `A`.  In every type the Möbius weight of the four-set
is `-1`: `F1/F2` have one dead endpoint whose ancestor cone is all four
vertices; `A` has two such endpoints, so `-1-1+1=-1`.

The same constrained four-vertex analysis shows that cyclic DOUBLE hooks
have only THREE structural shapes:

```text
D1: E={0->1,0->2,1->3,3->0}; P={1}; tau0=1,tau2=3.

D2: E=the directed 4-cycle 0->1->2->3->0; P={0};
    tau2=0,tau3=1, with tau1 either outside D or tau1=3.
```

So the entire non-acyclic correction to `K4=W4-D4` is seven local shapes:
four hookless additions and three double-hook subtractions.  This is much
smaller and more accurate than "96 unrelated patterns."

The shape compression was obtained by exact relabelling of the existing
constrained enumeration; it is diagnostic until the short hand typology is
written.  It is not used to claim the full corank theorem here.

## 4. Remaining mechanism

The types split naturally:

- `F1/F2` at a projective-injective wall are excluded by Lemma CF.  At a
  strict wall they are terminal events of a chain sigma-orbit visiting the
  tau-fixed neighbor component; their reversed partners are the start
  events of the same decorated run (Lemma DR).
- `A`, `D1`, and `D2` are ascent/descent endpoint patterns.  They are the
  SAME correction already left open in the double-hook count, rather than
  a separate periodic-component mystery.  Mesh rotation propagates the
  ascent and the alternative mesh branch along the projective-to-injective
  tau chain; the far endpoint has the reversed local pattern.

Thus the remaining cyclic task is an endpoint table for these seven signed
shapes.  HPR/Riedtmann classification is no longer being asked to exclude
all of them; configuration theory excludes the self-injective fixed types,
and decorated-run conservation should balance the strict/ascent types.

## Proposed ledger changes

None without owner instruction.  If corank 4 is completed, include Lemma CF
as the self-injective periodic-wall input and record the seven-shape signed
cyclic correction instead of asserting an unconditional hook law.
