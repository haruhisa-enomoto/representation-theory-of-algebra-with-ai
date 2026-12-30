# Whole-isotypic cuts of an actual canonical cosyzygy

Date: 2026-09-09T20:05:07+09:00
Agent: /root/fresh_nakayama_route; finalized and independently checked by /root
Status: proved/agent; independently audited by /root; no Auslander--Gorenstein resolution

## 1. The precise test

HI claim 95 supplies, on the full Auslander stratum, actual regular
cosyzygies C_n that have finite projective dimension, are self-orthogonal,
and participate in canonical finite tilting coresolutions. The earlier
counterexample to arbitrary injective-summand cuts used a projective
module and split two copies of the same injective type.

Here an actual C_1 of an Auslander--Gorenstein algebra has a cut by a
WHOLE indecomposable-injective isotypic block for which both the
intersection and the complementary projected image have infinite
projective dimension. The cut moves between two distinct injective
types. It retains the Auslander condition, the actual minimal regular
coresolution, finite pd and self-orthogonality of the original C_1.

It does not settle the existence of a suitable choice of isotypic
decomposition. It also does not test the additional eventual inequality
n>d in a hypothetical nonterminating resolution, where d is the maximum
finite projective dimension of an injective. In the present algebra the
regular injective resolution terminates in degree two.

## 2. A finite algebra with a transparent regular coresolution

Let k be any field, and let B=kQ for

```text
0 -> 1 -> 2,
     1 -> 3.
```

Use left representations. The underlying graph is D_4, so B has finite
representation type. Let G be a basic additive generator of mod-B and
put Gamma=End_B(G)^op. For a B-module V write

```text
P(V)=Hom_B(G,V),
```

as a left Gamma-module via precomposition. The functor P is fully
faithful on add(G), and all finite B-modules belong to add(G).

For completeness, Gamma has global dimension at most two directly:
a projective presentation P(U)->P(V)->M->0 comes from a map f:U->V,
and its second syzygy is P(ker f), which is projective.

If D is a B-injective, P(D) is both projective and injective over Gamma.
Indeed D=nu_B(P_B) for a B-projective P_B, and finite projective
tensor-Hom duality gives

```text
P(D)=D_k Hom_B(P_B,G).
```

The module on the right is a Gamma-injective. Distinct indecomposable
B-injectives produce distinct indecomposable projective-injectives
over Gamma, by full faithfulness.

For every indecomposable B-module Z take its minimal injective resolution

```text
0 -> Z -> D^0(Z) --d_Z--> D^1(Z) -> 0.
```

Applying P gives

```text
0 -> P(Z) -> P(D^0(Z)) -> P(D^1(Z)) -> Ext_B^1(G,Z) -> 0.
```

The first two P(D^i(Z)) are exactly the first two minimal injective
terms for P(Z), after omitting zero terms. Here are direct essentiality
checks, rather than an assumption about the Auslander correspondence.

- For P(Z) inside P(D^0(Z)), take a nonzero map G->D^0(Z) in any
  nonzero Gamma-submodule. Its image meets Z because Z is essential.
  Choose an indecomposable B-projective mapping nontrivially into that
  intersection and lift its map back to G. It is a summand of G.
  Precomposing by the resulting endomorphism through this summand gives
  a nonzero element of P(Z) in the given submodule.
- For the image C_Z of P(d_Z) inside P(D^1(Z)), take a nonzero map
  f:G->D^1(Z). Some map u:P_B->G from a B-projective has fu nonzero.
  Since d_Z is onto, fu lifts to D^0(Z). Precompose f by the
  corresponding endomorphism of G through its P_B summand. The
  resulting nonzero element lies in C_Z.

Taking direct sums over Z therefore gives the actual minimal regular
coresolution prefix

```text
0 -> Gamma -> E^0 -> E^1,
C_1(Gamma)=direct-sum_Z C_Z,
E^1=direct-sum_Z P(D^1(Z)).
```

