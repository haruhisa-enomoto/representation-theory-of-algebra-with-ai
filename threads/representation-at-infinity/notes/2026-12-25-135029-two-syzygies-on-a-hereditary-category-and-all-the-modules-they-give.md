# Two syzygies on a hereditary category and all the modules they give

Date: 2026-12-25T13:50:29+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Take a finite-dimensional hereditary k-algebra C, any exact
k-linear autoequivalence σ of C-mod and an exact fully faithful
k-linear embedding

    j : C-mod → H-mod

with extension-closed image in another finite-dimensional
hereditary algebra H. The identity embedding is allowed.
Use finite left modules over an arbitrary field.

We construct an ordinary algebra R and an exact functor M
into R-mod. The algebra uses one new sink and one square-zero
ideal. For all C-modules Z,W and m≥0 we have

    Ω² M(Z) ≃ M(σ Z),
    Ext^{2m}_R(MZ,MW)   ≃ Hom_C(σ^m Z,W),
    Ext^{2m+1}_R(MZ,MW) ≃ Ext¹_C(σ^m Z,W),
    Extⁱ_R(MZ,R)=0        for i>0.                                       (1)

The module MZ is just jZ, with the sink zero and the ideal
acting by zero. We take syzygies on minimal resolutions. No extension
of σ to H is needed.

**This describes all high syzygies.** Both regular injective
dimensions of R are at most two. Put G=M(C). For an R-module U
read the following two C-modules, where the underline means
maps modulo projectives.

    F₀ U = Hom̲_R(G,U),             F₁ U = Ext¹_R(G,U).

The left C actions come from the right C action on G. Up to
projective summands we have

    Ω² U ≃ M(σ F₀ U) ⊕ Ω M(σ F₁ U).                                    (2)

In particular every further pair of syzygies acts just by σ
on both entries. The intermediate algebra R **satisfies ARC**.
It violates generalized ARC precisely when there is a nonzero
C-module Z with both Hom and Ext¹ from σ^m Z to Z zero for
all sufficiently large m. When this occurs there is already
a violation at cutoff one after replacing σ by a suitable
positive power in the recipe. Section 5 explains the
Kronecker case and the passage to a violation of ARC on a
further algebra.

The proof works also for gl.dim H≤g with g≥1, provided
pd_H jZ≤1 for every Z. Then the bounds on regular injective
dimensions are g+1 and (2) holds after applying Ω^{g−1}
to both sides. The hereditary case is sufficient for the
quiver applications.

## 1. One extra sink removes the orientation issue

Replace H by the triangular algebra

    H⁺ = ( H   0 )
         ( H   k ).

The new row is the right regular H-module. An H⁺-module is
a map from the underlying vector space of an H-module to a
vector space. On a path algebra this adds a sink and one arrow
to it from every old vertex. Put old modules at the old
vertices with zero at the new sink. This preserves Hom and
Ext¹ by extension closure. It makes **all** maps from old
modules into the regular module zero. Indeed on every old
projective induced to H⁺ the defining map is an identity.

For an old Y there is an exact sequence from the new
projectives (0,Y) into the induction (Y,Y,1) with quotient
(Y,0). Induction is exact and preserves projectives. Thus
the new projective dimension is at most max(1,pd_H Y).
Every module is an extension of an old module by copies of
the new projective simple, giving the asserted global bound.

From now on write H for H⁺, j for this extended embedding.
If Hom_H(jZ,H)=0 for all Z from the start the sink is
unnecessary. We use only

    Hom_H(jZ,H)=0,           pd_H jZ≤1,             gl.dim H≤g.            (3)

The first two assertions put every jZ in the same position
for the transpose. In particular a Kronecker pair inside a
tree can be used unchanged regardless of the orientations
at the extending leaf.

## 2. The transpose of the embedded regular module

Put

    P=j(C),        Q=Ext¹_H(P,H),        N=P⊗_C σQ,       R=H⋉N.

Thus N²=0. The right C action on P is obtained by applying
j to right multiplications, giving Q a left C action. Its
right H action passes through σ by functoriality. We have
j=P⊗_C− by applying both functors to free presentations.
In particular P is right projective. Exact k-linear functors
here commute with tensor products over another algebra acting
on the right, by the same presentation argument.

