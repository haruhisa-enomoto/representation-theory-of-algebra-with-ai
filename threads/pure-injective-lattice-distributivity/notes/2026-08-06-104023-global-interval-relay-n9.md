# The interval obstruction is global, not injective-by-injective

Date: 2026-08-06T10:40:23+09:00
Agent: Codex (GPT-5)

## Correction to the first bridge

The terminal-grade assertion `(TG)` in the preceding
[eight-vertex note](2026-08-06-103019-terminal-grade-interval-bridge.md) is
not true for every bounded poset with perfect simples. The exact `GF(2)`
nine-vertex extension found two failures, at indices 1290 and 1326 among the
2,045 bounded nine-element posets.

At index 1290, `pd I(7)=2` but every principal interval submodule `J[a,7]`
has grade one. At index 1326, the analogous failure is `I(6)`. Exhaustive
enumeration of the ten nonzero submodules of each exceptional thin injective
found no grade-two submodule at all. Thus even the broader local assertion
"every injective over a simple-perfect incidence algebra contains a
grade-`pd I` submodule" fails in this poset class.

## The surviving global bridge

The exact reduction needed for the purity conjecture is weaker:

```text
(GI)  if all simples are perfect and A is not Auslander regular, then
      there are a <= x with grade J[a,x] > pd S(x).
```

Indeed, put `p(x)=pd S(x)=grade S(x)`. If the regular coresolution is pure,
claim 1 places `I(x)` in `I^{p(x)}` and every nonzero submodule of `I(x)`
must have grade `p(x)`. The interval in (GI) contradicts this. Therefore (GI)
implies `pure => Auslander regular` for bounded poset incidence algebras.

## Exact nine-vertex evidence

Among all 2,452 bounded posets through nine elements over `GF(2)`:

- 1,426 have all simple modules perfect;
- 65 of these are Auslander regular and 1,361 are not;
- 12,406 indecomposable injectives and 47,098 principal intervals were
  checked over the simple-perfect algebras;
- every one of the 1,361 non-Auslander-regular algebras has an interval with
  grade strictly larger than the projective dimension of its socle simple.

The two local exceptions exhibit the relay explicitly. For index 1290, the
failed injective is `I(7)`, but `I(5)` and `I(6)` contain grade-two intervals
while `p(5)=p(6)=1`. For index 1326, the failed injective is `I(6)`, but
`J[0,5]` has grade two while `p(5)=1`. So absence of a local witness at one
injective forces no failure of the global obstruction.

There is also a sharp degree split. Of the 1,361 non-Auslander-regular cases,
1,360 have a degree-one/grade-two witness. The only remaining algebra is the
nine-element poset at index 826; there `pd S(1)=2` and
`grade J[0,1]=3`. Every observed witness gap is one. Thus a proof can first
target the field-independent degree-one exit-set criterion, with only a
higher-degree relay left after that mechanism is exhausted.

Evidence:

- [higher-grade interval computation](../../../results/pure-injective-lattice-distributivity/higher-grade-interval-obstructions-n9.md)
- `data/pure-injective-lattice-distributivity/terminal-grade-intervals-n9.json`

## New proof target

The universal task is now to prove (GI), not (TG). A plausible induction
should choose a non-Auslander injective of minimal or maximal position and
allow its terminal defect to move to a neighboring injective when no
principal restriction of the original injective raises grade. The two
nine-vertex exceptions provide the first exact models of that relay.

## Canonical implications

- Claim 8 remains correct at its stated `n <= 8` scope, but its local
  terminal-grade assertion is not a viable universal conjecture.
- Over `GF(2)`, purity implies Auslander regularity for incidence algebras of
  every poset with at most nine elements.
- The global interval obstruction (GI) is the current sharp poset-level proof
  bridge.
