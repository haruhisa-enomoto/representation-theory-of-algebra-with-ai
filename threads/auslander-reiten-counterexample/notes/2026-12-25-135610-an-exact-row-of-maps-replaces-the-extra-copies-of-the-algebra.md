# An exact row of maps replaces the extra copies of the algebra

Date: 2026-12-25T13:56:10+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The [last-extension argument](2026-12-25-133905-a-gap-below-the-last-extension-suffices.md)
applies directly to the original moving Kronecker point
over a twisted trivial extension. It also applies directly
to the [hereditary embedding](../../representation-at-infinity/notes/2026-12-25-135029-two-syzygies-on-a-hereditary-category-and-all-the-modules-they-give.md)
and to the mapping torus of a graded self-injective
algebra. One can omit all cyclic covers. One uses three
copies of the **module** for the join and the last comparison,
with the same algebra at each occurrence.

We use ordinary Ext groups and long exact sequences over
finite-dimensional k-algebras, with finite left modules.
Write [U,V] for all Ext groups including Hom. Given a
projective resolution P of V, call the following the row
in degree i for the ordered pair U,V.

    ⋯ → Extⁱ(U,P₂) → Extⁱ(U,P₁) → Extⁱ(U,P₀) → 0.                       (1)

In particular there is **no** term Extⁱ(U,V) on the right.
Its homology at j is Tor_j(Extⁱ(U,regular),V) by evaluation
on finite projectives. It is independent of the resolution.

## 1. Statement

Suppose M over R has a line at an idempotent e and

    [M,M]=k·1 ⊕ k·x,          |x|=a≥1,
    Extⁱ(M,R)=0 for i>h,       h≥0.

Let d=2a+1. Put

    b = 1+max(2h,h+a),
    n = max(3h+1,d+h+1),
    t = max(3h+3,d+h+1).

If the rows (1) of M,M in every degree are exact through
position t−2, the ordinary construction in §3 gives a
nonprojective module with both ARC vanishings. A module
J with [M,J]=k in degree zero suffices in place of the line.
For the two cases most relevant here the entire test is

    a  h     n  t     rows to check          through position
    1  0     4  4     Hom                         2
    1  1     5  6     Hom and Ext¹                4.

The examples in §5 have exact rows in all positions. For
them there will be just one nonzero row. The field is
arbitrary for the transfer. The examples use a point
with infinite orbit or a scalar of infinite order.

## 2. The elementary shifting lemma

Let A,B be two modules over the same algebra with
Extⁱ(A,regular)=0 for i>t. Assume (1) for A,B is exact
at every position j with i≥j+2. Suppose r≥1, s≥0
and r+s>t. Splicing the first s projectives of B gives

    Extʳ(A,B) → Ext^{r+s}(A,Ωˢ B).                                      (2)

This is **onto**, and is an **isomorphism for r≥2**.

Write B_j=Ωʲ B and use the sequences B_{j+1}→P_j→B_j.
For surjectivity lift a class backwards through the
connecting maps. The last lift is possible since
Ext^{r+s}(A,P_{s−1})=0. At the step with B_l,
1≤l<s, the obstruction to lifting the current class
is its image in Ext^{r+l}(A,P_{l−1}). This is a cycle
in (1), since B_l is killed by the next differential.
The difference of the indices is r+1≥2. Thus the image
comes from Ext^{r+l}(A,P_l). Subtract its image in
Ext^{r+l}(A,B_l) to annul the obstruction. This does
not change the class one step later. Proceed to B₀.

For injectivity, take the successive images of a class
from B₀ which becomes zero at B_s. If the image at
B_{l+1} is zero, that at B_l comes from
Ext^{r+l}(A,P_l). Its lift there is a cycle since the
class at B_l came from the previous connecting map.
For l=0 every element at P₀ is a cycle. As r≥2 this
lift is a boundary in (1), so it maps to zero in
Ext^{r+l}(A,B_l). Descend to l=0. When s=0 both
conclusions are immediate.

In applying the lemma to diagrams we will have the given
bounds for the individual source, sometimes smaller than
the common bound t. For terms with i≤t it suffices to
have (1) exact through position t−2.

## 3. The construction