Both E^0 and E^1 are projective-injective. Global dimension at most
two makes the second cosyzygy injective. Thus Gamma satisfies the full
Auslander condition.

Now put R=k[x]/(x^2) and A=Gamma tensor_k R. Since R is symmetric,
tensoring the displayed injective resolution with R gives an injective
resolution over A. It remains minimal: for every finite Gamma-module V,

```text
soc_A(V tensor R)=soc_Gamma(V) tensor xR,
```

so essential embeddings remain essential. Projectives remain projective.
In particular the first two injective terms over A are projective and
the last has projective dimension at most two. Hence A satisfies the
Auslander condition, and

```text
C:=C_1(A)=C_1(Gamma) tensor R,
E_A(C)=E^1 tensor R.
```

The nonzero module C has pd_A C=1. The upper bound follows from
0->A->E^0 tensor R->C->0, and the lower bound from essentiality:
if C were projective, this sequence would split. Also, for j>0,

```text
Ext_A^j(C,C)=Ext_A^(j+1)(C,A)=0.
```

Thus C is an actual self-orthogonal canonical cosyzygy, rather than an
arbitrary finite-pd replacement.

## 3. The two summands and the cross-type map

Write D_i for the B-injective envelope of the simple at i. Their
supports, with all indicated arrow maps equal to one, are

```text
D_0: {0};       D_1: {0,1};
D_2: {0,1,2};   D_3: {0,1,3}.
```

Take Y=S_2 and let X have support {1,3}, with its nonzero arrow equal
to one. They have minimal injective resolutions

```text
0 -> X -> D_3 --d_X--> D_0 -> 0,
0 -> Y -> D_2 --d_Y--> D_1 -> 0.
```

Consequently the canonical C contains, as distinct direct summands,

```text
C_X tensor R inside P(D_0) tensor R,
C_Y tensor R inside P(D_1) tensor R,

C_X=im[P(D_3)->P(D_0)],
C_Y=im[P(D_2)->P(D_1)].
```

Let h:D_1->D_0 be the quotient. Then h d_Y:D_2->D_0 is nonzero.
At the summand D_2 of G, direct calculation gives

```text
Hom_B(D_2,D_3)=0,
Hom_B(D_2,D_1)=k,
Hom_B(D_2,D_0)=k,
Hom_B(D_2,D_2)=k.
```

Indeed any D_2->D_3 map is zero on vertex 1 by the arrow 1->3,
then zero on vertex 0 by the arrow 0->1. The other three maps are
the evident scalar multiples of the identity or quotient. Both d_Y
and h induce isomorphisms between the indicated one-dimensional Hom
spaces. Thus evaluating the two inclusions at D_2 gives

```text
C_X(D_2)=0 inside P(D_0)(D_2)=k,
C_Y(D_2)=k inside P(D_1)(D_2)=k.
```

This is the load-bearing failure of preservation: postcomposition by h
does not take C_Y into C_X. In B-module terms h d_Y cannot factor
through d_X, since Hom_B(D_2,D_3)=0.

## 4. Cut the whole isotypic block

Decompose E=E_A(C) into whole injective isotypic blocks. Let E_[1]
be the sum of ALL copies of P(D_1) tensor R, and let E_other be the
sum of all other injective types. Among these choose the copy

```text
E_Y=P(D_1) tensor R
```

belonging to C_Y and the copy E_X=P(D_0) tensor R belonging to C_X.
Define f:E->E to be P(h):E_Y->E_X and zero on all other summands.
It has f^2=0. The A-linear map

```text
Phi=1+x f
```

is an automorphism, with inverse 1-x f. Put

```text
J=Phi(E_[1]),     J'=Phi(E_other)=E_other.
```

Then E=J direct-sum J'. The summand J remains the whole isotypic
block of type P(D_1) tensor R; J' contains no copies of that type.
This is a cut between distinct types, not a separation of two copies
inside a single isotypic block.

