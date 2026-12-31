# Every finite rigidity length over split local symmetric algebras

Date: 2026-12-31T21:32:10+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

## Result

Fix any field k and any positive integer t. There is a finite-dimensional
**split local symmetric** k-algebra B and a cyclic indecomposable
nonprojective right module M with a periodic minimal resolution of rank
one such that

    min { i > 0 : Extⁱ_B(M,M) ≠ 0 } = t.

One can require the least period to be any odd prime r > 2t+1 different
from the characteristic. In that case the dimensions for i>0 are

    [i ≡ 0] + [i ≡ t] + [i ≡ −1] + [i ≡ −1−t]     (mod r).

In particular Γ = End_B(B ⊕ M) is connected split basic with two simple
types and satisfies

    domdim Γ = max {grade L : L simple} = t+1,
    min { i > 0 : Extⁱ_Γ(DΓ,Γ) ≠ 0 } = t.

This gives the full positive range starting at two for dominant
dimension at this simple count. A local algebra of dominant dimension
at least one is self-injective. Its indecomposable projective is an
injective since there is a nonzero projective-injective. Thus the simple
count for unbounded finite dominant dimension is the least possible.

The construction uses cochains on a free cyclic quotient of an odd
sphere. A change by one character is made at each step of the resolution.
Over the cover only two cohomological degrees survive. The ordinary
trivial extension adds the reflected degrees shifted by one. Choosing
the dimension of the sphere controls all four residues.

## Cochains with a cyclic action

Work first over a field K containing a primitive r-th root ζ. Use an
odd integer n≥3. Take an ordered finite simplicial model Y of an
n-sphere with a free action by G = ℤ/r preserving the order on each
simplex. Order on the vertices of each simplex compatible with all its
faces suffices. We allow distinct simplices with the same vertices,
even repeated vertices, using face maps. The construction also works
with an equivariantly homotopy equivalent complex in place of Y. Assume
G acts trivially on top cohomology. For example use the join of
(n+1)/2 circles, each an r-gon with G acting by rotation, followed by
barycentric subdivision. The action is free, and each rotation is
homotopic to the identity through rotations.

Put X = Y/G. Give each vertex in X a lift to Y. Label an edge [01]
by g₀₁ in G when its lift from the chosen first vertex ends at the
translate by g₀₁ of the chosen second vertex. Then g₀₂ = g₀₁ + g₁₂
on each triangle. We choose the lifts so the edges of label zero
connect all vertices of X. Over a splitting field one can just lift
a spanning tree. An equivariant choice for descent will be given below.

Use ordinary simplicial cochains of X with coefficients K and the cup
product

    (bc)[0…p+q] = b[0…p] c[p…p+q].

Write δ for alternating coboundary. The face identities give δ²=0,
associativity and the graded Leibniz rule. Let W be a complement to
the coboundaries in the space of functions on the zero-labelled
edges, where coboundaries are restricted to these edges. Equivalently
split the injective difference map from vertex functions modulo
constants to this space. Use the following dg subalgebra C.

* C⁰ consists of constants.
* C¹ consists of cochains restricting into W.
* All higher cochains are retained.

Closure follows immediately from the grading. Write hₐ[ij]=ζ^(a gᵢⱼ),
ηₐ=hₐ−1 as a one-cochain, for a in G. Then ηₐ lies in C¹ and

    δηₐ + ηₐ² = 0.

On a q-cochain c let ψₐ multiply each value by hₐ[0q], interpreted as
one for a vertex. These maps act on C by graded algebra automorphisms,
with ψₐψ_b = ψ_{a+b}. For a,b in G put

    δ_{a,b}(c) = δc + ηₐ c − (−1)^q c η_b.

These are differentials. On the first and last face the coefficients
in the alternating sum become hₐ[01] and (−1)^(q+1) h_b[q,q+1],
respectively. The middle faces are unchanged. This gives

    ψ_s δ_{a,b} = δ_{a+s,b+s} ψ_s,      ψ_s ηₐ = η_{a+s} − η_s.       (1)

For all a,b,

    H^q(C, δ_{a,b}) = K   if a=b and q=0 or n,
                      0   otherwise,                                 (2)

where the first line requires a=b in both degrees. Indeed, for the
full cochains reduce by (1) to δ_{a−b,0}. This is the character
subcomplex on Y. Lift the cochain by multiplying its value by
ζ^((a−b)g) if the first vertex of the lifted simplex is at translate g.
The first face contributes precisely the indicated factor. The
character projections split the cochain complex since r is invertible,
and cohomology upstairs is trivial as a G-representation in the two
stated degrees and zero elsewhere. Passing from C to full cochains
adds an acyclic quotient in degrees zero and one. On zero-labelled
edges every δ_{a,b} acts on vertex functions by their ordinary
difference, an isomorphism modulo constants onto the removed part.
This proves (2).

## The finite local algebra before symmetrization

Adjoin x of degree one to C with relations

    x² = 0,        xc = (−1)^q cx + δc       for c in C^q.

