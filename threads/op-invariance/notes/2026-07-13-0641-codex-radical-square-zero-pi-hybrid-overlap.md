Date: 2026-07-13 06:41 JST
Agent: codex
Type: proof

# Exact overlap of radical-square-zero algebras with the PI/hybrid AR theorems

## 0. Outcome and relation to the existing theorem

The radical-square-zero side class is already closed by the stronger theorem
in ledger row 4 and its independent audit
`threads/result-audit/notes/2026-07-11-1354-q1-radical-square-zero-audit.md`:
over an algebraically closed field, every representation-finite algebra with
square-zero radical satisfies OP, with

```text
R_Q(A;q)=R_S(A;q)=P_{W(G)}(q)/(1+q)^v.                         (0.1)
```

Thus the new PI and hybrid translation-quiver theorems are not needed to
prove this class.  Their overlap with it can nevertheless be characterized
exactly, and is much smaller.

Let `k` be algebraically closed and let

```text
A=kQ/J^2
```

be basic and representation-finite.  Count a loop once in both the incoming
and outgoing degree.  The following conditions are equivalent.

1. Every indecomposable summand of every almost-split middle term is
   projective-injective (the hypothesis PI-AR).
2. Every almost-split middle term is either indecomposable or a
   multiplicity-free direct sum of projective-injectives (the local
   middle-term hypothesis in HSP-AR, before imposing acyclicity of the AR
   quiver).
3. Every vertex of `Q` has incoming and outgoing degree at most one.
4. `A` is a radical-square-zero Nakayama algebra; equivalently, every
   connected component of `Q` is an isolated vertex, a consistently oriented
   path, or a consistently oriented cycle (a loop is a cycle of length one).

Consequently:

- PI-AR covers exactly the radical-square-zero Nakayama algebras, including
  the cyclic ones;
- HSP-AR, which additionally assumes an acyclic AR quiver, covers exactly the
  components which are isolated vertices or consistently oriented paths;
- every genuinely branching radical-square-zero algebra lies outside both
  AR criteria, even though it satisfies OP by `(0.1)`.

Thus the hybrid theorem does not enlarge PI-AR inside the radical-square-zero
class.  Its extra branching mechanism is genuinely aimed at other algebras.

## 1. Almost-split sequences at the simple walls

Write `S_i`, `P_i`, and `I_i` for the simple, indecomposable projective, and
indecomposable injective at a vertex `i`.  For an arrow `a:i->j`, let `E_a`
be the length-two arrow module with top `S_i` and socle `S_j`.

Representation-finiteness over the algebraically closed field excludes
parallel arrows: two parallel arrows give a Kronecker component in the
separated quiver.  Since `J^2=0`,

```text
rad P_i = direct_sum_(a:i->j) S_j.                            (1.1)
```

Hence a minimal projective presentation of a nonprojective `S_i` begins

```text
direct_sum_(a:i->j) P_j  ->  P_i  ->  S_i  -> 0.              (1.2)
```

Applying transpose and duality gives the beginning of the minimal injective
copresentation of `tau S_i`, whose injective envelope is

```text
direct_sum_(a:i->j) I_j.                                     (1.3)
```

For square-zero radical, the almost-split sequence ending at a
nonprojective simple has injective middle term and its left map is an
injective envelope.  Therefore `(1.2)`--`(1.3)` give the exact formula

```text
0 -> tau S_i -> direct_sum_(a:i->j) I_j -> S_i -> 0.          (1.4)
```

Dually, for a noninjective `S_j`,

```text
0 -> S_j -> direct_sum_(a:i->j) P_i -> tau^(-1) S_j -> 0.     (1.5)
```

These formulas are direct-sum and multiplicity safe; they are statements
about actual almost-split sequences, not merely arrows in an unvalued AR
quiver.

The literature input is Auslander--Reiten--Smaloe, *Representation Theory of
Artin Algebras*, Chapter V: Proposition 2.5/2.6 constructs the almost-split
sequences at simple end terms from the minimal projective/injective
presentations, and Proposition 3.5 says that for `J^2=0` the corresponding
middle is injective/projective and the boundary map is the
injective envelope/projective cover.  Checkable local OCR:

