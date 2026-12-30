Date: 2026-07-13 10:45 JST
Agent: codex
Type: proof

# Dynkin interface orientation wash

## Outcome

The split-map argument in
`2026-07-13-1041-codex-terminal-fiber-wash-independent-audit.md` does not
use type A or terminality.  It gives a general ORT transport theorem.

Let `Delta` be a simply-laced Dynkin graph, let `Q,Q'` be two orientations of `Delta`,
and let `J` be any vertex subset.  Assume that the two orientations agree
on every edge with at least one endpoint in `J`; only edges wholly in the
complement may be reversed.  Index the quotient-closed subcategories of
`mod kQ` and `mod kQ'` by the same Weyl-group element `w` using the
Oppermann--Reiten--Thomas correspondence.  Then

```text
C_w(Q) intersect ind(kQ_J) = C_w(Q') intersect ind(kQ'_J)       (0.1)
```

under the common identification of modules supported on `J`.  Moreover the
same `w` preserves the total number of selected indecomposables.  Hence the
complete graded fibers over every exact quotient-closed interface state are
identical.

This is stronger than the terminal type-A theorem used for the new
uniform-overlap two-walk OP class.  It is an orientation-gauge theorem for
arbitrary Dynkin interfaces.  It does not change the orientation on the
interface or across its boundary.

The field is algebraically closed, as in the checked ORT source.

## Theorem and proof

Let `Pi_Q` and `Pi_Q'` be the preprojective algebras.  If an edge outside
`J` is reversed from `a:i->j` to `b:j->i`, identify the doubled arrows by

```text
b |-> a*,                  b* |-> -a.                       (1.1)
```

This is an idempotent-preserving preprojective-algebra isomorphism.  Taking
the identity on unchanged doubled arrows makes the combined isomorphism the
identity on all arrows incident with `J`.  It preserves

```text
I_i=Pi(1-e_i)Pi
```

and therefore every product `I_w`.

Let `N` be a module supported on `J`, extended by zero to the whole graph.
By ORT Theorem 2.3,

```text
N in C_w(Q)
```

if and only if `N` is an indecomposable summand of `I_w` restricted to
`kQ`.  Equivalently, there are module maps

```text
N --i--> I_w|_(kQ) --p--> N,              p i=1_N.          (1.2)
```

For an arrow wholly outside `J`, both morphism equations in `(1.2)` are
automatic because the corresponding spaces of `N` are zero.  For an arrow
with an endpoint in `J`, the orientation and the arrow map of the common
`I_w` are identical for `Q` and `Q'`.  Thus the same component maps `i,p`
satisfy `(1.2)` for `Q` if and only if they satisfy it for `Q'`.  This proves
`(0.1)` for every indecomposable `N` supported on `J`.

ORT removes exactly `ell(w)` indecomposables.  Writing `Phi^+(Delta)` for
the positive roots,

```text
|C_w(Q)|=|Phi^+(Delta)|-ell(w)=|C_w(Q')|.                  (1.3)
```

Fix an exact interface state `E`.  Equations `(0.1)` and `(1.3)` pair the
same Weyl labels in the two restriction fibers and preserve the normalized
exponent `|C_w|-|E|`.  Therefore

```text
sum_(C|J=E) q^(|C|-|E|)
```

is orientation-independent under the stated exterior changes.  This proves
the graded theorem.

The ORT source is
`references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`:
the leftmost-word/complement correspondence is at lines 469--500, the
ideals and summand category at 502--520, and Theorem 2.3 at 523--527.

## Fiber-product transport corollary

Suppose a module category has an independently proved closure-system
decomposition as a fiber product of Dynkin hereditary pieces over common
full interface subcategories.  Reorienting arrows in a piece only on edges
disjoint from every interface leaves each normalized interface fiber
unchanged by the theorem.  Contracting the same fiber tensors therefore
leaves the full quotient-closed profile unchanged.

Applying the same statement separately to the literal opposite transports
an OP theorem from one reference orientation to all such exterior
reorientations.  This is exactly the step used in
`2026-07-13-1032-codex-full-terminal-fiber-wash-and-mixed-arm-op.md`.
The corollary does not itself assert a fiber-product decomposition, and it
does not permit an orientation change on or incident with an interface.

## Proposed ledger changes

None without owner instruction.  If later recorded, the Dynkin interface
orientation wash is `proved/agent`; applications must separately prove their
closure-system fiber-product decomposition and the reference OP theorem.
