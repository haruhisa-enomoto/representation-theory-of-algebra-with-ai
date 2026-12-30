# Subquadratic endomorphisms and uniform moving Hom at every pair

Date: 2026-12-22T06:17:15+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional E-finite algebra over any field k.
Use [the profile conventions](2026-12-21-232436-the-face-of-profiles-at-a-torsion-pair.md).
Thus C(A) is the compact convex pointwise closure of

    h_M(X)=hom(X,M)/|M|,       |M|=dimₖ M,     hom=dimₖ Hom_A,

using nonzero finite modules. Write hᵒ for outgoing coordinates, and

    C_t={h : h(t)=0=hᵒ(t^⊥)}

for the closed face at a torsion class t of finite modules. For a
profile h put

    b_h={X : h(X)=0},       f_h={Y : hᵒ(Y)=0},       a_h={}^⊥f_h.

The first two are torsion and torsion-free classes by subadditivity
and the usual inequalities. The directions of the tests are separate.
We allow nets and subnets throughout.

## The theorem

For any two profiles g,h every approximation by X,Y respectively
has hom(X,Y)=o(|X||Y|) iff

    a_g ⊆ b_h.                                                   (1)

If inclusion fails there is a fixed finite brick B and c>0 such
that every sufficiently good approximation has a quotient of X
isomorphic to B^{⌊c|X|⌋} and a submodule of Y isomorphic to
B^{⌊c|Y|⌋}. In fact the lower bounds on the multiplicities can be
taken as c|X| and c|Y|, respectively, without rounding down.
Thus even maps factoring through sums of this one brick have
dimension at least c²|X||Y|.

In particular the following are equivalent.

* The least limiting normalized endomorphism dimension e(h)
  of [representation-at-infinity:8](../../representation-at-infinity/notes/2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md)
  is zero.
* Every approximating net has subquadratic endomorphism dimension.
* h∈C_t for some t, equivalently a_h⊆b_h.

This zero set is closed. No strict separating weight is required.
The two-profile assertion concerns independent approximations as
well as simultaneous ones. In (1) the common intermediate class t
only needs to satisfy gᵒ(t^⊥)=0=h(t).

## A brick in every positive lower bound

Suppose a_g⊄b_h. Take B shortest nonzero in a_g∩b_h^⊥, using
a b_h-free quotient to see this intersection is nonempty. Every
proper quotient of B belongs to b_h by the same argument, and
every proper submodule belongs to f_g by taking its a_g-radical.
Thus B is a brick by the image test, and gᵒ(B),h(B) are positive.

For h_Y close to h, the linear span of the nonmonic maps B→Y
has dimension o(|Y|). Indeed every proper quotient is filtered by
bricks in b_h of bounded size, using images and cokernels of
nonzero nonunits to split nonbricks into shorter quotients.
There are only finitely many such brick types by [Claim 10](../CLAIMS.md#10-endolength-and-scalar-extension).
Their torsion class is functorially finite and contained in b_h.
A fixed finite generator P of it bounds its radical in Y by
|P| hom(P,Y)=o(|Y|), and every nonmonic map has image there.
Take a complement in Hom(B,Y). Its dimension is ≥c₀|Y| for
a fixed c₀>0, and every nonzero member is monic.

We can choose ≥c₀|Y|/|B|² of the injections with images in direct
sum. After j choices take a k-linear projection onto their sum.
Requiring the next map to have zero composite with that projection
costs at most j|B|² scalar equations. Dually the dual module of X
admits linearly many independent copies of the dual of B. This
gives the assertions about X,Y and hence the product lower bound.
All estimates here are finite-coordinate neighborhood estimates.

## Arbitrarily long labels suffice on both sides

Fix a torsion pair (t,f) and m≥1. Call U a negative label if it
is nonzero in f and every proper quotient is in t. Dually Q is
positive if nonzero in t with every proper subobject in f.
Let V be generated as a torsion class by t and all negative
labels of dimension at least m. Let G be generated as a torsion-
free class by f and all positive labels of dimension at least m.

There is a functorially finite c∈[t,V]. Otherwise by
[interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md)
there is a maximal interval [u,s] containing [t,V] with no
functorially finite point. The negative label sequence at s from
that proof has growing dimensions, and eventually has no maps
to any given member of u^⊥. In particular its terms eventually
have no maps to the whole wide category W=s∩u^⊥, by testing a
finite cogenerator. Each such term is a negative label at t
itself. It belongs to f, and any proper quotient belongs to s.
If that quotient were outside t, its nonzero t-free quotient
would lie in W. Thus we obtain a term in V∩s^⊥, a contradiction.
Dually there is a functorially finite torsion-free class d
between f and G.

One may even use finitely many of the long labels for this
interpolation, by filtering a finite generator of c and a finite
cogenerator of d. There is no assertion that the remaining
labels have bounded dimension.

## The uniform upper bound

Objects of V are filtered by t and individual long negative
labels. Refine a filtration by quotients of sums to quotients
of individual generators, and use the proper quotient property.
Dually objects of G are filtered by f and long positives.
The same elementary estimates as in the
[strictly separated case](2026-12-21-232232-filtrations-and-moving-hom-at-any-strictly-separated-pair.md#two-moving-endpoints)
now give

    hom(Z,L) ≤ |Z||L|/m                    (Z∈V, L∈G).

In fact t→f is zero. Every nonzero map U→f is monic, so evaluation
at one nonzero vector bounds the dimension by the target size.
Dually for t→Q. Every nonzero map U→Q is monic or epic, since
its image cannot be both a proper quotient of U and a proper
submodule of Q. Dimensions decide which evaluation bound to use.

Suppose a_g⊆t⊆b_h. For h_X→g, the quotient of X by its c-radical
has size o(|X|) since c^⊥⊆t^⊥⊆f_g has a finite cogenerator.
For h_Y→h the kernel of the projection to the d-free part has
size o(|Y|), by a finite generator of {}^⊥d⊆t. Restrict maps
to the c-radical and project into the d-free quotient. In the
normalized bound the two errors are at most the fractions
discarded, leaving limsup ≤1/m. Let m increase.

This proves (1). The positive lower bound applies in particular
to X=Y when a_h⊄b_h, proving the assertion about e. The same
lower bound on a neighborhood proves closedness of its zero set.

## Exact representatives of a face

We record a useful additional fact. For h_X→h∈C_t one can, after
passing to a finer net, change X by a submodule and quotient of
total relative size tending to zero so that for every T∈t and F∈f

    Hom(T,X)=0=Hom(X,F)    eventually.                           (2)

Choose lower functorially finite classes l⊆t generated by finite
lists from t and upper functorially finite classes v⊇t obtained
dually from finite lists in f. Take the v-radical of X and divide
by the l-radical. For any fixed choice the discarded sizes are
o(|X|), by the generator estimates. The resulting module is in
v∩l^⊥. Increase the lists, retaining the small-error condition.
A change of dimension r in a submodule or quotient changes either
Hom test against Z by at most C_A r|Z| by the long exact sequences
and a free cover. This justifies use of the new representatives,
even uniformly in Z after normalization by |Z|.

Along a fixed nonprincipal ultrafilter on the natural numbers
and with sizes O(d_i), the same works with o(d_i) changes.
It suffices to exhaust the countably many brick types in t,f
using quotient and submodule filtrations. For level j require
the fraction removed to be ≤1/j, take decreasing large sets on
which these requirements hold through level j, and at i use the
largest such level ≤i. This version also applies to zero limiting
size.
