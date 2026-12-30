# Hereditary heart transfer and semibricks in the adjoint kernels

Date: 2026-11-11T07:25:08+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let A be finite-dimensional over an algebraically closed field k, and use
finite-dimensional right modules. Let (T,F) be bicompact with A in F,
canonical lower labels D_i and upper labels U_j, and H=F*T[-1]. Put
G=direct-sum(D_i,U_j), R=End_A(G), and B=End_R(G)^op. We use the
[natural tilting and transfer theorems](2026-11-11-062743-tilted-boundary-transfer-and-the-cokernel-obstruction.md)
at their recorded agent-proof status. In particular B has a functorially
finite pair (T_B,F_B) with the same labels, and restriction gives an exact
functor H_B -> H, where H_B=F_B*T_B[-1].

## 1. Restriction is fully faithful on the entire heart

**Theorem.** H_B is equivalent to the finite-dimensional representations
of the bipartite quiver with vertices U_j and D_i[-1], and
dim Hom_A(U_j,D_i) arrows from U_j to D_i[-1]. Restriction H_B -> H is
fully faithful. Its essential image consists exactly of the extensions

```text
0 -> V_D -> E -> V_U -> 0,
V_D in add(D_i[-1]),       V_U in add(U_j).                 (1)
```

Neither faithfulness of G_A nor d_k A in T is needed for this assertion.
The image is not asserted to be extension-closed in H.

Proof. By the transfer theorem G_B is tilting of projective dimension at
most one. The simple objects of H_B are U_j and D_i[-1]. Its degree-one
extension spaces between simples are

```text
Ext^1_H_B(U_j,U_l) = 0,
Ext^1_H_B(D_i[-1],D_h[-1]) = 0,
Ext^1_H_B(D_i[-1],U_j) = Ext^2_B(D_i,U_j) = 0,
Ext^1_H_B(U_j,D_i[-1]) = Hom_B(U_j,D_i).
```

Here degree-one extensions in a heart are the corresponding shifted Hom
spaces in its ambient derived category. The heart of a functorially
finite torsion pair is a finite-dimensional module category. Its basic
algebra consequently has the displayed Gabriel quiver. This quiver has
no paths of length two, so its admissible ideal of relations is zero.
It is hereditary, and every object has (1), with the D-vertex part as
subobject and the U-vertex part as quotient.

The canonical semibrick-pair conditions over A give

```text
Hom_H(V_D,V_U) = Ext^1_A(D,U) = 0,
Hom_H(V_U,V_D) = 0.
```

Every morphism between objects of the form (1) therefore preserves their
displayed subobjects and induces a pair of maps on V_D,V_U. That pair
determines the morphism uniquely: the difference of two lifts factors
through a map V_U -> V_D', which is zero. A lift exists exactly when the
pushout and pullback of the two extension classes agree. Both the endpoint
Hom spaces and the extension-class spaces

```text
Ext^1_H(V_U,V_D') = Hom_A(U,D')
```

are unchanged by restriction, since End_B(G)=End_A(G). Thus a pair lifts
over A exactly when it lifts over B, proving fullness and faithfulness.
The same equality of extension-class spaces shows that every extension
(1) over A is in the image. This proves the theorem.

It follows already under these one-sided hypotheses that every A-linear
map between B-modules is B-linear if its source belongs to T_B or its
target belongs to F_B. For two torsion objects, shift both by -1 and use
heart fullness; for two torsion-free objects use it without shifts. In
the first general case a map factors through the B-torsion part of its
target, and in the second through the B-torsion-free quotient of its
source. Restriction preserves those torsion decompositions.

This weakens the hypotheses of the corresponding fullness assertion in
the [two-sided transfer note](2026-11-11-070627-two-sided-boundary-tensor-annihilation.md).
It does not extend fullness to arbitrary ordinary B-modules.

## 2. The two kernels and their first derived functors

Write d_k=Hom_k(-,k), and define full subcategories of mod A by

```text
K_T = {X : X tensor_A B=0} = {}^perp d_k(_A B),
K_F = {Y : Hom_A(B,Y)=0} = (B_A)^perp.                    (2)
```

These are respectively a torsion class and a torsion-free class. They
are automatically contained in T and F. Indeed, tensor-restriction
adjunction shows that X in K_T has no maps to any restricted B-module,
in particular to any U_j. A module Y in K_F receives no maps from any
restricted B-module: each such module is a quotient of a sum of B's.
In particular Hom_A(D_i,Y)=0. The boundary orthogonal descriptions of
T and F give the inclusions.

