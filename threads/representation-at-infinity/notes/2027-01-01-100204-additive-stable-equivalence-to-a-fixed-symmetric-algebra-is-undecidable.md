# Stable equivalence to a fixed symmetric algebra is undecidable even as an additive question

Date: 2027-01-01T10:02:04+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Statement

For every field k there are one fixed symmetric algebra
Σ and a computable sequence Σ_n of symmetric algebras
such that each of the following conditions is equivalent
to membership of n in a fixed computably enumerable
complete set.

* Their stable categories of finite modules are equivalent
  as k-linear **additive** categories.
* Those categories are k-linearly triangle equivalent.
* There is a stable equivalence of Morita type.
* The algebras are k-linearly derived equivalent.

The algebras are connected split basic trivial extensions
of fixed simple count and bounded Loewy length. The tables
over each prime field work over all extensions with the
same convention about the fixed existential input as in
[the symmetric derived-equivalence theorem](2027-01-01-095327-derived-equivalence-to-a-fixed-symmetric-algebra-is-undecidable.md).
In particular this proves undecidability for triangle
equivalence of the singularity categories **of symmetric
algebras**.

We need no lift of an additive equivalence to a derived
or exact functor. The essential step is recognition
of a particular simple up to syzygy by its almost
split sequence. We then recover the original module
in the stable category of a corner.

## 2. The almost split sequence at the extra vertex

Use the notation of §2 of the symmetric derived-equivalence
theorem, with Σ_N the fixed target, and work with
right modules. Write S_t for the simple at the last
vertex, S_f for the one at the old extra module N.
For an indecomposable projective P with simple top S
write H_S=rad P/soc P. All our ambient algebras are
symmetric without semisimple summands.

Recall the following facts in this situation.
Syzygy Ω is a Serre functor on the stable category.
Indeed in a complete resolution P of X, stable maps
from X to Y are computed in degree zero of Hom(P,Y).
By symmetry its dual complex is Hom(Y,P), with
degree-zero homology the stable maps from Y to ΩX.
Thus any k-linear additive equivalence commutes with Ω.
It preserves irreducible maps, and preserves the
domain of a minimal right almost split map to a
specified indecomposable. We use the usual almost
split sequences and their stable triangles, with
τ=Ω². Passing to the stable category removes the
projective summands of the middle term. Equivalently,
the arrows between nonprojectives are unchanged since
maps through projectives already lie in the radical
squared there.

Here all simples have scalar endomorphisms. For S
as above the almost split sequence is

    0 → rad P → P ⊕ H_S → P/soc P → 0,

with the canonical maps and opposite signs on one
component. Indeed this is nonsplit by the projective
summand, and Ext¹(P/soc P,rad P) is one-dimensional
by stable duality since P/soc P≅Ω⁻¹S, rad P=ΩS.
So it is the almost split extension. In particular
H_S is recovered as the stable middle term for
Ω⁻¹S. The heart H_S has no projective summands, as
a quotient of the projective-free rad P.

At the extra vertex in our construction this gives

    H_{S_t}= S_t^r ⊕ S_f,       dim Ext¹(S_t,S_t)=r.                  (1)

The first assertion follows from the two crossing
lines and the r loop directions, with all products
into the socle or zero. The second follows by reading
the top of rad P_t. All nonzero stable maps
ΩS_t→S_t are irreducible. More precisely,

    rad²(ΩS_t,S_t)=0                       in the stable category.    (2)

Indeed the middle term yields r irreducible directions
from S_t to Ω⁻¹S_t, hence r from ΩS_t to S_t.
These exhaust the stable Hom by the dimension in (1).
The endomorphism division rings here are k.

## 3. Recognition up to syzygy

Choose r even and at least d+8 where d is the maximum
dimension of the old indecomposable projectives in
Σ_N, including P_f. Those dimensions are independent
of r. Suppose a k-linear additive stable equivalence
from Σ_M to Σ_N is given. Let X denote the projective-
free representative of the image of the source S_t.
We claim X is a syzygy of the target S_t.

It suffices to show some integer syzygy of X is
simple. By (1) any such simple has first self-Ext
of dimension r, impossible for any other vertex
by the bound d. Suppose then **none** of these
syzygies is simple. Use Z for any one of them.
It is indecomposable, and by (1) the almost split
sequence from ΩZ to Ω⁻¹Z has at least r copies of Z
in its middle term. Also (2) holds with Z in place
of S_t.

Write a,b for the multiplicities of S_t in top Z
and soc Z, and o for the total dimension at the
other vertices. The dimension at t is exactly a+b.
Indeed the socle of an indecomposable nonsimple
lies in its radical. At t the radical is already
socle. Every product of radical entries passing
through t is either zero or in the algebra socle
by the construction. The latter kills every
projective-free module, since a map from an
indecomposable projective nonzero on its socle
would be a split inclusion.

