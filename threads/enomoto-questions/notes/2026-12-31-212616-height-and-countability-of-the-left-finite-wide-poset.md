# Height and countability of the left finite wide poset

Date: 2026-12-31T21:26:16+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

For [ENO-036](../QUESTIONS.md#eno-036), let A be any Artin algebra
with n simple modules up to isomorphism. Work with finite left modules
over A. A wide subcategory W is full, replete, additive and closed
under kernels, cokernels and extensions. Write L(A) for the poset
under inclusion of those W for which T = tors W, the least torsion
class containing W, is functorially finite. The following assertions
hold without a splitting or field hypothesis.

* L(A) is countable, bounded and of height n, counting strict steps.
  Every directed subset has a greatest element and every filtered
  subset a least element. Here both kinds of subset are nonempty.
* The number r(W) of internal simples is finite and strictly
  increases along every proper inclusion in L(A).
* W is equivalent to a finite module category over an Artin algebra.
  Whenever V ≤ W in L(A), V is left finite inside W. Thus the
  principal interval embeds by inclusion into the corresponding
  internal poset.

Strict increase permits jumps. The companion construction
[realizes arbitrary families below semisimple W](2026-12-31-212616-every-finite-bounded-poset-below-a-left-finite-wide-subcategory.md).

The argument uses the ideas of recovering wide subcategories from
torsion classes and testing a torsion class by a projective
presentation. For the field case compare Asai, *Semibricks*
([arXiv:1610.05860v5](https://arxiv.org/abs/1610.05860v5)),
especially the correspondence for left finite wide subcategories.
Here are direct proofs for the stated scope.

## Elementary facts about generation

Write Fac G for quotients of finite sums of G, and extend this
notation to collections of objects. A torsion class is closed under
quotients, extensions and finite sums. In a length category the sum
of its subobjects of any M gives the largest such subobject tM, and
M/tM receives no nonzero maps from the class. Indeed a nonzero
image would lift to a larger such subobject by extensions. The
inclusion tM → M is a right approximation.

In a finite module category a torsion class T is functorially finite
exactly when T = Fac G for some G. A left T-approximation of the
regular module yields such a generator as its target, by factoring
all maps to members of T. Conversely choose an epimorphism P → M
from a finite projective with kernel K. Take a left add G-approximation
u from P to G' using generators of Hom(P,G) over the commutative
Artin base. The induced map M → G'/u(K) is a left T-approximation.
A map from M to a quotient of a sum of copies of G lifts on P,
where it factors through u, and the induced composite from G'
to the quotient vanishes on u(K).

For any wide W, T = tors W consists of objects filtered by Fac W.
These filtrations are preserved by quotients and splice across
extensions. Every map from X in T to Y in W has image in W and
kernel in T. For X a quotient of U in W this follows by composing
with U → X. In the induction step along an exact sequence
X' → X → X'' with X' the subobject and X'' the quotient, first
take the image Y' of X', then apply the claim to X'' → Y/Y'.
Both images and both kernels combine by extensions.

This also recovers W uniquely from T. Indeed take Y in T such
that every map from a member of T to Y has kernel in T. For
nonzero Y choose a nonzero map from U in W using a first
filtration factor. Its kernel lies in T, hence in W by the
image property applied to the inclusion into U. Its image Z
belongs to W. The condition passes to Y/Z, since a map X → Y/Z
from T pulls back to a map to Y with the same kernel and with
domain an extension of X by Z. Induction on length gives Y in W.

## Passage to an upper element

Suppose W lies in L(A). A left T-approximation M → X followed by
the quotient of X by the intersection of kernels of all maps from
X into W gives a left W-approximation. The intersection is attained
by finitely many kernels by finite length, so this quotient lies in
W by the image property. A left W-approximation f of smallest target
length has the stronger property that every factorization through f
to a given target in W is unique whenever the map from M is fixed.
For two different factorizations, their equalizer would be a proper
subobject in W through which f factors. The resulting map to that
equalizer would still be an approximation.

In particular the approximation A → P represents Hom(A,–) on W.
Thus P is projective there and generates W by finite sums, since
maps out of A generate every module. The functor Hom(P,–) gives an
equivalence to finite modules over the Artin algebra End(P) opposite.
Indeed each member of W has a finite presentation by sums of P,
and both the lifting of morphisms and the realization of every
finite presentation follow by projectivity and cokernels in W.
This proves finiteness of r(W).

For V ≤ W in L(A), put U = tors_A V. Then tors_W V equals W ∩ U.
One inclusion follows from closure, and for the other take the
torsion radical inside W. Its quotient receives no nonzero map
from V, hence none from U by filtrations. For an object in W ∩ U
this quotient must vanish. Choose U = Fac G, and a left
W-approximation G → H of smallest target length. The quotient of
H by its internal torsion radical receives no nonzero map from G.
Thus the approximation factors through that radical, forcing H to
belong to tors_W V by minimality. Epimorphisms from sums of G to
members of W ∩ U factor through sums of H. This proves left
finiteness inside W.

## Positive functionals

Choose a basic G generating T by quotients of sums, with as few
indecomposable summands G_i as possible. Every epimorphism from
T onto G_i splits. Otherwise compose with an epimorphism from
a sum of G. The components from copies of G_i lie in the radical
J of End(G_i), so

    G_i = J G_i + H,

where H is the sum of the images of all maps from the other
summands. H is End(G_i)-stable. Nilpotence of J forces H = G_i,
contrary to minimality. In particular Ext¹(G_i,T) vanishes, since
the middle terms of extensions are in T.

Take a minimal projective presentation

    P₁ → P₀ → G_i → 0

with first map d and K = ker d contained in rad P₁. On the
Grothendieck group define the integer functional

    g_i(Y) = length Hom(P₀,Y) − length Hom(P₁,Y)

using length over the commutative Artin base. It is additive on
exact sequences. For any Y this is at most length Hom(G_i,Y),
with equality on T. To see equality, take b from P₁ to Y in T.
Modulo b(K) the map descends to im d and extends to P₀ by the
Ext vanishing for Y/b(K). Lift the extension back to Y using
projectivity. Subtract its composite with d from b. The remainder
has image contained in b(K), which is contained in rad(im b) since
K lies in rad P₁. Iteration strictly decreases the length of every
nonzero image until it reaches zero, proving the required
surjectivity of Hom(d,Y).

The sum g of the g_i is positive on every nonzero object of T and
nonpositive on its right Hom perpendicular. Therefore Y belongs
to T exactly when every nonzero quotient Q of Y has g(Q) > 0,
using the torsion radical quotient to detect nonmembership.
The Grothendieck group has finite rank n. There are only countably
many integer functionals on it, and W is recovered uniquely from
T. This proves countability.

## The sharp bound

For each simple S of W some G_i maps nontrivially to S. Each such
map is epic with kernel in T by the image property. No G_i maps
nontrivially to two nonisomorphic simples of W. Indeed the pair
would map onto their direct sum, since its image in W surjects
onto both. The two proper kernels would then sum to G_i. The
epimorphism from their direct sum splits by the preceding argument,
which is impossible for an indecomposable G_i. Equivalently, the
two contributions to the identity would both be nonunits in
its local endomorphism ring.

Selecting one such g_i for each S gives a positive diagonal matrix
on the simple classes of W. In particular r(W) ≤ n. In the equality
case these classes form a real basis. Every object in the right Hom
perpendicular of T then has nonpositive coordinates in this basis.
Since all simple classes of W have positive ambient length, this
forces that perpendicular to vanish. Thus T is the entire module
category. The recovery of W from T gives W = mod A.

Apply this bound inside W to V ≤ W by the passage above. Equality
of simple counts forces equality of categories. Finally the Serre
classes obtained by adjoining ambient simple types one at a time
realize n strict steps. They are left finite because each is the
module category of the quotient by the ideal generated by the
omitted primitive idempotents, hence a torsion class generated by
one module. The extremum assertions follow immediately by maximizing
or minimizing r on the given subset.

## Canonical implications

Together with the companion construction this answers the order
question ENO-036 for Artin algebras. The number of internal simples
controls chain length, but the internal order inside an element can
have many more members than the ambient principal interval.
