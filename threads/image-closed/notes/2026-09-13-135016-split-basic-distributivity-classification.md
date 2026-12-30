Date: 2026-09-13T13:50:16+09:00
Agent: codex (GPT-6)
Status: proved/agent

# Classification of split basic algebras with distributive image closure

Let k be any field and let A be a finite-dimensional split basic k-algebra,
so `A=kQ/I` for an admissible ideal I. We use finite-dimensional right
modules and compose paths from left to right. Subcategories are full,
additive, and closed under isomorphisms and direct summands.

**Theorem.** If A is connected, its lattice `L_I(A)` of image-closed
subcategories is distributive if and only if A is isomorphic to one of:

1. `k[t]/(t^r)` for `r>=1`;
2. the path algebra of `1 -> 2`;
3. the path algebra of `1 -> 2 <- 3` or its opposite;
4. `B=kQ/(rho^2,a rho)`, where Q has an arrow `a:u -> v` and one loop
   rho at v, or the opposite algebra of B.

For arbitrary split basic A, take finite direct products of these connected
algebras. Over an algebraically closed field this is a classification of all
finite-dimensional algebras up to Morita equivalence. Nonsplit artin
algebras are not covered by this list.

The lattice factors in the four cases are, respectively, a chain with r+1
elements, a Boolean lattice on three points, a Boolean lattice on six
points, and the product of a Boolean lattice on two points with the
five-element distributive lattice of ideals of a three-point poset having
one minimum and two incomparable maxima. The opposite algebra has the same
image-closed lattice by module duality.

## 1. Quotient descent

For any ideal J of any finite-dimensional algebra A, the full subcategory
`mod(A/J)` of `mod A` is closed under submodules, quotients, and images.
For a family S of A/J-modules, its Gen, Cogen, and image closures computed
over A are exactly those computed over A/J: finite sums and all their
submodules and quotients are still annihilated by J.

Consequently `L_I(A/J)` is the principal interval `[0,mod(A/J)]` of
`L_I(A)`, with the same joins and meets. Distributivity descends to every
quotient. This argument does not assume representation-finiteness.

In particular, distributivity of `L_I(A)` implies distributivity for
`A/(rad A)^2`, which has the same ordinary quiver as A.

## 2. The radical-square-zero classification fixes the quiver

We use the already recorded radical-square-zero theorem from
[`The transport theorem and the complete rad²-zero classification`](2026-07-13-0100-claude-transport-theorem-rad2zero-classification.md),
Section 2 (Theorems RD and RD-C). For `A_0=kQ/(all paths of length two)`,
that theorem says that `L_I(A_0)` is distributive precisely when:

- every component of the separated quiver is A1, A2, or a source/sink A3;
- at every simple which is neither projective nor injective, the sets of
  non-simple indecomposables having it in the top and in the socle are
  comparable by inclusion.

The separated quiver has vertices `v+` and `v-` and an edge `u+ -> v-`
for each arrow `u -> v`, including loops. These two conditions have the
following short consequence for a connected Q.

**Quiver reduction.** Q is one of: one vertex with at most one loop; a
single arrow; a source/sink A3; or a single arrow with one loop at exactly
one of its endpoints.

**Proof.** There are no parallel arrows, including multiple loops, since
they would give parallel edges in a separated component. No vertex v can
have both a nonloop incoming arrow `u -> v` and a nonloop outgoing arrow
`v -> w`. Indeed, the corresponding two-dimensional arrow modules have
simple top and socle. The outgoing arrow module has S_v in its top but not
its socle, and the incoming arrow module has S_v in its socle but not its
top. S_v is neither projective nor injective, and its two support sets are
incomparable. This argument also works when u=w.

If there are no loops, Q is therefore bipartite, and its nontrivial
separated component is just Q. The first condition leaves only A1, A2,
and source/sink A3.

