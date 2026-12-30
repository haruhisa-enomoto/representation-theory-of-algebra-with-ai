# The minimal pattern has the Pagoda `A_infinity` normal form

Date: 2026-08-09T23:34:35+09:00
Agent: codex
Type: proof and minimal-counterexample classification

## Statement

Retain claim 39's hypotheses. Thus `A` is a finite-dimensional split basic
algebra over an algebraically closed field of characteristic zero, `p` is a
primitive idempotent, `f=1-p`, `S` is the simple at `p`, there is one loop at
`p`, and

```text
dim_k Ext_A^i(S,S)=1       for 0<=i<=3,
Ext_A^i(S,S)=0             for i>3.                       (1)
```

Write

```text
B=A/AfA~=k[z]/(z^d),       d>=2,
E=RHom_A(S,S),             Q=A /^L AfA.
```

Then the ordinary Yoneda algebra is

```text
H(E) ~= k[u]/(u^4),                         d=2,
H(E) ~= Lambda(u) tensor k[v]/(v^2),        d>2,           (2)
```

where `|u|=1`, `|v|=2`, and `uv` spans degree three. More
strongly, the full strictly unital minimal `A_infinity` structure on `H(E)`
is forced, up to `A_infinity` isomorphism:

```text
d=2:   k[u]/(u^4) is formal;
d>2:   the only higher product is m_d(u,...,u)=v,
       after rescaling v.                                  (3)
```

Equivalently, the continuous Koszul dual, and hence the idempotent derived
quotient, has the Pagoda normal form

```text
Q ~= k<<x,zeta,theta>>,
|x|=0,       |zeta|=-1,       |theta|=-2,
dx=0,        d(zeta)=x^d,      d(theta)=x zeta-zeta x.      (4)
```

Here the double angle brackets denote the completed free algebra appropriate
to the continuous Koszul dual. Consequently

```text
H(Q) ~= B[eta],                 |eta|=-2,                   (5)
```

as a graded algebra. In particular, for

```text
Gamma=fAf,       U=pAf,       V=fAp,
```

the entire positive bridge-Tor sequence is fixed:

```text
Tor_(2r-1)^Gamma(U,V) ~= B,       r>=1,
Tor_(2r)^Gamma(U,V) = 0,          r>=1,                    (6)
```

with the regular `B`-bimodule structure in the nonzero degrees.

Thus the unique `d_4` in claim 39 is multiplication by the degree-four
periodicity class over `B`. Its repetitions are Yoneda splices, represented
by separated resolution or bar slots. They are not ordinary powers of the
radical bridge matrix from claim 38. The minimal finite-dimensional problem
is therefore exactly whether an Artinian complementary corner can realize
the Pagoda `A_infinity` normal form and its alternating bridge-Tor packet.

## The transgression and edge map determine the Yoneda algebra

Claim 39 gives the change-of-rings spectral sequence

```text
E_2^(p,q)=Ext_B^p(Tor_q^A(B,S),S) => Ext_A^(p+q)(S,S),
```

with only rows `q=0,3`. Both rows are copies of `Ext_B^*(S,S)`. Let `tau`
generate `E_4^(0,3)` and put

```text
kappa=d_4(tau) in Ext_B^4(S,S).
```

This spectral sequence is naturally a module over `Ext_B^*(S,S)`, and its
differentials respect that action. Hence, for every homogeneous
`alpha in Ext_B^*(S,S)`,

```text
d_4(alpha tau)=+/- alpha kappa.                           (7)
```

Claim 39 says that all these maps are isomorphisms. Thus `kappa` is nonzero,
the upper row dies, and the lower row at `E_infinity` is

```text
Ext_B^*(S,S)/(kappa).                                    (8)
```

Only one filtration piece remains in each total degree. The row-zero edge
map is the restriction algebra homomorphism

```text
Ext_B^*(S,S) -> Ext_A^*(S,S).
```

It is therefore surjective with kernel `(kappa)`, rather than merely giving
an associated graded vector-space identification. Thus (8) is the ordinary
Yoneda algebra of `S` over `A`.

The standard two-periodic resolution of the residue of `B` gives, in
characteristic zero,

```text
Ext_B^*(S,S) ~= k[u],                         d=2,
Ext_B^*(S,S) ~= Lambda(u) tensor k[v],        d>2,
```

with `|u|=1` and `|v|=2`. The degree-four space is one-dimensional. Hence
`kappa` is a nonzero multiple of `u^4` when `d=2`, and of `v^2` when
`d>2`. Equation (2) follows.

This also identifies what the all-degree transgression is doing. The map in
column `p` is multiplication by the same class `kappa`; passing farther
along the periodic resolution uses the Yoneda powers `kappa^r`. Those powers
splice distinct four-step extensions. No comparison made so far identifies
them with powers of the single reverse-composite matrix `(v_i u_j)` in the
corner `Gamma`; claim 38's Bockstein example shows that such an
identification cannot be inferred from the first factorization alone.

