# Two loops at the sink, one return map and the global Milnor fibre

Date: 2026-12-16T16:57:58+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

All rings and categories are over a field k. The sink t in the
[original five levels](2026-12-12-gorenstein-symmetry-simplified-proof.md#five-levels) has a simple
projective P=A e_t. The occurrence of two copies at one position,

    dim Hom_A(P,F P) = T₀(t,t) = 2,

has a consequence for the [zeta pairing](2026-12-16-165136-a-nondegenerate-zeta-pairing-when-all-ordinary-euler-numbers-are-zero.md).
We do not modify any arrows, equations or substitutions in A.
The argument works for a directed base whenever the multiplicity at
a sink is at least two. One can also use any fixed positive power
of F. In the last section we use F² for a realization directly by
Auslander–Reiten translation on periodic Gorenstein-projectives.

## 1. A universal pairing

Use the notation V=T_A(C), W=T_A(Q), 𝒟=L_A(Q), L X, R Y of the
zeta calculation, for C inducing the chosen functor F. There is a
**fixed** simple right 𝒟-module H of finite coefficient type with
the following property.

Let Λ be any finitely generated unital k-algebra, possibly
noncommutative, and let M∈Mat_a(Λ). There is a fully faithful exact
functor

    Λ-mod_fd → 𝒞₊,                 Z ↦ U(Z)

preserving simple objects and reflecting all subobjects, with a
natural derived tensor formula

    H ⊗ᴸ_𝒟 U(Z) ≃ [ Z^a ─M→ Z^a ].                                   (1)

Here M acts on columns by the left action on Z, and the two terms
are in homological degrees 1 and 0. The subobject assertion means
the image is closed under subobjects, and the functor identifies
the subobject posets of each object. No fixed finite bound on the
coefficient ranks of U is asserted.

In particular the same fixed 𝒟,H work in every number of variables
and at every degree. If S=k[z₁,…,z_b] and f is a homogeneous polynomial
of degree d>0, there is a flat family of left modules U over S with
pairwise nonisomorphic absolutely simple fibres, for which

    (H⊗ₖ S) ⊗ᴸ_{𝒟⊗ₖ S} U ≃ S/(1−f).                                 (2)

Its finite coefficient presentation can be taken affine-linear in
the parameters. Formula (2) holds before specialization, retaining
scheme structure. At a point with f=1 both Tor₀ and Tor₁ have
dimension one, and away from this hypersurface both vanish.
The two modules are perfect in each fibre. The pairing thus sees
a hypersurface even though each individual perfect class is zero.

## 2. The two loops

Choose two distinct loops at t, indexed 1 and 2. On the c-graph
start with the one-dimensional right module supported at t with
c₁ acting by 1 and all other edges by zero. Induce it to V. The
underlying right A-module is e_t A. Take the unique simple quotient
Y given by [the induction argument](2026-12-16-164741-a-tensor-nilpotent-extension-of-the-scalar-graph-and-its-successive-quotients.md#3-the-one-direction-versions).
Then

    Y e_t=k,              c₁ acts there by 1,
                          the other c-loops act there by 0.

Indeed the inducing line survives and already gives the whole
component at t. In particular Y is nonnilpotent. Its A-endomorphism
ring is k since the line generates over A. Put H=R Y, simple by the
Serre quotient in the zeta calculation.

For a finite-dimensional space Z′ give X=P⊗ₖ Z′ a W-action by
letting q₁,q₂ act as any two operators D₁,D₂ on Z′ and taking the
other edge actions zero. Such an action always exists: specifying
the A-linear map X→F X is free on the t-component since P=A e_t.
There the two entries are precisely D₁,D₂. There are no higher
Tor groups over A between Y and X, and Y⊗_A X=Z′. The return
operator on this space is D₁ alone, by its formula Σ c_e⊗q_e.
Thus

    H ⊗ᴸ_𝒟 L X ≃ [ Z′ ─(1−D₁)→ Z′ ].                                 (3)

The second loop is unconstrained by (3).

## 3. Keeping all morphisms and all subobjects

The following elementary matrix observation lets the second
loop record the modules without affecting the return. Choose
generators z₁,…,z_b of Λ as a k-algebra. Use N coordinates, with
the first and last reserved and enough interior coordinates for
an a-block and b disjoint pairs. Define operators on Z′=Z^N.

* D₂ sends each coordinate j>1 identically to j−1 and kills the
  first.
* D₁ sends the first coordinate identically to the last and kills
  the last. On the interior a-block use 1−M. On each of the b
  pairs use the strictly upper triangular block with entry z_i.
  Set all other entries to zero.

The two matrices over Λ generate the entire matrix algebra.
In fact D₂^{N−1} D₁ is the first diagonal matrix unit E₁₁. Then

    E_{ij}=D₂^{N−i} D₁ E₁₁ D₂^{j−1}.

Isolating the b entries of D₁ now gives all coefficients. Thus
X is restriction of a module along a surjection W→Mat_N(Λ).
The restriction is fully faithful and closed under submodules
and quotients. No nonzero subquotient has nilpotent edge action,
as even the identity is a sum of nonempty words.

Consequently (5) of the [zeta calculation](2026-12-16-165136-a-nondegenerate-zeta-pairing-when-all-ordinary-euler-numbers-are-zero.md#2-the-two-length-categories)
keeps all morphisms between these modules. For instance a map to
a later F^m X′ must land in X′ since the quotient is nilpotent.
All subobjects of L X are obtained by intersecting with X, as in
that calculation. Every submodule of X has the form P⊗Z₀^N for a
unique Λ-submodule Z₀⊂Z, by the matrix units. Thus U(Z)=L X has
the asserted properties. Finally 1−D₁ on every block outside
the a-block is invertible, so (3) gives (1).

The result is functorial in the module Z. In particular one can
specify at once both a representation problem, by Λ, and a
separate matrix of operators on each represented object, by M.
Up to the invertible blocks this is the differential of the
derived pairing with a single opposite simple.

## 4. Families and the fibre of a homogeneous polynomial

The same argument works over a commutative parameter algebra S for
Z=S with the regular action. Use Λ=S and keep the parameter action
on the right in the construction. X is finite free over S and
U=𝒟⊗_W X is S-flat by the colimit (4) of the zeta calculation.
Every stage there is finite free over S, using projectivity of C
on the right and the repeated vertex sums. Base change to every
residue field and every extension field therefore gives the
corresponding construction. The absolutely simple and separation
assertions follow by the matrix units and the b entries recording
all the coordinates. Presentation (3) works over S: the telescope
and the dual bases extend by scalars, and X is projective over
A⊗ₖ S, so that the derived coefficient product is again the
ordinary one. The same telescope gives formation of the derived
pairing compatibly with arbitrary base change, using the two-term
complex of free modules on the right.

The scalar choice M=1−f proves (2). Here 1−f is a nonzero polynomial
so the differential is injective over S. To make all defining
matrices affine-linear as well, take a finite acyclic directed
graph with source and terminal vertex whose weighted paths sum
to f, using a separate chain per monomial with its coefficient
and the variables as edge weights. In a topological order let B
be its strictly upper triangular weighted matrix with input rows,
e the initial basis row and b the terminal basis column. Then
e(1−B)⁻¹ b=f. Replace M by

    [ 1−B   b ]
    [   e   1 ].

Eliminating the invertible block gives 1−f, so the complexes
remain equivalent over S. This proves the affine-linear claim.
In particular, on the affine family the zeroth Fitting ideal
of the zeroth Tor module is (1−f), also in positive characteristic.
For example f=z₁^p in characteristic p retains the thickening of
the point z₁=1 of order p.

Over ℂ the hypersurface in (2) is the **global Milnor fibre** of f
for f nonzero. Its monodromy is already explicit. The family f(z)=s
over s∈ℂ* is locally trivial by choosing a d-th root of s and
multiplying the fibre at one by it. Following one positive circuit
of the base acts on the fibre by z↦exp(2πi/d) z. Algebraically the
same calculation is the scalar μ_d-action on (2). Equivalently one
may use M=s−f in the pairing over k[z₁,…,z_b,s,s⁻¹] to recover the
whole family over the punctured line. This constructs the fibre
as a parameter scheme of the derived pairing. It makes no
identification of its topological cohomology with a Tor group.

## 5. A return between periodic Gorenstein-projectives

Here is an intrinsic stable-category form in a single ordinary
counterexample to Gorenstein symmetry. In this section write F₁
for the original one-step embedding and use F=F₁² for §§1–4.
Take the [sphere construction](2026-12-16-124643-the-periodic-category-of-the-sphere-has-one-sided-serre-duality.md) using the sphere
of dimension p+1. Choose first a bound l≥1 for the degrees of
maps in the base dg category D_fd(L) between modules in its
heart, using smoothness and the finitely many simple pairs.
Take p even with p/2>l+2. Now take d sufficiently large for
this sphere with d≡1+p/2 modulo p. This d is the gluing shift
and is independent of any polynomial degree. The
[periodic embedding calculation](2026-12-16-124905-periodic-syzygies-with-exponentially-growing-auslander-reiten-translates.md#1-a-periodic-image-of-the-whole-heart)
gives, writing J for Laurent extension,

    Hom(JX,JY) = Hom_A(X,Y),           τ² JX ≃ J F X,                (4)

for finite A-modules, naturally on their maps. Here Hom denotes
stable maps of Gorenstein-projectives and τ is the relative
Auslander–Reiten translation, namely the right Serre functor
followed by shift −1. Indeed the T-degrees of maps
between heart objects lie in [0,l] and [d−l,d] by the
[zero-action calculation](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md). Neither interval contains a
positive multiple of p, so no other term contributes in degree zero.
The translation is J F₁ followed by the shift d+p−1 on these
objects. Twice that shift is a multiple of p and is removed using
the Laurent generator on the free extensions. The choice of even p avoids signs on its powers. The resulting ordinary algebra has finite left and
infinite right regular injective dimension.

There are two fixed periodic stable bricks

    G=J P,                       K=J(Dₖ Y),

where Dₖ is k-duality, with Hom(G,K)=k. Use projective-free
representatives as ordinary modules. Their least syzygy period is
p by the same periodic embedding calculation. The dual of the
right coefficient structure of Y gives ψ:F(Dₖ Y)→Dₖ Y. Indeed
dualizing Y→Y⊗_A Q uses Dₖ(Y⊗_A Q)=C⊗_A Dₖ Y. Fix the resulting
map b:τ² K→K. For X=P⊗Z′ let a:JX→τ² JX be the map from its
two q-operators. Consider the linear operator

    T_a(u)=b τ²(u) a            on Hom(JX,K).

By (4) and evaluation at t this is the dual of D₁. Thus the
dual of (3) is literally the two-term complex of **one minus
this operator on stable maps**. All the families in §4 can be
read using these fixed two bricks and b. A vector of maps into a
second translate is the varying datum. In particular the equation
u=b τ²(u) a for a nonzero stable map u cuts out f=1 on geometric
points. The determinant of the linear system gives its scheme
structure up to a constant unit.

There is also an unpaired consequence. Consider objects consisting
of G^{⊕l} with a map a:G^{⊕l}→τ² G^{⊕l}, with morphisms v satisfying
τ²(v) a=a′ v. Their subobjects on summands are the subspaces of
the multiplicity space invariant under all coefficient matrices
of a. Indeed the endomorphism ring of G is k and the coefficients
are taken in a basis of Hom(G,τ²G) from (4). Thus §§2–3 give fully
faithful exact embeddings of all Λ-mod_fd into these objects.
Here exactness is the one on underlying multiplicity spaces with
the intertwining operators. Simple objects in the image remain
simple in this category of maps.

For any projective scheme of finite type over k one can even choose
a single such a and a rank r for which the scheme of invariant
rank-r summands is that scheme. Start with the [invariant subspace
presentation](2026-12-16-125749-every-projective-scheme-occurs-inside-a-stable-object-of-any-given-charge.md#2-invariant-subspaces-as-a-source-of-projective-schemes),
using its given space Z, operators z_i and rank r₀. Use the matrices
in §3 and r=N r₀. The matrix units force any invariant rank-r
subbundle of Z^N to be N copies of the same subbundle of Z, which
is invariant precisely under the specified z_i (take the other
block constant). This is functorial on arbitrary parameter schemes.
The maps use only stable morphisms in a single category of periodic
Gorenstein-projectives. The universality here concerns objects
equipped with such a map, not a classification of the undecorated
indecomposable modules.
