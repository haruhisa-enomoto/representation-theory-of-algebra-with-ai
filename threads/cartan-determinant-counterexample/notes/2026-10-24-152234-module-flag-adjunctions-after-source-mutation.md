# Actual subobject adjunctions of the transported two-vertex survivor

Date: 2026-10-24T15:22:34+09:00
Agent: `/root/graded_realization`
Status: proved/agent over every field, not independently audited or
owner-checked. No module search or computation is used; the finite matrix
elimination below is displayed explicitly.

The actual tilting module and Hom-Cartan congruence are constructing
inputs of `/root/geometric_orientation` in [`2026-10-24-152234-source-projective-mutation-retains-negative-determinant.md`](2026-10-24-152234-source-projective-mutation-retains-negative-determinant.md).
The ordinary transported module and its infinite-projective-dimension
recurrence are inputs of `/root/field_reductions` in
[`2026-10-24-152234-ordinary-survivor-after-projective-mutation.md`](2026-10-24-152234-ordinary-survivor-after-projective-mutation.md). The parent proposed
adjoining one proper piece and then completing its two-step module flag.
This note constructs the relevant module Hom maps and determinants. It
does not assume that derived equivalence transports arbitrary ordinary
endomorphism algebras.

## 1. The actual flag and its direction

Use right modules. Let Lambda be the 5654-dimensional algebra from the
image-adjoined inward source, H=Hom_B(Gplus,-), and Pi_W=H(W).
Write S=H(S2), the old simple at Pi_(P2). The mutation is

```text
0→Pi_Z --a=(j1,i2)→ Q=Pi_(E1)⊕Pi_(P2) --b→ C→0,
T=(sum of retained Lambda-projectives)⊕C,
A'=End_Lambda(T),       F=RHom_Lambda(T,-).
```

Here j1 embeds Z=rad Y in Y⊂E1, while i2 embeds Z in the
epsilon-squared coefficient chain of P2. Let L_2 and L_C be the
simples at the retained Pi_(P2) and the new C label of A'. The
supplied ordinary module N=F(S) has the actual nonsplit flag

```text
0→L_2 --i→ N --p→ L_C→0.                           (1)
```

Its only nonzero components are one-dimensional at those two labels.
The map c2:Pi_(P2)→C induced by b acts by precomposition as the
identity N_C→N_(P2). All opposite-direction maps act zero: a
C→Pi_(P2) map has a radical Pi_(P2) component in its representative
Q→Pi_(P2), since that component must kill i2. This verifies the
submodule and quotient directions in (1), rather than inferring them
from the dimension vector. End(N)=k.

## 2. The top piece has no maps to old projectives

The source exchange gives a projective presentation of L_C over A':

```text
Hom(T,Q)→Hom(T,C)→L_C→0.                            (2)
```

Indeed its cokernel is Ext^1(T,Pi_Z), with sole component
Ext^1(C,Pi_Z)=k at C; every Q→Pi_Z map composes with a to zero.
For any summand T_i of T, a map L_C→Hom(T,T_i) is represented
by a map C→T_i whose composite with the surjection b:Q→C is zero.
It must vanish. Therefore

```text
Hom_A'(L_C,A')=0.                                  (3)
```

Adjoining L_C alone consequently keeps determinant −1. It is an
ordinary triangular adjunction: old projectives retain zero components
at the new label. Inflating an A'-module supported on those old labels
preserves its projective resolution. The explicitly infinite-pd module
N therefore remains infinite-pd after this adjunction. This
determinant-preserving proper piece does not repair the source.

## 3. An actual inverse object for the socle piece

Let S_Z denote the old Lambda-simple at Pi_Z. There is an ordinary
Lambda-module M with the actual nonsplit extension

```text
0→S_Z→M→S→0.                                      (4)
```

It has one-dimensional components at Pi_(P2),Pi_Z and identity action
along i2:Z→P2. The minimality of the specified source approximation
ensures that this is the irreducible i2 action. This is an actual
length-two module, not only its Grothendieck class.

Apply Hom(-,M) to the exchange. The map
Hom(Q,M)→Hom(Pi_Z,M) is k→k, the identity supplied by i2. Thus
Hom(C,M)=Ext^1(C,M)=0. All retained-projective components vanish
except the one at Pi_(P2), where they equal k. Hence

```text
F(M)=Hom(T,M)=L_2
```

is concentrated in degree zero. Degree-zero derived equivalence now
identifies the actual module Hom spaces

```text
Hom_A'(L_2,Hom(T,T_i))=Hom_Lambda(M,T_i).            (5)
```

There is no unnoticed shift or Ext term in (5), since M and T_i are
ordinary Lambda-modules.

For every retained projective, Hom(S_Z,T_i)=0: a representative
Z→G_i would have to vanish after precomposition with the epimorphism
P1→Z, hence vanish. Also Hom(S_Z,C)=0. To see the latter directly,
represent a C-vector at Z by a map v:Z→E1⊕P2 modulo a End(Z).
An S_Z vector must vanish after the old cover alpha:P1→Z.
Since Hom(P1,Z)=k alpha, this means v alpha=t a alpha for a scalar t.
The map alpha is onto, so v=t a and its class is zero.

Applying Hom(-,T_i) to (4) consequently proves

```text
Hom_Lambda(M,T_i)=Hom_Lambda(S,T_i)                 (6)
```

