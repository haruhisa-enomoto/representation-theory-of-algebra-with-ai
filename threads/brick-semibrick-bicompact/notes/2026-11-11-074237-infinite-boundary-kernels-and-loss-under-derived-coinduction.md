# Infinite boundary kernels and loss under derived coinduction

Date: 2026-11-11T07:42:37+09:00
Agent: OpenAI Codex
Status: proved/agent over algebraically closed fields of characteristic zero; not independently audited or owner-checked

The [residual-semibrick theorem](2026-11-11-072508-hereditary-heart-transfer-and-residual-semibricks.md)
forces bounded infinite semibricks inside both adjoint kernels of a
bicompact counterexample. The following example shows that such a
semibrick can occur even for a functorially finite pair. Its first derived
coinduction images are decomposable and take only finitely many
isomorphism types. Thus neither general kernel brick-discreteness nor
transfer of the semibrick by this derived functor supplies the missing
step in Asai's conjecture.

All modules are finite-dimensional right modules. Put d_k=Hom_k(-,k),
and use H=F*T[-1] for the HRS heart.

## 1. What the first derived adjoints do represent

Let A -> B be a homomorphism of finite-dimensional algebras. If
X tensor_A B=0, then for every B-module N there is a natural isomorphism

```text
Ext^1_A(X,Res N) = Hom_B(Tor_1^A(X,B),N).                (1)
```

If Hom_A(B,Y)=0, then there is a natural isomorphism

```text
Ext^1_A(Res N,Y) = Hom_B(N,Ext^1_A(B,Y)).                (2)
```

No projective-dimension bound on B over A is needed. For (1), derived
tensor has no degree-zero cohomology, its degree -1 cohomology is
Tor_1(X,B), and its truncation in degrees at most -2 has no maps to
N[1]. Derived tensor-restriction adjunction gives (1). For (2), derived
coinduction starts in degree 1. After shifting by 1, its degree-zero
cohomology is Ext^1_A(B,Y), and its positive truncation has no maps from
the degree-zero module N. Restriction-derived coinduction adjunction
gives (2). These arguments may be taken in the unbounded derived
categories; the indicated truncation orthogonality uses only one degree.

These representability statements, and the earlier nonzero detection,
do not assert full faithfulness of either derived functor on its kernel.
The example below makes that distinction explicit.

## 2. A four-vertex canonical boundary

Let k be algebraically closed of characteristic zero, and let A=kQ for

```text
0 <-a- 1 ==b,z==> 2 <-c- 3.
```

There are no paths of length two and dim A=8. Denote the projectives,
injectives and ordinary simples by P_i,I_i,S_i. Define E by dimension
vector (1,4,2,2) and the following row-action matrices:

```text
a = (-1,0,0,-1)^t,
b = ((1,0),(0,0),(0,1),(0,0)),
z = ((0,0),(1,0),(0,0),(0,1)),
c = identity_2.
```

Thus each ordered pair in b or z is a row. Define U,V,J by the exact
sequences

```text
0 -> U -> E -> I0 -> 0,
0 -> V -> E^2 -> I2 -> 0,
0 -> J -> I2 -> S3 -> 0.                               (3)
```

The first two maps onto injectives are the full right add(E)
approximations: Hom(E,I0) has dimension one and Hom(E,I2) dimension two.
Changing their bases gives isomorphic kernels. The last map is the
nonzero map onto S3. Their dimensions are

```text
E: (1,4,2,2),    U: (0,3,2,2),
V: (2,6,3,3),    J: (0,2,1,0).
```

J has b=(1,0)^t and z=(0,1)^t. In the order E,U,V,J the Hom matrix is

```text
1 0 0 0
1 1 0 0
2 0 1 0
0 0 0 1.
```

