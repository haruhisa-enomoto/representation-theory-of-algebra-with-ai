# Fixed maximal projective quotients do not bound radical-map ranks

Date: 2026-10-26T04:06:00+09:00
Agent: OpenAI coding assistant

## Statement and scope

Over every field k, the eight-dimensional algebra from
[the faithful obstructed-brick construction](../../brick-conjectures/notes/2026-09-06-185750-faithful-obstructed-brick-and-quotient-family.md)
has, for each n>=1, a faithful brick B_n and a faithful indecomposable
tau-rigid module T_n of projective dimension one such that

```text
dimvec B_n = (n,2n+1,n),       dim B_n = 4n+1,
dimvec T_n = (2n,4n+2,2n),    dim T_n = 8n+2,
End(T_n) = k[epsilon]/(epsilon^2),
T_n/(rad End(T_n))T_n = B_n,  dim Ext^1(B_n,B_n) = 1.
```

There is a projective submodule of T_n of maximum possible total
dimension whose quotient is S_3^(2n-1). Nevertheless every nonzero radical
endomorphism of T_n has rank 4n+1. Over an algebraically closed field,
B_n has an open orbit and is the unique brick of its dimension vector.

This is proved/agent, by the symbolic construction below; it has not been
independently audited or owner-checked. No new computation is used.

The algebra is E-infinite. Thus the example does not refute finite-size
uniqueness or the version of a factorization assertion that additionally
assumes E-finiteness. It refutes the attempted inference of a uniform
radical-map rank bound from fixed maximal-projective-quotient summands,
even for faithful tau-rigid modules with faithful open associated bricks.

## Modules and conventions

Use right modules, paths in traversal order, and quiver

```text
1 --a--> 2 <--b-- 3,     with a loop x at 2 and relation x^2=0.
```

The algebra basis is e_1,e_2,e_3,a,b,x,ax,bx. Write R=k[x]/(x^2)
and P_i=e_i A. Their dimension vectors are (1,2,0), (0,2,0),
and (0,2,1), respectively. For left-module formulations use A^op.
Column coordinates below describe linear maps on the vertex spaces;
they do not change the right-module convention.

Let N on k^n satisfy N e_i=e_(i+1) for i<n and N e_n=0, and let
l=e_n^*. The source spaces of B_n are k^n. Its middle space is
R^n direct-sum k w, with vectors v_i,u_i satisfying v_i x=u_i,
u_i x=0 and w x=0. Write v(z)=sum z_i v_i and u(z)=sum z_i u_i.
The arrow maps are

```text
a(z)=v(z),       b(z)=v(z)+u(Nz)+w l(z).
```

In particular b(e_i)=v_i+u_(i+1) for i<n and b(e_n)=v_n+w.
At n=1 this is the earlier obstructed brick.

## Endomorphisms, faithfulness and open orbit

An R-linear middle-space endomorphism preserving the image of a has form

```text
F(v(z))=v(Pz),  F(u(z))=u(Pz),  F(w)=u(h)+c w.
```

Preservation of the second arrow image is equivalent to

```text
P N+h l=N P,       l P=c l.
```

Multiply the first identity by N^j and take traces for 0<=j<n.
The commutator has trace zero, giving l N^j h=0. These n rows form
a basis of (k^n)^*, so h=0. The centralizer of the single Jordan block
N is k[N]; the second identity then forces P=c I. Thus End(B_n)=k.
This proof is valid in every characteristic.

The vertex idempotents act nontrivially. The operators 1,x on the
middle space are independent, as are a,ax and b,bx between their
respective vertex spaces. These are all the algebra corners, proving
faithfulness.

Suppose now that k is algebraically closed. The reduced variety of
square-zero operators on k^(2n+1) is irreducible, with dense orbit of
Jordan type (2^n,1): all other possible types are obtained by letting
some of its size-two blocks tend to zero. Its stabilizer has dimension

```text
dim End_R(R^n direct-sum k) = 2n^2+2n+1.
```

Adding the two unrestricted arrow matrices, the representation variety
of dimension vector (n,2n+1,n) is irreducible of dimension

```text
(2n+1)^2-(2n^2+2n+1)+2n(2n+1) = 6n^2+4n.
```

The base-change group has dimension 2n^2+(2n+1)^2. Since the brick
stabilizer has dimension one, B_n has an orbit of dimension 6n^2+4n,
which is open. Every brick of this vector would likewise have an
open orbit in the same irreducible variety, so it is unique. These are
statements about the reduced variety, not its infinitesimal structure.

## A nonsplit self-extension and its endomorphisms

Over S=k[epsilon]/(epsilon^2), keep the displayed vertex spaces free
of the same ranks and keep both arrow matrices. Change only the action
on w to w x=epsilon w. The relation x^2=0 still holds. Restricting
scalars to k gives an A-module T_n and an exact sequence

