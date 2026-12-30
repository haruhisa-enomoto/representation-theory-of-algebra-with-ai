Date: 2026-07-14T22:55:53+09:00
Agent: codex
Type: correction
Strand: marked-ideal-factors
Campaign: naked-projective-envelope
Related strands: extriangulated-factors, factor-tau-ladders, exact-rejectivity

# Adversarial audit of the naked-projective package

## Scope and verdict

This audits the following package before ledger synchronization:

```text
2026-07-14-223434-codex-projective-ideal-factor-extriangulated-envelope.md
2026-07-14-223700-codex-naked-projective-exactness-criterion.md
2026-07-14-224708-naked-projective-four-wall-and-root-rr-separation.md
2026-07-14-224837-codex-extriangulated-projective-root-visibility.md
2026-07-14-224910-codex-naked-projective-static-wall-dictionary.md
```

The core package survives the audit:

1. the canonical induced extriangulated structure is exact exactly when the
   indecomposable projective `P` is simple;
2. the relative and quotient walls are
   `add(A,tau^-P)`, `add(DA,P)` and their stated images;
3. the lifted projective-wall visibility lemma is valid and correctly uses
   weak idempotent completeness upstairs rather than in the quotient;
4. `Qamb subset Dfl`, with equality of the two families exactly when `P` is
   injective, and `Samb=Infl`;
5. the cut-wall formula and the hereditary `A2` and inward-`A3` separations are
   valid.

There is one substantive correction to the claimed minimality, one harmless
rank-zero qualification, and one implicit ideal-quotient lemma worth making
explicit.

Both permanent checks were rerun successfully:

```text
uv run python experiments/op-invariance/naked_projective_exactness.py
uv run python experiments/op-invariance/naked_projective_tau_wall_probe.py
```

## 1. Exactness proof and the two meanings of `m`

In the nonsimple proof, choose a simple submodule `L subset P`.  Since the
inclusion `L -> P` is nonzero, a generating family for `Hom(L,P)` containing
that inclusion has at least one member.  Thus the approximation multiplicity
in

```text
L -> P^r
```

has `r>=1`; there is no zero-middle edge case hidden in this construction.
The length argument gives

```text
length(coker)=r length(P)-1,
```

so neither endpoint becomes zero in the ideal quotient.  In particular the
proof establishes failure of both categorical monicity and epicity, although
failure of monicity alone already proves nonexactness.

The simple case is also valid over an artin base: every submodule and quotient
of a finite sum of copies of a simple module is again a finite sum of copies
of that simple.  Hence the exactness theorem needs no algebraically closed
field hypothesis.

## 2. Relative walls and lifted visibility

For projective `P`, the `add P`-conflations are the `Hom(-,P)`-exact short
exact sequences.  The standard AR identity turns this into the relative
structure with projective wall `add(A,tau^-P)`; its injective wall is
`add(DA,P)`.  The usual convention is that `tau^-P=0` when `P` is injective.
The unchanged extension bifunctor in the projective-injective quotient then
gives exactly the two asserted quotient walls.

The lifted visibility proof is sound.  If a relative projective deflation
factors modulo `[add P]` through a lift of `D`, adjoining its correction through
`add P` gives an actual factorization upstairs.  Heller cancellation makes the
right factor a relative deflation.  Projection therefore supplies the desired
extriangulated deflation, without any WIC assumption on `U_P`.  The dual
argument is identical.

## 3. Ideal-quotient isoclasses and the genuine shell

The shell proof implicitly uses the following elementary lemma.

> Let `C` be Krull--Schmidt, let `I=add P`, and let `X,Y` be indecomposables
> not in `I`.  Then `pi X` is indecomposable in `C/[I]`, and
> `pi X isomorphic pi Y` implies `X isomorphic Y` in `C`.

Indeed, `[I](X,X)` is a proper ideal of the local ring `End(X)`, hence lies in
its radical.  If `f:X->Y` and `g:Y->X` are inverse modulo `[I]`, then `gf` and
`fg` are units.  Consequently `f` has both a left and a right inverse and is
an isomorphism.  The same local-ring observation shows that `End(pi X)` is
local.

For noninjective `P`, the module `Q=tau^-P` is nonprojective and is not `P`.
The lemma therefore proves that `pi Q` is nonzero, indecomposable, and not
isomorphic to any surviving old projective.  Thus the claimed shell really is
one genuine new isoclass.  The coatom omitting it proves strictness of
`Qamb subset Dfl`; the dual wall has no shell, so `Samb=Infl` remains valid.

## 4. Rank-zero qualification

In the polynomial statement, `m=|ind U_P|` is unrelated to the approximation
multiplicity above.  If `m=0`, then necessarily the factor is the zero category
in the present representation-finite setting and `P` is injective.  The family
equality still holds, but the notation

```text
[q^(m-1)](F_Dfl-F_Qamb)
```

becomes `[q^-1]` and should simply be omitted.  The clean statement is:

```text
if m>=1, the q^(m-1) coefficient is 1 for noninjective P and 0 for injective P;
if m=0, F_Dfl=F_Qamb=1.
```

No noninjective case is lost: if `P` is noninjective, the surviving shell
`pi(tau^-P)` forces `m>=1`.

## 5. Correction: `A2` is not globally minimal

The statements in the exactness and visibility notes that hereditary `A2` is
the minimal naked-projective failure, or is minimal by number of simple
modules, are false without the word *hereditary*.  The dual numbers already
give a one-simple example:

```text
A=k[x]/(x^2),   P=A,   U_P=add S,
canonical extriangle S -> 0 -> S.
```

Here `P` is a nonsimple indecomposable projective-injective, so the canonical
factor is nonexact.  This example is already recorded correctly in the
four-wall note.  The appropriate minimality statements are:

- `k[x]/(x^2)` is minimal by number of simple modules and by number of
  surviving indecomposable vertices;
- hereditary `A2` is the minimal hereditary witness;
- hereditary `A2` is also the smallest displayed witness in which the plus
  and minus cut vertices are distinct.

This correction does not affect the exactness theorem or any wall formula.

## 6. Cut and inward-`A3` audit

Iyama's factor rule gives all intrinsic plus-projectives in exactly three
ways: old projectivity, killing the old translate (the relative shell), or
killing the whole old AR middle while the translate survives (the cut set).
These cases prove the stated disjoint formula.  The minus formula is dual; a
minus translation shell cannot be created by killing projective `P`.

In hereditary `A2`, killing the projective-injective AR middle leaves two
isolated objects and the extriangle `S->0->T`, giving the four stated families.
In inward `A3`, killing the endpoint projective leaves the relative and
intrinsic plus walls equal, while the single-middle mesh relation kills every
map from that wall to the displayed object `3`.  Since the zero subcategory is
always right rejective, this remains a field-independent strict separation
between intrinsic root visibility and RR.

## Proposed ledger changes

- Synchronize the core naked-projective dictionary as proposed in the audited
  notes.
- Do not call hereditary `A2` globally minimal: record it as the minimal
  hereditary/distinct-cut witness, and record `k[x]/(x^2)` as the one-simple
  minimal witness.
- State the top-coefficient correction only for `m>=1`, with the zero-category
  case handled separately.
- When using the unique-shell argument, cite the local-endomorphism
  ideal-quotient lemma above to rule out accidental quotient isomorphisms.
