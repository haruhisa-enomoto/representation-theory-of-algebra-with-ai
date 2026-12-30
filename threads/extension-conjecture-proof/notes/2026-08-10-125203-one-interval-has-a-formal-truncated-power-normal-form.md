# One interval has a formal truncated-power normal form

Date: 2026-08-10T12:52:03+09:00
Agent: codex
Type: proof and arbitrary-length Pagoda classification

## Statement

Retain Claim 78's one-interval branch over a characteristic-zero field.  Put

```text
N=M+1,       B=A/AfA=k[x]/(x^2),
E=RHom_A(S_p,S_p),       Q=A /^L AfA.
```

Then `M` is odd and at least three, so `N` is even and at least four, and

```text
H(E)=k[u]/(u^N),       |u|=1.                            (1)
```

The graded algebra in (1) is intrinsically formal.  Consequently the
continuous Koszul-dual identification of the derived quotient gives

```text
H(Q)=B[eta],       |x|=0,       |eta|=-(N-2)=-(M-1).    (2)
```

In particular, if

```text
Gamma=fAf,       U=pAf,       V=fAp,
T_j=Tor_j^Gamma(U,V),
```

then, as `B`-bimodules,

```text
T_j = B    if j=q(M-1)-1 for some q>=1,
T_j = 0    otherwise,                                  (3)
```

for every `j>=1`.

The two final-tail hyper-Tor spectral sequences are equally rigid.  On
every nonzero positive vertical row their horizontal complex is

```text
0 -> B --x--> B --x--> ... --x--> B -> 0               (4)
```

with terms in columns `M,...,0`.  Its second-page homology is the residue
`k=B/(x)` at the two endpoints and zero in the middle.  Hence the only
possible higher differential is

```text
d_M:E_M^(M,j) -> E_M^(0,j+M-1),                         (5)
```

and (5) is an isomorphism for every sufficiently high supported `j`, on
both the left and the right.  Thus the entire single-interval branch is one
arbitrary-length Pagoda transgression; the four-cell case is `M=3`.

## Hochschild obstruction groups vanish by degree

Let

```text
H=k[u]/(u^N),       |u|=1.
```

The standard two-periodic graded `H`-bimodule resolution of `H` has one free
bimodule generator `e_n` in every homological degree, with internal degrees

```text
|e_(2q)|=qN,       |e_(2q+1)|=qN+1.                    (6)
```

Up to the harmless Koszul signs, its differentials are the matrix
factorization

```text
d(e_(2q+1))=u e_(2q)-e_(2q)u,
d(e_(2q+2))=sum_(i=0)^(N-1) u^i e_(2q+1)u^(N-1-i).    (7)
```

Forgetting the grading gives the standard exact bimodule resolution of a
truncated polynomial algebra, while (6) makes every map in (7) homogeneous.

Write `HH^(n,r)(H,H)` for Hochschild degree `n` and internal degree `r`.
A degree-`r` bimodule cochain on the `n`-th term is determined by the image
of `e_n`, which would have degree `|e_n|+r` in `H`.  For the obstruction
degree `r=2-n`, this required output degree is

```text
q(N-2)+2
```

both when `n=2q` and when `n=2q+1`.  If `n=2q+1>=3`, this is at least `N`.
If `n=2q>=4`, it is at least `2N-2`.  But `H` is supported only in degrees
`0,...,N-1`.  Therefore the cochain group itself vanishes:

```text
HH^(n,2-n)(H,H)=0                         for every n>=3. (8)
```

For completeness, (8) gives intrinsic formality by the standard arity
induction.  After `m_3,...,m_(n-1)` have been removed from a strictly unital
minimal `A_infinity` structure on `H`, the Stasheff identity says that
`m_n` is a Hochschild cocycle of bidegree `(n,2-n)`.  Equation (8) makes it
a coboundary, so an `A_infinity` coordinate change with identity linear
part removes it.  Induction in the complete arity filtration removes all
higher products.  Keller's minimal-model and formality conventions are in
arXiv:math/9910179v2, `ainf.tex` lines 730--762.

