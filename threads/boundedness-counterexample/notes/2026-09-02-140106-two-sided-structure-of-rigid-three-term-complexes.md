Date: 2026-09-02T14:02:27+09:00
Agent: claude
Type: proof

# The two-sided structure of a rigid three-term complex: the middle cohomology and the sides of the two-term silting poset

## Scope

`A` is a finite-dimensional algebra over a field, `T=K^b(proj-A)` inside
`D^b(mod-A)` with the standard t-structure, and
`X=(P^{-2}->P^{-1}->P^0)` a minimal complex of finitely generated projective
right modules in degrees `-2,-1,0` with radical differentials.  Write
`N=H^0(X)`, `L=H^{-1}(X)`, and let `Z=tau^{<=-1}X`, so that there is a
triangle `Z -> X -> N -> Z[1]` with `Z` in `D^{<=-1}` and `H^{-1}(Z)=L`.
Notation for two-term silting objects, `T_U=Fac M_U`, `U>=Y`, and the sets
`S(X)` follow claim 53; write `Up(X)={U in 2-silt A : U>=X}` (this is `S(X)`)
and `Down(X)={U in 2-silt A : X>=U[1]}`.  Liu--Zhou's non-completable
presilting object is the stalk of a self-orthogonal module of projective
dimension two over a gentle algebra with three simples (arXiv:2302.12502,
Remark `rmk:app`, TeX lines 818--823; the module was first found by Kalck).

## Result

**Lemma R (middle cohomology).**  Suppose `Ext^1_A(N,N)=0` and
`Hom(X,N[2])=0`; both hold when `X` is rigid (claim 57 and the proof of
claim 60).  Then there is an exact sequence

```text
0 -> Hom(X,N[1]) -> Hom_A(L,N) -> Ext^2_A(N,N) -> 0,
```

where the last map sends `g:L->N`, viewed as a map `Z[-1]->N`, to the
composite of `g[1]:Z->N[1]` with the connecting morphism `N[-1]->Z` of the
triangle, an element of `Hom(N[-1],N[1])=Ext^2_A(N,N)`.  Hence if `X` is rigid then

```text
Hom_A(L,N)  is isomorphic to  Ext^2_A(N,N).
```

In particular a rigid `X` with `Ext^2_A(N,N) != 0` has `H^{-1}(X) != 0`, and
a rigid `X` with `Ext^2_A(N,N)=0` has `Hom_A(H^{-1}(X),N)=0`.  Dually, with
`X^*=Hom_A(X,A)` the complex of projective `A^op`-modules,
`N^*=H^0(X^*[2])` and `L^*=H^{-1}(X^*[2])`, a rigid `X` has
`Hom_{A^op}(L^*,N^*)` isomorphic to `Ext^2_{A^op}(N^*,N^*)`.

**Lemma S (the two sides of `2-silt A` in rank two).**  Let `n(A)=2` with
simples `S_0,S_1`.  For `U` in `2-silt A` with `U != A`, the torsion class
`T_U` is contained in `{}^{perp}S_0` or in `{}^{perp}S_1`.  Put
`Side_c={U in 2-silt A : 0 != T_U, T_U contained in {}^{perp}S_c}`.  Then

```text
2-silt A = {A, A[1]} disjoint-union Side_0 disjoint-union Side_1,
```

elements of `Side_0` and `Side_1` are pairwise incomparable, and for
`c != c'`, `Side_c={U != A,A[1] : S_{c'} in T_U}`.  `Side_c` has the greatest
element `mu^-_{P_c}(A)` with torsion class `{}^{perp}S_c=Fac P_{c'}` and the
least element with torsion class `Filt(S_{c'})`, the smallest torsion class
containing `S_{c'}`, which is functorially finite.

**Theorem T (rank two, three-term).**  Let `n(A)=2`, let `X` be as in the
scope with `top N` a nonzero multiple of `S_a`, and let `b` be the other
vertex.  Then

- `Up(X) = {A} disjoint-union U'` with `U'` an upset of `Side_b` containing
  its greatest element;
- `Down(X) = {A[1]} disjoint-union D'` with `D'` a downset of `Side_b`
  containing its least element;