There is also first-degree detection, without assuming finite projective
dimension of B over A:

```text
0 != X in K_T  implies  Tor_1^A(X,B) != 0,
0 != Y in K_F  implies  Ext^1_A(B,Y) != 0.                (3)
```

For the first statement, X[-1] has a simple quotient in H. It cannot
have quotient D_i[-1], because Hom_A(X,D_i)=0. Thus
Ext^1_A(X,U_j) is nonzero for some j. Embed U_j in a finite sum of
d_k(_B B), as a B-module. Its cokernel Q is a B-module, so Hom_A(X,Q)=0.
The long exact sequence embeds this nonzero extension group into
Ext^1_A(X,d_k(_A B)^m). Tensor-Ext duality proves the first assertion.
For the second, a simple subobject of Y cannot be an U_j, so some
Ext^1_A(D_i,Y) is nonzero. A B-projective presentation B^m -> D_i has
a B-module kernel K, and Hom_A(K,Y)=0. Hence this extension group embeds
in Ext^1_A(B^m,Y), proving the second assertion.

The kernels need not be zero. Nor are (3) exact equivalences of categories
or assertions that all higher derived functors vanish.

## 3. Infinite relative simples must lie in the kernels

For the rest of this section assume also that G_A is faithful and
d_k A belongs to T. Let d_D=max_i dim_k D_i and d_U=max_j dim_k U_j.
The trivial zero-algebra case may be omitted; under the present
two-sided assumptions both boundaries of a nonzero algebra are nonempty.

**Theorem.** A relative T-simple X with X tensor_A B nonzero has finite
H-length after shifting by -1. A relative F-simple Y with Hom_A(B,Y)
nonzero has finite H-length. These lengths have a uniform bound as X
and Y vary. Consequently, if the pair is not functorially finite, then

* K_T contains an infinite semibrick of one dimension vector, consisting
  of relative T-simples of infinite shifted H-length and dimension at
  most d_D;
* K_F contains an infinite semibrick of one dimension vector, consisting
  of relative F-simples of infinite H-length and dimension at most d_U.

In particular, absence of such a bounded infinite semibrick on either
kernel suffices for functorial finiteness. Finitely many brick classes in
each dimension through the corresponding bound is a stronger sufficient
condition. No such finiteness is established for general A.

Proof. The two-sided transfer gives an ordinary epimorphism
eta_X:X -> Z=X tensor_A B, with Z in T_B. If Z is nonzero, its kernel K
is a proper submodule of X. Relative T-simplicity says K is in F. The
ordinary exact sequence gives the exact sequence in H

```text
0 -> X[-1] -> Z[-1] -> K -> 0.                          (4)
```

Since Z[-1] is the restriction of a finite-length H_B-object, so is
X[-1] of finite H-length.

Dually evaluation gives a monomorphism V=Hom_A(B,Y) -> Y with V in F_B.
If V is nonzero, Y/V is a proper quotient of the relative F-simple Y
and therefore belongs to T. Thus

```text
0 -> (Y/V)[-1] -> V -> Y -> 0                           (5)
```

is exact in H, proving finite H-length of Y.

For the uniform bound, let h:K_0(mod B) -> Z be the additive functional
that takes value one on every H_B-simple class, using the bounded-heart
identification of Grothendieck groups. In the basis of ordinary B-simple
classes it has finitely many integer coefficients. Put c equal to the
maximum of their absolute values. Length in H_B is h on H_B-objects.
Consequently

```text
length_H(X[-1]) <= length_H_B(Z[-1]) <= c dim_k X <= c d_D,
length_H(Y) <= length_H_B(V) <= c dim_k Y <= c d_U.
```

Restriction preserves the length here because it is exact and takes
each H_B-simple to its corresponding H-simple. The ordinary dimension
inequalities follow from the epimorphism and monomorphism above.

