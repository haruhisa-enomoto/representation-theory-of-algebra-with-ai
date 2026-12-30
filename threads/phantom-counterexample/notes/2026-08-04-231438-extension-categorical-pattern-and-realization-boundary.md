# A bounded self-extension object in the phantom and the ordinary-simple realization boundary

Date: 2026-08-04T23:48:05+09:00
Agent: codex

## Status and scope

This note records a genuine constructional advance toward the Extension
Conjecture, but not a counterexample to it.  Mattoo's projection calculus
produces an explicit object in the Krah phantom which has exactly the
categorical self-extension pattern forbidden for a simple module by that
conjecture: it is a brick, has nonzero first self-extensions, and has only
finitely many nonzero self-extension degrees.  The unresolved step is to
realize its derived endomorphism algebra as that of a simple module over an
ordinary finite-dimensional algebra.

The exact realization problem is controlled by Koszul duality and derived
quotients.  It is not a formal consequence of the ambient category being
smooth and proper, and KLS one-periodic folding does not preserve bounded
self-extensions at the level of the folded module.

## 1. The Extension Conjecture target

For a finite-dimensional algebra `A` and a simple `A`-module `S`, the
Extension Conjecture (also called the Extreme or Very Strong No Loop
Conjecture) asserts

```text
Ext_A^1(S,S) != 0
    => Ext_A^n(S,S) != 0 for infinitely many n>0.
```