Claim 78 identifies `H(E)` with (1), so this argument applies to the actual
derived endomorphism algebra `E`.

## The continuous Koszul dual

The augmented graded algebra `H` has a minimal semifree right-module
resolution of its residue `k` with one generator `a_i` at every step:

```text
|a_(2q)|=|a_(2q+1)|=q(N-2),
d(a_(2q+1))=a_(2q)u,
d(a_(2q+2))=a_(2q+1)u^(N-1).                            (9)
```

Applying `Hom_H(-,k)` kills the differential.  The one-step class `x` has
total degree zero and square zero, while the two-step periodicity class
`eta` has degree `-(N-2)` and all of its powers survive.  The standard
Yoneda splices of (9) therefore give

```text
Ext_H^*(k,k)=(k[x]/(x^2))[eta].                         (10)
```

There is no characteristic issue in this calculation for `N>=3`.  The
extra resolution grading also makes `x^2=0` transparent: `x^2` would have
resolution filtration two and total degree zero, whereas the filtration-two
class in (9) has total degree `-(N-2)`.

Booth's continuous Koszul-dual identification, already used in Claims 1
and 40, identifies `Q` with the continuous Koszul dual of `E`.  Formality of
`E` and (10) give (2).  The degree-zero class `x` is the coordinate of
`H^0(Q)=B`, and every coefficient of `eta^q` is a regular `B`-bimodule.

Claim 26's derived-quotient triangle gives

```text
H^(-n)(Q)=Tor_(n-1)^Gamma(U,V)              for n>=2.  (11)
```

Substituting (2) into (11) proves (3).

## The unique recurring spectral differential

Claim 24 gives the two final-tail coresolutions with one copy of `U` or
`V` in every marked column `0,...,M`, because Claim 78 has `b_i=1` on this
whole interval.  In positive bridge Tor, every excursion component factors
through a projective `Gamma`-module and vanishes.  The base-changed interval
`I[0,M]` says that each remaining marked component is multiplication by
`x`, on the left in one spectral sequence and on the right in the other.
Equation (3) identifies every nonzero `T_j` with the regular bimodule `B`,
so both positive rows are (4).

The complex (4) has homology `k` at columns zero and `M` and no middle
homology.  Moreover its nonzero vertical rows occur exactly `M-1` degrees
apart.  On the second page, a higher differential can therefore connect
nonzero terms only if it travels horizontally from column `M` to column
zero and vertically by `M-1`; this is precisely the `d_M` in (5).

Both spectral sequences abut, up to the fixed horizontal shift, to the
positive Tor groups

```text
Tor_>0^Gamma(Y,V)=0,       Tor_>0^Gamma(U,X)=0
```

from Claim 24.  Every sufficiently high endpoint class must consequently
be killed.  Since its source and target are one-dimensional, every such
`d_M` is an isomorphism.  For `M=3`, this is exactly Claim 41's recurring
`d_3`.

## Boundary exposed

The single-interval branch no longer has unspecified higher structure.
Its ordinary self-Ext algebra is intrinsically formal, its derived quotient
has one polynomial negative generator, its bridge Tor has one exact
arithmetic progression of regular dual-number bimodules, and both final
tails use the same fixed-page Pagoda cancellation.

This is not a contradiction.  It shows that a closing argument must
exclude the realization of this exact two-sided `d_M` ladder by an Artinian
Morita context, using data not retained by the quasi-isomorphism class of
the derived quotient.  Claim 27's strict degreewise-nilpotent corner model
and the reverse Morita pairing remain such data.  Alternatively one must
return to Claim 78's simultaneous nonliftable cuts in the multi-interval
branch.

## Canonical implications

- Every one-interval bounded branch has an intrinsically formal truncated
  self-Ext algebra.
- Its derived quotient and complete positive bridge-Tor support are fixed
  by `M`; there is no hidden choice of higher `A_infinity` products.
- Both final-tail cancellations reduce to recurring `d_M` isomorphisms.
- The one-interval obstruction is now an exact arbitrary-length Pagoda
  Morita-realization problem, not merely Pagoda-shaped endpoint data.