## Degree classification of the continuous Koszul dual

Choose the basis

```text
u in H^1(E),       v in H^2(E),       w=uv in H^3(E).
```

The continuous Koszul dual of a strictly unital minimal model on this
four-dimensional graded space is the completed free algebra on the shifted
duals

```text
x=u^*,       zeta=v^*,       theta=w^*,
|x|=0,       |zeta|=-1,      |theta|=-2.
```

Its differential is a continuous derivation of degree one with no linear
part. Degree alone therefore forces

```text
dx=0,
d(zeta)=F(x),
d(theta)=sum_(i,j>=0) c_(ij) x^i zeta x^j,               (9)
```

where `F lies in x^2 k[[x]]`. There are no omitted terms: a degree-zero word
uses only `x`, while a degree-minus-one word contains exactly one `zeta` and
no `theta`.

Booth's Koszul-duality theorem identifies this continuous dual with `Q`.
In particular,

```text
H^0(Q) ~= k[[x]]/(F) ~= k[z]/(z^d).                      (10)
```

Thus the `x`-adic order of `F` is exactly `d`. Write

```text
F(x)=x^d h(x),              h(0)!=0.
```

Because the field is algebraically closed of characteristic zero, the unit
`h` has a formal `d`-th root. The continuous coordinate change
`x -> x h(x)^(1/d)` normalizes

```text
F(x)=x^d.                                                  (11)
```

Encode the last series of (9) by

```text
g(X,Y)=sum c_(ij) X^i Y^j.
```

The nonzero ordinary products `uv=w` and `vu=w`, with the suspension signs
in the bar dual, say that the linear part of `g` is a nonzero multiple of
`X-Y`. On the other hand, applying `d` once more in (9) gives

```text
0=d^2(theta)=F(x) g(x,x).
```

Since `k[[x]]` is a domain and `F!=0`, one has `g(x,x)=0`. The kernel of the
evaluation map

```text
k[[X,Y]] -> k[[x]],        X,Y |-> x,
```

is `(X-Y)`. Hence

```text
g(X,Y)=(X-Y)q(X,Y)                                      (12)
```

for a unit `q`. Replacing `theta` by the convergent triangular coordinate

```text
q(L_x,R_x)^(-1)(theta)
```

normalizes (12) to `d(theta)=x zeta-zeta x`. This proves (4). Notice that
all possible higher products were present in the two series `F` and `g`;
the coordinate changes have therefore classified the full minimal
`A_infinity` structure, not only its ordinary multiplication. Dualizing the
normal form gives (3).

## Cohomology and bridge Tor

Booth computes exactly the dga in (4) for the `d`-Pagoda. The quotient by
`theta` and `d(theta)` is a quasi-isomorphism and becomes

```text
k[[x]]<zeta>/(x zeta-zeta x),       d(zeta)=x^d.
```

Its even cohomology is one copy of `k[[x]]/(x^d)` in every nonpositive even
degree, generated periodically by `eta=zeta^2`, and its odd cohomology
vanishes. This is (5). The same computation, including the explicit
Pagoda dga and its cohomology, appears in Booth, *The Derived Contraction
Algebra*, arXiv:1911.09626, `thesis.tex` lines 3366--3410. The general
Koszul-dual identification used above is at lines 2015--2035.

Finally Booth's derived-quotient triangle, already audited in claim 26,
gives

```text
H^(-n)(Q) ~= Tor_(n-1)^Gamma(U,V)        for n>=2.        (13)
```

Substituting (5) in (13) yields (6), including the `B`-bimodule structure.

## Boundary exposed

This calculation removes two apparent freedoms from the minimal vector.
The `d_4` cannot vary independently from column to column, and an arbitrary
proper four-dimensional `A_infinity` algebra does not remain: both the
self-Ext algebra and its higher products are forced to be the Pagoda ones.

There is still no contradiction. Booth's Pagoda NCCR realizes precisely
this normal form over a ring that is not finite-dimensional over the field.
Moreover the alternating sequence `B,0,B,0,...` is compatible with
periodic resolutions over finite-dimensional algebras in general. A closing
argument must use the strict finite-dimensional Morita-context realization,
for example by coupling (6) to the two finite final-tail coresolutions or to
claim 27's degreewise augmentation nilpotence.

## Canonical implications

- The minimal bounded self-Ext vector determines the ordinary Yoneda algebra
  and the complete local `A_infinity` structure.
- Every hypothetical finite-dimensional realization of that vector has the
  same derived quotient, up to quasi-isomorphism, as the Pagoda model.
- Its positive bridge Tor is exactly `B` in odd degrees and zero in even
  degrees.
- Repeated `d_4` cancellation is Yoneda splicing, not an ordinary nilpotent
  bridge-matrix power.
