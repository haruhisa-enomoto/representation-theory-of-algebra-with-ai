# Strict linear Cherednik lowering and its universal kernel

Date: 2026-10-19T16:40:06+09:00
Agent: /root

Status: `proved/agent`, with exact rational computations described below.
This constructing-agent argument is not independently audited or
owner-checked. It constructs a strict two-term complex on the coefficient
representations. It does not construct an ordinary finite-dimensional
bimodule or improve the established counterexample dimension 336.

## A strict action on three copies

Work in characteristic zero. Let R be the homogeneous algebra generated
by x,y,c,h,sigma, with sigma²=1, sigma anticommuting with x,y and
commuting with c,h, the latter two central, and

```text
yx-xy = h²-2ch sigma.
```

The four generators x,y,c,h have degree one and sigma has degree zero.
All products in this note are ordinary algebra products or left-operator
composition. Set

```text
S_U = diag(1,-1,1),
x_U u_0=u_1, x_U u_1=u_2, x_U u_2=0,
y_U u_0=0, y_U u_1=-2u_0, y_U u_2=2u_1.
```

On U tensor R, a free right R-module of rank three, define matrices

```text
Sigma = S_U sigma,
X = x_U h + S_U x,
Y = y_U h + S_U y,
C = ((3I-S_U)/2) sigma h + S_U c - y_U x sigma + x_U y sigma.
```

Here matrices with scalar entries commute with the R coefficients;
products such as x sigma retain their displayed order. These matrices
satisfy

```text
Sigma²=I,    Sigma X=-X Sigma,    Sigma Y=-Y Sigma,
[C,X]=[C,Y]=[C,Sigma]=0,
YX-XY = h² I-2Ch Sigma.
```

Thus x->X, y->Y, c->C, h->hI, sigma->Sigma gives a strict homogeneous
R-action. Each matrix entry has the required degree. This is a strict
action even before restricting to a kernel or cokernel. Direct expansion
uses the defining relations of R. The degree-at-most-two identities are
also checked by the accompanying exact QPA computation.

Define the degree-one matrix

```text
B = C-(c-h)I.
```

Since c and h are central in R, B commutes with the strict left action.
Consequently B is an endomorphism of the resulting R-R bimodule. Its
matrix is particularly small:

```text
B = [ (1+sigma)h       2x sigma                    0       ]
    [ y sigma         -2c+(1+2sigma)h       -2x sigma    ]
    [ 0                y sigma               (1+sigma)h ].
```

## Kernel and cokernel on the finite family

Specialize h=1 and let V_m have basis v_0,...,v_(2m), with

```text
sigma v_j=(-1)^j v_j,      c v_j=(m+1/2)v_j,
x v_j=v_(j+1),
y v_j=a_j v_(j-1),        a_j=j-(2m+1)(j mod 2).
```

Out-of-range vectors are zero. Write B_m for B on U tensor V_m, with
the strict target action above. For m>=1 define, for 2<=n<=2m,

```text
d_n = 1 if n is even, and 0 if n is odd,
b_n = (n-2m-1-d_n)/2,
k_n = u_0 tensor v_n + d_n u_1 tensor v_(n-1)
      + b_n u_2 tensor v_(n-2).
```

Then B_m k_n=0. To see that these are the whole kernel, decompose
U tensor V_m by total index n=i+j. On each three-dimensional block
2<=n<=2m, the matrix in the ordered basis u_i tensor v_(n-i) is

```text
[ 1+e     -2e          0   ]
[ e a_n   -2m-2e      -2e   ],     e=(-1)^n.
[ 0       -e a_(n-1)   1+e ]
```

Its characteristic polynomial is z(z-2)(z+2m), and its kernel is the
line spanned by k_n. The two-dimensional blocks at n=1 and n=2m+1
have eigenvalues 2 and -2m. The one-dimensional endpoint blocks have
eigenvalue 2. Therefore dim ker B_m=2m-1.

Direct substitution in X and Y gives

```text
X k_n = k_(n+1),
Y k_n = [n-2-(2m-1)(n mod 2)] k_(n-1),
Sigma k_n = (-1)^n k_n,
C k_n = (m-1/2) k_n,
```

again with missing endpoints zero. Hence k_2,...,k_(2m) identify the
kernel with V_(m-1), including its central character and parity.

The three eigenvalues 0,2,-2m are distinct. More explicitly,

```text
P_m = -(B_m-2I)(B_m+2m I)/(4m)
```

is the equivariant projection onto ker B_m, with kernel im B_m. It
induces an isomorphism coker B_m -> ker B_m. For m=0, B_0=2I on U,
so both groups vanish. We have therefore constructed a strict complex

```text
U tensor V_m --B_m--> U tensor V_m
```

whose two homology modules are V_(m-1) for m>=1 and are zero for m=0.
In contrast to the smaller ambient complex in the
[polynomial lowering note](2026-10-19-152941-polynomial-cherednik-lowering.md),
no chain homotopy is needed for its target action.

## Why B is not an injective universal presentation

The following identity already holds over R:

```text
B(B-2hI)(B+(2c-h)I)=0.
```

It follows by multiplying the displayed three-by-three matrix and using
the defining relations of R. The accompanying QPA check verifies this
homogeneous degree-three identity exactly. Put

```text
K=(B-2hI)(B+(2c-h)I).
```

This matrix is nonzero. For example,

```text
K_00=(1-sigma)(h²-2ch)-2xy,
```

whose positive-parity corner is -2e_+xy, nonzero in the checked
homogeneous degree-two quotient. Thus BK=0 supplies an explicit
nonzero kernel for B on the free right module U tensor R.

Accordingly, the sequence with first map B,

```text
0 -> U tensor R -> U tensor R -> coker B -> 0,
```

is not exact. It cannot be used as a length-one projective resolution
to claim the desired two Tor groups. Keeping the strict coefficient
complex is valid; replacing it by its ordinary universal cokernel and
silently discarding its kernel is not. This obstruction concerns that
presentation, not every possible ordinary finite-dimensional realization.

## Exact computation and scope

The [checker](../../../experiments/openai-homological-counterexample-audit/check_cherednik_fusion_lowering.py)
uses QPA over Q. It imposes all paths of length four on the two-vertex
presentation of R, obtaining a 70-dimensional algebra. Because the
presentation is homogeneous, this truncation changes no component of
degree at most three. Hence vanishing of the checked expressions in
those degrees establishes the stated universal identities, not merely
identities modulo an unidentified additional low-degree relation.

The checker also constructs B_m, its QPA kernel and cokernel, and the
explicit inclusion with rows k_n, for m=0,...,6. It verifies injectivity
and intertwining for X,Y,C,Sigma. The finite checks support the encodings;
the block argument above proves the unrestricted family statement.
See the [manifest](../../../results/openai-homological-counterexample-audit/cherednik-fusion-lowering.md).

## Canonical implications

The coefficient-level lowering operation now has a strict linear model
on a larger ambient representation. The outstanding step remains an
ordinary bimodule over a finite base, with a complete Tor calculation
and total algebra dimension below 336. Universal injectivity of B is
not an available shortcut. No finitistic-dimension claim is added.
