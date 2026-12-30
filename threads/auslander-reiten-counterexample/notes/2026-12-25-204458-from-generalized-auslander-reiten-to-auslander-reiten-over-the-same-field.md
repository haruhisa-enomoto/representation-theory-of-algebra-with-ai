# From generalized Auslander–Reiten to Auslander–Reiten over the same field

Date: 2026-12-25T20:44:58+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let k be **any field**, R a finite-dimensional k-algebra
and Z a finite left module with

    pd Z infinite,               Extⁱ_R(Z,Z⊕R)=0 for i>c,               (1)

where c≥0. This is the form of failure of generalized
Auslander–Reiten (GARC) used here. If one starts with
finite pd greater than a proposed vanishing bound, the
last map of a minimal resolution already contradicts
regular vanishing at that degree.

**Theorem.** From R,Z,c we can construct a finite-dimensional
ordinary k-algebra Γ and two modules U,V. Set

    h=c+1,                   n=8h+7.

There is one line of extensions

    0 → Ωⁿ V → K → Ω^{n+4} U → 0.                                      (2)

Any nonsplit one gives a module of infinite projective
dimension with

    Extⁱ_Γ(K,K⊕Γ)=0                  for i>0.

Here Ω is the kernel of a projective cover. In particular
this gives an Auslander–Reiten (ARC) counterexample over
the original field, with a change of algebra. The
construction uses no given ARC counterexample, no unit
of infinite order and no finiteness of the total space
of singular maps. No computation of the negative groups
of singular maps is required.

The converse as a construction across algebras is
immediate. Any ARC witness already satisfies (1) with
c=0. The theorem does not imply the two conjectures
agree on an individual algebra. In fact the
[twisted differential on a cycle](../../representation-at-infinity/notes/2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md)
separates them.

### What is new in the construction?

There are two uses of evaluation.

* The identity of a nonperfect object cannot factor
  through perfect objects. After adding a sink, this
  gives a **split projection of right module complexes**.
  Two copies remove all the unwanted degrees at once,
  leaving k in degrees zero and one. In particular
  this works when the discarded space extends
  arbitrarily far to the left.
* Once these two degrees remain, taking duals
  realizes their two coordinate forms on bimodules.
  We can use the [two actions on a periodic
  resolution](2026-12-25-192409-two-actions-on-a-periodic-resolution-from-a-finite-space-of-singular-maps.md)
  on tensor powers of a single ordinary algebra.

Finally we give a direct realization by one map into a
finite complex. The original construction in that reference
uses the extra assumption of finite total singular maps,
enlarges the algebra to implement coordinate forms and uses
ordinary realization of a connective dg algebra at the end.
Here the intermediate algebras are ordinary. We use complexes
of bimodules over them. For an input as special as a moving
hereditary point the [three ordinary quivers](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md)
remain simpler.

We use cochains, shifts [s] lowering degrees by s, and
write O for derived Hom and [A,B] for its cohomology in
all degrees. D denotes k-duality and ⊠ the external tensor
product over k. Products over algebras are derived, except
where the ordinary tensor is specified. All repository
results cited here have status proved/agent.

## 1. An injective with one distinguished line

Add a sink e to R using DZ as the incoming bimodule.
Write B for the algebra and X=D(eB) for its injective
there. Thus ordinary diagrams are maps DZ⊗_R W→L
with W over R and L over k, and X is the evaluation
map for W=Z and L=k. We have

    [X,X]=k,        eX=k,        top [X,B]≤h,       pd_B X infinite.     (3)

The first two facts follow by adjunction at e and the
last by restriction to R, which takes projectives to
projectives. For the bound use the triangle expressing
X by induction from Z and k, with the correction term
induced from DZ⊗ᴸ_R Z at the sink. This triangle follows
by evaluation at both vertices. The correction before
induction is D O_R(Z,Z) in degrees [−c,0], by dualizing
a projective resolution. Adjunction on all three terms
gives the bound c+1.

## 2. Where the identity splits

Write Xᵛ=O_B(X,B) and take the following B-bimodule
complex F, also denoting tensor with it by F,

    F = cone( X ⊠ Xᵛ → B ).

The map evaluates. Thus F has cohomology in [−1,h].
Testing from X on the left gives

    O_B(X,F)=0,                                                          (4)

since the test on the first term is
O_B(X,X)⊗ₖXᵛ≃Xᵛ and composition sends the identity
times a map to that map. The tensor formula here only
needs Xᵛ to have finite total cohomology.