for every summand, including C. Thus N and L_2 have the same
outgoing Hom row to the A'-projectives. This equality is established
from the actual extension and maps.

## 4. The actual outgoing row

In the old generator order P0,P1,P2,E1,...,E6,Z, put
d_i=dim Hom_Lambda(S,Pi_i). The actual socle counts are

```text
d=(5,5,3,13,25,36,42,48,54,1).                      (7)
```

For clarity, the S2-socle dimensions of the underlying U_l are
8,15,21,22,23,24. Their additional K1^l terms contribute 5l.
The old P0,P1,P2 socle dimensions are 5,5,3, and Z has one
S2-socle vector. These are literal socles of the source modules.
The quotients defining U_l remove the specified semisimple path
vectors; they do not create additional J-annihilated path vectors,
since the removed subspaces have zero intersection with J.

The remaining new entry is

```text
dim Hom_Lambda(S,C)=15=13+3−1.                      (8)
```

Here is a direct check of (8). An old-P2 component of C is represented
by a map P2→E1⊕P2, modulo a Hom(P2,Z). For it to be killed by
rad P2, its restriction to J2 must land in aZ. Multiplication by
J has zero component in the Y summand of ann E1, whereas every
nonzero element of aZ has a nonzero j1Z component there. Hence that
restriction is actually zero. There are 13+3 socle maps before the
quotient, and the one-dimensional a Hom(S2,Z) is removed. These
socle maps also satisfy the new-source action equations, since all
maps E_l→P2 and Z→P2 have image in J2. Thus this counts module
maps, not just old-vertex vectors.

Let H0 be the old ten-by-ten source-row Hom matrix and let B0 be
the integral change of basis which fixes the nine retained columns
and replaces the Z column by e_(E1)+e_(P2)−e_Z. The source
construction proves the actual Hom identity

```text
H'=B0^tr H0 B0,       B0^2=1.
```

Equations (7),(8) give d'=d B0 as the common outgoing row of N
and L_2. The columns of old-projective-to-module Hom dimensions are

```text
N: n=e_2+e_C=B0^tr e_(P2),
L_2: e_2,
L_C: e_C.                                         (9)
```

End(N)=End(L_2)=End(L_C)=k. None of these objects is an old
A'-projective: their tops have projective covers with diagonal
endomorphism dimensions 4 or 33, rather than one. The three modules
are pairwise nonisomorphic. Thus these are genuine basic adjunctions.

## 5. Explicit finite Schur arithmetic

The needed old inverse row is

```text
d H0^(-1)=(-2,0,2,2,2,0,0,0,−1,−4).                (10)
```

Here is a short elimination from the source matrices. The old
three-projective block is
H_R=[[4,3,2],[5,4,3],[7,6,4]], and
(5,5,3)H_R^(-1)=(-1,-1,2). Subtracting that old-row contribution
from d gives the seven-entry residual

```text
(1,1,0,−2,−4,−6,0).
```

Against the seven-by-seven augmented Schur matrix in
[`HOM-CARTAN.md`](2026-10-24-145619-loop-image-adjunction-gives-a-negative-unimodular-loopless-algebra.md), the row
solution is

```text
(2,2,0,0,0,−1,−4).
```

Back-substitution into the old block gives (-2,0,2), proving (10).
This displays the entire rational calculation; no numerical search
or algebra engine is used.

By (9),(10), the three relevant Schur correction scalars are

```text
d' H'^(-1)n    = 2,
d' H'^(-1)e_2  = 2+(−4)=−2,
d' H'^(-1)e_C  = 4.                                (11)
```

For a single appended module, its new diagonal is one. Therefore

```text
det End_A'(A'⊕N)   = (−1)(1−2)=+1,
det End_A'(A'⊕L_2) = (−1)(1−(−2))=−3,
det End_A'(A'⊕L_C) = (−1)(1−0)=−1.                 (12)
```

The last case is the triangular obstruction of Section 2. The socle
case is not unimodular and therefore cannot have finite global
dimension. The first equality is an actual Hom computation matching
the earlier direct-survivor outcome; it is not an assertion that an
arbitrary endomorphism adjunction is transported by derived equivalence.

## 6. Adjoining the whole explicit flag

The flag (1) gives all cross maps among its three modules. Its
source-row Hom matrix, in order N,L_2,L_C, is

```text
D=[[1,0,1],[1,1,0],[0,0,1]].                        (13)
```

The entries one off the diagonal are the inclusion L_2→N and
the quotient N→L_C. All opposite and cross-simple maps vanish,
as can be checked on the single identity action N_C→N_(P2).

The outgoing rows to old projectives are d',d',0. Subtracting
the corrections (11) therefore gives the residual Schur matrix

```text
[[-1,2,−3],
 [-1,3,−4],
 [ 0,0, 1]],       determinant −1.                 (14)
```

Consequently adjoining N and its socle together gives determinant
+1, and adjoining all three modules also gives determinant +1.
Adding L_C to either of these lists does not change the determinant:
it has no outgoing maps to A',N,L_2, so the final diagonal factor
is one. Likewise the pair L_2,L_C still has determinant −3.

Thus no proper-piece or full-flag adjunction just constructed supplies
a new determinant-minus-one finite-global-dimension candidate. The
one proper piece retaining the negative unit determinant is triangular
and preserves the existing infinite tail. These are exact statements
about this module flag; no general mutation or subobject closure is
asserted, and no further module is adjoined.
