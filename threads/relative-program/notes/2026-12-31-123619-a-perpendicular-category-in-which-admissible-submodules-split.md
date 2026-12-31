# Finding a perpendicular category in which all admissible submodules split

Date: 2026-12-31T12:36:19+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a basic finite-dimensional hereditary algebra over an
algebraically closed field k. Work with finite right modules. Given
a sincere W, put

    V = {M | Hom(M,W)=0},       X = {Y | Ext¹(W,Y)=0}.

Write H^⊥ for simultaneous vanishing of Hom(H,−) and Ext¹(H,−).
Use [−] for composition vectors, n for the number of simples,
⟨−,−⟩ for the Euler form and q(y)=⟨y,y⟩.

**Theorem.** If V is not functorially finite, there are modules H
and R with R a submodule of a finite sum of copies of W and

    [H]=[R],      X ∩ H^⊥ ≠ 0.

The summands of H span a hyperplane in the composition space.
The right Euler orthogonal line to it has q ≤ 0. In particular
H^⊥ contains |k| different simple objects of one dimension vector
in X. Every ordinary submodule in X of any finite sum of these
simples splits and is isomorphic to a subsum.

The last assertion is the point of the equality [H]=[R].
An embedding B → Y with B in X and Y in H^⊥ gives

    0 ≥ ⟨H,B⟩ = ⟨R,B⟩ ≥ 0.

Indeed Hom(H,B)=0 by the embedding and Ext¹(R,B)=0 by heredity.
Thus B belongs to H^⊥. This category is wide, so the usual
semisimplicity argument applies there. In particular, there is no
bound to check on the number of copies of any simple.

We give a proof using ordinary perpendicular categories. We keep
the Euler inequalities on submodules of individual finite modules.
We use no results on stability, moduli or generic matrices. The
only input on torsion classes is [bicompactness](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md).
Section 6 treats hereditary quotients and the counting application.

## 1. A rank argument over the ground field

Let D be a linear space of maps U → V over an infinite field. If
dim DS ≥ dim S for each subspace S of U, some m-by-m array of
maps from D gives an injection Uᵐ → Vᵐ. Here DS is the span of
all images. In fact take any m > (dim U)².

Choose an array a of maximum rank. If its kernel is nonzero,
choose, among **all** such arrays and nonzero kernel vectors x,
a pair maximizing the dimension s of the span S of the entries of x.
Change coordinates among the copies so that only the first s
entries are nonzero and they form a basis of S.

For any array b, along the line a+tb we can continue x as a
kernel vector x(t) regular at zero. Solve by a maximal nonzero
minor of a keeping the free coordinates fixed. The rank is constant
off finitely many scalars. Since the first s entries remain
independent there and s was maximal, the other entries are linear
combinations of them with coefficients regular and zero at zero.
Thus x′(0) lies in Uˢ ⊕ Sᵐ⁻ˢ. Comparing linear terms gives

    (DS)ᵐ = {b x} ⊆ a(Uˢ ⊕ Sᵐ⁻ˢ).

The right side has dimension at most ms+s(dim U−s)−1 since it
loses x. This rules out dim DS>s. If equality holds and S is
proper, apply induction on dim U to S → DS and U/S → V/DS,
both satisfying the hypothesis. Use the same m. In the original
array space the two required full ranks can be obtained together
on the line joining two choices, by nonvanishing of minors.
If S=U the displayed estimate already contradicts equality.
This proves the assertion, including positive characteristic.

Here are the two uses. For projectives P,Q we can make

    Hom(Qᵐ,W) → Hom(Pᵐ,W)

injective by precomposition if dim Hom(Q,L) ≤ dim Hom(P,L)
for every L ⊆ W. Indeed for S ⊆ Hom(Q,W) let L be the sum of
its images. Then DS=Hom(P,L) by projectivity, with D given
by precomposition by all maps P → Q.

