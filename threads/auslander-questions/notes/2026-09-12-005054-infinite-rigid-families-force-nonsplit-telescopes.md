# Infinite rigid families force nonsplit countable telescopes

Date: 2026-09-12T00:50:54+09:00
Agent: /root
Status: proved/agent; AUS-036 remains unresolved

Let A be a finite-dimensional algebra over any field k, and use right
modules. Let R⊆mod A be full, additive, summand-closed and functorially
finite. Write lim R for its filtered-colimit closure and Add R for
summands of arbitrary direct sums of its objects. The categorical
radical and its powers are internal to R.

**Theorem.** If R has infinitely many indecomposable isomorphism
classes, there is a sequence of finite modules and radical maps

```
X₀ ─f₀→ X₁ ─f₁→ X₂ ─f₂→ ⋯,             X_i∈R,
```

whose colimit B is nonzero and has a nonzero map to a finite object
Q∈R. The module B is countably generated, has no nonzero
finite-dimensional direct summand, and is not pure-projective.
For S=⊕_(i≥0) X_i, its pure exact telescope

```
0 → S ─(1−shift)→ S → B → 0                              (1)
```

does not split. If R is rigid, then additionally

```
Ext¹_A(S,S)=0,   Ext¹_A(B,R)=0,   Ext¹_A(B,S)≠0.           (2)
```

In particular, for a functorially finite rigid R, the following
conditions are equivalent:

1. R has finite type.
2. Ext¹_A(lim R,Add R)=0.
3. Ext¹_A(lim R,lim R)=0.
4. Every telescope (1) of a sequence in R splits.

The construction uses both approximation properties to produce an
actual compatible sequence. It does not assume that membership in
every radical power already supplies such a sequence.

## Producing a compatible sequence

Choose a left R-approximation A→G and a right R-approximation Q→DA.
Every object of R is an ordinary quotient of G^a for some finite a,
since a surjection A^a→X factors through G^a. Every object of R is
an ordinary submodule of Q^b for some finite b, since an embedding
X→(DA)^b factors through Q^b. These are module maps, not conflations
in a prescribed exact structure.

The [fixed-Hom-space criterion](2026-09-11-215620-relative-projectives-and-a-fixed-infinite-radical.md)
therefore gives a nonzero map

```
h ∈ rad_R^∞(G,Q).
```

Contravariant finiteness is the approximation hypothesis used by
that criterion. We now use covariant finiteness.

For an indecomposable X∈R, take an ambient left almost split map
X→E and follow it by a left R-approximation of E. The composite
ℓ_X:X→E_X is left almost split in R: if it had a left inverse,
the original map would have one; and every nonsection X→Y with
Y∈R factors through it. All of its components are radical maps.
For decomposable X, take the direct sum of these maps for its
indecomposable summands. The resulting map ℓ_X is radical and
generates the covariant radical functor rad_R(X,−).

For every n≥1 this yields

```
rad_R^(n+1)(X,Q) = rad_R^n(E_X,Q) ℓ_X.                    (3)
```

Indeed, factor the first radical map in each length-(n+1)
composite through ℓ_X. The remaining n radical factors remain
radical after precomposition. The reverse inclusion follows because
ℓ_X is itself radical. This proves equality for finite sums too.

The descending subspaces rad_R^n(E_X,Q) lie in a finite-dimensional
Hom space, so stabilize. Taking their images under composition
with ℓ_X and intersecting (3) therefore gives

```
rad_R^∞(X,Q) = rad_R^∞(E_X,Q) ℓ_X.                       (4)
```

Start with X₀=G and q₀=h. Inductively set X_(i+1)=E_(X_i),
f_i=ℓ_(X_i), and choose q_(i+1)∈rad_R^∞(X_(i+1),Q) with
q_(i+1) f_i=q_i, using (4). The maps q_i induce q:B→Q.
Writing η_i:X_i→B for the colimit maps, qη₀=h≠0. Thus B≠0
and η₀≠0. Each X_i is finite, so B is countably generated.

No assertion is made that the X_i are indecomposable or the f_i
are monomorphisms. Neither property is needed for this construction.

## A nonzero radical telescope cannot be pure-projective

Here only finite presentation of the X_i and radicality of the
f_i are needed. For i≤j write f_ij for the composite X_i→X_j.

Suppose B were pure-projective, that is, a direct summand of a
direct sum P of finitely presented A-modules. Let ι:B→P and
ρ:P→B satisfy ρι=1. Since X₀ is finite, ιη₀ factors through
a finite subsum V⊆P. Let a:B→V be the corresponding projection
of ι and b:V→B the restriction of ρ. Then baη₀=η₀.

As V is finitely presented, b factors as η_j c for some c:V→X_j.
Consequently η_j(caη₀−f_0j)=0. Finite presentation of X₀ gives
an ℓ≥j for which

```
f_jℓ caη₀ = f_0ℓ.
```

Put v=f_jℓ ca:B→X_ℓ and g=f_0ℓ. Then vη₀=g, whereas
η₀=η_(ℓ+1) f_ℓ g. Therefore

```
g = (vη_(ℓ+1) f_ℓ)g.
```