The resulting algebra A has underlying space C ⊕ Cx. For example act
on the free left C-module C ⊕ Cx by the indicated rule, with
x(cx)=(δc)x. The derivation rule verifies the relations and applying
to 1 proves independence. It also has the form C ⊕ xC. Set xₐ=x+ηₐ.
By the same triangular change of basis A = C ⊕ Cxₐ = C ⊕ xₐC.
Each xₐ squares to zero and

    xₐ c − (−1)^q c x_b = δ_{a,b}(c).                                 (3)

Equation (1) gives graded algebra automorphisms σ^s taking c to ψ_s c
and x to x_s. They send xₐ to x_{a+s} and have σ^r=1.

Let R be this graded vector space with the associative product

    v * w = v σ^q(w)     for homogeneous v of degree q.

The degree-zero part is K, so R is split local. Set u_i=x_{−i} for
every integer i, viewed in R. Then u_i * u_{i+1}=0. The following
equalities refer to ordinary left and right multiplication in R.

    ker L_{u_i} = im L_{u_{i+1}},       ker R_{u_i} = im R_{u_{i−1}}.    (4)

Indeed the left map is multiplication by x_{−i} in A after σ. In A
both left and right multiplication by any xₐ are exact square-zero
maps by the two direct sums above. On degree q the right map in R is
right multiplication in A by x_{q−i}. The preceding map on degree
q−1 uses exactly that same element. This proves both identities.

Let B = R ⋉ DR be the ordinary trivial extension, a split local
symmetric algebra via evaluation of the dual component at 1.
Regard the u_i as elements of B. Left multiplication on DR is dual
to right multiplication on R. Thus (4) gives a minimal complete
projective resolution over B with all terms B, in which the map from
index i+1 to i is left multiplication by u_i. Its cokernel at zero is

    M = B / u₀ B.

It has simple top and is indecomposable. Its syzygies are the
corresponding quotients at successive indices, so its period divides r.


## Computing the two halves of self-Ext

Applying Hom(−,M) gives the map from term i to i+1 by right
multiplication by u_i. As a right R-module M is the direct sum of

    R/u₀R    and    DR/u₀DR.

On the first summand use C as the vector space of representatives.
Indeed u₀R=x₀A. In degree q right multiplication by u_i is represented
modulo x₀A by

    c x_{q−i} ≡ (−1)^(q+1) δ_{0,q−i}(c).

The same pair of indices occurs in the incoming map at degree q−1.
Thus for i>0 the contribution in degree q is H^q(C,δ_{0,q−i}).

To compute the second summand dualize its complex. The terms are
left R-modules

    D(DR/u₀DR) ≅ ker R_{u₀} = R * u_{−1} ≅ R / R * u_{−2}

by (4). Represent this last quotient again by C, since in degree q
we quotient by A^{q−1} x_{q+1}. The outgoing chain map at i, given
by left multiplication by u_{i−1}, is represented on c in degree q by

    x_{1−i} ψ₁(c) ≡ δ_{1−i,q+2}(ψ₁ c) = ψ₁ δ_{−i,q+1}(c).

The incoming map at degree q−1 is δ_{−i,q+1} ψ₁. Since ψ₁ is
invertible, the homology here is H^q(C,δ_{−i,q+1}).

Consequently (2) gives, for all i>0,

    dim Extⁱ_B(M,M) =
        [i ≡ 0] + [i ≡ n] + [i ≡ −1] + [i ≡ −1−n]     (mod r).        (5)

We have used an ordinary module resolution throughout. In particular
the computation includes maps of *all* internal degrees. If n≡t and
r>2t+1 this has first positive term t. It proves nonprojectivity.
The least period is r since r is prime and (5) is nonconstant for
r≥5. In degree zero the same complete complex computes stable
endomorphisms, since projective factorizations extend across the
cosyzygy embedding into B. In particular M is a stable brick.

## Split descent over every field

Here are details giving the splitting assertion even without a primitive
r-th root in k. Write K=k(ζ) and identify H=Gal(K/k) with a subgroup of
G^× by h(ζ)=ζ^h, using the prime r to view G as a field. Choose m a
positive multiple of r−1 with

    n = 2m−1 ≡ t mod r,    n≥3.

This is possible since 2(r−1) is a unit modulo r. Form the join of
m circles as before, indexed in blocks by j in G^×. On circle j label
the vertices by a in G in cyclic order and let g act by

    (j,a) ↦ (j,a+jg).

The group H permutes the circles in each block by (j,a) ↦ (j/h,a),
so hgh⁻¹ acts by hg. Barycentric subdivision makes the actions
order preserving on simplices. This is the required free G-action
with a compatible H-action.

For each H-orbit of vertices of X choose one representative and a lift
fixed by the stabilizer. Indeed the fiber is an affine line over
the prime field of size r and the stabilizer acts by affine maps.
Averaging any point gives a fixed point since the stabilizer has order
dividing r−1. Transport these choices equivariantly. Then labels
transform by g ↦ hg.

