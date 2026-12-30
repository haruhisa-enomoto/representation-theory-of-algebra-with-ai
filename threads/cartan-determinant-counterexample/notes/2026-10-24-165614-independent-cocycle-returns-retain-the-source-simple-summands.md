# Independent return values and two exact source syzygies

Date: 2026-10-24T16:56:14+09:00
Agent: /root/field_reductions
Status: `proved/agent`, over every field; no independent audit or
owner check. No computation is used.

This extends the construction in
[`2026-10-24-165614-an-augmented-noncommutative-negative-source-and-its-first-kernel.md`](2026-10-24-165614-an-augmented-noncommutative-negative-source-and-its-first-kernel.md), without
changing that frozen note. The parent proposed independent cocycle
outputs to remove its common-output bar cycle. The independent outputs
are admissible, but the actual simple summand of the first projective
kernel persists. We also construct the projective kernel of the full
coefficient row J1; these are source modules for a subsequent relative
endomorphism construction, not assertions about that construction's
global dimension.

## 1. Arbitrary second return value

Retain the augmented finite-dimensional algebra T, its ideal I, its
augmentation-zero generators x,y, and the Gamma-bimodule J from the
source note. Write d=dim T and write d_a for the second arrow after c.
For an arbitrary fixed z in T replace the cocycle by

```text
alpha(b,c)=z_02(1),       alpha(b,d_a)=z_02(z).
```

Both values have endpoints (0,2). There are no composable triples of
radical Gamma paths, and neither value can have another radical Gamma
path appended on either side. The normalized relative Hochschild
identity therefore vanishes term by term, exactly as in the source
construction. This defines an associative ordinary algebra R_(T,z),
with J square-zero and unchanged Gamma actions on J. The value on bc
still has augmentation one, so the cocycle is not a coboundary: every
coboundary value there lies in xT+Tx.

The vector space and radical quotient are unchanged. Consequently
R_(T,z) is split basic, has dimension 9d+11, and has Cartan matrix

```text
[[d+1,d+2,d+4],
 [d,d+1,d+3],
 [d-1,d,d+1]],
```

of determinant -1. In particular z=y is permitted. When y is nonzero,
it is independent of 1 because its augmentation is zero. Then
b(d_a-c)=z_02(y-1) is nonzero, so the particular three-letter bar cycle
from the common-return construction is absent. No bar argument is used
below.

## 2. The first kernel is unchanged as a vector space

Write X=rad P2=(I,T,T), with right actions

```text
a: I -> T inclusion,  b=0,  a'=identity,
c=R_x,  d_a=R_y,  J acts by zero.
```

Its minimal cover remains

```text
rho: U=(I tensor_k P0) direct_sum P1 -> X,
rho(i tensor e0)=z_20(i),   rho(e1)=z_21(1).
```

Let K=ker rho. Use the coefficient submodule
F=(I tensor_k J0) direct_sum J1 and the vectors B_i,B_i',C_i,D_i,C*,D*
of the source note. All their formulas, linear independence, and
spanning properties are unchanged, because rho kills J and its values
on the Gamma basis do not involve either cocycle output.

The entire action table changes in precisely one entry:

```text
B_i d_a=E_(i,2)(z),
```

in place of E_(i,2)(1). In particular the terminal relation vectors
C_i,D_i,C*,D* have exactly the same actions as before.

Their parameter space is I direct_sum I direct_sum k^2. The map

```text
mu(r,s,alpha,beta)=rx+sy+alpha*x+beta*y : I^2+k^2 -> I
```

is onto. Indeed every positive word in x,y ends in x or y, and these
words span I. Its kernel has dimension d+1. A terminal vector is
annihilated by J if and only if its mu-value is zero; testing the action
of z_22(1) already gives the reverse implication. It is automatically
annihilated by the Gamma radical.

All products of K with rad R_(T,z) lie in F and the span of the B_i'.
They have no component in the displayed terminal parameter space.
Choose any k-linear projection of that parameter space onto ker mu,
and extend it by zero on F and on all B_i,B_i'. It kills K rad R and
is an R-linear retraction onto ker mu. Thus