The sum of the dimensions of a projective cover
and an injective envelope of Z is at most
(r+3)(a+b)+d o, since P_t has dimension r+3
and the other top and socle multiplicities sum
to at most o. The same sum is at least
(r+2) dim Z, by adding dim ΩZ and dim Ω⁻¹Z
using the almost split sequence. Thus

    (r+2−d) o ≤ a+b.                                                    (3)

Write v for the multiplicity at f in top Z, and
c for the multiplicity at t in top ΩZ. Then

    b+c = r a + v.                                                      (4)

In fact the cover has dimension (r+2)a+v at t,
by the single crossing and the endomorphism ring
at t. At t its kernel has dimension c+a since
the socle of the cover lies in the kernel and
ΩZ is again nonsimple. Subtraction gives (4).

We need one more inequality, when a,b>0,

    r a b ≤ a²+b²−1.                                                   (5)

Regard the r loops on Z as r linear maps from its
t-top to its t-socle. Allow arbitrary changes of
these r matrices as upper-right blocks of a self-
extension of Z. Keep all other action matrices
diagonal, including the socle actions. This gives
a module for every choice. Each new block vanishes
on the radical, takes values in the socle and
respects the idempotents, so every radical product
has zero added block, as required by the defining
multiplication.

All these extensions split. Indeed lift a projective
cover of the quotient Z into the extension by using
the original top lifts with zero extra coordinates.
On ΩZ the resulting map to the submodule Z takes
values in its t-socle. This is immediate by applying
each algebra element to the lifts, since only the
loop coordinates change. The map therefore factors
through copies of S_t. Both ΩZ and Z are nonsimple
indecomposables, so this composite vanishes stably
by (2) transported to Z. This says exactly that
the class in Ext¹(Z,Z) is zero.

Splitting says the added matrices are simultaneous
commutators with a change of splitting h, linear on
the underlying spaces. This h respects the vertices
since the idempotents are unchanged. It preserves
the radical and socle since all added blocks have
image in the radical and kill the socle. Therefore
the list of added matrices is in the image of the
linear map

    (A,B) ↦ (B L_i − L_i A)_{1≤i≤r}

for the original loop matrices L_i, with A and B
endomorphisms of the top and socle at t. Scalar
pairs belong to the kernel. Surjectivity gives (5).

Now no such Z can have a=0. Otherwise (4) gives
b≤v≤o, contradicting (3) unless Z=0. Minimize a
on the two-sided syzygy orbit. Then b≥a and c≥a,
since b is the corresponding top count of Ω⁻¹Z.
Apply (5) to Z and ΩZ. It follows that

    b≥(r−1)a,                 c≥(r−1)a.

For instance if a≤b≤(r−1)a then b(r a−b)≥(r−1)a²,
contrary to (5). But (4) would now imply

    o≥v≥b−a≥((r−2)/r)(a+b),

contrary to (3). This proves recognition.

After composing with a syzygy we can and do match
S_t on both sides. By (1) and cancellation we also
match S_f. The argument used only a bound on the
**fixed** target's old projectives.

## 4. Recovering off-diagonal modules under additive stable equivalence

We give the argument in some generality. Let A be
split basic symmetric with no semisimple summand, let
I be a set of its simples, and let e be the sum of
the primitive idempotents at the remaining vertices.
The stable subcategory with no maps in either direction
to or from I is additively equivalent to the stable
category of eAe. Under an additive stable equivalence
matching the simples of I to a corresponding set,
this corner equivalence also matches the **individual**
off-diagonal right modules

    iAe             (i indexed by I)                                   (6)

up to projectives. We use the idempotent i in (6).

