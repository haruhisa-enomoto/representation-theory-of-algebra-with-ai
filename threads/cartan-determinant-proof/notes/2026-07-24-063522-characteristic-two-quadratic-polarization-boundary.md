# Characteristic-two quadratic polarization boundary

Date: 2026-07-24T06:35:22+09:00
Agent: codex

## Outcome

The characteristic-two exterior-square operation is an exact detector of
the mod-four Cartan sign, but the standard derived, Frobenius, Tate, and bar
constructions do not orient it.

Let

```text
P(u)=sum_(d>=0) (-u)^d B_d,
f(u)=det P(u),
```

be the Ext matrix polynomial of a split-basic finite-dimensional algebra of
finite global dimension.  Thus

```text
f(1)=det C(A) in {+1,-1}.
```

In the integral lambda ring `Z[u,u^(-1)]`, put

```text
Q_2(f)=(f(u)^2-f(u^2))/2 mod 2.
```

Newton's identity gives

```text
Q_2(f)=lambda^2(f) mod 2,                              (1)
```

and evaluation at `u=1` gives

```text
Q_2(f)(1)
  = binom(f(1),2) mod 2
  = (1-det C(A))/2 mod 2.                              (2)
```

Consequently the Cartan determinant conjecture is equivalent to the
vanishing at the endpoint of this characteristic-two secondary class.
This is a sharper formulation than Claim 22's divided-Frobenius detector,
but it is still equivalent strength rather than a proof.

The missing structure is now precise: one needs an algebra-dependent,
homotopy-coherent quadratic polarization or component-changing cyclic
diagonal whose endpoint nullhomotopy kills (2).  It cannot be obtained from
a natural splitting of the standard characteristic-two Frobenius
extensions, from a reduced derived operation on the contractible Cartan
cone, or from the ordinary relative-bar deconcatenation.

## The integral mod-four formula

Write

```text
T=sum_d B_d=P(-1),
O=sum_(d odd) B_d,
P(1)=T-2O.
```

The first-order determinant expansion modulo four is

```text
det P(1)
  = det T-2 tr(adj(T)O) mod 4.                         (3)
```

Because `det P(1)=+-1`, its parity is odd, as is `det T`.  Define

```text
delta(A)
  =(det T-1)/2+tr(adj(T)O) mod 2.                      (4)
```

Equations (3) and (4) give

```text
delta(A)=(1-det C(A))/2 mod 2.                         (5)
```

This matrix formula and the scalar exterior-square formula agree:

```text
delta(A)=lambda^2(det P)(1)=Q_2(det P)(1).             (6)
```

The class is multiplicative through the Frobenius-derivation rule

```text
Q_2(fg)
 =g(u^2)Q_2(f)+f(u^2)Q_2(g) mod 2.                    (7)
```

Thus it is a coherent secondary determinant class, not merely a numerical
repackaging of one example.  Its endpoint is nevertheless exactly the
unknown sign bit.

## Natural Frobenius splittings fail

For a vector space `V` in characteristic two, the standard functors fit
into exact sequences

```text
0 -> V^(1) -> Sym^2(V) -> Lambda^2(V) -> 0,            (8)
0 -> Lambda^2(V) -> Gamma^2(V) -> V^(1) -> 0.          (9)
```

Neither sequence splits naturally.

For (8), take `V=F_2{x,y}`.  A lift of `x wedge y` has the form

```text
xy+a x^2+b y^2.
```

Naturality under the two coordinate projections forces `a=b=0`, while the
fold map `x,y |-> z` sends `xy` to `z^2` although it kills `x wedge y`.
This is a contradiction.

For (9), naturality on line inclusions and additivity force a putative
section of the Frobenius quotient to send the two coordinate classes to
`x tensor x` and `y tensor y`.  Applying the inclusion
`z |-> x+y` introduces the nonzero cross term, contradicting the required
section identity.

These arguments rule out universal vector-space splittings.  They do not
rule out the stronger algebra-dependent polarization identified above.

## The contractible Cartan cone loses the class

The based lattice complex

```text
K(C)=[Z^n --C--> Z^n]
```

is contractible over `Z`, `Z/4`, and `F_2` when `det C=+-1`.
Consequently every reduced derived Bockstein, Pontryagin-square, or
ordinary quadratic cohomology operation on this cone vanishes.  Its based
torsion still records `det C`, as in Claim 18.

This loss is already visible in

```text
C_+=[[1,0],[1,1]],
C_-=[[1,2],[1,1]].
```

