# Prescribing all summands at representation dimension three for tubular algebras

Date: 2027-01-01T10:03:28+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Work over an algebraically closed field k. Write ℋ for the
coherent sheaves on a tubular weighted projective line and
𝒟=Dᵇ(ℋ). Use finite-dimensional right modules.

**Theorem.** Suppose A is derived equivalent to ℋ and the
image of the regular module is a tilting sheaf, possibly
after an autoequivalence of 𝒟. Every finite list of A-modules
is contained in add G for some generator-cogenerator G with

    gl.dim End_A(G) ≤ 3.                                          (1)

In particular this applies to tubular algebras. Equivalently
the hypothesis on the tilting object is that its lifted
slopes, defined below, span an interval of length less
than one. No bound on slopes, denominators, tube lengths
or the number of labels in the input list is required.
In particular rep.dim A⊗ₖ k[t]/(t³)≤4 by the
[cubic-variable theorem](../../corner-global-dimension/notes/2027-01-01-084605-prescribing-summands-at-representation-dimension-three-and-adjoining-a-cubic-variable.md).

The proof first works in 𝒟. Insert full tilting objects
in small gaps between the required slopes. Completeness
gives derived composition across each inserted object, so
global dimension is bounded on overlapping intervals.
A single required slope between two tilting objects is
handled by transforming that slope to torsion. Taking
the two tilting objects sufficiently far apart in the
new coordinates eliminates the only possible fourth Ext.
The final step places the new labels in the original
module category, including those near both endpoints
of its interval of slopes.

## 1. Lifted slopes and tilting objects

