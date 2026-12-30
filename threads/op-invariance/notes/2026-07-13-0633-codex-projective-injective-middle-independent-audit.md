Date: 2026-07-13 06:33 JST
Agent: codex
Type: correction

# Independent audit of the projective-injective-middle TQ theorem

## Outcome

I independently reconstructed and adversarially checked Theorem PI-TQ in
`2026-07-13-0623-codex-projective-injective-middle-tq-op.md`.  The pure
translation-quiver theorem passes exactly as stated, including empty meshes,
arbitrary positive multiplicities, overlapping branching meshes, oriented
cycles, and arbitrary arrows which lie on both unused boundaries.

There are two useful scope corrections to the discussion around its algebra
corollary.

1. The split/valuation-one hypothesis is unnecessary.  The algebra corollary
   holds for every representation-finite Artin algebra: the two first ladder
   layers use the same Krull--Schmidt support of the same almost-split middle
   term.  Asymmetric valuations do not matter because the argument only asks
   whether a surviving summand is present.
2. The PI and single-middle hypotheses are transverse for arbitrary marked
   translation quivers, but not after passage to an actual module category.
   Full-set ladder coverage forces every indecomposable almost-split middle
   term to be projective-injective.  Thus PI-AR subsumes SM-AR, and the
   acyclicity assumption in the previously stated SM-AR corollary can be
   removed.

The strengthened algebra statement is therefore:

> **Theorem PI-AR (field-free form).**  Let `A` be a representation-finite
> Artin algebra.  If every indecomposable summand of the middle term of every
> almost-split sequence in `mod A` is projective-injective, then
>
> ```text
> R_Q(A;q)=R_S(A;q).
> ```
>
> In particular, this holds, with no acyclicity assumption, if every
> almost-split middle term is indecomposable.

This is a strengthening, not a defect in the narrower split corollary stated
in the audited note.

## 1. Independent reconstruction of the first-layer collapse

Let `P=V-dom(tau)`, `I=V-im(tau)`, and `C=P cap I`.  For a nonprojective
vertex `x`, write `N_x` for the support of its predecessor multiset.  Under
PI, `N_x` is contained in `C`.

For a deleted set `D`, the internal first middle of the factor ladder at
`x in D-P` is

```text
theta_D(x)=sum_(c in D cap N_x) m(c,x)c.                       (1.1)
```

If this is zero, the factor-translation term is also zero by the zero-middle
rule, so the ladder dies immediately.  If it is nonzero, every term is a
deleted old projective, so the ladder has already reached the Q wall.  No
higher positive-part subtraction is ever evaluated.  Hence

```text
D is Q-good
iff D cap N_x is nonempty for every x in D-P.                  (1.2)
```

This proves at once that multiplicities are irrelevant and that `N_x=empty`
forces `x` to be absent from every Q-good set.  It also disposes of the
possible nontermination issue in cyclic TQs: a nonwall start either dies or
hits the wall at its first layer, while a wall start is covered at layer zero.

Every noninjective vertex is uniquely `z=tau(x)`.  Translation incidence
pairs the successor support of `z` with `N_x`.  Since `N_x` is contained in
`C`, every nonzero internal first reverse layer has reached the old injective
wall.  Thus

```text
D is S-good
iff D cap N_x is nonempty for every tau(x) in D-I.             (1.3)
```

These really are identical clauses; overlapping sets `N_x` introduce no
independence assumption.

## 2. Audit of the subset bijection

The decompositions

```text
V=(V-P) disjoint_union C disjoint_union (P-I),
V=(V-I) disjoint_union C disjoint_union (I-P)
```

are exact.  The partial translation is a bijection `V-P -> V-I`.  Moreover
`|P|=|I|`, because `tau` is an injection from its domain onto its image, and
therefore `|P-I|=|I-P|`.  Choose any bijection `rho:P-I -> I-P` and define

```text
x |-> tau(x)  on V-P,
c |-> c       on C,
p |-> rho(p)  on P-I.                                        (2.1)
```

The three image pieces are disjoint and exhaust `V`, so this is a genuine
permutation.  It fixes every active hitting variable in `C`, sends the clause
indexed by `x` in `(1.2)` to the clause indexed by `tau(x)` in `(1.3)`, and
pairs the unused wall variables `P-I` and `I-P`.  Therefore it is a
cardinality-preserving bijection between Q-good and S-good deleted sets.
Since the ambient number of vertices is fixed, it also preserves kept rank.