On taking e on the left one gets a triangle of right
B-modules

    Xᵛ → eB → eF → Xᵛ[1].

**The first arrow is zero in the derived category.**
Indeed eB=DX, and tensor-Hom adjunction identifies this
arrow with

    Xᵛ ⊗ᴸ_B X → O_B(X,X) → k.                                           (5)

The first map is evaluation. The second evaluates at
eX=k and is an isomorphism. This identification follows
by applying a map X→B to the vector at e and letting
the result act on X. In complexes one uses resolutions
and the same counit.

Every degree-zero image of the first map in (5)
factors through a bounded complex of finite projectives.
For instance, use a bounded-above projective resolution
P of X with finite terms. The tensor of Hom_B(P,B)
with P has direct sums on diagonals and is the union
over the finite subcomplexes P^{≥−j} in its second
place. Evaluation on such a piece factors through it.
An invertible image would make X a summand of a perfect
object, impossible by (3). By [X,X]=k the map on degree
zero is therefore zero. Its other target groups vanish,
so (5) is zero over k. This proves the assertion.

Choose a retraction of eB→eF and let p be projection
onto eB using it. This is an endomorphism **before**
tensoring. Write

    W=eF⊗ᴸ_B X,                  W≃k ⊕ (Xᵛ⊗ᴸ_B X)[1].

On W the map p projects onto the indicated k. The
complex W can be unbounded below. Also

    F(X) ≃ X⊗ₖW,

by the canonical map F→X⊗ₖeF to coinduction at e.
To see it, F(X) is the cone of a map from
X⊗ₖ(Xᵛ⊗ᴸ_B X) to X. Coinduction after restriction
is the identity on both terms, even for an unbounded
multiplicity space, since eB is finite and eX=k.
It is therefore the identity on the cone in this sense.

## 3. Two copies retain exactly the line and its shift

Use C=B⊗B, P=X⊠X, f=e⊗e and J=X⊗ₖ eF as B-bimodule.
Use two maps F→J, namely the coinduction map u and
v=(1⊗p)u. Form the fibre T of the following map of
C-bimodule complexes,

    (F⊠F) ⊕ (F⊠F) → (J⊠F) ⊕ (F⊠J),
    (x,y) ↦ ((u⊠1)x − (v⊠1)y, (1⊠u)y − (1⊠v)x).

A fibre is a cone shifted by [−1]. We get

    H* T in [−2,2h+1],            O_C(P,T)=0,
    T(P) ≃ P ⊗ₖ E,                E=k u₀ ⊕ k v₁,       |u₀|=0, |v₁|=1.   (6)

The regular test is zero on **each** summand by (4),
since one copy of F remains. For the tensor calculation
use §2. On the multiplicities W⊗W the matrix becomes

    (x,y) ↦ (x − (p⊗1)y, y − (1⊗p)x).

Eliminating y leaves 1−p⊗p. This is invertible on
the complement of k⊗k and zero on that line. Its
fibre has the two stated classes. This calculation
can be made in the derived category of vector spaces
and tensored with P. All tensor products of the
possibly unbounded W here use direct sums, or
equivalently in this bounded-above situation one
can choose representatives bounded above and with
finite terms.

### Two coordinate forms without extra vertices

Put J′=P⊗ₖ DP as C-bimodule. Note P=D(fC) and
DP=fC. For every degree,

    O_{C⊗Cᵒᵖ}(T,J′) ≃ D(fT ⊗ᴸ_C P) ≃ DE.                                (7)

Indeed apply coinduction on the left and duality on
the right. The specialization of J′ at P is P, and
a map specializing on multiplicities to a linear
form on E is precisely the corresponding class
in (7). This last statement also follows by taking f,
since fP=k and [P,P]=k.

Choose maps α,β:T→J′ of degrees 0,−1 corresponding
to the forms dual to u₀,v₁. All choices so far can
be made using finite data. In particular (5) implies
an actual splitting in the bounded derived category
of finite right modules. Maps of fixed degree between
bounded finite complexes can be computed on a finite
initial segment of a projective resolution, retaining
a cokernel at a sufficiently low cut. Tensor tests in
a specified degree likewise use only a finite segment
when the other argument is bounded. We do not have
to construct a basis of W.

## 4. Keep a period on one copy and kill it on the other

Let L be the ordinary oriented cycle of an even length

    l≥n+2,

with all paths of length two zero. Number the vertices
modulo l, with arrows i→i+1. Write S for the simple at
zero, e₀ for the idempotent there and I₀=D(e₀ L).
The radical of each projective is the next simple.
The projective at i is also the injective at i+1. Thus

    [S,S]=k[t],         |t|=l,           [S,L] concentrated in degree 0.