- if some `U` lies in `Up(X)` and `Down(X)`, then `X` is partial silting.

If `X` is presilting and non-completable, then `U'` has no minimal element,
`D'` has no maximal element, `U'` and `D'` are disjoint, and consequently
`Hom(X,U[2]) != 0` for every `U` in `U'` and `Hom(U,X[1]) != 0` for every
`U` in `D'`; in particular `Side_b` is infinite.

## Evidence

### Proof of Lemma R

Apply `Hom(-,N[1])` to the triangle `Z -> X -> N -> Z[1]`.  The exact
sequence reads

```text
Hom(Z[1],N[1]) -> Hom(N,N[1]) -> Hom(X,N[1]) -> Hom(Z,N[1]) -> Hom(N[-1],N[1]) -> Hom(X[-1],N[1]).
```

`Hom(Z[1],N[1])=Hom(Z,N)=0` because `Z` is in `D^{<=-1}` and `N` in
`D^{>=0}`; `Hom(N,N[1])=Ext^1_A(N,N)=0` by hypothesis; `Hom(N[-1],N[1])
=Ext^2_A(N,N)`; and `Hom(X[-1],N[1])=Hom(X,N[2])=0` by hypothesis.  Finally
`Hom(Z,N[1])=Hom(Z[-1],N)=Hom_A(H^0(Z[-1]),N)=Hom_A(L,N)`, since `Z[-1]`
lies in `D^{<=0}` and maps from such an object to a module factor through
its `H^0`.  This gives the exact sequence; when `X` is rigid the first term
vanishes by definition.  The two hypotheses hold for rigid `X`: claim 57
gives `Ext^1(N,N)=0`, and `Hom(X,N[2])=Hom(X,X[2])` was shown in the proof of
claim 60 (both are the cokernel of `Hom(d^{-2},N)`).  The dual statement is
the same argument for `X^*[2]`, which is rigid exactly when `X` is, since
`Hom_A(-,A)` is a duality between `K^b(proj-A)` and `K^b(proj-A^op)`.

### Proof of Lemma S

If `T_U` is contained in neither `{}^{perp}S_c`, then for each `c` some
module of `T_U` maps onto `S_c`, so `S_c` lies in `T_U` (torsion classes are
closed under quotients).  A torsion class containing both simples contains
every module, since torsion classes are closed under extensions and every
module has a finite filtration by simples; then `T_U=mod-A` and `U=A`.  This
gives the decomposition, with `A[1]` the only object with `T_U=0`
(`{}^{perp}S_0 intersect {}^{perp}S_1` is the class of modules with zero top,
which is `0`).  If `W<=U` with `W` in `Side_{c'}` and `U` in `Side_c`, then
`T_W` lies in `T_U intersect {}^{perp}S_{c'}`, contained in
`{}^{perp}S_c intersect {}^{perp}S_{c'}=0`, contradicting `W != A[1]`.  A
nonzero torsion class inside `{}^{perp}S_c` contains a nonzero module, hence
the top of that module, hence `S_{c'}`; conversely a torsion class containing
`S_{c'}` and different from `mod-A` misses `S_c`, so lies in `{}^{perp}S_c`
by the first paragraph; this is the description by `S_{c'}`.  The class
`{}^{perp}S_c` is `Fac P_{c'}`, the torsion class of the support
`tau`-tilting module `H^0(mu^-_{P_c}(A))`, whose `Fac` is `Fac P_{c'}`
because the cone of the left `add P_{c'}`-approximation of `P_c` has
cohomology a quotient of a power of `P_{c'}`; every nonzero `T` in
`{}^{perp}S_c` lies below it.  The smallest torsion class containing
`S_{c'}` is `Fac(P_{c'}/tr_{P_c}(P_{c'}))`, where `tr` is the trace: every
module with all composition factors `S_{c'}` is a quotient of a power of this
module, and conversely.  It is `Fac` of a module that is `tau`-rigid, being
the cohomology of the upper mutation of `A[1]` at `P_{c'}[1]`, hence
functorially finite; every nonzero torsion class in `{}^{perp}S_c` contains
it.

### Proof of Theorem T

