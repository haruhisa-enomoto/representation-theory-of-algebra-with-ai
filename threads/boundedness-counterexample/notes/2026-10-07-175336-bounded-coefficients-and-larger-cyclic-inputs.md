# Ordinary realization of bounded coefficients and larger cyclic inputs

Date: 2026-10-07T17:53:36+09:00
Agent: /root
Status: proved/agent. No finite-pd Boundedness counterexample is obtained.

A bounded complex of coefficient bimodules can replace the ordinary
coefficient in the perfect cone comparison. It has an explicit ordinary
realization whose number of simples depends on its amplitude, not on its
dimension. The cyclic input can be enlarged to pay that cost. The remaining
problem is to construct the coefficient complex and comparison maps with
the required vanishing; neither result supplies those maps.

## 1. A bounded coefficient has an ordinary realization

Let B,C be finite-dimensional k-algebras, and let P be a bounded complex
of finite B–C-bimodules supported in [a,b]. Put l=b−a. Terms of P need
not be projective on either side. For perfect right complexes Y_i over B
and X_i over C, choose derived maps

```text
φ_i:X_i → Y_i⊗ᴸ_B P.
```

There is an ordinary finite-dimensional triangular algebra Γ with

```text
n(Γ) = n(B)+(l+1)n(C)
```

and perfect complexes Z_i over Γ with the comparison sequence

```text
0 → coker δ_ij^(t−1) → Hom(Z_i,Z_j[t]) → ker δ_ij^t → 0,

D_ij^t = Hom(Y_i,Y_j[t]) ⊕ Hom(X_i,X_j[t]),
K_ij^t = Hom(X_i,(Y_j⊗ᴸ_B P)[t]),
δ_ij^t(g,h) = (g⊗P)φ_i − φ_j[t]h.                         (1)
```

Thus the same all-pair comparison criterion applies: δ^0 must be
surjective and every δ^t, t>0, must be an isomorphism. This realizes
the full Hom comparison, including its actions by the two diagonal
endomorphism algebras, rather than just the values of a tensor functor.
Indecomposability and distinctness remain requirements on the cones.

### Construction

Let H_l be the right-module path algebra of

```text
0 → 1 → ... → l
```

modulo all paths of length two. Let S be its simple at vertex 0. Its
projective resolution has one copy of e_j H_l in degree −j, for
0≤j≤l. In particular S is perfect and

```text
RHom_H_l(S,S) ≃ k.
```

Set C'=C⊗_k H_l. Construct an ordinary B–C'-bimodule F by putting
P^(a+j) at its H_l vertex j and using the maps (−1)^a d_P on the
successive arrows. The relation d_P²=0 is exactly the path-length-two
relation. All maps respect the B–C-bimodule structures.

Use signs (−1)^j on the j-th differential of the displayed projective
resolution of S. Its Hom complex into F then has the arrow maps of F
as differentials. Consequently there is a natural isomorphism of
B–C-bimodule complexes

```text
Hom_H_l(Q_S,F) ≅ P[a].                                  (2)
```

Here Q_S denotes this finite projective resolution. Define

```text
X̂_i = (X_i⊗_k Q_S)[a],
Γ = [[B,F],[0,C']].
```

Each X̂_i is a bounded complex of projective C'-modules. With Y_i
represented by a bounded projective complex, tensor-Hom adjunction and
(2) give natural identifications

```text
RHom_C'(X̂_i,X̂_j) ≃ RHom_C(X_i,X_j),
RHom_C'(X̂_i,Y_j⊗_B F) ≃ RHom_C(X_i,Y_j⊗_B P).            (3)
```

For the first identification use the quasi-isomorphism
k→Hom_H_l(Q_S,Q_S) sending 1 to the identity. For the second, first
take Hom from Q_S in the H_l direction. This commutes with tensoring
by each projective term of Y_j, and the shift [a] on X̂_i cancels
the shift [a] in (2). These identifications respect precomposition by
maps of the X_i and postcomposition by maps of the Y_i.

Lift φ_i through (3) to a chain map X̂_i→Y_i⊗_B F and apply the
ordinary perfect-conversion construction of claim 75. Induction from
either corner takes projectives to Γ-projectives, so its cones Z_i
are perfect without a flatness assumption on F. Formula (3) identifies
the comparison maps, proving (1). At the dg level, the maps on the
four blocks of the Hom complexes respect composition and are
quasi-isomorphisms; hence they also identify the cone Hom products.

Finally H_l has l+1 simples, and the semisimple quotient of C' has
l+1 copies of that of C. The off-diagonal ideal of Γ is square zero,
so the claimed simple count follows. The algebra is finite dimensional:
dim H_l=2l+1 and dim F=Σ_j dim P^(a+j).

