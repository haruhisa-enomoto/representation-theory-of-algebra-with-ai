Date: 2026-07-14T13:49:40+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: mechanism-guided realization/refutation

# Addendum: exact directions at an injective `b`-arm wall

## 1. Sharpening of the correction

The correction
`2026-07-14-134653-codex-b-arm-injective-wall-correction.md` correctly
withdraws the claimed exclusion of an injective carrier `s->b`.  Its local
sentence that the paired map `a->s` “may be either” a proper monomorphism or
proper epimorphism is too loose once the full boundary inequalities are
restored.  The exact injective branch is

```text
s injective  ==>  s nonprojective,
S>B,  A>S,  A>U,
s->b and a->s are proper epimorphisms.                (1.1)
```

This sharpening does not reinstate the attempted contradiction.  A proper
epimorphism onto an injective module need not split unless that target is
also projective.

## 2. Proof

Because `s` is injective, the irreducible map `s->b` cannot be a
monomorphism: a monomorphism from an injective splits.  It is therefore a
proper epimorphism, so

```text
S>B.                                                  (2.1)
```

The exact boundary identity places this occurrence inside `E_b`:

```text
S<=e_b<=X<U.                                         (2.2)
```

Write `R>=0` for the total length of the other `b`-arm occurrences.  The
mesh ending at `b` is

```text
A+B=U+S+R.
```

Using `U>S>B` gives

```text
A-S=U+R-B>0,       A-U=S+R-B>0.                      (2.3)
```

Hence the irreducible map `a->s` cannot be monic by length and is a proper
epimorphism.  If `s` were also projective, that epimorphism would split,
contrary to irreducibility.  Thus `s` is nonprojective, proving (1.1).

## 3. Exact search branch

For each of the at-most-two `b` carriers `s`, use the following exhaustive
status split:

```text
s noninjective:  r_s=tau^(-1)s exists and b->r_s;

s injective:     s is nonprojective, S>B,
                 both s->b and a->s are proper epimorphisms,
                 and there is no inverse translate r_s.
```

In particular no `b` carrier is projective-injective: the noninjective
branch excludes injectivity, while (1.1) excludes projectivity in the
injective branch.  Projectivity remains open only in the noninjective
branch.

## Proposed ledger changes

- Refine the open `b`-arm wall into the two exact branches in Section 3.
- Do not infer a contradiction from the injective branch; retain its
  realizability as open.
