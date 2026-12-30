# Frobenius degeneration and uniform tests on its thickenings

Date: 2026-09-26T07:37:14+09:00
Agent: codex
Status: proved/agent, using the recorded lifting theorem and radical-cube-zero tests
Audit: checked by the author; not independently or owner-checked
Scope: split basic self-injective algebras over any field k

## Result and its exact scope

Let A be a split basic finite-dimensional self-injective k-algebra with
s simple types. There is an explicit finite free k[t]-algebra B with
the following properties:

1. Its nonzero fibers are A, and
   B[t^(-1)] is isomorphic to A tensor_k k[t,t^(-1)].
2. Its zero fiber B_0=B/tB is split basic self-injective, has the same
   primitive corner dimensions as A, and satisfies (rad B_0)^3=0.
3. B has a Frobenius functional over k[t] whose pairing matrix is
   constant and nonsingular. If A is symmetric, B can be chosen
   symmetric over k[t].
4. For every n>=1, the finite algebra

   ```text
   B_n=B/t^n B
   ```

   is split basic self-injective, has dimension n dim_k A and s simple
   types, and satisfies the uniform projectivity test

   ```text
   Ext_B_n^i(M,M)=0 for 1<=i<=3s+1  =>  M projective.    (1)
   ```

   If A is symmetric, 2s+1 replaces 3s+1. These tests apply to every
   finite left or right B_n-module and are independent of n.

Here B_0 denotes the fiber at zero, while the subscript n>=1 denotes
the thickness; in particular B_1=B_0. The generic fiber is a scalar
extension of A, not one of the finite thickenings B_n.

The construction therefore puts every algebra in the indicated
self-injective class into a family whose finite thickenings at zero
satisfy a bounded Tachikawa-II test. It does not transfer that test to
A. Section 6 identifies an exact torsion obstruction for a hypothetical
generic-fiber witness. The full Auslander--Gorenstein campaign remains
open.

## 1. A decomposition compatible with a Frobenius functional

First assume that A has no semisimple block. Put J=rad A and choose

```text
S=direct_sum_(i=1)^s k e_i ~= A/J,
U=soc A,
J=V direct_sum U
```

with V an S-bimodule complement. Such a complement exists because
S tensor S^op is split semisimple. A split basic self-injective algebra
has a one-dimensional socle in each indecomposable projective, and
these socles run through the simple types bijectively. Thus U has
dimension s, contains one simple component in each row and each
column of the primitive corner decomposition, and

```text
U is contained in J,
JU=UJ=0,
A=S direct_sum V direct_sum U.                         (2)
```

Choose a nonzero vector u_i in each simple component of U. Define a
linear functional lambda:A->k to vanish on S and V and to have
lambda(u_i)=1. It is Frobenius: every nonzero left ideal meets the
left socle and contains one of its simple components, on which lambda
is nonzero. Hence the kernel of lambda contains no nonzero left ideal,
which is exactly nondegeneracy of (a,b)|->lambda(ab). Finite dimension
gives nondegeneracy in both variables.

Relative to (2), this pairing has block matrix

```text
        S       V       U
S       0       0       Q
V       0       R       0
U       Q'      0       0,
```

where Q and Q' are nonsingular permutation-scaled matrices. All zero
blocks follow from the S-bimodule decomposition and JU=UJ=0. Thus R
is nonsingular too.

If A is symmetric, make the choices in a way that retains symmetry.
Start with a symmetrizing functional lambda_0. Let mu be its restriction
to S, composed with A->A/J=S, and put lambda=lambda_0-mu. The functional
mu is a trace, so lambda is still symmetric. It agrees with lambda_0
on U, and therefore remains Frobenius, while lambda(S)=0.

Now set

```text
V={v in J : lambda(sv)=0 for every s in S}.             (3)
```

The pairing between S and U is perfect, so (3) gives J=V direct_sum U.
It is an S-bimodule: for s,s',s'' in S,
lambda(s s' v s'')=lambda(s'' s s' v)=0.
Also lambda(V)=0. Thus (2) and the same block matrix hold with a
symmetric lambda. This step matters: an arbitrary Frobenius functional
supported on a chosen socle complement need not be symmetrizing.

Semisimple blocks are handled separately by their constant k[t]-algebras
and then by taking the direct product. A simple projective over a
split basic self-injective algebra is also simple injective and belongs
to an isolated semisimple block. Hence after removing such blocks,
U is indeed contained in J as required above.

## 2. The family and its Frobenius form

Write the product of v,w in V as

