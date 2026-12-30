# Finite cokernel tests do not certify bicompactness

Date: 2026-11-11T09:21:24+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

The finite epimorphism in Claim 180 is constructed from an already
bicompact pair. The converse cannot be obtained by checking its two
cokernel memberships. This remains false after adding faithfulness,
cross-Ext vanishing, both regular-module memberships, a unimodular
dimension matrix, and two-sided derived spanning.

Here is an explicit example over every field k. All modules are right
modules, with row actions. It is not a counterexample to Asai: the two
generated classes do not form a torsion pair. Its controller orbits are
not open, so it also does not refute the restricted open-controller
uniform-bound criterion of Claim 170.

## The controllers and epimorphism

Let A be the path algebra of the three-arrow Kronecker quiver

```text
0 --p,q,r--> 1.
```

It has dimension five. Define

```text
D: dimensions (1,2),  p=(1,0), q=(0,1), r=(0,0),
U: dimensions (1,1),  p=0,     q=0,     r=1.
```

Their Hom and Ext matrices, in order D,U, are

```text
Hom = [1 0],       Ext^1 = [2 0].
      [0 1]               [3 2]
```

For Hom, the arrow equations give the assertions directly. For Ext,
use the hereditary Euler form

```text
chi((a,b),(c,d)) = ac+bd-3ad.
```

Thus D,U are orthogonal bricks and Ext^1_A(D,U)=0. They are nonsimple.
Their joint action gives an injection

```text
A -> E=Mat_3(k) times Mat_2(k).
```

Write d_ij and u_ij for the matrix units in the two factors, indexing
from zero. The injection is

```text
e_0 -> d_00+u_00,       e_1 -> d_11+d_22+u_11,
p   -> d_01,           q   -> d_02,             r -> u_01.
```

These five elements are linearly independent. This is the boundary
double centralizer of G=D direct-sum U, since End_A(G)=k times k.
Its natural module over this semisimple endomorphism algebra is tilting.

The map A -> E is already a ring epimorphism: every finite E-module
restricts to a sum of D and U, and the displayed Hom matrix proves
fullness on all such sums. Equivalently, tensor-restriction adjunction
gives E tensor_A E=E. Over E the two blocks define the functorially
finite pair (add D,add U), with D and U as its canonical labels.

## The right cokernel belongs to T(D)

Put C=E/A. Its vertex-zero part has basis

```text
x_0=[d_00], x_1=[d_10], x_2=[d_20], x_3=[u_10],
```

and its vertex-one part has basis

```text
y_0=[d_11], y_1=[d_12], y_2=[d_21], y_3=[d_22].
```

The omitted diagonal classes satisfy [u_00]=-[d_00] and
[u_11]=-[d_11]-[d_22]. The nonzero arrow actions are

```text
x_1 p=y_0,  x_1 q=y_1,
x_2 p=y_2,  x_2 q=y_3,
x_3 r=-y_0-y_3.
```

In particular x_0 spans a direct summand S_0. Write C=S_0 direct-sum Z.
The part of Z on x_1,x_2 and all four y's is D^2, and its quotient is
S_0. Therefore

```text
0 -> D^2 -> Z -> S_0 -> 0.
```

Since S_0 is a quotient of D, both Z and C lie in T(D). This is an
explicit finite filtration, not an inference from Hom(C,U)=0.

## The left cokernel dual belongs to F(U)

The trace pairing identifies d_k(_E E) with E_E. Under this pairing,
d_k(_A C) is the annihilator of the five displayed basis elements of A.
Its vertex-zero part is spanned by v=d_00-u_00. A basis of its
vertex-one part is

```text
d_01, d_02, u_01, d_11-u_11, d_12, d_21, d_22-u_11.
```

The arrow actions on v are p -> d_01, q -> d_02 and r -> -u_01.
Consequently, with P_0 the ordinary projective at vertex zero,

```text
d_k(_A C) = P_0 direct-sum S_1^4.
```

There is an exact sequence 0 -> S_1^2 -> P_0 -> U -> 0, and S_1
embeds in U. Hence d_k(_A C) belongs to F(U).

