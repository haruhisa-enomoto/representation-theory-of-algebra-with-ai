# The leading rank of Ext on a pair of maps

Date: 2026-12-24T15:08:06+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

For the symmetric algebra obtained by
[adding loops at one socle](2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md)
we have a product formula for the dimensions of Ext spaces.
It extends to **the ranks of the maps between those spaces**,
even changing both arguments at once. For one argument this
uses triangles. For two arguments we separate the actions
near the ends of a word in a resolution.

## 1. Result

Use the notation there: A is symmetric, c is the idempotent
of a one-dimensional simple T, s its trace-dual socle
element in rad² A, C=A/(k s), dim Ext¹_C(T,T)≥2. On Γ
there are r≥100(dim A)² new loops at c, killing the radical
of A and with products δ_{ij}s. Use λ>r+1, a(M), b(M)
as in [the uniform theorem](2026-12-24-135505-two-fixed-points-and-every-orbit-avoiding-one-vertex.md#1-statement).
Throughout use finite left modules and write |M|=dimₖ M.

For stable maps f:M→N and g:U→V let

    R_n(f,g) = rank [Extⁿ_Γ(N,U) → Extⁿ_Γ(M,V)]                (n≥1).

For an object in a map slot use its identity. The following
limits exist and can be calculated on the stable triangles

    M → N → L → M[1],          U → V → W → U[1]

beginning with the given maps. Here [1]=Ω^{−1}. We have

    a(f) = lim λ^{−n} R_n(f,T) = (a(M)+λa(N)−λa(L))/(1+λ),
    b(g) = lim λ^{−n} R_n(T,g) = (λb(U)+b(V)−b(W))/(1+λ).              (1)

There are constants K>0 and 0<θ<1 independent of the four
modules and the maps such that

    |λ^{−n} R_n(f,g) − a(f)b(g)/a(T)| ≤ K θ^n ‖f‖ ‖g‖,                (2)

where ‖f‖=|M|+|N| and similarly for g. Moreover

    a(f)=0    ⇔    Extⁿ(f,T)=0 for all sufficiently large n,             (3)
    b(g)=0    ⇔    Extⁿ(T,g)=0 for all sufficiently large n.

Thus a nonzero leading coefficient on each end guarantees
positive rank in every sufficiently high degree of the
simultaneous map. In (3) the test is the marked simple,
including when f or g is between modules with positive
growth coefficients. We make no inference of eventual
vanishing of an arbitrary mixed map from (2) alone.

## 2. Triangles and a gap for ranks on the marked simple

For n≥2 the first triangle gives, with t_n(M)=dim Extⁿ(M,T)
and k_n=R_n(f,T),

    k_n+k_{n−1} = t_n(N)+t_{n−1}(M)−t_n(L).

There is a representative L of dimension O(‖f‖) by
embedding M in an injective and taking a cokernel. Use
[the uniform estimate (8)](2026-12-24-135505-two-fixed-points-and-every-orbit-avoiding-one-vertex.md#3-uniform-estimates-on-the-old-terms).
Solving the recurrence gives the first formula of (1)
and k_n=λ^n a(f)+O((r/2)^n ‖f‖), since r/2>1. Dualizing
gives the second, using that k-duality reverses triangles
and takes L to the shift by [1] of the cone for the
reversed map. Equivalently the two ranks for the second
triangle sum in degrees n,n+1 to the sum of the dimensions
for V,U in degrees n,n+1 minus the one for W in degree n.
The object formula of the uniform theorem in place of (8)
proves (2) whenever **one** map is an identity, increasing
θ if necessary to absorb the recurrence.

To see (3) work with projective-free modules and a lift of
f to their minimal resolutions. Use the spaces V_i of
T-tops of Ω^i M, the row φ_i:V_i^r→V_{i−1} and column
ψ_i:V_i→V_{i−1}^r of loop maps in
[§2 of the one-socle proof](2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md#2-what-the-loops-do-to-a-projective-cover).
Write L_{i,h} for their common components. The crucial
inclusion there is ker φ_i ⊆ im ψ_{i+1}. Top maps of the
lift respect all L_{i,h}: the socle map at i is the top
map at i−1 by multiplication by s on those projectives.

For i≥1 take the subspace U_i in V_i^* given by the
image on dual tops for f, of dimension k_i. Its images
under the r maps L_{i+1,h}^* lie in the next image on
dual tops. For the moment extend U_i **backwards** by
taking U_{j−1} to consist of the functionals whose images
under all L_{j,h}^* lie in U_j, down to j=1. In this
paragraph use U_{i+1} for the actual image on dual tops
at i+1. With u_j=dim U_j one has

    r u_j ≤ u_{j+1}+u_{j−1}                       (1≤j≤i).

Indeed ψ_{j+1}^* carries U_j^r into U_{j+1}, with kernel
there contained in φ_j^* U_{j−1}, by the inclusion above.
Take ρ>1 with ρ+ρ^{−1}=r. Iterating the inequality for
u_{j+1}−ρ u_j from j=1 gives

    k_{i+1} ≥ ρ k_i − ρ^{−i} dim V₀.

If k_i≥1 at an arbitrarily late time, choose it so late
that every next step grows by at least some fixed factor
strictly between r/2 and ρ. This contradicts the error
estimate when a(f)=0. The converse and the other side
are immediate by (1) and duality.

## 3. A word complex for the two arguments

We give a self-contained description of the pieces of the
bar resolution used below. Extend to an algebraic closure
and take a basic full corner retaining c. Ranks of Ext
maps are unchanged by scalar extension and equivalence,
and the new module dimensions do not increase. This
corner is the same operation on the old basic corner:
the other primitive idempotents can be taken in 1−c,
and the new loops use only c. The socle line remains
in radical square by fullness. Thus we can work with a
split basic algebra with vertex algebra a product of
copies of k. Remove projective summands of all four
modules, which changes no positive Ext maps. In particular
s acts by zero, since a vector on which s acts nontrivially
would embed the injective projective Γc with its essential
socle and give a summand.

Over this field choose new loop coordinates giving a
hyperbolic pair 1,2 for the product form, orthogonal to
the others. In characteristic two one may use vectors
(1,1,0) and (0,1,1) on the first three coordinates. In
other characteristics use two isotropic vectors pairing
to one. Write y_i for the dual letters. Besides these
letters take the dual letters to a basis of rad C lifted
by vertex components and one more letter v dual to s.
All letters have degree one.

The relative normalized bar cochains for M,N have words
in path order, a coefficient in DM at the start and a
coefficient in N at the end, at the corresponding vertices.
A word of length n has degree n. This follows by inducing
from tensors of n radical factors and M over the vertex
algebra, then applying Hom(−,N). These terms are projective
before applying Hom, and the bar contraction is insertion
of the unit before normalization, or splitting the first
algebra factor into vertex and radical parts afterwards.
Use the differential inserting a letter from the M-action
at the start, splitting each letter internally by the dual
of radical multiplication with sign (−1)^i at the i-th
letter, and inserting from the N-action with sign (−1)^{n+1}
at the end. This is the usual differential up to reversing
the order of signs in each degree. It is a derivation on
words with the endpoint terms included. The two endpoints
never insert v. Internally the old letters have just the
old C-differential, the y_i are closed and the differential
of v, up to sign, is

    y₁ y₂ + y₂ y₁ + ∑_{i,j≥3} c_{ij} y_i y_j + ω,                     (4)

with ω a combination of old two-letter words at c.

We may delete v and impose (4) equal to zero, obtaining
a complex denoted P(M,N). Its basis uses all words with
**no adjacent y₁ y₂**. Indeed (4) rewrites this pair
into strictly smaller words in lexicographic order with
y₁ first. Two occurrences are disjoint, so competing
reductions commute before further reductions. Termination
then gives unique normal forms. The differential is
defined on the quotient since the differential of (4)
is zero. To verify that projection is a quasi-isomorphism
first keep only the internal differential. Filter by the
number of old letters, in descending order, counting v
as zero old letters. On each graded piece only the
new-letter terms of (4) survive. Filter further by the
expanded word in lexicographic order, expanding v to
y₁ y₂. Only the leading term now survives. Over each
expanded word the complex amounts to choosing which
occurrences of y₁ y₂ have been contracted to v.
All choices are independent since there are no overlaps.
If there is any occurrence this is a tensor of two-term
identity complexes up to degrees and signs, hence acyclic.
Words with no occurrence survive unchanged in the quotient.
These filtrations are finite for any fixed cohomological
degree and its neighbors, since expanded length is at
most twice the degree. Finally filter the endpoints by
their finite radical filtrations on DM and N. Endpoint
insertions disappear on the associated graded, proving
the assertion with both actions. The construction of
P and the projection are natural for module maps.

When an intermediate endpoint is T, concatenate the
words, using the scalar coordinate at c. This is a
chain pairing, with multiplication followed by normal
form, since T has zero radical action. In particular
inserting a distinguished letter y=y₃ between the two
words makes a degree-one product

    H^p P(M,T) ⊗ H^q P(T,N) → H^{p+1+q} P(M,N),     u⊗w ↦ u y w.

No rewriting occurs across this letter. Only naturality
of these products is needed. In what follows all vector
spaces obtained as the cohomology of P are ordinary Ext
spaces.

## 4. Cutting at a marked letter

There is a small endpoint error in cutting instead of
multiplying. We describe it explicitly. For P(M,T) let
E_M be the subcomplex spanned by the following words
starting at c with their DM coefficients, together with
their differentials:

    y₂^j,              y₂^j y_h            (j≥0, h≥3).

For P(T,N) use E^N defined at the opposite end by
y₁^j and y_h y₁^j. Each has dimension in any one degree
at most a fixed multiple of the size of the corresponding
module. They are natural in M,N. Use a bar on a complex
to indicate quotient by this small subcomplex at the
variable endpoint. A fixed middle endpoint T has no
quotient there.

Cut each normal word at **all** occurrences of y, taking
the tensor of the prefix and suffix after removing that
letter and using sign (−1)^{length of prefix}. This defines
a degree −1 chain map

    P(M,N) → P(M,T)/E_M  ⊗  P(T,N)/E^N.                               (5)

Tensor products in this section are over k. Indeed the
internal differential only splits old letters, so all
contributions at existing marks match by the graded
signs. At the left boundary a newly inserted letter can
rewrite only by inserting y₁ before a run of y₂. The
moving y₁ either passes an entire such run or uses one
of the other terms of (4). A new occurrence of y created
by this process has prefix y₂^j or y₂^j y_h, h≥3.
There is no further rewrite after using an old pair or a
pair with both indices at least 3. Direct insertion of
y has empty prefix. These terms therefore disappear in
the indicated quotient. Rewriting never crosses an old
mark, so the remaining cuts commute with the endpoint
operations up to the required sign. The right boundary
uses the reverse calculation. With either endpoint fixed
at T its quotient is unnecessary there because no endpoint
action occurs. This proves (5).

Let

    A_i=H^i P(T,T),              D_i=H^i P(T,T)_{no y},
    d_i=dim D_i.

Here the subscript means take the subcomplex of words
without y before taking cohomology. It is a direct summand
since the internal differential changes no loop letter.
Splitting after the **last** mark gives a vector-space
decomposition by chain complexes, so in cohomology

    A_i = D_i ⊕ ⊕_{p+1+q=i} A_p y D_q.                                 (6)

All tensor splittings on cohomology here use the elementary
Künneth formula over k, obtained by splitting into stalks
and identity disks. In particular the cut (5) induces
maps into each separate cohomology bidegree, natural at
both variable endpoints.

For P(M,T) use (5) with no quotient on the right and
project that factor to words without y. At total degree
i this yields components

    H^i P(M,T) → H^p(P(M,T)/E_M) ⊗ D_q                (p+1+q=i).       (7)

On a product u y w with w∈D_q only the displayed cut
survives, so (7) gives exactly the class of u in the
quotient tensored with w, up to sign, and zero at the
other bidegrees. This remains true regardless of whether
u itself is represented by words with further marks.

For later use put α=1/λ. With A(z)=∑ dim A_i z^i and
D(z)=∑ d_i z^i, (6) gives

    A(z)=D(z)/(1−z D(z)).
    α D(α)=1,         α(1+α² D'(α))=1/a(T).                           (8)

Indeed A has a simple pole with leading term a(T)/(1−z/α)
by the exponentially small error on the coefficients.
Then D=A/(1+z A) extends analytically across α and gives
both identities. The series for D converges in a disk
of radius strictly greater than α. To see this directly,
all coefficients are nonnegative. Approach α from below
in the derivatives. Each series at α has finite value
given by that analytic extension by monotone convergence.
Expanding (α+ε)^j with positive terms and using the
Taylor series centered at α gives convergence at α+ε
for small positive ε.

## 5. Independent products in the simultaneous image

Let I_p be the image of Ext^p(f,T), a subspace of
H^p P(M,T), and J_q the image of Ext^q(T,g), in
H^q P(T,V). Write k_p=dim I_p and l_q=dim J_q.
Take an integer t≥1 and, for p≥t, put

    Z_p = ∑_{h=t}^{p−1} H^h P(M,T) y A_{p−1−h}.

These are the earlier products beginning their marked
step at or after t. By (6) the sum is unchanged on
replacing A by D, by taking the last mark. Choose a
subspace I'_p⊆I_p mapping injectively to

    H^p(P(M,T)/E_M) / image(Z_p)

with dimension equal to its image dimension. We claim

    dim I'_p ≥ k_p − ∑_{h=t}^{p−1} k_h d_{p−1−h}
                  − K ‖f‖ (1+∑_{u=0}^{p−t−1} d_u).                   (9)

Indeed the direct sum of (7) for h≥t, used as prefix
degrees, has kernel on Z_p of dimension at most
K |M| ∑_{u=0}^{p−t−1} d_u by its formula on the products
with D. One can see this by starting with the sum of
their tensor sources, where the only kernels are those
of the quotient on the prefix cohomology. On I_p the
rank of the same direct sum is at most

    ∑_{h=t}^{p−1} (k_h+K |N|) d_{p−1−h}

by naturality. In fact the map on degree h cohomology
of quotients induced by f has rank at most k_h+K |N|,
since the image of the unquotiented group has codimension
at most dim H^{h+1}(E_N) on its source. This bounds the
dimension of I_p∩Z_p by the two errors plus the indicated
sum of ranks. Passing to the quotient by E_M can cost
at most another K |M| in rank, proving (9). Similarly
take J'_q⊆J_q injecting into H^q(P(T,V)/E^V), of
dimension at least l_q−K |V|.

For a fixed n the products from

    ⊕_{t≤p≤t+m} I'_p y J'_{n−1−p}                                     (10)

are linearly independent inside the simultaneous image,
in the sense that the direct sum of tensor products maps
injectively, provided t+m<n. Membership follows by
naturality of the marked product. To see independence
apply (5) on H^n P(M,V), take prefix degree p and
quotient that first cohomology factor by image(Z_p).
On the p-th term of (10) we obtain the two injective
maps just chosen, up to sign. Indeed other cuts in that
product have prefix degree strictly smaller or larger.
On terms indexed by h<p, cutting inside the right factor
gives a prefix in image(Z_p), so these terms contribute
zero. To justify this on cohomology, the cuts inside
the right factor are (5) on P(T,V), with unquotiented
first factor P(T,T), followed by concatenation after
the given h-th prefix and its mark. Thus the prefix
has exactly the form used in Z_p. The other cuts there
all have prefix degree at most h, by the analogous
factorization on the left. This proves triangularity,
so one may detect the largest nonzero index of a relation
first. It is important that (7) was used for the size
estimate and the cut at **all** marks for independence.

## 6. The leading constant and the upper bound

Take t=m=⌊n/3⌋ for n≥6. In (9) put p=t+j, with
0≤j≤m, and use §2. Then

    λ^{−p} dim I'_p ≥ a(f) w_j − K η^t ‖f‖,
    w_j = 1−∑_{u=0}^{j−1} α^{u+1} d_u ≥0,

for a fixed η<1. Indeed the terms k_h all have h≥t and
their relative errors after scaling are weighted by
α^{p−h} d_{p−1−h}, of sum at most one by (8). The
last errors in (9) after scaling are O(λ^{−t} ‖f‖)
for the same reason. Similarly, for q=n−1−p we have

    λ^{−q} dim J'_q ≥ b(g) − K η^{t−1} ‖g‖.

The scaled dimensions are also bounded by K ‖f‖, K ‖g‖
respectively. Multiplying these estimates using
nonnegativity, (10) proves

    λ^{−n} R_n(f,g) ≥ α a(f)b(g) ∑_{j=0}^m w_j − K θ^n ‖f‖ ‖g‖

for some θ<1, absorbing the factor m+1 into the rate.
By (8) the omitted tail is exponentially small and

    α ∑_{j≥0} w_j = α ∑_{u≥0} (u+1) α^{u+1} d_u
                   = α(1+α² D'(α)) = 1/a(T).

This proves the lower bound with the exact constant.

Finally take the next map f':N→L in the first stable
triangle of §2. By exactness a(f)+a(f')=a(N), and we
can arrange ‖f'‖≤K ‖f‖. Precomposition with consecutive
maps on the image spaces of Extⁿ(−,g) has zero composite.
Thus

    R_n(f,g) + R_n(f',g) ≤ R_n(N,g).

The lower estimate just proved for f' and the identity
case of (2) for N give the matching upper estimate for f.
Enlarging the constant for finitely many initial degrees
finishes the proof.

In particular the middle homology of the three consecutive
terms obtained by taking the image of Extⁿ(−,g) along
any stable triangle has dimension O((θλ)^n ‖f‖ ‖g‖).
The analogous assertion holds for the other variable by
the opposite calculation. This gives an asymptotic
exactness statement for images, which need not be exact
in any one degree.
