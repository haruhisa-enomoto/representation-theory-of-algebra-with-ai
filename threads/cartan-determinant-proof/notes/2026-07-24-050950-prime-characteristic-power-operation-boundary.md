# Prime-characteristic power-operation boundary

Date: 2026-07-24T05:09:50+09:00
Agent: codex

## Outcome

Neither odd-primary Frobenius/Cartier operations nor the standard
characteristic-two Tate square orient the Cartan determinant.

At odd primes, every natural power operation audited here preserves the
determinant parity.  At the prime two, a divided Frobenius correction does
detect the integral sign, but its endpoint vanishing is exactly the Cartan
determinant conjecture.  The topological Tate square is an exact stable
functor and therefore transports the scalar automorphism `-1` as `-1`; it
does not replace it by its naive tensor square.  There is no natural
nonzero integral chain-level Tate diagonal that could retain a canonical
mod-four lift.

There is one reusable algebra-sensitive fact in every positive
characteristic:

```text
Phi:HH_0(A)->HH_0(A),       [a] |-> [a^p]
```

is Frobenius-semilinear and additive, and it is nilpotent on classes coming
from the radical of a finite-dimensional algebra.  This rejects the
campaign's determinant-negative formal minimal-cobar model exactly because
that model has infinite-dimensional degree-zero cobar cohomology.  Radical
Frobenius nilpotence alone is nevertheless insufficient: a
radical-square-zero determinant-negative algebra has nilpotent radical
Frobenius and infinite simple resolutions.

This is a bounded no-go theorem for the standard Frobenius, Cartier, Tate,
necklace, divided/Fock-power, Steenrod, Dyer--Lashof, and additive
cyclotomic mechanisms described below.  It does not classify every possible
positive-characteristic operation.

## The odd-primary sign is fixed, not oriented

Let

```text
epsilon=det C(A) in {+1,-1}.
```

For every odd prime `p`,

```text
epsilon^p=epsilon
```

both integrally modulo `p` and modulo four.  Hence an isomorphism of an
orientation line with its `p`-th tensor power only trivializes an even power
of its order-two orientation class.  It does not choose `+1`.

The same conclusion appears in all standard cyclic models.  For a Fock
monomial with `m` total letters and `c` cyclic components, the determinant
parity is

```text
q(m,c)=m-c mod 2.
```

Internal repetition of each cyclic word `p` times sends `(m,c)` to `(pm,c)`,
while taking `p` disjoint Fock copies sends it to `(pm,pc)`.  If `p` is odd,

```text
q(pm,c)-q(m,c)=(p-1)m=0 mod 2,
q(pm,pc)-q(m,c)=(p-1)(m-c)=0 mod 2.
```

Kaledin's Tate diagonal has the same parity.  If `x` has parity `q`, the
cyclic generator moving one copy of `x` through the other `p-1` copies acts
on the diagonal tensor with Koszul sign

```text
(-1)^(q(p-1))=+1.
```

Thus the odd-primary diagonal is parity-even.  Kaledin's tight cyclic
construction, additive Frobenius-semilinear diagonal, and noncommutative
Cartier sequence are at
`references/items/arxiv/1509.08049v1/source/arxiv-source.tex`, lines
947--1028, 1061--1164, and 1259--1297.

### Frobenius-compatible pairings give only a square tautology

Let a Frobenius-semilinear endomorphism of `HH_0(A)` be

```text
F(x)=T x^(p),
```

and grant the strongest expected compatibility with a Mukai matrix `C`:

```text
T^T C T=C^(p).
```

Taking determinants gives

```text
(det C)^(p-1)=(det T)^2.
```

For odd `p`, the left side is already the square

```text
((det C)^((p-1)/2))^2.
```

In the primitive-idempotent basis, Frobenius fixes the idempotents and the
integer entries reduce to the prime field, so the identity becomes
`C=C^(p)`.  A one-dimensional symmetric form `[-1]` over
`F_p`, with `p=3 mod 4`, is already a Frobenius-fixed nonsquare
countermodel.  Happel's nonsymmetric Cartan matrix

```text
[[2,1],
 [3,2]]
```

also rules out replacing the actual Serre-twisted pairing by a universal
Hermitian one.  Combining with the opposite algebra gives determinant
`(det C)^2` and erases the sign.

## Characteristic two exposes the right secondary class

For every integral polynomial `f(u)`, define

```text
Q_2(f)(u)
  =(f(u)^2-f(u^2))/2 mod 2.                             (1)
```

The numerator has even coefficients by the freshman's-dream congruence.
At `u=1`,

```text
Q_2(f)(1)=(f(1)^2-f(1))/2 mod 2.
```

If `f(1)=+-1`, then

```text
Q_2(f)(1)=0  iff  f(1)=+1.                              (2)
```

Taking `f=det P_A(u)`, equation (2) is exactly the desired orientation.
Characteristic two therefore supplies the correct secondary invariant, but
not a theorem that it vanishes.

### Why the Tate square does not square the automorphism

Nikolaus--Scholze define

```text
T_2(X)=(X tensor X)^(tC_2).
```

They prove that `T_2` is an exact endofunctor of spectra: all mixed
cross-effects are induced `C_2`-spectra and vanish after the Tate
construction.  See
`references/items/arxiv/1707.01799v2/source/Cyclotomic_Spectra.tex`, lines
2655--2682.  Exact functors between stable categories are additive on maps,
so

```text
T_2(-id_X)=-id_(T_2(X)),                                (3)
```

not `+id`.

The same source constructs the natural Tate diagonal

```text
Delta_2:X->T_2(X)
```

at lines 2700--2708 and proves that it exhibits `T_2(X)` as the
two-completion of a bounded-below `X` at lines 2733--2742.  Naturality and
(3) therefore retain the orientation on the completed object.

