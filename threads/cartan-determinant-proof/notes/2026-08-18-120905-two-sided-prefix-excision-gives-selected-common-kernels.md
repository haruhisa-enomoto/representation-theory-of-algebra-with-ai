# Two-sided prefix excision gives selected common kernels

Date: 2026-08-18T12:09:05+09:00

Agent: codex; the two-sided tensor argument and stress tests were supplied by
internal agent `minimal_cobar` and independently audited by lead codex

## Status

The prefix-excision theorem and its rank-two selected common-kernel corollary
are proved/agent.  They solve the precise local-to-global obstruction left by
Claim 43 for the twisting entries occurring in the two chosen minimal flags.
They do not prove determinant positivity in global dimension at least four.

## 1. Two-sided prefix excision

Let `E` be a proper strictly unital augmented minimal positive `A_infinity`
algebra over `S=k^n`, with `E^q=0` for `q>D`, and suppose Claim 39's finite
unshifted resolutions exist.  Fix a right and a left augmentation-simple
resolution

```text
R -> S_a,                         L -> S_d.
```

The left resolution is the right resolution over `E^op`.  Their finite
Yoneda-reduced twisted tensor has one corner `e_iEe_j` for every cell pair:

```text
K=R twisted_tensor_E L.                                  (1)
```

A differential component crossing `r` right twists and `s` left twists is

```text
m_(r+s+1)(delta^R,...,delta^R,z,delta^L,...,delta^L).
```

Choose compatible strict semifree prefix submodules `R^-<=R`, `L^-<=L` and
put

```text
X=R^- twisted_tensor_E L,
Y=R twisted_tensor_E L^-,
I=R^- twisted_tensor_E L^-,
F=X+Y,
Q=K/F ~= (R/R^-) twisted_tensor_E (L/L^-).            (2)
```

Every mixed higher operation weakly decreases both cell coordinates.  Hence
the two prefix strips and their intersection are honest subcomplexes, and

```text
0 -> I -> X direct_sum Y -> F -> 0,
0 -> F -> K -> Q -> 0                                (3)
```

are short exact sequences.

All prefixes are finite semifree and therefore homotopically flat.  Tensoring
one full resolution with the opposite prefix, or both full resolutions with
each other, reduces to tensoring an unshifted prefix with an augmentation
simple.  Positive twisting entries then act by zero and every remaining cell
has degree zero.  Consequently

```text
H^q(X)=H^q(Y)=H^q(K)=0              for q!=0.          (4)
```

The two long exact sequences in (3) now give, for every `q>0`,

```text
H^q(Q) ~= H^(q+1)(F) ~= H^(q+2)(I).                  (5)
```

Every cell pair of `I` is an unshifted corner of `E`, so `I^j=0` for `j>D`.
If `D>=2`, every terminal rectangle is therefore exact in its top two
degrees:

```text
H^q(Q)=0                              for q>=D-1.      (6)
```

If `D>=3`, the next degree is the exact stopping point:

```text
H^(D-2)(Q) ~= H^D(R^- twisted_tensor_E L^-).          (7)
```

This double-prefix top cohomology need not vanish by the same argument.

## 2. The selected rank-two associativity complex

Now let `E` be the Yoneda algebra of a split-basic rank-two algebra of finite
global dimension `D>=2` and write its one-corner top as

```text
E^D=e_aE^De_d=T.
```

Cut the right resolution before its last cell of type `a` and the left
resolution before its last cell of type `d`.  If `b,c` are the other row and
column vertices, strong no-loop makes the two terminal stars have only direct
twists

```text
alpha_p in e_aE^1e_b,                p=1,...,r,
beta_l in e_cE^1e_d,                 l=1,...,s.
```

Define the selected edge and corner spaces

```text
U=direct_sum_p e_bE^(D-1)e_d,
V=direct_sum_l e_aE^(D-1)e_c,
W=direct_sum_(p,l) e_bE^(D-2)e_c.                    (8)
```

The degree-`D-1` differential of the terminal rectangle is

```text
d_0:U direct_sum V -> T,
d_0((u_p),(v_l))
 =sum_p m_2(alpha_p,u_p)-sum_l m_2(v_l,beta_l).       (9)
```

Its edge projection one degree earlier is

```text
d_1:W -> U direct_sum V,
(d_1z)_p=sum_l +/-m_2(z_(p,l),beta_l),
(d_1z)_l=sum_p +/-m_2(alpha_p,z_(p,l)).              (10)
```

There may also be a direct root component involving
`m_3(alpha_p,z_(p,l),beta_l)`, but it does not alter (10).

Claim 43 makes either summand of (9) surjective, so `d_0` is surjective.
Associativity gives `d_0d_1=0`.  Conversely, place an element of `ker d_0`
in the two edge summands of `Q^(D-1)`.  Equation (6) makes it a boundary.
Only a corner cell can contribute to the edge projection of such a boundary,
so it lies in `im d_1`.  Therefore

```text
W --d_1--> U direct_sum V --d_0--> T -> 0            (11)
```

is exact at its last two terms.

Writing `d_1=(rho,lambda)` and `d_0=L-R`, exactness gives the common-kernel
identities

```text
ker L=rho(ker lambda),
ker R=lambda(ker rho).                               (12)
```

More generally, any selected lifts with `L(u)=R(v)` have a common
predecessor `z` with `rho(z)=u`, `lambda(z)=v`.  The numerical shadow is

```text
r dim(e_bE^(D-1)e_d)+s dim(e_aE^(D-1)e_c)-dim T
 <=r s dim(e_bE^(D-2)e_c).                          (13)
```

## 3. Exact scope of the advance

The tuples `(alpha_p)` and `(beta_l)` need not span the full degree-one
corners.  This already fails for Happel's rank-two global-dimension-three
algebra.  In its right resolution rooted at vertex `2`, the last type-`2`
cell receives only one terminal coefficient although
`dim e_2E^1e_1=2`; compatible reordering or triangular basis change cannot
make that one-dimensional span universal.  The selected complex is still
the exact square

```text
k -> k direct_sum k -> k,
```

and the larger universal associativity complex happens to be exact for a
separate reason.  Thus terminal spanning is false and cannot upgrade (11)
formally to the universal arrow-space complex.

The pure-`m_3` Nakayama model supplies the other guard: a bar-length
filtration may acquire its exactness only on a later page.  Degree-zero
abutment does not imply `m_2`-page exactness or a flag-preserving binary
diagonal.

The new theorem is nevertheless strictly stronger than the former local
identity.  The determinant-negative formal model of Claim 42 has surjective
top products but zero predecessor map; (11) proves that its two local terminal
stars cannot occur simultaneously inside full exact right and left flags.

The next noncircular options are:

1. use the actual rank and image identities (11)--(12), rather than only
   dimensions, to propagate a determinant-facing restriction; or
2. control the double-prefix top group in (7) by genuinely new global data.

Iterating prefix excision without such input merely renames the remaining
cohomology and is not progress.

## Canonical implications

- The selected common-kernel theorem sought after Claim 43 is proved.
- Universal terminal spanning is refuted by an actual algebra, so the next
  proof cannot replace selected twist tuples by all degree-one arrows.
- The proof-side frontier is the actual rank of the selected predecessor map,
  with double-prefix top cohomology as the precise obstruction one degree
  lower.
