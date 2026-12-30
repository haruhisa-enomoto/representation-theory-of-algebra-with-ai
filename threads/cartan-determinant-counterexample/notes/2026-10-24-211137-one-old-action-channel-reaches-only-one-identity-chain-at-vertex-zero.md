# One old coefficient channel reaches at most one identity chain at vertex zero

Date: 2026-10-24T21:11:37+09:00
Agent: /root/field_reductions

The capacity question was proposed by /root.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation, module scan, or analysis of the proposed V33 family is used.

Let Q=Q_a=(k,k,k), with a,a' identities and all other radical actions
zero. For the actual balanced evaluation target

```text
A=K plus X^3,
K=ker[U=(I tensor P0) plus P1 -> X],
T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T, z=xy,
```

we prove that the vertex-0 components of all right-R maps A->Q span
exactly one linear functional. This functional is the augmentation
of the old P1 coefficient row. Consequently no map A->Q^m is onto
for m>1. The statement concerns actual right-R maps, not maps that
are additionally required to be left-T-linear.

## 1. The source coordinates and the three products

The source and its actual action are constructed in
[2026-10-24-165614-an-augmented-noncommutative-negative-source-and-its-first-kernel.md](2026-10-24-165614-an-augmented-noncommutative-negative-source-and-its-first-kernel.md)
and its independent-return continuation; the present source uses
bc=z_02(1), bd=z_02(y). The balanced identification A=K plus X^3 is
constructed in
[2026-10-24-183327-balanced-extension-evaluation-has-a-proper-image-and-explicit-projective-summands.md](2026-10-24-183327-balanced-extension-evaluation-has-a-proper-image-and-explicit-projective-summands.md).
Here J_R denotes the coefficient ideal of R, with J_R^2=0.

At vertex0 the exact kernel has only coefficient vectors:

```text
K e0=(I tensor e0 J_R e0) plus e1 J_R e0.        (1)
```

Indeed the three directed P0 generators in I tensor P0 map to the
independent x,y,z vectors in X e0, so none remains in the kernel.
Write z_ij(t) for a coefficient vector with parameter t in T.

The actual kernel contains

```text
C(1)=c_(P1)-x tensor aa',
D(1)=d_(P1)-y tensor aa',
D(x)=x tensor ad-z tensor aa'.                   (2)
```

For every t in T their products by z_21(t) are

```text
C(1) z_21(t)=-x tensor z_01(t),
D(1) z_21(t)=-y tensor z_01(t),
D(x) z_21(t)=-z tensor z_01(t).                  (3)
```

The first terms vanish because left c,d kill the coefficient ideal;
the aa' terms transport its parameter identically. Since x,y,z span I,
equation (3) proves

```text
I tensor e0 J_R e1 is contained in K J_R.        (4)
```

These three products are the load-bearing source relations. No
decomposition of the whole K as a sum of ordinary projectives or
coefficient rows is assumed.

## 2. Every map to Q kills the extra vertex-zero coefficient rows

Let f:A->Q be any right-R map. Since Q J_R=0, equation (4) gives

```text
f_1(I tensor z_01(T))=0.
```

Right multiplication by a takes I tensor z_00(t) to
I tensor z_01(t). The target a:Q e0->Q e1 is injective. Therefore

```text
f_0(I tensor z_00(T))=0.                         (5)
```

Now restrict f to the actual old P1 coefficient submodule
J1=e1J_R inside K. Its three rows are T, with a,a' identities and
c,d the right x,y operations. Thus the row maps of f coincide with
a functional ell:T->k satisfying

```text
ell(tx)=ell(ty)=0 for every t in T.
```

Since Tx+Ty=I, there is a scalar lambda with ell=lambda epsilon.
Together with (1),(5), this proves that f_0 on K e0 is exactly

```text
f_0(i tensor z_00(t)+z_10(s))=lambda epsilon(s).  (6)
```

Finally every map X->Q has vertex-zero component zero. Its row maps
at vertices1,2 are an augmentation functional on T, and the a equation
restricts that functional to I at vertex0, where it vanishes. This
holds for each of the three buffer copies. Hence (6), extended by zero
on all X-buffer vertex-zero spaces, is the entire vertex-zero map of f.

## 3. The one functional really occurs

Define chi:A->Q by coefficient augmentation on the old P1 row and
zero on every I tensor P0 coefficient vector, every B,C,D coordinate
of K, and all X buffers. This is an actual R-map. On the old row,
right x,y products have augmentation zero. Products of B,C,D into
coefficient vectors lie in the I tensor P0 rows and are killed, as
are their a' transports when appropriate. Thus every source relation
is respected.

The map chi is onto at all three vertices, since the old coefficient
unit z_1j(1) maps to the corresponding unit of Q. We have therefore
proved the exact statement

```text
{f_0 : f in Hom_R(A,Q)} = k chi_0.               (7)
```

There may be additional maps A->Q with vertex-zero component zero.
Equation (7) does not identify the entire Hom space with a one-dimensional
space; it identifies exactly its restriction at the load-bearing vertex.

## 4. Epimorphism obstruction and its additive scope

Let F:A->Q^m be any right-R map, and write its component maps as
f_1,...,f_m. By (7), their vertex-zero functionals are
lambda_1 chi_0,...,lambda_m chi_0. Thus

```text
rank(F e0)<=1.                                  (8)
```

An epimorphism of R-modules is onto at every vertex, while
dim Q^m e0=m. Consequently

```text
A admits an epimorphism onto Q^m if and only if m<=1
for nonzero m.                                  (9)
```

The existence for m=1 is chi. The same obstruction holds for a
quotient of A: composing its proposed epimorphism with A onto that
quotient would contradict (8).

For r independent copies of the old channel, A^r->Q^m has vertex-zero
rank at most r. Thus m<=r is necessary, and it is sufficient by the
coordinate copies of chi. Adding any number of X buffers or terminal
S2 summands to one channel does not change the bound one: their maps
to Q have vertex-zero component zero. In particular the terminal C/D
corrections used in the preceding construction cannot supply the
missing vertex-zero generators.

## 5. Consequence for the proposed source operation

Suppose an ordinary R-extension W->E is to acquire a B-action with
image Q^m, through only the p part A_p of E tensor M=A_p plus C.
Such an action requires an actual R-epimorphism A->Q^m. Equation (9)
rules it out for m>1, including the proposed full three-dimensional
socle row Q^3. This is an obstruction to the action's existence,
before any Cartan or finite-global-dimension argument.

The conclusion does not forbid a source using additional genuinely
independent coefficient rows, a nontrivial C channel, or a different
action quotient. It identifies the exact deficit a replacement must
address. No claims about the unallocated V33 socle-line family are
made, and no canonical edits or Git operations are part of this note.
