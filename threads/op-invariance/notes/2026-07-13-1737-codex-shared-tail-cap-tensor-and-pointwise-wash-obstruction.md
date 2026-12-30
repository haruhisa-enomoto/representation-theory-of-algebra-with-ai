Date: 2026-07-13 17:37 JST
Agent: codex
Type: correction

# Arbitrarily oriented through tails: the exact cap tensor, and why the terminal wash does not compose pointwise

## 0. Outcome

The terminal full-fiber orientation wash from
`2026-07-13-1032-codex-full-terminal-fiber-wash-and-mixed-arm-op.md`
does **not** compose pointwise across a tail shared by two maximal lines.
This fails already when the changed three-vertex tail is the hereditary
source zigzag `A_3`.

There is nevertheless a clean aggregate object which survives every exact
test: the complete normalized **shared-tail cap tensor**, retaining both
right-fork boundary states.  It is identical for all tail orientations in
the stored finite scope, not merely after global contraction.  Thus the
correct all-length target is an orientation-invariant Gram/cap identity,
not a same-Weyl-label gluing bijection.

No all-length arbitrary-orientation theorem is claimed here.  The precise
status is:

```text
same-label terminal-wash composition: refuted;
full cap-tensor orientation invariance: conjectural all-length,
                                      verified on the stored scope.
```

## 1. Exact cap tensor

Fix an orientation word `omega` on the `r` edges of

```text
H_(r,omega)=x_r--...--x_1--2 -> v -> w.                  (1.1)
```

For the first scope requested by the owner, the last letter is `R`, so the
attachment is `x_1->2` and only arrows strictly inside the added tail vary.
The stronger version allows the last letter to vary as well.

Fix also a path beginning at `5`, initially written equioriented,

```text
5 -> y_1 -> ... -> y_s.                                  (1.2)
```

The two hereditary maximal lines in the right cap are

```text
L_+ = H_(r,omega)-5-y_1-...-y_s,
L_- = H_(r,omega)-4,                                     (1.3)
```

where the local arrows are

```text
4 -> w -> 5.                                             (1.4)
```

Their union is the two-walk string algebra with the dead turn `(4->w->5)=0`.
Put

```text
C_+=(v,w,5,y_1,...,y_s),        C_-=(v,w,4).             (1.5)
```

For exact exposed states

```text
E_+ in L_Q(kC_+),        E_- in L_Q(kC_-),               (1.6)
```

define

```text
K_(r,s)^omega(E_+,E_-;q)
 = sum q^(|D_+ union D_-|-|E_+ union E_-|),              (1.7)
```

where the sum is over pairs

```text
D_+ in L_Q(kL_+),        D_- in L_Q(kL_-),               (1.8)
```

such that

```text
D_+ intersect ind H = D_- intersect ind H,
D_+ intersect ind C_+ = E_+,
D_- intersect ind C_- = E_-.                            (1.9)
```

This is the complete normalized restriction tensor of the cap algebra over
the exposed right fork.  The equality in the first line of `(1.9)` is on
**every** interval of the common stem, not only on simples or a marked
gate.  The exact two-walk gluing lemma says that pairs `(1.8)--(1.9)` are
precisely its quotient-closed subcategories, including `Fac(add -)` from
arbitrary direct sums.

The all-length statement needed for arbitrary internal through-tail senses
is

```text
(CAP-orient)
K_(r,s)^omega(E_+,E_-;q)
 =K_(r,s)^(omega')(E_+,E_-;q)                            (1.10)
```

whenever `omega,omega'` have the same length and the fixed attachment
letter `R`.  The natural stronger form allows the attachment letter to vary
and allows an arbitrary fixed orientation on `(1.2)`.

Why `(1.10)` is the correct interface statement is formal.  In the full
four-line double fork, everything on the `3` row pairs with the left cap
only through the exact exposed states `(E_+,E_-)`.  Replacing the cap tensor
therefore leaves the global profile unchanged against **every** continuation
functional.  A reflected copy handles the other through tail.  Hence the
strong form of `(1.10)` on both sides would transport the proved
equioriented two-tail formula to arbitrary internal orientations.

## 2. The A3 source-zigzag obstruction to pointwise washing

Take `r=2,s=0`.  Start with

```text
omega=RR:        x_2 -> x_1 -> 2,                         (2.1)
```

and change only the internal edge to

```text
omega'=LR:       x_2 <- x_1 -> 2.                         (2.2)
```

Thus the attachment `x_1->2` remains fixed and `(2.2)` is exactly the
hereditary `A_3` source zigzag demanded by the adversarial checklist.

Index the two full hereditary lines by the same-Weyl-label terminal wash.
Use the `S_7` labels

```text
w_+=(3,4,1,2,5,6,7),
w_-=(3,2,1,4,5,6,7).                                    (2.3)
```

For orientation `RR`, the two ORT states have the same restriction `F` to
the common stem.  After the same-label changes to `LR`, one obtains