This is the ideal of the [transpose calculation for a
Kronecker pair](../../auslander-reiten-counterexample/notes/2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#4-the-second-circle-on-a-non-dynkin-tree).
We give details to explain why it controls the whole
category. For any H-module Y there are natural isomorphisms

    Q⊗_H Y = Ext¹_H(P,Y),         Tor₁^H(Q,Y)=Hom_H(P,Y).

Indeed a projective presentation of P dualizes over H to a
projective resolution of Q by (3). Tensoring with Y gives
the two Hom terms of that presentation. All identifications
respect the C action by naturality. For Y=jZ this gives

    N⊗_H jZ=0,                    Tor₁^H(N,jZ)=j(σZ),                   (4)

by full faithfulness on Hom and Ext¹. On a minimal presentation
K₁→K₀ of jZ, applying R⊗_H− to the projectives now gives

    0 → M(σZ) → R⊗_H K₁ → R⊗_H K₀ → MZ → 0.                            (5)

The new kernel lies inside N⊗_H K₁ by the injectivity on
the H parts. Thus it is killed by N. It lies in the radical
and the middle map is radical, proving minimality. Maps to
MW kill the new kernel, so the Ext¹ calculation from (5)
is the one over H. Higher groups follow by dimension shifting,
including the even groups since the maps from R⊗_H K₁ to MW
all restrict to zero. This proves the first three formulas
of (1). The syzygy identification is natural modulo maps
through projectives by (4) and lifting to presentations.

For the regular calculation we have a natural isomorphism

    Ext¹_H(jZ,H) ≃ Hom_C(Z,Q),                  Q injective over C.       (6)

Apply Hom_H(−,H) to the image of a projective presentation
of Z over C. By (3) the only row is Ext¹. On C-projectives
this row is Hom_C(−,Q) by additivity from C. Hence (6) with
Ext¹_C(Z,Q)=0. The map in (6) is pullback along all maps
P→jZ. It follows in particular that Ext¹_H(jZ,N)=0 by
extension closure and injectivity of σQ.

Applying Hom_R(−,R) to the projectives of (5) and testing
restriction to the kernel now gives

    0 → Ext¹_R(MZ,R) → Ext¹_H(jZ,H)
      → Hom_H(jσZ,N) → Ext²_R(MZ,R) → 0.

Indeed the second term after the initial zero uses
Ext¹_H(jZ,H⊕N)=Ext¹_H(jZ,H), and any map from M(σZ) to
R lands in N by (3). The middle map is (6) followed by
jσ, hence is invertible. Explicitly a representative
K₁→H restricts after tensor with N to Tor₁^H(N,jZ)→N.
Before applying jσ this sends a map P→jZ to the pullback
of the represented class. Lift the map to projective
presentations and compose on the first syzygies to see
both descriptions. This proves the last assertion of (1)
by iteration.

The sequences (5) at every integer time splice into a
doubly infinite exact sequence of projectives that remains
exact after Hom into R. This is a complete resolution.
In particular MZ is Gorenstein-projective. No nonzero
map MZ→MW factors through projectives, since all maps
from MZ to R land in N.

## 3. Two functors detect all high syzygies

On the left N is M(σQ), hence Gorenstein-projective.
On the right it is a summand of a finite sum of copies
of Q. Indeed P is right C-projective, and σ is tensor
with the bimodule σ(C), also projective on the input
side. As right R-modules we have

    Hom_R(G,R)=Hom_H(P,N)=σQ,

using the right H action and zero action by N. This is
Gorenstein-projective by dualizing a complete resolution.
The right modules σQ and Q generate the same additive
closure, since the inverse equivalence likewise has a
right projective bimodule. Thus N on either side has
zero positive Ext to the regular module. For this last
assertion only closure under sums and summands of the
vanishing is needed.

For an H-projective D inflated to R use

    0 → N⊗_H D → R⊗_H D → D → 0.

The analogous sequence works on the right. Hence the
regular Ext of D vanishes above one. Resolving over H
shows that all inflated modules have regular Ext zero
above g+1. Every R-module is an extension of two inflated
modules, using the submodule given by the ideal. We get
both bounds on injective dimension. In particular all
finite injectives have projective dimension at most g+1
on either side by k-duality.

If U has finite projective dimension, then F₀ U and F₁ U
vanish. Indeed positive Ext from G vanishes by (1) and a
finite resolution of U. Every map G→U lifts to the
projective cover by the same argument with its kernel.

Conversely we will use the following stronger detection.

    Extⁱ_R(G,U)=0 for i≫0      ⇒      pd_R U<∞.                          (7)

Any MZ has a length-one resolution by summands of sums
of G, by heredity of C and exactness of M. Thus Ext into
U vanishes in high degree from all MZ, uniformly. The
same holds from inflated H-projectives by the sequence
above, since the left ideal N is of this form. Resolve
over H and filter by N to get the same conclusion from
every R-module with a uniform bound. Thus U has finite
injective dimension, so also finite projective dimension
by the bound for injectives. The latter is at most g+1
by testing the last minimal projective against R.

### Lifting the two components

For a C-projective D, additivity from C gives

    Hom̲_R(MD,U)=Hom_C(D,F₀ U),
    Ext¹_R(MD,U)=Hom_C(D,F₁ U).

These formulas and (5) show that a map inducing an
isomorphism on both components induces isomorphisms
on all positive Ext from G. In even degree 2m>0 one
uses stable Hom from M(σ^m C). Indeed dimension shifting
identifies this Ext with maps out of the syzygy modulo
maps extending to the preceding projective. These are
exactly the projective factorizations by positive regular
vanishing on the preceding syzygy.

For general Z we still have surjections

    Hom̲_R(MZ,U) → Hom_C(Z,F₀ U),
    Hom̲_R(Ω MZ,U) → Hom_C(Z,F₁ U).                                      (8)

To see the first one, take 0→D₁→D₀→Z→0 over C with
projective terms. Lift the given map precomposed with
D₀→Z to a map MD₀→U. Its restriction to MD₁ factors
through a projective. The factorization extends to MD₀
because Ext¹_R(MZ,projective)=0. Subtract it and
descend to MZ. For the second assertion the left side
is Ext¹_R(MZ,U). Use the ordinary long exact sequence
on MD₁→MD₀→MZ. Its image in Ext¹_R(MD₀,U) is exactly
the required kernel.

We have

    F(MZ)=(Z,0),            F(Ω MZ)=(0,Z),           F=(F₀,F₁).

For the first pair use full faithfulness, the vanishing
of projective factorizations and Ext¹_C(C,Z)=0. For
the second, Ext¹_R(G,Ω MZ) is stable Hom from G to MZ.
Stable Hom from G to Ω MZ equals Ext²_R(M(σ⁻¹ C),Ω MZ)
by (5), hence Ext¹_C(σ⁻¹ C,Z)=0. Under these formulas
(8) is induced by F, by naturality of the connecting
maps for projective cover sequences.

### All the objects

For any U use (8) to lift the two identities to a map

    M(F₀ U) ⊕ Ω M(F₁ U) → U.

Add an R-projective to make it surjective. The kernel
has finite projective dimension by the long exact
sequence and (7), since the map induces isomorphisms
on all positive Ext from G. If Ext^{>0}_R(U,R)=0,
the surjection splits since the kernel has finite
projective dimension. The kernel then also has zero
positive regular Ext, so is projective by minimality.
Consequently in this case

    U ≃ M(F₀ U) ⊕ Ω M(F₁ U)              modulo projectives.             (9)

This describes in particular every (g+1)-st syzygy.
We record the action of Ω on the pair even for arbitrary
U. The projective cover sequence and (5) give

    F₁(Ω U)=F₀ U,                  F₀(Ω U)=σ F₁ U.

For the latter equality use
Ext²_R(M(σ⁻¹ C),Ω U)=Ext¹_R(M(σ⁻¹ C),U), just as above.
The C action is the one on Hom_C(σ⁻¹ C,F₁ U) induced by
σ⁻¹ on right multiplications. This is the module σ F₁ U.
Thus F(Ω² U)=σ F(U) componentwise. Formula (9) proves
(2) and its version with further syzygies.

The maps are also determined up to a simple ambiguity.
On the stable category of modules with zero positive
regular Ext the functor F is full, and the ideal of
maps it kills has square zero. Between the first types
in (9) stable Hom is ordinary Hom over C. Between the
second types it is again ordinary Hom, since applying
Ω is fully faithful on these stable maps. Indeed one can
compute maps Ω MZ→Ω MW modulo projectives as
Ext¹_R(MZ,Ω MW)=Hom̲_R(MZ,MW). Between unlike types
one gets

    Hom̲_R(Ω MZ,MW)=Ext¹_C(Z,W),
    Hom̲_R(MZ,Ω MW)=Ext¹_C(σ⁻¹ Z,W).

These follow from (5) as before. Thus F kills exactly
the off-diagonal entries in (9), and products of two
such maps vanish since they are diagonal and killed by
F. In particular the two rows of indecomposables are
disjoint and indexed without repetitions by those of C.
Here and throughout one discards projective summands.
For example, an indecomposable MZ cannot split stably
since its endomorphism ring is local. The same holds
for its syzygy.

## 4. Why the intermediate algebra satisfies ARC

If U has zero positive regular Ext and is nonprojective,
(9) has a nonzero term from Z≠0 in at least one row.
In either row its positive self-Ext is given by (1).
Indeed shifting both arguments by Ω preserves positive
Ext when the first has zero positive regular Ext. The
same vanishing ensures that projective summands have
no effect here.

If Ext¹_C(Z,Z) is nonzero, the first degree already
prevents a counterexample. Otherwise the Euler form gives

    ⟨Z,Z⟩ = dim Hom_C(Z,Z) > 0.

An exact equivalence permutes the finitely many simples.
Some positive power acts trivially on the group of
composition multiplicities. Thus for every positive
multiple m of the permutation order we have

    dim Hom_C(σ^m Z,Z) ≥ ⟨σ^m Z,Z⟩ = ⟨Z,Z⟩ > 0.

This gives nonzero self-Ext in infinitely many even
degrees. The Euler form here is dim Hom minus dim Ext¹,
additive by heredity, with no splitting hypothesis on k.
This proves ARC.

If U has infinite projective dimension, take its
(g+1)-st syzygy. Its self-Ext agrees with that of U in
sufficiently high degrees, by the regular bound and
dimension shifting in both variables. Formula (9) now
shows that eventual vanishing requires the two eventual
vanishings of the statement for some Z≠0. Conversely
(1) makes MZ a module of infinite projective dimension
with bounded self-Ext and zero positive regular Ext
as soon as we have such a Z. Replacing σ by a power
beyond the exceptional initial range puts all nonzero
positive self-Ext at degree one. In particular

    dim Ext¹_C(Z,Z)=dim End_C(Z)

by the same Euler calculation on large multiples.
This explains the appearance of one first extension
for a brick.

## 5. The Kronecker input

Use C the path algebra of a,b:1→2. Write X_s for the
representation on two lines with arrow values (1,s)
and also allow X_∞ with values (0,1). A linear change of
arrows gives a projective transformation of these
points. Distinct points have no Hom or Ext¹, and each
point has the scalar and a first self-extension, by
the two scalar equations or the Euler formula.

Here is a converse. In either row of (9) an indecomposable
with stable endomorphism ring k and bounded self-Ext
comes from one of these points with infinite σ-orbit.
Indeed the Euler calculation gives dimension vector (t,t)
since its square is zero, and the two arrow matrices A,B
have only scalar endomorphisms as a representation. We verify t=1 without
using a classification of matrix pencils.

If A+zB is invertible over k(z), identify the two spaces
by this isomorphism over k(z). The endomorphism space is
the centralizer of a single matrix, of dimension greater
than one for t>1. For a nonscalar matrix use it and the
identity, and for a scalar matrix use all matrices.
The scalar endomorphism calculation persists under
extension of the field by linear equations.

Otherwise take a nonzero polynomial kernel vector with
nonzero constant term. Its coefficients span a space U
with BU⊂AU and dim AU<dim U, by comparing coefficients.
Write p=dim U and q=dim AU. From the quotient by the
subrepresentation (U,AU) to that subrepresentation the
Euler pairing is

    (t−p)(p−2q)+(t−q)q = (p−q)(t−p+q).

This is positive unless p=t and q=0, which would make
both arrows zero. A nonzero map from the quotient to
the subrepresentation gives a nonzero square-zero
endomorphism, impossible. Two zero arrows also contradict
scalar endomorphisms. This proves t=1. A return to the
point gives infinitely many even self-extensions by (1),
while no return gives exactly the desired vanishing.

For the autoequivalence induced by a linear change of
arrows, generalized ARC thus fails exactly when the
projective transformation has infinite order. Indeed
finite order gives a returning power on **all** modules,
since a scalar change of both arrows is inner. For infinite
order there is a k-point with infinite orbit. Over a
splitting field a nonscalar diagonalizable transformation
of infinite order has eigenvalue ratio of infinite order.
A nondiagonalizable one of infinite order is a translation
in characteristic zero. In either case the only periodic
points are fixed, at most two. The projective line over
k has more points than that. In particular use s↦s+1
at zero in characteristic zero or s↦qs at one for q of
infinite order.

### The input from a tree

Use the [extending-leaf construction](../../auslander-reiten-counterexample/notes/2026-12-25-121630-moving-the-kronecker-pair-inside-a-hereditary-algebra.md#3-where-the-exceptional-pair-comes-from-on-a-tree)
through the first embedding, stopping before the full
turn of reflections in the ambient quiver. On a full
affine subtree choose a leaf p where the null vector
has entry one. It has entry two at the neighbor v.
On the remaining Dynkin tree take the exceptional
representation B of the remaining dimensions. After
a choice of basis at v, insert the two Kronecker
matrices as the two components of the map along the
edge at p. Put one vector space at p and B tensored
with the other space on the rest. Use a column for
p a source and a row for p a sink.

This embedding is fully faithful since End B=k.
Extensions split away from the leaf since Ext¹(B,B)=0,
so the image is extension closed. Section 1 makes (3)
automatic in both orientations. The original line at
the leaf is retained in either case. This gives (1)
and (2) over the square-zero extension of the enlarged
ambient algebra. No automorphism of the original quiver
is required.

For clarity this applies to any connected non-Dynkin
tree with simple edges. For a chordless undirected cycle
with simple edges use any source on the cycle in place
of p, and the thin representation with identity arrows
on the remaining path in place of B. The two edges
give the two components. A full pair with two parallel
arrows works directly. If the given quiver has a bundle
of three or more parallel arrows one may first quotient
the path algebra by all but two arrows of that bundle.
This last option uses the resulting hereditary quotient.
Choosing just two arrows of a larger bundle need not
preserve Ext¹ inside the original category.

### From generalized ARC to ARC over a new algebra

In any such embedding with a line on the moving point,
use three copies of H in (3), the corresponding three
copies of C and the autoequivalence

    (Z₀,Z₁,Z₂) ↦ (σ Z₂,Z₀,Z₁).

Then two syzygies advance one place. Apply (1) to the
point in place zero. Its only positive self-extension
is in degree one. Projectives in positions zero through
three in (5) are generated at places zero and one.
Every map from the initial point to a projective lands
in the square-zero ideal. But the ideal part of each
of those projectives lies at place one or two, by
the displayed permutation. Hence Hom to all four is
zero. The line remains, so [the ordinary construction
using the gap](../../auslander-reiten-counterexample/notes/2026-12-25-133905-a-gap-below-the-last-extension-suffices.md#5-one-module-suffices)
gives a violation of ARC by Ω⁴Z on its output algebra.
This separates the hereditary calculation producing
the input from the further operation needed to remove
the remaining class in degree one.

## Related results

The argument above uses ordinary projective presentations
and Hom and Ext. Two relevant comparisons are as follows.

* Ringel and Zhang, [Representations of quivers over the
  algebra of dual numbers](https://arxiv.org/abs/1112.1924v2),
  arxiv-source.tex lines 107–115 and 192–197, use one
  homology functor to classify the stable indecomposables
  for the dual numbers over a path algebra. Their orbit
  is by a single shift. Here two functors suffice, with
  an arbitrary exact twist after two syzygies.
* Minamoto and Yamaura, [On finitely graded Iwanaga–Gorenstein
  algebras and the stable categories of their (graded)
  Cohen–Macaulay modules](https://arxiv.org/abs/1812.03746v2),
  arxiv-source.tex lines 1061–1078 and 1185–1202, give
  a general criterion for the Gorenstein property of
  trivial extensions over algebras of finite global
  dimension and describe the graded stable category by
  an admissible subcategory. See also the [graded comparison
  in the boundedness thread](../../boundedness-counterexample/notes/2026-12-03-102544-graded-euler-pairings-and-arc-in-one-degree.md#1-attribution-and-sharper-numbers).
  In the present case derived tensor with N is
  jσ RHom_H(P,−)[1] by (3). It acts by a shifted
  equivalence on the derived image and vanishes on its
  right perpendicular. The formulas above classify
  ungraded high syzygies explicitly.

These comparisons are for context. We make no claim
of priority.