The exact node and its status are source-audited in
[`homological-implications:36`](../../homological-implications/CLAIMS.md#36-extension-and-no-loop-branch).
In particular, the claimed proof arXiv:1309.0304 was withdrawn because its
load-bearing dg-finiteness assertion is false.  The conjecture remains open.

## 2. An explicit categorical Extension pattern

Let `X` be the blowup of `P^2_C` at ten general points, with exceptional
divisors `E_i`, and use Mattoo's exceptional collection

```text
E = (O(-2F), O(-F), O(-D_1), ..., O(-D_10), O).
```

Write `i: P -> D^b(coh X)` for its right-orthogonal phantom and `i^*` for
the left projection.  Mattoo's collection and projection conventions occur
in arXiv:2510.26107v1, TeX lines 113--145; the projection spectral sequence
is at lines 251--297.  Fix `1<=i<=10` and put

```text
K_i = O_X(E_i),                 F_i = i^* K_i in P.
```

### Proposition

For each `i`, the object `F_i` satisfies

```text
Hom(F_i,F_i[n]) = 0 for n<0,
End(F_i) = C,
dim_C Ext^1(F_i,F_i) >= 21,
Hom(F_i,F_i[n]) = 0 for all but finitely many n.
```

Thus `F_i` is a simple universally gluable object with nonzero first
self-extension and bounded total self-Ext.

### Proof

Mattoo proves that the projections of the members of

```text
(O, O(E_1), ..., O(E_10), O(F), O(2F))
```

have no negative mutual Homs (TeX lines 312--334), which gives the first
vanishing.  We now inspect the same spectral sequence more closely for
`K'=K=K_i`.

The exceptional object `O(-F)` contributes to the term
`E_1^{-1,2}` the vector space

```text
H^1(-F-E_i) tensor H^1(F+E_i).
```

Its two factors have dimensions `7` and `3`:

1. `-F-E_i = 19H-7E_i-6 sum_{j!=i}E_j`.  The linear system is empty
   because it is a subsystem of `|-F|`, whose emptiness is part of Krah's
   exceptional-collection computation (arXiv:2304.01269v2, TeX lines
   459--487).  Its Serre-dual divisor has negative degree.  Riemann--Roch
   gives `chi(-F-E_i)=-7`, hence `h^1(-F-E_i)=7`.

2. `F+E_i` has negative degree, so it has no sections.  Its Serre-dual
   divisor is

   ```text
   K_X-F-E_i = 16H-6E_i-5 sum_{j!=i}E_j.
   ```

   This system is in the standard-form range
   `16 >= 6+5+5`, with all multiplicities at most `11`.  Mattoo's
   non-speciality lemma at TeX lines 200--212 therefore applies.  Since its
   Euler characteristic is `-3`, it is empty.  Riemann--Roch then gives
   `h^1(F+E_i)=3`.

Consequently this one block of `E_1^{-1,2}` has dimension `7*3=21`.
It survives to the abutment:

- its outgoing `d_1` lands in
  `E_1^{0,2}=Ext_X^2(K_i,K_i)=H^2(O_X)=0`;
- an incoming `d_1` from `E_1^{-2,2}` would require a degree-zero map
  `K_i -> E_a`, but `H^0(E_a-E_i)=0` for every member `E_a` of the
  exceptional collection.  These systems are `|-E_i|` or subsystems of
  Krah's empty systems `|-F|`, `|-2F|`, and `|-D_j|`;
- for `r>=2`, an incoming `d_r` would start in bidegree
  `(-1-r,r+1)`.  A nonzero chain there contains `r` internal forward
  morphisms between exceptional objects, each of degree `2`, so its second
  degree is at least `2r>r+1`.

The same spectral-sequence inspection gives `End(F_i)=C`.  The degree-zero
ambient term is `Hom_X(K_i,K_i)=C`; all negative-column terms of total
degree zero vanish by the degree-zero map vanishings just used (the only
extra case is `H^1(-E_i)=0`).

Finally, `F_i` is a bounded perfect complex on the smooth projective surface
`X`, so its self-Homs are nonzero in only finitely many degrees.  QED.

## 3. Why this is not yet an ordinary-algebra counterexample

Put `R_i=RHom(F_i,F_i)`, with its augmentation induced by
`H^0(R_i)=C`.  Booth's derived-quotient calculation gives the exact shape
of the realization problem.  If `S` is a vertex simple of a
finite-dimensional basic algebra `A`, and `e` is the sum of all other
primitive idempotents, then

```text
RHom_A(S,S) ~= (A /^L AeA)^!,
H^0(A /^L AeA) = A/AeA.
```

Here `!` denotes Koszul duality.  See arXiv:2009.01590v2,
`part1.tex` lines 1570--1603.  Subject to the corresponding Koszul
double-dual/completion hypothesis, `R_i` is realizable in this way exactly
when `R_i^!` admits such a finite-dimensional idempotent lift.

A sharp necessary first gate is therefore

```text
H^0(R_i^!) is a finite-dimensional local algebra.
```

For a minimal `A_infinity` model of `R_i`, Booth identifies this algebra as

```text
completed_tensor_algebra(Ext^1(F_i,F_i)^*)
    / (dual of all Maurer--Cartan operations into Ext^2(F_i,F_i)).
```

See `part1.tex` lines 771--784.  Thus the next load-bearing calculation is
not another Ext-dimension computation.  It is the higher multiplication, or
equivalently the formal derived deformation algebra, of `F_i`.  The
21-dimensional block above is not by itself a finiteness certificate.

Ambient smoothness and properness do not remove this obstruction.  For
example, in `Perf(P^1)` the skyscraper `O_p` has self-Ext algebra
`C direct-sum C[1]` with square-zero positive part, but its Koszul dual is
`C[[x]]`; Booth records this completed-polynomial calculation at lines
707--719.  Hence that categorical Extension pattern cannot be the full
self-Ext algebra of a simple over any ordinary finite-dimensional algebra.

## 4. Direct KLS folding is the wrong realization

Let `P^bullet` be a perfect complex over the finite-global-dimension tilting
algebra and let `N=Fold(P^bullet)` over
`Lambda=Gamma tensor C[epsilon]/(epsilon^2)`.  KLS construct the canonical
exact sequence

```text
0 -> N -> Q -> N -> 0
```

with `Q` projective (arXiv:2608.00177v1, TeX lines 647--678).  If `N` is
nonprojective, this is nonsplit and makes `N` one-periodic in the stable
Gorenstein-projective category.  Consequently

```text
Ext_Lambda^n(N,N) != 0 for every n>=1.
```

In particular, folding `F_i` itself destroys the bounded-self-Ext feature
needed for the Extension Conjecture.  A successful compiler must instead use
an ordinary vertex-simple/derived-quotient construction with auxiliary
vertices; the current concrete question is whether the KLS partial-resolution
endomorphism step can supply such an idempotent lift for `R_i^!` without
reintroducing an infinite self-Ext tail.

## 5. The exact folded-corner compiler

There is nevertheless a sharper way to use the fold.  Let `M_0` be the KLS
generator consisting of `Lambda` and the folds of the thirteen Krah
exceptional objects, put `X_i=Fold(F_i)`, and form

```text
A_i = End_Lambda(M_0 direct-sum X_i).
```

Take a minimal fold, so that `X_i` has no projective summand, and let `f` be
its primitive idempotent.  If `e=1-f` and `S_i` is the corresponding vertex
simple, Booth gives

```text
RHom_{A_i}(S_i,S_i) ~= Q_i^!,
Q_i = A_i /^L A_i e A_i.
```

The ordinary quotient has an exact description:

```text
H^0(Q_i) = A_i/A_i e A_i
         ~= D_i := direct-sum_r Hom_X(F_i,F_i[r]).
```

Indeed, first quotienting by the `Lambda` summand turns ordinary maps of
folds into stable maps, which KLS identify with total orbit Homs.  Factoring
further through a folded exceptional object adds no new relation at the
`F_i` corner: one leg of every such factorization is zero stably because
`Hom(E_a,F_i[r])=0` for every `a,r`.  Since `End(F_i)=C`, negative self-Homs
vanish, and positive self-Homs are bounded, `D_i` is a finite-dimensional
local algebra with radical its positive-degree part.  Products of radical
elements have original cohomological degree at least two, so the protected
21-dimensional subspace of `Ext^1(F_i,F_i)` injects into
`rad(D_i)/rad(D_i)^2`.  Consequently

```text
dim Ext^1_{A_i}(S_i,S_i) >= 21.
```

The full derived quotient has the sharper description

```text
Q_i ~= tau_{<=0}(RHom_X(F_i,F_i) tensor C[t,t^{-1}]),  |t|=1.
```

Here is a proof which does not use Chen's finite-projective-dimension
hypothesis after `X_i` is added.  Let `p`, `r`, and `f` be the idempotents of
`A_i` corresponding respectively to `Lambda`, the sum of the thirteen Krah
folds, and `X_i`.  First form

```text
B_i = A_i /^L A_i p A_i.
```

Booth's general comparison theorem, arXiv:1810.10060v3, `dqdefm.tex` lines
1095--1111 and 1194--1205, gives

```text
B_i ~= tau_{<=0} RHom_{D_sg(Lambda)}(N direct-sum X_i,
                                      N direct-sum X_i).
```

Its hypotheses hold: `Lambda` is finite-dimensional Iwanaga--Gorenstein;
all folds are Gorenstein-projective; hence their higher Ext into `Lambda`
vanishes; and `D_sg(Lambda)`, identified with the stable category of its
finitely generated Gorenstein-projectives, is idempotent complete.  This is
the noncommutative theorem, not the narrower commutative formulation in
Booth's later paper.

Derived-localization transitivity now gives

```text
Q_i ~= B_i /^L B_i r B_i.
```

The Booth comparison preserves the marked summands.  KLS's pointed periodic
compression and orbit--Laurent Hom calculation (arXiv:2608.00177v1, TeX lines
1654--1672 and 1733--1801) identify its stable dg Hom blocks with the
corresponding geometric Hom complexes tensored with `C[t,t^{-1}]`.  The block
from every Krah exceptional object to `F_i` is acyclic because
`F_i in E^perp`.

Finally use the Drinfeld length filtration on `B_i /^L B_i r B_i`.  Every
positive-length associated-graded string which starts and ends at `X_i` and
passes through `r` contains that acyclic one-sided block.  Over `C` its tensor
product with the other Hom complexes is acyclic.  Therefore deleting `r`
does not change the `X_i` endomorphism complex, which proves the displayed
formula for `Q_i`.

If `eta=t^{-1}`, then on cohomology

```text
H^*(Q_i) ~= D_i tensor C[eta],       |eta|=-1.
```

In a minimal `A_infinity` model, after an element of original degree `d` is
placed in degree zero as `a t^{-d}`, the operation `m_n` carries the weight
`eta^(n-2)`.

Unconditionally, the candidate is an Extension counterexample exactly if the
positive cohomology of `Q_i^!` is eventually zero.  The exact Drinfeld model
of the derived quotient is the relative bar complex

```text
... -> f A_i e tensor (e A_i e) tensor e A_i f
    -> f A_i e tensor e A_i f
    -> f A_i f,
```

with the rightmost term in degree zero and differential given by adjacent
multiplication.  Kalck--Yang write this model and its multiplication at
arXiv:1803.08192v1, TeX lines 1044--1068.  It provides a rigorous algebraic
route to `Q_i` which does not use Chen's hypothesis; the missing practical
input is an explicit finite presentation of the endomorphism algebra `A_i`.

There is also a useful Peirce obstruction.  Armenta's protected-corner
theorem says that if a vertex `x` has a nontrivial local corner and
`y A x=0` for every external in-neighbour `y`, then

```text
Ext_A^n(S_x,S_x) != 0 for every n>=1.
```

See arXiv:2607.20849v1, TeX lines 747--771, already audited as
[`tau-hochschild:5`](../../tau-hochschild/CLAIMS.md#5-protected-corner-theorem).
Hence every successful bounded-self-Ext realization must contain an incoming
auxiliary vertex with a surviving return Peirce component.  This rules out
triangular and other protected completions.

The candidate `A_i` passes this test.  For a minimal complex `P^bullet`
representing `F_i`, KLS's fold sequence has projective middle term
`Q=P tensor_Gamma Lambda`, injection `p |-> (d(p),p)`, and projection
`(x,y) |-> x-d(y)`.  Minimality gives `d(P) subset P rad(Gamma)`, so this
projection is the projective cover of `X_i`.  Some indecomposable projective
summand `P_y` therefore gives an incoming irreducible map `P_y -> X_i`, while
the identity second coordinate of the injection gives a nonzero return map
`X_i -> P_y`.  In Armenta's notation the corresponding return Peirce
component `y A_i x` is nonzero.  Thus the new vertex is provably unprotected;
the surviving return channel comes from a projective `Lambda` vertex, not a
one-sided Krah exceptional vertex.  The exact decision remains the bar model
of `Q_i` (or an equivalent minimal resolution of `S_i`).

## Canonical implications

- Record the objects `F_i` as proved categorical Extension-pattern objects,
  not as counterexamples to the Extension Conjecture.
- Treat finite-dimensionality of the completed Maurer--Cartan algebra
  `H^0(R_i^!)` as the first exact realization gate.
- Do not use the folded module `Fold(F_i)` itself as a candidate: its
  canonical one-periodicity forces self-extensions in every positive degree.
- The Krah exceptional auxiliaries are one-sided at the ordinary quotient
  corner and are also dg-redundant there by the two-stage Booth--KLS
  comparison and the Drinfeld length filtration.
- Continue with the weighted Koszul dual `Q_i^!`, its exact relative-bar
  model, or equivalently the minimal `A_i`-resolution of its `F_i`-vertex
  simple.