Suppose instead that v has a loop. The edge `v+ -> v-` belongs to a
separated component with at most three vertices. Thus v has at most one
other incident arrow. If this arrow is `u -> v`, the separated component
already has edges `u+ -> v-` and `v+ -> v-`, so u has no other outgoing
arrow and no loop. It also has no incoming nonloop arrow, by the preceding
paragraph. There can be no other edge incident to v. Connectivity therefore
leaves exactly the two-vertex quiver with one loop at v. The case of an
arrow leaving the looped vertex is dual. An isolated looped vertex gives
the remaining one-vertex case. ∎

This is a consequence of the existing separated-quiver theorem, not a new
finite census. Its field scope is every field for ordinary split quivers;
it does not assert the same list for valued species.

## 3. All possible relations on the remaining quivers

On A2 or source/sink A3 there are no paths of length two, so admissibility
forces `I=0`. On one vertex with one loop, an admissible ideal of k[t]
is `(t^r)` for some `r>=2`: its generator divides a power of t. The
loopless one-vertex case is k, already r=1 in the list.

It remains to consider `a:u -> v` and a loop rho at v. Every admissible
ideal has the form

```text
B_(r,s) = kQ/(rho^r, a rho^s),     r>=2, 1<=s<=r.
```

To see this without a homogeneity assumption, decompose I by the vertex
idempotents. The loop corner is an ideal in `k[rho]` containing a power of
rho, hence `(rho^r)`. The off-diagonal corner lies in `a k[rho]`, is
stable under multiplication by rho, and contains `a rho^r`; it is
therefore `a(rho^s)` with `s<=r`. Admissibility excludes s=0. These are
the only nonzero possible corners of I. Thus no additional deformation
parameters or nonmonomial relations remain.

If `r>=3`, B_(r,s) has B_(3,1) as a quotient, obtained by imposing
`rho^3=0` and `a rho=0`. If r=2, the only possibilities are B_(2,1) and
B_(2,2). We now rule out B_(3,1) and B_(2,2) by explicit modules over k.

## 4. Two field-independent obstructions

Write a representation of the looped-arrow quiver as
`(U,V; a:U -> V,T:V -> V)`. Thus `T^r=0` and `T^s a=0` for B_(r,s).
Let `V_m=k e_1+...+k e_m`, with `T e_i=e_(i+1)` for i<m and
`T e_m=0`.

For both obstructions use the indecomposable modules

```text
L = (0,V_2; 0,T),
E = (k,k; identity,0),
N = (k,V_2; a(1)=e_2,T).
```

The endomorphism rings of L and N are `k[t]/(t^2)`, and End(E)=k, so
these modules are indecomposable over every field. The inclusion of L
into N on the v-space and the inclusion of E into N on U and the line
`k e_2` give an epimorphism `L direct-sum E -> N`. Neither L nor E
generates N: L has zero u-space, while all images of E are annihilated by T.

For B_(3,1), take

```text
H = (k,V_3; a(1)=e_3,T).
```

Its endomorphism ring is `k[t]/(t^3)`. N embeds in H by the identity at u
and by `e_1 -> e_2, e_2 -> e_3` at v. For every map H -> N, its v-part g
commutes with T and satisfies `g(e_3)=g(T^2 e_1)=T^2 g(e_1)=0`.
Arrow compatibility forces its u-part to vanish. Hence no finite sum of
copies of H surjects onto N.

For B_(2,2), instead take

```text
H = (k^2,V_2; a=identity under the chosen bases,T).
```

Arrow compatibility identifies an endomorphism's u-part with its v-part,
and the latter commutes with T; therefore End(H)=`k[t]/(t^2)` and H is
indecomposable. N embeds in H by `1 -> e_2` at u and the identity at v.
For every map H -> N, arrow compatibility forces its v-part to have image
in `k e_2`. Again, no finite sum of copies of H generates N.

In either algebra we have proved

```text
N in Gen(L direct-sum E) intersect Cogen H,
N notin Gen L,    N notin Gen E,    N notin Gen H.
```

