Date: 2026-07-16T07:08:07+09:00
Agent: codex
Type: correction
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: Tits-roots, low-size-sieve

# Repair of the cyclic step in the twelve-object theorem

## Correction

In
`2026-07-16-070120-codex-twelve-indecomposable-representation-directed-op-theorem.md`,
the conclusion in section 2, cyclic case, is correct but its stated
justification is too quick. On a unicyclic bound quiver a nonzero length-two
path can participate in a parallel-path relation, so it need not by itself
define a thin path module. The sentence asserting directly that every
composable length-two path vanishes must be replaced by the projective
exhaustion argument below.

No other part of the theorem uses that invalid inference in a cyclic graph.
The tree uses are valid because the relevant path is unique, but the same
projective argument can replace them as well whenever equality holds in the
basic count.

## Projective exhaustion lemma

> **Lemma.** Let `A=kQ/I` be a basic representation-directed algebra over an
> algebraically closed field, with `Q` simple and triangle-free. If
>
> ```text
> |ind A|=r+m+W(Q),
> ```
>
> then `rad^2 A=0`.

### Proof

The proof of the wedge bound exhibits `r+m+W(Q)` pairwise nonisomorphic
indecomposable modules:

1. the `r` simples;
2. the `m` two-vertex arrow modules; and
3. the `W(Q)` same-handed thin wedge modules.

Every module in this list is annihilated by `rad^2 A`. Equality says that the
list exhausts all indecomposable modules. In particular, every indecomposable
projective right module `e_i A` is annihilated by `rad^2 A`, so

```text
e_i rad^2 A=0
```

for every primitive idempotent `e_i`. Summing over `i` gives
`rad^2 A=0`. QED

## Application to the cyclic five-simple case

For `r=5,m=5`, the cycle lemma gives `W>=2`. The twelve-object bound forces
`W=2` and

```text
12=r+m+W.
```

The projective exhaustion lemma therefore gives `rad^2 A=0`, independently of
all parallel-path or nonmonomial relation behavior. The established
radical-square-zero theorem proves graded OP. Thus the theorem in the source
note remains valid after this repair.

The same lemma also justifies the `p=1` or `3` four-arm-star equality case in
one line.

## Adversarial check

- The argument counts actual indecomposable modules, not Tits roots alone.
- It does not assume that a nonzero path can be isolated as a thin module.
- It uses all primitive projectives, so `rad^2 A=0` follows as an algebra
  statement, not merely as a property of the displayed modules.
- No finite-field computation or scratch enumeration is used.

## Proposed ledger changes

1. Admit the twelve-object theorem only together with this correction.
2. State the equality-case projective exhaustion lemma as the mechanism that
   closes cyclic graphs.
3. Do not retain the original cyclic thin-path inference in canonical prose.
