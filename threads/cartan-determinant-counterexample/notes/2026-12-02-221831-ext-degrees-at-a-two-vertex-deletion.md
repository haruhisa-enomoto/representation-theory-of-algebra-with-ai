# Ext degrees at a two-vertex deletion

Date: 2026-12-02T22:18:31+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let R be a basic finite-dimensional algebra over a field, of finite global
dimension d. Use left modules. Delete some vertices and write e for the
sum of the retained idempotents and B=eRe for the corner. The main case
is a deletion of two vertices with simple modules S₁,S₂. For i≠j let
Iᵢⱼ be the set of degrees r in which Extʳ_R(Sᵢ,Sⱼ) is nonzero. Its
width is max Iᵢⱼ − min Iᵢⱼ when the set is nonempty.

**Two-vertex theorem.** Suppose B is nonzero, has finite global dimension,
and both cross-degree sets are nonempty. If det C(B) differs from det C(R),
each omitted simple has a positive self-extension. Write aᵢ for its
highest self-extension degree and wᵢⱼ for the width of Iᵢⱼ. Then

    min(w₁₂,w₂₁) ≥ min(a₁,a₂)   or   max(w₁₂,w₂₁) ≥ max(a₁,a₂).

In particular, if each cross-degree set is a singleton, the deletion
preserves the sign. Over an arbitrary field it suffices that each set be
contained in two consecutive degrees. There is no bound on d, the
Loewy length, the number of retained vertices, or the positions of the
two intervals. We treat the case of a missing cross direction below.

## A test in a finite-length heart

Let D be the full subcategory of Dᵇ(mod R) on objects killed in cohomology
by e. Its ordinary bounded t-structure has finite-length heart with the
omitted simple modules as simples. For an omitted i let Pᵢ be its
projective cover. Form the triangle

    Re ⊗ᴸ_B ePᵢ → Pᵢ → Xᵢ → .

Since B has finite global dimension, Xᵢ is bounded. Applying e shows that
Xᵢ belongs to D. For each omitted Sⱼ the first term is left orthogonal
to every shift of Sⱼ by tensor-Hom adjunction. Thus Hom(Xᵢ,Sⱼ[r]) vanishes
unless i=j and r=0, in which case it is nonzero. All Hom below are in
the ambient derived category.

More generally take a bounded finite-length heart in D with simple
objects Tⱼ. Suppose there is a nonzero X in D such that Hom(X,Tⱼ[r])=0
for every j and r≠0. Set mᵢⱼ=max{r : Hom(Tᵢ,Tⱼ[r])≠0}, with empty
entries valued at −∞, and put Mⱼ=maxᵢ mᵢⱼ. If all Mⱼ>0, then some row
fails to attain a maximum in any column.

Indeed, let b be the top cohomology degree of X for this heart. A simple
quotient T of Hᵇ(X) gives a nonzero map X→T[−b] by truncation, so b=0.
Let l≤0 be its bottom degree and take a simple subobject Tᵢ of Hˡ(X).
If mᵢⱼ=Mⱼ>0, the map

    Hom(X,Tⱼ[Mⱼ−l]) → Hom(Tᵢ,Tⱼ[Mⱼ])

is onto, by restricting first to the bottom cohomology and then to Tᵢ.
For the first surjection the obstruction group is
Hom(τ_{>l}X,Tⱼ[Mⱼ−l+1]), zero by filtering into heart objects in
degrees h>l. Their required Hom degrees Mⱼ−l+1+h exceed Mⱼ.
For the second surjection Hom(Hˡ(X)/Tᵢ,Tⱼ[Mⱼ+1]) vanishes by a
composition filtration. The same filtration bounds Hom out of any heart
object by Mⱼ. This contradicts the assumed vanishing from X since
Mⱼ−l>0.