This construction adapts the short-chain encoding used in the local
OpenAI FDC source, `build/sections/05-ordinary-simulation.tex`, at
frozen clone commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`.
That source simulates a bimodule complex by two derived tensor steps.
The argument above uses Hom from an exceptional chain simple to
preserve the particular cone comparison needed here.

## 2. Cyclic inputs with arbitrarily many colours

Let r≥1, m=2^r, and let k contain a primitive m-th root q. Define

```text
R_m = k⟨a,b⟩/(a^m, b^m−1, ba−q ab).
```

This is the split basic Frobenius algebra of the oriented m-cycle
truncated at path length m. Its projectives P_i, 0≤i<m, have dimension
m and pairwise Hom dimension one, with End(P_i)=k.

Introduce generators a_j=a^(2^j) and b_j=b^(2^j), 0≤j<r. A quadratic
presentation has the 2r generators a_j,b_j and 2r+1 relations:

```text
a_(j+1)−a_j², b_(j+1)−b_j²                 (0≤j<r−1),
a_(r−1)², b_(r−1)²−1, b_0 a_0−q a_0 b_0.
```

Use the three-vertex encoding of the earlier eight-module note. There
are 2r+1 arrows in each layer: s and one for each generator. Impose
the 2r compatibility relations between the layers and homogenize the
2r+1 displayed algebra relations with s. These 4r+1 relations are
linearly independent: the compatibility relations have distinct
x^(0)s^(1) terms, and the remaining relations have their distinct
square or b_0 a_0 pivot terms. Call the resulting algebra B_r. Then

```text
n(B_r)=3,
dim B_r = 3+2(2r+1)+(2r+1)²−(4r+1) = 4r²+4r+5,
gldim B_r ≤ 2.
```

For an R_m-module Y let M(Y) put Y at all three vertices, with the
s-arrows equal to identity and the other arrows equal to their named
operators. The invertible-s subcategory is equivalent to mod-R_m and
extension closed. Thus V_i=M(P_i) are distinct indecomposable bricks,
and for every ordered pair

```text
dim Hom(V_i,V_j)=1,
Ext¹(V_i,V_j)=0,
dim Ext²(V_i,V_j)=2m²−1,
Ext^t(V_i,V_j)=0                                    (t>2).       (4)
```

Indeed their common dimension vector is (m,m,m), and its Euler value
is [3−2(2r+1)+(4r+1)]m²=2m². Equation (4) also proves that each
projective dimension and the global dimension of B_r are exactly two.

The earlier action calculation generalizes as well. On proj-R_m,
Ext²_B_r(M(−),V_j) is represented by

```text
W_j ≅ P_j^(2m−1) ⊕ ⊕_(i≠j) P_i^(2m).                       (5)
```

The vertex-arrow-relation complex gives

```text
0 → P_j → (DR_m)^(3m) → (DR_m)^(2m(2r+1))
        → (DR_m)^(m(4r+1)) → W_j → 0.
```

Successive splittings use that R_m is Frobenius. Its projective
Grothendieck class is therefore [W_j]=2m[R_m]−[P_j], proving (5).

Give a_j internal degree 2^j, and b_j and s degree zero. With

```text
W_m(t)=(1+t+...+t^(m−1))(1+t^(−1)+...+t^(−m+1)),
```

the self-Hom Euler character is (1+t^(−m))W_m(t). Subtracting the
weight-zero identity shows that self-Ext² has weight-zero dimension
m−1. Thus increasing m does not repair the identity-plus-scaling
construction: that invariant part also increases.

## 3. The simple-count cost can be paid

For B=C=B_r and a coefficient complex of amplitude l, section 1 gives
an ordinary host with 3(l+2) simples. The input supplies m=2^r colours.
The count therefore permits an oversized family whenever

```text
2^r > 3(l+2),
```

provided the comparison maps actually vanish as required and the
cones are distinct indecomposables. Increasing the number of arrows
and relations in B_r does not increase its number of simples.

For example r=4 gives sixteen modules over an 85-dimensional algebra
with three simples and common second-Ext dimension 511. One may use
GF(17), q=3, or its algebraic closure. A coefficient complex supported
in [0,1] gives an ordinary host with nine simples. The corresponding
projective cones are supported in [−4,0]. If all sixteen cones were
presilting and remained distinct indecomposables, claim 1 would give,
over the algebraic closure, a finite-pd module with excess seven and
projective dimension at most four. Applying its construction to a
width-four presentation gives 45 simples and 52 summand types.

This is a dimensioned construction requirement, not an example:
the coefficient complex and its comparison isomorphisms are missing.
It removes the need to insist on an ordinary coefficient bimodule
before designing the connecting maps. A module-by-module tensor
realization still does not imply those comparison isomorphisms.

## Canonical implications

Claim 76 is strengthened from eight colours to the power-of-two family.
Claim 77 records the ordinary realization of a bounded coefficient
complex. The campaign can now design finite differentials and relation
homotopies directly, with the simple-count cost controlled by amplitude.
The target remains unresolved.