```text
K = S2^(d+1) direct_sum K_red                         (1)
```

as actual right R_(T,z)-modules, for every z in T. The choice of
projection is not asserted to commute with any separately imposed
left T-action.

The minimal prefix

```text
0 -> K -> P0^(d-1) direct_sum P1 -> P2 -> S2 -> 0
```

shows that S2 is a direct summand of its second syzygy. It is
nonprojective, since X has nonzero components at vertices 1 and 2.
Hence pd S2 and gldim R_(T,z) are infinite for all these inputs.

## 3. The coefficient row J1 and its minimal cover

Let J1=e1J. As a right R-module it has dimension vector (d,d,d),
with the same displayed arrow actions as X, except that a is the
identity T->T. Its top is S0^d. The map

```text
pi: V=T tensor_k P0 -> J1,
pi(t tensor e0)=z_10(t)
```

is therefore its minimal projective cover. On the directed basis it
sends e0,a,aa' to t in the corresponding component, sends b,ba' to
zero, sends ac to tx and ad_a to ty, and kills every coefficient row.

Use linear notation P_(t,p)=t tensor p. A complete basis description
of K1=ker pi consists of the coefficient submodule T tensor J0 and,
for t running through a basis of T, the following vectors:

```text
B(t)=P_(t,b),               B'(t)=P_(t,ba'),
C(t)=P_(t,ac)-P_(tx,aa'),
D(t)=P_(t,ad_a)-P_(ty,aa').
```

The coefficient submodule has dimension 3d^2, and these four families
are independent modulo it. The vertex-0 kernel is exactly the
coefficient submodule. At vertex 1 the a-coefficients vanish, leaving
B(t). At vertex 2 the aa'-coefficients are uniquely eliminated by
C(t),D(t), leaving B'(t). Thus

```text
dim K1=3d^2+4d.
```

Here is its full action beyond the already specified coefficient-row
actions. Write E_(t,q)(v)=t tensor z_0q(v). Then

```text
B(t)a'=B'(t),
B(t)c=E_(t,2)(1),       B(t)d_a=E_(t,2)(z),
B(t) z_1q(v)=E_(t,q)(xv),
B'(t)z_2q(v)=E_(t,q)(xv),
C(t) z_2q(v)=-E_(tx,q)(v),
D(t) z_2q(v)=-E_(ty,q)(v).
```

As usual v lies in I for the block (2,0) and in T for the other
displayed coefficient blocks. The last three families have endpoint
2 and no outgoing Gamma-radical action. These formulas also specify
the action for a noncommutative T; tx and xv are ordered products.

The terminal space span(C(t),D(t)) is T^2. Its J-annihilator is

```text
ker(mu1),   mu1:T^2 -> I,   mu1(r,s)=rx+sy.
```

The map is onto by the same last-letter argument, and its kernel has
dimension d+1. The terminal parameter space is disjoint from K1 rad R.
Projection onto ker mu1 therefore gives another actual splitting

```text
Omega_R J1 = S2^(d+1) direct_sum K1_red.              (2)
```

Equations (1) and (2) are module decompositions with explicit
sections and retractions. They do not identify K_red with K1_red.

## 4. An exact comparison and the relative-construction boundary

The coefficient identity transports give a monomorphism

```text
X -> J1,
```

which is the inclusion I->T at vertex 0 and the identity at vertices
1 and 2. Its cokernel is S0. Hence there is an actual source sequence

```text
0 -> X -> J1 -> S0 -> 0.                              (3)
```

The projective maps, action tables, and (3) are available for a later
relative approximation calculation. A splitting in (1) or (2) is not
by itself a splitting after an arbitrary change of coefficient action
or an assertion of Hom-surjectivity for a new generator. The strict
relative evaluation and its functor-level first-kernel splitting are
separate constructing results of `/root/graded_realization`; the
strict minimal left-T action on U is constructed separately by
`/root/geometric_orientation`.
