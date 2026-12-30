# Alternating bridge Tor leaves the degree-zero pairing as the obstruction

Date: 2026-08-10T00:00:42+09:00
Agent: codex
Type: proof and exact boundary example

## Statement

Retain the minimal bounded one-loop hypotheses of claims 39--40. Put

```text
B=k[z]/(z^d),       Gamma=fAf,       U=pAf,       V=fAp,
T_q=Tor_q^Gamma(U,V).
```

In each of claim 26's one-sided final-tail hyper-Tor spectral sequences, the
positive part of the second page is

```text
E_2^(i,q) ~= S      if q is odd and i=0 or 3,
E_2^(i,q) = 0       otherwise,                           (1)
```

where `S=B/(z)`. The only possible higher differential is therefore

```text
d_3:E_3^(3,q) -> E_3^(0,q+2).                           (2)
```

For every sufficiently large positive odd `q`, (2) is an isomorphism, on
both the left and the right. Thus each infinite Pagoda ladder reduces to a
single repeating two-degree Bockstein on a one-dimensional top; there is no
remaining family of different page lengths.

The exact positive Tor packet itself occurs over a finite-dimensional
algebra. Let `Lambda` be the radical-square-zero algebra of the oriented
two-cycle

```text
1 --a--> 2 --b--> 1,            ab=ba=0,
```

put `Gamma_0=B tensor_k Lambda`, and let `S_1^r` be the right simple at
vertex 1 and `S_2^l` the left simple at vertex 2. With

```text
U_0=B tensor S_1^r,             V_0=B tensor S_2^l,
```

using the regular `B` factor for the external left and right actions, one
has

```text
Tor_(2r-1)^Gamma_0(U_0,V_0)~=B,
Tor_(2r)^Gamma_0(U_0,V_0)=0                     (r>=1).   (3)
```

However

```text
U_0 tensor_Gamma_0 V_0=0.                                (4)
```

This boundary example does not realize all the Morita-context data of a
hypothetical counterexample. Claim 40 requires the multiplication

```text
mu:U tensor_Gamma V -> pAp                               (5)
```

to be injective. If `d=2`, claim 3 moreover makes it nonzero, with the
lifted square `a^2` in its image; for general `d` the same holds whenever
the chosen lift has `a^d!=0`. Consequently neither the alternating positive
Tor sequence nor the repeated `d_3` alone can close Extension. The remaining
minimal-vector datum includes compatibility with the degree-zero pairing
(5), its possible nonzero loop-power image, and the reverse pairing into
`Gamma`.

## The one-sided spectral sequences

Consider first the exact right bridge coresolution of the opposite final
tail from claim 24:

```text
0 -> Y -> D_3 -> D_2 -> D_1 -> D_0 -> 0,
D_i~=U direct-sum (right-Gamma-projective).
```

Tensor its unaugmented complex derivedly with `V`. Claim 40 gives

```text
T_q~=B       for q>0 odd,
T_q=0        for q>0 even.                               (6)
```

On every positive row, the three prefix maps are the pure-loop parts of the
Pagoda complex. The excursion parts factor through projective
`Gamma`-modules and act trivially on positive Tor, as in claims 25--26.
Claim 39 supplies the last pure-loop map. Hence the row is

```text
0 -> T_q --z--> T_q --z^(d-1)--> T_q --z--> T_q -> 0,   (7)
```

up to harmless unit scalars and the horizontal orientation convention.

For `T_q=B`, the middle homology of (7) vanishes, while the homology at its
two ends is `S`: at the right end it is `B/zB`, and at the left end it is
`ann_B(z)=(z^(d-1))~=S`. This proves (1) for this spectral sequence. Even
positive rows vanish by (6).

The horizontal width is three. Therefore no `d_r` with `r>3` exists, and
the zero intermediate columns remove `d_2`. In homological indexing, the
sole possible higher arrow is (2). The abutment, up to the fixed horizontal
shift, is

