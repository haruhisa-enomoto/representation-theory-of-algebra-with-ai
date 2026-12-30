Date: 2026-07-13 11:45 JST
Agent: codex
Type: correction

# Independent audit of the singleton-rejection shell Horn theorem

## Verdict

I independently audited
`2026-07-13-1132-codex-singleton-rejection-shell-horn-theorem.md`, including
the arbitrary-direct-sum step, the reverse restoration order, and the use of
Iyama's numerical source rejection to localize the approximation objects.

The following claims pass.

1. If `C'=add(ind C-{P})` is two-sided rejective, with epic left
   approximation `P -> P^+` and monic right approximation `P^- -> P`, then

   ```text
   X union {P} is Q-closed  iff P^+ is in X,
   X union {P} is S-closed  iff P^- is in X
   ```

   for every respectively Q- or S-closed `X` in `C'`.
2. In `mod A`, singleton rejectability makes `P` projective-injective and
   the approximation objects are `P/soc P` and `rad P`.  Their summands are
   the outgoing and incoming AR neighbours of `P`.
3. Along a specified saturated singleton rejective chain, reverse
   restoration gives exactly the acyclic Horn rules `(4.2Q)--(4.2S)` of the
   audited note.
4. The residual summands of all these relative approximation objects lie in
   the ordinary ambient one-arrow shell of the full rejected packet.

Thus, in this chain-filtered scope, the entire exact restoration fiber is
determined by the marked ordered packet and shell **support**.  This proves
the deletion-sign-chamber conclusion sought in the one-shell program; it is
stronger than dependence on the positive scalar Green values.

It does not prove literal equality of effective Schur matrices, does not
treat an irreducible multi-point packet without a singleton filtration, and
does not by itself compare the Q and S Horn rank polynomials.  General OP
therefore remains open.

## 1. Direct-sum audit

Suppose

```text
f:X_0 direct-sum P^r ->> Y,       X_0 in X, Y in ind C'.
```

Every component `P -> Y` factors through the epic left approximation, so
`f` factors through `X_0 direct-sum (P^+)^r`.  The induced second map is
still epic because its composite is epic.  If `P^+ in X`, quotient closure
of `X` puts `Y` in `X`.  Conversely `P^+` is itself a quotient of `P`.
This proves both directions without reducing to quotients of one summand.
The monic/right-approximation argument is the exact dual and is equally
direct-sum safe.

For an indecomposable projective-injective module `P`, its socle is simple
and essential.  A map `P -> Y`, `Y` indecomposable and not `P`, cannot be a
split monomorphism; hence its nonzero kernel contains `soc P`.  This proves
factorization through `P/soc P`.  Dually, a non-split epimorphism into the
local projective `P` has image in `rad P`.  These are the standard source and
sink boundary maps, so the AR-neighbour interpretation is correct.

## 2. Chain audit and the direction of the indices

Write

```text
C_0 superset C_1 superset ... superset C_m,
ind C_(i-1)-ind C_i={P_i}.
```

Starting with a closed base in `C_m`, restore in the order
`P_m,P_(m-1),...,P_1`.  Just before `P_i`, the already available packet
vertices are exactly those `P_j` with `j>i`.  If `P_i` is omitted, closure
persists because the two-sided rejective subcategory `C_i` is both factor-
and submodule-closed in `C_(i-1)`.  If it is selected, the one-point lemma
forces precisely the summands of the relative left or right approximation.
This proves the index direction and the acyclicity of the displayed Horn
system.

No uniform-fiber assertion is used.  For `k[x]/(x^2)`, the rule says that
the projective-injective can be restored only after the simple, reproducing
the known unequal singleton fibers.

## 3. Audit of the Iyama shell localization

The relevant source is the full OCR

```text
references/derived/text/iyama-generalization-rejection-lemma.ocr.txt.
```

At lines 186--220 Iyama's source mesh operator is, in the notation of the
audited note,

```text
phi^- T = T-theta^-T+tau^-T.
```

The deformation at lines 438--572 changes an object/complex vector by
`-phi^-T`; legal packet rejection and its projected-quiver test are at lines
689--740.  Theorem 5.4 at lines 1063--1111 identifies the unique terminal
state with the principal rejective compression.  The Artin-algebra passage
is explicitly authorized at lines 164--170.

Consequently the cumulative terminal compression has the form

```text
L_i=P_i-sum_a phi^-T_a,       T_a supported in the rejected prefix.
```

Outside the packet and all source middles `theta^-T_a`, its coefficient is
only `-sum_a(tau^-T_a)_Y`, hence is nonpositive.  But `L_i` is an actual
object, so all Krull--Schmidt coefficients are nonnegative.  Such an outside
coefficient must therefore vanish.  This proves the one-arrow-shell support
bound; the sink statement is dual.

The load-bearing point is terminal identification with the direct rejective
compression.  Generic formal mesh subtraction would not be enough, since it
need not end in a nonnegative object.

## 4. Exact remaining OP residue

For a complete singleton chain ending in zero, the two closure systems become
two acyclic implication systems

```text
Q: P_i -> ind L_i,             S: P_i -> ind R_i.
```

The theorem does not identify these implication posets, their ideal rank
polynomials, or a rank-preserving matching between them.  Source/sink duality
only produces the second system; it does not make the two systems equal on
the same algebra.  Any OP theorem for this class still needs an independent
Nakayama-pair or ladder argument matching their aggregate profiles.

## Proposed ledger changes

None without owner instruction.  The audited singleton and chain shell-Horn
claims are `proved/agent`; effective Schur-operator equality, irreducible
multi-point fibers, and the aggregate Q/S Horn balance remain open.
