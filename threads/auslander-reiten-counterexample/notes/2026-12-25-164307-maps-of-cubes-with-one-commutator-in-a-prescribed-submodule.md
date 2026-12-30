# Maps of cubes with one commutator in a prescribed submodule

Date: 2026-12-25T16:43:07+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

For Kronecker, one may specify the final algebra
for the Auslander–Reiten conjecture by maps between
two diagrams. There is a source arrow i across which
the maps need not commute. The difference δ around
its square has to satisfy

    d δ = 0,                       a δ = b δ,

where a,b are the Kronecker arrows and d is the
differential. At the intersection of the two
sink faces the maps must be zero.

Here is the version for general algebras, including
all orientations of a graph with one cycle. It is a
variant of the [tensor cube](2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md).
Instead of a line in a module one can start with a
**surjection from a module of finite projective
dimension with a unique map up to scalars** and no
higher Ext to the given module. This allows the
source to be attached along a whole tree. The same
construction works for the [growing sequence over
every field](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#4-the-input-over-every-field-consists-of-ordinary-modules).
All repository proofs used here have status proved/agent.

## 1. The construction

Use finite left modules over a finite-dimensional
algebra R over k, and brackets for all Ext including
Hom. Suppose that for a≥1 and h≥0

    [M,M] = k·1 ⊕ k·x,      |x|=a,            Ext^{>h}(M,R)=0,
    Hⁱ I_R(M,M)=0 for i>−2a−3,       I_R(M,M)=RHom_R(M,R) ⊗ᴸ_R M.

Take a surjection ε:P→M with pd P=p finite and
[P,M]=k·ε. Put K=ker ε. One option is P=Re if
dim eM=1 and eM generates M.

Use the three triangular algebras

    B = ( R    0 ),         A = ( k   0 ),          A′ = ( k   0 ).
        ( M*   k )              ( P   R )                ( K   R )

The star means linear duality. Use t for the sink
of B, s for the source of A and A′. Thus B-modules
have a map Y→M⊗Y_t and A-modules have a map
P⊗Y_s→Y. Unsubscripted Y in these two formulas is
the old R-module. Put

    D=B⊗B⊗A,                 D′=B⊗B⊗A′ ⊂ D,               w=t⊗t⊗1.

The final algebra Γ has as representations

    two D-modules Y,Z and a D′-linear map f:Y→Z with w f=0.              (1)

Here both modules are restricted to D′. This just
requires commutation except for the map i:P⊗Y_s→Y
in the third direction. For that map the commutator

    f_old i_Y − i_Z (1⊗f_s)

has to vanish on K⊗Y_s, or equivalently to factor
through M⊗Y_s. There is no choice of a factorization
since ε is onto. This condition and the zero at w
are imposed with the other coordinate actions retained.

### The witness

Take the B-injective L at t and the A-module E with
space k at s and structure map ε:P→M. Put

    N=L⊠L⊠E,         b=max(h,a+1,p+1),         n=3b.

The symbol ⊠ denotes external tensor product.
Given any Y, write Y° for the quotient killing the
corner w. Put Y=ΩⁿN. Form any nonsplit extension of
D-modules

    0 → D⊗_{D′} Y° → Z → Ω^{n+2a}N → 0.                                 (2)

Take the map (1) sending y to 1⊗ȳ followed by the
inclusion. **This is an ordinary ARC counterexample.**
There is one line of classes in (2), so the nonsplit
choices give isomorphic objects of (1). Any larger
common shift also works.

## 2. Why the commutator gives the two independent classes

Write an A-module as (V,Y,i), with i:P⊗V→Y.
Induction of its restriction to A′ has source V
and old module

    (Y ⊕ P⊗V) / ⟨ (i(z),−z) : z∈K⊗V ⟩.

Indeed this is exactly the pushout required for its
maps into any A-module. The map (y,z)↦(y+i(z),ε(z))
identifies this quotient with Y ⊕ M⊗V. The structure
map is now (i, ε⊗1). Call this operation ρ.
It is exact. With S the simple at s, we have

    ρ W = W ×_{S⊗W_s} (E⊗W_s).

In particular

    F(Y)=D⊗_{D′} Y° = (π⊠ρ)(Y),

where π deletes the first two sink coordinates when
both are t. This deletion is exact, since at w we
have a submodule. By the induction adjunction (1)
is exactly an arrow F(Y)→Z. Thus Γ is finite, with
D twice on the diagonal and F(D) as the only other
nonzero block.

Let j denote inclusion from R into A with source zero,
and r restriction to R. The source has pd S≤p+1 by
its projective cover, which has kernel jP. Applying
Hom into E to this presentation gives [S,E]=0 by
the hypothesis on ε. Since E has submodule jM with
quotient S, we get

    [E,E]=[M,M],               Ext^{>max(h,p+1)}(E,A)=0.

Indeed j is exact, left adjoint to r and preserves
projectives. The bound uses rA=R⊕P and the bound h
for maps from M to every finite-pd module. The latter
follows by shifting into a finite projective resolution.
Also

    I_A(E,E) ≃ I_A(jM,E) ≃ I_R(M,M).

The first equality follows from perfection of S and
[S,E]=0. For the second use RHom_A(jM,A)=RHom_R(M,rA)
and evaluation

    RHom_R(M,R) ⊗ᴸ_R rA → RHom_R(M,rA),

an isomorphism since rA is perfect over R, by testing
on finite projectives. Tensoring over A with E gives
rE=M on the right of the first tensor expression.
In particular P need not be projective.

Since S is injective and E_s=k, the pullback gives

    [E,ρE]=[E,E] ×ₖ [E,E].

On the diagonal map g:E→ρE the actions of x give
(x,x) and (x,0). The first uses g after x. The other
uses ρ(x) after g, and the second summand factors
through extensions of vector spaces. In addition
Ext^{>b}(E,ρ A)=0 by the pullback sequence (the
right term is injective and b≥2).

## 3. The corner and the common shift

These steps are included to check where the two
different triangular algebras enter. Put T=L⊠L, and
write J for the simple projective of B at t. Then

    [L,L]=k,                  [L,J]=k in degree a+1,
    [T,T]=k,                  [T,πT]=k·p₀ ⊕ k·c,           |c|=2a+1,

where p₀ is the quotient. These follow by applying
Hom from L to J→L→M⁰ and from T to the corresponding
corner sequence, as in [deletion of a product
corner](2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md#3-deleting-a-corner-of-a-product).
The superscript zero means extension by zero at t.
The regular Ext of L is bounded by b by testing on
the part at t and the remaining R-projective. The
same tests bound Ext from T to the regular module
and its deletion by 2b.

Write I_π for finite-component Hom with π applied to
the target resolution, and similarly for F. For
l=−2a−3 the bounds are

    top I_B(L,L)≤a+1,              top I_π(T,T)≤l+a+1.

Indeed the cone of I_B(L,J)→I_B(L,L) is I_R(M,M),
by restriction to R and removal of the contractible
target part at t in the resolution of M⁰. Its source
is [L,J] on cohomology. For π, tensor this arrow
with itself, and bound the cone by changing one factor
at a time. The identification with I_π is the
[corner calculation on resolutions](2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md#3-why-the-same-lists-apply-after-shifting).
By the pullback in §2 we have top I_ρ(E,E)≤a, since
the resolution at s is homotopy equivalent to k,
so the two terms with coefficients E and S there
can use full Hom. It follows that

    top I_D(N,N)≤2(a+1)+l<0,        top I_F(N,N)≤l+2a+1<0.

The regular bounds for N into D and F(D) are at most
3b by the external products. These are precisely the
bounds of the [common shift argument](2026-12-25-155402-a-cycle-of-complexes-for-a-one-sided-ext-calculation.md#3-the-bound-needed-by-the-cube).
For clarity, the quotient of maps on resolutions by
finite-component maps preserves shifts by syzygies
with both actions, and agrees with full Hom in
nonnegative degrees here. After shifting the two
ends, finite-component maps have no positive
cohomology by the regular bounds, so the quotient
still computes positive Ext.

Thus the extension space (2) is the degree 2a+1 part
of [N,F(N)] = [T,πT]⊗[E,ρE], spanned by c⊠g. The only
further positive comparison in [the inclusion
test](2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md#4-one-inclusion)
uses the two columns (1,1) and (1,0) up to signs,
hence is invertible. The bound 3b gives vanishing
against the regular module in positive degrees.
The identity of N survives in the quotient, so N
has infinite projective dimension. Evaluation at Y
in (1) sees a nonprojective module and preserves
projectives. This proves the assertion.


## 4. A cone on a tree

Take a finite connected acyclic quiver Q with one
undirected cycle and cut one edge c of the cycle
to leave a spanning tree T₀. Use the [twisted
differential](2026-12-25-153807-a-constant-diagram-on-any-finite-category-with-the-cohomology-of-a-circle.md#2-the-elementary-quiver-calculation)
with a unit q of infinite multiplicative order.
Thus R has a square-zero differential at every vertex.
Every arrow commutes with it except c, where
Y(c)d=q dY(c). For M take the constant line with
d=0. The two-term calculation in that link and
[the two resolution tests](../../representation-at-infinity/notes/2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md#2-both-tests-from-one-projective-resolution)
give a=1 in the degree convention of §1, h=1,
I_R(M,M)=0.

Choose P to represent compatible vectors on the tree,
ignoring the additional differentials. Explicitly
put one generator u_i at each vertex and impose
only the relations

    b u_i = u_j               for b:i→j in T₀.

Map each generator to 1 in M. The kernel is generated
by the remaining relation c u_i−u_j and the d_i u_i.
Indeed imposing all of them gives exactly M by reducing
paths. There is a resolution

    0 → ⨁_{b:i→j in T₀} R e_j → ⨁_i R e_i → P → 0

with the indicated relation columns. To see injectivity
first work over kQ. Use the usual path-quiver
resolution of the constant line, retaining only
the tree edges among the relation columns.
The map remains injective by restriction to a direct
summand of the domain. Now induce to R. This is exact
since R as a right kQ-module is the sum of a free
rank-one module and a twist of one, by the rule for d.
Applying Hom into M gives precisely the difference
map from vertices to tree edges. It is surjective
with kernel k. Hence [P,M]=k·ε and p≤1.

Here are all the additional instructions to pass
from the differential quiver to (1).

* In the first two directions add a sink receiving
  a compatible family of maps from all vertices,
  killing the differentials.
* In the last direction add a source mapping to
  every vertex by i_j, commuting on the tree only.
* Require maps between the two resulting cubes to
  be zero at the double sink, and to commute except
  possibly at i_j. There the differences δ_j have
  to be a compatible family on the **whole** quiver
  and satisfy d_j δ_j=0.

The last condition is exactly commutation on K.
Indeed tree compatibility is automatic and its
extension over the cut edge is the missing relation.
The module N is constant with zero differential
on the entire cube. Use indices 6,8.

For Kronecker oriented from 1 to 2 keep one arrow
in the tree. Then i₂ is determined by i₁, and
the extra sink map out of 1 is determined by the
one out of 2. We obtain the two equations in the
introduction.

### The corners and the growing sequence

For the [hereditary embeddings](../../representation-at-infinity/notes/2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md#4-how-to-expose-a-corner-in-any-hereditary-ambient-category)
the moving Kronecker representation is generated by
the line at its initial vertex. The same is true
after induction at the corner since induction
preserves surjections and takes the corresponding
projective to the ambient one. The differential on
the induced representation is zero. Thus the option
P=Re works throughout, with e this vertex.

For the [all-field input](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#4-the-input-over-every-field-consists-of-ordinary-modules)
the module L₀ has one line on each of the four
blocks. Its socle is the simple on the Q block.
Indeed the restriction to each block is simple,
and the successive maps p₀,t,q₁ on the three
successive pairs are nonzero. To see that this
also tests submodules in the ordinary presentation,
restriction to each block is given by the corresponding
idempotents by adjunction to the induced generators.
A submodule supported on one block would therefore
give a morphism of diagrams which is an isomorphism
there and zero elsewhere. The nonzero outgoing arrow
excludes this at P,E,H, already on the maps of the
vertex complexes. The last block is a submodule
by directedness. Hence Dₖ L₀ is generated by the
line at the Q vertex. On placing it at the bottom
of the [finite complex](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#1-a-rule-for-an-arbitrary-complex-of-bimodules)
this property persists. Again P=Re works, with
the indices from that construction.