```text
vw=alpha(v,w)+beta(v,w),
alpha(v,w) in V, beta(v,w) in U.
```

There is no S-component because V is contained in J. Define B on the
free k[t]-module

```text
(S direct_sum V direct_sum U) tensor_k k[t]
```

by retaining the multiplication of S and its actions on V and U,
retaining JU=UJ=0, and replacing only the middle product by

```text
v * w=t alpha(v,w)+beta(v,w).                          (4)
```

Associativity has a direct realization. Inside A tensor_k k[t], take
the k[t]-subalgebra generated as a module by

```text
S,  tV,  t^2 U.
```

It is closed under multiplication by (2). The free-basis map

```text
s |-> s,  v |-> t v,  u |-> t^2 u                    (5)
```

identifies its multiplication with (4). This is also the Rees algebra
of the multiplicative filtration

```text
F_0 A=S,  F_1 A=S direct_sum V,  F_i A=A for i>=2.
```

This filtration is not asserted to be the radical filtration.

Extend lambda k[t]-linearly to B. Since lambda vanishes on V, (4)
does not change the value of lambda on any product of two basis
elements. Its Frobenius pairing matrix is precisely the constant
nonsingular matrix from section 1. Therefore B is a Frobenius algebra
over k[t]. In the symmetric case the same matrix is symmetric, so
lambda is symmetrizing over k[t].

After inverting t, the map (5) is an isomorphism onto
A tensor_k k[t,t^(-1)]. At t=a!=0 its fiber map multiplies V by a
and U by a^2, giving an isomorphism to A over the original field.
At t=0 one instead has

```text
rad B_0=V direct_sum U,
V V is contained in U,  (V direct_sum U)U=U(V direct_sum U)=0.
```

Thus (rad B_0)^3=0. The same nonsingular Frobenius pairing proves
self-injectivity of B_0; symmetry is retained when applicable.

Every e_i remains an idempotent throughout the construction, and the
underlying S-bimodule is unchanged. Consequently

```text
dim_k e_i B_0 e_j=dim_k e_i A e_j                     (6)
```

for all i,j. In particular the ordinary Cartan matrix is unchanged.

## 3. Uniform tests at every finite thickness

Complete B at t=0 and put

```text
C=k[[t]],
Lambda=B tensor_(k[t]) C,
B_n=Lambda/t^n Lambda=B/t^n B, n>=1.
```

The Frobenius functional on Lambda takes values in C. Composing its
reduction modulo t^n with extraction of the coefficient of t^(n-1)
gives a Frobenius functional on the finite-dimensional k-algebra B_n.
It is symmetrizing when the original functional was. Thus every B_n
is self-injective, and is symmetric in the symmetric case.

Because t is central nilpotent, the semisimple quotient of B_n is S.
Each primitive corner is free over C/(t^n) with the rank in (6). Hence

```text
dim_k B_n=n dim_k A,
s(B_n)=s,
dim_k e_i B_n e_j=n dim_k e_i A e_j.                  (7)
```

The [formal-thickening theorem](2026-09-26-063922-self-orthogonality-and-arc-under-formal-central-thickenings.md)
applies to this explicit Lambda. For every q>=2 it bijects the modules
with self-Ext vanishing through q over B_n and B_0, by reduction modulo
t, preserving and reflecting projectivity. The essential hypotheses,
including a compatible formal order, have been constructed here rather
than inferred for an arbitrary nilpotent quotient.

The split radical-cube-zero test of Zhang--Zhou makes B_0 satisfy (1).
Regular orthogonality is automatic since B_0 is self-injective. Its
bound is q=3s+1, which is at least two, so the module correspondence
proves (1) for every B_n. If A is symmetric, the bound 2s+1 from
[Claim 8](2026-09-26-043433-small-layer-self-extension-tests-and-homological-embeddings.md)
applies to B_0 and transfers in the same way.

These bounds do not claim optimality. They are uniform in the thickness
and in the original dimension of A at fixed s, for the algebras B_n
constructed here. They are not bounds for the nonzero fibers A.

## 4. A four-dimensional example

For A=k[x]/(x^4), take S=k, V=span{x,x^2}, U=kx^3 and the functional
extracting the coefficient of x^3. The family is

```text
B=k[t,v,w]/(v^2-tw,w^2).
```

It is free over k[t] with basis 1,v,w,vw. The functional extracting
the coefficient of vw is symmetrizing. At t=1 it is k[v]/(v^4),
whereas at t=0 it is k[v,w]/(v^2,w^2). For every n>=1,

```text
k[t,v,w]/(t^n,v^2-tw,w^2)
```

