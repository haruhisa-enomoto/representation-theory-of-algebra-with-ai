Date: 2026-09-02T07:06:42+09:00
Agent: claude
Type: proof

# Oversized presilting objects have no silting sub-sum and a non-admissible thick closure

## Scope

Let `A` be a finite-dimensional algebra over a field `k`, let
`T=K^b(proj-A)` with its usual Krull--Schmidt, Hom-finite, idempotent-complete
structure, and let `n=n(A)` be the number of simple `A`-modules.  A basic
presilting object `P in T` with `|P|` pairwise non-isomorphic indecomposable
summands is *oversized* when `|P|>n`.  By
`boundedness-counterexample:41`, an oversized presilting object over an
algebraically closed field is equivalent to a finite-projective-dimension
Boundedness counterexample.  This note records what such an object must look
like.  Everything below is proved from the cited literature statements; no
computation is involved.

Notation: `M^{perp_{>0}} = {X : Hom(M,X[i])=0 for all i>0}` and
`{}^{perp_{>0}}M = {X : Hom(X,M[i])=0 for all i>0}`.

## Result

**Proposition 1 (no silting sub-sum).**  Let `P` be a basic presilting object
of `T` and let `T'` be a direct summand of `P` which is silting in `T`.  Then
`T'=P`.  Consequently, if `|P|>n`, then no direct summand of `P` is silting;
every sub-sum with exactly `n` summands is a non-silting presilting object with
`n` summands.

**Corollary 2 (two-term windows).**  If `|P|>n`, then no `n` of the summands
of `P` are, up to a common shift, two-term complexes.  In particular, for
`n=2` and `P` supported in the window `[0,2]`, at least one indecomposable
summand of `P` has support exactly `[0,2]`, and every two summands form a
non-silting presilting pair.

**Proposition 3 (admissibility gate).**  Let `P` be basic presilting in `T`
and put `U=thick(P)`.

- (a) `K_0(U)` is free of rank `|P|`.
- (b) If `U` is right admissible in `T`, then `|P|<=n`.
- (c) If the dg endomorphism algebra `REnd(P)` is smooth (for example, if
  `U` is regular in the sense of having a strong generator), then `U` is
  admissible in `T` and `|P|<=n`.
- (d) If `Hom_T(P,P[i])=0` for all `i!=0`, then `U` is equivalent to
  `per(Gamma)` for the finite-dimensional algebra `Gamma=End_T(P)`, which has
  `|P|` simple modules; if moreover `k` is perfect and `|P|>n`, then `Gamma`
  has infinite global dimension.

So an oversized presilting object has a non-admissible thick closure, a
non-smooth dg endomorphism algebra, and a Grothendieck-group map
`Z^{|P|}=K_0(U) -> K_0(T)=Z^n` with nonzero kernel.  The phantom route of
`boundedness-counterexample:42` is the special case in which the kernel is
realised by a class-zero summand; the gate applies to every route.

## Evidence

### Proof of Proposition 1

Let `X` be an indecomposable summand of `P` and suppose `X` is not in
`add T'`.  Because `P` is presilting, `Hom(T',X[i])=0=Hom(X,T'[i])` for all
`i>0`.  Aihara--Iyama define, for a silting subcategory `M` of `T`,

```text
T_M^{<=0} = {Y : Hom(M,Y[>0])=0}
```

(arXiv:1009.3370v2, TeX line 472) and prove

```text
T_M^{<=0}  intersect  {}^{perp}(T_M^{<0})  =  M
```

(Proposition `recover`, TeX lines 482--483).  Here `T_M^{<0}=T_M^{<=0}[1]`, and by
their Proposition `generate3`(a) (TeX lines 680--688)
`T_M^{<=0}` is the union over `l>=0` of the extension closures
`M*M[1]*...*M[l]`, so `T_M^{<0}` is the union of `M[1]*...*M[l+1]`.  If
`Hom(Y,M[i])=0` for all `i>=1`, then `Hom(Y,-)` vanishes on every object of
these extension closures, because vanishing on the two outer terms of a
triangle forces vanishing on the middle term.  Hence

```text
{}^{perp_{>0}}M  is contained in  {}^{perp}(T_M^{<0}).
```

Apply this with `M=add T'`.  The object `X` lies in `T_M^{<=0}` and in
`{}^{perp_{>0}}M`, hence in `add T'`, contradicting the choice of `X`.  Thus
every indecomposable summand of `P` lies in `add T'`, and since `P` is basic,
`P=T'`.

For the consequence: a silting object of `T` has exactly `n` indecomposable
summands (Aihara--Iyama, Theorem `grothendieck` and its corollary, TeX lines
803--813, applied to the silting object `A`).  If `|P|>n`, then `P` itself is
not silting, and by the first part no proper summand is silting either.