Let C be the cone of classes of submodules of W. Its rational
points are positive rational multiples of classes of submodules
of powers of W, by direct sums and filtrations. It spans by
sincerity. It even contains all projective classes. Each nonzero
indecomposable projective maps nontrivially to W, with a smaller
projective kernel, so use induction. Consequently

    P(W) = {y | ⟨L,y⟩ ≥ 0 for all L ⊆ W}

is a pointed full-dimensional rational polyhedral cone in the
nonnegative orthant. Its rational points are precisely the
nonnegative rational multiples of classes of members of X.
Necessity is heredity. For sufficiency scale to an integral y,
take an injective resolution I⁰ → I¹ of an object of class y
and write Iⁱ=νPⁱ by Nakayama equivalence. Use the preceding rank
argument with Q=P¹ and P=P⁰. Dualizing gives a map (I⁰)ᵐ → (I¹)ᵐ
surjective on Hom from W. Make it surjective also on modules
by taking a line to the original resolution repeated m times.
Its kernel works.

Likewise an integral d ≥ 0 with ⟨d,L⟩ ≤ 0 for all L ⊆ W has
a positive multiple represented in V. Start with a projective
resolution P → Q of an object of class d. Choose a map on
m copies making the displayed Hom map injective and keep the
map of projectives monic by the same line argument. Take its
cokernel. Both assertions apply to a finite list of test modules
by using their sum. Intersecting a submodule with the successive
partial sums proves that checking the summands separately suffices.

## 2. What happens on a line

Suppose the classes of the summands of H span a hyperplane,
and X ∩ H^⊥ has a nonzero member. All objects of H^⊥ have
classes on one line. This is a full abelian extension-closed
subcategory with inherited exact sequences. Indeed an image
has vanishing Hom from H as a submodule and vanishing Ext¹
as a quotient. The kernel and cokernel follow by the exact
sequences. Ordinary length bounds its internal length.

If q is positive on the line away from zero, a simple E of
H^⊥ is exceptional, meaning End(E)=k and Ext¹(E,E)=0. Two
distinct simples would have positive Euler pairing but zero
Hom. Thus H^⊥=add E.

If q ≤ 0, choose a nonzero Z of least length in X ∩ H^⊥.
It is simple in H^⊥,
since X is quotient-closed. Now Ext¹(Z,Z) ≠ 0. Write A as
the path algebra of an acyclic quiver. In vertex splittings of
a nonsplit self-extension let B be its off-diagonal arrow maps.
Take the family Z(t) with arrows Zₐ+tBₐ. Except at finitely many
scalars the Hom and Ext vanishings persist by minors and Euler,
so these are again simple by the same minimality.

For all but finitely many t we have Hom(Z,Z(t))=0. Otherwise
the linear system has a nonzero solution over k(t) by minors.
Clear denominators and divide by common powers of t. Its nonzero
value at zero is a scalar automorphism. After normalization the
linear terms give a splitting of the extension. The same argument
works with the Hom direction reversed. For any surviving t with
Hom(Z(t),Z)=0, only finitely many u have Z(u) ≅ Z(t), by testing
Hom(Z(t),Z(u)) at u=0. This gives the stated cardinality.

## 3. Where to lower the rank

Argue by induction on n. Rank one is vacuous. On each extreme
ray of P(W) choose a nonzero member of X as in §1. Take H to
be the sum of submodules L of W with ⟨L,y⟩=0, one per class,
where y is on that ray. Their classes span a hyperplane. They
are perpendicular to the chosen object by heredity and Euler.
If q(y) ≤ 0 we have the theorem. Otherwise §2 gives one
exceptional E on each ray, lying in X.

We need a nonzero rational d on the boundary of C such that

    ⟨d,L⟩ ≤ 0        for every L ⊆ W.                              (1)

For each E invert ν on an injective resolution of E and take
the cokernel M_E of the projective map. Then

    Hom(M_E,Z) ≅ D Ext¹(Z,E),

