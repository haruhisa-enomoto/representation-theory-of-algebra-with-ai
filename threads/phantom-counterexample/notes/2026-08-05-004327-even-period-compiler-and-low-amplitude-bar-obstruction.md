# Even-period folding and the low-amplitude bar obstruction

Date: 2026-08-05T00:43:27+09:00
Agent: codex

## Status and scope

Replacing the KLS one-periodic fold by a period-two fold does produce an
ordinary finite-dimensional algebra with a much more concrete candidate
vertex: its simple has at least 92 self-extension loops.  It is nevertheless
not an Extension-Conjecture counterexample.  A splitting of its minimal
`A_infinity` bar construction forces nonzero self-extensions in every
positive degree.

The same argument closes every pure period-`p` fold, `p>=2`, of any input
whose self-Ext algebra is supported in degrees `0,...,4`: either the folded
corner has no loop, or its vertex simple has an infinite self-Ext tail.  In
particular, together with the separate one-periodic obstruction in P8, no
pure finite-period fold of Mattoo's projected skyscraper can refute the
Extension Conjecture.  This is reusable constructional progress, not campaign
completion.

## 1. The finite-period ordinary compiler

Let `Gamma` be a finite-dimensional algebra of finite global dimension.  For
`p>=2`, let `I_p` be the radical-square-zero cyclic Nakayama algebra on `p`
vertices and put

```text
Lambda_p = Gamma tensor_C I_p.
```

A `Lambda_p`-module is the same thing as a `p`-periodic complex of
`Gamma`-modules.  Stai records this identification for every period `n` and
the selfinjectivity of `I_n` at arXiv:1510.03574v1, `main.tex` lines
355--357.  The following standard refinement is the finite-period replacement
for the dual-number step in KLS.

### Lemma

`Lambda_p` is Iwanaga--Gorenstein, and its finitely generated Gorenstein
projectives are precisely the `p`-periodic complexes whose components
are projective `Gamma`-modules.  Consequently

```text
underline Gproj(Lambda_p) ~= K_p(proj Gamma) ~= D_sg(Lambda_p).
```

Under this equivalence, compression of a bounded projective complex is its
residue-class fold, and

```text
stable Hom(Fold_p(P),Fold_p(Q))
    ~= direct-sum_r Hom_{D^b(Gamma)}(P,Q[pr]).
```

### Proof

Since `I_p` is Frobenius, `D I_p` is projective on both sides.  Tensoring a
finite projective resolution of `D Gamma` with `D I_p`, and doing the same on
the opposite side, bounds the two injective dimensions of `Lambda_p`.
Restriction of a totally acyclic `Lambda_p`-projective complex to each
vertex gives a Gorenstein-projective `Gamma`-module, hence a projective one
because `Gamma` has finite global dimension.  Conversely, `p`-periodic
complexes of projective `Gamma`-modules form a Frobenius category for the
degreewise split exact structure; its projective-injectives are exactly the
contractible complexes, equivalently the `Lambda_p`-projectives.  This
identifies that Frobenius category with `Gproj(Lambda_p)`, and Buchweitz gives
the singularity equivalence.

Stai proves `D_n(mod Gamma) ~= K_n(proj Gamma)` at `main.tex` lines 797--801,
and describes the fully faithful compression
`D^b(Gamma)/[n] -> D_n(mod Gamma)` at lines 827--840 and its triangulated-hull
interpretation at lines 966--978.

For completeness, the dg enhancement does not require extrapolating a bare
triangulated equivalence.  In the Frobenius category of `p`-periodic
projective complexes, the functorial degreewise split sequence

```text
0 -> Y -> Cone(id_Y) -> Y[1] -> 0
```