```text
references/derived/text/
  auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt
```

at lines 7620--7654 and 7900--7925.  Formula `(1.4)` follows by substituting
the explicit presentation `(1.2)`; `(1.5)` is its dual.

## 2. Any branching degree violates the hybrid hypothesis

Suppose first that a vertex `i` has at least two outgoing arrows.  Formula
`(1.4)` is then an almost-split sequence with decomposable middle.  Moreover,
none of its summands `I_j`, for `a:i->j`, is projective.

Indeed, if `I_j` were projective, its top would be simple.  Since the arrow
`i->j` occurs in the top of `I_j`, one would have `top I_j=S_i` and hence
`I_j` would be the unique indecomposable projective `P_i`.  But a nonsimple
`I_j` has simple socle `S_j`, whereas

```text
rad P_i = direct_sum_(b:i->ell) S_ell
```

has at least two simple summands.  This is impossible.  Thus `(1.4)` is a
decomposable middle with no projective-injective summand.  It violates both
PI-AR and the weaker local HSP-AR alternative.

Dually, if `j` has at least two incoming arrows, `(1.5)` is decomposable and
none of its projective summands `P_i` is injective.  Therefore either kind of
branching forces failure of both hypotheses.  This proves

```text
(PI-AR or local HSP-AR) => indeg(i),outdeg(i) <= 1 for every i. (2.1)
```

Notice why this argument cannot be replaced by the tempting assertion that
the middle summands are always the two-dimensional arrow modules.  If a
target has other incoming arrows, the summand `I_j` is larger than `E_a`.
The injective/projective formulas `(1.4)`--`(1.5)` are the correct invariant
description.

## 3. The degree condition implies PI-AR

Now assume every incoming and outgoing degree is at most one.  Then every
nonisolated component of the separated graph is a single edge.  Equivalently,
the only nonsimple indecomposable modules are the arrow modules `E_a`.

For each arrow `a:i->j`, uniqueness of the outgoing arrow at `i` and the
incoming arrow at `j` gives

```text
E_a = P_i = I_j.                                              (3.1)
```

Thus every nonsimple indecomposable is projective-injective.  The only
almost-split sequences are, for the arrows `a:i->j`,

```text
0 -> S_j -> E_a -> S_i -> 0,                                 (3.2)
```

and every middle term is the single projective-injective `E_a`.  This proves
PI-AR and hence the local HSP-AR alternative.  Together with `(2.1)`, it
proves the four-way equivalence in Section 0.

## 4. Acyclicity and the exact HSP subfamily

Under the degree condition, the AR quiver is obtained from `Q` by replacing
each arrow `i->j` with

```text
S_j -> E_(i->j) -> S_i.                                      (4.1)
```

A consistently oriented path therefore produces an oriented AR path, while
a consistently oriented cycle produces an oriented AR cycle of twice the
length (a loop gives the familiar two-cycle `S_i <-> E_a`).  Hence the AR
quiver is acyclic exactly when `Q` has no cyclic component.  This proves the
claimed exact HSP-AR subfamily.

## 5. Diagnostic checks

A temporary QPA extraction checked the actual almost-split middles for the
following controls; it is not proof input.

```text
directed A2, A3, A4 paths:       PI and HSP pass;
directed 3-cycle:                PI passes, AR acyclicity fails;
A3 in-fork and out-fork:         branching middle, non-PI summands;
D4 in-star and out-star:         branching middle, non-PI summands;
mixed four-vertex branch:        same failure even when I_j is larger than E_a;
loop plus an exit:               same failure, and the AR quiver is cyclic.
```

The scratch checker is

```text
.research-scratch/op-invariance/
  radical-square-zero-class-20260713/check_hybrid.py
```

and is intentionally not permanent evidence.

## Proposed ledger changes

None without owner instruction.  If recorded, add only the exact overlap
classification above as a scope note beside PI-AR/HSP-AR.  Do not record a
new radical-square-zero OP theorem: ledger row 4 is already stronger and was
independently audited.