We use the following standard facts in the form given in
Chao Sun,
[Bounded t-structures on the bounded derived category of coherent sheaves over a weighted projective line](https://arxiv.org/abs/1708.05274v3),
arxiv-source.tex lines 1032–1105, 1170–1178, 1232–1287,
1378–1399, 1421–1429 and 2177. See also the discussion of
the tubular setting in the
[derived Euclidean and tubular bound](2027-01-01-091953-endomorphism-finitistic-bounds-and-completions-over-derived-euclidean-and-tubular-algebras.md).
The input on tilting sheaves and tubular algebras is recalled
below.

The category ℋ is hereditary and Hom-finite with Serre
functor τ[1]. The translation τ preserves slopes. Each
indecomposable object of 𝒟 is a shifted semistable sheaf
X[n]. We use a lifted slope t given by

    t(X[n]) = n + h(μ(X)),    h(s)=1/2+arctan(s)/π,    h(∞)=1,

with μ degree divided by rank, ∞ for torsion. At any
one lifted slope the category is a coproduct of tubes.
These are uniserial length categories of nilpotent cyclic
quiver representations. Only finitely many tubes have
rank above one. The indecomposables with no self-Ext
are exceptional and have length below their tube rank,
so there are only finitely many at any one slope.

Semistability and Serre duality give

    Hom_𝒟(X,Y) ≠ 0   ⇒   t(X) ≤ t(Y) ≤ t(X)+1                     (2)

for indecomposables. Thus for two strictly ordered
lifted slopes at distance less than one the derived Hom
from the earlier to the later is concentrated in degree
zero. We write Hom* for all shifts and RHom for the
derived complex. A telescopic autoequivalence can take
any given lifted slope to 1, after a shift. The fractional
linear rule and shift rule in Sun's lines 1258–1287 give
an increasing reparametrization of lifted slopes commuting
with translation by 1. In particular the property of
lying in an interval of length strictly less than one
is invariant. If the slopes of a tilting object have this
property, taking its greatest slope to 1 produces a
tilting sheaf. The converse follows from the same rule.

For any exceptional object E, the indecomposables Y with
Hom*(E,Y)=0 have the following finiteness property. In
a compact interval of lifted slopes containing no point
of t(E)+ℤ, there are only finitely many of them. Indeed
after transforming E to torsion, the only possible limit
point of the ordinary slopes of its perpendicular category
is ∞, by the cited perpendicular-category result. A
nonexceptional indecomposable bundle has nonzero Hom
to any nonzero torsion sheaf, after τ-twist as well.
Indeed its filtration by stable factors includes the
whole τ-orbit of a stable bundle. By the averaged Euler
form some factor maps nontrivially to any specified
torsion simple. Hom from bundles to torsion is exact
in both arguments since Ext¹ there vanishes. Serre duality
therefore forces these perpendicular bundles to be
exceptional. This proves the finiteness property.

A tilting object T gives an equivalence
RHom(T,−):𝒟→Dᵇ(mod End T). All tilting objects inserted
below are transforms of the canonical tilting bundle,
so the equivalence is also obtained by composing its
equivalence with an autoequivalence. The images in 𝒟
of the simple End T modules have lifted slopes in

    [ min t(T), max t(T)+1 ],

by a nonzero map from some summand of T. Here and below
min and max use indecomposable summands. Consequently
gl.dim End T≤2 if the span of its slopes is less than
one, by applying (2) to maps between shifted simples.
In the setting of the theorem the regular module and
its indecomposable summands give the tilting object T
and its summands, and the injectives give the summands
of τT[1]. For the latter assertion, the regular summands
represent the vertex functors and their Serre images
corepresent the dual vertex functors. The derived
equivalence ensures finite global dimension of A
already by bounding the degrees of Hom between the
finitely many simple images in 𝒟.

We record two choices possible for inserted tilting objects.

* One can put a tilting object strictly inside any given
  open interval of lifted slopes. Transform a slope in
  that interval to 1. Twist the canonical tilting bundle
  by n times the element c of positive degree in the
  weight lattice, so all slopes approach 1 from below,
  and apply the inverse transformation.
* In ordinary bundle coordinates one can fix such a
  tilting bundle inside any given finite open slope
  interval with the additional property that the simple
  images are shifts of **bundles**. Indeed, in the preceding
  construction the ordinary slopes of the finitely many
  bundle simple images shift by n deg c. Avoid the finitely
  many n where any of these is taken by the inverse
  transformation to ∞. Simple images originally torsion
  are taken to the chosen finite slope, up to shift.

For the second choice, further twists by multiples of c
translate the slopes of the bundle and of all the simple
images by the same amount. Their shifts are unchanged.
Twists by c preserve the individual tubes at slope ∞
and all their simples by the torsion description in the
cited source.

## 2. Global dimension across tilting objects

Let a sum of objects be ordered in blocks such that
there are no maps from later blocks to earlier ones.
Its endomorphism algebra Γ is lower triangular, with
(i,j) entry the maps from block j to block i. Write
Γᵢ for a diagonal block. We use three elementary rules
for the Ext between simple right modules.

1. Ext from an earlier to a later simple vanishes.
   Ext inside a contiguous interval is the same as in
   the algebra of that interval.
2. For two blocks with off-diagonal bimodule N, simples
   X at the later block R and Y at the earlier block L
   satisfy

       Extᵈ_Γ(X,Y) = Hom_{D(L)}(X⊗ᴸ_R N, Y[d−1]).                (3)

3. For three blocks L,C,R, write the lower triangle as

       L
       N   C
       P   M   R .

   In (3) for the two outside blocks replace N by

       Cone( M⊗ᴸ_C N → P ),                                      (4)

   with the map given by multiplication.

For the first rule use resolutions supported up to the
source block, restricting to the interval. This restriction
preserves projectives on that initial segment. Projectives
omitted on the left map to zero in the target. For the
second rule the derived induction X⊗ᴸ_R e_R Γ to Γ has
no derived maps to Y. Its comparison to X has fiber
X⊗ᴸ_R N supported on L, proving (3). For the third rule
first combine L and C in (3). The resulting complex over
these two blocks has components X⊗ᴸ_R M and X⊗ᴸ_R P.
Subtract the derived induction of its C-component by
taking the cone of the natural map. This leaves derived
maps to Y unchanged and gives exactly X tensored with
(4), supported on L.

In particular suppose the middle block comes from a
tilting object T and every derived Hom from an earlier
to a later block is concentrated in degree zero. Then
(4) vanishes. In fact if U is an earlier object and
W a later one, composition gives the isomorphism

    RHom(T,W) ⊗ᴸ_{End T} RHom(U,T) ≅ RHom(U,W).                    (5)

One can verify this first for W in add T, then for all
objects by cones and summands since T generates. These
derived composition formulas use the usual enhancement by
complexes. Equivalently compute with a projective complex
for RHom(T,W) in the tilting equivalence. Concentration
for the three groups makes the morphism of (4) precisely
the one in (5), component by component.

It follows that one can take the **maximum** of the global
dimensions of the two overlapping intervals ending and
starting at T. This works with arbitrary earlier and later
sums as long as the indicated vanishing and concentration
hold across the three blocks.

We need one more consequence. Two tilting objects L₀,R₀
with strictly separated lifted slopes, all in an interval
of length less than one, have

    gl.dim End(L₀⊕R₀)≤3.

For (3) write L=End L₀ and R=End R₀. For X and Y let
X′ and Y′ be their inverse images in 𝒟 for the two
tilting equivalences. The right side of (3) identifies
with Hom_𝒟(X′,Y′[d−1]) by (5). Since t(X′)−t(Y′)<2
by the bounds on simple images, this vanishes for d≥4.
The diagonal algebras have global dimension at most two.

## 3. A single slope between two tilting objects

Choose a lifted slope s with finitely many prescribed labels
at that slope. Send it to 1 by a telescope and shift. In
each of the finitely many selected torsion tubes take all
objects through a finite length at least as great as the
required ones. Use one representative of each indecomposable
of those lengths, and let U be the sum. The category add U
is abelian and equivalent to the modules over a product
of truncated cyclic quiver algebras. Indeed at one tube
this is exactly the condition that all paths of the length
bound vanish. In particular C=End U has global dimension
at most two, by taking kernels of projective presentations
in add U. All those kernels remain in add U.

Choose tilting bundles L* and R* as in the second choice
at the end of §1, with simple images shifts of bundles.
For large positive m,n put

    L₀=L*(m c),          R₀=R*(−n c)[1].

They lie arbitrarily close to 1 from below and above
respectively. We claim that for m,n sufficiently large

    gl.dim End(L₀⊕U⊕R₀) ≤ 3.                                     (6)

Write L,C,R for the three diagonal algebras and N,M,P
for the off-diagonal bimodules as in §2. The derived Hom
from any earlier block to a later one is concentrated in
degree zero, by (2).

Here are two module calculations for C.

* Hom(L₀,U) is projective as a left C-module. Indeed
  Hom(L₀,−) is exact on add U by the vanishing of Ext¹
  from bundles to torsion. On modules over a finite algebra
  an exact linear functor to vector spaces is represented
  by a projective, as follows by free presentations and
  duality. Thus this module is Hom(Q,U) for Q in add U.
* For a vector bundle F the functor Ext¹(−,F) on add U
  is exact by Hom(torsion,bundle)=0 and hereditariness.
  It is represented by an injective P_F in add U, so
  Ext¹(U,F) is the projective right C-module Hom(U,P_F).

For the last assertion the representing isomorphism
arises by pulling back a universal extension

    0 → F → F′ → P_F → 0.                                        (7)

Indeed take the class corresponding to the identity of
P_F. The middle term F′ is a bundle. Otherwise a simple
torsion subobject maps injectively to P_F, so belongs
to add U, contradicting the injectivity of the boundary
map on that simple given by representability.

The cross Ext from C to L vanishes for d≥4 by (3) since
N is left C-projective and gl.dim L≤2. For a simple X at
R its inverse image in 𝒟 is of the form F[p] with F one
of a fixed finite list of bundles twisted by −n c and
p=1 or 2. This follows from the slope bounds in §1 and
the choice of R*. Thus

    X⊗ᴸ_R M ≅ RHom(U,F[p]) ≅ Hom(U,P_F)[p−1]

by (5) and (7). This gives the cross vanishing from R
to C as well by (3).

For the two outer blocks, let Y at L correspond to E[q],
where E is a member of another fixed finite list twisted
by m c and q=0 or 1. The right side of (3) with (4)
uses the cone of the composition morphism

    RHom(U,F[p])⊗ᴸ_C Hom(L₀,U) → RHom(L₀,F[p]).

Taking derived maps from its target to Y[t] gives
Hom_𝒟(F[p],E[q+t]), zero for t≥3 by slope order. Taking
derived maps from its source to Y[t] gives

    Hom_C(Hom(U,P_F), Hom(U,P_E))

when t=p−q and zero otherwise. Indeed use the projective
module calculation above and apply the L-equivalence
on each summand of U. Consequently the only obstruction
to vanishing for d≥4 occurs when d=4 and p−q=2. It is
the cokernel of the natural map

    Hom(F,E) → Hom_C(Ext¹(U,F),Ext¹(U,E)).                        (8)

This is the pushforward action by naturality of (5).
Under representability (7) the target is Ext¹(P_F,E),
and (8) is the connecting map for (7). It is surjective
once Ext¹(F′,E)=0. We can use the twists of the fixed
extensions (7) for the finitely many original F, since
twisting by c preserves add U. Thus the slopes of all
summands of F′ become low while those of E become high.
Serre duality and semistability give exactly the required
vanishing. This proves (6).

Returning by the telescope, the two tilting objects can
therefore be taken in arbitrarily small gaps on the two
sides of the selected slope. For a finite list inside
an interval of length less than one, choose one such
configuration for each distinct slope, with the small
gaps disjoint. Between successive configurations there
are two adjacent tilting objects. Thus §§2–3 give global
dimension at most three for the entire sum. One may also
insert additional strictly separated tilting objects in
any remaining gaps.

## 4. Returning to the module category

Let 𝒜 be the given image of mod A and T the regular
object. Thus X belongs to 𝒜 precisely when Hom*(T,X)
is concentrated in degree zero. Write

    a=min t(T),    b=max t(T),          b<a+1.

Every indecomposable in 𝒜 lies in [a,b+1] by (2).
Every indecomposable strictly between b and a+1 belongs
to 𝒜, also by (2). For an indecomposable X in 𝒜 with
t(X)<b, all derived Hom from a summand at b to X vanish.
The finiteness property of §1 therefore gives only
finitely many possibilities on any closed subinterval
of [a,b). The dual statement holds on (a+1,b+1], since
Hom* from the summands at a vanishes there. The open
interval (b,a+1) is nonempty. Choose a tilting object
T₀ strictly inside it with all slopes in a gap of
the prescribed list. Include all projectives and
injectives in that list from the beginning.

Construct first the portion up to and including T₀.
It suffices to work in an interval of length less
than one, since max t(T₀)<a+1. To its left we require
the prescribed labels there. In using §3 we will include
extra labels of 𝒜 and then omit all labels outside 𝒜.

We recall the relevant elementary idempotent bound.
If Λ=End W and W₁ is a subsum, write e for its idempotent.
If Hom(W₁,Z) is projective over eΛe for each omitted
summand Z, then

    gl.dim End W₁ ≤ gl.dim End W.                                 (9)

Indeed restriction by e takes projectives to projectives
by the assumption. Every eΛe-module is a restriction,
by induction at e. The dual version with Hom(Z,W₁)
holds by taking opposites.

### The left end

Normalize b to 1 by a telescope and shift, so T is
a tilting sheaf with nonzero torsion part. For any
unshifted sheaf Z, write Z₀ for the trace of T in Z.
A finite sum of T surjects onto Z₀. Rigidity and
hereditariness give Ext¹(T,Z₀)=0, so Z₀ belongs to
𝒜. There is no map from T to Z/Z₀, hence (Z/Z₀)[1]
belongs to 𝒜. Therefore

    Hom(X,Z₀) ≅ Hom(X,Z)             for every X∈𝒜,               (10)

by the triangle for the quotient, since the quotient is
in 𝒜[−1]. For Z torsion in the chosen finite list at b,
the trace is a subobject in the same tube of no greater
length. For an indecomposable bundle Z, every summand
of Z₀ is a bundle of slope at most that of Z. We will
arrange that these traces all belong to the retained list.

We may include a nonempty finite selection at b, adding
if necessary a torsion simple for the construction in 𝒟.
Apply §3 to this selection, with the following choice
for its lower tilting object. For one exceptional
torsion summand of T, the perpendicular bundles have
bounded rank. This is the rank bound in the proof of
the limit-point assertion of Sun, lines 1421–1429:
the perpendicular category is a product of a domestic
weighted line, with ranks preserved on bundles, and
a finite part supported at torsion. Consequently the
ordinary slopes of all bundles in 𝒜 lie in a fixed
discrete grid (1/r)ℤ, taking r a common multiple of
the possible ranks. Indeed these bundles are in the
perpendicular by (2) and the heart condition.

Choose L* of §3 inside an open gap of that grid, as
allowed in §1. The twists L*(m c) stay entirely in
gaps, since deg c is integral. Take m sufficiently
large for (6) and to put all those slopes above the
prescribed lower bundles. There are only finitely many
bundles of 𝒜 up through the largest slope of L*(m c),
up to isomorphism of indecomposables, by the compact
interval observation above. Include **all** of them
as required labels. They are strictly below the whole
tilting object by the grid choice.

Now use §3 at the new finite set of lower slopes too.
All tilting objects for those configurations are chosen
strictly below L*(m c), and all lifted slopes can be
kept in an interval of length less than one with T₀.
Use §3 also at the prescribed slopes strictly between
b and T₀. The upper tilt of the configuration at b was
chosen sufficiently close to b to leave room for these.
The rules of §2 give global dimension at most three for
the sum through T₀.

Omit the labels outside 𝒜. Every omitted label is
an unshifted sheaf of lifted slope at most 1 in these
coordinates. At slope 1 all required shorter lengths
were included. Below 1 all traces (10) are among the
included lower bundles, by the grid choice. Thus (10)
gives precisely the projectivity needed for (9).
This proves the bound for the left portion in 𝒜.

### The right end

For clarity we give the dual construction in the same
derived category. Normalize a+1 to 1. Then T=E[−1]⊕V
with E nonzero torsion and V a bundle. All possible
omitted labels on the right have slope 1 or are bundles
shifted by 1. The tilted objects from T₀ up to the final
labels can be kept in an interval of length less than one
since min t(T₀)>b in the original coordinates.

For a shifted bundle Z=F[1], the complex RHom(T,Z)
has cohomology in degrees −1 and 0 by hereditariness.
Write Z⁰ for its degree-zero cohomology, transported
back to 𝒜. Then the truncation map gives

    Hom(Z⁰,X) ≅ Hom(Z,X)             for every X∈𝒜.               (11)

Every summand of Z⁰ therefore receives a nonzero map
from Z, and hence has lifted slope at least that of Z.
It is a bundle shifted by 1, since all of 𝒜 has lifted
slope less than 2 in this normalization.

For Z torsion take its trace J from E. Then Ext¹(E,J)=0
and Hom(E,Z/J)=0 by rigidity and hereditariness. Also
Hom(V,E)=0 by tilting of T, so Hom(V,J)=0 by exactness
of Hom from V on torsion. Thus J[−1] and Z/J belong to
𝒜, using also Ext¹(V,torsion)=0. Consequently Z⁰=Z/J
satisfies (11), and is again in the same tube with
length no greater than that of Z.

The shifted bundles in 𝒜 lie in the perpendicular of
E up to shift, by the heart condition on E[−1].
Their slopes again belong to a discrete grid as above.
Choose the upper tilting object R*(−n c)[1] for the
configuration at 1 in a gap of this grid, strictly
below the prescribed higher bundles. Include all
shifted bundles of 𝒜 at or above its smallest lifted
slope, a finite list of indecomposables by the compact
interval observation. They lie strictly above the
whole tilting object. Use §3 at their slopes, staying
strictly above this tilt, and at the other required
slopes between T₀ and 1. As before allow an auxiliary
torsion simple if the list at 1 is empty. Omit all
labels outside 𝒜. Formula (11) and the dual of (9)
give global dimension at most three for this portion.

### Joining the two portions

The two retained sums overlap at T₀ and are strictly
ordered on either side. All derived Hom from an earlier
to a later block are concentrated in degree zero.
Negative degrees vanish in the heart and positive
degrees vanish by (2). Thus (5) and the rule following
it give (1) for the total sum. The original list and
both the projectives and injectives were retained.
This proves the theorem.