has contractible, hence `Lambda_p`-projective, middle term.  Splicing these
sequences in both directions gives a functorial complete
`Lambda_p`-projective resolution.  It defines a dg functor from the dg
category of `p`-periodic projective complexes to the complete-resolution dg
category.  On `H^0` it is the Frobenius stable equivalence above; applying the
same statement to every shift identifies every cohomology group of every Hom
complex, so the functor is dg quasi-fully faithful.  Its image generates, and
therefore it is a pointed Morita equivalence after pretriangulated idempotent
completion.  This is the `p`-periodic analogue of the complete-resolution and
negative-tail comparison written out by KLS at `draft6.tex` lines 1445--1651.

The signed block compression in KLS's periodic-compression and Laurent-model
proof (`draft6.tex` lines 1654--1801) works with residue classes modulo `p`
and `[p]` in place of total folding and `[1]`.  Equivalently, the same Hom
complex is read directly from the preceding complete-resolution model.  The
orbit Hom dg algebra is

```text
RHom_Gamma(P,Q) tensor C[u,u^{-1}],       |u|=p,
```

where the Laurent algebra is associative graded and the tensor composition
has the Koszul sign.  This proves the stated Hom formula with its composition,
not merely as graded vector spaces.

Now take an object `G in D^b(Gamma)`, choose a bounded projective model, put
`X=Fold_p(G)`, and remove any contractible summand.  Define

```text
A_G^(p) = End_{Lambda_p}(Lambda_p direct-sum X),
```

and let `e` be the idempotent of the `Lambda_p` summand.  Booth's comparison
for a Gorenstein partial resolution identifies the derived quotient with the
nonpositive stable derived endomorphism algebra
(arXiv:1810.10060v3, `dqdefm.tex` lines 1194--1208).  Hence

```text
Q_G^(p) := A_G^(p) /^L A_G^(p)eA_G^(p)
  ~= tau_{<=0}(RHom_Gamma(G,G) tensor C[u,u^{-1}]),  |u|=p.    (1)
```

If the degree-zero quotient is local and `S_G` is its residue-field simple,
Booth's Koszul-dual comparison gives

```text
RHom_{A_G^(p)}(S_G,S_G) ~= (Q_G^(p))^!;
```

see arXiv:2009.01590v2, `part1.tex` lines 1570--1603.

## 2. The 92-loop projected-skyscraper candidate

Let `Gamma` now be the 13-simple tilting algebra for the Krah surface and let

```text
G_x = i^* kappa(x)
```

be Mattoo's projected skyscraper in the universal phantom.  Mattoo computes
(arXiv:2510.26107v1, `Arxiv-10.29.25-Submission.tex` lines 350--407)

```text
dim Ext^d(G_x,G_x) = 1, 14, 92, 139, 60       for d=0,1,2,3,4,
Ext^d(G_x,G_x) = 0                            otherwise.
```

In particular, `G_x` is a brick with no negative self-Homs.  For its
period-two algebra `A_x^(2)`, specialize (1) to `p=2` and write the Laurent
generator as `s`.  The ordinary quotient is

```text
D_2 = H^0(Q_Gx^(2))
    = C direct-sum Ext^2(G_x,G_x)s^{-1}
        direct-sum Ext^4(G_x,G_x)s^{-2}.
```

It is a 153-dimensional local algebra.  The local stable endomorphism ring,
together with removal of contractible summands, implies that `X` is
indecomposable and nonprojective.  Its radical square lies in the
degree-four summand, so the 92-dimensional degree-two summand injects into
`rad(D_2)/rad(D_2)^2`.  Maps through the `Lambda_2` summand lie in the square
of the radical of the new corner because `X` has no projective summand.
After passing to a basic Morita representative, the new vertex simple `S_x`
therefore satisfies

```text
dim Ext^1_{A_x^(2)}(S_x,S_x) >= 92.            (2)
```

Thus period two really does evade the Euler-characteristic obstruction used
for the one-periodic candidate and reaches the Extension antecedent very
strongly.

## 3. The low-amplitude bar-splitting theorem

The candidate is decided without calculating its higher multiplications.

### Theorem

Let `E` be a positive strictly unital minimal `A_infinity` algebra over a
field, with

```text
E^0=k,                    E^d=0 for d<0 and d>4.
```