The [acyclic dependency theorem](2026-11-11-001234-finite-field-asai-by-matrix-evaluation.md#no-proper-self-subquotients-and-no-dependency-cycles)
gives, for a nonlength H, infinitely many pairwise nonisomorphic
infinite-length relative simples on each side. By (4) and (5) all lie
in the respective kernels. Their dimensions are bounded by d_D and d_U.
Choose infinitely many of one dimension vector on each side. Every
nonzero map between relative T-simples is epic, and between relative
F-simples is monic. At equal dimensions it is an isomorphism. These
families are therefore semibricks, as claimed.

## 4. The kernels in the fixed six-vertex example

Use the all-field type-A6 example from the
[boundary-cokernel note](2026-11-11-064650-the-boundary-cokernel-needs-both-labels.md).
Its arrows are a:1->0, b:1->2, c:3->2, d:3->4, e:5->4. The labels are
D0=[0,1], D1=[3,5], D2=[1,2], U0=[4,5], U1=[0,3], U2=[3,4].
Let S_v be the ordinary simple at vertex v and P1=[0,2]. Then

```text
K_T = add(S1),             K_F = add(S0,P1,S2),
dim Ext^1_A(S1,S0) = dim Ext^1_A(S1,P1)
                  = dim Ext^1_A(S1,S2) = 1.             (6)
```

Thus the kernels are not Ext^1-orthogonal, and K_F is not closed under
ordinary quotients: P1 surjects onto S1, which is not in K_F. In
particular K_F is not the full module category of a quotient of A under
the ordinary inclusion functor.

Here is an all-field verification, without relying on a census. The
matrix-unit description of B gives

```text
B_A = S4 + U0 + U2 + [2,3]^2 + U1^2 + D2^2,
d_k(_A B) = S5 + D1 + S3 + U1^2 + D2^2 + D0^2.          (7)
```

For the first line group matrix units by their fixed row in each of the
H, K and L blocks; for the second group them by their fixed column before
dualizing. Each group is the indicated thin interval.

The second line contains the A-injectives I0=D0, I3=S3, I4=D1 and I5=S5.
Hom_A(X,d_k(_A B))=0 therefore forces X0=X3=X4=X5=0. On the remaining
arrow 1->2, D2 detects X2, so X2=0 as well. Conversely S1 has no maps
to any summand in that line. This proves the K_T formula.

In the first line S4 and U0 are P4 and P5, forcing Y4=Y5=0 for
Y in K_F. Then Hom_A([2,3],Y)=0 forces Y3=0. For a representation on
vertices 0,1,2, direct arrow compatibility gives

```text
Hom_A(U1,Y) = ker(b:Y1 -> Y2),
Hom_A(D2,Y) = ker(a:Y1 -> Y0).
```

Thus a and b must both be injective. Choosing bases for their two images
decomposes Y as P1^(dim Y1), S0^(dim Y0-dim Y1), and
S2^(dim Y2-dim Y1). The converse follows from the same Hom formulas.
The three Ext dimensions in (6) follow from the hereditary Euler form;
the corresponding Hom spaces are zero and the Euler values are -1.

All these kernel objects have finite H-length. In fact

```text
length_H(S1[-1])=5,   length_H(S0)=4,
length_H(P1)=3,       length_H(S2)=4.
```

The earlier note gives length_H(S3[-1])=2. The ordinary sequences

```text
0 -> P1 -> U1 -> S3 -> 0,
0 -> S0 -> P1 -> D2 -> 0,
0 -> S2 -> P1 -> D0 -> 0,
0 -> S0 -> D0 -> S1 -> 0
```

give the displayed lengths by H-cohomology. They also distinguish the
nonzero kernels from an actual infinite-heart-length obstruction.

The hereditary heart image from Section 1 is not extension-closed even
here. One has Ext^1_A(U1,U0)=k but Ext^1_B(U1,U0)=0. A nonsplit extension
of these upper labels in F therefore gives an H-object outside the image:
if it were in the image, fullness would lift its short exact sequence to
H_B, where it splits.

The [fixed verifier](../../../experiments/brick-semibrick-bicompact/verify_boundary_cokernel.py)
checks (7), the indicated kernel generators, the three Ext dimensions,
and the four exact sequences over GF(5). Its
[manifest](../../../results/brick-semibrick-bicompact/boundary-cokernel.md)
records the certificate extension. The general classification in (6)
uses the all-field argument above, not extrapolation from that field.

## Canonical implications

Strengthen Claim 179 with hereditary, fully faithful heart restriction,
the weaker hypotheses for ordinary partial fullness, and the bounded
semibrick obstruction inside each adjoint kernel. The earlier general
dimension descent remains valid, but relative simples now lie in the
kernels without any descent. Controlling these kernel semibricks is a
more specific next target. The example excludes Ext^1-orthogonality and
ordinary quotient-category interpretations of the kernels. It does not
refute Asai, and neither the full goal nor a new unrestricted implication
is resolved here.
