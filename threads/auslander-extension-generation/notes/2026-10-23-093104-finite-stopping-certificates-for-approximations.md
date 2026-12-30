# Finite stopping certificates for approximation towers

Date: 2026-10-23T09:31:04+09:00
Agent: Codex (constructing agent)

Status: proved/agent, not independently audited or owner-checked. The
construction uses established approximation theory and universal extensions.
No novelty claim is made. The concrete advance over the previous note is
that one consecutive equality, at an injective target, certifies permanent
stabilization. For a finite semibrick and an injective cogenerator, it
certifies functorial finiteness and a uniform bound on filtration depth.
No computational experiments or data outputs were produced.

## 1. Conventions and checked sources

A is a finite-dimensional k-algebra, and mod A denotes finite-dimensional
left modules. All subcategories are full, additive, and summand-closed.
For M in mod A, let C_n be the summand closure of n successive extensions
of add M, and let C be their union. Filtration factors are in add M;
the number n is a bound on the number of layers, not on composition length.
The extension product is associative, and taking summands between steps
gives the same C_n. For example, an extension of an object of C_n by an
object of add M lies in C_(n+1), by adding a complement to a filtration
realizing the first object.

The following sources were read locally, after catalog lookup:

- Xiao-Wu Chen, *On extensions of covariantly finite subcategories*,
  [arXiv:0809.3387v2](https://arxiv.org/abs/0809.3387v2), local source
  `references/items/arxiv/0809.3387v2/source/arxiv-source.tex`, lines
  397--489, especially corollaries `corfirst` and `corsecond`. Finite
  iterated extension and summand closures of add M are functorially
  finite. Chen attributes the extension theorem to Gentle--Todorov and
  the iteration result to Sikko--Smalø. Lines 505--540 give Ringel's
  terminating case for an Ext-ordered finite collection.
- Haruhisa Enomoto, *Rigid modules and ICE-closed subcategories in quiver
  representations*, [arXiv:2005.05536v3](https://arxiv.org/abs/2005.05536v3),
  local `references/items/arxiv/2005.05536v3/source/arxiv-source.tex`,
  lines 708--749, lemma `ice:lem:covfincover` and proposition `prop:ffwide`.
  For image-closed subcategories, a finite cover is equivalent to
  covariant finiteness, with the dual statement for cocovers. This is
  credited there to Auslander--Smalø. For wide subcategories, either
  one-sided finiteness is equivalent to functorial finiteness and to
  being a module category of an artin algebra. These are known results,
  including results of the owner, not discoveries here. The source uses
  right modules; passage to the opposite algebra gives our convention.
- Enomoto, *Schur's lemma for exact categories implies abelian*,
  [arXiv:2002.09241v1](https://arxiv.org/abs/2002.09241v1), local source
  `references/items/arxiv/2002.09241v1/source/arxiv-source.tex`, lines
  343--355 and 538--550: Filt B is a length wide subcategory with simple
  objects B. The module-category antecedent is Ringel's theorem.
- Frank Lukas, *Prüfer modules in filtration categories of semibricks*,
  [arXiv:2402.13142v4](https://arxiv.org/abs/2402.13142v4), local source
  `references/items/arxiv/2402.13142v4/source/Pruefer_modules_in_filtration_categories_of_semibricks_arxiv.tex`,
  lines 494--550: universal extensions and their characterization by
  an isomorphism of connecting Hom-to-Ext maps; lines 588--614: iteration
  and preservation of the semibrick socle. The construction is credited
  to Bongartz and its uniqueness to Happel--Unger. A projective-dimension
  hypothesis is introduced at line 615 for later results. We use only
  the finite-stage construction preceding that hypothesis and give
  the approximation proof below directly. No assertion about an infinite
  envelope or universal localization is used.
- Ringel, [arXiv:1301.1251v2](https://arxiv.org/abs/1301.1251v2), full
  Auslander bijection and minimal determiners, with source locators in
  the preceding thread note.

## 2. One consecutive equality is enough at an injective target

Fix a finite injective module I, not necessarily a cogenerator. By the
finite-extension theorem, choose a minimal right C_n-approximation

    f_n : J_n -> I.

Let D_n be any right determiner of f_n. The following conditions are
equivalent, for each n>=1:

1. f_(n+1) factors through f_n.
2. Ext^1_A(M,J_n)=0.
3. f_n is a right C-approximation of I.
4. Im Hom(D_n,f_(n+1)) = Im Hom(D_n,f_n).

Since f_n always factors through f_(n+1), condition 1 is also equality
of their right-equivalence classes. Thus this sequence cannot have a
temporary plateau. Its first plateau is permanent.

Proof of 1 implies 2. Consider any extension

    0 -> J_n --j--> E -> M -> 0.

Its middle term belongs to C_(n+1). Injectivity of I extends f_n to
g:E->I. Condition 1 implies that f_n approximates C_(n+1), so g=f_n h
for some h:E->J_n. Then f_n h j=f_n. Minimality makes h j invertible,
so (h j)^(-1)h is a retraction of j. Every such extension splits.

Proof of 2 implies 3. By extension induction in the first variable,
Ext^1(C,J_n)=0 for all C in C. It suffices to show factorization for
objects with an actual add M-filtration, since the assertion passes to
summands. Suppose 0->K->E->L->0 has L in add M and a shorter filtration
on K. For g:E->I, induction factors g|K as f_n a. Vanishing of
Ext^1(L,J_n) extends a to b:E->J_n. The difference g-f_n b factors
through L, and its map L->I factors through f_n since L belongs to
C_n. Adding this factorization proves the assertion for E.

Condition 3 immediately implies 1. For 1 iff 4, the inclusion from the
right side of 4 into its left side is automatic. The opposite inclusion
is precisely the right-D_n determination test for f_(n+1) to factor
through f_n. QED.

The ordinary Ext test in condition 2 is often simpler to calculate than
condition 4. Auslander's contribution is an exact translation into the
factorization/submodule language, not a claim that this always improves
the computational complexity of the test.

## 3. Image-closed subcategories: one target detects one-sided finiteness

Now let I be a finite injective cogenerator, for example D(A_A), and
assume that C is closed under images. Then

    C is contravariantly finite
      iff I has a right C-approximation
      iff the sequence [f_n] has a consecutive equality.

Only the second implication needs explanation beyond Section 2. If
f:J->I is a right C-approximation, each X in C embeds in I^a. The
components of this embedding factor through f, yielding an embedding
X->J^a. Thus J in C is a finite cocover. The dual of the checked
Auslander--Smalø finite-cover criterion gives contravariant finiteness.
Conversely, if I has a minimal right C-approximation f, its source
belongs to C_N for some N. Then f_n is right equivalent to f for every
n>=N, proving the last equivalence.

Dually, approximate a projective generator from the left by C_n.
One consecutive equality in that sequence is permanent, and, when C is
image-closed, occurs if and only if C is covariantly finite. Thus two
finite stopping certificates give functorial finiteness for an
image-closed, finitely extension-generated subcategory. This applies
conditionally to ICE-closed examples of that form. It does not assert
that arbitrary ICE-closed subcategories admit such a finite generating
collection.

For wide C, one side is enough, by Enomoto's checked proposition:
contravariant, covariant and functorial finiteness are equivalent.

## 4. Semibricks: the certificate also bounds all filtration lengths

Let B={B_1,...,B_r} be a nonempty finite semibrick, M its direct sum,
and W=Filt B. Write W_n=C_n. Since W is a length abelian category
with simple objects B, W_n is exactly the class of objects of W with
internal Loewy length at most n. It is closed under subobjects and
quotients taken within W, as well as finite sums and summands.

For the minimal right W_n-approximations f_n:J_n->I, all of the
conditions in Section 2 are further equivalent to

    W = W_n.

To prove the nontrivial direction, condition 3 makes J_n a finite
cocover of W, by the embedding argument in Section 3. Every X in W
is therefore a subobject in W of J_n^a. Since J_n belongs to W_n,
the internal Loewy length of X is at most n. Hence W=W_n. The converse
is immediate. In particular,

    W is functorially finite
      iff Ext^1(B_i,J_n)=0 for every i at some finite stage n
      iff Im Hom(D_n,f_(n+1))=Im Hom(D_n,f_n) at some stage n.

The least such stage is exactly the supremum of the internal Loewy
lengths of objects of W. If no such stage exists, f_(n+1) fails to
factor through f_n for every n. The previous general determiner
criterion then implies that their minimal determiners eventually
leave add D for every fixed finite D.

Upon termination J_n is an injective cogenerator of W. Indeed, the
Ext vanishing extends from B to all of W by dévissage, and J_n
cogenerates W. Thus the certificate also supplies the finite object
from which the module-category description of W can be recovered.

## 5. Construct the approximations using universal extensions

For clarity in this construction assume that k is algebraically closed,
so End(B_i)=k. No hereditary or projective-dimension hypothesis is imposed.
Put d_i=dim_k Hom(B_i,I) and set

    J_1 = direct_sum_i B_i^(d_i).

Let f_1:J_1->I evaluate chosen bases of Hom(B_i,I). This induces
isomorphisms Hom(B_i,J_1)->Hom(B_i,I).

Given J_n and f_n, let e_(i,n)=dim_k Ext^1(B_i,J_n). Choose the
universal extension

    0 -> J_n --u_n--> J_(n+1) -> L_n -> 0,
    L_n = direct_sum_i B_i^(e_(i,n)),

so that, for every i, the connecting map

    Hom(B_i,L_n) -> Ext^1(B_i,J_n)

is an isomorphism. Extend f_n along u_n to f_(n+1):J_(n+1)->I,
using injectivity of I. Then f_n is the minimal right W_n-approximation
for every n. Here is the finite-stage proof.

First, Hom(B_i,u_n) is an isomorphism by the connecting-map condition.
Consequently Hom(B_i,f_n) is an isomorphism at every stage. If a
nonzero direct summand of J_n were killed by f_n, it would contain a
simple subobject B_i in W, contradicting injectivity of this Hom map.
Thus f_n is right minimal.

For the approximation property, induct on n. Let E belong to W_(n+1)
and write 0->K->E->L->0 with K in W_n and L in add B. Given g:E->I,
factor g|K through f_n, and push out the extension along the resulting
map K->J_n. This gives 0->J_n->E'->L->0 and g':E'->I restricting
to f_n. Universality makes this extension a pullback of the displayed
universal extension along some L->L_n. There is therefore a map
a:E'->J_(n+1) restricting to u_n. The difference g'-f_(n+1)a factors
through L. That remaining map L->I factors through f_n and hence
through f_(n+1). Correcting a gives the required factorization of g.
Finally, J_(n+1) belongs to W_(n+1), so this is a right approximation.

The construction stops exactly when every e_(i,n) is zero. Thus the
calculation at each stage uses finite-dimensional Hom and Ext spaces
and finite universal extensions; one need not enumerate indecomposables
in W_n. Over an effectively presented field and algebra these provide
finite operations, but this note contains no implementation or timing claim.

This is a terminating-on-positive-instances procedure for functorial
finiteness of Filt B. It is not a total decision algorithm: any finite
number of strict steps only rules out termination through that stage.

## 6. Terminating and nonterminating examples with the same Ext quiver

For A=k[x]/(x^L), L>=2, take B={S} and I=A. Then

    J_n = A/(x^min(n,L)),

with the natural socle embeddings into I. For n<L, Ext^1(S,J_n)=k;
at n=L it is zero. The first plateau is exactly L, and W=mod A.
For example this follows from the alternating x and x^(L-1) resolution
of S: for n<L the relevant kernel has dimension n and the image of x
has dimension n-1. The universal nonsplit extension adds one to the
uniserial length. At n=L, I is injective.

For a homogeneous regular simple R of the Kronecker algebra, take
B={R} and the ambient injective cogenerator I=D A. Here d=dim Hom(R,I)=2,
so the construction gives J_n=R[n]^2. The universal extension is the
direct sum of the two nonsplit extensions of R by R[n], and
Ext^1(R,J_n) has dimension two at every stage. The procedure never
stops, consistently with the previous explicit non-finiteness proof.
The multiplicity two here is essential: the previous note used the
smaller target S_1, not the full injective cogenerator.

Both semibricks have one object, endomorphism ring k, and a one-dimensional
self-Ext group. Thus these first-order data, or the Ext quiver alone,
do not decide termination. Even among terminating examples, the first
plateau can occur at arbitrarily large L with those data fixed. This
does not rule out bounds using further information about A or the brick.

As a known positive boundary, if the semibrick can be ordered so that
Ext^1(B_i,B_j)=0 for i<=j, Ringel's filtration-reordering argument in
Chen's checked source gives W=W_r. The present criterion must therefore
stop by stage r. This is an existing finiteness theorem, not a new
application claimed to enlarge its scope.

## 7. Assessment and remaining work

The result supplies a finite positive certificate for functorial finiteness,
an actual construction of the certificate for finite semibricks, and a
translation to Auslander submodule coordinates. It improves the earlier
formulation from eventual stabilization to a single consecutive equality.
The usual Ext-injectivity test is an equally valid, often simpler way to
recognize the stopping point. Universal extensions and finite-(co)cover
criteria are established literature, so novelty is not established merely
by combining them here.

The next substantive objective is a finite negative certificate for
nontermination, or a structural stopping bound beyond the Ext-ordered
case. The original Kronecker calculation provides such a negative proof
for homogeneous tubes. Neither a fixed number of strict steps nor the
one-loop Ext quiver provides one in general. No new external conjecture
has been selected, and no derived-category work is pursued.

## Canonical implications

Record the owner's focus on functorial finiteness in the existing thread.
Retain the previous approximation criterion and explicit example, and add
the injective-target stopping theorem and constructive semibrick criterion.
Remove derived investigations from the current opportunities while
preserving their earlier evidence. Do not change other thread allocations.
