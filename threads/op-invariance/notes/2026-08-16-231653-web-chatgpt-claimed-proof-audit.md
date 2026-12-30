Date: 2026-08-16 23:16:53 JST
Agent: Codex
Type: correction
Campaign: Web ChatGPT claimed-proof audit

# Audit of the Web ChatGPT claimed universal OP proof

## Campaign mandate

Status: resolved.

### Exact target

Audit the claimed proof in
an owner-supplied Web ChatGPT claimed proof
of the quotient--submodule equidistribution conjecture for every
representation-finite finite-dimensional algebra, with its claimed extension
to representation-finite Artin algebras.

### Scope and exclusions

The campaign belongs to `op-invariance`. It audits the submitted argument and
its cited Auslander--Reiten/rejective input. It does not resume the parked
universal-OP routes or authorize changes to the live paper.

### Resolution standard

By owner direction, the campaign resolves as soon as either a fatal flaw in the
submitted proof is certified or the entire proof is established. Invalidity
of the proof does not refute the conjecture.

## Outcome

The submitted proof is invalid. Its elementary hull construction is sound,
but the load-bearing Lemma 2 is not proved. Equations (2.8)--(2.10) assert a
rank-preserving correspondence between right-projective and left-projective
coordinate ideals which neither transpose nor Auslander--Reiten defect duality
supplies. No target coordinate ideal, subcategory, or quotient algebra is
constructed.

This is a fatal gap, not a request for a routine citation. For
`B = mod A`, Lemma 2 is exactly equality, by cardinality, of the faithful
quotient-closed and faithful submodule-closed profiles. The established
annihilator-localization theorem says that these equalities for all factor
algebras are equivalent to universal graded OP. Thus the missing lemma already
contains the universal conjecture's unresolved faithful core.

The claimed proof is therefore refuted **as a proof**. Lemma 2 itself is not
refuted by this audit; it remains an unproved target-strength assertion.
Universal graded OP remains `open`, and no theorem or paper evidence status
changes.

## Audit by section

### 1. Biclosed hulls

Lemma 1 is correct. If `C` is quotient-closed, a quotient `Y=X/K` of a
subobject `X` of an object `C` in `C` embeds in `C/K`, which again belongs to
`C`. Hence `Sub C` is closed under both subobjects and quotients. The dual
argument for `Fac D` is also correct.

A full additive subcategory closed under subobjects and quotients is one of the
simultaneous Q/S fixed points. In the present representation-finite module
setting it is `mod(A/I)` for an annihilator ideal `I`; in particular it is an
abelian category with enough projectives and injectives. Thus the submission's
use of injectives and projectives inside a biclosed hull can be justified.

### 2. The one-sided ideal dictionary

The one-sided parts of Section 2 are essentially correct, subject to the
declared `Gamma = End_B(G)` convention.

- If `X` is quotient-closed, the functor of maps into `Y` which factor through
  `X` is represented by the trace `t_X(Y)`, and the coordinate ideal `[X]` is
  projective on the corresponding side.
- Conversely, projectivity of that ideal makes each such subfunctor
  representable by an object of `X`; applying this to an epimorphism from an
  object of `X` proves quotient closure.
- The submodule/left-projective statement is dual.

These facts are the standard rejective/coordinate-ideal correspondence. They
identify the two families to be counted; they do not equinumerate them.
Tsukamoto's precise cited form says only that `add(e Gamma)` is right
(respectively left) rejective exactly when `Gamma e Gamma` is projective as a
right (respectively left) module:
`references/items/papers/tsukamoto-strongly-qh-algebras-and-rejective-subcategories/source/main.tex`,
lines 750--780. Its global-dimension-two theorem constructs a right rejective
chain and, separately, a left rejective chain (lines 1134--1158); it gives no
all-subcategory right--left correspondence.

### 3. Fatal failure at (2.10)

After defining the two one-sided families in (2.8), the submission says:

> Auslander’s defect duality, applied to the minimal projective presentations
> of the quotient modules, gives mutually inverse correspondences.