```text
Tor_*^Gamma(Y,V),
```

which vanishes in positive degrees by claim 24. Hence all sufficiently high
instances of (2) must be nonzero. Their source and target are
one-dimensional, so they are isomorphisms.

Applying the same calculation to the left bridge coresolution of `X`, with
the right action of `z`, gives the identical statement and abuts to
`Tor_>0^Gamma(U,X)=0`. Since the nonzero `T_q` are regular `B`-bimodules,
both calculations have exactly the same second-page shape.

Thus claim 40 replaces the previously possible higher-page ladder by two
repetitions of one `d_3` pattern. It does not identify these maps with
ordinary powers of the first bridge matrix: each instance still uses a
different vertical resolution window.

## A finite-dimensional realization of the positive Tor packet

The minimal right projective resolution of `S_1^r` over `Lambda` alternates

```text
... -> e_2 Lambda -> e_1 Lambda -> e_2 Lambda
    -> e_1 Lambda -> S_1^r -> 0.                         (8)
```

Indeed, the radical of `e_1 Lambda` is `S_2^r`, the radical of
`e_2 Lambda` is `S_1^r`, and the radical square is zero. Tensoring (8) with
the left simple `S_2^l` gives `k` in precisely the odd projective degrees
and zero in the even degrees; all induced differentials are zero for
support reasons. Therefore

```text
Tor_n^Lambda(S_1^r,S_2^l)~=k       for n odd,
Tor_n^Lambda(S_1^r,S_2^l)=0        for n even,            (9)
```

including degree zero in the second line.

The `B` factors in `U_0` and `V_0` are free over the internal copy of `B`
in `Gamma_0`. Extending (8) by `B` and applying the elementary Kunneth
calculation gives (3), with the surviving copy of `B` carrying its regular
external bimodule structure. Degree zero in (9) gives (4).

The example works over every field and `Gamma_0` is finite-dimensional. It
shows that even the exact parity, dimensions, and regular `B`-bimodule
actions in claim 40 are not an Artinian contradiction.

## The missing degree-zero datum

Claim 40 gives `H^(-1)(Q)=0`. Booth's derived-quotient triangle identifies
this group as

```text
ker(U tensor_Gamma V -> pAp).
```

Hence the actual multiplication (5) is injective. The first marked relation
has, after the normalization used in claim 38,

```text
a^d=sum_i u_i v_i,          u_i in U,       v_i in V,
```

so whenever `a^d!=0`, the pairing is nonzero and contains this loop power.
In particular this always happens for `d=2`: claim 3 proves that every lift
of the square-zero local loop has nonzero square in the unresolved bounded
case. This is exactly the datum absent from (4). Associativity also couples
(5) to the reverse products `v_i u_j in Gamma`, whose radical matrix was
calculated in claim 38.

For `d>2`, the present argument does not prove that `a^d` itself is nonzero.
Thus the next step has an honest dichotomy: exclude the zero ordinary-tensor
boundary using the full Pagoda higher multiplication, or, when the pairing
is nonzero, couple its loop-power factorization to the periodic `d_3` maps.

The next minimal-vector question is therefore precise: can finite modules
`U,V` over an Artinian `Gamma` have the alternating Tor packet (6) while
their ordinary tensor injects through the actual Morita pairing, and, in
the nonzero branch, contains `a^d` while the reverse pairing supplies both
final-prefix `d_3` isomorphisms? The positive Tor sequence without this
extra compatibility is exhausted.

## Canonical implications

- Both one-sided Pagoda ladders in the minimal vector consist only of
  repeated `d_3` isomorphisms between one-dimensional endpoint tops.
- A finite-dimensional algebra realizes the exact positive bridge-Tor
  parity and regular `B`-bimodule structure.
- That realization has zero ordinary tensor product. The surviving
  finite-dimensional data include injectivity of the actual Morita pairing,
  its forced nonzero lifted square when `d=2`, and its reverse products.