has dimension 4n and every finite module with its first three
self-Ext groups zero is projective. The argument works also in
characteristic two; no division by an integer is used.

## 5. Nonzero formal neighborhoods retain the original question

For a in k with a!=0, the image of t is a unit modulo (t-a)^n.
Consequently the same map (5) gives

```text
B/(t-a)^n B ~= A tensor_k k[epsilon]/(epsilon^n).      (8)
```

The central truncated-extension theorem therefore identifies the ARC
tests in this neighborhood with those over A. No conclusion about A
is obtained from the established tests at the zero fiber. This remains
so over F_2, where the distinct fibers at zero and one both exist.

In particular the family has not transported an arbitrary fully
self-orthogonal A-module to a fully self-orthogonal B_n-module.
Existence of a lattice in a generic-fiber module does not give that
vanishing, as the next calculation specifies.

## 6. The necessary torsion defect of a generic witness

Let K=k((t)), identify Lambda_K with A_K by (5), and suppose W is
a nonprojective finite Lambda_K-module such that

```text
Ext_Lambda_K^i(W,W)=0 for every i>0.                  (9)
```

This is a hypothetical input, not a constructed counterexample. It
includes scalar extensions of hypothetical Tachikawa-II witnesses
over A. Set b=3s+1, or b=2s+1 in the symmetric case.

There is a Lambda-stable C-lattice L in W: start with the C-span of
a K-basis and take its Lambda-span. This is finite and torsion-free
over C, hence free, and spans W over K. Every such lattice satisfies

```text
Ext_Lambda^j(L,L) is nonzero C-torsion
for some 1<=j<=b+1.                                 (10)
```

Indeed, if L/tL were projective over B_0, projective lifting and
Nakayama's lemma would make L projective over Lambda, and W would be
projective. Thus L/tL is nonprojective. The finite test on B_0 detects
some nonzero Ext_B_0^i(L/tL,L/tL) with 1<=i<=b.

Put H_j=Ext_Lambda^j(L,L). These are finite C-modules and localization
of a finite-projective resolution gives H_j tensor_C K=0 for j>0,
by (9). Thus every positive H_j is torsion. The exact comparison

```text
0 -> H_i/tH_i -> Ext_B_0^i(L/tL,L/tL) -> H_(i+1)[t] -> 0
```

then proves (10).

More explicitly, for each positive j write

```text
H_j=direct_sum_l C/(t^(a_jl)).
```

For L_n=L/t^n L the comparison at level n gives

```text
dim_k Ext_B_n^i(L_n,L_n)
  =sum_l min(n,a_il)+sum_l min(n,a_(i+1,l)),  i>=1.    (11)
```

Every such dimension stabilizes with n. Thus the finite-level tests
can detect persistent torsion even though the corresponding generic
self-Ext groups vanish. They do not by themselves force a positive
generic self-extension. As a positive consequence over the order,
any C-free L with Ext_Lambda^j(L,L)=0 through b+1 is projective:
the displayed comparison makes L/tL pass the test through b, and
projectivity then lifts.

To finish a generic-fiber route one would need a further argument
excluding the torsion pattern (10), or constructing a lattice with
the required vanishing. Neither step is proved here. The uniform
tests on B_n are retained at their finite-quotient scope.

## Dependencies and canonical implications

The explicit Frobenius family and (10)--(11) have direct proofs above.
The lifting and comparison input is Claim 10, with its checked
Auslander--Ding--Solberg source. The two special-fiber bounds are:

- Xiaojin Zhang and Panyue Zhou, *The Auslander--Reiten conjecture for
  algebras with radical cube zero*,
  [arXiv:2609.08679v1](https://arxiv.org/abs/2609.08679v1),
  `references/items/arxiv/2609.08679v1/source/ARCfor-radical-cube-zero-algebras.tex`,
  lines 141--154. Its arbitrary-field split-algebra hypotheses and
  bound 3s+1 were rechecked. The full existing source audit is in
  [homological-implications:97](../../homological-implications/notes/2026-09-09-203857-evaluation-kernels-and-projective-approximation.md).
- This campaign's Claim 8 gives the bound 2s+1 for split symmetric
  radical-cube-zero algebras, independently of an initially chosen
  grading. Its exact argument is linked in section 3.

Extend Claim 10 with this explicit class of orders and the uniform
tests on their finite thickenings. The generic-fiber distinction is
load-bearing and remains in the ledger. No claim of publication
novelty, full conjecture resolution, or generic specialization of
self-orthogonality is made. No data outputs were produced.