Fix `p>=2`, let `k[u,u^{-1}]` be the associative graded Laurent algebra with
`|u|=p` (not graded-commutative when `p` is odd), use the signed tensor
`A_infinity` structure, and set

```text
Q_p = tau_{<=0}(E tensor k[u,u^{-1}]),
D_p = H^0(Q_p) = direct-sum_{r>=0} E^{rp}u^{-r}.
```

If `D_p` is nonsemisimple, then `H^n(Q_p^!) != 0` for every `n>=0`.  If
`D_p=k`, then `rad(D_p)/rad(D_p)^2=0`.

### Proof

Let `J=rad(D_p)`, so every letter of `J` has original `E`-degree at least
`p`.  For `n>=3`, an `A_infinity` product of `n` such letters would have
original degree at least

```text
np + 2 - n = n(p-1)+2 >= n+2 >= 5.
```

It is therefore zero.  On pure `J`-words only `m_2` remains, and it is
exactly the ordinary multiplication of `D_p`.

Let `N=H^{<0}(Q_p)`.  Total degrees show that `N` is an `A_infinity` ideal:
an operation with at least one negative-degree input again has negative
degree.  In the reduced bar construction, words made entirely from `J` and
words containing at least one letter from `N` are consequently separate
differential-stable summands.  Thus there is an actual splitting of
complexes

```text
B(Q_p) = B(D_p) direct-sum C_N.                (3)
```

A finite-dimensional nonsemisimple local algebra has an infinite minimal
resolution of its residue field; tensoring that resolution with the residue
field kills every differential.  Hence

```text
Tor_n^{D_p}(k,k) != 0                           for every n>=0.
```

By (3), these groups survive as direct summands of `H(B(Q_p))`.  Dualizing
degreewise is legitimate here because every graded piece is finite
dimensional, and yields `H^n(Q_p^!) != 0` for every `n`.

For the ordinary compiler in Section 1, when the stable endomorphism ring is
local and the contractible summands have been removed, the fold is
indecomposable and nonprojective.  Maps through the projective block then lie
in the square of the new-corner radical, so its loop space is exactly
`rad(D_p)/rad(D_p)^2`.  Thus `D_p=k` means that this vertex does not satisfy
the Extension antecedent.

## 4. Consequences for pure finite-period folding

For `G_x`, the theorem gives:

```text
p=2:  D_p = k + Ext^2 + Ext^4,       at least 92 loops;
p=3:  D_p = k + Ext^3,               139 loops;
p=4:  D_p = k + Ext^4,                60 loops;
p>4:  D_p = k,                         no loops.
```

In the first three cases, the new simple has nonzero self-Ext in every
positive degree.  For `p>4` it does not meet the Extension antecedent.  The
same one-sided two-cell/Euler argument as P8 treats `p=1`: its local corner
has dimension `1+14+92+139+60=306`, which cannot divide the Euler
characteristic `2` forced by hypothetical eventual vanishing.

Therefore **no pure finite-period KLS fold of `G_x` is an Extension-Conjecture
counterexample**.  More generally, the theorem excludes every low-amplitude
input for periods `p>=2`.  A period-two escape requires self-Ext in degree at
least five, so that an operation such as

```text
m_3 : (E^2) tensor 3 -> E^5
```

can mix the degree-zero bar summand into negative total degree and destroy
the splitting (3).  This is now a necessary design feature for the next
Extension candidate, not evidence that such a candidate exists.

## Canonical implications

- Retain `Lambda_2=Gamma tensor I_2` as an exact ordinary finite-dimensional
  compiler for the `[2]` orbit and for marked phantom objects.
- Close every pure finite-period fold of Mattoo's projected skyscraper as an
  Extension-Conjecture route.
- Exclude all amplitude-at-most-four inputs from further pure period-`p`
  Extension searches for `p>=2`.
- Require amplitude at least five and a relevant nonzero higher operation,
  or abandon pure shift folding, before investing in another even-period
  Extension candidate.
