# The REG statement: commutative case closed, noncommutative case named

Date: 2026-08-07T23:41:56+09:00
Agent: claude

Round 36 reduced EC (elementary case, modulo the Verdier comparison
lemma) to the nonexistence statement now named:

```text
(REG): there is no connective dg algebra with bounded homology,
       local artinian H_0 ≠ k, over which the simple module is
       perfect.
```

## Commutative case of REG: closed by classical theory

For graded-commutative connective REL this is the
Avramov--Gulliksen circle (flag: exact locators to fetch —
Gulliksen's theorem on adjoined variables; Avramov, "Infinite free
resolutions").  Mechanism: a connective commutative dg algebra with
`H_0 = L` artinian is built from `L` by adjoining cells in degrees
`>= 1`; adjoining a cell attached in the square of the maximal ideal
never shrinks `Ext(k,k)` to finite dimension (the dual variable is
polynomial of degree 2), and cells attached to regular-sequence-like
elements only trade depth — with `H_0` artinian `≠ k` there is no
regular direction left, so `Ext_{REL}(k,k)` is infinite and `k` is
never perfect.  Verified on the model `Kos(x²; k[x]/x⁴)` (`H_0 =
k[x]/x²`, `H_1 ≠ 0`, bounded): the adjoined `θ` (degree 2, dual to
`ρ`) is polynomial, `Ext` infinite — `k` not perfect, REG holds
there.  Consequence: the pincer gap is EMPTY whenever the derived
vertex-quotient carries a (quasi-iso) graded-commutative structure —
e.g. loops whose corner data commute through the quotient.

## Noncommutative REG: the campaign's named conjecture

The general noncommutative connective case is, to this campaign's
knowledge, open — it is the precise noncommutative analogue of
Auslander--Buchsbaum--Serre for connective dg algebras, in the
Dwyer--Greenlees--Iyengar style.  Standing implications:

```text
REG + Verdier comparison  =>  EC at every loop vertex of every
                              elementary algebra
                          =>  EC_all over algebraically closed fields.
```

A REFUTATION of REG would, conversely, hand the campaign an explicit
candidate shape for an EC-counterexample — but per the campaign
mandate, counterexample search remains excluded; REG is attacked as a
theorem.

## QPA pincer test (spec recorded for next session)

Algebra: `Q`: loop `x` at `v`, arrows `a: v→w`, `b: w→v`;
`I = (x² − ab, ba, xa, bx)` over GF(2) (and the variant without
`ba`).  Check: (i) dims `Ext^i(S_v, S_v)` and `Ext^i(S_v, S_w)` for
`i <= 12` (window/top data); (ii) stratifying test: `fΛf = e_wΛe_w`
corner and `Tor^{fΛf}(Λf, fΛ)`; (iii) locate the example in the
pincer (stratifying / Tor-persistent / gap).  Pilot first per
COMPUTATIONS.md.

## Canonical implications

- Ledger: round 37; REG named, its commutative case closed
  (literature-backed, locators queued), the conditional chain to full
  EC recorded; QPA test spec fixed.
