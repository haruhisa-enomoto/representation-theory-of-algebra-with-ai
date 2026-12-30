# Q3: localization and faithful normal-form audit

Date: 2026-07-11 14:08 JST
Agent: codex
Type: proof

## Verdict

**Pass.** The following claims independently reconstruct over an arbitrary field for finite-dimensional representation-finite algebras:

1. `cl_S cl_Q(C)=cl_Q cl_S(C)=ind mod(A/ann C)`;
2. annihilator cells are exactly faithful strata of the quotients `A/I`;
3. OP for all quotients of `A` is equivalent to the faithful identity for all quotients;
4. globally, OP for all representation-finite algebras is equivalent to the full faithful identity for all such algebras;
5. faithful quotient-closed classes are exactly those containing all injectives, and faithfully submodule-closed classes are exactly those containing all projectives;
6. the faithful strata are principal filters;
7. for self-injective `A`, the faithful cell is the single full-module-category point, so OP for `A` follows from OP for its proper quotients.

No literature input beyond the owner-checked closure foundations OC-01 is needed. The localization is an equivalent-strength normal form for the global conjecture, not an independent proof of OP.

## Independent reconstruction

### 1. The two closures commute in one round

Let `F=cl_Q` and `S=cl_S`. A submodule of a quotient `W/V` is `U/V` for `V subset U subset W`, hence is also a quotient of a submodule of `W`. Conversely every quotient `U/V` of a submodule `U subset W` embeds into `W/V`. Applying this to finite direct sums shows that both `F(S(C))` and `S(F(C))` are precisely the indecomposable subquotients of finite sums of members of `C`.

That class is closed under both submodules and quotients, so

`F S(C)=S F(C)=cl_bi(C)`.  (1)

This verifies the one-round commutation clause recorded in `op-invariance` row 11, which is stronger than what is explicitly stated in `op_theorem.tex`.

### 2. Bi-closed classes are ideal quotients

Every `ind mod(A/I)` is bi-closed. Conversely let `W` be bi-closed and put `I=ann W`. Choose bases of representatives of the finitely many modules in `W`. The diagonal evaluation map

`A/I -> direct sum of finite copies of members of W`

is injective: its kernel is exactly the common annihilator `I`. Submodule closure puts every indecomposable summand of `A/I` in `W`; quotient closure then puts every `A/I`-module in `W`, since it is a quotient of a finite free `A/I`-module. Thus

`W=ind mod(A/I)`.

The least such class containing `C` is obtained with `I=ann C`, so by (1)

`cl_bi(C)=ind mod(A/ann C)`.  (2)

### 3. Annihilator cells and localization

A quotient-closed `A`-class with annihilator exactly `I` is the same thing as a faithful quotient-closed class of `A/I`; likewise on the submodule side. Therefore

`R_Q(A;q)=sum_I F_Q(A/I;q)`, and `R_S(A;q)=sum_I F_S(A/I;q)`.  (3)

For a fixed `I`, apply (3) to `A/I`. If faithful profiles agree for every quotient, summing gives the ordinary profiles. Conversely, assuming ordinary profiles agree for every quotient, subtract the already-matched cells of the proper quotients (induction on `dim A/I`) to obtain equality of the faithful cell of `A/I`.

Hence, for a fixed `A`:

`OP for every A/I <=> faithful identity for every A/I`.  (4)

Applying (4) to every representation-finite algebra gives the advertised global equivalence. Every quotient of a representation-finite algebra is again representation-finite.

This does **not** say that OP for `A` alone is equivalent to the faithful identity for `A` alone. The quantification over all quotients is essential.

### 4. Faithful normal form

Let `C` be quotient-closed. If it contains all injectives, it contains an injective cogenerator `DA`, whose annihilator is zero, so `C` is faithful.

Conversely suppose `C` is faithful and let `X` be the direct sum of its indecomposable members. The diagonal action embeds the regular module `A` in a finite power `X^r`, because `ann X=0`. For every injective `I` and `y in I`, the homomorphism `A->I`, `a |-> ya`, extends across `A->X^r`. Thus the trace of `X` in `I` is all of `I`, so `I in Fac(add C)=add C`.

Therefore

`C faithful <=> C contains every indecomposable injective`.  (5)

Dually, a submodule-closed class is faithful iff it contains every indecomposable projective: if faithful, `A->X^r` embeds every projective summand of `A`; conversely the regular module is faithful.

It follows immediately that the faithful quotient stratum is the principal filter above `K_Q=ind Fac(injectives)`, and the faithful submodule stratum is the principal filter above `K_S=ind Sub(projectives)`.

### 5. Self-injective reduction

If `A` is self-injective, its projectives and injectives coincide. A faithful quotient-closed class contains the projective generator `A`, hence equals `ind A`; a faithful submodule-closed class contains the injective cogenerator `DA`, hence also equals `ind A`. Thus both faithful profiles equal `q^n`.

By (4), if OP holds for every proper quotient of `A`, the only remaining cell is this already-matched faithful cell, so OP holds for `A`.

This is a conditional reduction, not an unconditional class theorem for self-injective algebras.

## Reconciliation and scope

The reconstruction confirms `2026-07-03-2200-interaction-theory.md`, `2026-07-10-0700-localization-theorem.md`, `2026-07-10-0800-faithful-normal-form.md`, and Section `sec:localization` of `op_theorem.tex`.

The paper proves the ideal-quotient characterization and localization cleanly. For complete alignment with the ledger, it could later add the one-paragraph proof that `cl_S cl_Q=cl_Q cl_S` in one round, but this is not a correctness gap.

All statements here are field-independent. Representation-finiteness is used to keep profiles and the chosen sum of indecomposables finite; the module arguments themselves are more general.

## Proposed ledger changes

- Add `independently verified: codex 2026-07-11` to `op-invariance` rows 11--12 and `faithful-coefficient` rows 1--2 and 23.
- Record Q3 as `pass`; activate Q4.
- Preserve the explicit warning that localization is an equivalent-strength reduction and self-injective reduction is conditional on proper quotients.
