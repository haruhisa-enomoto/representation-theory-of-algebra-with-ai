# Global Jordan–Hölder in abelian length categories

Date: 2026-10-03T11:27:26+09:00
Agent: /root
Status: `proved/agent`; constructing-agent proof, not independently audited
or owner-checked. No publication novelty claim.

## Statement and relation to the owner's question

The owner asked whether the global torsion JHP characterization should
be formulated in an abelian length category rather than through a quiver.
It can. Neither a quiver, enough injectives, nor finitely many ordinary
simples is needed. The scalar-simple assumption in the uniserial version
must, however, be retained or replaced.

Let C be a skeletally small abelian length category. A torsion class is
a full isomorphism-closed subcategory closed under finite sums,
quotients and extensions. A brick is a nonzero object with division
endomorphism ring. All exact structures are inherited from C.

**General theorem.** The following are equivalent:

1. Every torsion class in C has JHP.
2. For every brick B, all its nonzero subobjects are bricks, and any
   two nonzero subobjects U,V of B admit a monomorphism U→V or V→U.

The monomorphism in condition 2 need not commute with the given
inclusions into B. The condition is a total ordering of isomorphism
classes by embeddability, not necessarily a total ordering of actual
subobjects by inclusion. Under the first clause, any nonzero map
between such U,V is automatically monic, so the second clause can
equivalently be written Hom(U,V)≠0 or Hom(V,U)≠0.

**Scalar-simple corollary.** Suppose additionally that C is k-linear
over a field k and End_C(S)=k for every ordinary simple S. Then the
equivalent conditions above are also equivalent to:

3. Every brick is uniserial and every nonzero subobject of a brick
   is a brick.
4. Every brick is uniserial with simple socle occurring exactly once
   among its ordinary composition factors.

No separate Hom-finiteness assumption is needed in this formulation.
The proof below only uses the stated scalar endomorphism property.
This is the same short characterization as in Claim 46, now in an
abelian length category rather than a finite-dimensional module category.
Uniseriality is sufficient without the scalar-simple assumption, but
is not necessary without it.

The proof has two elementary categorical replacements for the earlier
module argument: pushouts compute the ambient Grothendieck group, and
a finite essential quotient of a pushout replaces the injective hull.

## Ambient Grothendieck groups without Artinian support

Let T be any torsion class in C, and let supp T be the set of ordinary
simple types appearing in its objects. The natural map is an isomorphism
onto the support subgroup:

```text
K0(T) → Z^(supp T) ⊆ K0(C).
```

Here Z^(supp T) denotes finitely supported integer combinations of the
simple types; supp T need not be finite.

For an object X which embeds in some Y∈T, define a virtual class

```text
q(X) = [Y] − [Y/X]  in K0(T).
```

This is independent of the chosen embedding. Given embeddings X→Y
and X→Z with Y,Z∈T, form the pushout P=Y amalg_X Z. Since P is a
quotient of Y⊕Z, it belongs to T. The two exact sequences

```text
0 → Y → P → Z/X → 0,
0 → Z → P → Y/X → 0
```

are entirely in T and give
[Y]−[Y/X]=[Z]−[Z/X].

Every ordinary simple S in supp T embeds in a quotient of an object
of T: take the quotient immediately before an occurrence of S in an
ordinary composition series. Hence q(S) is defined. Send the ordinary
simple basis vector [S] to q(S). This defines a homomorphism
g:Z^(supp T)→K0(T).

For an ordinary composition series 0=X_0⊂...⊂X_m=X of X∈T, compute
q(X_j/X_(j−1)) using its embedding in X/X_(j−1), which belongs to T:

```text
q(X_j/X_(j−1)) = [X/X_(j−1)] − [X/X_j].
```

Summing telescopes to [X]. Thus g is inverse to the natural map.
This proves the assertion without projectives, injectives, finiteness
of the support, or an ambient ring.

Applying this argument in C^op gives the corresponding statement for
every torsion-free class F in C. Consequently, for either a torsion
or a torsion-free class E,

```text
E has JHP
  ⇔ the ordinary classes of its relative simples, indexed by
     isomorphism classes, are linearly independent in K0(C).
```

For the forward direction, JHP gives a multiplicity homomorphism for
each relative simple, so their classes freely generate K0(E); apply
the just-proved injectivity. For the reverse direction, every object
has a finite relative composition series, and independence determines
all factor multiplicities. Distinct relative simples with identical
ordinary classes count as a dependence, not as a duplicate to discard.

