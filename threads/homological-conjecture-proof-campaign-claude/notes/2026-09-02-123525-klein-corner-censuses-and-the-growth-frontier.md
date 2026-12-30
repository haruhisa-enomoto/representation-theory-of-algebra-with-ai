# Round 52: the Klein-corner censuses, the local-quotient complex, and the growth frontier

Date: 2026-09-02T12:35:25+09:00
Agent: claude

Conventions as in rounds 49--51.  `Q_• := L ⊗_A P_•(S)` is the complex of
free `L`-modules obtained from the minimal projective resolution of `S` by
killing the idempotent ideal `AfA`; `b_i = dim Ext_A^i(S,S)`,
`t_i = dim Tor_i^A(L,S)`.

## 1. The local-quotient complex (proved)

Lemma 1.  `Q_•` is a minimal complex of free `L`-modules of ranks `b_i`
(its differentials are the `Ae -> Ae` blocks of the differentials of
`P_•(S)`, reduced modulo `UV`, hence lie in `rad(L)`), it computes
`L ⊗^L_A S`, and

```text
t_i = dim H_i(Q_•) = multiplicity of eA in the i-th term of the minimal
      projective resolution of the right A-module L_A = eA/eAfA.
```

Proof.  `L ⊗_A P_i = L^{b_i}` because `L ⊗_A Af = 0`; minimality is
inherited.  The second description is
`Tor_i^A(L_A, S) ≅ D Ext^i_{A^op}(L_A, DS)` with `DS` the simple right
module at `v`.  ∎

Corollary 1.  EC fails at `v` iff `Q_•` is a finite complex.  If it is
finite with last nonzero rank `b_N`, then `t_N >= b_N · dim soc(L_L)`
(the right socle of `L` is killed by every radical differential, so
`soc(L_L)^{b_N} ⊆ H_N(Q)`), and `Σ_i (-1)^i t_i = (Σ_i (-1)^i b_i) · dim L`,
which by `extension-conjecture-proof:71` vanishes in characteristic zero.
The ladder of round 51 at `(p,q)` forces `Q_{>= p} ≅ Q_{>= p+q}[q]` as
complexes, hence `b_{i+q} = b_i` and `t_{i+q} = t_i` for `i >= p`: a ladder
is only possible when the marked Betti numbers are eventually periodic.
In the derived quotient `B` (round 41), `Q_• = L ⊗_B F` for the minimal
semifree resolution `F` of `k`, and a ladder means `F_{>= p+q}[-q] ≅ F_{>= p}`:
the residue `k` is `Ω_B`-periodic from degree `p`.  In the witnesses of
round 51, `Q_•` is a direct sum of shifted perfect pieces
(`H1`: `[L <-x- L <-x- L]` in degrees `4j..4j+2`; `H2`: the same piece in
degrees `0..2` followed by `[L <-x- L]` in degrees `2j+1, 2j+2`), and
`t_i = 1,0,1,0,...` resp. `1,0,1,1,1,...`, all computed in QPA from the
right-module resolution of `L_A`.

## 2. Rank-two Klein-corner census (verified-computationally, closed)

Quiver and base relations as in round 51 (`s^2, t^2, st+ts, as, tb`),
twelve optional relations, all subsets of size `<= 3`, with and without
`ba = 0`; `GF(2)`; syzygies to degree 10.

| cases | finite | infinite | Gröbner timeouts (90 s) |
|---|---|---|---|
| 482 | 132 | 324 | 26 |

Of the 132 finite algebras, 64 have a syzygy return and 44 more are
eventually periodic (108 in all).  The 24 remaining ones are:

- 9 with `x^2 = 0` (`x2`, `x2+atb` with `tb = 0`, or `x2+asb` with
  `as = 0`): the square-zero loop is a minimal relation, so the
  power-relation criterion applies; six of these have exponential marked
  growth `1,1,1,2,3,4,6,9,13,19,28`.
- the `H1` family (`x^2+ab` with `bxa+st`, with or without `atb`): pattern
  `1,1,1,0` repeating, ladder at `(0,4)`, bounded corner Tor.
- the `H2` family (`x^2+ab, xa` with `ba` free, plus `x3`, `xat`, `atb`,
  `bxa`, or with `bx`): marked pattern all ones, `Ext(S_1,S_2)` linear,
  ladder at `(1,2)`.