```text
0 -> B_n --i--> T_n --q--> B_n -> 0,
```

where i identifies B_n with epsilon T_n and q is reduction modulo
epsilon. The first-order change of the middle x-matrix has trace one.
A trivial deformation has first-order change a commutator, of trace
zero, so this extension is nonsplit in every characteristic. Indeed,
an A-linear splitting would identify the extension with the constant
S-deformation, since multiplication by epsilon is i q.

For any nonsplit self-extension of a brick B, the two Hom exact
sequences give Hom(B,T)=k i and Hom(T,B)=k q: each connecting map
from End(B)=k sends the identity to the nonzero extension class.
The map End(T)->Hom(T,B) given by composition with q is surjective,
because it contains q, and its kernel is i Hom(T,B)=k i q.
Consequently End(T)=k[epsilon]/(epsilon^2), with epsilon=i q.
Here every nonzero radical endomorphism has image i(B_n), of dimension
4n+1. T_n is indecomposable and faithful, the latter because its
quotient B_n is faithful.

## Projective dimension, tau-rigidity and associated brick

As an R-module the middle space of T_n is R^(2n+1). Free generators
are v_i, epsilon v_i (1<=i<=n), and w; the last generator satisfies
w x=epsilon w. The source dimensions are both 2n. The first arrow
generates the first 2n free summands, and the original last basis vector
at the second source maps to v_n+w, giving the remaining generator.
The minimal projective resolution therefore is

```text
0 -> P_2^(2n-1) -> P_1^(2n) direct-sum P_3^(2n) -> T_n -> 0.
```

For completeness, the middle-vertex surjection is R^(4n)->R^(2n+1).
Its target is free, so its kernel is projective, and hence free over
the local ring R, of rank 2n-1. At the two sources the cover is an
isomorphism. The kernel is supported at vertex 2 and lies in the
radical of the displayed projective cover. Thus the resolution is
minimal and pd T_n=1.

Its Euler self-pairing is

```text
dim End(T_n)-dim Ext^1(T_n,T_n)
 = 2n(2n)+2n(2n)-(2n-1)(4n+2) = 2.
```

Since dim End(T_n)=2, Ext^1(T_n,T_n)=0. Projective dimension at most
one makes Ext^1(T_n,Fac T_n)=0, so T_n is tau-rigid. Its
endomorphism-top quotient is B_n. Also Ext^1(T_n,B_n)=0, because
B_n is a quotient of T_n. Applying Hom(-,B_n) to the self-extension
then gives Ext^1(B_n,B_n)=k: the connecting injection from
End(B_n)=k is surjective.

## A maximum projective submodule with one fixed quotient type

Use all 2n first-source basis vectors and the original last second-source
basis vector to obtain an injection

```text
P_1^(2n) direct-sum P_3 -> T_n.
```

Its middle-space generators v_i,epsilon v_i,v_n+w form an R-basis,
so its quotient is S_3^(2n-1). This simple S_3 has projective
dimension one and is tau-rigid.

If P_1^a direct-sum P_2^b direct-sum P_3^c embeds in T_n, comparison
of middle-space dimensions gives a+b+c<=2n+1. Therefore

```text
dim P = 3a+2b+3c <= 3(2n+1) = 6n+3.
```

The displayed submodule attains this bound. Thus these are maximum
projective cuts, with tau-rigid quotients in add S_3 for every n.

## Consequence for factorization and the E-finite route

Fix any finite-dimensional module F. When dim F<4n+1, every composite
T_n->F->T_n is zero: an invertible composite has rank 8n+2, whereas
a nonzero noninvertible composite has rank 4n+1, and both exceed dim F.
Every composite through add F is a sum of composites through F,
so the ideal of endomorphisms factoring through add F is zero. It
cannot contain the nonzero radical of End(T_n).

Thus neither a fixed finite set of maximum-projective-quotient summands
nor faithful open associated bricks forces the radical endomorphisms
to be generated by maps of bounded rank or by maps factoring through
a fixed finite additive closure.

On the other hand,

```text
chi(T_n,T_n)/(dim T_n)^2 = 2/(8n+2)^2 -> 0.
```

The E-finite Euler-gap theorem (Claim 35, applied on the appropriate
module side) consequently proves that this algebra is E-infinite.
The earlier n=1 construction also exhibits an infinite semibrick.
The example is outside the hypotheses of Claim 159 and outside U(A).
It shows that using only Claim 159's fixed quotient types in a later
factorization argument discards necessary information; it leaves open
an argument using E-finiteness itself or the proper-quotient hypotheses.

## Canonical implications

- Strengthen Claim 40 with the unbounded family and the failure of a
  fixed-module factorization bound, retaining its separate assertions
  about the n=1 deformation ring and the global-dimension-two example.
- Add the scope warning to the current maximal-projective-cut route.
  No target conjecture changes status.
