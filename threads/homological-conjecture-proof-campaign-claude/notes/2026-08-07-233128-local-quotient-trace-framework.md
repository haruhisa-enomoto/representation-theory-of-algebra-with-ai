# The local-quotient trace framework for EC; θ descends for loops; the one missing lemma

Date: 2026-08-07T23:31:28+09:00
Agent: claude

`Λ = kQ/I` elementary, `x` a loop at `v` with `Ext¹(S,S) ≠ 0`,
`e = e_v`, `L := Λ_e = Λ/Λ(1-e)Λ ≅ eΛe/eΛ(1-e)Λe` — a LOCAL
finite-dimensional algebra carrying the loop class `x̄ ∈ rad L`.

## Construction (proved/agent): the perfect complex and its x-action

For any module `M` whose minimal resolution is `e`-bounded (for
`M = S`: eventual rigidity; for `M = Ω^jS`: the same), the complex

```text
C_M := P_•(M) ⊗_Λ L
```

is a BOUNDED complex of free `L`-modules — `P_w ⊗ L = 0` for `w ≠ v`
and `P_v ⊗ L = L` — with `rank C_i = m_i(M) = dim Ext^i(M, S)`, and
`H_•(C_M) = Tor_•^Λ(M, L)`.  Left multiplication by `x` on the
bimodule `L` induces a CHAIN endomorphism `φ_x = 1 ⊗ (x·-)` (no
homotopy needed), and its Hattori--Stallings--Lefschetz trace is

```text
Λ_HS(φ_x) = (Σ_i (-1)^i m_i(M))·x̄  ∈  HH₀(L).
```

Immediate by-product (new necessary condition, computable): if `S` is
eventually rigid then `S ⊗^L_Λ L` is PERFECT over `L`, i.e.
`Tor_i^Λ(S, Λ_e) = 0` for `i >> 0`.  Contrapositive (Tor-persistence
criterion): if `Tor_i^Λ(S_v, Λ_{e_v}) ≠ 0` for infinitely many `i`,
then EC holds at `v`.  This is a per-algebra checkable sufficient
condition for EC.

## Lemma (proved/agent): ILP's functional descends to HH₀ for loops

In ILP's cyclically-free analysis the commutator space satisfies
`[L, L] ⊆ span{σ̄_i − σ̄_j} + W`.  For a LOOP the cycle has a single
cyclic permutation (`r = 1`), so `σ̄_i − σ̄_j = 0` and `[L, L] ⊆ W`.
Hence the linear form `θ` (value 1 on `x̄`, zero on classes of all
other paths) is a WELL-DEFINED functional on `HH₀(L)` whenever the
loop is cyclically free; `θ(x̄) = 1`, `θ(x̄^j) = 0` for `j ≥ 2`,
`θ(ē) = 0`.  This sharpens ILP's contradiction argument into an
explicit trace form on the loop's Hochschild class.

## The missing lemma, stated exactly

`θ(Λ_HS(φ_x on C_{Ω^jS})) = χ_j` where `χ_j` is the `j`-th alternating
tail of the window `(w_i) = (dim Ext^i(S,S))`.  Since
`P_•(Ω^jS) = σ_{≥j}P_•(S)[-j]`, vanishing of ALL tail traces is
equivalent to `w_i·θ(x̄) = 0` for every `i` — at `i = 0` this reads
`1 = 0` against a cyclically-free loop.  Therefore:

```text
IF an independent (second) evaluation forces
   θ(Λ_HS(φ_x on C_{Ω^jS})) = 0 for all j >= 0,
THEN no eventually-rigid simple with a cyclically-free loop exists:
   EC holds for cyclically-free loops.
```

The second evaluation cannot be formal (parity, nilpotency of `φ_x`,
and triangle-additivity all close consistently — checked against the
`k[x]/x²` toy model, where the framework is consistent and correctly
silent).  Candidate sources for it: the symmetric-algebra duality
exchanging the projective and injective half-resolutions (the
half-vs-half comparison), or an `L`-level filtration argument on
`C_S` using that `φ_x` is chain-level nilpotent (`φ_x^t = φ_{x^t} = 0`)
with all homology `x̄`-annihilated in low degrees.  The obstruction to
naive filtration is that chain-level images of `φ_x` need not be
perfect subcomplexes — the exact analogue of the round-33 gap, now
placed inside the finite-dimensional local algebra `L`, where the
campaign's local-algebra machinery (rounds 16–28) operates natively.

## Canonical implications

- Ledger: round 34; EC for cyclically-free loops over symmetric
  algebras is reduced to ONE trace-evaluation lemma inside a local
  finite-dimensional algebra; the Tor-persistence criterion recorded
  as a new computable sufficient condition for EC.
