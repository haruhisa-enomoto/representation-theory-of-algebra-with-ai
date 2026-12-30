# Finite filtrations of a subcategory of shifts and powers of an ideal

Date: 2026-12-22T09:52:51+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional E-finite algebra over any
field k. Write H for the large HRS heart at Gen t where
t∈tors A and ℱ=t^⊥ in Mod A. Use left modules. Suppose
𝒞⊆ℱ is a full replete subcategory such that 𝒞[1] is closed
in H under arbitrary subobjects, quotients, sums and
products. Write 𝒞_m for ordinary modules having a filtration
of at most m terms from 𝒞, and allow zero terms. All our
classes contain zero.

## The rings

For every integer m≥1 there is a ring epimorphism

    A → L_m,                 L_m-Mod = 𝒞_m

by restriction. The L_m are locally finite-dimensional
of at most countable dimension over k. The restriction
followed by shift is exact, preserves products and filtered
colimits and has subquotient-closed image. The epimorphisms
are compatible via unique surjections L_m→L_i for i≤m.
For N_m=ker(L_m→L_1),

    N_m^m = 0,              L_i = L_m / N_m^i.                 (1)

For i,j≥1 and m=i+j we have a natural bimodule identification

    Tor₁ᴬ(L_i,L_j) ≅ N_m^{max(i,j)}.                            (2)

More generally any first extension between an L_i-module
and an L_j-module is computed over L_m, in A-Mod or H
using the shift in H. No hypothesis of extension closure
on the starting category is needed.

The following conditions are equivalent for any d≥1.

* L_{d+1}→L_d is invertible.
* Every finite filtration can be replaced by one of
  length at most d.
* 𝒞_d is closed under extensions.
* Tor₁ᴬ(L_d,L_d)=0.

Closure under arbitrary sums of the category of finite
filtrations is equivalent to existence of some such d.
If the rings do not stabilize, there is a single module
from each stage whose direct sum does not have a finite
filtration.

## Proof

In any abelian category the extension product of two full
subcategories closed under subquotients, sums and products
again has these properties. We write 𝒰∗𝒱 with 𝒰 the
subobject and 𝒱 the quotient. Use intersections and images
for subquotients. On taking products the quotient by
the product of the subobjects embeds in the product of
the quotients by left exactness. On taking sums, the
kernel of the epimorphism onto the sum of the quotients
is an image of the sum of the subobjects, by right
exactness. This does not require exactness of products.

Finite filtrations in H by shifts lift exactly to ordinary
filtrations: use ordinary cohomology and, conversely,
triangles for short exact sequences. Therefore 𝒞_m[1]
has the four closure properties. Apply the
[product criterion](2026-12-22-084755-countable-generators-and-products-in-the-wide-category-of-a-torsion-pair.md) to obtain L_m.
Recall that L_m[1] represents the underlying space on
this category and that the element 1 is given by a
quotient map

    (A/τ_t A)[1] → L_m[1],

where τ_t is the Gen t radical. Inclusion of one category
in another gives the compatible comparison of the two
representing modules, carrying 1 to 1. It is a ring map,
by naturality on right multiplications, and a surjection.
Indeed it is epic in H by the displayed quotient property,
and the map between shifted L_m-modules is then an ordinary
epimorphism by exactness and full faithfulness. Uniqueness
uses ring epimorphy.

For i≤m the L_i-modules are exactly the L_m-modules with
an i-step filtration by L_1-modules. Indeed the ordinary
filtration gives a filtration of shifts, hence lifts to
L_m-modules by subquotient closure. This condition says
precisely that N_m^i kills the module, by taking its
filtration by powers of N_m for the converse. Applying
this to the regular modules of L_m/N_m^i and L_i gives
(1), also for i=m.

Any extension in the assertion belongs to 𝒞_m by splicing,
and restriction is full. To see (2), dualize the natural
comparison to Tor over L_m. It becomes the restriction
on first extensions from L_j to D(L_i), with D the k-dual
and L_i now the right regular module. The usual tensor-Hom
identification holds for arbitrary modules since D is
exact, by taking free resolutions. The comparison is
therefore invertible. Over L_m, for ideals U,V, the first
Tor of the quotients by U on the right and V on the left
is (U∩V)/(UV), by tensoring the defining sequence of the
first quotient. Take U=N_m^i and V=N_m^j to get (2).

If a stage coincides with the next, splicing gives equality
at all later stages. The Tor test follows by using (2)
with both indices d and (1) at 2d. If no stage coincides
with the next, use the regular modules L_m. Each has
minimum filtration length m by (1). Their direct sum
cannot have bounded filtration length since the summands
would have that bound too.

## The first extension layer

In particular there is a canonical square-zero extension
of L=L_1 by the L-bimodule N=Tor₁ᴬ(L,L), namely L₂.
For left L-modules X,Y an ordinary extension

    0 → Y → Z → X → 0

has a canonical map N⊗_L X→Y, multiplication in its unique
L₂-action. The extension comes from L precisely when
the map vanishes. This gives an exact sequence

    0 → Ext¹_L(X,Y) → Ext¹_A(X,Y) → Hom_L(N⊗_L X,Y).

The last map commutes with pushout and pullback and is
additive by the Baer sum. For X=L it is onto. Push out
the defining extension of the left regular L-module by
N along the chosen map N→Y. Equivalently, every extension
then comes from this pushout by lifting 1 along Z→L.
In particular

    Ext¹_A(L,Y) ≅ Hom_L(N,Y).

One cannot infer surjectivity for every X by this argument.
