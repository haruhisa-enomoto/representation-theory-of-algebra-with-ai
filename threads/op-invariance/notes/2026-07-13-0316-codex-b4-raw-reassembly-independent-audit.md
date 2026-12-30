Date: 2026-07-13 03:16 JST
Agent: codex
Type: proof

# Independent audit of the raw scalar B4 reassembly

## Verdict

I independently checked
`2026-07-13-0311-codex-b4-raw-wall-reassembly-and-balance.md`
against the literal both-returns definition, the implementation of the
`sigma`-arrow occurrence words, Lemmas C/D/X, and the already audited active
cross-isolation theorem.  The proof passes in its stated scope: for a basic
representation-finite algebra over an algebraically closed field,

```text
B4_Q = number of chain sigma-orbits O=(y_0,...,y_L), L>=4
       - sum_O [y_(L-4)->y_(L-2)],

B4_S = number of the same chain orbits
       - sum_O [y_2->y_4],
```

and the two displayed indicators agree for every orbit.  Hence
`B4_Q=B4_S`.  This is a valid replacement for the old use of the refuted
Lemma X'''; it does not use the literal fed-`q5` assertion whose relation to
raw B4 had remained unclear.

This closes only the scalar B4 gate.  Folded foreign `E1/W4` flux and the
complete corank-four assembly remain open.

## 1. Literal four-set and endpoint audit

The implementation `chain_sigma_orbits` writes a maximal noncyclic arrow
orbit as

```text
beta_e=(y_(e+1)->y_e),        tau(y_e)=y_(e+2).
```

Maximality makes `y_(L-1)` projective and `y_1` injective.  If `L>=4`, then

```text
d=y_(L-1), c=y_(L-2), b=y_(L-3), a=y_(L-4)
```

have `d` strictly projective, `a,b,c` nonprojective, and

```text
d->c->b->a,       tau(b)=d,       tau(a)=c.
```

Conversely every eligible raw wall arrow is the unique penultimate
occurrence of such a word.  The strict injective/projective conditions are
exactly the availability of the two preceding/terminal occurrences; this
also works for repeated bare vertices because occurrences, rather than
vertex labels, are being parametrized.

For the literal deleted set `{a,b,c,d}`, I re-enumerated every possible
extra internal predecessor:

- `d->b` and `c->a` rotate to loops;
- `a->b` is equivalent to `d->a`, and either gives a 2-cycle with `b->a`
  whose two members are not `tau`-fixed, contrary to Lemma D;
- the only possible extra predecessors of `c` are `a->c` and `b->c`.

The first is precisely the raw descent mark.  For the second, translation
incidence gives

```text
b->c  iff  tau(c)->b  iff  d->tau(c).
```

But the required wall arrow `d->c` also gives `tau(c)->d`.  Thus the old
`ptau` event creates a 2-cycle at the strictly projective `d`; Lemma X makes
`d` injective, a contradiction.  Hence `ptau=0`, and there is no omitted
third blocker.  This proves the raw formula directly rather than inferring it
from a later packet refinement.

## 2. Orbitwise balance audit

For even `L=2m`, put `E_j=y_(2j)`.  Translation incidence twice gives

```text
E_j->E_(j+1)  iff  E_(j+2)->E_j  iff  E_(j+1)->E_(j+2).
```

It therefore propagates every ascent along the complete parity rail.  The Q
and S marks are `E_(m-2)->E_(m-1)` and `E_1->E_2`; they agree.  At the short
endpoint `L=4`, this is the direct equality
`[y_0->y_2]=[y_2->y_4]`, so no separate fold or endpoint clause is missing.

For odd `L=2m+1`, the even rail is the source `tau`-component of the eligible
odd edge and the odd rail is its target.  The S mark `y_2->y_4` is source
activity, while the Q mark `y_(L-4)->y_(L-2)` is target activity.  If neither
component is active both indicators vanish.  If either is active, the
independently audited active cross-isolation theorem makes the eligible edge
a self-loop; ascent propagation on that common component supplies the other
mark.  Thus the indicators agree in both cases.  This use of cross-isolation
is within its raw eligible-odd-edge scope and does not import a fed-set
hypothesis.

## 3. Computational re-verification

I reran

```bash
bash tools/uv-run python \
  experiments/op-invariance/b4_raw_reassembly_control.py
```

and recovered:

```text
36 AR sides;
68 eligible wall positions;
4 raw descent events;
0 ptau events;
6 folded eligible words.
```

On every side, direct enumeration from the three literal internal
predecessor equalities agrees with `raw-descent-ptau`.  Q and reversed-S raw
counts, descent counts, and direct B4 counts agree case by case.  The scope
includes the folded `general_m4_00018` and periodic-feeder
`general_m4_00197` controls, seven Q-side `L=4` words, and the examples which
invalidated the older shortcuts.  The computation is a handedness and fold
control, not proof input.

## 4. Dependency status

The scalar B4 theorem is now `proved/agent` and independently checked.  It
uses the already proved Lemma X and active cross-isolation theorem, but not
Lemma X''' or the untrusted Claude corank-four assembly.  It does not imply
the ordered/folded E1 identity or corank four by itself.

## Proposed ledger changes

None without owner instruction.  If the owner records this progress, mark
the algebraically closed scalar B4 balance as `proved/agent; independently
verified: codex 2026-07-13`, cite both the proof and this audit, and leave
folded foreign E1/W4, corank four, and general OP open.
