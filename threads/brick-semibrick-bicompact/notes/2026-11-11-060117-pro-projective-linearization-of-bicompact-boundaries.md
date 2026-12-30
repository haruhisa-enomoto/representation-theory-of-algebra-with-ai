# Pro-projective linearization of bicompact boundaries

Date: 2026-11-11T06:01:17+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let A be a finite-dimensional algebra over an algebraically closed field k,
and let (T,F) be a bicompact torsion pair in finite-dimensional right
A-modules. Assume A belongs to F. Let D={D_i}, U={U_j} be the canonical
lower and upper label semibricks, G their direct sum, and R=End_A(G),
with ordinary composition and its natural left action on G.

**Theorem.** The module _R G is classical tilting over the hereditary
algebra R. Consequently B=End_R(G)^op is tilted, and the action map
A -> B has kernel ann_A(G). For a fixed field, the natural representation
and B are determined up to isomorphism by the label dimensions and the
dimensions of all Hom_A(U_j,D_i), allowing changes of bases in those Hom
spaces.

This removes the functorial-finiteness assumption from
[the finite-heart theorem](2026-11-11-054912-tilting-natural-boundary-representations.md).
It does not identify A with B and does not prove that (T,F) is
functorially finite. The faithful type-A5 example still has dim A=9 and
dim B=21. The missing transfer from the tilted double centralizer to A
remains a separate problem.

The new point is that a projective resolution in Pro(H), where
H=F*T[-1], may have an additional projective summand with no simple
quotient. Such a summand need not vanish. Nevertheless, every contribution
through it vanishes in the first radical layer, which is all the
linearization argument uses.

## 1. The object A has projective dimension at most one in Pro(H)

Write D_k for finite-dimensional k-duality. It identifies H^op with the
small HRS heart H' of the torsion pair

```text
(T',F') = (D_k F, D_k T) in right mod A^op,
H' = F'[1]*T'.
```

