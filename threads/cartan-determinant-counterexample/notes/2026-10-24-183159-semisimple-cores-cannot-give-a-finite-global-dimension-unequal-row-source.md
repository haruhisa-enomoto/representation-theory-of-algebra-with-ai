# Semisimple cores cannot give a finite-global-dimension unequal-row source

Date: 2026-10-24T18:31:59+09:00
Agent: /root and /root/graded_realization

Constructing proof: `/root` and
`/root/graded_realization`.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No module-family search is used.

This note treats every unequal-row source in the specified exterior
compiler whose actual right-T core is semisimple. The negative-unit
boundary has an explicit returned simple, even when the semisimple
core has arbitrarily large dimension. The other semisimple-core cases
have nonunit Cartan determinant. Hence all such algebras are singular.

The exact source Hom spaces and Cartan formula are the constructing
input of `/root/geometric_orientation` in
[`2026-10-24-180650-unequal-first-row-support-and-the-exact-source-hom-space.md`](2026-10-24-180650-unequal-first-row-support-and-the-exact-source-hom-space.md).
The quotient-source Hom compiler and the common three-layer return are
the inputs in
[`2026-10-24-180650-source-returns-extension-ranks-and-the-full-row-coupling-boundary.md`](2026-10-24-180650-source-returns-extension-ranks-and-the-full-row-coupling-boundary.md).
The ordinary rad P0 cover used below is the supplied source calculation
in
[`2026-10-24-180650-exact-returns-for-the-enlarged-quotient-kernels-w-and-j1.md`](2026-10-24-180650-exact-returns-for-the-enlarged-quotient-kernels-w-and-j1.md).
These are used with constructing provenance, without independent audit.

## 1. Family and exact determinant boundary

Let T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T, and m>=1. Choose
actual vector subspaces

```text
A <= B <= T^m,       C=B+Bx+By.
```

The source module K is the submodule of J1^m with vertex spaces
(A,B,C), with a and a' the inclusions, b zero, c right multiplication
by x, and d right multiplication by y. Its coefficient-ideal action
is zero. Put

```text
N={t in B : tI<=A},       delta=dim B-dim A.
```

Since A<=B, this is exactly the right-T core used in the cited
Hom theorem; the condition tT<=B follows from tI<=A.
Assume N is semisimple and write s=dim N. Thus NI=0 and
N is an actual subspace of soc(T^m).

Use the fixed target U' and its source X, full evaluation from
the quotient P1^m/K, all five fixed coefficient modules, and the
inflated image Z=rad(P0/aP1). The resulting basic nine-object
generator is G_K. Write

```text
Lambda=End_(B_ev)(G_K),       H=Hom_(B_ev)(G_K,-),
S_old=H(S2).
```

The exact Hom theorem says

```text
Hom_R(X_i,K)=N,       Hom_R(Z,K)=N
```

for all five i. The maps represented by n in N send the
augmentation coefficient to n at vertices 1 and 2, and have
zero vertex-0 component. In particular every X_i map factors
through an actual copy of Z.

The exact Cartan formula specializes to

```text
det Cartan Lambda=2-3(s-delta).                    (1)
```

The value +1 is impossible. The value -1 occurs precisely when

```text
delta=s-1.                                       (2)
```

Every other semisimple-core case is singular by its nonunit
Cartan determinant. This includes N=0. It remains to prove
singularity under (2).

Since the map N->B/A has target dimension s-1, (2) gives

```text
dim(A intersect N)>=1.                           (3)
```

Fix a nonzero xi in A intersect N. Then xi x=xi y=0, and xi
defines an identity three-vertex chain A_xi contained in K.

## 2. The common returned source module

The quotient of a coefficient source is

```text
E_i/E_iM=X_i direct_sum P1^(m n_i).
```

It has no maps to S2, and neither does Z. Hence S_old is the
nonprojective old P2 simple, with projective cover H(P2)->S_old
and nonzero kernel H(X).

The actual approximation E_T direct_sum Z->X and its single
coefficient intertwiner restricted to kxy remain the same.
Its three complementary V coordinates in layers 1,x,y return
H(K) as natural direct summands of the second projective kernel.
The supplied common-return theorem therefore gives

```text
Omega_Lambda^2 S_old contains H(K)^3 stably.        (4)
```

To close this return one must resolve H(K), or an actual direct
summand of it. The following construction supplies that step.

## 3. The full approximation of K

Choose a vector-space complement B=A direct_sum B0, with
dim B0=delta, and a basis of N. Define an ordinary projective
cover

```text
Q0=P0 tensor_k A direct_sum P1 tensor_k B0 -> K
```

by sending e0 tensor a to a at vertex 0, and e1 tensor b to b
at vertex 1. Its image contains B at vertex 1 and generates
C=B+Bx+By at vertex 2.

Add the map

```text
Z tensor_k N -> K
```

which sends bar b tensor n to n at vertex 1 and bar ba' tensor n
to n at vertex 2. Together these give an actual epimorphism

```text
f:Q0 direct_sum (Z tensor_k N) -> K.               (5)
```

