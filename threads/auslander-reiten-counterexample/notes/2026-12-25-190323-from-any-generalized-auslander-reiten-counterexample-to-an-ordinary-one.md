# From any generalized Auslander–Reiten counterexample to an ordinary one

Date: 2026-12-25T19:03:23+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use finite left modules over finite-dimensional algebras
over k. Suppose k has a unit of infinite order, for
example 2 in characteristic zero.

**Theorem.** From **any** counterexample to generalized
Auslander–Reiten (GARC) over k one can construct a
counterexample to Auslander–Reiten (ARC) over a further
finite-dimensional algebra over k. No endomorphism,
vertex dimension or numerical restriction on the
counterexample is needed.

More explicitly take a module of infinite projective
dimension with both regular Ext and self-Ext zero
above a given bound. Replace it by a syzygy Z at the
bound. If Z already has no positive self-extensions
it contradicts ARC. Otherwise write

    E=Ext*(Z,Z),                 a=max { i : Eⁱ≠0 } > 0,
    F=⊕_{i<a} Eⁱ,                T=Eᵃ.                                    (1)

The key step in §5 uses all classes below the last
degree at once. A join on three vertices leaves
precisely T⊗T at the top, **with a gap below it**.
This works on singular maps as well as ordinary
Ext. If a=1 the join uses just modules and the
evaluation of ordinary endomorphisms. For larger a
one target is a bounded complex in order to evaluate
extensions too. A syzygy brings it back to a module.

In §6 we use the gap to make a single mixed class.
If dim T>1 this involves taking a top exterior power,
implemented in characteristic zero by ordinary
symmetric group invariants, in small positive
characteristic by a divided power algebra.

The last step in §§1–4 needs **two modules and one
extension between them**. In this step there is
no condition on maps in the other direction and
no prescribed form for their two self-extension
algebras. We give that step first, so it can be
used independently. Only there do we use the unit
of infinite order. The passage from (1) to a single
class works over every field.

The result is a construction across algebras.
GARC can fail and ARC hold on the original algebra.
For a moving hereditary point with a line, the
[three diagrams without an auxiliary period](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md)
are a shorter construction.

## 1. What one mixed class must satisfy

Write [X,Y] for all Ext including Hom, and

    I_A(X,Y) = RHom_A(X,A) ⊗ᴸ_A Y.

One computes I using two projective resolutions
and the maps between them having only finitely
many nonzero components in each degree. Indeed
evaluation on the finite projective terms identifies
this subcomplex with the tensor of the dual of
the first resolution with the second, with direct
sums on diagonals. Write top for the last nonzero
cohomological degree, or −∞ if acyclic.

**Mixed extension theorem.** Suppose X,Y over A
have bounded self-Ext and bounded Ext to A, say
all four lists vanish above b≥0. Suppose for some
d≥1

    [X,Y] = k in degree d alone,          top I_A(X,Y) ≤ d−1.             (2)

For example the second bound is automatic when
Ext^{≥d}(X,A)=0, by truncating the regular dual
before tensoring with a resolution. Otherwise one
can check it using just a finite part of that
resolution by the same truncation.

Take integers

    l≥b+2,               n≥b+1.

The algebra Γ in §2 and the modules U,V there give
a nonprojective module K with

    Extⁱ_Γ(K,K⊕Γ)=0                          (i>0)

by taking any nonsplit extension

    0 → Ωⁿ V → K → Ω^{n+d} U → 0.                                        (3)

There is one line of extension classes, so all choices
in (3) give isomorphic modules. Here Ω is the kernel
of a projective cover over Γ.