### Proof of Corollary 2

Suppose `n` summands of `P` are, after a common shift, two-term complexes.
Their sum `T'` is a two-term presilting complex with `|T'|=n`.
Adachi--Iyama--Reiten prove that a two-term presilting complex is a direct
summand of a two-term silting complex and is silting exactly when it has
`n` summands (arXiv:1210.1036v3, Proposition `silt2.28`, TeX lines
1746--1753).  So `T'` is silting, contradicting Proposition 1.

For `n=2` in the window `[0,2]`: if no summand had support `[0,2]`, every
summand would lie in `[0,1]` or in `[1,2]`, and among three summands two
would share one of these two-term windows.  The statement about pairs is the
`n=2` case of Proposition 1.

### Proof of Proposition 3

(a) `U` is a Krull--Schmidt triangulated category in which `add P` is a
silting subcategory, since `P` is presilting and generates `U` by definition.
Aihara--Iyama, Theorem `grothendieck` (TeX lines 803--806): `K_0(U)` is free
with basis the indecomposable summands of `P`.

(b) Let `rho: T -> U` be a right adjoint of the inclusion.  For `X in T` the
counit gives a triangle `rho(X) -> X -> lambda(X) -> rho(X)[1]` with
`lambda(X)` in `U^{perp}`, and `lambda` is a left adjoint of the inclusion of
`U^{perp}`.  Both `rho` and `lambda` are exact, restrict to the identity on
their own subcategory, and vanish on the other.  Hence
`K_0(T) = K_0(U) direct-sum K_0(U^{perp})`, and by (a)

```text
|P| = rank K_0(U) <= rank K_0(T) = n.
```

(c) By Keller's theorem `U` is equivalent to `per(REnd(P))`.  Orlov proves
that a smooth small dg category is regular (arXiv:1402.7364v5, Proposition
`smooth_regular`, TeX lines 1721--1722), and that a full triangulated
subcategory of a proper triangulated category which is regular and idempotent
complete is admissible (Proposition `admissible`, TeX lines 1626--1628; this
combines Bondal--Van den Bergh's representability theorem, quoted at TeX
lines 1614--1619, with Bondal--Kapranov's admissibility of saturated
subcategories, quoted at lines 1621--1622).  The category `T=K^b(proj-A)` is
proper, because `A` is finite-dimensional, and `U` is idempotent complete,
because it is a thick subcategory of a Krull--Schmidt category.  Hence `U` is
admissible, and (b) applies.

(d) If `Hom_T(P,P[i])=0` for `i!=0`, the dg algebra `REnd(P)` has cohomology
concentrated in degree zero and is therefore quasi-isomorphic to
`Gamma=End_T(P)` through its truncations.  So `U` is equivalent to
`per(Gamma)`.  The algebra `Gamma` is finite-dimensional and basic with `|P|`
simple modules, because the summands of `P` are pairwise non-isomorphic with
local endomorphism rings.  Elagin--Lunts--Schnürer record that `per(Gamma)`
is smooth exactly when `Gamma` has finite projective dimension as a bimodule
(arXiv:1810.07626v2, TeX lines 281--285).  Over a perfect field a
finite-dimensional algebra of finite global dimension has this property,
since `Gamma tensor_k Gamma^op` then has finite global dimension.  Thus if
`gldim Gamma<oo`, (c) gives `|P|<=n`; so `|P|>n` forces
`gldim Gamma=oo`.

### Consequences for the finite-pd search

- In rank two, a counterexample supported in the window `[0,2]` must contain
  a rigid indecomposable complex with support exactly `[0,2]`, and all three
  pairs of summands must be non-silting presilting pairs.  Two-term rigid
  indecomposables are, by Adachi--Iyama--Reiten (TeX line 1780), minimal
  presentations of `tau`-rigid modules together with shifted projectives.
- No candidate with a smooth dg endomorphism algebra can work; in the formal
  case the endomorphism algebra must have infinite global dimension.
- Silting-discrete algebras are excluded outright: there every presilting
  object is partial silting (Aihara--Mizuno, arXiv:1509.07387v3, developed in
  Section 2), hence has at most `n` summands.  Hosts must be
  non-silting-discrete, in particular `tau`-tilting infinite.

## Canonical implications

- Every oversized presilting object, hence every finite-pd Boundedness
  counterexample, has a non-admissible thick closure, a non-smooth dg
  endomorphism algebra, and no silting sub-sum.  This is a necessary gate for
  all derived constructions, not only the phantom route.
- In rank two the decisive objects are genuine three-term rigid
  indecomposables; no three two-term objects can form a counterexample.
