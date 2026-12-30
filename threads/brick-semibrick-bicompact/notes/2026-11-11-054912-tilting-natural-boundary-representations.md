# Tilting natural representations of finite torsion-pair boundaries

Date: 2026-11-11T05:49:12+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Subsequent strengthening (2026-11-11): the
[pro-projective linearization argument](2026-11-11-060117-pro-projective-linearization-of-bicompact-boundaries.md)
removes functorial finiteness from this theorem. The finite-heart proof
below is retained; its stated rigidity-extension gap is resolved by that
later note, without proving that the heart is finite.

Let A be a finite-dimensional algebra over an algebraically closed field k.
Use finite-dimensional right A-modules. For a functorially finite torsion
pair (T,F), write D={D_i}, U={U_j} for its canonical lower and upper
semibricks, and put G=direct-sum(D union U). Assume A belongs to F.

**Theorem.** For R=End_A(G), with ordinary composition and its natural left
action on G, the module _R G is a classical tilting module. In particular,
Ext^1_R(G,G)=0. The algebra R is hereditary, and
B=End_R(G)^op is a tilted algebra. The canonical map A -> B has kernel
ann_A(G); it is injective when the boundary sum is faithful, but need not
be surjective.

For fixed dimensions of the labels and of all Hom_A(U_j,D_i), the natural
R-module G is unique up to isomorphism and choices of bases in those Hom
spaces, among pairs satisfying these hypotheses over a fixed k. Thus its
double centralizer B is also determined up to isomorphism by those data.

This theorem concerns functorially finite pairs. For bicompact pairs with
A in F it follows over the algebraic closure of a finite field from
Claim 83. Its extension to arbitrary bicompact pairs is not established
here. The previous [type-A5 example](2026-11-11-053105-faithful-boundary-sums-need-not-be-balanced.md)
still excludes identifying B with A merely from faithfulness.

## 1. The linear part of a rigid presentation

We first isolate the linear-algebra step. Let Gamma be a basic
finite-dimensional algebra over k. Partition its simple right modules into
two groups {S_j} and {T_i}. Suppose X is a Gamma-module with

```text
pd X <= 1,                 Ext^1_Gamma(X,X)=0,
Hom_Gamma(X,T_i)=0,        Ext^1_Gamma(X,S_j)=0.
```

Put V_j=Hom_Gamma(X,S_j), W_i=Ext^1_Gamma(X,T_i), and
E_ji=Ext^1_Gamma(S_j,T_i). Pulling back extensions defines maps

```text
V_j -> W_i,   f |-> f^*(eta),     eta in E_ji.
```

Choose bases of E_ji and regard these maps as a representation V of the
bipartite quiver with dim E_ji arrows from j to i. Then V is rigid.

To prove this, take the minimal projective resolution

```text
C = (P1 --d--> P0),        0 -> P1 -> P0 -> X -> 0.
```

The displayed vanishings identify its terms as

```text
P0 = direct-sum_j P(S_j) tensor_k V_j^*,
P1 = direct-sum_i P(T_i) tensor_k W_i^*.
```

Since C is a projective resolution,
Hom_K(C,C[1])=Ext^1_Gamma(X,X)=0. Present Gamma by its Gabriel quiver
and admissible relations. Quotient out all arrows except those from an
S vertex to a T vertex. The surviving quiver has no composable arrows;
hence the quotient Lambda is its path algebra, with no relations.
Tensoring C with Lambda preserves the vanishing of Hom_K(C,C[1]).
Indeed every map between the resulting projective terms lifts to Gamma,
and a lifted degree-one map is a null homotopy because C is presilting;
that null homotopy descends to Lambda.

The remaining entries of d are its linear coefficients on these arrows.
The arrow space from S_j to T_i is dual to E_ji. In dual bases, the
coefficient on such an arrow is a map W_i^* -> V_j^*. Its transpose is
exactly the map V_j -> W_i obtained by pulling back the corresponding
extension. This follows by applying Hom_Gamma(-,T_i) to the projective
resolution and lifting a map X -> S_j to P0 -> P(S_j).

For completeness, the degree-one homotopy quotient of C tensor Lambda is
the cokernel of

```text
direct-sum_j End(V_j^*) + direct-sum_i End(W_i^*)
  -> direct-sum_(j,i) Hom(W_i^*,V_j^*) tensor_k E_ji^*.
```

The map sends a pair of endomorphisms to its commutator with the
differential. Transposing its blocks identifies this cokernel with the
usual arrow-map deformation cokernel for V, namely Ext^1(V,V) over the
bipartite path algebra. The signs differ by an invertible change of
variables. Its vanishing proves the lemma. Changes of the chosen arrow
bases do not change rigidity.

## 2. Applying the lemma in the HRS heart

Let H=F*T[-1]. Because the torsion pair is functorially finite, H is
equivalent to mod Gamma for a finite-dimensional algebra Gamma. Its
simple objects are U_j and D_i[-1]. Because A belongs to F, F generates
mod A: every finite module is a quotient of a finite sum of A. The
cotilting case of the HRS realization theorem therefore gives an
equivalence D^b(H) -> D^b(mod A).