Under this identification the object A in H becomes D_k A in H'. Lift
(T',F') by direct limits to Mod A^op. Its large HRS heart is Ind(H'),
so Pro(H) is the opposite of this large heart.

The lifted torsion class contains D_k A, since A belongs to F. Every
A^op-module embeds in a product of copies of D_k A. Since D_k A is
finite-dimensional, such a product is isomorphic to a direct sum of
copies of D_k A: write it as D_k A tensor_k k^I and choose a basis of
k^I. The lifted torsion class is closed under coproducts, so it
cogenerates Mod A^op.
It is a tilting torsion pair. The HRS realization functor

```text
D^b(Ind(H')) -> D^b(Mod A^op)
```

is consequently an equivalence. Every object Z of Ind(H') has ordinary
A^op-cohomology in degrees -1,0. Since D_k A is an ordinary injective,

```text
Ext^n_Ind(H')(Z,D_k A)
  = Hom_D(Mod A^op)(Z,D_k A[n]) = 0       for n >= 2.
```

Also Ext^1_Ind(H')(D_k A,D_k A)=0. Passing to opposite categories gives

```text
pd_Pro(H) A <= 1,        Ext^1_Pro(H)(A,A)=0.
```

This calculation is in the large category, with arbitrary Z. It does
not infer projective dimension in Pro(H) merely from tests against
small heart objects.

The large-heart identification uses Saorín,
[arXiv:1605.02658v2](https://arxiv.org/abs/1605.02658v2),
`source/arxiv-source.tex`, lines 488--502. The tilting realization case
is covered by Chen--Han--Zhou,
[arXiv:1804.05629v2](https://arxiv.org/abs/1804.05629v2),
`source/arxiv-source.tex`, lines 587--598, in its stated scope of arbitrary
abelian categories. No finite-dimensional module-heart assumption is used.

## 2. Separating the finite part of the kernel

For a simple S of H, let P(S) be its projective cover in Pro(H), the
opposite of the injective envelope of S in Ind(H^op). The
[finite-envelope theorem](2026-09-24-014612-finite-decompositions-of-bicompact-heart-injectives.md),
applied to H^op, gives a finite projective cover of every object of H.
Here the simple objects are the U_j and D_i[-1]. Put

```text
V_j=Hom_H(A,U_j),       W_i=Ext^1_H(A,D_i[-1]).
```

They identify with the underlying k-spaces of U_j and D_i. Moreover,

```text
Hom_H(A,D_i[-1])=0,     Ext^1_H(A,U_j)=0.
```

Thus the projective cover of X=A in C=Pro(H) has the form

```text
0 -> K --d--> P0 -> X -> 0,
P0 = direct-sum_j P(U_j) tensor_k V_j^*.
```

Section 1 shows that K is projective. The cover induces an isomorphism
Hom(X,S) -> Hom(P0,S) for every simple S. Applying Hom(-,S) to the
sequence therefore gives

```text
Hom_C(K,S) = Ext^1_C(X,S) = Ext^1_H(X,S).
```

The last equality holds because the small objects are extension-closed
in Pro(H). Hence K has precisely dim W_i copies of D_i[-1] in its
semisimple top, and no U_j in that top.

We may split K as

```text
K = P1 direct-sum Q,
P1 = direct-sum_i P(D_i[-1]) tensor_k W_i^*,
Hom_C(Q,S)=0 for every simple S.
```

To justify this splitting without a finiteness assumption on K, work in
the opposite Grothendieck category. There K corresponds to an injective
object I with finite socle given by the preceding Hom dimensions. The
finite direct sum of the envelopes of this socle embeds in I: extend the
socle inclusion by injectivity of I, and use essentiality of the socle
in its envelope to see that the extension is monic. That monomorphism
splits because its domain is injective. Its complementary injective has
zero socle. Taking opposites gives the displayed decomposition. The
projective Q is allowed to be nonzero.

## 3. Linearization ignores the summand Q

Put S_j=U_j, T_i=D_i[-1], and
E_ji=Ext^1_C(S_j,T_i)=Hom_A(U_j,D_i). For each j let J_j be the kernel
of P(S_j) -> S_j. Applying Hom(-,T_i) identifies

```text
Hom_C(J_j,T_i) = E_ji.
```

Every map g:P(T_i) -> P(S_j) has image in J_j, because the two simples
are distinct. Composing g with the maps J_j -> T_i defines a linear map

```text
ell_ji: Hom_C(P(T_i),P(S_j)) -> E_ji^*.
```

This map is surjective. Indeed, a basis of Hom(J_j,T_i) gives an
epimorphism J_j -> T_i^(dim E_ji). A proper image in that finite
semisimple object would give a nonzero linear relation among the basis
maps. Projectivity of P(T_i) lifts each of the coordinate maps to J_j.

Apply these maps entrywise to d restricted to P1. The resulting blocks

```text
W_i^* -> V_j^*, indexed by a basis of E_ji,
```

are the linear coefficients of d. Their transposes are the Yoneda
pullback maps V_j -> W_i. In the present heart, these are precisely
composition by the maps U_j -> D_i, so they form the natural boundary
representation.

Since K and P0 are projective, Ext^1_C(X,X)=0 says that every map
f:K -> P0 is a null homotopy of the two-term resolution: there exist
a in End(P0) and b in End(K) with

```text
f = a d + d b.
```

Given arbitrary linear coefficient blocks on P1, choose a map
P1 -> P0 lifting them by the surjectivity of ell, and extend it by zero
on Q. It remains to examine its null homotopy after linearization.

- The contribution of a depends only on its action on the simple top
  of P0, namely the matrices in direct-sum_j End(V_j^*). Subtract a
  scalar-block lift of that top action. The remaining map has image
  in the kernel of P0 -> top P0. Composing it with any map from that
  kernel to a T_i gives a map P0 -> T_i, which is zero. Hence the
  remaining contribution has zero linearization.
- The P1-to-P1 block of b likewise contributes only its action on
  top P1, namely direct-sum_i End(W_i^*). Indeed any map P1 -> T_i
  kills the kernel of P1 -> top P1.
- The P1-to-Q block of b contributes zero. The map d|Q lands in the
  kernel of P0 -> top P0, and composition with any map from that
  kernel to a T_i is zero because Hom(Q,T_i)=0.

Thus every linear coefficient block is a commutator with the coefficient
blocks of d, using only the finite top endomorphism matrices. Transposing
the blocks gives surjectivity of

```text
direct-sum_j End(V_j) + direct-sum_i End(W_i)
  -> direct-sum_(j,i) Hom_k(V_j,W_i) tensor_k E_ji^*.
```

This is the tangent map to the base-change orbit of the natural
representation of the bipartite quiver. Its cokernel is its self-Ext^1
over that hereditary path algebra. Therefore Ext^1_R(G,G)=0.

The argument kills only the contribution of Q to this cokernel. It does
not kill Q itself, replace the resolution by a finite one, or prove that
the small heart has projectives.

## 4. Tilting and simultaneous boundary approximations

The remaining steps of the finite-heart proof now apply unchanged. The
semibrick and cross-Hom conditions make R hereditary. Its natural module
G is faithfully balanced by the double-commutant inclusions. A Bongartz
completion of this rigid R-module cannot contain an extra summand,
because tilting modules over a hereditary algebra are minimal faithfully
balanced. Hence G is tilting and B is tilted. Uniqueness at fixed label
and cross-Hom dimensions follows from the unique open orbit in the
corresponding affine quiver representation space. The precise source
inputs for these last steps are in the finite-heart note.

There is also a useful approximation consequence. Fix U_j and any subset
I of the lower labels. Choose bases of Hom_A(U_j,D_i), i in I. The
evaluation map

```text
U_j -> direct-sum_(i in I) D_i^(dim Hom_A(U_j,D_i))
```

is either monic or epic. Dually, for a fixed D_i and any subset J of the
upper labels, the map formed from bases

```text
direct-sum_(j in J) U_j^(dim Hom_A(U_j,D_i)) -> D_i
```

is either monic or epic.

For the first assertion, restrict the natural representation to the full
star on U_j and the selected D_i. This restriction is rigid: every arrow
perturbation on that star extends by zero, and surjectivity of the full
tangent map restricts to surjectivity on the star. The common kernel of
its outgoing maps is a sum of the simple at the source. This simple is
injective and therefore splits off. If the kernel is zero the evaluation
is monic. Otherwise the simple is a summand of a rigid representation,
so its Ext^1 into the representation is zero. The usual projective
resolution of the source simple identifies that Ext^1 with the cokernel
of the displayed evaluation, which is therefore epic. The dual argument
at a sink proves the second assertion. Empty stars satisfy the statement
with their zero maps as well.

These are approximations by additive closures of selected labels. They
are not asserted to be approximations by the extension-closed categories
Filt(D_i) or Filt(U_j). In particular, the self-extension obstruction to
mutating a general canonical label is not removed.

## Canonical implications

Claim 179 now applies to every bicompact pair with A in F. In particular,
an Asai counterexample minimal first in rank and then in algebra dimension
satisfies A in F by Claim 77 and has a jointly faithful canonical boundary
by Claim 89. It therefore embeds in the finite
tilted double centralizer determined by that boundary. The natural
representation is rigid even if the HRS heart is not a length category.
The approximation conclusion strengthens the individual-map condition
of Claim 76 in this setting.

No full network conjecture is settled: neither the inclusion A -> B nor
the simultaneous additive approximations yet force a finite heart.