This strengthens the previous Artinian-support formulation of Claim 44.
The earlier argument was valid but its Artinian hypothesis is unnecessary
in an abelian length category.

## Socles and subobjects of bricks

The following equivalence holds for any nonzero object M of C:

```text
every nonzero subobject of M is a brick
  ⇔ soc M is simple, say S, and [M:S]=1.
```

For the reverse implication, every nonzero subobject U of M contains
S. A nonzero endomorphism of U with nonzero kernel would kill S.
Its image would then be a quotient of U/S, which has no S factor,
and a nonzero subobject of U, which contains S. This is impossible,
so the endomorphism is invertible by finite length.

For the forward implication, the socle cannot contain a direct sum
of two nonzero simples, which would be a nonbrick subobject. Thus it
is simple S. If S occurs a second time, an ordinary composition series
provides a nonsimple subobject U with an epimorphism U→S. Composing
with S→U gives a nonzero noninvertible endomorphism, a contradiction.

The same kernel/image argument shows that every nonzero map between
two objects having the same simple socle S occurring once is monic.

## Necessity in the general theorem

Assume every torsion class has JHP. For a brick B let
T(B)=Filt(Fac B), where Fac allows quotients of finite sums. Every
nonzero object of T(B) receives a nonzero map from B, using the first
nonzero term of a Fac B filtration. If that object embeds into B,
the composite is an invertible endomorphism of B. Hence B is relative
simple in T(B).

By the ambient-K0 result, the relative multiplicity of B in T(B)
extends to an integer linear functional f on Z^(supp T(B)). It
satisfies f(v(B))=1. Every proper quotient Q of B has smaller ordinary
length, so its relative factors cannot include B and f(v(Q))=0.

Choose an ordinary composition series of B beginning with a simple
subobject S. Differences of consecutive quotient vectors give
f(v(S))=1 and f(v(L))=0 for every subsequent ordinary factor L.
Thus S occurs once. If there were another simple subobject S',
starting a series with S' would give f(v(S'))=1, whereas its occurrence
in B/S would give zero. Thus soc B=S is simple and occurs once.
The preceding lemma proves that all nonzero subobjects of B are bricks.

Suppose nonzero U,V⊆B admit no monomorphism in either direction.
Every nonzero map between them would be monic by the lemma, so
Hom(U,V)=Hom(V,U)=0. Both are relative simples of T(U⊕V): any nonzero
object of that torsion class receives a nonzero map from U or V;
if it embeds in U, the map from V is impossible and the map from U
gives an invertible endomorphism. The same applies to V.

Put K=U∩V and N=U+V inside B. All nonzero subobjects of B contain
S, so K contains S. The torsion class contains N and the sequences

```text
0 → U → N → V/K → 0,
0 → V → N → U/K → 0.
```

The first gives a relative composition series containing U. The second
does not: V is a distinct relative simple, and U/K has no S factor,
whereas U contains S. This contradicts JHP. Thus subobjects are
comparable up to monomorphism, proving condition 2.

## A finite common essential extension

We need no injective hull for sufficiency. Let B,C have the same simple
socle S occurring once, and form E=B amalg_S C using chosen socle
identifications. The canonical maps B,C→E are monic and
[E:S]=[B:S]+[C:S]−1=1.

Choose a subobject L⊆E maximal among those with L∩S=0. Such L exists
by finite length. Put D=E/L. The copy of S in D is essential: a nonzero
subobject disjoint from S would lift to a subobject of E properly
containing L and still disjoint from S, contradicting maximality.
Consequently soc D=S and [D:S]=1, so D is a brick.

Both B and C still embed in D. Indeed a nonzero intersection of L
with either one would contain its essential socle S, contradicting
L∩S=0. Thus any two such objects embed into a single brick D of C.

## Sufficiency in the general theorem

Assume condition 2, and fix a torsion class T. Its relative simples
are bricks because images of their endomorphisms belong to T. Thus
each has a simple socle occurring once.

Let B,C be relative simples with the same socle S. Embed both into
the brick D from the preceding construction. Condition 2 supplies
a monomorphism in one direction, say B→C. Its image is an object
of T, so relative simplicity of C forces the map to be an isomorphism.
There is therefore at most one relative-simple isomorphism class of
T for each ordinary socle type.