We recall [the two operations](2026-12-25-133905-a-gap-below-the-last-extension-suffices.md#2-the-two-operations)
to fix all objects and give the proof without auxiliary
algebras for spacing the resolution.

Use ⊠ for external tensor products. Let X over A be the
ordinary join of M with itself. Thus the two ends are
over R, the middle over R⊗R, and the two functors going
to the middle insert M on the missing side. The entries
of X are M,M,M⊠M, with identity arrows. Then

    [X,X]=k·1⊕k·c,           |c|=d,        Ext^{>b}(X,A)=0.

Indeed the two induced ends present X with kernel M⊠M
induced in the middle. On self-maps this misses x⊠x,
which gives c one degree later. Against projectives
the middle term tests M⊠M into R⊠R, M⊠R or R⊠M, of
bounds 2h and h+a.

Use the one-point coextension B by X and the arrow
algebra H of R-modules. Put

    B=( A   0 ),     L=(X,k,ev),       r:B-mod → A-mod forgets the sink.
      ( X*  k )

We have [L,L]=k since L is the new injective, rL=X and
rB=A. The [one-point sequence](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md#1-remove-the-identity)
gives Ext^{>max(b,d+1)}(L,B)=0. For Y over R use

    i(Y)=(Y→0),       ΨY=(Y ⊕ (M⊗ₖ eY) → (eR)*⊗ₖ eY),       E=i(M).

Here * is k-duality, eM is identified with k, and the
map subtracts the two evaluations at e as in the linked
construction. Its first component is v↦(u↦uv) for u∈eR,
its second the negative of that evaluation on M tensored
with eY. The two diagonal blocks at the ends, the middle
and the exact functors to it are

    A₁=R,              A₂=B⊗R,             A₀=A⊗H,
    F₁=X⊠i,            F₂=r⊠Ψ.

Take Γ the ordinary triangular algebra of these diagrams.
Write J_l for induction at position l. A diagram has two
arrows F_l Y_l→Y₀ for l=1,2. Put

    T=(M,0,0),           V=J₂(L⊠M).

Thus 0→J₀(X⊠E)→J₁ M→T→0 is exact. As in the linked
calculation we get

    [T,T]=[V,V]=[M,M],             [V,T]=0,
    Ext^{j+1}(T,V) = ([X,X]⊗W)ʲ,     W=[E,ΨM]=[M,M] ×ₖ [M,M].           (3)

The pair of constants in W agrees. The actions on its
diagonal g are (x,x) and (x,0), since one arm of Ψ
uses just the exact evaluation to vector spaces.
Since d>a, in degrees ≥d on the right only c W occurs.
Moreover

    Ext^{>n}(V,Γ)=0,          Ext^{>t}(T,Γ)=0,        t≤n+d.

The first assertion follows by adjunction, since
n=h+max(b,d+1). For the second,
mapping J₁ M to projectives costs h. For the kernel the
three tests of X⊠E are against A⊗H, X⊠i(R) and A⊠ΨR.
Their bounds are b+h+1, d+h and b+max(h,a), using the
arrow sequence as in the linked note. Adding one
to these bounds gives at most t. One can check by
separating h≥a and h<a. Finally t≤n+2≤n+d.

Now put

    T' = Ω^{n+d} T,             V' = Ωⁿ V.

The actual witness is the middle term U of a nonsplit
short exact sequence

    0 → V' → U → T' → 0.                                                (4)

We will see there is exactly one line of such classes.
This formulation shifts the two ends before taking
the extension, so the regular vanishing follows at once.

## 4. Why exact rows suffice

We check that every row for T,T, for V,V and for T,V
is exact through position t−2. We use three elementary
rules.

* For tensor products the row is the direct sum, over
  splittings of its degree, of tensor products of the two
  rows. This follows by tensoring projective resolutions.
  Exactness through the given position on either side
  suffices since the complexes are nonnegative over k.
* If a resolution comes from a short exact presentation
  by two modules, take the cone of a lift to projective
  resolutions. Its terms split into the resolution of the
  middle module and that of the kernel one place later.
  This is a termwise split short exact sequence of complexes,
  so it remains exact after taking any row. It is enough
  to prove exactness for both pieces.
* The exact inductions J_l preserve projectives and
  identify Ext out of induced objects by adjunction.
  The analogous facts apply to the join.

First check the rows of X,X. For the induction of a
projective D at either end of the join, mapping from X
compares

    [M,D] → [M,D] ⊗ [M,M]

by the inclusion along 1, up to exchanging the factors.
It is injective, leaving the copy along x one degree
later in the long exact sequence. These identifications
are natural in D. Thus the rows at each end are shifted
copies of the given ones. For an induction in the middle
we have just the tests from M⊠M, shifted one degree.
The first two rules prove the assertion for X,X.

For V,V apply the first rule to L,M and induce at the
second end. For T,T use the two terms presenting T.
Against J₁ D the comparison is

    [M,D] → [X,X]⊗[E,i(D)] = [X,X]⊗[M,D]

along 1, so the same argument applies with c in place
of x. Against the middle induction one tests X⊠E against
its resolution, shifted by one. The rows for E,E are
exact in the required range. Indeed resolve E by the
tensor of the resolution of M with the resolution of
the source simple of a single arrow, using the first
rule again.

For T,V the second end contributes only its middle
entry when testing from T. Resolve V by inducing tensor
resolutions of L,M. Their image at the middle is the
tensor of the restriction of the first resolution under
r and the image of the second under Ψ. The former is
a projective resolution of X since rB=A. Thus the
tests from X⊠E are sums of tensors of

    a row for X,X        and        Extⁱ_H(E,ΨP_•),

where P resolves M. The second complex is in nonnegative
chain degrees. The rows of X,X already suffice for the
conclusion. In this argument we only use the tensor
formula for Ext into the actual entries, with no claim
that Ψ takes projectives to projectives.

### Applying the lemma

For r>0 splicing at the target and shifting at the
source now gives surjections

    Extʳ(T,T) → Extʳ(T',T'),         Extʳ(V,V) → Extʳ(V',V')

and isomorphisms

    Ext^{r+d}(T,V) → Extʳ(T',V').                                       (5)

Indeed the initial degree r+d in the last assertion
is at least two. The final degree in each use of the
lemma exceeds the respective regular bound. Concretely
we transport a class α by requiring

    α' δ_source = δ_target α,

where δ is splicing the chosen syzygies. Products are
in composition order. The equation determines α'
uniquely in the indicated positive degrees by dimension
shifting at the source. It also proves compatibility with
the two actions by associativity.

In particular (5) transports c⊗g to a generator z of
Ext¹(T',V'). By (3) the actions on this line from the two
source diagonal groups span Ext^{r+1}(T',V') independently
in each positive degree r. Indeed in degree a they are
the two columns (x,x),(x,0) up to nonzero signs, and
otherwise all groups at issue are zero. As the diagonal
maps are onto, this also proves that no diagonal class
was lost. At zero the identity of V' spans the target
by its action on z.

We have [V',T']=0. Choose the resolution of V induced
at the second end and the resolution of T supported
off that end, as above. Then this assertion follows
by adjunction. Minimal resolutions work as well by
passing to summands. The [three long exact sequences](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md#4-why-the-extension-has-no-positive-self-ext)
applied to (4) now give Extⁱ(U,U)=0 for i>0. Explicitly,
mapping (4) to T' identifies [U,T'] with [T',T'].
Mapping it to V' in positive degrees gives the mixed
groups modulo the second column. The connecting map
on mapping U to (4) is the first column modulo the
second. It is onto at zero and invertible above zero.

Finally M has infinite projective dimension. Otherwise
the length of its minimal resolution is at most h, by
testing against the regular module. Apply (2) with A=B=M,
s greater than that length and r=a. Even for a=1 the
injectivity proof applies since we assumed row exactness
also at i−j=1 through the length h≤t−2. This contradicts
x≠0. The second end of U is that of V',
a syzygy of L⊠M. Its restriction to R has infinite
projective dimension. Evaluation at this end followed
by restriction preserves projectives. Thus U cannot be
projective.

If we have [M,J]=k in degree zero in place of a line,
induce to R[J] as in [the proof for a tree](2026-12-25-131219-three-copies-of-a-circle-and-a-comparison-in-just-two-degrees.md#the-same-construction-inside-a-tree).
The induced resolution is exact since higher Tor of J*
against M vanishes by duality. Its restriction is the
original resolution. The same adjunction therefore
identifies (1) before and after this step, as well as
preserving self-Ext and the regular bound.

## 5. Direct inputs

### Kronecker and the hereditary construction

For the [twisted trivial extension of Kronecker](2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#two-arrows-with-no-appeal-to-translation-theory)
let M=M₀ and use subscripts for successive times.
Every map M→R has image in the square-zero dual ideal.
As a right R-module Hom_R(M,R) is the k-dual of the
preceding point M_{−1}. Thus the duals of the homology
groups in (1) for i=0 are Extʲ_R(M,M_{−1}). These
are all zero by the two-step calculation at distinct
points. All other rows vanish by self-injectivity.
This computation does not add any layers to R.

More generally in [the hereditary construction](../../representation-at-infinity/notes/2026-12-25-135029-two-syzygies-on-a-hereditary-category-and-all-the-modules-they-give.md#2-the-transpose-of-the-embedded-regular-module)
write M=MZ for a point Z on a Hom- and Ext¹-orthogonal
orbit. Keep the notation C,H,j,σ of that construction.
Only the row at i=0 is needed. Here as right modules

    Hom_R(MZ,R)=Ext¹_H(jσ⁻¹ Z,H)

inflated from H, by formula (6) there and the twist.
Tensor this module with the resolution made by splicing
the presentations of jσ^m Z at all times m≥0. The maps
joining consecutive presentations become zero, since
they have image in the square-zero ideal times the next
projective in the direction of the differential. Within
each pair the cokernel and kernel respectively are

    Ext¹_C(σ⁻¹ Z,σ^m Z),           Hom_C(σ⁻¹ Z,σ^m Z).

Indeed dualize the projective presentation of jσ⁻¹ Z
by H and use its zero Hom to H, just as for (4) there.
Both groups vanish. Thus each pair is already exact.
One may start with the same tree and the original line
at its leaf. No threefold permutation is necessary.

### Graded self-injective algebras

Take [the graded input](2026-12-25-132914-the-first-five-projectives-for-a-graded-self-injective-algebra.md#1-inputs-beyond-the-local-case)
directly. Thus Λ is a nonnegatively graded self-injective
algebra, S is concentrated in degree zero with a line
at a vertex, [S,S] over Λ₀ is k and every map S→Λ has
image in strictly positive degrees. Let σ precompose
actions with multiplication by q^r in degree r, where
q has infinite order. Use R the algebra of Λ-diagrams

    Y → V ← σY,               M=(S,S,1,1).

In particular no degrees are reduced modulo a period.
Write I(Y)=(Y,Y⊕σY,inc,inc) for induction at the first
vertex and J(V)=(0,V) for induction at the second.
Let P be an integer-graded projective resolution of S
over Λ, obtained by lifting homogeneous top generators.
All generators have nonnegative degrees. Write
d:P→σP for the chain map scaling a homogeneous vector
of degree r by q^r. It lifts the identity of S.

The sequence

    0 → J(S) → I(S) → M → 0,

with inclusion (1,−1) at the target, has a lift
J(P)→I(P) given there by (1,−d). Mapping the sequence
to M compares [S,S] over Λ with itself by 1−σ. Indeed
the source induction reads S and the target induction
reads S, and precomposition subtracts the twisted
action. On generators of positive degree r, σ acts
by q^r on the corresponding maps to S. The degree-zero
part of P resolves S over Λ₀ since the generators
have nonnegative degrees. Thus the only kernel and
cokernel are the two constant lines. This proves
[M,M]=k⊕kx with |x|=1.

For any Λ-projective D we have

    Ext¹_R(M,J D) = Hom_Λ(S,D),
    Ext¹_R(M,I D) = Hom_Λ(S,σD),

and zero in all other degrees including Hom. For the
first calculation use the sequence above and injectivity
of D. For the second the map on ordinary Hom is

    f ↦ (f,−σ f),          with quotient (a,b) ↦ σ a+b.

This also proves the regular bound h=1. The resolution
of M obtained by the cone of J(P)→I(P) therefore has
only one row to test. It is the cone of the chain map

    Hom_Λ(S,P) → Hom_Λ(S,σP),         f ↦ σ f−d f.

On the part with image in degree r this is multiplication
by 1−q^r under the underlying vector space identification.
Every r occurring here is strictly positive. Indeed
maps to unshifted projectives take values in positive
degrees by hypothesis, and the shifts of the generators
are nonnegative. The map is therefore an isomorphism in
each position, and the row is exact.

The **same scaling** has now done both jobs. On maps
to S the one degree it cannot remove gives the first
extension. On maps from S into projectives that degree
never occurs.
