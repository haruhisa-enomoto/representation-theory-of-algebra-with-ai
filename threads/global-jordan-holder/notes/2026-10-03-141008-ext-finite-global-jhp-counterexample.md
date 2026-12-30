# An Ext-finite length category with global torsion JHP and infinitely many bricks

Date: 2026-10-03T14:10:08+09:00
Agent: /root
Status: `proved/agent`; constructing-agent proof, not independently audited
or owner-checked. Publication novelty is not certified.

## Mandate and conclusion

The owner explicitly requested a goal and a complete settlement of the
Hom-finite, Ext-finite strengthening of the finite-rank global-JHP question.
The target is brick finiteness, equivalently finiteness of torsion classes,
assuming finitely many ordinary simple types and JHP for every torsion class.
The authorized task permits analytic constructions and exact computations,
but does not authorize manuscript editing. A proof at the stated scope or
a counterexample satisfying all hypotheses resolves the goal; a partial
case or another reformulation does not. Independent audits remain deferred
under standing research conventions.

**Theorem.** There is a skeletally small C-linear abelian length category C
with the following properties:

1. C has exactly two simple isomorphism classes S,T, both with endomorphism
   ring C.
2. Hom_C(X,Y) and Ext^i_C(X,Y) are finite-dimensional for all objects X,Y and
   every i>=1. Moreover Ext^i_C(X,Y)=0 for i>2.
3. Every torsion class has JHP in its inherited exact structure.
4. The bricks are exactly S and objects B_m, m>=0, where B_0=T and B_m is
   uniserial with composition word S^m T from top to socle. In particular
   there are infinitely many bricks and infinitely many torsion classes.
5. C has no nonzero injective objects.

Thus Ext-finiteness does not restore the Artin finiteness implication,
even over an algebraically closed field, even with two scalar simples,
and even when Ext vanishes above degree two. This answers both the
degree-one and the all-degrees interpretations of Ext-finiteness.

The construction below works over any algebraically closed characteristic-zero
field; fix k=C throughout to avoid irrelevant field qualifications. No claim
about this construction in positive characteristic is needed or made.

## The algebra and the length category

Use right modules, with paths multiplied in traversal order. Let Q have
vertices e,f, loops x,y at e, and one arrow a:e->f. Set

```text
A = kQ / (yx - xy - x^2, ya),
J = (x,y,a).
```

Let C be the category of finite-dimensional right A-modules M annihilated
by some power of J. This is the category of finite-dimensional nilpotent
representations of this bound quiver, not the category of all finite-dimensional
A-modules. Kernels and cokernels preserve nilpotence. If J^p annihilates a
submodule and J^q annihilates its quotient, J^(p+q) annihilates the extension.
Thus C is abelian and extension-closed, and it is a length category. Its only
simples are the one-dimensional vertex modules S at e and T at f. In
particular ordinary composition length equals k-dimension. Hom-finiteness
is immediate. One can pass to a small skeleton when desired.

The corner R=eAe is the Jordan plane

```text
R = k<x,y> / (yx-xy-x^2) = k[x][y; delta],
delta = x^2 d/dx.
```

The reduction yx -> xy+x^2 gives the basis x^i y^j, i,j>=0. It has no
overlap ambiguity. The additional reduction ya -> 0 also has no overlap
with it. Consequently A has vector-space basis

```text
{x^i y^j : i,j>=0}  union  {x^i a : i>=0}  union  {f},
```

where x^0 y^0=e. In particular R is a domain, as is also immediate from
its Ore-extension description. All arrows have degree one, and every
homogeneous component of A is finite-dimensional.

As a left R-module, Ra is k[x]a with

```text
x(p(x)a) = xp(x)a,
y(p(x)a) = x^2 p'(x)a.
```

These identities follow from yx^m=x^m y+m x^(m+1) and ya=0.

## A geometric lemma about constant matrix stabilizers

We first prove the ingredient that excludes additional bricks with a
multiple socle. The proof uses vector bundles only as a finite-dimensional
endomorphism argument; the counterexample itself is the module category
specified above.

**Lemma.** Let N be a k[x]-submodule of k[x]^r containing x^d k[x]^r for
some d, and suppose delta(N) is contained in N, where delta=x^2 d/dx acts
componentwise. If

```text
E_N = {beta in Mat_r(k) : beta N is contained in N}
```

is a division algebra, then r=1.

