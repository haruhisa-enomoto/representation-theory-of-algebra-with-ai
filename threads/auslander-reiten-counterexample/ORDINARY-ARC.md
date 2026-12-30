# Why change a period by a two-extension?

Two ordinary constructions from the Kronecker quiver, 25 December 2026

Assume the projective resolutions, quiver representations and
short exact sequences of a first course based on Auslander,
Reiten and Smalø. We use finite-dimensional algebras and finite
left modules over a field k. For the additive motion and the
comparison of powers in §§1–6 take characteristic zero.
For §§9–10 it suffices that some scalar have infinite
multiplicative order. The arguments have status `proved/agent`,
without an independent audit or owner check. The repository has other
refutations of the same conjecture.

For a single recipe using constant diagrams, start with
[An Auslander–Reiten counterexample from one cycle](CUBE.md).
The two constructions here start with the same example in §§1–3.

* For the proof by comparing powers in characteristic zero
  continue with §§4–6.
* For the proof by a single two-by-two matrix in any
  characteristic with a unit of infinite order go straight to
  [§9](#9-can-we-finish-without-any-more-powers). It needs
  no derivation of the algebra.
* For the most direct route from a hereditary category use
  [one twisted differential](#one-twisted-differential) in
  place of §2. Then start §9 at [the square](#delete-one-corner-of-a-square),
  using the stated change of syzygy indices.

[§7](#7-which-inputs-work) explains how to use a hereditary
category. In particular [one pair of modules](#one-comparison-can-suffice)
can supply the whole orbit. §8 explains the field restriction.
[§10](#10-starting-from-a-graded-self-injective-algebra) gives
a second family of inputs for this last construction. It can
start with any nontrivial graded self-injective algebra with
degree-zero part k.

## What we want

The Auslander–Reiten conjecture asks whether a module N over
an algebra Γ must be projective if

    Extⁱ_Γ(N,Γ)=0      and      Extⁱ_Γ(N,N)=0     for every i>0.

Starting with the two arrows of the Kronecker quiver, we will
build such a nonprojective N over a new ordinary algebra Γ.
We write Ω for taking the kernel of a projective cover.
For the first construction N will be the second syzygy of
a diagram. The second construction makes a module out of
the inclusion in a nonsplit short exact sequence.

Here are the ideas to watch for.

* The points 0,1,2,… give representations with no maps or
  extensions between different points. A twisted trivial
  extension turns **two syzygies into a step from s to s+1**.
  This is why only the first self-extension remains.
* Take two copies and call the surviving extensions
  x,y. Introduce a two-periodic resolution, with period t.
  Compare **t on one side with t+xy on the other**. Since
  (xy)²=0 the difference of their m-th powers is m xy t^{m−1}.
  That one calculation will take care of infinitely many degrees.
* Alternatively use a third copy. Reading it at one vertex
  remembers the identity and kills the extension. Compare
  this with keeping the whole representation. We will see
  why **a single matrix in degree one** then suffices.

## 1. Why move a point?

The Kronecker quiver has arrows a,b from vertex 1 to vertex 2.
Write A for its path algebra. Put k at both vertices and use
the maps

    a=1,     b=s.

Call this representation X_s. A map X_s→X_r consists of scalars
c,d with c=d and rc=sd. Thus the kernel of

    k² → k²,        (c,d) ↦ (c−d, rc−sd)

is Hom(X_s,X_r). The cokernel is Ext¹(X_s,X_r). Indeed an
extension has an off-diagonal entry on each arrow, and changing
the two splittings changes those entries by this map. Heredity
means there are no higher Ext groups.

The determinant is r−s. Different points have zero Hom and
Ext¹. At s=r=0 both spaces are lines. A generator of Ext¹ is
the extension with a the identity and b the two-by-two
nilpotent Jordan block. It comes from varying s to first order.

The automorphism σ fixing a and sending b to b+a moves
X_s to X_{s+1} by precomposition. We want that motion to
occur when we take projective covers.

## 2. Make two syzygies advance the point

Here is where hereditary representation theory enters. Start
with the minimal projective presentation

    0 → A e₂ → A e₁ → X_s → 0.

The map between projectives sends e₂ to b−s a. Its image
is precisely the relation satisfied by the two arrows on X_s.
Write A* for the vector space dual of A with its usual left
and right actions. Apply A*⊗_A− to the two projectives. We get

    (e₂ A)* → (e₁ A)*,       f ↦ f(b−s a)

using the basis e₁ on the right. It is onto. Its kernel has
two lines. At vertex 1 the functional satisfies f(b)=s f(a).
At vertex 2 it is just a functional on k e₂. The two arrow
values in these coordinates are 1,s. **We have recovered X_s.**
In the language of ARS this computes τX_s=X_s.

Now use the twisted trivial extension R. Its vector space
is A⊕A*. Products of two functionals are zero, and we twist
the left action on the dual by σ. Explicitly,

    (c,f)(c',f') = (cc', σ(c) f' + f c').

It is self-injective. Indeed evaluating the second component
of a product at 1 pairs A with A* nondegenerately in either
order. The induced isomorphism from a regular module to its
dual proves injectivity.

View X_s as an R-module M_s by letting A* act by zero.
Repeat the presentation using R e₂→R e₁ and the same b−s a.
Its part on A is the original injection. Its part on the dual
is the surjection just computed, now with the action on the
kernel twisted by σ. Hence we have an exact sequence

    0 → M_{s+1} → R e₂ → R e₁ → M_s → 0.

The arrows in this projective presentation are minimal. The
middle map uses the radical, and the left kernel lies in the
square-zero ideal times the projective. So

    Ω² M_s = M_{s+1}     up to isomorphism.

Moreover Ext¹_R(M_s,M_r) is still Ext¹_A(X_s,X_r).
Indeed every map R e₂→M_r already kills the indicated kernel.
Applying Hom to the two projectives therefore gives the same
cokernel as over A. Thus dimension shifting for M=M₀ gives

    Ext*_R(M,M) = k·1 ⊕ k·x,        |x|=1.

All degrees at least two compare a later integer point with
0, using Hom or Ext¹, so they vanish. Products here are given
by splicing extensions, and x²=0. This is the cohomology
algebra of a circle. Also Extⁱ_R(M,R)=0 for all i>0 since R
is self-injective. [The argument for any suitable τ-fixed
module](notes/2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#3-a-twisted-trivial-extension-of-a-hereditary-algebra)

## 3. What goes wrong if we just join two copies?

Use two copies R₁,R₂ and modules M₁,M₂ of the preceding
example. Use x for the first class, y for the second.
The tensor product M₁⊗M₂ has classes

    1,       x, y,       xy

in degrees 0,1,2. Tensoring projective resolutions gives this
list. We have yx=−xy by the signs in a tensor complex.

Imagine the diagram with M₁ and M₂ at two ends and M₁⊗M₂
in the middle. Map into the middle from each end after
tensoring with the missing factor. Both maps are the identity.
This is a module over a triangular matrix algebra. A map of
diagrams must make the two ways of reading the middle agree.
Thus the calculation compares the two lists of classes inside
the four-element list by taking their difference.

    k·1 ⊕ k·x  and  k·1 ⊕ k·y     →     k·1 ⊕ k·x ⊕ k·y ⊕ k·xy.

Only the common scalar survives in the kernel. But xy is
missed. An error in degree two contributes a self-extension
in degree three, by the long exact sequence in §5. This
explains the familiar S¹ * S¹ = S³ part of the join argument.
There is now one very specific error to correct.


## 4. A square that changes the period

Take the algebra D of the quiver 0→1→0 with both paths of
length two zero. Denote the projectives by P₀,P₁ and the
simple at 0 by S. Its projective resolution repeats

    0 → S → P₁ → P₀ → S → 0.

Call the class of this two-extension t. The self-Ext ring
of S is k[t]. Indeed applying Hom to S gives k in every
even degree and zero in every odd degree, and splicing
advances the resolution by a period.

Tensor every position of our diagram with S. In the middle
we now have two independent degree-two classes, t and xy.
Can an exact functor send the period at the first end to
**t+xy** in the middle?

### Two extensions specify the square

First take any two short exact sequences of modules over the
same algebra B,

    0 → V → E → V → 0,         0 → V → F → V → 0.

Write i_E,p_E and i_F,p_F for the inclusions and projections.
Form the square below. Down arrows give the left action of
0→1 in D. Arrows to the right give the right action of the
same arrow. We order the columns 1,0 because right module maps
follow the reversed arrows.

                        right 1                 right 0

    left 0                 E  ─── i_F p_E ───→    F
                           │                      │
                       i_F p_E                    1
                           ↓                      ↓
    left 1                 F  ────── 1 ──────→    F

In the reverse directions use i_E p_F into E and zero on
the two other arrows. In words, between E and F always
project and then include. Between the two copies of F on
an edge go by the identity one way and zero the other way.

The square commutes. The other commutations and the zero
relations follow from p_E i_E=p_F i_F=0. This defines a
bimodule L, on the left over B⊗D and on the right over D.
Both rows repeated periodically are exact. Splitting their
images as vector spaces shows that L is projective on the
right. So tensor with L is exact.

It takes S to V⊗S. It takes the period to

    0 → V⊗S → column 1 → column 0 → V⊗S → 0.

We can read this two-extension in just two ways, and together
they determine it. Tensoring projective resolutions shows
that Ext² of V⊗S with itself has only two summands, since
Ext¹_D(S,S)=0.

1. **Evaluate at the top row.** We see 0→V→E→F→V→0, the
   product of the two extensions in the B factor.
2. **Forget B.** Split E and F as vector spaces into their
   two copies of V. The columns have a common summand
   V⊗P₀ on which the map is an isomorphism. After removing
   this summand we see the original period tensored with V.

Thus the functor adds exactly the product to the period.
[The square and the two readings](notes/2026-12-25-123731-a-commuting-square-adds-a-yoneda-product-to-a-period.md)

### Apply the square to x and y

To get a functor on modules we want the first extension to
be defined on R₁ itself. Use the derivation d on A sending
b to a and killing a and the vertex idempotents. On A* put
d(f)=−f∘d. This defines a derivation of R since d and σ
commute on A. Take the bimodule extension of R₁ by itself
with ordinary right multiplication and left action

    c ↦ ( c   d(c) )
        ( 0     c  ).

The product rule for d says exactly that this is an action.
After tensoring with M₁ the extension is x of §1.

Now let V=R₁⊗M₂, retaining its right R₁ action as well
as the two left actions. For E use the bimodule extension
just constructed tensored with M₂. For F use R₁⊗Y, where
0→M₂→Y→M₂→0 represents y.

The rows can still be split over the right R₁ since V is
free there. Thus the square gives an exact tensor functor
F₁ from R₁⊗D modules to R₁⊗R₂⊗D modules. It takes Z⊗S
to Z⊗M₂⊗S naturally in Z. In particular it preserves x,
and by the two readings it takes t to t+xy at M₁⊗S.

Remember two facts about the columns for the regular test.

* Column 0 is R₁⊗Y⊗P₀.
* Column 1 is an extension of V⊗P₁ by V⊗P₀ as a left
  module. Indeed after forgetting the right action, E splits.
  Use a section of p_E at the top and the image of i_F
  at the bottom for the submodule V⊗P₀. On the quotient
  the reverse arrow is an isomorphism.

## 5. The whole algebra and the self-extension test

Put A_i=R_i⊗D, A₀=R₁⊗R₂⊗D. Let F₁ be the exact functor
just constructed and F₂ the usual one inserting M₁. Both
are given by tensoring with bimodules B_i=F_i(A_i). Use

    Γ = ( A₁   0    0  )
        (  0  A₂    0  )
        ( B₁  B₂   A₀  ).

A module over Γ is precisely a triple with arrows from the
images of the first two entries to the last entry. Our C has
U_i=M_i⊗S at the ends and W=M₁⊗M₂⊗S in the middle. The arrows
are the natural identifications F_i U_i=W.

Let J_i put an entry into the diagram together with its forced
image under F_i and an identity arrow. Let J₀ put just the
middle entry. These are exact and preserve projectives, since
maps out are computed by looking at the corresponding entry.
We have a short exact sequence

    0 → J₀ W → J₁ U₁ ⊕ J₂ U₂ → C → 0.

In the middle it just takes the difference inclusion w↦(w,−w)
and the sum map. Applying Hom into C and its higher Ext groups
gives precisely the comparison of the two lists from §3 with
t now added. Each kernel counts in its own degree, each
cokernel one degree higher.

* At degree zero we are left with the common scalar.
* In every odd degree 2m+1 the images are x t^m and y t^m,
  a basis. Here x(t+xy)^m=x t^m since x²=0.
* In every even degree 2m>0 the images up to sign are
  t^m and (t+xy)^m. Their difference is m xy t^{m−1}, so
  again they form a basis.

Thus End_Γ(C)=k and Extⁱ_Γ(C,C)=0 for every i>0. The
calculation explains the path part of the topological proof.
It comes from allowing a period and changing its value by the
class the join missed.

## 6. The last check uses the other simple of the two-cycle

The short exact sequence of §5 gives two facts. First,

    Extⁱ_Γ(C,Γ)=0    for i≥3.

To see this, test its three induced terms against the three
projective blocks of Γ. From either end one tests U_i against
A_i, which is self-injective. From the middle one tests W
against A₀ and the two bimodules forming the bottom row.
In each bimodule, one R factor is regular and the other is
a copy of M_i or an extension of M_i by itself. The D factors
are injective projectives. These statements hold up to the
short filtration in §4. Tensoring resolutions and using §2
therefore gives zero above degree one. The long exact
sequence adds at most one degree.

The second fact is more precise. There is a projective
surjection P→C with

    Ext²_Γ(C,P)=0.

Indeed take projective covers Q_i→M_i and use

    P = J₁(Q₁⊗P₀) ⊕ J₂(Q₂⊗P₀).

It maps onto C at the ends and hence in the middle too,
since both arrows of C are identifications. Its middle
entry uses just P₀ in the D factor, by column 0 of the
square and the definition of F₂. And **Hom_D(S,P₀)=0**, since the socle
of P₀ is the other simple S₁. Higher Ext to P₀ vanishes
by injectivity. Thus the middle term of the test gives
zero in every degree. This proves the second fact.

Here is why these two facts suffice. We can replace P by
the projective cover, which is a direct summand. Map C into
its first two projective cover sequences.

* In 0→ΩC→P→C→0 we know Extⁱ(C,P)=0 for i≥2 and
  Extⁱ(C,C)=0 for i≥1. Thus Extⁱ(C,ΩC)=0 for i≥2.
* In 0→Ω²C→P'→ΩC→0 we know Extⁱ(C,P')=0 for i≥3.
  It follows that Extⁱ(C,Ω²C)=0 for i≥3.

Now shift two places in the first variable. For N=Ω²C this
gives both Extⁱ(N,N)=0 and Extⁱ(N,Γ)=0 for every i>0.

Finally, looking at the first end takes Γ-projectives to
A₁-projectives, as is clear from the first row of Γ. These
stay projective on restriction to D. But at that end C
restricts to a nonzero sum of copies of S, of infinite
projective dimension. Thus C has infinite projective
dimension and N cannot be projective. This finishes the
proof. [The two elementary tests](notes/2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#2-one-projective-surjection)

## 7. Which inputs work?

* **A self-injective algebra and a brick.** A brick here has
  endomorphism ring k. Suppose the Auslander–Reiten translate
  τ fixes a nonprojective brick M but different powers of
  the Nakayama functor ν put M at points with no stable maps
  between them. Stable maps are maps modulo those through
  projectives. Then Ω²M=ν⁻¹M up to isomorphism, and AR
  duality gives just one positive self-extension, in degree
  one. In characteristic zero even the derivation of §4 follows
  from the infinite orbit. [Why this input alone suffices](notes/2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#5-an-input-entirely-in-a-self-injective-category)
* **Hereditary examples.** On an acyclic orientation of a cycle
  put lines and nonzero maps everywhere. Vary one arrow.
  All the other arrows force a change of basis at every vertex
  to be the same, so the variation is genuine. Counting arrows
  and vertices gives one first extension. The two parallel
  arrows of the Kronecker quiver are the simplest case.
* **Trees.** Rescaling arrows on a tree can always be undone
  vertex by vertex. Instead use a Kronecker subcategory. For
  example on the four-leaf star leave one leaf aside. At the
  center put k² and use three different lines from the other
  leaves. An endomorphism preserving the three lines is scalar.
  The missing leaf now has two independent coordinates for its
  map into the center. Those are the two Kronecker arrows.
  [The exceptional-pair argument](notes/2026-12-25-121630-moving-the-kronecker-pair-inside-a-hereditary-algebra.md#3-where-the-exceptional-pair-comes-from-on-a-tree)
  makes this work on every non-Dynkin tree. It changes the
  square-zero ideal on the second side of the join, leaving
  the first side to supply the derivation. [Why the same
  elementary regular test still works](notes/2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#4-the-second-circle-on-a-non-dynkin-tree)
* **Algebras with relations.** Take a module of finite
  projective dimension d with scalar endomorphisms, one
  first self-extension and no higher ones. Suppose twisting
  by algebra automorphisms gives infinitely many isoclasses.
  In characteristic zero a [construction by differentiating](notes/2026-12-25-121258-a-brick-moved-by-algebra-automorphisms-gives-an-ordinary-construction-of-arc-witnesses.md)
  uses a twisted copy of the regular module in place of its
  dual. It gives a witness after 2d+1 syzygies. The regular
  test there takes more work.
* **Field restriction.** Characteristic zero suffices, including
  ℚ. In characteristic p even a motion through infinitely many
  points leaves (t+xy)ᵖ=tᵖ. The failure occurs at the last
  comparison as well as for additive motion. With a unit of
  infinite order use the comparison below.
  The [every-field construction](../representation-at-infinity/REALIZATION.md#what-is-proved-for-circles)
  has a different starting point.

### One twisted differential

Here is a direct way from §1 to §9, without using τ.
It works with any hereditary algebra C and k-linear exact
symmetry σ. A representation of the new algebra R consists
of a C-module Y and a map

    d : σY → Y       with       d σ(d)=0.

This is the familiar condition that a differential squares
to zero, with a twist at each step. For σ given by an
automorphism φ acting by precomposition, adjoin one element
u to C with u²=0 and c u=u φ(c). Its action is d.

Put Z at Y with d=0 and call this MZ. On taking n-th Ext
from MZ to MW, for n≥1 we get

    Hom_C(σⁿZ,W) ⊕ Ext¹_C(σ^{n−1}Z,W).

To see the two terms, freely adjoin the differential to
a module P, giving P⊕σP with the differential carrying
the first summand onto the second. Call this JP. There
is a resolution of MZ with terms JZ, JσZ, Jσ²Z, …,
each first summand filling the previous kernel. Resolve
each Z by its two projectives before doing this. The
resulting two rows together form a projective resolution.
Mapping into MW kills the maps from one time to the
preceding time, leaving precisely the two groups above.

On an arbitrary module U=(Y,d) put H=ker(σ⁻¹d)/im d.
With projective summands removed we have

    Ωⁿ U ≃ Ω M(σ^{n−1}H)      for n≥1.

Indeed a first syzygy has projective underlying C-module
by heredity. Its cycles and boundaries are also projective.
Splitting off the surjection onto the boundaries leaves
exactly a projective presentation of its homology. Taking
a syzygy changes that homology by σ, since the homology
of a projective is zero.

For the rest of the construction take Z=X, a moving
point of §1, or the brick obtained [below](#one-comparison-can-suffice).
Then M=MX has just one positive self-extension. Mapping
the resolution to JP leaves only the test into σP at
time zero. Thus Extⁱ(M,R)=0 for i>1. Testing M against
the projectives of its own resolution, the rows of §9
are exact. At time m the test is simply the long exact
sequence from X into the two-term presentation of
σ^{m+1}X, and both Hom and Ext¹ to that point are zero.

Now [delete a corner of the square](#delete-one-corner-of-a-square)
as in §9. Use Ω⁶ and Ω⁸ there in place of Ω⁵ and Ω⁷
since regular Ext is bounded by one. This completes the
recipe whenever X has a line at a vertex.

What if the symmetry acts only on a hereditary
subcategory? One can [complete the image of the regular
module to a tilting module](../representation-at-infinity/notes/2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md#4-how-to-expose-a-corner-in-any-hereditary-ambient-category).
In its opposite endomorphism algebra A the representation
category of C is visible at an idempotent e with eAe=C.
Use arbitrary A-modules Y and put the differential just
on eY. Use Ae⊗_C X with zero differential for MX. The
[calculation](../representation-at-infinity/notes/2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md)
still works, with the formula for arbitrary U now
valid from the third syzygy.

### What two syzygies can do on a whole hereditary category

Here is a more general explanation of the tree example. Let
C and H be hereditary algebras. Suppose we can place the
representations of C inside those of H by an exact embedding
j that preserves Hom and Ext¹. Take any exact symmetry σ of
C-mod, for instance a linear change of the Kronecker arrows.
Use k-linear functors throughout.

We want two syzygies to perform σ on **every** representation
placed inside H. There is no need for σ to act on all of H.
The following two operations suffice.

1. Add a sink with one arrow into it from each old vertex
   for a path algebra H. Call the result H⁺. Extend the old
   representations by zero there. Now no old representation
   maps nontrivially to a projective. On old projectives
   extended by induction, the sum of the new arrows from
   the underlying vector space to the sink is the identity.
2. Put P=j(C), the image of the regular module, and form
   Q=Ext¹(P,H⁺) over H⁺. This is the transpose of P, found
   from one projective presentation. Precomposition gives Q
   a left action of C. Add the square-zero ideal j(σQ) to
   H⁺. It already has a right action of H⁺ from the second
   argument of Ext¹.

Write R for the result and MZ for jZ with the ideal acting
by zero. Dualizing the projective presentation of P over H⁺
works because Hom(P,H⁺)=0. After tensoring back with jZ,
the two spaces at the ends of the resulting calculation
are Hom(P,jZ)=Z and Ext¹(P,jZ)=0. So when we lift the
projective presentation of jZ to R, its only new kernel is
j(σZ). This is precisely

    Ω² MZ ≃ M(σZ).

The [full calculation](../representation-at-infinity/notes/2026-12-25-135029-two-syzygies-on-a-hereditary-category-and-all-the-modules-they-give.md) gives more.
There is no positive Ext from MZ to R. For every m≥0,

    Ext^{2m}  (MZ,MW) = Hom_C(σ^m Z,W),
    Ext^{2m+1}(MZ,MW) = Ext¹_C(σ^m Z,W).

And every second syzygy over R, after removing projective
summands, is a direct sum of modules of the forms MZ and
Ω MW. The original hereditary category and σ therefore
tell us what can happen along **any** long resolution.

This R itself satisfies ARC. Indeed a nonzero Z with a
first self-extension retains it. If Z has none, its
Euler form on itself is dim End(Z)>0. Some power of σ
fixes all simple classes, so the same positive Euler
pairing forces maps from σ^m Z back to Z for infinitely
many m. One of these two obstructions always applies.

For Kronecker a point which never returns has just the
first self-extension. This already contradicts the
generalized conjecture asking for finite projective
dimension when both Ext lists vanish above a cutoff.
Section 9 explains the extra work to get past degree one
over a further algebra. On a tree the sink in step 1
lets us keep the line at the extending leaf in either
orientation.

### Reading the algebra as a complex

For C=H there is a short way to specify the new algebra.
An algebra can be described by saying what a representation
and a map of representations are. Put I(V)=Homₖ(C,V) with
(c f)(u)=f(uc). This is an injective C-module since a C-map
Y→I(V) is just a linear map Y→V, by evaluation at 1.

Take a C-module Y, a vector space V and two C-maps

    Y ——f→ I(V) ——g→ σ⁻¹Y.

Continue with σ⁻¹f to the right and σg to the left.
Require consecutive maps to compose to zero. A map of
representations uses a C-map on Y and a linear map b on V
acting by I(b). Requiring the latter is important. Arbitrary
maps of the injectives would give a different category.

The module MZ is the diagram with Y=Z and V=0. For any
diagram U calculate the two modules

    H⁰ = ker f / im(σg),         H¹ = ker g / im f.

The formula for all second syzygies becomes

    Ω²U ≃ M(σH⁰) ⊕ Ω M(σH¹)     up to projective summands.

In particular U has finite projective dimension exactly
when the displayed complex is exact. The [proof](../representation-at-infinity/notes/2026-12-25-145903-the-algebra-of-periodic-complexes-with-specified-injective-terms.md)
also explains what happens when we put in more injective terms.

### One comparison can suffice

Let C=kQ for a finite acyclic quiver. For simplicity take
a symmetry σ coming from a unipotent automorphism in
characteristic zero. This means its matrix on the algebra
has the form 1+D with D nilpotent. Alternatively multiply
each arrow by a chosen power of the same unit q of infinite
order, in any characteristic.

Find **any** nonzero representation Z with

    Hom(σZ,Z)=0       and       Ext¹(σZ,Z)=0.

Why is this enough? The equations for a map σⁿZ→Z have
coefficients polynomial in n in the first case, by the
binomial formula. In the second they are Laurent polynomials
in qⁿ. A maximal minor proving injectivity at n=1 stays
nonzero for all but finitely many n. The Euler form

    ⟨U,V⟩ = dim Hom(U,V) − dim Ext¹(U,V)

depends only on the dimension vectors. The symmetry fixes
them, so the Ext¹ test follows at every time the Hom test
succeeds.

Now close all the translates of Z under sums, kernels,
cokernels and extensions. For each pair U,V obtained this
way the same eventual vanishing holds from σⁿU to V. For
example if neither of two modules receives Hom or Ext¹
from X, the image of any map between them receives no Hom
by inclusion in the target and no Ext¹ by being a quotient
of the source. Here we use Ext²=0. The exact sequences give
the same for the kernel and cokernel. We can also argue in
the other variable. Thus every Euler pairing inside the
resulting category is zero.

Take simple objects **in this category**. They need not be
simple at the vertices of Q. Different simples have no Hom,
hence no Ext¹ either. Each has infinite orbit since a return
would contradict eventual vanishing. Each indecomposable is
therefore filtered by copies of just one such simple. Two
different translates of the indecomposable have no Hom or
Ext¹ between them, even at the first few times.

Over an algebraically closed field take one of the simples
as X. It has scalar endomorphisms, and the Euler equality
gives exactly one first extension. For Kronecker this is
what we do when we pass from a Jordan block to its point.
Over a general k one can still find a scalar X over k, by
choosing arrow matrices on which finitely many minors are
nonzero. [The proof](../representation-at-infinity/notes/2026-12-25-150237-recovering-the-moving-bricks-from-a-hereditary-category.md)
gives the finite tests also for other symmetries.

Consequently for this construction with C=kQ, **any**
failure of generalized ARC supplies the input for §9.
Indeed some nonzero cohomology module of the offending
diagram must have eventual vanishing. We can keep the
given symmetry. Section 9 changes the algebra.

### One moving brick over an algebra with relations

Here is an input in which one need not guess even the
orthogonality between different times. Take any algebra C,
a module X of finite projective dimension s with

    End(X)=k,      Ext¹(X,X)=k,      Extⁱ(X,X)=0 for i≥2,

and a single exact k-linear symmetry of C-mod giving
infinitely many different isoclasses of X. In every
characteristic these data suffice.

Why do the other times give zero? We can first take a
power fixing the simple classes. When the vector spaces
are fixed, changing bases accounts for all but **one**
direction of first-order change of the matrices. The one
direction left is counted by Ext¹(X,X). This means that
on the irreducible component containing X a proper closed
condition invariant under change of bases can meet just
finitely many different isoclasses of these scalar bricks.
We can take a further power preserving the component.

Having a map from X is such a condition. Indeed, if all
nearby modules received one, the scalar identity would
extend to invertible maps on a neighborhood, by solving
linear equations. Then the neighborhood and its translate
would be disjoint nonempty open subsets of one irreducible
component. Higher Ext in degree at least two is also a
proper closed condition for each of the finitely many
degrees involved. The Euler pairing now handles Ext¹.
Thus after [taking one sufficiently large step](notes/2026-12-25-141935-one-infinite-orbit-of-a-brick-suffices-in-every-characteristic.md),
the symmetry σ has

    Extⁱ_C(σ^m X,X)=0    for every i≥0 and every nonzero integer m.

To realize the motion use the same diagrams with s
injective terms,

    Y → I(V₁) → I(V₂) → ⋯ → I(V_s) → σ⁻¹Y.

Keep the same rule on maps and zero composites. Put X
at Y and zeros elsewhere to get M over this algebra R. The
[successive sink argument](../representation-at-infinity/notes/2026-12-25-141834-one-new-sink-per-syzygy-and-one-twist-at-the-end.md)
identifies each segment of the resolution of M. It has
s+1 places. For example, if s=2, the successive segments
give the three groups

    Hom_C(σ^m X,X),     Ext¹_C(σ^m X,X),     Ext²_C(σ^m X,X)

starting at degrees 0,3,6,… for m=0,1,2,… . Only the
first segment survives. In the reverse test, mapping M
into the projectives of its resolution, we compare X with
σ^{m+1}X. Even the first segment is exact. This is the
extra fact needed in §9. The recipe works on every module
of projective dimension at most s, even if the global
dimension of C is infinite.

## 8. Why the divided difference costs more

Keep the modules of §2, now multiplying the nonzero parameter
by q of infinite order at each step. Thus the points are
1,q,q²,… . Over a field of positive characteristic this
repairs the motion, but it does nothing about the coefficient
m in the change of period.

There is a reason we cannot just choose a cleverer middle
algebra in §5. Even if the two functors give different
middle modules with a map f between them, suppose we want
to keep the product y f x nonzero. To hit it in degree two
we must be able to write

    y f x = a f s + b r f,

where s,r are the two periods. The operation h↦y h x has
square zero, since x²=y²=0. It commutes with multiplying by
either period on the indicated side. So the operation
h↦a h s + b r h also has square zero on f. Taking its p-th
power gives a dependence between the two p-th powers being
compared. In characteristic zero the same reasoning
[forces the comparison of §5 up to rescaling](notes/2026-12-25-124708-a-nonzero-mixed-product-forces-the-change-of-period.md#2-the-forced-comparison).
This explains the precise role of the mixed product.

### Two evaluations work with an infinite-order unit

One can still compare powers in positive characteristic if
one first takes the join in §3. Its only two classes are 1
and c of degree three. A map to an injective at a vertex
where the join has a line sees only the scalar. Requiring
composition with this map to vanish leaves just c.

Pair c with two copies of the resolution of a simple on a
cycle of length five with all paths of length two zero.
Scale the return arrow by q in one copy and require the
constants to agree. The two readings of the m-th power of
the period then give

    (1,1)            and            (1,q^m).

Their determinant q^m−1 is nonzero for every m>0. The
[construction by two evaluations](notes/2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md)
makes both requirements into diagrams of modules and checks
the projectives. It also works with much more general
resolutions in place of the cycle. There is a
[two-twist version](notes/2026-12-25-122552-the-divided-difference-on-ordinary-modules-from-two-circles.md)
using [stable endomorphisms](notes/2026-12-25-123429-a-stable-brick-with-one-positive-extension-suffices-for-two-twists.md)
and one lift. For the moving point we can avoid the
comparison of powers altogether.

## 9. Can we finish without any more powers?

Yes. Start with the two arrows of §1 and a unit q of
infinite multiplicative order. Use the points 1,q,q²,…
and the automorphism sending b to qb. The calculation
of §§1–2 needs only that the points be distinct. After
choosing the motion, we finish with **one two-by-two
matrix of determinant one**.

### The same two arrows take care of maps to projectives

Use R from §2, with b now sent to qb. Put M=M₁, where 1 is
the initial parameter. Its preceding point is M_{1/q}.
Resolve M as in §2, using a pair of projectives at every
s=1,q,q²,… . Apply Hom_R(M,−) to the projectives, stopping
at the projective cover, with no copy of M at the end.

Every map M→R takes values in the dual ideal. Indeed that
ideal kills M, and it kills precisely itself in R. Untwisting
the left action on the dual therefore gives

    Hom_R(M,R) = Hom_A(X_{1/q},A*) = (X_{1/q})*

as right modules. In each pair the map

    Hom_R(M,R e₂) → Hom_R(M,R e₁)

is dual to b−s a on X_{1/q}. It is multiplication by
1/q−s between two lines, hence invertible. Between pairs
the differential uses the dual ideal and induces zero.
So the whole row of Hom spaces is exact. The same argument
for 0,1,2,… in characteristic zero uses the preceding
point −1.

This exactness is the extra fact we need in order to take
syzygies safely. The first four positions will suffice.
All the rows obtained using higher Ext instead of Hom are
already zero since R is self-injective.

### Delete one corner of a square

We want the join calculation of §3 in a form that lets
us switch the class of degree three on and off. Adjoin
a sink v to R using M. This means taking

    B = ( R   0 )
        ( M*  k ).

A representation consists of an R-module Y, a vector
space W at v and a map M*⊗_R Y→W. Equivalently it is a
map Y→M⊗ₖ W, by ordinary duality. Let L be the injective
at v, given by the identity M→M. Let S be the simple
projective there, given by 0→M. There is an exact sequence

    0 → S → L → (M→0) → 0.

Write [D,E] for the list of all Ext groups including Hom.
The list [L,L] consists of the scalar only. The list
[L,(M→0)] is [M,M] since restriction to R takes projectives
to projectives. The sequence thus gives **one line in
degree two** for [L,S].

Now take B⊗B, the square. Write T=L⊗L. Let π set the
space at the double sink (v,v) to zero. Since it is a
sink this is an exact quotient operation, and

    0 → S⊗S → T → πT → 0.

We have [T,T]=k and [T,S⊗S] is a single line in degree
four by tensoring. Thus

    [T,πT] = k·1 ⊕ k·c,       |c|=3.

This is another realization of the join. The three
remaining entries are M⊗M, M, M. The two arrows point
out of M⊗M and correspond to the identity maps after
the same duality as above.

### Read the third copy in two ways

Fix a vertex e with eM=k. For any R-module Y compare

    Y ↦ Y,               Y ↦ M⊗ₖ eY.

Both take M to M. The first keeps x. The second kills x
since short exact sequences of vector spaces split. We
want one common identity and both copies of x.

Here is how to impose that agreement. Write I=(eR)* for
the injective at e. Evaluation gives a map u_Y:Y→I⊗eY,
sending y to the function t↦ty on eR. In the category
of arrows of R-modules form

    i(Y) = (Y → 0),
    Ψ(Y) = (Y ⊕ (M⊗ₖ eY) → I⊗ₖ eY),      arrow (u_Y,−u_M⊗1).

Let W be the list of all Ext groups from i(M) to Ψ(M).
A map must land in the kernel of the difference, so it
is a scalar times the diagonal. In positive degrees the
target I is injective. The two copies of x survive
independently. This follows by the same kernel and
cokernel rule as in §3, now for one arrow.

Acting on the diagonal by x on the two sides gives
(x,x) and (x,0). This will be the **entire** calculation
in positive degrees.

### One arrow over one algebra

Let H be the algebra of arrows of R-modules. On it use
the exact functor ρ which sends Y→Z to Ψ(Y), forgetting
the old target and arrow. Put

    D=B⊗B⊗H,        N=T⊗i(M),        F=π⊗ρ.

In words, F deletes the double sink in the first two
factors and makes the two readings in the last. It acts
on any D-module by retaining the commuting actions on
the other factors. The two lists we need are

    [N,N]    = k·1 ⊕ k·x,
    [N,F(N)] = W ⊕ c W.
    degrees    0,1   3,4

Our final algebra Γ has D at both vertices and one arrow
of the form F(Y)→Z, explicitly

    Γ = (   D     0 )
        ( F(D)    D ).

The right action on F(D) is obtained by applying F to
right multiplications. We build one such arrow. Take

    V=Ω⁵N,              U=Ω⁷N.

The difference of two places moves the line in degree
three down to degree one. The common five places put
both modules past the bounds for maps to projectives.
There is then just one line of extensions

    0 → F(V) → Z → U → 0.

Take any nonsplit one. **The inclusion F(V)→Z, with
source entry V, is the ARC witness.**

### Why this works

For an inclusion the two ends of its exact sequence
give the whole test for self-extensions. On one side
act by self-extensions of the cokernel U. On the other
act by self-extensions of V after applying F. Compare
the actions on the class of the sequence. The
[exact sequence for one arrow](notes/2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md#1-when-does-a-single-inclusion-suffice)
says we need surjectivity at degree zero and invertibility
above zero. Here the only part of the second list in use
is c W. On the original classes the comparison is

    degree 0        (a,b) ↦ a−b,
    degree 1        (a,b) ↦ (a−b,a),
    degree ≥2       0 → 0.

The second line is exactly the diagonal and the first
axis from the two readings. Its determinant is one.

The point needing care is the claim about taking
syzygies. Let P be the projective resolution of N.
Along with the usual dimension shift in the first
argument, we have to splice projective sequences in
the second, sometimes after applying F. Going back
through such a sequence, the obstruction to lifting an
extension is a cycle in one of two rows

    ⋯ → Extⁱ(N,P₁)    → Extⁱ(N,P₀)    → 0,
    ⋯ → Extⁱ(N,F(P₁)) → Extⁱ(N,F(P₀)) → 0.

If it is a boundary, one can change the preceding lift
and kill that obstruction. This is the [splicing lemma](notes/2026-12-25-135610-an-exact-row-of-maps-replaces-the-extra-copies-of-the-algebra.md#2-the-elementary-shifting-lemma).
For the first row the i(M) factor supplies exactness by
the calculation at the start of §9. For the second, π
leaves at least one old position of the square. That
position supplies the same exactness. This is where
we use the deletion a second time. The [proof for the
square](notes/2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md#3-deleting-a-corner-of-a-product)
gives the precise filtration of these rows.

This proves that the mixed groups have shifted as
claimed and that the two diagonal lists can only lose
classes. Their two independent images show that neither
class in degree one was lost. The regular test just asks
for positive Ext from V to D and from U to D and F(D)
to vanish. The bounds for N are at most five by the
[same calculation](notes/2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md#4-the-inclusion-from-three-copies-of-m).
Finally evaluation at the source preserves projectives.
There we see V, still of infinite projective dimension
by restriction of N to R. This proves nonprojectivity.

The [same row calculation in a hereditary subcategory](notes/2026-12-25-135610-an-exact-row-of-maps-replaces-the-extra-copies-of-the-algebra.md#kronecker-and-the-hereditary-construction)
works for the trees of §7. A [version using two different
ends](notes/2026-12-25-135610-an-exact-row-of-maps-replaces-the-extra-copies-of-the-algebra.md#3-the-construction) gives a
slightly weaker input test. A [different construction](notes/2026-12-25-131557-the-last-comparison-from-one-marked-sphere-over-any-field.md)
also computes the maps modulo bounded complexes of projectives.

### What matters about the square?

Any number of factors can be used. Declare which sets of
sink positions to keep by giving a simplicial complex K.
For the square, K is the two endpoints of an interval.
In general one keeps exactly the blocks whose sink
positions form a face of K. All lower classes of [T,πT]
are harmless as long as the last one is a line and the
degree just before it is empty. After enough syzygies
these two conditions are also necessary for this
inclusion construction. [Every triangulation of a sphere
works](notes/2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md#5-which-faces-of-a-product-may-we-keep).
For example a polygon with m vertices has last degree
m+2. We use that degree to choose the difference of
the two syzygy indices.

What if there is no line at a vertex? For a module M with
a single first extension as here, take the determinant of
its underlying vector space. This gives a line over every
field. To keep the right extension groups, one has to change
the algebra too. The [divided power argument](notes/2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md)
proves that the construction still works. In particular
over a self-injective R it suffices to have a brick M with
one first extension, no higher self-Ext and

    Tor_i^R(Hom_R(M,R),M) = 0       for i=0,1,2.

Here Tor₀ means ordinary tensor product. The tests in degrees
one and two only involve the start of a projective resolution.
This last criterion is useful when looking for inputs.
There is no need for divided powers in the examples above.

The last matrix works over a finite field too. The first step
still needs a supply of modules. Over a finite field the
Kronecker parameter eventually repeats, so this does not
give another finite-field example from that parameter.

## 10. Starting from a graded self-injective algebra

Let Λ be any finite-dimensional nonnegatively graded
self-injective algebra with Λ₀=k and Λ≠k. Choose a scalar
q of infinite multiplicative order. In characteristic zero
one can always take q=2. We explain how to get the module
M of §9 with one change in its regular Ext. We can have
Ext¹(M,R)≠0, so we take one more syzygy at each end.

Take the residue field S=Λ/Λ_{>0}. Let σ twist a module
by scaling the action of every element of degree r by q^r.
Consider the algebra R whose representations are two
Λ-modules Y,V with two maps

    Y → V,        σY → V.

Use M with S at both positions and both maps the identity.
This is the Kronecker diagram again, with the grading
acting on one arrow. The same two-arrow calculation as
in §1 now compares self-extensions of S by

    (a,b) ↦ (a−b, σa−b).

Take a graded minimal projective resolution P of S and
look at maps in the two directions.

* **From P to S.** A generator in P_j has degree r≥j,
  since each minimal differential has entries in the
  radical. On classes read off that generator, σ acts
  by q^r. Thus the displayed comparison is invertible
  in every positive degree. In degree zero its kernel
  and cokernel are both lines. This gives exactly the
  identity of M and a first self-extension.
* **From S to P.** Every map S→Λ lands in the socle,
  in strictly positive degrees, and generating degrees
  in P are nonnegative. Thus every image again has
  positive degree. On this side even degree zero of the
  resolution has no exceptions.

For the second calculation, put a copy of P at the source
with its two forced images, and resolve the relation
between the arrows by P at the target. All Λ-projectives
are injective, so testing the resulting projectives from
M leaves only the row of Ext¹. In that row the relation
compares two copies of Hom_Λ(S,P) by multiplication by
1−q^r on the part with image in degree r. By the second
observation this comparison is invertible in every position.
[The two computations](notes/2026-12-25-135610-an-exact-row-of-maps-replaces-the-extra-copies-of-the-algebra.md#graded-self-injective-algebras)
prove the required exactness. With the regular bound now
one, the last extension in §9 becomes

    V=Ω⁶N,         U=Ω⁸N,          0 → F(V) → Z → U → 0.

Again any nonsplit extension works. The degree difference
is still two, so the final matrix is unchanged.

There is a particularly direct hereditary version. Take the
path algebra B of any finite acyclic quiver and Λ=B⊕B*,
the usual trivial extension with the dual ideal in degree
one. Here Λ₀=B. Instead of the residue field take any
exceptional representation S with a line at a vertex.
Exceptional means End(S)=k and Extⁱ(S,S)=0 for i>0. A
projective at any vertex works. In the calculation the only
new issue is that some generators can stay in degree zero.
Those compute exactly Ext over B, so exceptionality handles
them. The grading supplies the motion even on Dynkin quivers.
The construction by a Kronecker pair in §7 uses the motion
of representations of the original quiver itself.