This is a full right-add(G_K) approximation. Old projective
source maps lift through Q0. The X_i parts of coefficient-source
maps factor through Z tensor N by the actual Hom description
in Section 1. Their P1^(m n_i) parts lift through Q0 by
projectivity. Every map from the remaining source Z is one
of the included N components. Consequently, with F=ker f,

```text
0 -> H(F) -> H(Q0) direct_sum H(Z)^s -> H(K) -> 0  (6)
```

is an exact sequence with projective middle term. Every source
in (5), and F itself, is inflated from R. Thus an R-module
splitting of F remains a literal splitting after applying H.

## 4. A terminal relation gives a direct simple return

First suppose xi belongs to Bx+By. The relevant space here is
exactly Bx+By, the image of the terminal source arrows. It need
not equal the full product BI=B(x,y,xy); a Bxy term alone
does not supply the terminal-path preimage used below.

Use the complement chosen in Section 3 to identify a directed
terminal-path subspace of Q0 e2 with

```text
F_term=B tensor_k span{c,d}.
```

An A component uses the paths ac,ad in its P0 copy, while a B0
component uses c,d in its P1 copy. The restriction of f to this
space is

```text
mu(b tensor c)=bx,       mu(b tensor d)=by.        (7)
```

Choose w in F_term with mu(w)=xi. Then

```text
sigma=(w,-bar ba' tensor xi) in F                 (8)
```

is killed by rad R. The paths ac,ad,c,d all have zero action
by the coefficient ideal, and their terminal vertex has no
outgoing directed arrow. The Z component is also terminal.

We construct a retraction onto this S2 section. For n in N,
write n=a_n+b_n according to B=A direct_sum B0. Let its
directed lift in Q0 e1 be

```text
ell(n)=a tensor a_n+e1 tensor b_n.
```

The directed vertex-1 kernel of f is the direct sum of the
b tensor A coordinates and the relations

```text
(-ell(n),bar b tensor n),       n in N.            (9)
```

Their products by c,d have terminal projection contained in

```text
F_N=N tensor_k span{c,d} <= F_term.               (10)
```

The b tensor A coordinates yield ba' or coefficient rows.
The a' products of (9) occupy distinct aa' or a' coordinates
and the Z coordinates. Coefficient-row products stay in
coefficient rows, as do products originating in the vertex-0
kernel. Hence (10) contains the full F_term projection of
F rad R.

Since NI=0, mu kills F_N. But mu(w)=xi!=0, so w is outside
F_N. Choose a functional l:F_term->k with l(F_N)=0 and
l(w)=1. Compose terminal-coordinate projection on F with l,
and set the map to zero at vertices 0 and 1. The preceding
radical calculation proves that this is an R-map p:F->S2.
Equation (8) gives p(sigma)=1. Therefore

```text
S2 is an actual direct summand of F,
Omega H(K) contains S_old stably.                 (11)
```

Combining (4) and (11) gives Omega^3 S_old containing
S_old^3 stably, and forces infinite projective dimension.

## 5. The complementary case splits an identity chain

Suppose xi is not in Bx+By. Since C=B+Bx+By, choose a
functional p2:C->k with p2(xi)=1 and p2(Bx+By)=0.
Use its restrictions to B and A at vertices 1 and 0. These
three maps commute with the inclusions a,a', kill the c,d
images, and give an R-retraction K->A_xi. Thus

```text
K=A_xi direct_sum K_rest.                         (12)
```

The full approximation of A_xi is P0 direct_sum Z->A_xi,
with e0 mapping to xi at vertex 0 and the two Z basis vectors
mapping to xi at vertices 1 and 2. Every X_i map factors Z,
and every projective source part lifts through P0, so the
approximation is full for the actual G_K.

Its ordinary kernel is rad P0. Explicitly, send

```text
p |-> (-p,delta(p)),
delta(a)=bar b,       delta(aa')=bar ba',
delta(b)=0,          delta(coefficient rows)=0.
```

The next map (a,b):P1^2->rad P0 is again full: X_i and Z
maps have coefficient-row image and lift through a, while
the source P1 parts are projective. Its actual ordinary
kernel is J1 direct_sum S2^2, as in the cited source maps.
Therefore

```text
Omega^2 H(A_xi) contains S_old^2 stably.            (13)
```

Equations (4), (12), and (13) give Omega^4 S_old containing
S_old^6 stably. This also proves infinite projective dimension.

## 6. Conclusion and exact boundary

The two cases in Sections 4 and 5 exhaust every nonzero xi
provided by (3). They prove singularity in the entire negative-unit
semisimple-core boundary. Equation (1) excludes finite global
dimension in all remaining semisimple-core cases. Consequently

```text
gldim Lambda=infinity whenever N is semisimple,
for every m and every A<=B<=T^m in this specified compiler.
```

This uses the actual source approximation with both P0 and P1
summands, not the equal-row approximation with only P0 sources.
No statement is made here about a nonsemisimple core: in that
case the relations in (9) can have nonzero c,d images, which
is precisely where the terminal-retraction argument changes.