**Proof.** Put z=1/x and regard x as a local parameter at infinity on P^1.
The lattice N determines a finite-length quotient of the trivial bundle
O_(P^1)^r supported at infinity: its stalk is k[[x]]^r / N-hat, where
N-hat is the completion of N. Let E be the kernel of this quotient map.
Then E is a vector bundle of rank r, and E restricts to the standard
trivial bundle on A^1_z. Membership in N is determined modulo x^d, so
completion does not change the constant matrices preserving it.

Let G_a act on P^1 by z -> z+t and act on the trivial bundle by the identity
on its fibers. On jets at infinity the induced substitution is

```text
x -> x/(1+tx),
```

which is exp(-t delta). On k[x]/(x^d), delta is nilpotent, so this exponential
is a finite polynomial in t. Since N is delta-stable, its image modulo x^d
is stable under this action. Hence the quotient sheaf and its kernel E
have algebraic G_a-linearizations.

Every G_a-equivariant endomorphism of E restricts on A^1 to a polynomial
matrix F(z) satisfying F(z+t)=F(z), and is therefore a constant matrix.
Conversely, a constant matrix extends across infinity exactly when it
preserves N-hat, equivalently N. Consequently

```text
End_(G_a)(E) = E_N.
```

It remains to show that a G_a-equivariant vector bundle on P^1 whose
equivariant endomorphism algebra is a division algebra has rank one.
By the splitting theorem for vector bundles on P^1, write its underlying
bundle as a direct sum of line bundles O(d_i).

If not all d_i coincide, let F be the subbundle consisting of all summands
of maximum degree. This subbundle is intrinsic: it is the image of the
evaluation map from the global sections of E twisted by the negative of
that maximum degree. It is therefore G_a-stable. Its quotient Q is a
nonzero vector bundle of strictly smaller splitting degrees. Thus
Hom(Q,F) is a nonzero finite-dimensional rational G_a-representation.
Every nonzero such representation has a nonzero invariant vector: in
characteristic zero the action is exp(tD) for a nilpotent operator D, and
ker D is nonzero. Choose a nonzero equivariant map h:Q->F. The composite

```text
E -> Q --h--> F -> E
```

is nonzero and square-zero. This contradicts the division hypothesis.

If all d_i=d, tensor with the canonically G_a-linearized O(-d). The
resulting underlying bundle is O^r, and its G_a-linearization is a rational
representation on k^r: all global automorphisms of O^r are constant
matrices. Write this representation as exp(tD), with D nilpotent. If D
is nonzero, D itself is a nonzero nilpotent equivariant endomorphism. If
D=0 and r>1, any rank-one projection is a nonzero noninvertible equivariant
endomorphism. Both cases contradict division. Therefore r=1. QED.