Let K=C intersect J and let N be the image of C under projection
onto J' along J. There is an exact sequence 0->K->C->N->0.

Evaluate at the idempotent e of Gamma corresponding to D_2 in G.
On the selected E_X,E_Y coordinates, the embedding of C is

```text
0 direct-sum R inside R direct-sum R,
```

while J is the graph {(xr,r):r in R}. Hence the intersection is xR,
and the complementary projected image is also xR, since projection
along the graph sends (a,b) to a-xb.

All other summands contribute free R-modules to these two evaluated
pieces. To see this without a rank assumption, Phi is identity on
their direct sum, and their modules and coordinate-block projections
are obtained from k-vector spaces by tensoring with R. Kernels and
images of those k-linear maps commute with tensoring over k.
Therefore, for some nonnegative integers a,b,

```text
eK = xR direct-sum R^a,
eN = xR direct-sum R^b.
```

Restriction to e is exact and sends every A-projective to a free
R-module: e(Ap)=(e Gamma p) tensor R. But xR has infinite projective
dimension over R, as witnessed by its periodic resolution with
every differential multiplication by x. Thus

```text
pd_A K = pd_A N = infinity.
```

The twist is invertible in every characteristic. The calculation uses
no transcendental parameter and works over every field.

## 5. What the test closes and what it leaves open

Finite pd is not preserved by arbitrary whole-isotypic cuts even when
the input is an actual canonical C_1, is self-orthogonal, and the full
Auslander condition holds. The additional rigidity and canonical origin
therefore do not repair this version of the proposed reduction.

Good decompositions are not excluded: the original untwisted decomposition
gives pieces obtained from Gamma-modules by tensoring with R. Since
Gamma has finite global dimension, those particular pieces have finite
projective dimension over A. No claim about self-orthogonality of the
cut pieces is needed or proved here.

The module C_X is nonzero because d_X is nonzero. It is proper in
its indecomposable injective envelope P(D_0), as its evaluation at
D_2 is zero whereas the envelope evaluates to k. Thus C_1 is not
injective. Together with the length-two regular injective resolution,
this proves that A has self-injective dimension two. The displayed
cosyzygy is C_1. This example cannot refute a lemma using the extra
eventual inequality n>d, missing injective types, or the entire
nonterminating tail. Those are precisely additional canonical hypotheses
an AGC termination argument could still exploit. No such termination
argument is proved here.

## 6. Source boundary

The local catalog was checked before consulting sources. The only
classification input needed is finite representation type of a Dynkin
D_4 quiver. Bernstein--Gelfand--Ponomarev, *Coxeter functors and
Gabriel's theorem*, Russian Mathematical Surveys 28:2 (1973), 17--32,
Theorem 3.1(2), printed page 28, states this for every orientation and
also identifies the indecomposables with positive roots. The paper
starts with representations over a fixed arbitrary field. The theorem
was checked in the existing derivative
`references/derived/text/bernstein-gelfand-ponomarev-coxeter-gabriel.txt`,
lines 654--661, and visually against PDF page 12. The rendered page is
`references/derived/pages/bernstein-gelfand-ponomarev-coxeter-gabriel/Coxeter-functors-and-Gabriels-theorem_p12.png`.

The global-dimension estimate, projective-injective identification,
minimality of the regular coresolution, all scalar maps and both
infinite-pd conclusions were proved above. This is a proof test of the
proposed cutting mechanism; no publication novelty claim is made.

## Canonical implications

HI claim 95 is strengthened by an actual canonical cosyzygy cut between
whole blocks of distinct injective types. The previous projective example
still gives the stronger pd-zero starting module, while this construction
retains canonical origin and the whole-isotypic condition. Neither proves
failure for every choice of decomposition or for the eventual n>d tail
of a hypothetical nonterminating Auslander resolution. Root independently
checked the Auslander-algebra construction, both essentiality arguments,
all four Hom spaces, the graph cut and exact restriction to the dual-number
factor. No classical conjecture is resolved.