Thus N belongs to `icl(L direct-sum E direct-sum H)` but belongs to none
of `icl(L)`, `icl(E)`, `icl(H)`. This contradicts pointwise image closure,
which is equivalent to distributivity by the existing Lemma PW
(`image-closed:12`, with a direct proof also in Section 2 of
[`Radical reduction and finite descent`](2026-09-13-133048-distributivity-forces-finite-representation-type.md)).
Therefore both B_(3,1) and B_(2,2) have nondistributive image-closed
lattices. Quotient descent leaves only B_(2,1), and duality leaves only
its opposite for the loop-at-source quiver.

The B_(3,1) obstruction was already recorded in the loop-trap notes. The
B_(2,2) obstruction closes the remaining relation choice after quiver
reduction. Neither calculation uses a computational engine or a finite
field specialization.

## 5. The positive algebras and their lattices

For `k[t]/(t^r)`, write L_j for the unique indecomposable of length j.
Powers of t show that `icl(L_j)=add(L_1,...,L_j)`. All image-closed
subcategories are precisely these initial segments and zero, so the
lattice is the chain with r+1 elements.

For A2 and source/sink A3, every indecomposable is projective or injective.
A projective cannot be generated by a family omitting its isomorphism
class, and an injective cannot be cogenerated by such a family. Thus
every additive subcategory is image-closed. The lattices are Boolean on
three and six indecomposables, respectively, as recorded in the hereditary
and Boolean classifications.

For B=B_(2,1), every representation is a pair `(U,V;a,T)` with
`T^2=0` and `im a subset ker T`. Splitting off ker a first removes copies
of S_u. To decompose the remainder, write `W=im a`, choose a basis of
`W intersect im T`, extend it to a basis of im T, and choose preimages
under T. Choose representatives of a basis of `W/(W intersect im T)`
inside W, and extend them to the remaining simple vectors in ker T.
This gives a Jordan basis in which W is spanned by selected socles of
length-two blocks and selected simple blocks. Consequently every module
is a direct sum of exactly the following five possible indecomposable
types:

```text
S_u=(k,0),   S_v=(0,k),   L=(0,V_2),   E=(k,k;identity),
N=(k,V_2;a(1)=e_2).
```

Here E and L are the indecomposable projectives, while S_u and N are the
indecomposable injectives. Thus an image closure cannot acquire any of
these four types unless that type was supplied. The only possible new
type is S_v. Each of L and N forces S_v, by taking the image of its
nonzero radical endomorphism. If neither L nor N is present, the remaining
modules are representations with T=0 of A2, whose additive subcategories
are all image-closed. Hence the only closure rules on these five points are

```text
L forces S_v,       N forces S_v.
```

This is the downset closure of the poset `S_v < L,N` with S_u and E
isolated. Its lattice has `5 * 2^2 = 20` elements and is distributive.
This also gives an independent all-field proof of the old loop-trap
positive case. Passing to the opposite algebra preserves `L_I` through
module duality.

Finally, for a product of algebras, module decomposition and image closure
are componentwise. The lattices are direct products, completing the proof
of the theorem.

## 6. Scope, provenance, and canonical implications

This is `proved/agent`, not owner-checked or independently audited. The
inherited input is the radical-square-zero transport/classification theorem
in the linked 2026-07-13 note; its separated-component and simple-cone
conditions are used explicitly in Section 2. The new steps are their
ordinary-quiver reduction, classification of the remaining admissible
ideals, and the B_(2,2) obstruction. Positive cases and the B_(3,1)
obstruction are rechecked above. The general module criterion is already
proved/agent in the thread. Publication priority has not been established.

This closes the general bound-quiver classification for split basic
algebras, including all basic algebras over algebraically closed fields.
It does not classify valued quivers or nonsplit artin algebras. The
finiteness theorem `image-closed:23` remains stronger in that respect:
it covers all artin algebras and local distributive intervals.

Claim 30 is upgraded from the radical-square-zero classification to the
full split basic classification. The former radical-square-zero criterion
remains in its linked proof note. The hereditary Boolean characterization
and general Boolean characterization remain separately useful statements
about those lattice properties. No manuscript is edited, and no data
files or computational certificates are produced.
