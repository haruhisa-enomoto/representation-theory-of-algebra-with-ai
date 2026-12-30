Date: 2026-09-02T14:10:35+09:00
Agent: claude
Type: proof

# Self-orthogonal modules of projective dimension two: the syzygy criterion and the torsion interval

## Scope

`A` is a finite-dimensional algebra over a field, of any rank.  Notation
for two-term silting objects follows claim 53: `U` in `2-silt A` corresponds
to the support `tau`-tilting pair `(M_U,Q_U)`, with torsion pair
`(T_U,F_U)=(Fac M_U, M_U^{perp})` in `mod-A`.  For a module `N` write `P(N)`
for its projective cover, `Omega N` for the syzygy, `T(N)` for the smallest
torsion class containing `N`, and `{}^{perp}W={M : Hom(M,W)=0}`.  A module
`N` with `pd N=2` is identified with its minimal projective resolution, a
three-term complex `X` with `H^0(X)=N` and `H^{-1}(X)=H^{-2}(X)=0`; this is
the module-stalk case of claims 53--61, the case in which Liu--Zhou's
rank-three example lives.  The Auslander--Reiten formula used below is
`Ext^1(Y,M)` isomorphic to `D Hom(M,tau Y)` for `pd Y<=1` (Adachi--Iyama--Reiten,
arXiv:1210.1036v3, Proposition `5.8`'s standard input: no map to `tau Y`
factors through an injective when `pd Y<=1`).

## Result

**Theorem U (syzygy criterion).**  Let `N` be a module with `pd N=2` and
`Ext^1_A(N,N)=0=Ext^2_A(N,N)`.  For `U` in `2-silt A`:

```text
U >= N        if and only if  N in T_U,
N >= U[1]     if and only if  tau(Omega N) in F_U.
```

Consequently `N` is partial silting whenever some functorially finite
torsion class `T` satisfies `N in T` and `T` contained in
`{}^{perp}tau(Omega N)`.  This holds in particular when `Omega N` is
`tau`-rigid, which for `pd(Omega N)<=1` is equivalent to
`Ext^2_A(N,P(N))=0`.

**Corollary V (torsion interval).**  With `N` as in Theorem U, the interval
`[T(N), {}^{perp}tau(Omega N)]` of the lattice of torsion classes is
nonempty, and `N` lies in `U * U[1]` for some `U` in `2-silt A` if and only
if this interval contains a functorially finite torsion class.  A
self-orthogonal module of projective dimension two that is not partial
silting therefore has both `T(N)` and `{}^{perp}tau(Omega N)` non-functorially
finite with no functorially finite torsion class between them, and has
`Ext^2_A(N,P(N)) != 0`.

**Proposition W (the class of a three-term complex).**  Let
`X=(P^{-2}->P^{-1}->P^0)` be a three-term complex of projectives with
`H^{-2}(X)=0`, `N=H^0(X)`, `L=H^{-1}(X)`.  Then `X` is the cocone of a class
`theta` in `Ext^2_A(N,L)`, and for every module `M` and every `j` there is an
exact sequence

```text
Ext^{j-2}(L,M) --theta--> Ext^j(N,M) --> Hom(X,M[j]) --> Ext^{j-1}(L,M) --theta--> Ext^{j+1}(N,M),
```

the marked maps being Yoneda products with `theta`.  For `U` in `2-silt A`,
`Hom(X,U[2])` is isomorphic to `Hom(X,M_U[2])`, so `X>=U[1]` if and only if
`theta: Hom(L,M_U)->Ext^2(N,M_U)` is surjective and
`theta: Ext^1(L,M_U)->Ext^3(N,M_U)` is injective.  `X` is rigid if and only
if the maps `Hom(X,N[j]) -> Hom(X,L[j+2])`, composition with `theta[j]`,
are surjective for `j=0`, bijective for `j=1`, and injective for `j=2`.

## Evidence

### Proof of Theorem U

The first equivalence is Lemma A of claim 53.  For the second,
`N>=U[1]` means `Hom(N,U[1+i])=0` for all `i>0`; for `i>=2` this is
automatic, because `N` is quasi-isomorphic to a complex of projectives in
degrees `-2..0` and `U[1+i]` lives in degrees `-2-i..-1-i`, so only
`Hom(N,U[2])` matters.  The truncation triangle
`H^{-1}(U)[1] -> U -> M_U -> H^{-1}(U)[2]` gives an exact sequence
`Hom(N,H^{-1}(U)[3]) -> Hom(N,U[2]) -> Hom(N,M_U[2]) -> Hom(N,H^{-1}(U)[4])`,
whose outer terms are `Ext^3` and `Ext^4` of `N`, zero since `pd N=2`.  So
`Hom(N,U[2])` is `Ext^2_A(N,M_U)=Ext^1_A(Omega N,M_U)`, which by the
Auslander--Reiten formula (valid since `pd(Omega N)<=1`) is dual to
`Hom(M_U,tau(Omega N))`.  This vanishes exactly when `tau(Omega N)` lies in
`M_U^{perp}=F_U`.