where D denotes k-duality. Thus M_E belongs to V. Some nonzero
Z in V receives no map from any M_E. Otherwise induction on
length, removing a nonzero image and passing to the quotient,
would generate V as a torsion class by their finite sum. Its
torsion-free half is generated by W under subobjects, sums and
extensions, so bicompactness would give functorial finiteness.
For this Z the pairings ⟨Z,E⟩ are all nonnegative. Hence [Z]
lies in C by duality of cones. It satisfies (1) by Hom vanishing.
Move on the segment to the negative of a projective class
independent of [Z]. The first exit gives the required nonzero
rational boundary point, since (1) persists.

Choose a ray E with ⟨d,E⟩=0. Work in

    J = {L | Hom(L,E)=0=Ext¹(L,E)},
    W₀ = ker(W → Eᵇ),

using all maps to E. The image of evaluation has vanishing Ext¹
to E by heredity and rigidity. Thus every map W₀ → E extends
to W and is zero. Heredity gives W₀ in J. The submodules L
of W with ⟨L,E⟩=0 are exactly the J-subobjects of W₀.

Here J is again a hereditary finite module category. It is wide
by the dual of §2. Internal Ext¹ is ambient Ext¹. A product of
two extensions vanishes internally since a lift of the first
extension across the middle inclusion of the second exists by
heredity and still belongs to J. To get an injective cogenerator
take an ambient one I and form the universal extension

    0 → Eᵃ → I′ → I → 0

using a basis of Ext¹(I,E). Then Ext¹(I′,E)=0. Kill all maps
I′ → E by taking the evaluation kernel I₀ as above. Maps to I
from J lift to I′ and factor through I₀. Moreover Ext¹(J,I₀)=0
since Ext¹(J,I′)=0 and I′/I₀ embeds into copies of E. Thus I₀
is an injective cogenerator and the dual of the projective
generator equivalence applies. The Euler pairing on J is
nondegenerate, so its class space embeds. The subobjects just
described span the hyperplane ⟨−,E⟩=0 by extremality. Thus
J has rank n−1 and W₀ is sincere there.

The class d is a nonnegative rational combination of these
same classes, by equality on E. Apply (1) and §1 inside J
to get a nonzero object M of class a multiple of d in the
left Hom-perpendicular V₀ of W₀ there. This perpendicular
cannot be functorially finite. Otherwise a minimal left
V₀-approximation of the regular module has target G generating
V₀ by sums and quotients and satisfying Ext¹(G,V₀)=0. Indeed
lift the approximation through an extension onto G, then factor
the lift and use minimality. Now ⟨G,M⟩>0 whereas ⟨G,L⟩≤0 for
every J-subobject L of W₀, a contradiction.

Induction therefore applies to J,W₀. It remains to bring the
conclusion back to A.

## 4. Two different simples give tests with no common solution

We give the algebra needed to lift the induction. Work entirely
in J for now. Write H for the module obtained by induction and
Z₀,Z₁ for two different simple objects of H^⊥ in X for W₀ of
the same class z, as in §2. H is sincere in J. Otherwise the
injective at an omitted vertex is on the orthogonal line, where
q ≤ 0, which is impossible.

We construct modules H_λ for λ in k, of bounded dimension,
with the following properties.

* [H_λ] is a positive integral multiple of [H].
* For each λ at least one of Z₀,Z₁ belongs to H_λ^⊥.
* No nonzero finite-dimensional additive k-linear contravariant
  functor on the projectives of J inverts a projective resolution
  of H and projective resolutions of all the H_λ simultaneously.

The last condition concerns the maps between the two projective
terms. It is independent of adding identity summands.

Take a projective resolution h:P → Q of H, appending identities
so both terms contain the regular module. For Z in H^⊥ consider
the operators on Hom(Q,Z)

    h_Z⁻¹ g_Z,       g:P → Q,

