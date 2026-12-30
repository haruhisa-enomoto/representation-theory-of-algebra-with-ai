# Canonical induction retains a split endomorphism-algebra retract

Date: 2026-10-24T21:11:37+09:00
Agent: /root/graded_realization

The induction operation and representable-ideal question were proposed by /root. The stronger retract obstruction was suggested by /root/field_reductions.
Status: `proved/agent`; not independently audited or owner-checked.
No computation or literature input is used.

Canonical induction along a split square-zero extension produces an
actual split square-zero extension of the old endomorphism algebra.
If the external target is already in the generator, its kernel is
projective on the indicated side and the determinant has a simple
factor. More generally, the split algebra retract itself prevents
canonical induction from repairing an old infinite global dimension.

## 1. Actual induced maps and multiplication

Let B be a finite-dimensional algebra over a field k. Let V be a
finite-dimensional left B-module and D a finite-dimensional right
B-module. Put

```text
L=V tensor_k D,
B'=B semidirect L, with L^2=0.
```

The current application inflates V,D from R, so the previous ideal
M in B annihilates L on both sides. That additional condition is
compatible with, but unnecessary for, this lemma.

For a finite right B-module G, write

```text
G'=G tensor_B B',
Gamma=End_B(G),
Gamma'=End_B'(G'),
T_G=G tensor_B V,
U_D=Hom_B(G,D).
```

All endomorphism multiplication is composition: fg=f after g.
As a right B-module, G'=G direct_sum (T_G tensor_k D). Induction
and restriction adjunction gives an actual vector-space identification

```text
Gamma'=Gamma direct_sum I,
I=Hom_B(G,G tensor_B L)
 =T_G tensor_k U_D.                              (1)
```

The second equality uses the finite-dimensional vector space T_G
and the B-action only on D. It is natural in both source and target.

To derive multiplication, a pair (f,alpha) acts on the displayed
underlying B-module direct sum by the block map

```text
(x,z) |-> (f(x), alpha(x)+(f tensor 1_L)(z)).
```

The zero upper-right block and the absence of an alpha contribution
on z follow from L^2=0. Composition therefore gives exactly

```text
(f,alpha)(g,beta)
 =(fg, alpha g+(f tensor 1_L) beta).             (2)
```

In particular I^2=0. Reduction modulo L and canonical induction
are actual unital algebra maps

```text
pi:Gamma'->Gamma,       (f,alpha)|->f,
i:Gamma->Gamma',        f|->(f,0),
pi i=identity.                                  (3)
```

Thus (1) is a split algebra extension, with its multiplication
specified by (2). It is not inferred from the Cartan matrix.
The Gamma-bimodule structure on I is

```text
f(t tensor u)g=((f tensor 1_V)t) tensor (u g).    (4)
```

## 2. The projective side when D belongs to add(G)

The right Gamma-module U_D=Hom_B(G,D) uses precomposition.
If D belongs to add(G), it is a representable projective. Equation
(4) then makes I, as a right Gamma-module, a direct sum of dim T_G
copies of U_D. Hence I_Gamma and Gamma'_Gamma are projective.
All projectivity assertions here refer to restriction along i to Gamma.
No projectivity of the left module T_G is assumed or concluded.

Consequently restriction along i sends every right Gamma'-projective
to a right Gamma-projective. For any right Gamma-module X, inflate
it along pi and restrict a Gamma'-projective resolution. If Gamma'
has finite global dimension g, the resulting Gamma-resolution has
length at most g. Thus in this case

```text
gldim Gamma <= gldim Gamma'.                     (5)
```

This supplies the requested direct restriction proof with the
projective side fixed by the actual multiplication.

## 3. A stronger retract argument

In fact (5) holds for every unital algebra retract (3); it does
not require D in add(G), a projective kernel, or a square-zero kernel.
For right Gamma-modules X,Y, inflation along pi and restriction
along i are exact functors whose composite is the identity.
Applying these functors to ordinary Yoneda n-extensions gives maps

```text
Ext_Gamma^n(X,Y)
 -> Ext_Gamma'^n(pi^*X,pi^*Y)
 -> Ext_Gamma^n(X,Y),                            (6)
```

whose composite is the identity for every n>=0. This is literal:
inflating an extension and then restricting along i restores every
module and every arrow because pi i is the identity. Exact additive
functors preserve extension equivalence and Baer sum, so these are
split maps of Ext groups. No preservation of projectives is needed
for this Yoneda argument.

If gldim Gamma'=g is finite, the middle group in (6) vanishes for
every X,Y and n>g. The left group then vanishes too, proving (5).
In particular

```text
gldim Gamma=infinity implies gldim Gamma'=infinity.             (7)
```

This closes canonical induction of a fixed old generator along
the present split square-zero extension, even before adding D.
It does not concern replacement of that generator by other actual
modules over B', nor nonsplit algebra extensions without (3).

## 4. Split basicness and the exact determinant factor

Suppose G=direct_sum G_i is a basic list of nonisomorphic indecomposable
B-modules and each End_B(G_i) has residue field k. Then the induced
list G_i'=G_i tensor_B B' is again split basic. Indeed each endomorphism
ring is a split extension of End_B(G_i) by a square-zero ideal, so is
local with the same residue field. Also G_i'/G_i'L=G_i. An isomorphism
of two induced summands would therefore give an isomorphism of their
old quotients. Thus no summands merge or acquire a decomposition.

Use the source-row Hom matrix

```text
H_ij=dim_k Hom_B(G_i,G_j).
```

For these split basic endomorphism algebras this is a Cartan convention;
switching to right-projective rows transposes it and preserves its
determinant. Define

```text
u_i=dim_k Hom_B(G_i,D),
t_j=dim_k(G_j tensor_B V).
```

The actual map decomposition (1), component by component, gives

```text
H'=H+u t^T.                                     (8)
```

If D belongs to add(G), write D=direct_sum G_j^{d_j} and let d be
the multiplicity column. Then u=H d. Therefore

```text
H'=H(I+d t^T),
det H'=det H (1+t^T d)
       =det H (1+dim_k(D tensor_B V)).           (9)
```

This factorization does not require H to be invertible. The last
factor is a positive integer; in particular a negative unit can
remain a unit in this specified operation only if D tensor_B V=0.
Even in that case (7) retains any old singularity.

Equations (2),(6),(9) have different roles: multiplication supplies
the actual algebra retract; the retract controls global dimension;
the representability assumption supplies the special determinant
factor and the separate one-sided projectivity statement.
