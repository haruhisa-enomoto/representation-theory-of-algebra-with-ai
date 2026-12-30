Date: 2026-08-12T03:35:18+09:00
Agent: codex
Type: theory

# Exact root-of-unity spectrum and cyclotomic equidistribution

## Statement

For the linearly oriented algebra `A_N=k(1->...->N)`, put

```text
H_N(q)=sum_((T,F) in PT(A_N)) q^|T intersect F|=B_(N+1)(1,q).
```

Let `zeta` be a primitive `d`th root of unity, `d>=2`, and write
`[j]=[j]_zeta`.  Define

```text
lambda_j=[j][d-j] = -zeta^(-j)[j]^2       (1<=j<=d-1).
```

Then the reduced ordinary generating function

```text
F_d(t)=sum_(N>=0) H_N(zeta)t^N
```

has denominator

```text
D_d(t)=product_(j=1)^(d-1) (1-lambda_j t).          (1)
```

In particular, the recurrence order is exactly `d-1`, not just at most
`d-1`.  Equivalently,

```text
H_(N+d-1)-e_1(lambda)H_(N+d-2)+...+
  (-1)^(d-1)e_(d-1)(lambda)H_N=0.                  (2)
```

If `zeta=exp(2 pi i/d)`, then

```text
lambda_j=-zeta^(-1) (sin(pi j/d)/sin(pi/d))^2.      (3)
```

Thus every characteristic root lies on one complex ray.  The only
coincidences are `lambda_j=lambda_(d-j)`.  Consequently

```text
H_N(zeta)=sum_(1<=j<d/2) (A_j+B_j N)lambda_j^N
```

when `d` is odd, while for even `d` one adds a single term
`C lambda_(d/2)^N`.  The constants are uniquely determined by the first
`d-1` values.

The representation-theoretic formulation has Claim 1's conditionality.
The spectral and recurrence statements themselves are `proved/agent`.

## 1. The q-Gandhi transfer on a finite affine orbit

Let

```text
Delta_q f(x)=(f(1+qx)-f(x))/(1+(q-1)x),
L_q f=Delta_q(x^2f).
```

Claim 1 gives

```text
B_(N+1)(x,q)=L_q^N(1),
H_N(q)=(L_q^N1)(1).                                (4)
```

For a polynomial of degree `m`, `Delta_q` has degree at most `m-1`, with
leading coefficient multiplied by `[m]_q`.  Since `[d]_zeta=0`, the space

```text
V_d={f in C[x]:deg f<=d-2}
```

is invariant under `L_zeta`: below its top degree `L_zeta` raises degree by
one, while in degree `d-2` the would-be degree `d-1` term vanishes.

Put `x_k=[k]_zeta`.  These are distinct for `1<=k<=d-1`, so evaluation

```text
E:V_d -> C^(d-1),   f |-> (f(x_1),...,f(x_(d-1)))
```

is an isomorphism.  The affine map in `Delta_zeta` advances this orbit:

```text
1+zeta x_k=x_(k+1),
1+(zeta-1)x_k=zeta^k,
x_d=0.
```

It follows that

```text
(L_zeta f)(x_k)
 =zeta^(-k)(x_(k+1)^2f(x_(k+1))-x_k^2f(x_k)).      (5)
```

In evaluation coordinates, `L_zeta|V_d` is therefore upper bidiagonal:

```text
M_(k,k)   =-zeta^(-k)[k]^2=[k][d-k]=lambda_k,
M_(k,k+1) = zeta^(-k)[k+1]^2                       (1<=k<=d-2).
```

All superdiagonal entries are nonzero.  Formula (1) follows immediately
from `det(I-tM)`.

For the standard primitive root, the elementary identity

```text
[j]_zeta=zeta^((j-1)/2) sin(pi j/d)/sin(pi/d)
```

turns `-zeta^(-j)[j]_zeta^2` into (3).  Equality of two sine squares forces
their indices to agree up to sign modulo `d`; hence the characteristic roots
occur in the pairs `j,d-j`, with only `j=d/2` unpaired when `d` is even.

This also factors the finite Stieltjes continuant from Claim 8.  Indeed the
root-of-unity path fraction and (4) are the same rational series; its finite
continuant has degree at most `d-1`, while `det(I-tM)` is its exact reduced
denominator by the minimality argument below.

## 2. Why the order is exact

Let `v=(1,...,1)^T` and let `e_1^T` evaluate at `x_1=1`.  Then

```text
H_N(zeta)=e_1^T M^N v.                             (6)
```

Both ends of this realization are cyclic.

First, `L_zeta^r1` has degree exactly `r` for `0<=r<=d-2`: its leading
coefficient is

```text
product_(s=2)^(r+1)[s]_zeta !=0.
```

Hence `v,Mv,...,M^(d-2)v` is a basis.  Second,
`e_1^T,e_1^TM,...,e_1^TM^(d-2)` is a basis of the dual, since the last new
coordinate in row `r` is the nonzero product of the first `r`
superdiagonal entries of `M`.

If the scalar series (6) had a recurrence polynomial `P` of degree less
than `d-1`, then

```text
e_1^T M^n P(M)v=0
```

for every `n>=0`.  Dual cyclicity would give `P(M)v=0`, contradicting
cyclicity of `v`.  Thus no factor in (1) cancels, and the exact order is
`d-1`.

## 3. Quartic balance

At `zeta=i`, the denominator is

```text
D_4(t)=(1-it)^2(1-2it).
```

Using `H_0(i)=1`, `H_1(i)=2+i`, and `H_2(i)=1+6i` gives

```text
H_N(i)=i^N(2N+3+2i-2^(N+1)(1+i)).                 (7)
```

Let `c_(N,r)^(4)` count pretorsion theories whose middle has dimension
congruent to `r` modulo four, and put `T_N=H_N(1)`.  Fourier inversion gives

```text
c_(N,r)^(4)
 = (T_N+(-1)^r+2 Re(i^(-r)H_N(i)))/4.             (8)
```

A four-case check using (7), according to `N mod 4`, yields the exact
diameter

```text
max_r c_(N,r)^(4)-min_r c_(N,r)^(4)=2^(N+1)-2     (N>=1).   (9)
```

Thus the parity discrepancy is constant, the cubic discrepancy is linear
(Claim 8), and the quartic discrepancy is exactly exponential, even though
the total count is factorial-scale.

## 4. Fixed-modulus equidistribution

For fixed `d>=2`, let

```text
c_(N,r)^(d)=#{(T,F): |T intersect F|=r mod d}.
```

For every nontrivial `d`th root `xi`, apply the theorem with the exact order
of `xi`.  The repeated-root form after (3) gives

```text
H_N(xi)=O_d((N+1)rho_d^N),
rho_d=csc^2(pi/d).
```

Fourier inversion therefore gives, uniformly in `r`,

```text
c_(N,r)^(d)=T_N/d+O_d((N+1)rho_d^N).              (10)
```

Since `T_N=|G_(2N+4)|` has factorial growth, the relative discrepancy of
the `d` middle-dimension residue classes tends to zero faster than any
fixed exponential.  In this precise sense, middle dimension is
asymptotically equidistributed modulo every fixed integer, with an absolute
error governed by a finite sine-square spectrum.

## Canonical implications

- The candidate denominator in opportunity O7 is proved in all orders.
- Claim 8's recurrence bound improves from `at most d-1` to exact order
  `d-1`, with explicit characteristic roots.
- The four middle-size residue classes have exact diameter `2^(N+1)-2`.
- For every fixed modulus, the middle-size residue classes are
  factorial-scale equidistributed with exponentially bounded absolute
  discrepancy.