Each module is rigid. Moreover Ext^1_A(E,U)=Ext^1_A(E,V)=Ext^1_A(E,J)=0.
The only nonzero degree-one extension space between these four modules
is Ext^1_A(J,V), of dimension one. These finite claims follow by solving
the arrow-compatibility equations and using the hereditary Euler form.
The fixed rational verifier below checks the maps, kernels and entire
Hom and Ext matrices exactly. Their ranks and the exact sequences are
unchanged by extension from Q to k.

The lower label is E, and the upper labels are U,V,J. To verify that
this is the complete canonical pair, first note that the Hom matrix and
cross-Ext vanishing make {E} union {U,V,J}[1] a semibrick pair. Also E
occurs in the exact sequence

```text
0 -> E -> I0 direct-sum I2^2 -> S1 -> 0,                (4)
```

where the epimorphism is the full right add(I0,I2)-approximation of S1.
Sequences (3) recover I0,I2,S3 from the four labels, and (4) then
recovers S1. These are all four indecomposable injectives. Since A is
hereditary, the labels generate D^b(mod A). The two-term simple-minded
collection dictionary therefore gives a functorially finite torsion
pair (T,F), with exactly these labels and

```text
T=T(E),                 F=E^perp=F(U,V,J).              (5)
```

The boundary satisfies the two-sided assumptions used in the residual
theorem. E is faithful: all vertex spaces are nonzero, and the two
parallel arrow operators b,z are linearly independent. The other arrow
operators have different source-target blocks. Hence the eight basis
elements of A act independently.

Every map E -> P_i is zero. For P0 this follows from surjectivity of a;
for P2 from the images of b,z spanning E2. For P3 these same images first
force the vertex-2 component to vanish, and c then forces the vertex-3
component to vanish. For P1 the invertible c first forces the vertex-2
component to vanish, and b,z,a force the other components to vanish.
Thus A is in F. The full
injective Hom check gives Hom_A(I_i,U+V+J)=0 for all i, so d_k A is in T.
Equivalently, each injective is a quotient of a sum of E's, using the
epimorphisms in (3) and the maps E -> S1,S3. All four boundary labels are
nonsimple.

## 3. The double centralizer and its regular module

Put G=E+U+V+J, R=End_A(G), and B=End_R(G)^op. The Hom matrix shows that
dim R=7 and that J is an isolated vertex of R. Hence

```text
B = B0 x Mat_3(k),        dim B0=11,        dim B=20,    (6)
```

where Mat_3(k) acts on the underlying vector space of J. Define W by
dimension vector (1,1,2,2), with a=1, b=(1,0), z=(0,1), and c=identity_2.
The right A-module restrictions are

```text
(B0)_A = P0 direct-sum P3^2 direct-sum W,
B_A = P0 direct-sum P3^2 direct-sum W direct-sum J^3.   (7)
```

In particular B_A has dimension vector (2,7,7,4).

For a reproducible finite verification of (6)--(7), form the natural
R-representation on the underlying label spaces, with arrows given by
the three cross-Hom basis maps U -> E and V -> E. Its endomorphism space
has dimension 20. At vertex i of A, the i-component of B_A is
Hom_R(G,G e_i); postcomposition by each A-arrow supplies the arrow map.
The fixed verifier constructs this representation using QPA Hom spaces
and verifies its isomorphism with the second line of (7) over Q. The
isolated J factor is Mat_3(Q), whose regular restriction is J^3. Cancelling
these three copies gives the first line. This construction and the
verified rational isomorphism commute with extension to k, so the
assertions concern every stated characteristic-zero field.

## 4. An infinite semibrick killed by coinduction

For each lambda in k let X_lambda have dimension vector (0,1,1,0), with
b=1 and z=lambda. The arrow equations give

```text
End_A(X_lambda)=k,
Hom_A(X_lambda,X_mu)=0                 for lambda != mu.
```

These modules form an infinite semibrick. They all belong to F, since
c on E is invertible: in a map E -> X_lambda its vertex-3 component
vanishes, forcing the vertex-2 component to vanish, and b=1 on the
target then forces its vertex-1 component to vanish. Their only nonzero
proper quotient is S1, which belongs to T. Hence they are relative
F-simple.

