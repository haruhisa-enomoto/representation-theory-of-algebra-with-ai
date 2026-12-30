# Zaks audit, the same-side findim inequality, and the AR 6.10 side correction

Date: 2026-07-23T11:53:49+09:00
Agent: claude

## 1. Zaks's equality theorem (primary audit)

Source: A. Zaks, *Injective dimension of semi-primary rings*, Journal of
Algebra 13 (1969), 73--86. Benson artifact prepared to
`references/derived/text/zaks-injective-dimension-semiprimary.txt`.

Lemma A (derivative lines 1404--1414, appendix, attributed by Zaks to a
suggestion of Auslander): let `R` be a Noetherian ring or a semi-primary
ring. If `l.inj.dim R = s < infinity` and `r.inj.dim R = t < infinity`, then
`s = t`. Artin algebras are semiprimary, so for a fixed Artin algebra both
self-injective dimensions can only be equal or not both finite. Status:
proved/literature.

The same paper's Theorem 11 (derivative lines 929--933): for a semi-primary
ring with radical square zero, `l.inj.dim R < infinity` iff
`r.inj.dim R < infinity`, and the two are always equal. So the Gorenstein
symmetry conjecture holds for every Artin algebra with `J^2 = 0`. Status:
proved/literature. This upgrades the thread's Loewy-length exclusion at
`J^2 = 0` from a search guide to certified literature.

## 2. The same-side finitistic inequality (agent proof)

Claim: for every Artin algebra `A`,

```text
findim_L(A) <= id(_A A),
```

where `findim_L` is the little (finitely generated) left finitistic
dimension. Symmetrically `findim_R(A) <= id(A_A)`.

Proof. Let `B` be finitely generated left with `pd B = k < infinity` and let
`0 -> P_k -d-> P_(k-1) -> ... -> P_0 -> B -> 0` be a minimal projective
resolution. Then `d(P_k) <= J P_(k-1)`, so for any `f` in `Hom(P_(k-1), A)`
the composite `f d` lands in `J`; under the standard isomorphism
`Hom(Ae_i, A) = e_i A` this says the image of the dual differential lies in
`rad Hom(P_k, A)`. Since `P_(k+1) = 0`, the top cohomology is
`Ext^k(B, A) = Hom(P_k, A) / im(d^*)`, and `im(d^*)` is contained in the
radical of a nonzero module, so `Ext^k(B, _A A) != 0` by Nakayama. Hence
`k <= id(_A A)`. QED.

This is the same mechanism as Zaks's appendix inequality chain (derivative
lines 1526--1543); the display above is the exact finitely generated form
this thread uses. Status: proved/agent.

## 3. Auslander--Reiten Proposition 6.10: exact sides

Source: Auslander--Reiten, *Applications of contravariantly finite
subcategories* (1991), derivative
`references/derived/text/auslander-reiten-applications-contravariantly-finite-1991.txt`,
lines 4026--4041:

> PROPOSITION 6.10. If `id A_Lambda < infinity`, then `id_Lambda A <
> infinity` if and only if the finitistic dimension of `A` is finite.

Proof mechanism (lines 4033--4040): assume `id(A_A) = n < infinity` and take
the minimal injective coresolution `0 -> A -> I^0 -> I^1 -> ...` of the
regular module on the other side, with cosyzygy images `Im f_i`. Every
injective on that side is a summand of copies of `D` of a projective, so its
projective dimension is at most `pd D(A) = id(A_A) = n`; inductively every
`Im f_i` has finite projective dimension. Minimality gives
`Ext^i(Im f_i, A) != 0` whenever `Im f_i != 0` (the coresolution-side dual
of the argument in section 2). If the relevant finitistic dimension is
`d < infinity`, then `i > d` forces `Im f_i = 0`, so the coresolution stops
by step `d`. The converse direction is section 2's inequality.

Consequently the hypothesis-side and the finitistic-dimension side are
opposite:

```text
under id(A_A) < infinity:   id(_A A) < infinity  <=>  findim_L(A) < infinity,
under id(_A A) < infinity:  id(A_A) < infinity  <=>  findim_R(A) < infinity.
```

## 4. Correction to homological-implications claim 50

Claim 50 currently records, citing AR 6.10 through a side normalization
audit, that under `id(_A A) < infinity` finite `findim_L(A)` is equivalent
to `id(A_A) < infinity`, and concludes the fixed-algebra implication
`FDC_L(A) => GSC(A)`.

That normalization is refutable from within the census: combined with
section 2's unconditional inequality `findim_L(A) <= id(_A A)`, it would
prove `GSC(A)` for every Artin algebra outright, contradicting the census's
own record of GSC as open. The exact source statement in section 3 has the
hypothesis side opposite to the finitistic side, which resolves the
contradiction.

The corrected fixed-algebra content is:

- `FDC_L(A)` gives only the orientation `id(A_A) < infinity => id(_A A) <
  infinity` (this also follows through `WTC_L(A)` by claims 2 and 3; both
  routes give the same orientation, not opposite ones);
- `(FDC_L(A) and FDC_R(A)) => GSC(A)`;
- universal `FDC_all => GSC_all` is unaffected (apply the two-sided form to
  each algebra).

Tang--Huang's diagram (arXiv:1912.10409v1, TeX lines 963--982) displays
`FDC => GSC` at conjecture level with a citation of AR 6.10; read as a
universal implication it is correct, and it is not evidence for the
one-sided fixed-algebra arrow.

## 5. Counterexample profile for this thread

With Zaks's equality and the corrected AR equivalence, for a fixed Artin
algebra `A`:

```text
GSC(A) fails
  <=>  (up to swapping A and A^op)
       id(_A A) < infinity  and  findim_R(A) = infinity.
```

In particular any counterexample to Gorenstein symmetry contains an
explicit refutation of the little finitistic dimension conjecture on its
infinite side, while its finite side has `findim_L(A) <= id(_A A)`. No
algebra with infinite little finitistic dimension is currently known; the
hunt is at least as hard as producing one.

## Canonical implications

- `homological-implications` claim 50 and the ledger arrow `FDC_L --50-->
  GSC` are corrected as in section 4.
- This thread's ledger records the corrected constraint profile, the Zaks
  upgrade to proved/literature, and the certified `J^2 = 0` exclusion.