The only completely unpaired boundary arrows are arrows from an old injective
to an old projective.  A boundary-looking arrow that is read by the reverse or
forward ladder is already constrained by translation incidence; PI forces its
read endpoint into `C`, so traversing it reaches the relevant wall.  This is
the precise version of the boundary assertion in the audited note.

## 3. Overlapping cyclic stress test

The following marked multiquiver simultaneously tests branching overlap,
multiplicity, cycles, and unused boundary arrows.  Take

```text
V={0,1,2,3},     tau(2)=3, tau(3)=2,     P=I=C={0,1},
N_2=N_3={0,1}.
```

Give the two meshes multiplicities

```text
2(0->2)+(1->2),        2(3->0)+(3->1),
(0->3)+2(1->3),        (2->0)+2(2->1),
```

and add the ignored boundary arrows `0->1`, `1->0`, and a loop at `0`.
The translation-incidence identities hold, both branching meshes overlap in
both middle vertices, and the `tau`-component is periodic.  Equations
`(1.2)`--`(1.3)` give on both sides the deleted-set polynomial

```text
1+2t+5t^2+4t^3+t^4,
```

hence the kept profile `[1,4,5,2,1]`.  This example is diagnostic only; the
proof does not use realizability or computation.

As a further hostile check, a scratch equality-orbit generator sampled 250
PI translation multiquivers at each size `1<=n<=7`, with multiplicities in
`{0,1,2}` and no acyclicity or loop restriction.  It checked the local clause
against the full positive-part ladder on every subset and its reverse.  All
1,750 presentations passed with no nontermination; 94 of the presentations
had overlapping branching supports.  The exact command was

```bash
bash tools/uv-run python \
  .research-scratch/op-invariance/pi-middle-independent-audit-20260713/audit_pi_tq.py
```

This bounded probe is not proof input and is intentionally not a permanent
certificate.

## 4. Field-free algebra passage

Let

```text
0 -> tau X -> E_X -> X -> 0                                  (4.1)
```

be an almost-split sequence.  Assume every indecomposable summand of `E_X`
is projective-injective.  In the factor category determined by `D`, the first
Q middle at `X` is exactly the direct sum of those Krull--Schmidt summands of
`E_X` which belong to `D`, with their actual multiplicities.  It is either
zero, in which case the ladder dies, or it contains an old deleted projective
and reaches the wall.

On the S side the start paired with `X` is the noninjective `tau X`.  The
first reverse middle is obtained from the left map in the very same sequence
`(4.1)`, hence has the same surviving Krull--Schmidt support; every such
summand is an old injective.  Consequently the Q and S hitting clauses and
the permutation of Section 2 apply verbatim to indecomposable isoclasses.

No equality between the two coordinates of an AR valuation is used.  Even if
the two irreducible dimensions differ, positivity makes presence of a
surviving projective-injective summand the only datum read before the wall.
The independently audited factor-ladder characterization then identifies the
two good-set families with quotient-closed and submodule-closed
subcategories.  This proves the field-free PI-AR theorem.

## 5. Why actual single-middle AR quivers lie in PI-AR

Assume every `E_X` in `(4.1)` is indecomposable.  Take the full deleted set.
Its complement is the empty subcategory, which is both quotient-closed and
submodule-closed, so every full-set Q and S ladder must reach its old wall.

If `E_X` were nonprojective, the Q ladder at `X` would have first layer
`E_X`.  The irreducible component `tau X -> E_X` makes `tau X` a summand of
the almost-split middle ending at `E_X`; single-middle makes it the whole
middle.  The next ladder layer is therefore

```text
(tau X - tau X)_+=0,
```

before reaching a projective, a contradiction.  Hence `E_X` is projective.
The reverse argument starts at `tau X`: if `E_X` were noninjective, its unique
next reverse middle would be `X`, which cancels the reverse translation term
`X`; this contradicts full-set S coverage.  Hence `E_X` is injective as well.

Thus every actual single-middle almost-split term is projective-injective.
This argument uses neither acyclicity nor a split field.  The pure SM-TQ
theorem remains genuinely transverse because an arbitrary marked TQ need not
satisfy the full-set coverage axiom forced by the empty subcategory.

## Audit verdict

PI-TQ is correct as stated.  PI-AR is correct in the stronger field-free
scope above, and it subsumes the actual-algebra SM-AR class without an
acyclicity hypothesis.  No counterexample was found; overlapping branching
does not create an interaction because all active shared variables already
lie on both old walls.

## Proposed ledger changes

None without owner instruction.