- `(x^2+ab, x^3, ·)` with `ba` free: the listed cubic `x^3` is a minimal
  relation (the degree-three part of `JI+IJ` is spanned by
  `x^3+xab, x^3+abx, ...`), so the power-relation criterion applies;
  marked pattern `1,1,2,2,3,4,...` or `1,1,2,1,2,1,...`.
- `(x^2+ab, xat, bxa+st)` and `(x^2+ab, sbx, bxa+st)` with `ba = 0`: the
  bridge `U = aΓ ⊕ xaΓ` has the simple summand `xaΓ ≅ k` (since
  `xat = 0 = xas`), so the Tor-test applies; exponential growth.
- `H3 = (x^2+ab, xa, sbx)` with `ba` free (dimension 17) and its mirror
  `(x^2+ab, bx, xat)`: marked pattern `1,1,1,2,3,5,9,16,28,49,86`,
  `Ext(S_1,S_2)` pattern `0,1,2,3,5,9,16,28,49,86,151`, nilpotency index 3
  with `x^3 = (xa)b in IJ`, no return and no syzygy isomorphism through
  degree 10.  Exponential growth rules out a ladder (section 1).  These
  two algebras are the growth frontier: EC holds through degree 10 by no
  mechanism recorded so far.  An `Ω`-graph probe (cycle through a marked
  indecomposable summand) is running.

The timeouts are the cubic-option cases with `bxa+st` or `xat`; they are
reported as incomplete, not as infinite.

## 3. Rank-three corner census (verified-computationally, closed)

Corner `k[s,t,w]/(s^2,t^2,w^2)` with commuting loops, `U ≅ Γ/(s) ≅ V` on
the same plane (so `Tor_i^Γ(U,V)` grows linearly and `U` is Tor-blind),
fourteen optional relations, subsets of size `<= 2`, `GF(2)`, syzygies
to degree 6.

| cases | finite | with return | eventually periodic | neither |
|---|---|---|---|---|
| 200 | 18 | 16 | 0 | 2 |

Both "neither" cases have `x^2 = 0` and exponential growth
(`1,1,1,5,5,5,37` and `1,1,1,4,4,4,22`), hence the power-relation
criterion.  The pilots `(x^2+ab, xa)` and `(x^2+atb, xa, bx)` with
`ba = 0` (dimensions 29 and 22) have marked patterns
`1,1,1,5,10,18,46,99` and `1,1,1,5,13,25,57,141` with `S_1 | Ω^3 S_1`.
Every rank-three case is decided by the power relation or a return at
degree 3.

Data: `results/.../ec-klein-corner-rank2-gf2.jsonl`,
`ec-klein-corner-rank3-gf2.jsonl`; scripts `ec-klein-corner-*`,
`ec-klein3-corner-*` in `experiments/`.

## 4. Assessment and next step

Mechanisms proved this session and their reach:

| mechanism | statement | decides |
|---|---|---|
| power relation (r49) | loop power minimal relation | monomial, square-zero loops, listed cubic powers |
| Tor-test (r50) | `T_Γ(eAf)` has finite pd only | corner of finite gldim, uniserial corner, bridge with simple summand |
| bounded corner Tor (r49, via codex 23) | `Tor^Γ_{>>0}(eAf,fAe) = 0` | `H1` family, Tor-independent bridges |
| ladder (r51) | `0 -> K -> Ω^{p+q}S -> Ω^pS -> 0`, `K in ^⊥S` | periodic, returning, `H1`, `H2` families |

The growth frontier `H3` is decided by none.  Its marked Betti numbers
grow like `φ^i`, so any general argument must produce marked generators
without periodicity.  Round 53 will (i) finish the `Ω`-graph probe on `H3`
(a cycle through a marked summand would extend the ladder theorem to
"return through a marked module"), (ii) compute its corner data
(`Γ`, `U`, `V`, `Tor^Γ(U,V)`), and (iii) if no cycle exists, study the
minimal complex `Q_•` of `H3` over `L = k[x]/(x^2)` directly, where the
question becomes why a minimal free complex with `H_0 = k`, `H_1 = 0`, and
homology `t_i` given by the right-module resolution of `L_A` cannot stop.

## Canonical implications

- Ledger: round 52; local-quotient complex lemma proved (`t_i` as marked
  Betti numbers of `L_A`, socle bound at the last marked degree, ladder
  forces periodic marked Betti numbers); both Klein-corner censuses
  closed; `H3` identified as the growth frontier beyond all recorded
  mechanisms.