If `T` is functorially finite with `N in T` contained in
`{}^{perp}tau(Omega N)`, then `T=T_U` for some `U` in `2-silt A`
(Adachi--Iyama--Reiten, Theorem `sptsil4` and the bijection with
functorially finite torsion classes), `U>=N` by the first equivalence, and
`Hom(M_U,tau(Omega N))=0` gives `tau(Omega N) in F_U`, so `N>=U[1]`.
Aihara--Mizuno's Proposition `2.16` (arXiv:1509.07387v3, TeX lines 601--605)
then makes `N` partial silting.

If `Omega N` is `tau`-rigid, `{}^{perp}tau(Omega N)` is the torsion class of
its Bongartz completion (Adachi--Iyama--Reiten, Theorem `2.10`), hence
functorially finite, and it contains `N` because
`Hom(N,tau(Omega N))` is dual to `Ext^1(Omega N,N)=Ext^2(N,N)=0`.  Since
`pd(Omega N)<=1`, `Omega N` is `tau`-rigid if and only if
`Ext^1(Omega N,Omega N)=0` (Adachi--Iyama--Reiten, Proposition `5.8`), and
`Ext^1(Omega N,Omega N)=Ext^2(N,Omega N)`.  Applying `Hom(N,-)` to
`0->Omega N->P(N)->N->0` gives the exact sequence
`Ext^1(N,N)->Ext^2(N,Omega N)->Ext^2(N,P(N))->Ext^2(N,N)`, whose outer terms
vanish, so `Ext^2(N,Omega N)` is isomorphic to `Ext^2(N,P(N))`.

### Proof of Corollary V

`T(N)` lies in `{}^{perp}tau(Omega N)` because `Hom(N,tau(Omega N))=0` as
above and `{}^{perp}W` is a torsion class.  A functorially finite torsion
class `T` in the interval has `N in T` and `T` contained in
`{}^{perp}tau(Omega N)`, and conversely such a `T` lies in the interval; the
rest is Theorem U.  The last sentence is the contrapositive of the
`tau`-rigid case.

### Proof of Proposition W

With `H^{-2}(X)=0` the truncation `tau^{<=-1}X` has only the cohomology
`L` in degree `-1`, so it is `L[1]`, and the truncation triangle reads
`L[1] -> X -> N -> L[2]`; the last map is a class `theta` in
`Hom(N,L[2])=Ext^2_A(N,L)`, and `X` is its cocone.  Applying `Hom(-,M[j])`
to the triangle gives the exact sequence, with the connecting maps
`Hom(L[2],M[j])=Ext^{j-2}(L,M) -> Hom(N,M[j])` and
`Hom(L[1],M[j]) -> Hom(N[-1],M[j])` equal to composition with `theta`, that
is Yoneda product.  The isomorphism `Hom(X,U[2])=Hom(X,M_U[2])` comes from
the truncation triangle of `U` as in the proof of Theorem U, using that
`Hom(X,M[3])=0=Hom(X,M[4])` for every module `M` because `X` is a complex
of projectives in degrees `-2..0`.  Taking `j=2` gives the criterion for
`X>=U[1]`.  For rigidity, apply `Hom(X,-)` to the triangle:

```text
Hom(X,N[k-1]) -> Hom(X,L[k+1]) -> Hom(X,X[k]) -> Hom(X,N[k]) -> Hom(X,L[k+2]),
```

so `Hom(X,X[k])=0` if and only if the first map is surjective and the last
injective; `k=1,2` give the stated conditions.

### Where this leaves the rank-two problem

- In the module-stalk case the whole two-term completion question is a
  statement about the torsion lattice: a self-orthogonal `N` of projective
  dimension two is two-term with respect to some silting object exactly when
  a functorially finite torsion class sits between `T(N)` and
  `{}^{perp}tau(Omega N)`.  Non-completable modules must sit in a gap of the
  functorially finite part of `tors A`, with `tau(Omega N)` on the far side.
- Claim 59 says `tau`-rigid `N` completes; Theorem U says `tau`-rigid
  `Omega N` completes.  A non-completable self-orthogonal module of
  projective dimension two has neither `N` nor `Omega N` `tau`-rigid, that
  is `Hom(N,tau N) != 0` and `Ext^2(N,P(N)) != 0`.
- For general three-term `X` with `H^{-2}(X)=0`, Proposition W turns every
  condition into Yoneda products with one class `theta` in `Ext^2(N,L)`;
  the down-set `Down(X)` of claim 61 is the set of `U` for which the
  `theta`-maps into `Ext^2(N,M_U)` and `Ext^3(N,M_U)` are surjective,
  respectively injective.

## Canonical implications

- A self-orthogonal module of projective dimension two whose syzygy is
  `tau`-rigid is partial silting, over any finite-dimensional algebra.
- Non-completable module stalks need `Ext^2(N,P(N)) != 0` and a gap in the
  functorially finite torsion classes between `T(N)` and
  `{}^{perp}tau(Omega N)`; this is a checkable criterion for candidates.