The object A belongs to H. Under H=mod Gamma denote it by X. For any
Y in H, the ordinary A-cohomology of Y is concentrated in degrees 0,1.
Since A is projective as an A-module, realization gives

```text
Ext^n_Gamma(X,Y) = Hom_D(A,Y[n]) = 0       for n >= 2.
```

Thus pd_Gamma X<=1, and Ext^1_Gamma(X,X)=0. Against the simple objects,
the same calculation gives

```text
Hom_H(A,U_j)          = Hom_A(A,U_j) = underlying U_j,
Hom_H(A,D_i[-1])      = 0,
Ext^1_H(A,U_j)        = 0,
Ext^1_H(A,D_i[-1])    = Hom_A(A,D_i) = underlying D_i.
```

Finally,

```text
Ext^1_H(U_j,D_i[-1]) = Hom_A(U_j,D_i).
```

Under these identifications, pulling back an extension along A -> U_j
is composition with the corresponding map U_j -> D_i. The representation
in the lemma is consequently the natural representation of
End_A(G)^op, whose arrows act on the right by the A-module maps U_j -> D_i.
Equivalently, _R G is rigid.

The use of the realization equivalence here is justified by A in F;
functorial finiteness alone was not used as a substitute for that condition.

## 3. From rigidity to tilting

The semibrick and cross-Hom conditions give the elementary description

```text
End_A(D_i)=k=End_A(U_j),
all off-diagonal Hom spaces within either group vanish,
Hom_A(D_i,U_j)=0.
```

The only off-diagonal blocks of R are Hom_A(U_j,D_i), and their products
vanish. Thus R is hereditary, with the bipartite quiver used above, up to
opposite convention.

The natural module over R is always faithfully balanced, independently
of the torsion-pair assumptions. To see this, let C=End_R(G), so that
the action image of A^op is contained in C. Inside End_k(G),

```text
centralizer(C) subset centralizer(A^op)=R,
R subset centralizer(C).
```

Thus centralizer(C)=R; faithfulness of the R-action is automatic.

Now take a basic version of _R G and complete it to a classical tilting
R-module by Bongartz completion. This is possible because R is hereditary
and G is rigid. A classical tilting module over a hereditary algebra is
minimal faithfully balanced: no proper summand is faithfully balanced.
Since the basic version of G is already faithfully balanced, it is the
whole completion. Hence G itself is tilting, with repetitions allowed.
Its endomorphism algebra, with the indicated opposite, is tilted by
definition. The kernel of the original action map is precisely ann_A(G).

This argument distinguishes balance of _R G, which is automatic, from
balance of G_A, which can fail. Interchanging those two statements would
incorrectly erase the type-A5 obstruction.

## 4. Uniqueness and the remaining Asai question

After fixing the dimensions of all label spaces and cross-Hom spaces,
the bipartite quiver and its representation dimension vector are fixed.
Its representation variety is an affine space. A rigid representation
has an open orbit, and an irreducible variety has at most one open orbit.
This proves the uniqueness assertion and consequently uniqueness of B.
It does not classify the possible subalgebras A/ann_A(G) of B or identify
their module categories.

For arbitrary bicompact (T,F) with A in F, the same HRS realization
equivalence is available. What is missing is the finite-dimensional
algebra Gamma and the finite projective presentation of A in H used in
Section 2. The existence of those objects cannot be assumed: the finite
heart is precisely what is at issue. Neither open orbits of the individual
boundary labels nor faithful balance of the natural R-module supplies
Ext^1_R(G,G)=0 by itself.

Thus the concrete remaining test is whether a canonical boundary of a
bicompact pair with A in F must have a rigid natural R-representation.
Even an affirmative answer would still need an argument transferring
the resulting tilted double centralizer back to the original pair.

## Source inputs

- Chen--Han--Zhou, *Derived equivalences via HRS-tilting*,
  [arXiv:1804.05629v2](https://arxiv.org/abs/1804.05629v2),
  `source/arxiv-source.tex`, lines 587--598: realization is an equivalence
  when the torsion-free class generates the original abelian category.
  The source credits Happel--Reiten--Smalø, Theorem I.3.3, for this case.
- Adachi--Iyama--Reiten, *Tau-tilting theory*,
  [arXiv:1210.1036v4](https://arxiv.org/abs/1210.1036v4),
  `source/TAUTILTING5.tex`, lines 361--373: partial tilting and Bongartz
  completion. The latter is used over the hereditary algebra R.
- Crawley-Boevey--Ma--Rognerud--Sauter, *Combinatorics of faithfully balanced
  modules*, [arXiv:1905.00613v2](https://arxiv.org/abs/1905.00613v2),
  `source/fbv2.tex`, lines 625--628 and 1209--1221: classical tilting modules
  over hereditary algebras are minimal faithfully balanced. These source
  statements and the relevant hypotheses were inspected directly.

The finite-hearted canonical-pair dictionary is the recorded input of
Claim 76. The new argument is the linearization of the presentation of A
in that heart and its application to the natural boundary representation.