The endomorphism vη_(ℓ+1) f_ℓ of X_ℓ belongs to
rad_R(X_ℓ,X_ℓ)=rad End_A(X_ℓ). Subtracting it from the identity
gives an invertible endomorphism. Hence g=0, and η₀=η_ℓ g=0,
a contradiction. This proves that B is not pure-projective.

There is also a direct proof of the asserted absence of finite
summands. If a nonzero finite V were a summand of B, its inclusion
would factor through some η_i. Its retraction would then make V
a summand of X_i, so V∈R. Using η_i=η_(i+1)f_i makes 1_V
factor through a radical map in R, which is impossible.

## The extension detected by the telescope

For any sequence of modules, 1−shift is injective on its direct
sum: inspect coordinates successively starting at index zero.
Its cokernel is the colimit, giving (1). A map from a finitely
presented module to B factors through some X_i and lifts to S,
so (1) is pure exact. Splitting it would make B a summand of S,
hence pure-projective, contradicting the preceding argument.
Thus its class in Ext¹_A(B,S) is nonzero.

Now assume Ext¹_A(R,R)=0. Since A is finite-dimensional, Ext¹
from a finite module commutes with arbitrary direct sums. Ext¹
from a direct sum is the product of the individual Ext groups.
Therefore Ext¹_A(S,S)=0, and in fact

```
Ext¹_A(Add R,lim R)=0.                                   (5)
```

For (5), first use commutation of Ext¹_A(X,−) with filtered
colimits for finite X, and then take sums and summands in the
first variable.

To prove Ext¹_A(B,R)=0, consider any extension of B by a finite
Y∈R. Its pullback to each X_i splits by rigidity. Every map
from a finite module to B factors through some X_i, so the
extension is pure. A finite-dimensional A-module is pure-injective:
Y≅D(DY), and Hom_A(−,D N)≅D(N⊗_A−) is exact on pure
sequences for any left module N. The extension therefore splits.
This proves (2). In particular S is not pure-injective, despite
being rigid and a direct sum of finite pure-injective modules.

For the four equivalent conditions, finite type means R=add T
for a finite rigid T. Then lim R=Add T: restriction of Hom_A(T,−)
identifies the former with flat End_A(T)-modules, which are
projective because End_A(T) is Artinian; evaluation gives the
identification inside Mod A. Formula (5) now proves (2) and (3),
and also splits every telescope. Conversely, an infinite R has
the nonsplit telescope just constructed, contradicting each of
(2), (3), and (4). ∎

For completeness, the last finite-type identification can also
be seen without flat-module terminology. If M∈lim add T, then
the evaluation map Hom_A(T,M)⊗_End(T) T→M is an isomorphism,
since it is so on add T and both sides commute with filtered
colimits. Hom_A(T,M) is a filtered colimit of finite projectives
over the Artinian ring End(T), hence is projective. Thus M∈Add T.

## Consequences for the active question

[Claim 37](2026-09-12-002624-relative-families-are-functorially-finite.md)
makes the theorem applicable to both P(C) and I(C) under the full
AUS-036 hypotheses. Thus if either relative family is infinite,
a nonsplit countable telescope of objects from that same family
necessarily exists. It is no longer necessary to model this
possibility solely on the excluded Beilinson family.

This does not refute AUS-036: the construction is conditional
on the existence of the infinite relative family. It also does
not prove the desired splitting. A positive proof through
colimits must use the approximation hypotheses to rule out the
specific extension in (1); pairwise rigidity already supplies
the opposite Ext vanishing in (5), which does not do that.

The constructed B is not asserted to be indecomposable,
endofinite, or finite-dimensional over a commutative extension
field. Accordingly it does not contradict the geometric-limit
obstruction in Claim 36. The unresolved step in that route
remains stronger than constructing a nonzero infinite limit.

Finite approximation targets do not themselves obstruct this B.
More generally, a right R-approximation p:R_M→M of a finite module
already factors every map from lim R to M. To see this, let f:L→M
with L∈lim R. Its image lies in im p, since its restriction to
every finite stage lifts through p. Pull back the epimorphism
R_M→im p along f. Every map from a finite module into L factors
through a stage and lifts, so the pullback extension is pure.
Its kernel is the finite module ker p and hence pure-injective;
therefore it splits, giving a lift L→R_M. This uses no rigidity.
Thus applying approximations to finite targets supplies lifts even
for the B above. It does not give a lift to the infinite S needed
to split (1).

The general finite-type/pure-semisimplicity comparison was already
checked in Fazelpour–Nasr-Isfahani, *Finiteness and purity of
subcategories of the module categories*, arXiv:2203.03294v1,
`arxiv-source.tex` lines 609–625. The argument here is a direct
radical and telescope construction, with the additional explicit
Ext¹ statements, and does not invoke that comparison as a proof
of finiteness. No novelty or independent review is claimed.

## Canonical implications

Claim 38 records the construction and the countable-telescope
criterion. It strengthens the earlier filtered-colimit route
record by producing the relevant nonsplit telescope under a
hypothetical failure of the full hypotheses. The general target
remains unresolved and the goal active. No computation, source
download, or new `data/` output supports this checkpoint.