```text
F_+'=F,                    F_-'=F minus {S_(x_2)}.        (2.4)
```

At the same time, the full terminal wash does exactly what it promises:

```text
D_+' intersect C_+ = D_+ intersect C_+,
D_-' intersect C_- = D_- intersect C_-,
|D_+'|=|D_+|,             |D_-'|=|D_-|.                  (2.5)
```

Thus each line separately preserves its exposed state and rank, but the
pair ceases to satisfy the shared-stem equality in `(1.9)`.  The complete
13-module state `F`, both new states, and the labels `(2.3)` are stored in
the paired certificate.  This is an exact refutation, not merely a warning
that a proof was omitted.

Consequently the inference

```text
wash L_+ labelwise + wash L_- labelwise + glue
```

is false.  The 10:32 theorem remains valid in its stated one-line scope;
what fails is its unproved congruence with equality on a larger changed
shared subpath.

## 3. The doubled 0-Hecke local calculation

There is a useful partial positive result.  On a pair of relative orders,
let `D_i` be the doubled conditional comparator which is allowed exactly
when the two copies have the same descent bit at `i`; it applies the
comparator in both copies and counts a kept common root only once.

On all `6^2=36` pairs of three-wire relative orders one has exactly

```text
D_1 D_2 D_1 = D_2 D_1 D_2.                              (3.1)
```

Thus a braid wholly inside the common-root system is compatible with the
Gram contraction.  Equality of the three common kept bits determines the
same local relative order in both copies, and the ordinary 0-Hecke braid
then applies simultaneously.

This does not yet compose through the branch.  Let `A` be the first
branch-specific comparator in one line.  The naive mixed relation

```text
D A D = A D A                                             (3.2)
```

fails on `6` of the `36` input pairs.  This is the local operator shadow of
the pointwise obstruction in Section 2.  A successful proof of `(1.10)`
must replace `(3.2)` by an aggregate addition/orthogonality identity for the
whole branch train; a pure common-root braid calculation is insufficient.

This is precisely the shape of a change-of-basis Gram calculation.  As a
possible technique, Hjalmar Rosengren, *An elementary approach to
6j-symbols (classical, quantum, rational, trigonometric, and elliptic)*,
arXiv:math/0312310v1, treats q-shifted-product basis changes and their
orthogonality/addition laws in the local TeX

```text
references/items/arxiv/math-0312310v1/source/elsj.tex
```

at lines `565--603` and `1051--1057`; lines `1017--1047` record all sixteen
`q/q^{-1}` choices.  No identification with `(1.10)` has been proved, so
this is a method pointer only, not literature evidence for the cap theorem.

## 4. Exact finite scope

The new triplet is

```text
experiments/op-invariance/oriented_shared_tail_cap_probe.py
data/op-invariance/oriented_shared_tail_cap_probe.json
results/op-invariance/oriented_shared_tail_cap_probe.md.  (4.1)
```

Exact command:

```text
bash tools/uv-run python \
  experiments/op-invariance/oriented_shared_tail_cap_probe.py            (4.2)
```

It recomputes the entire tensor `(1.7)`, not only its contraction:

| `(r,s)` | tail words | fixed-attachment words | nonzero boundary pairs | cap categories |
|---|---:|---:|---:|---:|
| `(2,0)` | `4` | `2` | `96` | `35,280` |
| `(3,0)` | `8` | `4` | `96` | `322,560` |
| `(2,1)` | `4` | `2` | `480` | `282,240` |

Every coefficient of every boundary entry agrees among all words in each
row.  In particular, the checks include the owner-priority fixed-attachment
scope and also the stronger attachment-flip cases.  The `s=1` outgoing arm
has no strictly internal orientation yet; arbitrary fixed orientations on a
longer opposite tail remain outside the certified scope.

The same triplet reproduces `(2.3)--(2.5)`, all 36 pure doubled braids, and
the six mixed failures.  These are controls and an exact obstruction; they
do not prove `(1.10)` for unbounded `r,s`.

## 5. Next proof object

The smallest honest next lemma is not another terminal wash.  It is one of
the following equivalent-strength local forms:

1. an orientation-flip change-of-basis matrix on the common-stem ORT state
   space which is adjoint for the two opposite arm kernels;
2. a branch-train addition identity whose contraction is `(1.10)`;
3. an Iyama/rejective or tau-ladder equivalence between the two normalized
   cap fibers, allowed to mix Weyl labels but fixing `(E_+,E_-)` and rank.

Any proposed proof must pass the explicit source-zigzag pair `(2.3)` and
must explain the six mixed failures in `(3.2)`.  A same-label or pointwise
restriction argument cannot do so.

## Proposed ledger changes

None without owner instruction.  If this obstruction is later consolidated,
record only that the same-label shared-tail wash is refuted and that the
aggregate cap tensor is verified on the exact scope in Section 4.  Keep
all-length arbitrary tail orientations open.