The matrices agree modulo two but have determinants `+1` and `-1`.
Therefore a construction depending only on the mod-two derived cone
cannot distinguish the required components; an integral or mod-four
quadratic refinement must retain the chosen bases.

## Relative-bar deconcatenation has no cup-one repair

Let `A_-=S direct-sum J` be the radical-square-zero algebra over `F_2`
with two vertices, two arrows in one direction, one in the reverse
direction, and no loops.  Up to transpose its Cartan matrix is

```text
[[1,2],
 [1,1]],
```

of determinant `-1`.

Its reduced relative `S`-augmented bar construction is

```text
T^c_S(sJ)
```

with zero differential.  Using the separability embedding

```text
b tensor_S c |-> sum_i be_i tensor e_i c,
```

ordinary deconcatenation satisfies, for composable arrows `x,y`,

```text
Delta(sx|sy)=sx tensor sy,
tau Delta(sx|sy)=sy tensor sx.
```

These tensors are linearly independent.  Since the bar differential is
zero, no homotopy `h` can satisfy

```text
dh+hd=tau Delta-Delta.
```

Hence standard relative deconcatenation is not the binary part of a
natural `cup_1`, `E_infinity`, or Pontryagin-square diagonal even in this
loop-free model.  The category of `S`-bimodules is not braided, and the
standard `C_2` Tate resolution supplies an infinite tower rather than the
required finite component-changing correction.

For the Tate construction used in this boundary, see
Nikolaus--Scholze, *On topological cyclic homology*,
`references/items/arxiv/1707.01799v2/source/main.tex`, lines 2818--2850.

This is a no-go for the ordinary relative-bar diagonal, not for every
homotopy-coherent algebra-dependent cyclic construction.

## Stress models

The exact formal and actual models give the following values in
`F_2[u]`:

```text
model                         Q_2(f)                                  endpoint
Claim 12 negative model       u^3+u^7+u^8+u^10+u^12+u^14+u^16          1
Happel algebra                0                                        0
cyclic Nakayama               u^3+u^5+u^6+u^10                         0
GF(2) ADR, one branch         u^2+u^3+u^4+u^5                          0
GF(2) ADR, seven branches     u^2+u^3+u^5+u^6                          0
```

For the radical-square-zero negative model,

```text
f(u)=1/(1-2u^2),
Q_2(f)=u^4 mod 2,
Q_2(f)(1)=1.
```

Thus endpoint vanishing is the desired orientation statement; polynomial
vanishing is false even for determinant-positive finite-global-dimension
algebras.

Claim 12 shows that the usual finite graded and bare `A_infinity` data allow
the nonzero endpoint.  The radical-square-zero model shows that actual
finite-dimensional multiplication allows it.  The latter fails because
its simples are not perfect, while Claim 12 fails because its completed
cobar has infinite-dimensional degree-zero cohomology.  A successful
quadratic construction must use both excluded features simultaneously:
finite ordinary multiplication and bounded simple resolutions.

## Exact remaining burden

A sufficient characteristic-two construction would provide:

1. a chain-level integral or mod-four quadratic lift of (1);
2. a polarization compatible with the higher multiplications of the
   minimal Yoneda `A_infinity` algebra;
3. a component-changing cyclic diagonal, rather than ordinary
   deconcatenation;
4. an endpoint nullhomotopy forced jointly by finite-dimensional
   degree-zero cobar homology and perfection of every simple; and
5. coherence under vertex-coordinate changes.

Any such nullhomotopy would force `delta(A)=0` and hence
`det C(A)=+1`.  At present its existence is open.

## Verification

The exact verifier

```text
uv run python \
  .research-scratch/cartan-determinant-proof/char2-mod4-orientation/\
  verify_secondary_class.py
```

checks the displayed polynomial classes and endpoints, the mod-four
matrix formula, the two congruent Cartan cones of opposite sign, the
radical-square-zero rational series, and equation (7) on `15625` Laurent
polynomial pairs.

An independent internal audit checked the arithmetic identities, both
natural nonsplitting proofs, the contractible-cone boundary, and the
relative-bar obstruction.

## Canonical implications

- Add Claim 31: the characteristic-two exterior-square class is exactly
  the mod-four Cartan sign obstruction.
- Treat its endpoint vanishing as an equivalent-strength reformulation,
  not a proof.
- Exclude natural Frobenius splittings, reduced derived operations on the
  Cartan cone, and ordinary relative-bar deconcatenation from the active
  route.
- Refine the remaining characteristic-two target to an algebra-dependent
  homotopy-coherent quadratic polarization/component-changing cyclic
  diagonal using both finite multiplication and perfect simples.
