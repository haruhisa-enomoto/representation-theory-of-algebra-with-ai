# Finite windows for tensor operations and their cones

Date: 2026-12-26T10:46:33+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Finite-dimensional algebras can follow two kinds of orbits. If the orbit
terminates, count the nonzero steps. If it is an orbit of a symmetry
with pairwise orthogonal translates, the orbit can put the original
derived morphisms faithfully in a singularity category. We give ordinary
algebras for both, starting with tensor operations on representations.
All modules are left modules unless marked otherwise. All tensor products
between independent factors are over k. Write [X,Y] for graded derived
maps, with [X,Y]ⁱ=Hom(X,Y[i]). Use cochain complexes.

For orientation, the lowering operation of §4 comes from the
[336-dimensional construction](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md)
as expressed by the [tensor Casimir formula](2026-12-24-020401-the-reduced-tails-of-all-finite-projective-resolutions-in-dimension-336.md#1-a-scalar-action-in-the-derived-category).
The question here is how to go from an operation to an ordinary algebra
without finding a multiplication table for that operation by hand.
The proof gives no size optimization or upper bounds on all other
resolutions. It does not require any earlier failure of a conjecture.

## 1. Two returns through a square-zero extension

Let B be finite dimensional of finite global dimension, V a B-module
and N a finite B-bimodule. Form Λ=B⋉N, F=N⊗ᴸ_B−. For any finite B-module
Y let IY denote inflation. In the derived category of B we have

    B⊗ᴸ_Λ IV ≃ ⊕_{r≥0} Fʳ V[r].                                     (1)

One proof uses the triangle I F V → Λ⊗ᴸ_B V → I V → . After base
change to B, the map
V→B⊗ᴸ_Λ IV has the canonical augmentation back to V as retraction.
Thus the result splits as V plus (B⊗ᴸ_Λ I F V)[1]. The argument
applies to every bounded-above complex. After r steps the remainder
has cohomology in degrees ≤−r. The maps of the split summands into
the original object give (1), since in each fixed degree the partial
sum is eventually an isomorphism. The derived identity for the first
term of the original triangle follows by resolving V over B, using
that N is a Λ-module by inflation.

It follows that IV has finite projective dimension iff Fʳ V eventually
vanishes. Indeed on termination the original induction triangles give
perfection by backwards induction. For every r with Fʳ V nonzero, (1)
has cohomology somewhere in degree ≤−r, forcing pd IV≥r. This proves
both assertions without minimality assumptions. More explicitly, if
S=B/rad B then the full Betti spaces are read by applying S⊗ᴸ_B−
to (1), since N is in the radical of Λ.

Now take two finite-global-dimension algebras B and D, and ordinary
bimodules giving derived functors U from B to D and W from D to B.
Put Λ=(B×D)⋉(U⊕W), denoting the bimodules by the same letters.
The even powers on the B side give (WU)ʳ. Thus arbitrarily long
eventually vanishing orbits of the composite on finite B-modules give
infinite little finitistic dimension. The use of two steps permits the
composite to be an entire complex of operations.

## 2. Finite windows

Let R be a unital filtered k-algebra with R₀=k, R_i finite dimensional,
R_i R_j⊆R_{i+j}, and union R. Here R_i denotes a filtration bound.
Let B_m be the algebra with vertices 0,…,m and block R_{j−i} from
i to j for i≤j, with ordinary multiplication. This is directed, hence
has finite global dimension by induction on the vertices. For an
R-module V define V(m) by placing V at each vertex with the given
actions. Identity links act as identities.

Assume the class of finite R-modules being used has the following property.

    For m≥h, derived induction from 0,…,h up to 0,…,m
    takes V(h) to V(m) by its counit.                                  (2)

Only the particular m used below is necessary. For enveloping algebras
of finite-dimensional Lie algebras 𝔤 with the degree filtration,
h=dim 𝔤 works on every V. Here are details. Write z for the identity
link and homogenize the ordinary Chevalley–Eilenberg resolution.
In position i use the vertex-i projective tensored with Λⁱ𝔤⊗V.
On an exterior list use the alternating differences of multiplication
by x on the free factor and z times the action of x on V. The usual
bracket terms use z[x,y] in place of [x,y] (the bracket is an exterior
entry and z multiplies the free factor). At level j this is precisely
the subcomplex of the ordinary resolution with coefficient in R_{j−i}.
The differential squares to zero by the Lie relations. Filter it by
total degree (coefficient degree plus i). By PBW the associated graded
is the polynomial Koszul resolution tensored with the vector space V
in total degrees ≤j, with V at the augmentation in total degree zero.
This proves exactness levelwise. All projectives used have indices
≤h, so induction gives exactly the longer resolution. The same proof
works whenever there is such a filtered free resolution, for example
the [bounded forbidden chain criterion](../../auslander-reiten-counterexample/notes/2026-12-25-001249-ordinary-localizations-and-morita-equivalence-suffice-for-arc.md#why-the-finite-directed-algebra-suffices).

## 3. A finite complex of tensor operations

Suppose we have a complex of R-bimodules in degrees −a,…,0.
Each term is free of finite rank as a right R-module. On the i-th
term the left action is a matrix representation ρ_i of R preserving
the filtration. The differentials are matrices d_i with entries in
R_{b_i} satisfying d_i ρ_i(x)=ρ_{i+1}(x)d_i. Let L denote tensor
with this complex. Set m=h+Σ b_i and B=B_m. The following construction
uses two ordinary bimodules as in §1. Their composite satisfies

    WU(V(m)) ≃ (LV)(m)                                                 (3)

whenever the cohomologies of LV satisfy (2). Repetition of a complex
is termwise. The formula applies also to complexes when the same
cohomology condition holds, by truncation.

To see this let t_{−a}=0 and t_{i+1}=t_i+b_i. In a B-representation X
read the i-th operation at positions t_i,…,t_i+h. More explicitly,
at position j of the smaller algebra B_h use rank(ρ_i) copies of
X_{t_i+j}, with block x acting through the entries of ρ_i(x).
Map to the next list by the entries of d_i from level t_i+j to
level t_{i+1}+j. The matrix identities are identities in the relevant
blocks, so this is a complex of B_h-modules for **all** X. This rule
is exact in X entrywise. On V(m) it gives (LV)(h).

Let J be the line −a→⋯→0 with every consecutive product zero.
Our list is an ordinary module over D=B_h⊗J, giving an exact functor
U. Its bimodule is its value on B with the right action by right
multiplications. It is projective on the right. The algebra D has
finite global dimension by tensoring the resolutions of the split
vertex simples. Let e select 0,…,h in B and s be the right simple
of J at 0. Use the ordinary B–D bimodule

    W = Be ⊠ s.

The projective resolution of s is the row of right projectives
e_{−a}J→⋯→e₀J with maps the arrows. Exactness follows since each
radical at a positive distance from the start is the preceding
simple. Derived tensor with s reads the given list as its actual
complex. Applying Be⊗ᴸ_{B_h}− then extends the window by (2), proving
(3). To justify the composite, factor W through B_h⊠s over B_h,
which is free on its left side, and use associativity. In particular
no unproved flatness of Be is needed.

**Consequence.** Suppose there are nonzero finite V₀,V₁,… with
LV₀=0 and LV_n a nonempty finite sum of shifts of V_{n−1} for n>0,
and the V_i satisfy (2). For the one ordinary Λ above

    2n ≤ pd_Λ I(V_n(m),0) < ∞.

Indeed (WU)ⁿ yields a nonzero sum of shifts of V₀(m), and one more
return kills it. The same conclusion of infinite little finitistic
dimension holds with arbitrary unbounded finite termination lengths
if all intermediate cohomologies satisfy (2). This follows by applying
(3) to successive complexes.

## 4. Lowering symmetric powers in every rank

Let k have characteristic zero, E=k^r with r≥2 and R=U(𝔤𝔩(E)).
Take V_n=Symⁿ E. Write X_{ij} for the matrix units, z₀=Σ X_{ii}
for the central Lie element. On E*⊗V consider the two natural maps

    C(ε_j⊗v) = Σ_i ε_i ⊗ X_{ij}v,
    b_V = C − 1⊗(z₀+r−1).

Here ε_i is the dual basis. These are equivariant for the diagonal Lie
action. For C this follows by contracting the two Lie actions against
the trace pairing with a minus sign since X_{ji} ε_l=−δ_{jl} ε_i.
Alternatively commute X_{ab} across the formula using
[X_{ab},X_{ij}]=δ_{bi} X_{aj}−δ_{ja} X_{ib}. Thus b defines a map of
free right bimodule terms with identical left action matrices from the
coproduct. These preserve the PBW filtration and b has entries of
filtration ≤1. Take the two-term complex L with b in degrees −1,0.

On polynomials in variables x_i the operator C factors through
contraction as follows.

    E*⊗V_n ──c──→ V_{n−1} ──j──→ E*⊗V_n,
    c(ε_j⊗v)=∂_j v,          j(w)=Σ_i ε_i⊗x_i w.

Indeed X_{ij}=x_i∂_j. Both arrows are equivariant. For n≥1 the reverse
composite cj=(n+r−1)1 by Euler's formula. Thus b vanishes on the
copy j V_{n−1} and is invertible on ker c. At n=0 the contraction is
zero and b is invertible since r≥2. We have proved

    LV₀=0,        LV_n ≃ V_{n−1} ⊕ V_{n−1}[1]   (n≥1).                (4)

This argument uses neither complete reducibility nor a decomposition
into highest weights. For r=2 it is the familiar selection of the
smaller of the two Clebsch–Gordan summands, as in the rank-two
calculation cited at the start. The full matrix Lie algebra supplies
the integer n intrinsically by its trace element.

**Exact dimensions.** Put h=r² and m=h+1. The algebra in §3 has
(m+1)+2(h+1)=3h+4 simple labels. With V_n repeated on the B side,

    pd_Λ I(V_n(m),0) = 3n + h + 1.                                    (5)

In fact the resolution of §2 is minimal because each differential
decreases the generating vertex by one. Thus each nonzero repeated
module at either length has pd h. The i-th even return, 0≤i≤n, is the
binomial sum of shifts 0,…,i of V_{n−i}(m) by (4). Before including
the bar shift its largest Tor degree against the semisimple quotient
is h+i. Add 2i in (1). At the following odd position apply U. For
n−i>0 its answer is a sum of a disk (an isomorphism between the two
positions) on ker c and two single-position terms on V_{n−i−1}(h).
Thus its pd over D before the shifts is h+1 by the simple resolutions
of the line. For n−i=0 there is just a nonzero disk, so the pd is h.
Adding i and 2i+1 gives the largest value at i=n, as stated. All these
values occur as direct summands after base change, so no cancellation
between different returns is possible.

There is a further way to read the same construction. Write Y_n for
I(V_n(m),0). For 0≤j≤n and l=n−j the whole graded space [Y_n,Y_j]
is the sum over b=0,…,l of binomial(l,b) copies of
[V_j(m),V_j(m)] shifted in map degrees **up** by 2l+b. For j>n
it is zero. This follows by adjunction from (1), since the odd terms
are on the other block. On the B block the resolution of §2 computes
ordinary Lie cochains with Hom coefficients, hence compares the
repetitions exactly as over R. Distinct symmetric powers are orthogonal
in every degree because z₀ has distinct scalar values on them and
composition on the two sides by a central element agrees on derived
maps. In particular high positive self-Ext vanishes uniformly above h
even though (5) is unbounded. Every Y_n is a brick by its
degree-zero endomorphisms (the symmetric powers are absolutely simple since
the diagonal weights separate monomials and matrix units connect them
in characteristic zero).

This also computes a failure of [Auslander's condition on vanishing
of cohomology](../../extension-conjecture-mechanism/LEDGER.md#auslanders-condition-on-vanishing-of-cohomology).
Over Λᵒᵖ keep the source DY₀ fixed and take targets DY_n. Their Ext
equals Ext_Λ(Y_n,Y₀) by exact duality. It is zero below 2n, nonzero
at 2n and 3n+h, and zero above 3n+h. Indeed the top trivial-coefficient
Lie cohomology is k. The differential into the volume line is zero
because tr(ad x)=0 (left and right matrix multiplication have the
same trace), as follows by evaluating on a basis. Thus for this fixed
brick even the first nonzero degree tends to infinity among pairs
having eventual vanishing. Both bricks in each pair have positive
self-extensions bounded above in degree by h.

## 5. A disjoint orbit instead of a terminating orbit

Here is the second use of (1). Suppose B has finite global dimension
and F is given by a bimodule inducing a Morita autoequivalence, with
inverse functor F⁻¹. Take a finite B-module X with

    [Fⁱ X,X]=0    for every nonzero integer i.

Then for Λ=B⋉N the module IX has bounded derived dual, and the maps

    [X,X] → [IX,IX] → S_Λ(IX,IX)

are isomorphisms, where S denotes singular maps. Indeed (1) and
adjunction give the first comparison, with inverse restriction.
Projection of Λ onto N gives an isomorphism of left Λ, right B
bimodules Λ≅Hom_B(Λ,N) by multiplication followed by projection.
The two entries are N and Hom_B(N,N)≅B by the equivalence. Hence
the derived dual of IX restricts to O_B(X,N), bounded. Put
P=O_Λ(IX,Λ), where O is derived Hom. Then

    P ⊗ᴸ_Λ (Λ⊗ᴸ_B FⁱX) ≃ O_B(X,N)⊗ᴸ_B FⁱX ≃ O_B(X,F^{i+1}X) = 0

for i≥0 by perfection of X and disjointness. Tensor the induction
triangles of §1 with P. They identify P⊗ᴸ_Λ IX with
P⊗ᴸ_Λ I(FⁱX)[i] for every i, hence with zero by the uniform upper
bound before shifting. The ordinary-to-singular comparison triangle
now gives the second assertion. This is the module case of the
[orbit duality argument](../../auslander-reiten-counterexample/notes/2026-12-25-115112-a-moving-exceptional-object-gives-infinite-grade-without-lifting-a-predecessor.md#1-shift-the-ideal),
without requiring an exceptional object.

For rank one take R=U(𝔤𝔩₁)=k[t], B=B₁, and the line with t=1.
An automorphism t↦qt acts on the two levels, for q of infinite order.
Its iterates are disjoint by the same central-element argument using
the fully faithful calculation on repetitions in §2. The self-maps are
k in degrees 0 and 1, since the line has its linear resolution over
k[t]. More generally (1) gives for n≥0

    Ext^j_Λ(IX,I FⁿX) ≅ [X,X]^{j−n}.

Only the n-th summand contributes. Thus for a **fixed two-dimensional
source** and two-dimensional targets all bricks, Ext is one-dimensional
in degrees n and n+1 and zero elsewhere, violating Auslander's condition.
The same source has infinite pd by (1), but all self-Ext and regular Ext
above one vanish by the two comparisons, so GARC fails at cutoff one.
Its first self-extension is a specific obstruction to ARC for this source.

This IX is exactly the graded Kronecker circle used in
[the two graded tests](../../auslander-reiten-counterexample/notes/2026-12-26-104633-one-graded-object-a-symmetric-algebra-and-an-infinite-family.md). With the bimodule N in internal
degree one and B in degree zero the two-step hereditary resolution
gives the uniform generator bound of that note. Its subsequent scalar
gluing uses extra input, including the sign local system for the symmetric
example. Neither terminating nor disjoint orbits alone imply all these
properties.