The same sequence gives A=P_0 direct-sum S_1 in F(U). Also d_k A
belongs to T(D). To see the latter directly, the injectives are S_0
and I_1 of dimension (3,1), with p,q,r the three coordinate maps.
The submodule of I_1 on the first two source coordinates and its sink
is a quotient of D^2; the quotient of I_1 by it is S_0. Both injectives
therefore belong to T(D).

Thus both regular-module hypotheses and both cokernel memberships
from the faithful boundary construction hold for these controllers.

## A two-dimensional witness survives

For (a,b) in k^2 minus {(0,0)}, let X_(a,b) have dimensions (1,1) and

```text
p=a, q=b, r=1.
```

For an arbitrary representation X, the arrow equations identify
Hom_A(D,X) with ker(r:X_0 -> X_1). They identify Hom_A(X,U) with
the dual of coker((p,q):X_0 direct-sum X_0 -> X_1).
Hence every displayed X_(a,b) satisfies

```text
Hom_A(D,X_(a,b))=0=Hom_A(X_(a,b),U).
```

It is a nonzero common-orthogonal module. Thus

```text
T(D) is properly contained in {}^perp U,
F(U) is properly contained in D^perp.
```

The two classes T(D),F(U) are not a torsion pair. The witness dimension
two is minimal: S_0 receives a nonzero map from D, and S_1 maps
nontrivially to U. Distinct parameters give orthogonal bricks, by the
r equation and then the p,q equations. Over an infinite field this
also supplies an infinite common-orthogonal semibrick of fixed dimension.

The controllers themselves have self-Ext dimension two. Their orbits
have codimension two in the respective affine representation spaces,
so they are not open. No conclusion about the open-controller condition
follows from this example.

## Numerical and derived spanning do not remove the witness

The two dimension vectors (1,2),(1,1) form an integral basis. Nonetheless
G is not a classical generator of D^b(mod A). Indeed Filt(D,U) is the
wide subcategory associated with this semibrick. Every one of its
nonzero modules has dimension (s+t,2s+t), for nonnegative s,t not both
zero, so neither ordinary simple belongs to it. Over a hereditary algebra,
the bounded complexes with cohomology in this wide subcategory form a
thick subcategory containing G. They do not contain the ordinary simples.

On the other hand G is a two-sided derived spanning object. If a module
X has dimension (a,b), then the equations

```text
chi(D,X)=a-b=0,          chi(U,X)=a-2b=0
```

force X=0; so do

```text
chi(X,D)=2b-5a=0,        chi(X,U)=b-2a=0.
```

These necessary equations hold whenever the corresponding Hom and Ext
spaces vanish. Every bounded complex over hereditary A splits as the
sum of its shifted ordinary cohomology modules. Thus both derived
orthogonals of G are zero. Two-sided spanning and an integral basis
still do not certify bicompactness or thick generation.

For completeness, the epimorphism is not homological. Since
E_A=D^3 direct-sum U^2 and d_k(_A E) has the same restriction,

```text
dim Tor_1^A(E,E)=44,
C tensor_A C=0,          dim Tor_1^A(C,C)=52.
```

The Euler calculations are 13-chi((5,8),(5,8))=44 and
-chi((4,4),(1,7))=52; the required latter Hom vanishing follows either
from the displayed module matrices or from the epimorphism. All higher
Tor groups vanish because A is hereditary.

## Verification and consequence for the active route

The fixed QPA verifier is
`experiments/brick-semibrick-bicompact/verify_epimorphism_cokernel_test_failure.py`.
It checks the action embedding, both cokernel decompositions, both finite
membership tests, both regular-module memberships, the Hom/Ext matrices,
two witness parameters, minimal witness dimension, and the Tor dimensions
over Q. The explicit argument above works over every field.

Run:

```text
uv run python experiments/brick-semibrick-bicompact/verify_epimorphism_cokernel_test_failure.py --write
```

The [manifest](../../../results/brick-semibrick-bicompact/epimorphism-cokernel-test-failure.md)
records versions and the local certificate.

Claim 180 remains a construction from a bicompact pair. Its finite
cokernel memberships, even with the extra properties checked here,
cannot replace the common-orthogonal exclusion. In particular they do
not make bicompactness a constructible condition and do not complete
the finite-field specialization proof of full Asai. The canonical
open-orbit condition and the actual exclusion of common-orthogonal
modules remain substantive missing hypotheses in such a converse.