Write σ₁ for the identity and σ₀ for the exact functor
setting all arrows to zero. The latter factors through
the semisimple algebra of vertices. Both fix S, with
actions t↦t and t↦0, respectively.

Put

    B₄=C⊗C,         X₄=P⊠P,        A=B₄⊗L,         M=X₄⊠S.

We construct a bounded finite A-bimodule complex H
with the following properties,

    H* H in [−5,4h+2],      H* H(M) in [0,1],      O_A(M,H)=0,           (8)
    [M,H(M)] = { (r,s)∈k[t]² : r(0)=s(0) }.                              (9)

On the common constant w=(1,1), precomposition by
t^m gives (t^m,t^m) and the action through H gives
(t^m,0) for m>0. Here [M,M]=k[t] by (3). The two
independent columns are the purpose of (8)–(9).

### The two cycle actions

Use the construction in [§4 of the periodic comparison](2026-12-25-192409-two-actions-on-a-periodic-resolution-from-a-finite-space-of-singular-maps.md#4-a-coefficient-for-a-periodic-resolution).
We include the maps to specify every term and upper
bound. Write

    T₀=T⊠T,          T₁=J′⊠T,         T₂=T⊠J′,
    a=α⊠1, b=β⊠1 : T₀→T₁,            c′=1⊠α, d=1⊠β : T₀→T₂.

The maps have degrees 0,−1 in both pairs. Each T_i
has zero test from X₄ by (6). After tensoring with
X₄ these are the two coordinate forms in either
position of E⊗E, with X₄ as common factor. Choose
complexes and simultaneous closed representatives,
for instance using projective sources.

Here is how the formula works. Use the first
coordinate form a to leave v₁⊗E as kernel. The
second form b sends it isomorphically to E. These
two maps can therefore draw a projective of the
right cycle. In the row where we want exactly one
generator, also test the other factor, alternating
its two forms along the cycle.

For λ=1,0 form K_λ over A on both sides. At left
cycle vertex i and right vertex j use the cones

    i=0, j even          cone(T₀ → T₁ ⊕ T₂[−1])    by (a,d)
    i=0, j odd           cone(T₀ → T₁ ⊕ T₂)        by (a,c′)
    i≠0, j=i             cone(T₀ → T₁)             by a
    i≠0, j=i−1           T₁
    elsewhere            zero.

From every T₀[1] summand use b to the T₁ summand
one column back. These are the right arrows. From
the diagonal T₀[1] use λ b to T₁ one row forward.
These are the left arrows. All other entries are
zero. All compositions of two arrows vanish and
the arrows are chain maps. The left row at zero
is identical for both kernels, with its right L
action. Every entry is in degrees [−5,4h+1] on
cohomology by (6), using h≥1, and all entries
still have zero test from X₄.

For clarity, after applying X₄ on the right B₄
side we can calculate on the displayed maps between
graded spaces, suppressing the common X₄. This
substitution is simultaneous. Indeed the diagram
of T₀ to T₁,T₂ has only arrows from a source to
sinks. Homotopies comparing the individual closed
maps with their representatives on specialization
give the comparison of diagrams by the two-term
induction presentation, as in [the proof for two
factors](2026-12-25-192409-two-actions-on-a-periodic-resolution-from-a-finite-space-of-singular-maps.md#2-arbitrary-operations-on-one-of-two-factors).
The operation drawing these cones with arrows
from shifted sources to targets is functorial on
diagrams and respects their objectwise quasi-isomorphisms.
Equivalently put the chosen homotopies into the
off-diagonal entries of the cone comparisons.

Write u,v for u₀,v₁. Reading the kernels in shift
[1] and representing cokernels in T₁ gives

    position          kernel part         cokernel part
    0, j even         vu                  v
    0, j odd          vv                  u
    i≠0, j=i          vu, vv              zero
    i≠0, j=i−1        zero                u, v.

Indeed the kernel is the intersection of the two
indicated kernels when i=0. The mixed vector
mapping to both summands is uv for j even and
uu for j odd. Each remaining nonzero image lies
in only one summand. This gives the cokernel entries
over every field.

Each right arrow identifies a kernel basis with
the cokernel basis one column back, in matching
degrees. Thus the cohomology in each degree is
right L-projective, with just one top generator
in column zero, namely vu at (0,0), of degree
zero. Sending the idempotents of the regular
bimodule with left arrows scaled by λ to the
diagonal vu cycles respects both actions. Its
right arrows go to the indicated u vectors.
After tensoring with S on the right this is an
isomorphism, since projective cohomology tensors
without higher Tor. Consequently we have a
natural map

    X₄ ⊠ σ_λ(N) → K_λ(X₄ ⊠ N)

which is invertible on S. The maps agree in the
common row zero. The bimodule comparison is used
here in order to know the actions on extensions.

### Gluing the constants

Let I₀⊗e₀(−) denote coinduction after restriction
in the left L factor. Take

    H = fib(K₁ ⊕ K₀ → I₀⊗e₀K₁),

by the difference of the coinduction maps, using
the common row. This gives the first bound of (8).
To see O_A(M,H)=0, first test all left L entries
from X₄. They all give zero. Then use the resolution
of S, or derived adjunction for the tensor product.
All targets before that resolution are bounded.

At M, H gives X₄ times the fibre of S⊕S→I₀
by the two socle inclusions with opposite signs.
This proves the second bound in (8). Testing from
M now gives the fibre of the two constant terms
k[t]²→k at the level of cohomology, since the map
is onto. Restriction to the two branches thus gives
(9). Precomposition acts on both entries. For the
action through H the two natural comparisons give
σ₁,σ₀, proving the assertion about w.

## 5. An ordinary algebra for a mixed tensor calculation

Here is a general device used in the last step.
Let H be a complex of bimodules from A₂ to A₁
for ordinary finite-dimensional algebras, with
bounded finite cohomology. Let M₂ be a finite
A₂-module such that H(M₂) has bounded cohomology.
Take integers a≤b with

    H* H in [a,b],             H* H(M₂) zero below a.

Choose a bounded-above projective resolution of H
over A₁⊗A₂ᵒᵖ, with finite terms and starting at the
top b. Cut it below a, keeping the cokernel in
position a. This is a finite representative W of H.
It has the useful property

    Tor^{A₂}_i(Wʲ,M₂)=0                   (i>0, all j).                  (10)

Only j=a requires proof. The discarded tail
together with the projective term at a resolves
this cokernel as right A₂-module. Tensoring gives
the cohomology of H(M₂) in positions a−i. This
is zero by assumption. In particular a finite
lower bound on two complexes suffices for using
the ordinary tensor throughout the recipe.

Suppose a≤−1. Put r=−a, m=b−a. Use the ordinary
algebra D_m for the line 0→1→⋯→m with consecutive
composites zero. Regard W[a], in degrees 0 through
m, as one ordinary (A₁⊗D_m)–A₂ bimodule L_W.
The desired algebra Γ has modules

    a module N over A₂, a complex Y⁰→⋯→Yᵐ over A₁,
    and a chain map     W[a] ⊗_{A₂} N → Y.                              (11)

This tensor is ordinary. Equivalently the block
algebras are A₂ and A₁⊗D_m with off-diagonal
bimodule L_W from the first to the second.

For a finite A₁-module M₁ take the following two
ordinary Γ-modules,

    U = (0, M₁ in position 0),        V = (M₂, L_W ⊗_{A₂} M₂, id).

Thus U is induced from the complex end. By (10)
V is the **derived** induction from M₂ as well
as the ordinary one. Write [−,−] for Ext when
the arguments are modules. Then

    [U,U]=[M₁,M₁],                [V,V]=[M₂,M₂],       [V,U]=0,
    Extⁱ_Γ(U,V) = [M₁,H(M₂)]^{i−r}.                                     (12)

The last formula respects the two end actions,
up to the signs of shifts.

Indeed the simple at 0 over D_m has resolution
with the projective at j in position j, through m.
Mapping this resolution to a line diagram gives
exactly its complex, with the usual totalization
for a complex of diagrams. Tensoring the resolution
with a projective resolution of M₁ proves the first
and last calculations by adjunction. To see the
second action on the last one, apply the line
calculation to L_W tensored with a projective
resolution of M₂. Its total complex is precisely
the one defining H(M₂)[a]. This is functorial on
chain maps of resolutions. The other two facts
in (12) follow by adjunction at the first block.

Assume further that O_{A₁}(M₁,H)=0. Then maps
from U to any projective induced from the A₂-end
vanish in **every** degree, by that same calculation.
The regular bound of V is at most that of M₂.
The regular bound of U is at most m plus that
of M₁ by the tensor resolution on the line.
These assertions are about ordinary projective
targets. The off-diagonal bimodule need not be
projective on the right.

## 6. The one nonsplit extension

Apply §5 with both algebras A, both modules M and

    a=−5,           b=4h+2,             r=5,          m=4h+7.

The regular bound of M is at most 4h by (3) and
the injectivity of the projectives of L. Thus the
regular bounds in (12) are at most n=m+4h.

Here is why the comparison survives the shifts in
(2). Take projective resolutions of U,V by induction
as in §5. All terms of that of V induce from the
A₂-end. Thus all tests from U to these terms vanish.
Also each term in the resolution of U is supported
on the line block. Up to and including position
n−1 in **either** resolution all tests from the
same module to those terms vanish in every degree.
Indeed one uses tensor resolutions, ordered by
total position, and the term in position j on
the cycle is the projective at j modulo l.
The first one admitting a map from S is at l−1,
which is greater than n−1. There are no higher
maps to projectives on that cycle. For V use
adjunction and (10). The assertions hold also
for minimal resolutions, by taking summands.

Put U′=Ω^{n+4}U and V′=ΩⁿV. For i>0 we obtain

    Extⁱ(U′,U′)=Extⁱ(U,U),       Extⁱ(V′,V′)=Extⁱ(V,V),
    Extⁱ(U′,V′)=Ext^{i+4}(U,V)=[M,H(M)]^{i−1}.                           (13)

For the diagonal comparisons shift the target
through the projective resolution. For the first
n steps use the preceding vanishing. In any
further step j≥n the tested degrees i+j and
i+j+1 exceed the regular bound. Shift the source
by the usual dimension shifting. For the mixed
comparison start in degree i+4 and shift the
target by n with the all-degree vanishing. The
products are transported by these identifications.
Indeed the connecting maps are composition with
the defining extension of each syzygy. A transported
class composed on the right with the source
extension equals the original class composed on
the left with the target extension. Apply this
identity twice and use associativity.

In addition [V′,U′]=0 including Hom. The resolution
of V induced from M has all terms induced from
the source, hence all its terms have zero Hom to
every module supported on the line. This holds
on the minimal resolution too and on its tails.
The module U′ is supported on the line.

Now (9) and (13) say Ext¹(U′,V′) is a line, giving
(2). Write z for a nonzero class there. For every
i>0 the map

    Extⁱ(U′,U′) ⊕ Extⁱ(V′,V′) → Ext^{i+1}(U′,V′)
                     (p,q) ↦ z p − q z

is an isomorphism. In degrees i=jl>0 the two
columns are proportional to (1,1),(1,0) with
nonzero factors, independently of the field.
In the other positive degrees both sides are
zero. At i=0 the identity hits z. Thus all
positive self-Ext of K vanishes. For instance,
applying Hom in the two variables of (2) gives
in degree i>0 a short exact sequence with the
cokernel of the preceding map at i−1 on the
left and its kernel at i on the right, by the
reverse vanishing. See also [the ordinary
two-column argument](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#6-the-conclusion).

The positive regular vanishing follows from the
bound n and (2). Restriction to the A₂-end takes
projectives to projectives. The restriction of K
there is a syzygy of M of order n up to projectives,
of infinite pd since [M,M]=k[t]. Thus K has
infinite pd. All nonzero choices of z give
isomorphic K since scalars act on V′.

## 7. Scope of the reduction

The only properties of the input used after §1
are (3) and X=D(eB). The proof separates the
general fact about one line of singular maps from
the construction of the periodic comparison.
In particular we may start with any nonperfect
proper object Z over a proper connective dg algebra
having proper self and regular derived Hom. The
[ordinary realization for the cone of evaluation](2026-12-25-143954-one-positive-self-extension-on-the-orbit-over-every-field.md#4-returning-to-ordinary-modules)
preserves properness of the object and its regular
dual, full faithfulness on ordinary derived maps
and the cone of evaluation. The identity survives
in that cone by the argument of §2 with finite cell subcomplexes
of a semifree resolution in place of finite truncations.
A high syzygy in the resulting ordinary bounded
derived category therefore satisfies (1). Indeed
the cone is bounded above by the bounds on the
regular dual, the object and its self-maps.
On passage to a module with no positive regular
Ext its positive groups are exactly ordinary
positive Ext as in the cited argument.

For ordinary input no such realization is used.
The two types of auxiliary quiver have different
roles. The circle of radical-square-zero arrows
makes the first projective which S can see occur
arbitrarily late. The finite line of the same
arrows computes a specified complex just by Ext
from its first simple. The construction of H
still needs the two contractions in §4. They
permit the second action on a period to vanish
while all regular tests in (8) remain zero. Simply
setting arrows to zero in the original cycle
would lose that property.