The only external theorem in this argument is the ordinary splitting
theorem for vector bundles on P^1. A checked source is William F. Sawin,
[*An elementary proof that vector bundles on P^1 split*](https://arxiv.org/abs/1111.0702v2),
local source `references/items/arxiv/1111.0702v2/source/arxiv-source.tex`,
lines 154–176. The statement is exactly the splitting theorem used here;
no equivariant splitting assertion is imported. The equivariant argument
above is part of this constructing-agent proof.

## Classification of every brick

The vertex module T=fA is projective and simple. Let M be a nonsimple
brick in C. A quotient M->T would split, contradicting indecomposability.
Thus the top of M is a nonzero sum of copies of S. If S embedded in M,
a composite M->S->M would be a nonzero noninvertible endomorphism. Hence

```text
soc M = T^r,  r>=1.
```

Pass to the finite-dimensional k-dual M^*, a left A-module. Its top is T^r.
Choose a basis of fM^*. The corresponding map (Af)^r -> M^* is surjective:
it is surjective on the top, and its cokernel is a finite-dimensional
J-nilpotent module with zero top. It is an isomorphism on f-components.
On e-components it presents M^* as

```text
k[x]^r / N,
```

where N is a k[x]-submodule containing x^d k[x]^r for some d. Since y acts
on Ra by delta, N is delta-stable.

An endomorphism of M^* is determined by its matrix beta on fM^*=k^r,
because this component generates M^*. It exists exactly when beta
preserves N. Thus

```text
End_A(M)^op = End_A(M^*) = E_N.
```

The lemma forces r=1. Now N is an ideal in k[x] containing a power of x,
so N=(x^m) for some m>=0. It is automatically delta-stable. Denote the
dual right module by B_m. The case m=0 gives B_0=T; all nonsimple bricks
are among the B_m with m>=1.

For explicit right-module matrices, B_m has e-component k^m and f-component
k. With row vectors indexed 0,...,m-1, its nonzero arrow entries are

```text
X_(i,i+1) = 1,
Y_(i,i+1) = m-2-i       (0<=i<=m-2),
A_(m-1,0) = 1.
```

They satisfy YX-XY=X^2 and YA=0. Their nonzero submodules are exactly

```text
B_0 subset B_1 subset ... subset B_m,
```

with each B_i realized by the last i source coordinates and the target
coordinate. To see completeness, the source component of a submodule
must be invariant under the single nilpotent Jordan block X, so it is
a terminal coordinate subspace. Any nonzero such source subspace has
nonzero image under A, so its target component is k. A nonzero submodule
with zero source is B_0. This proves uniseriality and the composition
word S^m T.

Each B_m is a brick. Indeed, in any length category a module with simple
socle T occurring exactly once has no nonzero noninjective endomorphism:
its kernel would contain T, making its nonzero image both a quotient
without T and a submodule containing T. An injective endomorphism of a
finite-length object is invertible. Here its endomorphism ring is k,
also directly from the presentation with r=1.

The complete brick list is therefore

```text
{S} union {B_m : m>=0}.
```

## All torsion classes and their Jordan–Hölder property

We give a direct classification, so this counterexample does not depend
on the earlier general characterization theorem.

First, every torsion class in a length category is determined by its
bricks. If X is a nonbrick in a torsion class, take a nonzero noninvertible
endomorphism h. Both im h and coker h are shorter quotients in the torsion
class, and the exact sequence with these two terms filters X. Induction
on length gives a filtration by bricks belonging to that class.

Write L=Filt(S). For each m>=1, put

```text
U_m = {X : Hom(X,B_(m-1))=0}.
```

This left Hom-orthogonal is a torsion class. Between the listed bricks,

```text
Hom(S,B_j)=0,
Hom(B_i,B_j) != 0  iff  i<=j.
```

For the second assertion, every nonzero map between B_i and B_j is monic
by the socle-once argument, and the displayed submodule chain supplies
the maps when i<=j. Hence the bricks in U_m are S and all B_j with j>=m.
Moreover

```text
U_m = Filt(S,B_m).
```

Indeed B_j/B_m belongs to Filt(S) whenever j>=m, so every one of these
bricks lies in the right-hand side, and the brick-filtration observation
gives equality.

The full list of torsion classes is

```text
0,  L,  add(T),  C,  and U_m for m>=1.
```

To prove completeness, a torsion class containing B_m for m>=1 contains
S as a quotient. It then contains every B_j with j>=m, by extension
closure. If it also contains T, it contains both ordinary simples and
equals C. Otherwise the least index of a B_m it contains determines
exactly U_m. The cases with no such B_m give 0,L,add(T), or C as listed.

The relative simples of U_m are S and B_m: all proper nonzero subobjects
of B_m are the excluded B_i with i<m, while B_j for j>m contains B_m.
Their ordinary composition vectors, in coordinates (S,T), are

```text
v(S)=(1,0),  v(B_m)=(m,1).
```

Every relative composition series exists by ordinary finite length. If
X in U_m has ordinary vector (a,b), every such series has exactly b
factors B_m and a-mb factors S. Thus U_m has JHP. The other four torsion
classes have relative-simple sets respectively empty, {S}, {T}, {S,T},
and have JHP as well.

There is a strict infinite descending chain

```text
C > U_1 > U_2 > U_3 > ...,
intersection_m U_m = L.
```

This proves the asserted infinitude and global JHP.

## Homological finiteness in every degree

For clarity, the Ext groups in the theorem are Yoneda Ext in C itself.
Let G be the abelian category of all locally J-nilpotent right A-modules.
Every object of G is the union of finite-dimensional submodules, because
A/J^d is finite-dimensional for every d. Thus G is the Ind-category of C.

The inclusion C->G preserves Yoneda Ext in every degree. Here is the
finite-length argument. Given an n-extension in G between finite objects,
choose a finite submodule of its term nearest the right endpoint that
surjects onto that endpoint. Its kernel is finite; choose finitely many
lifts of generators of that kernel in the next term, and continue to
the left, including the given left endpoint at the last step. Local
finiteness makes every chosen submodule finite. This constructs a finite
subextension. The same procedure can include prescribed finite submodules
in each term by first including their images in the following term.
Apply this version to a finite zigzag of extension morphisms, processing
the vertices in the direction of the arrows, to obtain a zigzag of finite
extensions. This proves both surjectivity and injectivity on Yoneda classes.

For i=e,f, define the restricted graded dual

```text
I_i = direct_sum_(d>=0) Hom_k((Ae_i)_d,k).
```

It belongs to G and is injective there. Indeed, for any locally nilpotent
right module X, evaluation and adjunction give

```text
Hom_A(X,I_i) = Hom_k(Xe_i,k).
```

For the reverse map a functional lambda gives m -> [b -> lambda(mb)].
Because m is killed by a power of J, this functional of b has finite
graded support and lies in I_i. The right-hand functor is exact, proving
injectivity.

Let S_l,T_l be the left vertex simples, and put P_e=Ae, P_f=Af. There are
graded projective resolutions, with grading shifts suppressed,

```text
0 -> P_e -> P_e^2 -> P_e -> S_l -> 0,
     w |-> (w(y-x), -wx),     (u,v) |-> ux+vy;

0 -> P_e -> P_e -> P_f -> T_l -> 0,
     w |-> wy,               u |-> ua.
```

The second is exact because the annihilator of a inside R is Ry and R
is a domain. For the first, the displayed composite is the defining
relation yx-x^2-xy. Its first map is injective since right multiplication
by x is injective in R. The image of the next map is the positive-degree
ideal of R. Finally, with H_R(t)=(1-t)^(-2), its kernel has Hilbert series

```text
2t H_R(t) - (H_R(t)-1) = t^2 H_R(t),
```

which is exactly the Hilbert series of the already embedded first term.
This proves exactness degree by degree.

Restricted graded duality is exact on these locally finite graded modules.
It gives injective resolutions in G:

```text
0 -> S -> I_e -> I_e^2 -> I_e -> 0,
0 -> T -> I_f -> I_e   -> I_e -> 0.
```

For finite X, every Hom(X,I_i) is finite-dimensional by the adjunction
above. Therefore Ext^j_G(X,S) and Ext^j_G(X,T) are finite-dimensional and
vanish for j>2. Induction along a composition series of any finite Y,
using the long exact sequence, proves the same conclusions for X,Y.
The comparison with C proves the theorem's all-degree assertion.

In particular the simple-pair tables, with rows denoting the first argument
and columns the second, are

```text
               Ext^1                  Ext^2
              S     T                S     T
       S      2     1          S      1     1
       T      0     0          T      0     0.
```

These entries follow directly from the two resolutions: after applying
Hom from a simple, their differentials vanish, since their entries lie
in J. Thus C has homological dimension exactly two, and only two
independent simple self-extension directions are needed for the counterexample.

## Injectives and finite-dimensional quotients

No nonzero object of C is injective. If a finite injective contained T,
injectivity would extend this embedding along T->B_m for every m. Since
T is the essential socle of B_m, each extension would be monic, contradicting
finite length. If it contained S, use instead the source-only modules
k[y]/(y^m), with x=0 and zero f-component. They satisfy the relations and
have essential socle S, giving the same contradiction. Every nonzero
finite-length object has S or T as a subobject.

For every N>=1, A/J^N is finite-dimensional, of dimension N(N+3)/2 by
the displayed basis. Its bricks are exactly

```text
S, B_0, B_1, ..., B_(N-1).
```

The same torsion-class and relative-factor argument, with these bounded
indices, gives global JHP, exactly N+1 bricks, and exactly N+3 torsion
classes. For N>=2 these quotients all have the same ordinary quiver:
two vertices, two loops at e, and one arrow e->f. Thus even the fixed
ordinary quiver, not merely the number of vertices, does not uniformly
bound brick lengths or brick numbers among finite-dimensional algebras
with global torsion JHP.

## Evidence and canonical implications

This is an analytic counterexample, with the complete brick and torsion
classification and the Ext calculation proved above. Exploratory QPA
calculations of finite images and sample submodules suggested the Jordan-plane
construction; no bounded census is used as a completeness argument or as
load-bearing evidence. They remain disposable scratch work. No durable
data output or computational certificate is required for the analytic proof.

Strengthen Claim 49 with the Ext-finite counterexample and replace the
ledger's unresolved Ext-finite boundary. The preceding
[boundary note](2026-10-03-133720-global-jhp-ext-finite-boundary.md) remains
historical evidence of the formerly unresolved question and its no-self-extension
subcase. The earlier [arbitrary-field construction](2026-10-03-131624-global-jhp-finite-rank-brick-infinite-counterexample.md)
retains its stated scope, including positive characteristic, but its infinite
Ext^1 space is no longer necessary in characteristic zero. No manuscript
was edited and no independent mathematical audit was performed.