For completeness we can always arrange connectivity of the zero-labelled
edges without altering the equivariant cohomology. Use the following
finite elementary expansions upstairs, retaining simplices with their
face maps. To connect two chosen lifts, choose an edge walk between
them. Shorten a segment of two edges to a new edge joining its endpoints
by adjoining that edge and one filled triangle on the two old edges
and the new edge. Order the three positions compatibly with the two
old edge orientations, which is possible for a path. Use a simple
path so that the three positions are distinct. This expansion retracts
onto the old space by collapsing the triangle across its new edge.
Take a separate copy of each new pair for *each element* of G ⋊ H,
attached along the translated old edges, with the copied ordering.
Even coincident endpoints present no ambiguity since the copies are
distinct simplices. The retraction can be taken equivariant. Freeness
of the G-action persists and there are no new vertices. Repeating
this construction gives an edge between the chosen lifts, in one of
the two orientations, whose image has label zero. Doing this along a
tree on the base vertices gives the stated connectivity.

Act semilinearly on cochains by the H-action on simplices and on K.
The complement W can be taken invariant by ordinary Galois descent
of vector spaces. Concretely the functions on a permuted finite set
have a basis of invariant vectors over K. On an orbit this follows by
using a k-basis of the fixed field of a point stabilizer and the
invertible matrix of its conjugates. The restricted differences of
invariant vertex functions therefore span the coboundaries on
zero-labelled edges, and an independent subset can be extended by
invariant functions to a basis. This argument does not divide by |H| in K.

All ηₐ are invariant, and all ψₐ commute with the semilinear action
because h(ζ^g)=ζ^(hg). Thus C, A, R, their distinguished elements and
the twisted products descend, taking x fixed. Trivial extension and
the cyclic quotient commute with scalar extension. This gives B,M
over k. The displayed exact complexes and the dimensions of Ext
descend by faithful scalar extension. The positive grading of R with
degree-zero part k and the square-zero dual ideal show that B remains
split local, and the top of M is k.

## Endomorphism algebra

The two summands B,M have simple top over a split local algebra and
are nonisomorphic indecomposables with endomorphism residue k.
For M the kernel of the action on its top sends the radical filtration
down one step and is nilpotent. There is a nonzero map B→M.
Consequently Γ is split basic, connected and has exactly two simple
types. Müller's formula gives domdim Γ=t+1, since B is symmetric.
The argument in [the seven-simple calculation](2026-12-31-211939-seven-simples-and-unbounded-finite-dominant-dimension.md#the-seven-simple-algebra-and-simultaneous-bounds)
applies verbatim. Only one simple has a nonprojective injective
envelope and it has grade t+1, while the other has grade zero. The
[finite Ext comparison, Section 3](../../homological-implications/notes/2026-09-18-214115-finite-tachikawa-transfer-and-doubled-first-obstruction.md)
for the symmetric algebra B and B ⊕ M gives the first positive regular
dual Ext in degree t.

### Every larger simple count

For any s≥2 one can require exactly s simple types with the same three
numerical conclusions. Increase the prime r so that r>s(3t+3).
For 0≤j≤s−2 set a_j=j(3t+3) and use

    V = B ⊕ ⨁_j Ω^{a_j} M,         Γ = End_B(V).

Every syzygy displayed is cyclic with simple top. They are pairwise
nonisomorphic by the period. In the stable category Ω is an equivalence.
Thus the dimension of Extⁱ from the j-th syzygy to the l-th is (5)
at i+a_j−a_l, read periodically using the complete resolution.
For j≠l this is zero for 0≤i≤t, by the spacing and the choice of r.
The stable endomorphism ring of the nonprojective part is k^{s−1}.
As above Γ is split basic and connected, domdim Γ=t+1 and the first
positive regular dual Ext is at t.

In fact all s−1 simple types belonging to those syzygies have grade
t+1. To see this, let S be any such simple right Γ-module and use
the complex C' = RHom_B(V,V) and the triangle
Γ → C' → C'_{>0} → Γ[1] from the finite Ext comparison. C' has an
injective representative obtained by applying Hom_B(V,−) to an
injective resolution. Each term lies in add Hom_B(V,B), which is
add D(Γe) for the idempotent e belonging to B. Thus RHom_Γ(S,C')=0
since Se=0. The first possible nonzero Ext from S to Γ is in degree
t+1 and there it is

    Hom_Γ(S, Extᵗ_B(V,V)).

The right action here is by precomposition and factors through the
stable endomorphism ring k^{s−1}. Each coordinate occurs by (5).
The remaining simple, belonging to B, occurs in the socle of D(Γe)
and has grade zero.

The [three-fold transfer](../../homological-implications/notes/2026-09-18-214115-finite-tachikawa-transfer-and-doubled-first-obstruction.md)
applied directly to B,M also gives a four-simple algebra of dominant
dimension t+1 with first positive regular dual Ext at 2t+2. Thus the
doubled finite obstruction is already realized at four simples.

## Scope

The constructions use a different finite-dimensional algebra as the
parameters vary. They give arbitrary *finite* rigidity windows in the
local self-injective cell of the two-simple problem. They do not
give a nonprojective self-orthogonal module over a local algebra or
determine the regular dual Ext window of a non-self-injective local
algebra.
