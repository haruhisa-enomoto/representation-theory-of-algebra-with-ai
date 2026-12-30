Date: 2026-07-13 11:52 JST
Agent: codex
Type: correction

# Independent audit: a complete two-sided singleton chain is Nakayama

## Verdict

I independently checked
`2026-07-13-1148-codex-complete-singleton-chain-is-nakayama-op.md`.
The theorem and its OP consequence pass:

```text
complete saturated two-sided singleton rejective chain
  => every indecomposable is uniserial
  => A is Nakayama
  => L_Q(A) and L_S(A) are ranked-isomorphic products of chains.
```

This closes the complete-chain residue left open in my earlier
`2026-07-13-1145-codex-singleton-shell-horn-independent-audit.md`.  That
earlier residue remains correct for a partial chain over a nonzero terminal
category and for irreducible multi-point packets.

The theorem gives no new algebra class beyond Nakayama, but it is a new exact
characterization of what a complete two-sided one-point rejection strategy
can possibly reach.

## 1. Independent uniseriality proof

Let

```text
mod A=C_0 superset C_1 superset ... superset C_m=0,
ind C_(i-1)-ind C_i={P_i}.
```

Transitivity of rejective inclusions identifies each `C_i` with the module
category of a factor algebra of the algebra underlying `C_(i-1)`.  Therefore
an old object has the same submodules in the two consecutive categories.
Also `C_i` is submodule-closed in `C_(i-1)`.

Induct upward from `C_m=0`.  Assume all indecomposables of `C_i` are
uniserial.  The only new indecomposable in `C_(i-1)` is the singleton-
rejectable `P_i`, hence it is projective-injective there.  If it is not
simple, write its radical as a direct sum of indecomposables.  Every summand
lies in `C_i` and is uniserial.  Since an indecomposable injective has simple
essential socle,

```text
soc(rad P_i)=soc(P_i)
```

is simple.  Two nonzero radical summands would contribute two nonzero simple
socles, a contradiction.  Hence `rad P_i` is one uniserial indecomposable.
Because the indecomposable projective `P_i` is local, every proper submodule
lies in this uniserial radical.  Thus `P_i` is uniserial.  This completes the
induction and proves the claimed Nakayama conclusion.

No AR-quiver deletion assumption is involved; the factor-algebra embedding
and two-sided submodule closure are the load-bearing inputs.

## 2. Independent ranked-OP proof

For a Nakayama algebra, the indecomposables with fixed simple top `S_a` form
one chain of lengths `1,...,c_a`, where `c_a=length(P_a)`.  If a direct sum
surjects onto a uniserial target, one component is epic: otherwise all images
lie in the unique maximal submodule.  Hence

```text
L_Q(A) isomorphic to product_a [0,c_a].
```

Dually, fixed-socle indecomposables form chains of heights
`d_b=length(I_b)`, and an embedding into a direct sum has a monic component
because the kernels of maps from a uniserial source are linearly ordered.
Thus

```text
L_S(A) isomorphic to product_b [0,d_b].
```

For each `ell>=1`, both

```text
#{a:c_a>=ell},        #{b:d_b>=ell}
```

count the indecomposable modules of length `ell`.  Their equality for every
`ell` implies equality of the finite height multisets.  Matching equal-height
chains gives an inclusion- and rank-preserving lattice isomorphism, and

```text
R_Q(A;q)=R_S(A;q)=product_a[c_a+1]_q.
```

This also checks closure under quotients/submodules of arbitrary direct
sums, rather than only individual maps.

## 3. Honest remaining scope

The relative relation

```text
tau_(C_(i-1))(P_i/soc P_i)=rad P_i
```

is the correct local mesh shadow when `P_i` is not simple.  But the quotient
category, translation, and source/sink data change with `i`.  The proof does
not obtain one canonical ambient Nakayama permutation matching all Horn
coordinates; it needs none.

For a partial singleton chain ending at a nonserial residual, the pointed
Q/S identity in Section 2 of the audited note is still an independent OP
obligation.  For a multi-point packet without a singleton filtration, even
the full Horn description remains open.

## Proposed ledger changes

None without owner instruction.  The complete-chain implication and ranked
OP consequence are independently reproved here and are `proved/agent`.

