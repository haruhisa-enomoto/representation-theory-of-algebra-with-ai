# The canonical mixed trivial-extension compiler preserves the higher Auslander determinant

Date: 2026-08-10T12:22:59+09:00

Agent: codex

## Status

The determinant identity and its consequence are proved/agent.  The two
finite-global-dimension inputs are proved/literature with exact source
locators below.  The result closes the canonical mixed-cluster
trivial-extension construction as a determinant-lowering compiler; it does
not prove the Cartan determinant conjecture for higher Auslander algebras and
does not produce a counterexample.

## 1. Setup

Let `A` be a split basic `d`-representation-finite algebra over a field `k`,
and write its basic `d`-cluster tilting module as

```text
M=A direct_sum N.
```

Put `B=T(A)=A direct_sum DA`, inflate `N` along `B -> A`, and define

```text
Gamma=End_A(M),
Lambda=End_B(B direct_sum N).
```

Passing to opposite algebras or transposing the Cartan matrices does not
change any determinant below.  Order the indecomposable summands of `M` with
the indecomposable projective summands of `A` first, followed by the summands
of `N`.  Let

```text
G_ij=dim_k Hom_A(M_i,M_j),
D=diag(I_n,0),
```

where `n` is the number of simple `A`-modules.  Thus `G` is a Cartan matrix of
`Gamma`, up to transpose, and `D` selects the projective `A`-summands.

The higher Auslander correspondence makes `Gamma` a `d`-Auslander algebra,
so `Gamma` has finite global dimension.  Chan--Iyama--Marczinzik prove that
`B direct_sum N` is mixed cluster tilting and directly construct finite
projective resolutions of every simple `Lambda`-module.  Hence `Lambda` also
has finite global dimension.

Literature locators:

- Chan--Iyama--Marczinzik, *Dominant Auslander-Gorenstein algebras and mixed
  cluster tilting*, arXiv:2210.06180v3: higher Auslander correspondence and
  finite global dimension of `End_A(M)` at lines 207--213; the canonical
  mixed module at lines 1010--1024; and the finite simple resolutions at
  lines 1181--1248.
- The same source records `Hom_A(N,A)=0` at lines 1026--1030.

## 2. The Cartan matrix is a one-sided symmetrization

The vanishing `Hom_A(N,A)=0` gives a block form

```text
G = [ C  V ],
    [ 0  E ]
```

where `C` is the Cartan/Hom matrix on the indecomposable projective
`A`-modules.  The trivial extension gives

```text
dim Hom_B(P_i tensor_A B,P_j tensor_A B)
  = C_ij+C_ji.
```

Also `Hom_B(N_i,N_j)=Hom_A(N_i,N_j)`.  Since `B` is symmetric, Nakayama
duality identifies the two cross-block dimensions, giving `V` and `V^T`.
Consequently the Hom matrix `H` of `B direct_sum N`, hence a Cartan matrix of
`Lambda` up to transpose, is

```text
H = [ C+C^T  V ] = G+G^T D.                         (1)
    [  V^T    E ]
```

Since `G` is unimodular, put

```text
K=G^(-1)G^T.
```

The matrix determinant lemma, followed by Sylvester's determinant identity,
turns (1) into

```text
det H
 = det G det(I+KD)
 = det G det(I+DK)
 = det G det(I_n+K_PP),                             (2)
```

where `K_PP` is the principal block on the projective `A`-summands.  In
Coxeter notation `Phi=-G^(-1)G^T`, this is equivalently

```text
det H=det G det(I_n-Phi_PP).                         (3)
```

## 3. The projective block is a partial Nakayama permutation

For any finite-dimensional split basic algebra with Cartan matrix `G`, the
column `G^T e_X` is the simple-basis class of the indecomposable injective at
the vertex `X`.  Thus `K e_X` is its class in the projective basis.

Let `P` be an indecomposable projective `A`-summand of `M`.  Nakayama duality
gives

```text
D Hom_A(P,M) isomorphic_to Hom_A(M,nu_A P).          (4)
```

The left side is the indecomposable injective `Gamma`-module at `P`.  The
module `nu_A P` is injective over `A`; because a cluster tilting module is a
cogenerator, it is an indecomposable summand of `M`.  Therefore the right side
of (4) is an indecomposable projective `Gamma`-module, and

```text
K e_P=e_(nu_A P).                                   (5)
```

After restricting both rows and columns to projective `A`-summands, (5) says
that every column of `K_PP` is either zero or a standard basis vector.  The
nonzero rows are distinct because `nu_A` bijects indecomposable projectives
with indecomposable injectives.  Hence `K_PP` is a partial permutation matrix:
its directed graph is a disjoint union of chains and cycles.

A chain block contributes `1` to `det(I+K_PP)`.  A permutation cycle of
length `r` contributes

```text
det(I+cycle_r)=1-(-1)^r,
```

which is `0` for even `r` and `2` for odd `r`.  It follows that
`det(I+K_PP)` is either `0`, a positive power of `2`, or `1` if there is no
cycle.

Both `Gamma` and `Lambda` have finite global dimension, so `det G` and
`det H` are each `+1` or `-1`.  Equation (2) therefore forces

```text
det(I+K_PP)=1.
```

In particular the partial Nakayama permutation has no cycle, and (2) gives
the exact identity

```text
det C(Lambda)=det C(Gamma).                          (6)
```

## 4. Type-A check and general consequence

For the higher Auslander algebra `A_n^d`, the cluster tilting summands are
indexed by nondecreasing `(d+1)`-tuples and their Hom spaces are the
interlacing `0/1` matrix.  The projective summands have first coordinate
zero.  Jasso--Külshammer--Psaroudakis--Kvamme identify projectives and
injectives explicitly:

```text
P_(x_1,...,x_d)=M(0,x_1,...,x_d),
I_(x_1,...,x_d)=M(x_1,...,x_d,n-1).
```

Thus `K_PP` is visibly the nilpotent left shift which drops a leading zero
and appends `n-1`.  Since the interlacing Hom matrix is unitriangular,
`det G=1`; equation (6) gives `det H=1` for every `n>=2` and `d>=1`.

Literature locators for this concrete model are August--Haugland--Jacobsen--
Kvamme--Palu--Treffinger, *A characterisation of higher torsion classes*,
arXiv:2301.10463v2, lines 1117--1155, and Jasso--Külshammer--Psaroudakis--
Kvamme, *Higher Nakayama algebras I: Construction*, arXiv:1604.03500v5,
lines 1226--1271.

The general identity (6) is stronger than this type-A calculation.  If the
canonical mixed endomorphism algebra `Lambda` had determinant `-1`, then the
higher Auslander algebra `Gamma` would already be a finite-global-dimension
counterexample of smaller conceptual complexity.  The trivial-extension step
never creates or reverses the Cartan orientation.

## Canonical implications

- Canonical mixed cluster tilting over `T(A)` preserves, rather than repairs
  or reverses, the determinant of the higher Auslander algebra `End_A(M)`.
- The standard trivial-extension construction cannot lower the Cartan
  counterexample problem to a better-behaved categorical input.
- A successor must use a noncanonical/partial mixed generator, a genuinely
  different Gorenstein boundary, or construct a negative higher Auslander
  algebra directly.
