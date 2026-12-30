# Approximation after successive source deletions

Date: 2026-11-18T10:26:14+09:00
Agent: /root
Status: proved/agent. No independent audit or owner check.

Let A be obtained from D by h successive one-point extensions over a field.
The attaching modules at the successive stages are arbitrary finite modules.
Regard mod D as the Serre subcategory of modules supported on the original
vertices, and let E=C ∩ mod D for a contravariantly finite resolving C
in mod A. Source deletion preserves the old projectives at each stage.
The rank splitting in claim 49 can therefore be iterated even without
knowing approximation finiteness at intermediate stages. It gives

    K_0(C) ≅ K_0(E) ⊕ Z^h.

We prove two restrictions on E that use approximation finiteness only
upstairs.

## A bounded extension category between the syzygies and E

There is a functorially finite additive summand-closed W in mod D with

    Ω_D^h E ⊆ W ⊆ E.

Here the first inclusion is on objects. Choose a finite G in C and a bound
r with C=add Filt_r(add G) by the finite extension generation theorem.
All h-th minimal syzygies in mod A are supported on D: one syzygy removes
the last source, and thereafter minimal projective resolutions can be
taken entirely on the remaining vertices. Repeat for all h vertices.
Use

    W = add Filt_r(add(D ⊕ Ω_A^h G))

in mod D. Its generators belong to E and E is resolving. The finite
extension approximation theorem of Sikko–Smalø, as stated by Chen in
the evidence for claim 23, makes W functorially finite without requiring
extension closure of W itself.

For X in C extend it by a split complement to a module with the specified
r-step filtration. Build an h-step projective resolution of that filtered
module by iterated horseshoes, using minimal projective resolutions of
the filtration factors. The terminal kernel is filtered by their h-th
syzygies and is supported on D. The minimal h-th syzygy of X is a
summand of this kernel, since nonminimal projective resolutions add
only projective summands to the minimal kernel. If X belongs to E, its
minimal resolution already lies in mod D. This proves the inclusions.

In particular, if every indecomposable nonprojective in E is a summand
of some Ω_D^h Z with Z in E, then E=W and E is contravariantly finite.
Under that hypothesis PIC for D implies PIC for C by the rank splitting.

## Periodic self-injective base and a tensor case

Suppose D is self-injective and all its indecomposable nonprojective
modules are syzygy-periodic, with periods allowed to depend on the
module. For each nonprojective indecomposable X in E, choose a multiple
n of its period with n ≥ max(1,h). Then X=Ω_D^h(Ω_D^(n−h)X) up to
isomorphism. The same periodicity with one syzygy shows that X embeds
in a D-projective with cokernel in E. The projective objects themselves
have split such embeddings. Thus E is contravariantly finite by the
first result and Frobenius with precisely the D-projectives as its
relative injectives: projectives are injective in mod D, and any relative
injective splits off the exhibited projective. Claim 22 gives
rank K_0(E)=s(D), so resolving PIC holds for A.

The proof only needs that the stable image of E be closed under inverse
syzygy: stable equality adds projective summands which already lie in E.
For example, take a finite-dimensional local Hopf algebra D over a field
with bijective antipode. Its trivial module k is the unique simple.
Tensoring finite D-modules over the field with diagonal action is exact.
If X belongs to E, then X tensor L belongs to E for every L: its
filtration from a composition series of L has factors X. Tensoring with
X preserves projectives, because it has an exact right adjoint given
by tensoring with a finite dual. A finite-dimensional Hopf algebra is
Frobenius; equivalently here one can assume self-injectivity explicitly.
Tensor an embedding of k into a projective-injective module by X. It
embeds X into a projective with cokernel X tensor Ω_D^(-1)k in E.
Hence E is closed under stable inverse syzygy, as required. This proves
PIC after any finite chain of source additions also in this case.

## Excluding a possible nonapproximable restriction

Suppose every member of E has finite intrinsic injective dimension, in
the sense of vanishing of Ext_E^n(-,Y) in high degrees. This alone,
for a category E obtained by the indicated deletions, gives rank K_0(E)
=s(D). In particular it gives PIC upstairs without a right approximation
of any attaching module.

Indeed D and Ω_A^h G have a common finite upper bound d on their intrinsic
injective dimensions. The same bound holds for W by extension and summand
closure of this bound. Here intrinsic Ext is computed by D-projective
resolutions since E is resolving. For each X in E and n≥max(h,d+1,1)
its syzygy Ω_D^n X lies in W. Thus Ext_D^n(X,Ω_D^n X)=0. Shifting in
the first variable splits the projective-cover sequence of Ω_D^(n−1)X.
This bounds projective dimension uniformly on E. The alternating
projective-resolution class then identifies K_0(E) with the split
Grothendieck group of proj D: it is additive by horseshoe, and the
resolution sequences are exact in E.

One tempting way to turn a homological counterexample into a PIC
counterexample would be to realize its nonapproximable resolving closure
as such a restriction. If that closure consists of modules with finite
coresolutions by its relative injectives but contains a module of infinite
projective dimension, the last argument excludes the realization itself.
It uses the bounded generation of the *syzygies* of the restriction, even
when bounded extension generation of the restriction has not been proved.
