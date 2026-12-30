# Serre subcategories at a tilt and wide intervals through a torsion class

Date: 2026-12-22T01:31:33+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let 𝒜 be an essentially small abelian length category. A torsion
class is closed under quotients and extensions. For a torsion pair
(t,f) write h=f[1]∗t for its HRS heart in degrees −1,0. The
star denotes extensions in the indicated order, first term
the subobject. Write tX and fX for the terms of the torsion
decomposition of X∈𝒜. An interval I=[u,v] in the torsion
lattice is wide when W=v∩u^⊥ is wide, i.e. closed under
kernels, cokernels and extensions in 𝒜.

[Asai–Pfeifer](https://arxiv.org/abs/1905.01148v2) study wide
intervals, including the description for one endpoint fixed,
and [Angeleri Hügel–Laking–Sentieri, Theorem A](https://arxiv.org/abs/2602.15798v1)
identify them for Artinian rings with closed rigid subsets of
the derived Ziegler spectrum. Here we keep a point t of the
interval fixed, allowing it to be an interior element. The
proof at the level of the two small hearts is elementary.

## The correspondence

Serre subcategories S of h correspond in inclusion order to
wide intervals I containing t, ordered by containment. The
formulas are

    S_I = {Z∈h : H⁻¹Z,H⁰Z∈W},
    v_S = {X∈𝒜 : (fX)[1]∈S},     u_S^⊥ = {X∈𝒜 : tX∈S}.       (1)

The torsion pair restricts to W. Moreover there is a canonical
isomorphism

    K₀(S_I) ≅ K₀(W),     [Z] ↦ [H⁰Z] − [H⁻¹Z].                (2)

These isomorphisms commute with inclusions. We do not assume
that the derived category of W embeds fully into that of 𝒜.

### From a Serre subcategory

On a short exact sequence L→M→N of 𝒜 take the long exact
sequence in h, omitting the shifts on the torsion terms:

    0 → tL → tM → tN → (fL)[1] → (fM)[1] → (fN)[1] → 0.

Thus v_S is closed under quotients and extensions, the second
class u_S^⊥ under subobjects and extensions. These do give
torsion pairs by the length assumption. Clearly u_S⊆t⊆v_S.
Their interval category W is the class with both cohomologies
in S. It is extension closed. The image of a map between two
members belongs to W by quotient closure of v_S and subobject
closure of u_S^⊥. The long exact sequences for the two short
exact sequences of that map now put its kernel and cokernel
in W as well.

### From an interval

Fix I=[u,v] as above with W wide. For X∈W both tX and fX
belong to W by the inclusions u⊆t⊆v and the two closure
properties just used. We need two further consequences of
wideness.

* If L⊆M∈u^⊥ with L∈W, then M/L∈u^⊥. Lift the u-radical
  of M/L to M. Its preimage is in v by extensions and in
  u^⊥ by subobjects. Hence this radical is a cokernel in W
  and belongs to u∩W=0.
* Dually the kernel of an epimorphism M→N with M∈v and N∈W
  lies in v. One may divide M by the v-radical of the kernel.
  The resulting quotient lies in v and is an extension of N
  by an object of v^⊥⊆u^⊥, hence belongs to W. The remaining
  kernel is in W∩v^⊥=0.

For a short exact sequence X→Y→Z of h write F=H⁻¹ and T=H⁰.
Its sequence in 𝒜 is

    0 → FX → FY → FZ → TX → TY → TZ → 0.

When X,Z∈S_I the middle cohomologies belong to W by wideness.
Suppose Y∈S_I. The images of FY→FZ and TX→TY belong to W by
the inclusions and quotient and subobject closure. Thus FX,TZ
belong to W as well. The intermediate image of FZ→TX lies
in u^⊥ by the first bullet and in v by the second. This gives
FZ,TX∈W by extensions. Hence S_I is Serre.

For inverse formulas note that a Serre subcategory of h contains
Z precisely when it contains both (FZ)[1] and TZ. Likewise
X∈v iff fX∈W and X∈u^⊥ iff tX∈W. This proves (1), including
the order statement. Formula (2) and its inverse

    [X] ↦ [tX] − [(fX)[1]]

are well-defined by the two long exact sequences. The ordinary
and tilted torsion decompositions give the two identities.

## Consequences for E-finite A

Take 𝒜=mod A over any field. The following are equivalent.

* A is E-finite.
* For every t the lattice of wide intervals through t is finite.
* For every t the lattice of Serre subcategories of h is finite.

In fact under E-finiteness these distributive lattices have
height at most n, the number of ordinary simples, and at most
2^n elements. The map I↦W is strictly increasing on such
intervals by (1). Every W has a finite E-finite algebra model
by [Claim 9](../CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction)
and the [wide restriction argument](2026-12-22-003426-branching-of-relative-simples-at-every-infinite-torsion-cut.md).
Under a proper inclusion of two such wide categories the
number of simple types increases strictly. Apply uniqueness of
the full-size semibrick inside the larger category to the
simples of the smaller one. This proves the height bound.
The Serre lattice is distributive by intersection and filtration
(join is filtration by the union). A bounded distributive
lattice of height at most n has at most 2^n elements. Indeed
a finitely generated sublattice is finite by distributivity.
In a finite distributive lattice the number of join-irreducibles
is the height, by the representation as downsets, so the bound
holds on every such sublattice.

Conversely, given an infinite semibrick of finite modules take
t to be the torsion class it generates. Every member B is simple
in h. Indeed any nonzero map T→B with T∈t is epic with kernel
in t. Filter T by quotients of finite sums of members and use
the first step mapping nontrivially. The map from that factor
splits onto B by orthogonality and the division ring condition.
Its kernel belongs to t as a quotient of that factor. The
previous and subsequent steps preserve the assertion by
extensions. A heart subobject of B is a module T∈t by the
canonical sequence. Its ordinary kernel is in f by the long
exact sequence, hence is zero for a nonzero inclusion, proving
simplicity. Arbitrary subsets of this semibrick generate distinct
Serre subcategories, proving the converse by Claim 9.

### Which intervals give length categories?

Assume A E-finite and set t′=t∩W. Then S_I is a length
category iff t′ is functorially finite in W. In that case
the number of simple types of S_I is the rank of W, by (2).

For one direction take the ordinary length function on the
finite-module tilted heart of W at t′, which is a length
category for a functorially finite pair by two-term silting.
It gives an additive function on K₀(W) by the analogue of
(2) for the entire tilted heart of W. Pulled back to S_I,
this takes a strictly positive integer value on every nonzero
object, since its two cohomology terms are in the restricted
pair. Thus S_I is length.

Here are details for the other direction, which will also
locate its large simple types. Identify Ind W with the full
subcategory

    (Gen v) ∩ u^⊥   in Mod A.

Indeed extension by filtered colimits from W is fully faithful
and exact by finite presentation and the union description of
short exact sequences in the algebra model. Any object in the
intersection is a union of finite v-submodules lying in u^⊥.
The reverse inclusion follows by the two tests. Inside Ind W,
the restrictions of 𝒯=Gen t and ℱ=t^⊥ are the large classes
of the restricted pair. For 𝒯 use the same finite-submodule
argument. For ℱ take the t-decomposition inside finite W-objects.

An almost torsion G in Ind W for this restricted pair is also
almost torsion for the ambient pair. For the proper quotient
condition, a nonzero map from G into ℱ has image in Gen v
and in u^⊥. Its image is therefore in Ind W, making the map
monic onto its image by the restricted condition. For the
second condition suppose G⊆Y∈ℱ and there is a nonzero finite
t-submodule Q of Y/G. Its preimage belongs to Gen v by
extensions and to u^⊥ by subobjects. It thus lies in Ind W,
and so does Q by cokernel closure. This contradicts almost
torsion there. The reverse assertion for G already in Ind W
follows by restriction.

If t′ is not functorially finite, the
[simple object theorem](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md)
in W now gives κ=|k|^{ℵ₀} distinct infinite G with G[1]
simple in the ambient large heart. Each is a quotient of an
object of S_I. Take any nonzero finite W-submodule B⊆G.
Then B[1]↠G[1] in the heart by simplicity. If S_I were
length this would be impossible. Indeed in a locally coherent
heart a simple of the small heart remains simple in the large
one. Any nonzero subobject receives a nonzero map from a
finitely presented object, with finitely presented image
in the small simple. Thus every simple quotient of a finite
length object of S_I would be finitely presented. This proves
the equivalence and the asserted supply of quotient types.