where subscripts denote precomposition. A common invariant
subspace is stable under End(Q) by taking g=u h. Hence it is
Hom(Q,B) for a submodule B of Z, by the projective generator
equivalence. All g_Z applied to this subspace span Hom(P,B).
Invariance therefore makes h_B bijective, so B belongs to H^⊥.
Consequently the two operator representations on Z₀,Z₁ are
simple. They are nonisomorphic since restriction to End(Q)
already distinguishes them.

There is a polynomial w in these operators acting as zero on
the first and identity on the second. Indeed the algebra they
generate on the direct sum is finite-dimensional, and its
semisimple quotient separates the two simple types by central
idempotents. On any contravariant functor F inverting h form
the same operator w_F on F(Q).

For each λ there is a map f_λ:Pᵃ → Qᵃ with a independent of λ
such that for F inverting h,

    F(f_λ) is invertible  iff  w_F − λ is invertible.

For detail, introduce a variable for each prefix of a word,
starting with the input x. To compute y=h_F⁻¹ g_F u impose
h_F y − g_F u=0. Impose the last linear combination of the
variables minus λx after applying h_F. This square system has
one equation per variable. Successive elimination leaves the
stated test. Its entries are evaluations of maps P → Q.

We may make f_λ monic. For any current f with projective
kernel K ≠ 0 the inclusion of K splits since im f is projective.
Choose a nonzero map K → H by sincerity, lift to Q and extend
to the entire source as u. Replace f by

    ( f  0 )
    ( u  h ).

Its kernel identifies with the kernel of K → H, strictly
smaller. The test on F is unchanged. The number of steps is
bounded by the original source length. Take H_λ to be the final
cokernel. The first two assertions follow. For the third, a
nonzero F has F(Q) ≠ 0 and w_F has an eigenvalue over k.

## 5. Lifting the tests

Regard H, H_λ and z as ambient modules and a class. Write e=[E].
On the line

    y = z + t e

require ⟨L,y⟩ ≥ 0 on submodules L of W, H and **every** H_λ.
Only finitely many classes occur by boundedness. Every slope is
nonnegative since each test has vanishing Ext¹ to E. For slope
zero, L belongs to J, and is a J-subobject of W₀, H or H_λ.
The inequality then follows from induction and §4, since one
of Z₀,Z₁ works for each test and both have class z.

Hence there is a smallest rational t satisfying all inequalities.
There is at least one positive slope by sincerity of W. At that
endpoint some submodule L with positive slope gives equality.
Also y ≠ 0 since z is nonzero in the hyperplane ⟨−,E⟩=0
and ⟨E,E⟩=1.

Construct a new module H′ as follows.

* If L ⊆ W take H′=H ⊕ L.
* If L ⊆ B for B=H or H_λ take H′=H ⊕ L ⊕ B/L.

The class [H] is the class of a submodule of a power of W₀,
hence of W. The same conclusion for H′ follows by §4.
The summands of H already span a space of dimension n−2
in ⟨−,E⟩=0 and L lies outside it. Each summand of H′ pairs
to zero with y. All submodules of H′ pair nonnegatively with
y, using inverse images for submodules of B/L.

By §1, after scaling, y is realized in X ∩ (H′)^⊥, and for
**each** λ it can even be realized there with H_λ perpendicular
to the realizing module. Indeed apply §1 to W ⊕ H′ ⊕ H_λ
and use zero Euler pairings on the last two summands.

If q(y)>0, §2 makes (H′)^⊥ the additive closure of a single
simple S. Consequently S is perpendicular on the right to H
and to every H_λ at once. On the projectives of J both

    Hom_A(−,S),         Ext¹_A(−,S)

invert their resolutions by the ambient long exact sequence.
At least one functor is nonzero since ⟨P,y⟩=⟨P,z⟩>0 for a
projective generator P of J. This contradicts §4. Thus q(y)≤0,
completing the induction.

## 6. Hereditary quotients and the counting application