After an `E_infinity` multiplication is supplied, the Tate-valued
Frobenius does square degree-zero ring elements.  That is a different
construction: its characteristic-two target has already identified `+1`
and `-1`, while a determinant line has no canonical multiplication making
its automorphism such a ring element.

Nikolaus--Scholze also prove that every natural transformation

```text
C -> (C tensor_Z C)^(tC_2)
```

on the derived category of integral chain complexes induces zero on
homology; in particular no lax symmetric monoidal transformation of this
form exists.  See the same source, lines 2818--2850.  Thus there is no
natural integral or mod-four chain-level substitute for the topological
Tate diagonal.

### The two mod-four lifts are a choice, not an orientation

A rank-one `Z/4` lift of the trivial `F_2[C_2]` line permits the generator
to act by `u=+1` or `u=-1`.  The complete resolution alternates `1-u` and
`1+u`:

```text
                 1-u       1+u
trivial lift       0          2
sign lift          2          0.
```

Both have one copy of `F_2` in every Tate degree, shifted relative to each
other.  The equivariant Bockstein

```text
beta_u(1)=(u-1)/2 mod 2
```

detects which lift was chosen but does not choose it.  The algebraic
`C_2`-Tate square over `F_2` likewise produces a bi-infinite one-periodic
tower, not a finite determinant object.  Kaledin's tight two-step extraction
uses the exterior degree-one generator available only at odd primes; its
odd-prime hypothesis is explicit at lines 947--1007 of the source cited
above.

Steenrod and Dyer--Lashof operations factoring through the mod-two object
cannot recover this missing mod-four choice.  For instance

```text
C_+=[[1,0],[1,1]],       det C_+=+1,
C_-=[[1,2],[1,1]],       det C_-=-1
```

have the same reduction modulo two and hence induce identical maps on
mod-two cohomology and all natural Steenrod operations.  The second matrix
is realized by a radical-square-zero algebra with infinite global
dimension.

## The noncommutative Frobenius lemma

### Lemma

Let `A` be an associative algebra over a field of characteristic `p`.
Then

```text
Phi:HH_0(A)=A/[A,A] -> HH_0(A),
Phi([a])=[a^p]
```

is additive and Frobenius-semilinear.  If `J` is a nilpotent ideal, `Phi`
is nilpotent on the image of `J`.

### Proof

Expand `(a+b)^p`.  Every mixed word has a free orbit under cyclic rotation:
because `p` is prime, a length-`p` word has shorter cyclic period only when
it is constant.  Cyclic rotations are equal modulo commutators, so every
mixed orbit occurs `p` times and vanishes in characteristic `p`.  Hence

```text
[(a+b)^p]=[a^p]+[b^p].
```

The same calculation shows descent through the commutator quotient:

```text
[(xy-yx)^p]=[(xy)^p]-[(yx)^p]=0,
```

because the two final words are cyclic rotations.  Semilinearity is
immediate.  Finally

```text
Phi^r([a])=[a^(p^r)],
```

which is zero for `a in J` once `p^r` is at least the nilpotence index.

## Exact stress tests

### The formal determinant-negative minimal cobar

Claim 12 has zero positive products and zero higher products.  Choose
degree-zero cobar arrows

```text
x:1->2,       y:2->1.
```

Every word `(xy)^(p^r)` survives in degree-zero cohomology and has nonzero
cyclic class.  Thus

```text
Phi^r([xy])=[(xy)^(p^r)] !=0
```

for every `r`.  The model passes all scalar Frobenius and determinant-line
identities but fails radical Frobenius nilpotence exactly because its
completed cobar has infinite-dimensional `H^0`.

At `p=2`, its determinant polynomial `f` satisfies

```text
f(1)=-1,       Q_2(f)(1)=1.
```

### Finite radical length without finite resolutions

The radical-square-zero algebra with Cartan matrix

```text
[[1,2],
 [1,1]]
```

has determinant `-1` and `Phi=0` on its radical, but its two-cycle makes
the simple syzygies alternate forever.  Finite radical length and
Frobenius nilpotence therefore do not replace finite global dimension.

### Actual characteristic-two ADR algebra

Over `GF(2)`, the one-branch ADR seed built from

```text
GF(2)<x,y>/(x^2,y^3,yx-xy^2)
```

has dimension `48`, global dimension `4`, and radical-layer determinant

```text
1-u^2+u^3.
```

The field-independent seven-branch construction from claim 5 has

```text
D_7(u)=1-7u^2+7u^3,
Q_2(D_7)(u)=u^2+u^3+u^5+u^6,
Q_2(D_7)(1)=0.
```

It is a finite-global-dimension characteristic-two example with nonzero
divided-Frobenius polynomial and, over the real parameter interval, two
positive roots.  Hence a power-operation proof cannot demand polynomial
Teichmuller behavior, coefficientwise divided-Frobenius vanishing, or
root-freeness; only the endpoint orientation remains plausible.

## Exact surviving target

A characteristic-two proof would have to construct a secondary operation
which simultaneously:

1. uses the full bar coalgebra or minimal-cobar differential;
2. uses both finite simple resolutions and finite-dimensional cobar `H^0`;
3. retains the class `(1-det C)/2 mod 2`;
4. canonically supplies a `Z/4` or Witt lift;
5. changes cyclic-component number; and
6. fails on each determinant-negative boundary model for its distinct
   missing hypothesis.

No standard operation audited here has all six properties.

## Canonical implications

- Claim 22 records the noncommutative Frobenius lemma and the exact
  odd-/two-primary orientation boundary.
- Odd-primary power operations are removed from the live opportunity list.
- Characteristic two remains potentially useful only through a new
  secondary bar-sensitive operation, not through the standard Tate square
  or polynomial Frobenius identities.