First suppose supp T is finite, of size s. There are at most s relative
simples. Their ordinary vectors span Q^(supp T): all vectors of
objects of T are sums of relative-simple vectors, and differences
of consecutive ordinary quotients produce every support coordinate.
Hence there are exactly s such vectors and they are independent.
This proves JHP by the ambient criterion, or directly by comparing
the factor multiplicities of two relative composition series.

For arbitrary support, fix an object X∈T and the finite set J of its
ordinary simple factors. Let C_J be the Serre subcategory of objects
with factors in J and T_J=T∩C_J. Condition 2 is inherited by C_J;
all subobjects and all Hom sets in question are unchanged. The
finite-support argument applies to T_J. Relative simplicity in T_J
and T agrees for its objects, since every subobject of such an object
also has support in J. Therefore two relative composition series of
X in T agree. As X was arbitrary, T has JHP.

## Why the scalar-simple hypothesis gives actual uniseriality

Assume C is k-linear and End(S)=k for every simple. Under condition 2,
fix a brick B with socle S occurring once. For every nonzero U⊆B,
restriction to S is an injective k-linear map

```text
Hom(U,B) → End(S)=k.
```

A morphism killing S is zero by the kernel/image argument. The
inclusion U→B restricts to the identity, so Hom(U,B) is precisely
its one-dimensional k-span.

If f:U→V is a nonzero map between subobjects of B, composing with
V→B gives a nonzero scalar multiple of U→B. Thus the image of the
given inclusion U→B lies in V: U⊆V as actual subobjects. Comparability
up to monomorphism therefore becomes comparability by inclusion,
and B is uniserial.

Conversely, uniseriality directly supplies the required monomorphisms.
The equivalence with the socle-once formulation follows from the lemma.

## The qualification is genuine

The previously recorded example

```text
A = [[R,C],[0,C]]
```

has global torsion JHP, but the brick I=(C_R→C_C,id) is not uniserial.
Its endomorphism ring is C. Distinct real lines L⊂C give incomparable
submodules (L→C), although all these submodules are isomorphic and
hence are comparable up to monomorphism. The exact six torsion classes
and their JHP verification are in
[the Artin-scope note, Section 7](2026-09-08-081541-gorsky-williams-jhp-conjecture-over-artin-algebras.md#7-why-uniseriality-cannot-be-claimed-in-full-artin-scope).
That example is inherited at its recorded evidence level, not independently
re-audited here.

Thus the unqualified equivalence with uniserial bricks is false for
arbitrary abelian length categories. The general embeddability formulation
and the scalar-simple corollary distinguish the exact hypotheses.

The module-specific finite brick list in Claim 46 is a further consequence
of finite injective hulls and finitely many simple types; it is not asserted
for all length categories. For instance a semisimple length category with
infinitely many simple types has global JHP and infinitely many bricks.

## Arbitrary-ring brick-quotient transfer

For any ring R, suppose I annihilates every brick of fl R and set B=R/I.
Inflation identifies bricks, their Hom sets, monomorphisms, epimorphisms,
and ordinary simples. The monobrick/cofinal-closure correspondence and
its categorical dual therefore identify corresponding torsion-free and
torsion classes by their relative-simple sets. The categorical dual is used
for torsion classes, not a nonexistent general duality fl R≃fl R^op.

The ambient Grothendieck groups have the same ordinary simple bases.
By the pushout theorem and its dual, corresponding classes have JHP
simultaneously. No Artinian hypothesis on R or any annihilator quotient
is needed. This strengthens Claim 44 in both the classwise and global
forms. The correspondence input retains its source provenance from Enomoto's monobrick theorem; the removal of the
support hypothesis is proved here.

## Canonical implications

- Strengthen Claim 44 to the categorical ambient-K0 theorem and
  arbitrary-ring brick-quotient JHP transfer. Preserve the provenance
  of the earlier Artinian-support argument separately.
- Add the general abelian-length characterization and its scalar-simple
  uniserial corollary. The proof is independent of quiver methods and
  does not assume enough injectives or finite support.
- Retain Claim 46 for its explicit finite brick list and annihilator
  formula, and Claim 47 for the finite-dimensional two-sided algebra
  characterization. Their scopes are not enlarged implicitly.
- The owner's proposed categorical formulation is valid with the
  qualification above. No left Schur investigation or paper editing
  was undertaken. No computation or `data/` output was produced.