No map is then defined. Starting with a right-projective coordinate ideal
`I = Gamma e Gamma`, the coordinate quotient `M = Gamma/I` has projective
dimension at most one on the corresponding side. Transposing a projective
presentation gives a module of the form

```text
Tr M = coker(P_0^* -> P_1^*)
```

on the opposite side. The transpose theory does **not** say that this module
is another coordinate quotient `Gamma/Gamma f Gamma`. It does not supply an
idempotent `f`, prove that the output is a quotient of the regular module, or
prove that its coordinate ideal is projective on the other side. Those are
exactly the assertions required to define the alleged target `Y` in (2.10).

The cited ARS source explicitly gives transpose only as a duality after
factoring module categories by projectives; double transpose recovers the
original object only in that stable sense. See
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr.txt`,
lines 5005--5260. Its defect theorem compares the covariant and contravariant
defects of one fixed short exact sequence (lines 6316--6495). Neither result
preserves coordinate quotients or produces a right--left bijection of
idempotent ideals.

There is an exact Auslander-algebra label duality nearby, but it is weaker than
the needed statement. Iyama records that `Ext^2(-,Gamma)` pairs the simple
modules of projective dimension two, while Nakayama-type constructions pair
the complementary boundary simples:
`references/derived/text/iyama-symmetry-duality-n-gorenstein.txt`, lines
64--86. This pairs individual simple **labels**. It does not show that the
set of labels surviving in `Gamma/Gamma e Gamma` is carried to the surviving
set of another coordinate quotient satisfying the opposite one-sided
projectivity condition.

Consequently the phrase after (2.11), asserting that transpose and Nakayama
"interchange the following conditions," simply restates the missing
correspondence. The appeal to double transpose proves no involution on the
coordinate-quotient locus.

### 4. The rank calculation does not repair the gap

Equation (2.12) presupposes a target coordinate quotient
`Gamma/[Y]`. Since no `Y` has been constructed, there are no two quotient
algebras whose Grothendieck-group ranks can be compared. Pairing all simple
labels of `Gamma` with all simple labels of `Gamma^op` does not determine which
labels survive a coordinate quotient on the other side.

If such a target existed and the surviving labels were paired, the calculation
`rank K_0(Gamma/[X]) = m-|X|` would indeed prove preservation of cardinality.
That calculation is conditional on the missing assertion and cannot establish
it.

### 5. Partition and final sum

Section 3's partition is correct once the hull is known to have enough
injectives/projectives. A quotient-closed `C` with `Sub C=E` contains every
injective of `E`, and conversely a quotient-closed subcategory of `E`
containing those injectives has submodule hull `E`; the dual statement is
valid. The summation in Section 4 would finish the proof if Lemma 2 were
available.

Thus the proof has one concentrated but theorem-sized failure: all later steps
depend on a correspondence that has been asserted, not derived.

## Relation to established thread state

The failure matches the existing Auslander-algebra boundary rather than
opening a new proof route:

- `op-invariance:8` identifies universal OP with faithful Q/S equality over
  factor algebras.
- The literature audit
  [`2026-07-11-2328-auslander-socle-criterion-literature-audit.md`](2026-07-11-2328-auslander-socle-criterion-literature-audit.md)
  verifies the one-sided rejective dictionary and explains why defect,
  tilting, Ringel, and Gorenstein dualities do not compare all coordinate
  quotients.
- `op-invariance:10` records that rigid universal coordinate mechanisms fail;
  this does not refute aggregate OP, but it prevents replacing the missing
  argument by an implicit fixed relabeling.

## Canonical implications

- Record the inbound proof as invalid at Lemma 2, while keeping universal
  graded OP `open`.
- Do not change the live paper or any theorem evidence status.
- Treat future invocations of a general rank-preserving "epi--mono" or
  "right--left rejective correspondence" as requiring an explicit map on
  coordinate quotients; the standard one-sided rejective correspondence is
  insufficient.