They are all in the coinduction kernel:

```text
Hom_A(B,X_lambda)=0.                                    (8)
```

Use (7). There are no maps from P0 or P3 because the target is zero at
their top vertices. A map W -> X_lambda is zero by the same invertible-c
argument used for E. For a map J -> X_lambda, writing its vertex-2
component as s, the two arrow equations require its vertex-1 row to be
both (s,0) and a row whose lambda multiple is (0,s). Therefore s=0
and the whole map is zero. This proves (8) for every parameter, including
zero; it is not inferred from finitely many sampled parameters.

Nevertheless all X_lambda have H-length eight. Indeed the pair is
functorially finite, so H is a length heart. Its simple classes form a
basis of K_0(mod A), and the dimension-vector identity is

```text
[X_lambda] = -4[E] + [U] + 2[V] + [J].                  (9)
```

Since the H-simples are E[-1],U,V,J, the multiplicities are 4,1,2,1.
Thus kernel membership, relative simplicity and a bounded infinite
semibrick do not by themselves identify an infinite-heart-length family.

## 5. Derived coinduction loses the family

Let F1(Y)=Ext^1_A(B,Y), with its right B-action by precomposition with
left multiplications on B. For every lambda, (7) and the hereditary
Euler form give

```text
dim Ext^1_A((B0)_A,X_lambda) = dim Ext^1_A(W,X_lambda) = 1,
dim Ext^1_A(J,X_lambda) = 1,
dim F1(X_lambda) = 4.                                  (10)
```

For W and J the Hom spaces are zero by the preceding calculation, and
their Euler pairings with (0,1,1,0) are both -1. P0 and P3 are projective.

The central product (6) splits F1(X_lambda) into a one-dimensional
B0-module and a three-dimensional Mat_3(k)-module. Both are simple.
Consequently F1(X_lambda) is decomposable with endomorphism algebra
k x k. There are only finitely many possible one-dimensional B0-simple
modules and only one Mat_3(k)-simple. Thus the images F1(X_lambda) take
only finitely many isomorphism types, although the X_lambda are pairwise
nonisomorphic. Moreover any two images have a nonzero Hom through their
common Mat_3(k)-simple summand, even when lambda != mu.

This refutes brick preservation, Hom-orthogonality preservation and
reflection of isomorphism classes for first derived coinduction on K_F.
The dual opposite-algebra example gives the corresponding failures for
Tor_1(-,B) on K_T. The elementary representability statements (1)--(2)
and nonzero detection remain valid.

Taking the direct product of the example and its opposite dual pair
gives a functorially finite pair with bounded infinite semibricks in
both adjoint kernels simultaneously, still with faithful boundary,
A in F and d_k A in T. Thus even simultaneous infinitude is not a
converse to the residual-semibrick obstruction. No connected version
of that additional product assertion is claimed.

## Certificate and canonical implications

The fixed [verifier](../../../experiments/brick-semibrick-bicompact/verify_infinite_boundary_kernel.py)
uses exact QPA operations over Q, with no search. Its local certificate
is `data/brick-semibrick-bicompact/infinite-boundary-kernel.json`; the
[manifest](../../../results/brick-semibrick-bicompact/infinite-boundary-kernel.md)
gives the regeneration command and expected invariants. The all-parameter
semibrick, vanishing, Euler and collapse arguments are Sections 4--5,
not an extrapolation of the two rational parameter checks in the verifier.

Claim 179's necessary obstruction and sufficient finiteness test remain
valid. Add the limitation that the kernels may contain bounded infinite
semibricks even for functorially finite pairs, and that first derived
adjoints do not transfer their brick structure. The route must retain
infinite heart length, or the extension data lost by these functors.
This is an obstruction to two proposed proof steps, not a counterexample
to Asai or a resolution of any full network target.
