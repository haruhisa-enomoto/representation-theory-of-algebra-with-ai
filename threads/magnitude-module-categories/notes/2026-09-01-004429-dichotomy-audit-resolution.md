# The factor dichotomy audit: true form proved, foundation sound

Date: 2026-09-01T00:44:29+09:00

Agent: Claude (Fable 5)

## Scope and status

The false-dichotomy withdrawal flagged every "ARS V.5.6" citation for
audit.  The audit is now complete and positive: the dichotomy has a
TRUE form, proved below from scratch, and Claims 72, 74, and 75 use
exactly that form, so the entire escape-forest foundation is sound.
The withdrawal note's rejection of the lift/factor case enumeration
was an overreach; the enumeration is restored with proof.  What
remains withdrawn is precisely the crossover form and the two proofs
that used it.  `proved/agent`.

## 1. The true dichotomy

**Theorem 1 (into-cokernel dichotomy).**  Let

```text
zeta: 0 -> B' --f-> X' --q'-> C -> 0
```

be exact and nonsplit with `f` an irreducible monomorphism.  Then for
EVERY homomorphism `h: V -> C`, either `h = q' t` for some
`t: V -> X'`, or `q' = h r` for some `r: X' -> V`.

*Proof.*  Pull `zeta` back along `h`, giving the commutative diagram
with exact rows

```text
0 -> B' -> E  --pi_V-> V -> 0
        |  pi_X        | h
0 -> B' -> X' --q'---> C -> 0
```

and `q' pi_X = h pi_V`.  The edge `B' -> E` composed with `pi_X` is
`f`.  Since `f` is irreducible, `B' -> E` is a split monomorphism or
`pi_X` is a split epimorphism.  In the first case the top row splits,
and a section `V -> E` composed with `pi_X` gives `t` with
`q' t = h`.  In the second case a section `sec: X' -> E` of `pi_X`
gives `r = pi_V sec` with `h r = h pi_V sec = q' pi_X sec = q'`.  ∎

**Theorem 1' (dual, out-of-kernel).**  For an irreducible epimorphism
`g: B -> C` with kernel inclusion `iota: K -> B`: every `u: K -> V`
satisfies `u = t iota` for some `t: B -> V`, or `iota = v u` for some
`v: V -> B`.  (Pushout of the kernel sequence along `u`; the edge
`E' -> C` composes with `B -> E'` to `g`.)

**What stays false.**  There is NO dichotomy for maps out of the
SOURCE of an irreducible monomorphism (nor dually into the target of
an irreducible epimorphism): if `v` is a second irreducible map out
of the same source, inequivalent to `f`, then `v = u f` and `f = w v`
each place an irreducible map in `rad^2`.  This crossover form is
what the withdrawn proofs used.

## 2. Audit results

- **Claims 72, 74, 75: SOUND.**  Each applies the dichotomy to maps
  `h_r: B_r -> C` INTO the cokernel of an irreducible-monomorphism
  sequence — Theorem 1's true form.  Theorem 1 supplies the missing
  proof for the citation; the escape-forest machinery needs no
  repair.
- **The lift/factor enumeration of the reduction note: RESTORED.**
  For an `(NS)` failure at `b_3` with `C = coker(b_3)` simple and
  attached arms `d_l: D_l -> C`, every arm satisfies `d_l = q t_l`
  (case i) or `q = d_l v_l` (case ii): this is Theorem 1 applied to
  `h = d_l` against `0 -> B_3 -> X -> C -> 0`.  The withdrawal
  note's claim that this enumeration was unproven is superseded.
- **Case-collapse Proposition 1 and single-leak Lemma 2: remain
  withdrawn.**  Their branch analyses applied the false crossover
  form (to `v-bar: B_3 -> R_l`, respectively `v-bar: A -> R`).  The
  single-stack Theorem 2 and Corollary 3 depend on the former and
  remain withdrawn; `(NS)` remains open at every configuration.

## 3. The sound platform for (NS) failures and leaks

**Theorem 2.**  Let `q: X -> C` be the quotient of a monic lower arm
`b_3` of a three-middle mesh with `C` simple and unanchored (all-epic
attached mesh), or dually a leaking quotient.  Then exactly one of:

1. `q` is irreducible, and `X` is a middle of `C`'s attached mesh
   (case i for some arm forces `t_l` invertible: `t_l` is a split
   mono into the indecomposable `X` unless `q` is a split epi, which
   `ker q != 0` forbids); or
2. `q` factors through EVERY arm individually: `q = d_l v_l` for all
   `l`, each restriction `v-bar_l: B_3 -> ker(d_l)` makes the arm
   sequence the pushout `(v-bar_l)_* zeta`, and no `v-bar_l` factors
   through `b_3` (that pushout would split, making `d_l` invertible).

Empirically the second case always holds: no leaking quotient in the
evidence base is irreducible (280 of 280).

## Canonical implications

- The foundation audit closes: only the two named proofs were
  unsound, and their conclusions are refuted or open, exactly as
  recorded.
- Theorem 2.2 is the corrected entry point for `(NS)`: the open
  problem is to refute the all-arms-factoring configuration, whose
  pushout data is now stated soundly.