Klapproth's m-property uses the column maxima for the original omitted
simples. His eventual-Tor theorem yields the unshifted obstruction and
the single-simple result below. We use the bottom cohomology argument
so the same bound applies after changing the heart. See
[Klapproth, arXiv:2111.03311v3](https://arxiv.org/abs/2111.03311v3),
source lines 447–480, 519–527, 576–581 and 655–669.

## Deleting a single simple over an arbitrary field

For just one omitted simple S, the test with X=Xᵢ gives
Extʳ_R(S,S)=0 for all r>0. This argument uses no restriction on the
center of End(S) and makes no smoothness assumption over the base field.

Conversely if these groups vanish, none of the positive terms in a
minimal R-projective resolution of S contains its projective cover P.
Thus rad P has a resolution by summands of sums of Re. If p=pd_R S>0,
applying e resolves eP=e(rad P) in length at most p−1 over B. If p=0,
then eP=0. Applying e to length-d R-resolutions of the inflations in the
form Re⊗_B N for B-modules N now gives

    gldim B ≤ d + max(0,p−1).

Indeed every term has B-projective dimension at most max(0,p−1), and
e(Re⊗_B N)=N. The formula d+p−1 previously recorded without the maximum
fails at p=0, for instance on deleting the isolated field factor of
R=k×R' where gldim R'=d.

The quotient R/ReR is a local finite-dimensional algebra and its simple
has zero self-Ext¹ since extensions inflate faithfully in degree one.
Thus the quotient is the residue division algebra. For the homological
ideal statement the other columns of multiplication
Re⊗ᴸ_B eR→ReR are already isomorphisms on projectives in add(Re).
On the column at P the preceding resolution of rad P identifies its
restriction to e with a projective B-resolution of eP. Applying
Re⊗_B returns the original resolution, with image rad P in P.
Hence multiplication is a quasi-isomorphism on this column as well.
Conversely, the quotient and homological ideal conditions give finite
global dimension of B by the finite Tor interval criterion of
[the corner note](2026-12-01-094916-consecutive-tor-vanishing-at-a-corner.md).
Finally [S]=[P] plus an integral combination of the other projectives,
so the corresponding diagonal entry of C(R)⁻¹ is 1. The retained
principal submatrix is C(B), since e restricts the old composition factors
to zero or to the corresponding simple and preserves the retained
projectives. The cofactor formula gives det C(B)=det C(R).

Consequently a change of sign on deleting two vertices requires both
omitted simples to have positive self-Ext. If either one were exceptional
in this sense, one could perform that deletion first and then apply the
one-vertex theorem to the second deletion.

## Shifting the two omitted simples

Write I₁₂⊆[u,b], I₂₁⊆[v,c] with the four endpoints attained.
For every integer 1−u≤t≤v−1 take T₁=S₁[t], T₂=S₂. These are the
simples of a bounded finite-length heart of D. One elementary way to
see this is by successive tilts. To shift the first simple U up by one
while keeping the other simple V, the required vanishing is
Hom(V,U[1])=0. In the current heart Filt(V), Filt(U) give a torsion
pair in that order. Indeed the Ext¹ vanishing exchanges adjacent
simple factors whenever the subfactor is U and the quotient V.
The tilted heart consists of extensions of Filt(V) by shifts Filt(U)[1]
in the sense of extension closure. Its objects have finite filtrations
by U[1],V. These are its simples, since their classes form a basis in
the Grothendieck group and every nonzero filtered object has strictly
positive total length in that basis. This is the usual bounded
Happel–Reiten–Smalø tilt. The bound on t supplies the required
vanishing at each step. For t<0 first shift the second simple up −t
times and then shift the whole heart by t.

In each heart X₁[t] has Hom to all shifts of the new simples only in
degree zero. Thus the column test applies to

    [ a₁    b+t ]
    [ c−t   a₂  ].

It also applies to its transpose by using the opposite algebra and the
oppositely shifted vector-space duals. All four entries are positive
if the sign changes. Failure of the column-maximum property says one
row dominates the other strictly in both columns. Failure of the
row-maximum property says one column dominates the other strictly in
both rows. Accordingly the largest entry is unique, the diagonally
opposite entry is the unique smallest, and these positions are
unchanged throughout the allowed integer t. Indeed switching the
order of an off-diagonal and a diagonal entry at neighboring t would
require equality at an integer.

If the largest entry is on the diagonal, both off-diagonals exceed
min(a₁,a₂) for every allowed t. Their respective minima over the
interval are w₁₂+1 and w₂₁+1. If an off-diagonal is largest, its minimum
exceeds max(a₁,a₂). These are the two inequalities in the theorem.

In fact a positive top self-extension degree of a simple over an Artin
algebra is at least two, even without splitness. Recall the
[Loewy-length argument](2026-11-21-212912-rank-three-loewy-four-gldim-three-and-bar-bicomplex.md)
in Lemma 1.2 there. If Ext²(S,S)=0, then Ext²(N,S)=0 for every N
filtered by S. Suppose a nonsplit extension of S by S exists. Starting
with M=S, assume M has Loewy length m with J^{m−1}M≅S. The restriction
Ext¹(M,S)→Ext¹(J^{m−1}M,S) is surjective since Ext²(M/J^{m−1}M,S)=0.
Lift the chosen nonsplit class to an extension of M by S. Inside its
middle term the preimage of J^{m−1}M is local of length two. The
(m−1)-st radical power maps onto its top, hence contains that whole
length-two module and has nonzero radical S. Iteration contradicts the
nilpotence of J. Thus aᵢ≥2, and widths at most one in both directions
exclude a change of sign.

If I₁₂ is empty, thick(S₁) is left orthogonal in every degree to
thick(S₂). Every X∈D fits into a triangle U→X→V→ with U∈thick(S₁)
and V∈thick(S₂). Indeed the class of such middle terms contains both
generators, is closed under extensions by reordering the orthogonal
factors, and is closed under summands by functoriality of the
orthogonal decomposition and idempotent completeness. Apply this
to X₂. Then Hom(V,S₂[r])=Hom(X₂,S₂[r]) for all r, so V is nonzero.
The category thick(S₂) consists exactly of complexes whose ordinary
cohomology has only S₂ as a composition factor, by truncation and
composition filtrations. The one-simple column test gives that S₂
has no positive self-Ext. Successive single-vertex deletion now
preserves the sign. The other empty direction is symmetric.

## The remaining profile at global dimension three

At d≤3 the inequalities at t=0 force a single possible array of
highest degrees for a change of sign, up to exchanging the vertices,

    [ 2  3 ]
    [ 1  2 ].

Indeed a diagonal maximum of at most three leaves no integer strictly
between it and the opposite diagonal minimum of at least two. With an
off-diagonal maximum the inequalities require both diagonals to be two
and the least entry to be one. Moreover the larger cross direction has
width at least two by applying the same strict inequalities throughout
the allowed shifts. Thus it has nonzero Ext¹ and Ext³. The reverse
direction has only Ext¹.

For split basic R the diagonal entries of the simple Euler matrix on
the deleted pair are consequently 1+dim Ext²(Sᵢ,Sᵢ), by the no-loop
theorem (source in Claim 1). The reverse entry is strictly negative.
The determinant of this two-by-two matrix is −1 by the complementary
minor identity applied to C(R)⁻¹ (the simple Euler matrix is its
transpose). Hence the remaining cross Euler entry is also strictly
negative. Its inverse has all four entries strictly negative. Equivalently
each Xᵢ has strictly negative alternating composition multiplicities at
both omitted simples: pairing its class with either Sⱼ gives δᵢⱼ,
and ordinary cohomology is supported only on the omitted pair.

For a three-simple split basic algebra R with gldim R≤3 this also
identifies a test at a vertex x with scalar diagonal corner. If the host
has negative determinant, keeping just x changes the sign. In this case
the map defining Xᵢ is an ordinary two-term complex since eₓReₓ=k.
Put H=R/ReₓR and K=ker(Reₓ⊗ₖeₓR→R). On every pair of omitted vertices
i,j the negative Euler entries just proved give

    dim eⱼ K eᵢ > dim eⱼ H eᵢ.

The module K eᵢ is a second syzygy of H eᵢ in the displayed
two-term presentation (without any minimality requirement), so
pd_R(K eᵢ)≤1, and likewise on the right. Thus a proposed multiplication
at the scalar vertex has both a dimension condition in every omitted
corner and a short-resolution requirement for the full kernel.

In fact at most one of the three diagonal corners of such a negative
host can be scalar. Suppose two are scalar and call the remaining
vertex z. A nonzero path cannot repeat a scalar vertex, and there are
no loops by the split no-loop theorem. Thus every path of length four
which survives has the pattern z,i,z,j,z with i,j the two distinct
scalar vertices, and all paths of length five vanish. If J⁴=0,
[Claim 12](../CLAIMS.md) gives the sign. Otherwise P_z has maximum
Loewy length five on both sides. It cannot embed into the radical of
a projective, so it cannot occur in any third term of a minimal simple
resolution. The right-hand version implies pd_R S_z≤2 by duality of
left and right simple Betti matrices. Likewise the last term in a
length-two resolution of S_z cannot contain P_z. Thus S_z is
exceptional and its deletion gives a finite-global-dimension corner
with the same sign. That corner has two scalar diagonals. In such a
corner every radical square is zero: the only possible products are
diagonal and nilpotent. If both off-diagonal corners were nonzero,
the alternating tensor powers of the radical over k² would give
nonzero simple Tor in all degrees. Hence the corner Cartan matrix is
triangular with diagonal ones. This excludes the proposed sign.

## Canonical implications

Deleting one vertex preserves sign over arbitrary residue division
rings when both global dimensions are finite. A two-vertex change of
sign requires nonempty cross-Ext in both directions with the widths
above. In particular two omitted vertices whose cross-Ext groups
each occupy at most two consecutive degrees cannot change the sign.