For a general finite-dimensional basic algebra A, call a finite
left module N admissible if its minimal projective presentation
d satisfies injectivity of W ⊗ d. For hereditary A these are
exactly D Y for Y in X, by dualizing the presentation. We have
therefore found |k| pairwise distinct admissible indecomposables
such that every admissible quotient of a sum is isomorphic to
a subsum, counting multiplicities.

Here is a transfer to algebras with relations. Write F for the
vertex support of soc W and T for its complement. Suppose a
radical ideal I of A gives a hereditary quotient B=A/I and

    e_T I e_F = 0,      and either e_T I = 0 or e_T B e_T is semisimple.   (2)

For example if the radical J of A has square zero, kill all
radical blocks except e_T J e_F. This gives a hereditary B and
the second alternative. In the first alternative, any radical
ideal supported on the left at F is allowed provided the quotient
is hereditary.

Put W′=ann_W I. We have W e_T I=0, since this submodule is
supported on T by (2), whereas every nonzero submodule of W has
a simple submodule at F. Thus W′ is sincere, with the same socle
as W, and W′ e_T=W e_T.

The left Hom-perpendicular of W′ over B is not functorially
finite. It is V ∩ mod B since maps from B-modules into W land
in W′. Every M in V is generated at T since its top avoids F.
Thus MI is supported on T by (2), so is filtered by T-simples
in the B-perpendicular. Also M/MI belongs to that perpendicular.
A finite torsion generator over B would therefore give one over
A, contradicting bicompactness as in §3.

For every admissible left module the relation projectives in
its minimal presentation occur only at T. Indeed a relation at
F gives a nonzero kernel on tensoring with W, since all radical
entries kill the corresponding socle element. This argument
applies over B with W′ as well. Reduction from A to B preserves
admissibility and minimal presentations of such modules.
The test on the relation vertices is unchanged and the outputs
land in W′. Right exactness gives a presentation, its entries
are radical, and a redundant relation would violate injectivity
by sincerity.

Use the list over B, discarding projectives. When e_T I ≠ 0,
its generator vertices are all in F. Indeed the entries from
relations at T to generators at T are radical in the semisimple
corner, hence zero. Such generators give projective summands.
Thus in either case all entries of the differentials lift
uniquely, since a map of left projectives from vertex i to
vertex j has entries in eᵢ A eⱼ. The lifted differentials pass
the W test for the same reason as in reduction and give minimal
presentations. Their cokernels stay distinct and indecomposable,
since reduction kills no nonzero module.

An admissible quotient of a sum of the lifts has generators
among the same vertices by the top, and relations only at T.
Its reduction is a subsum by the hereditary result. The
isomorphism of minimal presentations downstairs lifts to an
isomorphism upstairs. Indeed the changes of basis lift to
invertibles modulo a nilpotent ideal, and the resulting square
commutes by uniqueness on the differential entries.
This proves the subsum assertion over A.

For the extriangulated application assume the hypotheses of
[the inflation-source correspondence](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md)
over k. Here T now denotes the given finite deflation-closed
family and A is the basic algebra of T/[Q(0)]. If its hull
lacks enough projectives, the sincere test W has non-functorially
finite left perpendicular by the [defect criterion](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md#1-defects-and-projectives)
and [removal of Q(0)](2026-12-29-081457-both-approximations-to-a-hull-from-one-module-category.md#two-elementary-changes-of-algebra).
When this A satisfies (2), including I=0 for hereditary A, the preceding
proof supplies the modules needed by that correspondence. Hence
there are |k| different indecomposables outside S(0) every subset
of which, together with S(0), is inflation-closed.

## Canonical implications

This gives another proof of the missing-end implication in the
quotient situation (2) above. The conclusion is local to one finite
family, with no finiteness hypothesis on the ambient representation
type. For arbitrary A the new proof stops already at the use of
heredity in the first argument. The Hom and first Ext perpendicular
need not be wide, and the equality on composition vectors need
not be an equality of Hom minus first Ext dimensions.