This is the [two-evaluation comparison](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md#2-require-equality-at-the-constant-term)
on [the zigzag of exact arrow functors](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#the-third-quiver-compares-the-two-branches).
The change is that the entries at the two ends
of the comparison may have completely different
self-extensions. Only (2) links them. The cited
repository results have status proved/agent.

## 2. The algebra and the two supports

### A periodic simple

Let D be the path algebra of an oriented cycle of
length l with all paths of length two zero. Choose
a vertex e with simple S. Use σ for the twist that
multiplies one arrow of the cycle by a unit q of
infinite order. Take the chosen arrow to be the
one returning to e. Then

    [S,S]=k[t],            |t|=l,             σ t=q t,
    Ext^{>0}(S,D)=0,       top I_D(S,S)=1−l.                            (4)

Indeed the radical of each projective is the next
simple, and each projective is also the injective
at that next simple, by the two-path bases. Splicing
one turn gives t and splicing successive turns gives
all its powers. The twist changes just the one-arrow
extension on returning to e by q. In the minimal
resolution of S, maps from S to its terms occur
exactly in positions l−1,2l−1,… by their socles.
That row computes I by the regular vanishing,
proving the last formula.

### Two branches

Let W be the algebra of diagrams on two copies of
D and a common scalar sink, with maps

    eA₁ → A₀ ← eA₂.

Here A₁,A₂ are D-modules and A₀ a vector space.
Use the exact functors D-mod→W-mod

    G₁(N)=(N,eN,N),             G₂(N)=(N,eN,σN)

with identity maps on the e spaces, in the displayed
order. Thus G₁ S=G₂ S=P=(S,k,S). As in the elementary
diagram calculation,

    [P,P]= { (a,b) ∈ k[t]² : a(0)=b(0) },
    G₁(t^m)=(t^m,t^m),         G₂(t^m)=(t^m,q^m t^m).                    (5)

For clarity, induction from either branch puts its
e space also at the sink. The sum of the inductions
of S maps onto P with the scalar sink projective as
kernel. Applying Hom to P gives subtraction k²→k
on the degree-zero terms and zero target in higher
degrees. Restriction to both branches reads the
two coordinates and gives (5) as an algebra. The
same resolution shows that [P,W] and [P,G_i D]
stop at one. Each G_i takes projectives to modules
of projective dimension at most one, by the same
presentation with projective branch modules.

### Two modules on one path

Put C=A⊗D and H=A⊗W and take

    0    →    1    ←    2    →    3    ←    4    →    5    ←    6
    D         C         C         H         C         C         D
        X⊠−        id       1⊠G₁     1⊠G₂        id       Y⊠− .

An arrow means a map from the indicated exact
functor at its tail into the module at its head.
This gives an ordinary algebra Γ as in the cited
zigzag construction, with no two composable arrows.
The two supports are

    U    S   X⊠S    X⊠S      0       0       0      0
    V    0    0      0      Y⊠P     Y⊠S     Y⊠S     S .

Use identity arrows inside each support after the
indicated functor. The symbol ⊠ means tensor over
k with the two actions. There is no arrow between
X and Y in the definition of Γ. Their sole mixed
class supplies (3).

## 3. Calculating the maps

We include the argument both before and after taking
syzygies. For a finite diagram on the path, induction
J_i from i is left adjoint to evaluation and exact.
There is a short exact sequence for any diagram Z,

    0 → ⊕_{a:i→j} J_j F_a Z_i → ⊕_i J_i Z_i → Z → 0,                    (6)

where F_a denotes the arrow functor. The two entries
of the first map at an arrow put a vector into its
own summand and subtract its image at the head.
This is exact vertex by vertex. Mapping to another
diagram compares the vertex Ext lists with the arrow
lists by the differences of the two composites,
including in higher degrees by exactness. This also
explains the product actions on any kernels and
cokernels, by naturality of connecting maps.

Use the two outside subpaths 0,1,2 and 6,5,4 in
that order. Write U₀,V₀ for the restrictions of
U,V respectively. For any A-module Z let A[Z]
in this note mean the algebra of the span

    k → A ← A,               Z⊗ₖ−, id.

The module H_Z=(k,Z,Z) with the identity arrows
satisfies

    [H_Z,H_Z]=k,             top [H_Z,A[Z]] ≤ b+1                       (7)

for Z=X,Y. Indeed in (6) the middle entry of
an endomorphism is specified by the scalar, and
the right entry by the middle. The difference map
is onto degree by degree, by solving in this order.
In a regular target the only extra test against Z
is Z itself. This proves (7) including the one
possible extra degree from the cokernel.

The subpath modules U₀,V₀ are H_X⊠S and H_Y⊠S
respectively. By (4),(7) both have self-Ext k[t]
and regular height at most b+1. Their finite-component
endomorphisms have top at most

    b+1+(1−l) ≤ 0.                                                        (8)

Indeed finite-component Hom of exterior products
is the tensor product of the finite-component
complexes, by regrouping direct sums. The first
factor has top at most b+1 by the regular bound.

Induce the subpaths to the full path by adding the
image under 1⊠G_i at vertex 3. These operations are
exact left adjoints to restriction and take projectives
to projectives. V is already induced, whereas U fits
into a sequence

    0 → J₃(X⊠P) → induced U₀ → U → 0.                                   (9)

Here the left term is supported just at 3. Thus

    [U,U]=[V,V]=k[t],      [V,U]=0,
    Ext^{i+1}(U,V) = [X,Y]⊗[P,P] in total degree i     (i≥0).             (10)

There is no Hom from U to V. In fact the induced U₀
has zero maps to V in every degree by adjunction,
and the first term has zero maps to U. The actions
of the period classes on the last line of (10) are
exactly the columns in (5), up to signs. In the
subpaths they are identities on the A factors times
the period. Apply (9) and naturality, using the two
arrow functors to restrict these classes at 3.

The regular bounds on U,V are b+2,b+1. To check
the first one in (9), at vertex 3 the projectives
of Γ give H and the two A⊠G_i D. The tests on P
stop at one, so the left term costs at most b+1.
For V just use induction.

### Maps far along resolutions

Denote by Q the complex of maps between projective
resolutions modulo the finite-component subcomplex.
We use the [description of singular maps by Q](../../representation-at-infinity/notes/2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md#1-maps-on-tails-of-projective-resolutions).
Two properties suffice. A syzygy shifts the module
by [−1] there, since projectives become zero.
An exact adjunction descends to these categories
when both sides take projectives to modules of
finite projective dimension. Indeed it then takes
bounded projective complexes to perfect complexes,
and the unit, counit and their identities descend
to the quotients by perfect complexes.

Both subpath restrictions preserve projectives
since no arrows enter the subpaths. Moreover zero
extension from the first subpath, right adjoint to
restriction, preserves perfects. On its projectives
use (9) with the given projective in place of U₀.
The component at 2 is projective since 2 is a
source. Hence the extra term at 3 is perfect by
the bound for G₁. Thus (8) compares the positive
self-Ext of both U and V isomorphically with their
positive singular maps. All reverse maps stay zero
by adjunction.

Evaluation at 3 takes projectives to perfects by
the bound for both G_i. It follows from (9) and
the descended adjunctions that the mixed calculation
(10) in the singular category uses Q_H(X⊠P,Y⊠P)
in place of ordinary maps at the middle. To compare
them use

    I_H(X⊠P,Y⊠P) = I_A(X,Y) ⊗ I_W(P,P).

Now top I_W(P,P)≤1 by the regular bound on P.
Thus this tensor stops at d. Its map to ordinary
Ext in degree d is zero. Indeed it has to use the
groups in degrees d−1 and 1 of the factors, and
[X,Y]^{d−1}=0. The map respects exterior products
by taking tensor resolutions. Consequently the
ordinary mixed calculation (10) maps isomorphically
to the singular one in degrees at least d+1,
including the crucial first line there.

## 4. The extension

For U′=Ω^{n+d}U and V′=ΩⁿV the regular bounds in
§3 give zero positive Ext to Γ. Out of either one,
every positive Ext therefore maps isomorphically
to the corresponding group of Q. Indeed in I one
can replace the regular dual by its H⁰, so I is
concentrated in nonpositive degrees up to
quasi-isomorphism. The exact sequence of complexes
defining Q gives the assertion.

It follows from §3 by shifting in Q that in positive
degrees the two self-Ext lists are the positive
parts of k[t]. In addition

    Extⁱ(U′,V′) = Ext^{i+d}(U,V)          (i>0),         [V′,U′]=0.

The Hom vanishing also holds before quotienting.
The projective resolution of U uses only vertices
0 through 3. V is induced from vertices 4 through 6.
Inducing a minimal resolution there gives a minimal
one since induction is exact, preserves projectives
and is fully faithful, hence preserves radical maps
between projectives. The vanishing follows by
adjunction. These arguments also show that V′ is
induced from its restriction to the last three
vertices.

In particular Ext¹(U′,V′) is a line by (2),(5),(10).
Choose w≠0 on it. It comes from the single mixed
class tensored with 1 in (5). For i>0 consider

    Extⁱ(U′,U′) ⊕ Extⁱ(V′,V′) → Ext^{i+1}(U′,V′),
                      (a,b) ↦ w a − b w.                               (11)

The maps used for the comparisons respect products,
by functoriality of the quotient and the two syzygy
isomorphisms there. In degree i=ml with m>0 the
columns are therefore

    (1,1),                   (1,q^m)

up to nonzero factors. In all other positive degrees
both sides vanish. Thus (11) is an isomorphism in
positive degrees, and is onto at zero by the identity.

Here is the last long exact sequence argument. Map
(3) into U′ to identify [K,U′] with [U′,U′]. Mapping
into V′ in positive degrees gives [K,V′] as [U′,V′]
modulo the second column, since the next second column
is injective. Now map K into (3). The connecting map
out of [K,U′] is the first column modulo the second.
It is onto at zero and invertible above zero. Hence
Ext^{>0}(K,K)=0. The regular vanishing follows at once
from (3). A projective K would restrict to a projective
on vertices 4 through 6, implying by induction that
V′ is projective, contrary to its positive self-Ext.

For this particular comparison the order condition
is exact. With q of finite order m the second column
is still injective in every positive degree, but
(11) in degree ml has a kernel and a cokernel. The
same long exact sequences give nonzero self-Ext of
K in degrees ml and ml+1.

## 5. A join that leaves a gap below the last class

Suppose a module Z₀ of infinite projective dimension
over R has self and regular Ext zero above c≥0.
For Z=Ωᶜ Z₀ we have

    Ext^{>0}(Z,R)=0,             Ext^{>c}(Z,Z)=0.

For the second bound shift the source by c, then
remove the c target syzygies, using regular vanishing
above c at each step. Z is nonprojective, so we are
done if there is no positive self-extension. Otherwise
use (1), with both E and F in their cohomological
degrees, with zero differentials.

### The two diagrams

Use the span R→R⊗R←R, inserting Z as the other
factor. Write A₀ for its algebra. Take

    X₀ = (Z,     Z⊠Z,   Z),
    Y₀ = (Z⊗F,   Z⊠Z,   F⊗Z).                                           (12)

The arrows of X₀ are identities. The arrows of Y₀
use evaluation on the inserted factor. A class
f∈Fⁱ specifies a derived map Z[−i]→Z. Together
these give the map

    Z⊗F → Z.

Here are precise representatives of the diagram.
When a=1 everything is an ordinary module and the
maps are evaluation of endomorphisms. In general
take a bounded injective resolution segment J of Z
through at least position a, with the last term
the kernel of its outgoing differential. Thus
Z→J is a quasi-isomorphism. Maps Z[−i]→J for i<a
represent every class f by cycles in Hom(Z,J).
Choose representatives linearly. In (12) put
J⊠J in the middle of Y₀ and use Z→J in the retained
factor and these maps in the inserted factor.
This is an actual bounded complex over A₀.

Write [−,−] now also for graded derived maps
on bounded complexes. Applying (6) termwise
still gives the corresponding triangle and long
exact sequence. All arrow functors are exact.
In particular the computation of [X₀,Y₀] uses
the indicated derived evaluation maps regardless
of the representatives.

### What happens to the top two degrees

Cancel the middle entry in the vertex test against
the diagonal of the arrow tests, using the two
identities in X₀. The remaining difference is

    E⊗F  ⊕  F⊗E  →  E⊗E.                                                (13)

The two entries are the inclusions with opposite
signs, with the usual tensor conventions, since
the structure maps use all classes in F. Their
intersection is F⊗F, of top at most 2a−2. The
quotient by their sum is T⊗T in degree 2a.
Consequently

    [X₀,Y₀]^{2a}=0,              [X₀,Y₀]^{2a+1}=T⊗T,
    [X₀,Y₀]^{>2a+1}=0.                                                   (14)

We claim in addition that

    top I_{A₀}(X₀,Y₀) ≤ 2a.                                              (15)

For bounded complexes one uses bounded-above
projective resolutions with finite terms and
the same direct sums as in §1. The construction
is exact on triangles in each argument, either
by the formula for I or by taking mapping cones.
The identity arrows in X₀ reduce (6) to the
two end inductions modulo the middle induction
of Z⊠Z. Use the full (6) in the target for Y₀.

Between inductions the tests for I are read at the
vertex of the first induction on the induced projective
resolution of the second, by termwise adjunction
preserving finite support. Put I₀=I_R(Z,Z), of
top at most zero by the regular vanishing. Here
are all nonzero possibilities up to permuting
factors and taking copies.

    source at end, target at same end              I₀⊗F
    source at middle, target at middle             I₀⊗I₀
    source at middle, target induced from end      I₀⊗RHom_R(Z,Z)⊗F
    source at middle, target arrow term in (6)     I₀⊗I₀⊗F.

Indeed the end induction in the third row puts
a resolution of Z⊗F tensored with the **fixed
module** Z in the middle. Maps of finite support
into this complex separate as finite-component
maps on the retained factor and ordinary maps
into Z on the inserted factor, by termwise
adjunction and direct sums. In the last row
both factors of Z⊠Z are resolved at the middle.
The four upper bounds are a−1,0,2a−1,a−1.
The source presentation costs at most one more
degree and the target presentation does not
increase the bound. This proves (15).

The regular and self tests of X₀ and Y₀ are all
bounded by b₀=2a+1. Indeed use (6). At each end
we test Z against Z or projectives, and at the
middle we test Z⊠Z against products of these
modules. Multiplicities F in a source can only
lower the top. In an end target they add at most
a−1. The target at the middle is represented by
a module up to quasi-isomorphism, also in a regular
target. All vertex and arrow tests therefore stop
at 2a. Both complexes have cohomology in nonnegative
degrees.

Combining (14) and (15) gives

    Q^{2a}(X₀,Y₀)=0,               Q^{2a+1}(X₀,Y₀)=T⊗T,
    Q^{>2a+1}(X₀,Y₀)=0.                                                   (16)

This is the required gap. The potentially large
degree-zero and intermediate parts of E enter
only through the evaluation arrow in (12).

## 6. Making one class out of any positive dimension

Take d₀=b₀=2a+1, T₀=T⊗T, r=dim T₀>0 in (16).
If d₀=3, i.e. a=1, both diagrams in (12)
are modules even before the following step.

### Reducing to degree one

Put M₁=Ω^{b₀+d₀−1} X₀, N₁=Ω^{b₀} Y₀. For a
complex Y with no negative cohomology we mean
by ΩⁿY for n>0 the cokernel at position −n of
the incoming differential of a bounded-above
projective resolution. Taking the quotient of
the resolution by its finite subcomplex above
position −n leaves (ΩⁿY)[n] up to quasi-isomorphism.
This gives the same shift in Q as for modules.
Moreover Extⁱ(ΩⁿY,A₀)=[Y,A₀]^{n+i} for i>0 by
the identical tails computing both sides.

Thus M₁,N₁ have no positive regular Ext. The
comparison with Q in positive degrees and the
partial comparison in degree zero give

    Ext¹(M₁,N₁)=T₀,     Ext^{>1}(M₁,N₁)=0,       Hom̲(M₁,N₁)=0.            (17)

Indeed shift (16) in Q. For the last
assertion the underline means maps modulo those
factoring through projectives. For a module M₁
with the regular vanishing above, H⁰ I(M₁,N₁) is
Hom(M₁,A₀)⊗_{A₀} N₁ by right exactness, so its
image is exactly these maps and H¹ I=0. This
identifies stable Hom with Q⁰. Both self tests
of M₁,N₁ stop at b₀, again by shifting in Q and
comparing with ordinary maps above b₀.

### Removing the maps through projectives

Take J=Homₖ(A₀,N₁) with (af)(b)=f(ba), injective
by adjunction to forgetting the action. Embed
g:N₁→J by g(n)(b)=bn. Write D for k-duality.
Use one arrow A₀→k with the exact functor
Z↦D Hom_{A₀}(Z,J). Thus a module consists of
an old module Z, a space H and a map Z→J⊗H.
Put

    C=Hom(M₁,J),        C=g Hom(M₁,N₁) ⊕ W,
    U₁=(M₁,DW,f),       V₁=(N₁,k,g),

where f:M₁→J⊗DW corresponds to W→C. Over this new
algebra B₂, applying (6) gives two fibre sequences

    RHom_{B₂}(U₁,V₁) → RHom_{A₀}(M₁,N₁) ⊕ W → C,
    I_{B₂}(U₁,V₁)    → I_{A₀}(M₁,N₁)    ⊕ W → C.

The ordinary right map on H⁰ is (a,w)↦ga−w.
It is invertible. In the second sequence termwise
adjunction applies at the old vertex since restriction
there preserves projectives. Tests from the scalar
vertex are tests from projectives. Thus the right map is induced by the
ordinary one using evaluation. It is onto on H⁰
by (17), since every a there factors through a
projective. We conclude

    [U₁,V₁]=T₀ in degree one alone,             top I_{B₂}(U₁,V₁)≤0.      (18)

Both regular bounds are at most one and the two
self bounds are at most max(b₀,1), by (6).

### Taking the determinant

If r! is invertible use the ordinary algebra and
modules

    A=B₂^{⊗r} ⋊ k𝔖_r,            X=U₁^{⊠r},             Y=V₁^{⊠r}.

The symmetric group permutes factors. Take tensor
resolutions with their signs. They remain projective
by averaging lifts across epimorphisms. Taking
invariants computes ordinary and finite-component
maps as in [the determinant calculation](2026-12-25-184919-when-permutation-invariants-force-a-negative-bound.md#1-the-determinant-inside-a-tensor-power).
Thus in ordinary maps only the top exterior power
Λʳ T₀ survives, in degree r. The top of I remains
nonpositive.

Over arbitrary k take the ordinary algebra and
modules

    G=B₂^r,       A=(Γʳ End_{B₂} G)ᵒᵖ,
    X=Γʳ Hom_{B₂}(G,U₁),             Y=Γʳ Hom_{B₂}(G,V₁),

where Γʳ means invariants of the r-fold tensor
power over k. Formulas (4),(6),(7) of [the divided
power calculation for two modules](2026-12-25-184919-when-permutation-invariants-force-a-negative-bound.md#2-a-divided-power-for-two-different-modules)
give the same conclusion. In that calculation the
degree-one space gives an exterior power even in
small characteristic by the normalized resolution.
Only the ordinary algebra and the two modules
displayed above are needed in the construction.

For either choice self and regular bounds are at
most r max(b₀,1), by the tensor calculation or the
cosimplicial bound in (4) there. This gives (2)
with d=r. Applying §§1–4 proves the theorem.

### The pair over arbitrary fields

If Z in §5 is already an ARC counterexample, one
can still produce a pair satisfying (2). Tensor Z
over k with the representation L of the Kronecker
quiver having one-dimensional spaces and arrows
1,0. Use the tensor product algebra. By the usual
two-term presentation, [L,L] is k in degrees zero
and one and zero elsewhere. For Z⊠L the regular
bound is one. Since L is perfect, its I equals
its ordinary maps, and by the two tensor formulas
Q(Z⊠L,Z⊠L) has cohomology Q*(Z,Z)⊗[L,L]. The
first factor has nonzero degree zero by the stable
identity and zero positive part. Thus Ω(Z⊠L)
has no positive regular Ext and last positive
self-Ext in degree one by the same comparison with
Q. Use this module in §5.

It follows over **any** field that the existence
of a GARC counterexample supplies the pair in (2),
before any choice of q. Conversely such a pair necessarily
has X of infinite projective dimension, since if X
were perfect the comparison I→ordinary would be an
isomorphism. Its two bounds then give a GARC
counterexample. This identifies precisely what is
supplied by GARC in this construction. The use of
an infinite-order unit to finish is a property of
the particular periodic comparison in §4.
