Date: 2026-07-15T11:37:41+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: translation-quiver-realizability, signed-morse-matching

# Independent audit of the actual-boundary cyclic residue package

## Verdict

The mathematical package in
`2026-07-15-111958-codex-actual-boundary-hall-matching-and-four-object-cyclic-residue-exclusion.md`
and its determinant addendum survives independent audit at its stated scope.
The actual-AR reversal theorem remains open: the new conditions are necessary
filters, the Hall theorem matches wall vertices rather than terminal packets,
and the four-object computation is neither an AR-realization theorem nor an
unbounded result.

## Structural proofs

For an indecomposable projective `P`, the minimal right almost-split map is
`rad P -> P`; hence decomposition of `rad P` gives

```text
ell(P)-sum_(Y->P)m(Y,P)ell(Y)=ell(top P)>0.
```

Dually, `I -> I/soc I` gives the stated injective identity.  Thus the old
charge-`2` vector has both boundary defects `1-(1+2+2)=-4` and cannot be an
actual composition-length vector.

If `tau w=w` and distinct projective/injective vertices `P,I` are each in a
two-cycle with `w`, the boundary identities give `ell(P),ell(I)>ell(w)`, while
both occur in the mesh ending at `w`.  This contradicts
`2ell(w)>=ell(P)+ell(I)`.  The distinctness qualification is essential and is
correctly retained.

For the reachability theorem, if `U` is successor-closed and
`j=tau x in U\I`, a nonempty mesh supplies `j->y->x`, so
`tau^{-1}(U\I) subset U\P`.  Therefore
`|I intersect U|>=|P intersect U|`.  Taking `U=Reach(S)` for `S subset P`
gives Hall's inequality, and `|P|=|I|` gives a perfect reachability matching.
Nothing in this proof transports packet signs or critical residues.

The two displayed zigzag contradictions also check directly.  In the first,
the meshes give `l3=2l1`, while `l2>l1` implies
`l0=l1+l2>l3`, contrary to the injective inequality `l3>l0`.  In the second,
again `l3=2l1`, while `l0>l1` implies
`l2=l0+l1>l3`, contrary to the projective inequality `l3>l2`.

## Computation and controls

The permanent command reran successfully and reproduced byte-identical JSON
and Markdown artifacts.  An independent brute enumeration of all `209`
partial injections and all `2^12` loop-free binary digraphs reproduced the
successive counts

```text
13745, 13109, 3455, 1427, 1274, 872, 866, 96.
```

An independent linear-program feasibility check disagreed with none of the
exact rational internal-mesh or two-sided-boundary decisions.  A separately
implemented prior terminal scanner agreed on all `866*2=1732` shores.  The
`96` preboundary residues are four `24`-label classes; all fail the boundary
test, while the `36` boundary-feasible labelled survivors have empty critical
residue and zero shore charge/mismatch.

Independent exact determinants are `-8` for the old witness, `0,0,1,1` for
the four residue classes, and `1,1,1` for the three controls.  This is only a
secondary diagnostic: determinant one excludes neither zigzag and is not a
sufficient realizability or deletability criterion.

A fresh QPA module-order check gives the canonical Nakayama wall maps

```text
nak2c3:         0->0, 1->1;
lollipop_dual:  0->2, 1->3;
loop_two_exits: 0->3, 1->4, 2->5.
```

For `nak2c3`, direct enumeration finds exactly the two stated translation-
quiver anti-isomorphisms: `(4 5)` and `(0 1)(2 3)`.  Both transport all four
terminal terms, whereas the canonical total `tau+nu` transports only masks
`61,62`.  Thus the note correctly keeps canonical Nakayama transport separate
from noncanonical anti-isomorphism symmetry.

One artifact-format repair is required before commit.  The result Markdown
contains the scope in prose and records the command and conventions, but it
lacks an explicit computation `Date:` line and a labelled exact `Scope:` line.
The generator and regenerated result should add them; this does not alter the
mathematical verdict.

## Proposed ledger changes

- Admit the two boundary identities, distinct-wall tau-fixed pinch lemma, and
  projective-to-injective reachability Hall theorem as independently audited
  `proved/agent` results.
- Admit the exact four-object loop-free binary discriminator as
  `verified-computationally`, explicitly retaining its necessary-condition,
  bounded, unvalued scope.
- Retain determinant one only as a diagnostic, and distinguish the canonical
  Nakayama extension from the two accidental `nak2c3` anti-isomorphisms.
- Keep arbitrary actual-AR cyclic terminal wall-charge reversal open.