By Lemma A of claim 53, `U>=X` if and only if `N` lies in `T_U`.  Since
`top N` is a nonzero multiple of `S_a`, `N` lies in `{}^{perp}S_b=Fac P_a`
and not in `{}^{perp}S_a`; so `Up(X)` contains `A` and the greatest element of
`Side_b`, misses `Side_a` and `A[1]`, and its intersection with `Side_b` is
an upset by Corollary B of claim 53.  For `Down(X)`: `X>=U[1]` means
`Hom(X,U[1+i])=0` for `i>0`; applying the duality `Hom_A(-,A)`,
`Hom(X,U[k])` is isomorphic to `Hom(U^*,X^*[k])`, so `X>=U[1]` if and only if
`U^*[1]>=X^*[2]`, where `U^*[1]` is two-term silting over `A^op` and `X^*[2]`
is three-term with `H^0(X^*[2])=N^*=coker((P^{-1})^*->(P^{-2})^*)`.  By
claim 60 (and claim 54) `P^{-2}` is a multiple of `P_b`, so `top N^*` is a
nonzero multiple of the simple `S_b^{op}` of `A^op`.  Lemma A over `A^op`
gives `Down(X)={U : N^* in T_{U^*[1]}}`, and by Lemma S over `A^op` this set
consists of `A[1]` (the object with `U^*[1]=A^op`) together with an upset of
`Side^{op}_a` containing its greatest element.  The bijection
`U -> U^*[1]` from `2-silt A` to `2-silt A^op` reverses the order and sends
`A` to `A^op[1]` and `A[1]` to `A^op`.  If `(T_U,F_U)` is the torsion pair
of `U` in `mod-A`, the torsion class of `U^*[1]` in `mod-A^op` is `D(F_U)`
(the two-term silting object of `A^op` corresponding to the dual torsion
pair `(D F_U, D T_U)`); hence `U^*[1]` lies in `Side^{op}_a` exactly when
`D(F_U)` misses `S_a^{op}`, that is when `S_a` is not in `F_U`, that is when
`S_a` lies in `T_U` (a simple lies in exactly one of `T_U,F_U`), that is
when `U` is in `Side_b` by Lemma S.  So `Down(X) minus {A[1]}` is a downset
of `Side_b` containing its least element.  If `U` is in both sets then
`U>=X>=U[1]`, and Aihara--Mizuno's Proposition `2.16` (arXiv:1509.07387v3,
TeX lines 601--605) makes `X` partial silting.  For non-completable `X`,
Theorem C of claim 53 says `Up(X)` has no minimal element, its dual says
`Down(X)` has no maximal element, and the two sets are disjoint by the last
item.  For `U` in `U'` not in `Down(X)`, some `Hom(X,U[1+i])`, `i>0`, is
nonzero, and only `i=1` is possible for degree reasons (`X` lives in degrees
`-2..0` and `U[1+i]` in degrees `-2-i..-1-i`); dually for `D'`.

### What this adds to the proof route

The unknown is now confined to `Side_b`, the half of `2-silt A` on the side
of the other simple, and to the differential structure through Lemma R.
The two limits of `Side_b`, the intersection `T_infinity` of the descending
chain from `mu^-_{P_b}(A)` and the union of the ascending chain from the
least element, are the torsion classes that `N` must lie in, respectively
that `N^*`'s dual data must avoid.  Liu--Zhou's example shows that in rank
three the module-stalk case `L=0` (so `X` is a self-orthogonal module of
projective dimension two) already fails; in rank two the module-stalk case
is the first case to settle.

## Canonical implications

- For a rigid three-term complex, `Hom(H^{-1}X, H^0X)` is isomorphic to
  `Ext^2(H^0X,H^0X)`; a rigid module stalk of projective dimension two has
  `Ext^2=0` consistently, and a rigid complex whose top cohomology has
  nonzero `Ext^2` has nonzero middle cohomology.
- In rank two, `Up(X)` and `Down(X)` of a three-term complex with top
  cohomology of type `a` are, apart from `A` and `A[1]`, an upset and a
  downset of the single side `Side_b`; non-completability forces them to be
  disjoint with no extremal elements, so the side must be infinite and the
  question lives entirely on that side.