For the corner description compare [Zhang's reduction
theorem](https://arxiv.org/abs/2606.16081v1), source
Reduction_and_gluing_technique_of_simpleminded_systems_revised.tex
lines 146–151 and 458–467, and [stable-simple-rank:
descent by composition factors](../../stable-simple-rank/notes/2026-11-19-092159-descent-by-composition-factors.md).
We include the additive argument over arbitrary fields
and the recovery of (6).

For projective-free representatives, maps from and to
simple modules agree with stable maps. A map into
a projective from such a representative lands in the
radical, and a map out of a projective to one kills
the socle. Thus we need exactly the modules with
top and socle on e. On this ordinary category X↦Xe
is an equivalence onto mod eAe. Its inverse is the
image of the natural map

    L⊗_{eAe} eA → Hom_{eAe}(Ae,L),       l⊗a ↦ (b ↦ l·ab).

It has top on e by generation and socle on e by
cogeneration, and restriction returns L. Conversely
for X with those top and socle conditions the natural
map for L=Xe factors as the multiplication surjecting
onto X and the action embedding X into the target.
These identifications are natural.

Factorizations through projectives in this category
reduce to those through add(eA), since each X embeds
into an object of add(eA) and all projectives are
injective. They correspond exactly to projective
factorizations over eAe. This proves the stable
corner description. The corner is symmetric by
restriction of the symmetrizing trace.

To see which object gives (6), start with the stable
module ΩS_i represented by rad(iA). It restricts to
iAe. Repeatedly remove all simple top quotients and
all simple socle submodules from I, alternating the
following steps until both are empty.

* For top, take the kernel of the map to the sum
  of the specified simples given by bases of maps
  to them.
* For socle, take the cokernel of the analogous
  map from their sum.

These maps are respectively onto and injective.
Each operation leaves the restriction to e unchanged.
The representatives stay projective-free since
projectives are injective and conversely. The process
terminates by finite length.

Both operations are determined up to stable isomorphism
by the additive stable category and the specified
simples. Indeed the first kernel is the desuspension
of the cone of the basis map and the second cokernel
is its cone. An additive equivalence here preserves
the **isomorphism class** of the cone of any map,
using that it preserves Ω. Here are details as in
the descent note cited above. Split off a zero
source summand from the map, leaving a right minimal
one by Fitting's lemma. The removed summand contributes
its suspension. In a triangle on the remaining map
the second arrow is a left minimal weak cokernel.
It is a weak cokernel by exactness. A direct summand
of its target missed by it would have projection
factoring through the connecting arrow. This would
split off a summand of the suspended source killed
by the suspended first map, contrary to right
minimality. Fitting's lemma now gives left minimality.
Such a weak cokernel is unique up to isomorphism
by comparison in both directions. This proves the
assertion on cones and hence (6).

## 5. Finishing the test

Apply §4 with I={S_t,S_f}. The remaining idempotent
e is the regular R vertex sum in the construction.
By §6 of the symmetric derived-equivalence theorem
the corner is T(R)ᵒᵖ, and the module in (6) at f
is precisely the induced module M̂ on one side,
N̂ on the other, viewed as left T(R)-modules.
Thus an additive stable autoequivalence on that
symmetric algebra takes one to the other.

It follows that their Betti numbers are comparable
up to positive multiplicative constants in all
positive degrees. Indeed an additive stable equivalence
commutes with Ω by Serre duality. Test the stable
maps from the nth syzygy into the sum of simples.
Transporting changes the latter to one fixed module,
so this dimension is bounded by a constant times
the dimension of the corresponding nth syzygy on
the other side, hence by a constant times its nth
Betti number. Use also the inverse equivalence.
By [induction of totally acyclic complexes](2027-01-01-095117-undecidable-periodicity-and-auslander-reiten-components-over-a-fixed-symmetric-algebra.md)
the same comparison holds for M and N over R.

Take the fixed orbit N and the varying M of §7 of
the symmetric derived-equivalence theorem. Its
growth obstruction therefore rules out even additive
stable equivalence off the designated computably
enumerable set. On that set we have derived equivalence
by the explicit moves in §2 there. In particular
we have a stable triangle equivalence by passage
to the singularity categories.

For clarity this also gives a stable equivalence
of Morita type. Given a two-sided tilting complex
between the two symmetric algebras, use the projective
truncation and cosyzygy argument of §5 there on
the entire complex to obtain a bimodule X projective
on both sides. Its dual represents the inverse.
Composing the comparisons with tensor products
preserves the perfect bimodule errors. Indeed
tensoring a free bimodule over the middle algebra
with a one-sided perfect complex on the remaining
side gives a perfect bimodule, and this suffices
by closure under summands, shifts and cones. Thus
both bimodule products of X and DX are stably
isomorphic to the respective regular bimodules
over the symmetric enveloping algebras. The regular
bimodules are indecomposable by connectedness and
nonprojective, since a projective regular bimodule
would make all modules projective by tensoring.
The products are therefore the regular bimodules
plus projective summands. This is the required
Morita-type assertion.

One more consequence is useful. For every fixed
finite m there are m of these symmetric algebras
pairwise inequivalent even additively stably,
yet agreeing on all computable invariants of
derived equivalence with decidable equality.
Use the [inseparable classes](2027-01-01-093435-inequivalent-algebras-agreeing-on-every-computable-derived-invariant.md)
and the [growth separation](2027-01-01-095601-the-universal-equivalence-relation-for-symmetric-algebras-and-betti-growth.md),
choosing r once for the first m distinguished
representatives. The construction of tables still
covers the whole ambient list of indices. Within
each class the forward tilting steps work regardless
of r. For two of the m representatives the preceding
obstruction applies by this choice of r. In positive
characteristic they again have isomorphic full
Hochschild rings with graded dual homology modules.
