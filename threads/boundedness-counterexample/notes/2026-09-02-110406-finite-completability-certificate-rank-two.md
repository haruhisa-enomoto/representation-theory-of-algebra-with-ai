Date: 2026-09-02T11:04:06+09:00
Agent: claude
Type: proof

# A finite completability certificate for three-term presilting objects in rank two

## Scope

`A` is a finite-dimensional algebra over a field with two simple modules;
`T=K^b(proj-A)`; notation of claim 53: for a presilting `X` with
`A>=X>=A[2]`, `N=H^0(X)` and `S(X)={U in 2-silt A : N in T_U}`, where
`T_U=Fac H^0(U)`.  By claim 53, `X` is partial silting whenever `S(X)` has
a minimal element.  This note gives a finite procedure that finds such a
minimal element, or certifies that none can be found to a given depth.

Two facts about mutation are used.  Every basic support `tau`-tilting pair
has exactly `n(A)=2` mutations, and mutation is the cover relation of the
poset (Demonet--Iyama--Jasso, arXiv:1503.00285v6, Proposition
`arrows-mutations`, content.tex lines 393--399, quoting
Adachi--Iyama--Reiten; the two-term silting order is inclusion of torsion
classes by Corollary B of claim 53).  And for a support `tau`-tilting
module `M` and a torsion class `T` with `Fac M` strictly containing `T`,
some mutation `N'` of `M` satisfies `Fac M` strictly containing
`Fac N'`, which contains `T` (Demonet--Iyama--Jasso, Theorem
`main-torsion-classes`(a), content.tex lines 506--520; arbitrary field).

## Result

**Lemma 1 (unique lower mutation).**  Let `V` be a two-term silting object
with `V!=A` and `V!=A[1]`.  Then exactly one of the two mutations of `V`
lies below `V`; call it `V'`.  Every two-term silting object strictly
below `V` lies below `V'`.

**Theorem 2 (certificate).**  Let `X` be presilting with `A>=X>=A[2]` and
`N=H^0(X)` nonzero, and suppose `Hom(N,S_j)=0` for exactly one `j` (if
for none, or if `N=0`, then `X` is partial silting).  Let
`A=U_0>U_1>U_2>...` be the descending chain with `U_1` the left mutation
of `A` at `P_j` and `U_{i+1}` the lower mutation of `U_i`.

- (a) If `N` is not in `T_{U_i}` for some `i>=1`, then `U_{i-1}` is
  minimal in `S(X)` and `X` is partial silting.
- (b) If `N` lies in `T_V` for a two-term silting object `V` different
  from `A` and `A[1]` whose lower mutation `V'` has `N` not in `T_{V'}`,
  then `V` is minimal in `S(X)` and `X` is partial silting.  In
  particular this holds when all composition factors of `N` are isomorphic
  to one simple `S_a`: then `N` lies in the torsion class `Filt S_a` of
  the mutation of `A[1]` at `P_{1-a}`, whose lower mutation is `A[1]`.
- (c) Consequently, if `X` is non-completable, then the chain is infinite,
  `N` lies in `T_{U_i}` for every `i`, and `N` lies in no `T_V` as in (b).

**Algorithm.**  Compute `U_1,...,U_k`; test `N` in `T_{U_i}` for
`i=1..k`; the first failure certifies that `X` is partial silting (with
the explicit silting object `U_{i-1} direct-sum X`-completion given by
claim 53); if none fails, `X` is a depth-`k` survivor.  The chain is
computed in the tensor model by iterated left mutation: the new summand of
the mutation at `X_i` with partner `W_i` is, by Proposition 2 of claim 51,
the summand of the universal extension of `X_i` by `W_i[-1]` that is
neither a copy of `W_i[-1]` nor a contractible disk, shifted by one; the
torsion class of `U_{i+1}` is `Fac H^0(U_{i+1})`, and membership is the
trace test.  A consistency check: by Adachi--Iyama--Reiten's two-complements
theorem (arXiv:1210.1036v3, TeX lines 1013--1017) the lower completion of
the remaining summand has torsion class `Fac` of that summand's `H^0`.

## Evidence

### Proof of Lemma 1

`V` has exactly two mutations, each comparable with `V` (a cover).  If
both were above `V`, take any two-term silting `W<V` (for instance
`A[1]`); the cover theorem gives a mutation of `V` with torsion class
strictly smaller than `T_V` and containing `T_W`, a contradiction.  If
both were below, take `W>V` (for instance `A`) and apply the dual
statement (Theorem `main-torsion-classes`(b)).  So exactly one mutation
`V'` is below.  For `W<V` the cover theorem produces a mutation below `V`
whose torsion class contains `T_W`; that mutation is `V'`, so `W<=V'`.

### Proof of Theorem 2

If `N` has both simples in its top, `S(X)={A}` (any `U<A` lies below a
co-atom `{}^{perp}S_j`, which would put `N` in `{}^{perp}S_j`), so `A` is
minimal and claim 53 applies; if `N=0`, `X[-1]` is two-term and
Adachi--Iyama--Reiten's Proposition `silt2.28`(a) applies.  Otherwise let
`j` be as stated; then `U_1`, whose torsion class is `{}^{perp}S_j`, lies in
`S(X)`, and as long as `N` is in `T_{U_i}` the chain continues (each
`U_i!=A[1]`, since `T_{A[1]}=0`, so Lemma 1 provides `U_{i+1}`).

(a) Let `i>=1` be minimal with `N` not in `T_{U_i}`.  Suppose `W` in
`S(X)` with `W<U_{i-1}`.  For `i>=2`, Lemma 1 gives `W<=U_i`, so `N` is in
`T_{U_i}`, a contradiction.  For `i=1`, `W<A` lies below a co-atom
`{}^{perp}S_{j'}`; `N` in `T_W` forces `Hom(N,S_{j'})=0`, so `j'=j` and
`W<=U_1`, again a contradiction.  Hence `U_{i-1}` is minimal in `S(X)`.

(b) If `W` in `S(X)` and `W<V`, Lemma 1 gives `W<=V'` and `N` in
`T_{V'}`, a contradiction; so `V` is minimal.  For the special case, the
mutation of `A[1]=(0,A)` at `P_{1-a}` is the support `tau`-tilting pair
with torsion class `(A/P_{1-a})^{perp}=Filt S_a` (the two completions of
the almost complete pair `(0,P_a)` have torsion classes `0` and
`{}^{perp}(tau 0) intersect P_a^{perp}` by the two-complements theorem),
and its lower mutation is `A[1]`.

(c) is the contrapositive of (a) and (b) together with claim 53.

## Canonical implications

- Partial-siltingness of a three-term presilting object in rank two is
  decidable by a finite chain of two-term mutations whenever the object is
  partial silting; a non-completable object survives every depth.
- The certificate makes every rigid three-term complex found by a search
  either certified completable, hence excluded, or a genuine survivor.
