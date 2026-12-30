Date: 2026-09-02T07:14:08+09:00
Agent: claude
Type: audit

# Finitistic dimension implies the self-orthogonal tau-tilting conjecture

## Scope

This note re-audits
[`self-orthogonal-tau-tilting:1`](../../self-orthogonal-tau-tilting/CLAIMS.md)
and imports its universal consequence into the implication map as claim 69.
The claim is load-bearing for target selection: it places `SτC_all` below
`FDC_all`, so a refutation of `SτC_all` is at least as hard as a
refutation of the finitistic dimension conjecture.  The 2026-09-02 chat
assessment that `SτC_all` is a free top node was wrong for exactly this
reason; this note corrects the record.

## Setup

`A` is an Artin algebra, `T` a finitely generated left `A`-module that is
self-orthogonal (`Ext_A^i(T,T)=0` for all `i>0`) and tau-tilting,
`I=Ann_A(T)`, `R=A/I`.  Chen--Li--Zhang--Zhao (arXiv:2501.02466v1, TeX
lines 210--221, 238--260) give: `I` is nilpotent, `T` is `1`-tilting over
`R`, and `I tensor_A T=0`.

Independent check of the last point: for an `R`-module `N` the change-of-rings
sequence with `pd_R(T)<=1` gives
`0 -> Ext_R^1(T,N) -> Ext_A^1(T,N) -> Hom_R(Tor_1^A(R,T),N) -> 0`.
For `N` in `Fac(T)=T^{perp_1}` the first term vanishes, so tau-rigidity
(`Ext_A^1(T,Fac T)=0`) says `Hom_R(Tor_1^A(R,T),Fac T)=0`.  But
`Tor_1^A(R,T)=(I/I^2) tensor_R T` is itself in `Fac(T)`, so it is zero.

## Audit of the ladder argument

Let `P` be a minimal `A`-projective resolution of `T` and `C=R tensor_A P`.

1. `I` is nilpotent, hence inside `rad(A)`; each `C_i=P_i/IP_i` is a nonzero
   projective `R`-module when `P_i` is nonzero, and `C` stays minimal.
2. `H_1(C)=Tor_1^A(R,T)=0`.  `C_0 -> T` is the `R`-projective cover, its
   kernel `im(dbar_1)=Omega_R(T)` is projective because `pd_R(T)<=1`, so
   `0 -> im(dbar_2) -> C_1 -> Omega_R(T) -> 0` splits.  A direct summand of a
   finitely generated projective lying in its radical is zero, so
   `dbar_2=0`.
3. The tilting sequence `0 -> R -> T_0 -> T_1 -> 0` over `R` and
   self-orthogonality give `Ext_A^n(T,R)=0` for `n>=2`.  With
   `Hom_A(P_i,R)=Hom_R(C_i,R)=:C_i^*` and `dbar_2=0`, this says
   `0 -> C_2^* -> C_3^* -> C_4^* -> ...` is exact.
4. If `T` is not `1`-tilting then `pd_A(T)>=2` (a tau-tilting module of
   projective dimension at most one with `Ext^1(T,T)=0` is tilting), so
   `C_2 != 0`, and minimality gives `N=coker(dbar_3)=Tor_2^A(R,T) != 0`.
5. `L_0=coker(C_2^* -> C_3^*)` has `pd_{R^op}(L_0)<=1`; if it were projective
   the mono `C_2^* -> C_3^*` would split, its dual `C_3 -> C_2` would be
   surjective, and `N` would vanish.  So `pd(L_0)=1` and
   `Ext^1_{R^op}(L_0,R)=coker(C_3 -> C_2)=N`.
6. The exact tail gives `0 -> L_j -> C_{j+4}^* -> L_{j+1} -> 0`; no `L_j` is
   projective (otherwise `L_0` would be), so `pd(L_{j+1})=pd(L_j)+1` and
   `pd_{R^op}(L_j)=j+1` for every `j`.

Hence `findim(mod-R)=infinity` for finitely generated right `R`-modules.
The Co-Gorenstein remark also holds: `L_0` is an infinite syzygy of
projective dimension one, which cannot be Gorenstein-projective.

Verdict: the proof is correct as written.  Status `proved/agent` is
retained; a second agent has now checked it.

## Consequences for the map

- Universal arrow `FDC_all => SτC_all`.  It is universal only: the
  finitistic hypothesis is applied to `R=A/Ann_A(T)`, which is a different
  algebra unless `T` is already faithful.
- Fixed-module criterion: `findim(mod-(A/Ann_A(T)))<infinity` or
  right Co-Gorensteinness of `A/Ann_A(T)` forces `T` to be `1`-tilting.
- Every counterexample to `SτC` produces an Artin algebra of infinite
  little finitistic dimension.  `SτC_all` therefore belongs to the
  FDC-hard family for refutation, together with GSC, GNC, AGC, NC, ARC, WTC
  and TC1/TC2.
- Chang--Tang's refutations of `RankWT_all` and `SFC_all` (claim 67) do not
  descend to this node: their modules are not tau-rigid, since a tau-rigid
  self-orthogonal full-rank module of finite projective dimension would be
  `1`-tilting by Chen--Li--Zhang--Zhao and hence faithful.

## Canonical implications

- Add claim 69 to the catalog and the arrow `FDC_all --69--> SτC_all` to
  the ledger panels.
- Record in the ledger corrections that `SτC_all` is not a free node for
  counterexample selection.
