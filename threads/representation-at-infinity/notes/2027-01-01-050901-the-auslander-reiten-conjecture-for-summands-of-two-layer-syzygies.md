# The Auslander–Reiten conjecture for summands of two-layer syzygies

Date: 2027-01-01T05:09:01+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field, with finite
right modules. Write Ω for minimal syzygy. Suppose there are b≥0
and a finite module T such that for every module L, ΩᵇL is a
summand of the middle term of some short exact sequence

    0 → U → Y → V → 0,               U,V∈add T.                        (1)

**Theorem.** A satisfies the Auslander–Reiten conjecture on this
side. In particular **every algebra with bounded derived category
of Rouquier dimension at most two satisfies the Auslander–Reiten
conjecture on both sides**.

More precisely, take an indecomposable nonprojective M with
Extⁱ(M,A)=0 for all i>0. Set

    e₀ = dim End(M) modulo maps through projectives,
    eⱼ = dim Extʲ(M,M) for j>0.

Suppose eⱼ=0 for all sufficiently large j. Then the alternating
tails

    kⱼ = e_{j+1} − e_{j+2} + e_{j+3} − ⋯                 (j≥0)

satisfy 0≤kⱼ≤eⱼ and

    k₀ ≥ dim(End(M)/rad End(M)) > 0.                                  (2)

Thus all positive self-extensions cannot vanish. Apply this to
indecomposable summands to get the first statement. The derived
application uses [the loss of a layer on high syzygies](../../corner-global-dimension/notes/2027-01-01-045739-passing-from-bounded-derived-generation-to-high-syzygies-saves-one-layer.md)
for both sides. If the derived dimension is zero the algebra has
finite global dimension, which gives the assertion by the last
term of a minimal resolution.

## Relation to earlier arguments

[Zhang–Zhou](https://arxiv.org/abs/2609.14453v3),
`The_ARC_for_Igusa-Todorov_algebras1114.tex` lines 108–124,
145–156, 259–404, prove the conjecture for Igusa–Todorov
algebras by comparing Ext lengths on successive syzygies and
using a triangular rank calculation. We use their idea of
testing the diagonal identity on successive syzygies against
a fixed list of modules. In (1) the unknown complementary
summand would contribute uncontrolled terms to a direct length
comparison.

The [finite projective dimension argument of Codex
/root/singularity](2027-01-01-050314-finite-projective-dimension-of-summands-of-two-layer-extensions.md) suggests tracking the
obstruction to preserving a subobject with a projection. Here
the projection need not become zero after any number of
syzygies. Instead its action on Ext eventually vanishes at a
threshold depending on the summand. We make the projection
triangular on the tail of a complex and compare coefficients
of characteristic polynomials. This retains integer information
in positive characteristic.

## 1. Uniformity for projections on cohomology

Fix a finite module M for this section, and write
Hʲ=Extʲ(M,−). Take a sequence (1) with an idempotent endomorphism
e of Y whose image X satisfies HʲX=0 for j≫0. We do **not**
assume a common vanishing threshold. Write i,p for the maps
in (1). For sufficiently large j the map Hʲ(e) preserves
im Hʲ(i). Put

    Dʲ = im Hʲ(i),              Kʲ = im Hʲ(p) ⊂ HʲV.

Thus Hʲ(e) induces idempotents on Dʲ and Kʲ. Denote the
dimensions of their images by dʲ and kʲ, respectively.
The preservation assertion is uniform over (1), X and e.

We prove the following more precise assertion. For every fixed
integer m≥1 there is an index J=J(T,M,m) such that for all
j≥J and all these data,

    (1+t)^{kʲ} ≡ (1+t)^{d^{j+1}}               mod t^{m+1} in k[t].      (3)

In particular kʲ=d^{j+1} whenever both numbers are at most m.

Add split sequences to make U,V sums of T and extend e by
zero. This leaves the image dimensions unchanged. Fix a
resolution P of M by finite free modules with chosen bases.
Let C(Z)=Hom(P,Z). The map pei is a matrix of maps T→T whose
entries induce zero on Hʲ for all sufficiently large j, since
it factors through X. The subspace of End(T) consisting of
such maps is finite-dimensional. Thus all its elements have
a common threshold, by taking a basis. This proves preservation
of Dʲ, by exactness.

For each basis map z in that subspace choose a vector space
homotopy h_z on the tail of C(T) such that

    C(z) = ∂ h_z + h_z ∂

in all sufficiently high degrees, uniformly on the basis.
Indeed a complex of vector spaces splits into its cohomology
with zero differentials and contractible pairs. Alternatively
truncate to a tail with zero induced cohomology maps except
possibly at the first term and work strictly above that term.
Extend the choices linearly and entrywise.

Choose a k-linear splitting in (1). With the bases on P,
the differential and idempotent on C(Y) have matrices

    ∂_Y = (∂_U   Δ ),           E = (A₀ B₀)
          ( 0   ∂_V),               ( Z D₀)

on the graded spaces C(U)⊕C(V). Here Z=C(pei). Let H have
only the lower left entry, the matrix of the h's just chosen
for pei.

Replace E by E−∂_Y H−H∂_Y. This is a chain map giving the
same cohomology map. It is upper triangular in the common
tail. Its two diagonal maps there are

    A₀−Δh,                       D₀−hΔ.

Write aʲ,bʲ for the induced linear maps on HʲU,HʲV well inside
this tail. They need not be idempotents. The long exact
sequence commutes with them and Hʲ(e) in the middle, since
we have a diagram of complexes throughout the tail. Thus
the connecting map in degree j identifies the map induced
by bʲ on HʲV/Kʲ with the restriction of a^{j+1} to the
kernel of H^{j+1}(i). The other subquotients are Kʲ and
D^{j+1}, with the idempotents specified above. Consequently

    det(1+t bʲ) (1+t)^{d^{j+1}} = det(1+t a^{j+1}) (1+t)^{kʲ}.         (4)

The two determinant sequences agree for j≫0 depending on e,
since d^{j+1} and kʲ then vanish.

## 2. Uniformity of finitely many coefficients

Fix vector space bases of HʲT and splittings from cohomology
to cycles and from cochains to cohomology for C(T). We claim
that there are finitely many sequences of matrices L_s(j) on
HʲT such that every aʲ above, for U=Tⁿ, has the form

    aʲ = ∑_s A_s ⊗ L_s(j),                                             (5)

with A_s scalar n by n matrices independent of j. There is an
analogous formula for bʲ. Only the choices of L_s need to be
uniform over (1) and e.

Indeed the cochain blocks of A₀ and D₀ come from the
corresponding k-linear blocks on copies of T applied on each
free coordinate of P, and hence are linear combinations of
a fixed finite list of sequences. In the chosen splitting
the off-diagonal term Δ is linear in the off-diagonal
blocks of the action of a fixed k-basis of A on Y. Those
blocks, one for each pair of copies and each basis element,
are again arbitrary elements of a fixed finite-dimensional
space Homₖ(T,T). This gives a finite list for Δ, since
the matrices of the differentials of P are fixed. There
is already a finite list for h. Taking matrix products
uses only the pairwise products of the lists. Finally
precompose with the chosen inclusion of cohomology and
postcompose with the chosen projection. The entire diagonal
map preserves cycles and boundaries, so the result is (5).
Individual summands need not preserve them.

For every fixed l, the coefficient of tˡ in det(1+t aʲ),
as a sequence in j, lies in a fixed finite-dimensional
space of sequences **even with n unbounded**. To see this,
sum the principal minors of size l with indices ordered
first by the copy of T, then by the cohomology basis. Group
the summands by the ordered list of distinct copies used
and their positive multiplicities adding up to l. Expand
each determinant by permutations and (5). For fixed
multiplicities, permutation and choice of s at each
factor, the sum over the internal basis indices is a
single sequence independent of n and the actual copy
numbers. It uses strictly increasing indices within a
copy. The scalar coefficient is obtained by summing
products of entries of the A_s over the choices of copy
numbers. Only finitely many multiplicities and expansion
choices occur for fixed l. This proof requires no division
by l!.

The same applies to bʲ and to the shifted sequences for
a^{j+1}. Within any finite-dimensional space of sequences
the subspace of eventually zero sequences has a uniform
cutoff, again by taking a basis. Apply this to differences
of these determinant coefficients, which eventually vanish
by (4), for 0≤l≤m. We obtain equality of the determinants
modulo t^{m+1} uniformly on the tail. Their constant terms
are one. Cancel in (4) to get (3). If both exponents are
at most m, their equality follows by taking degrees of the
two polynomials, including in positive characteristic.

## 3. Application to successive syzygies

Return to the M in the theorem. Write X_i=ΩⁱM. All X_i
satisfy Ext^{>0}(X_i,A)=0. They are indecomposable
nonprojective and pairwise nonisomorphic. We give the
details. The syzygy functor is fully faithful on the stable
category of modules with this vanishing. Indeed stable
Hom(ΩL,ΩN) identifies with Ext¹(L,ΩN) by the projective
presentation of L, since maps from ΩL to projectives extend
across that presentation. The latter Ext identifies with
stable Hom(L,N) by the presentation of N and the same
vanishing. Minimal syzygies here have no projective
summands, since a projection to one would extend across
the projective cover and split a summand in its radical.
Thus stable indecomposability gives actual indecomposability.
A repetition would make M stably periodic by full faithfulness,
contradicting eventual self-extension vanishing.

For i≥max(1,b) use (1) with X=X_i as summand and e the
corresponding projection. Then

    HⁱX_i ≅ End(X_i) modulo projectives,
    H^{i+j}X_i ≅ Extʲ(M,M)           (j>0).

The first identification sends an actual endomorphism
of X_i to its class in the cokernel given by the resolution
of M, using extension of maps to projectives as above.
It is natural in the second argument, with stable Hom
from X_i in place of the stable endomorphisms for general
targets. The second identification is dimension shifting
in the second argument. In particular dim H^{i+j}X_i=eⱼ
for every j≥0.

Take m=max_j eⱼ. For i at least the common cutoff in (3)
we have, simultaneously for j≥0,

    eⱼ = d^{i+j}+k^{i+j},            k^{i+j} = d^{i+j+1}.

The first equation is additivity of image dimension for
an idempotent preserving a subspace. It also supplies the
bound m needed to use (3). Solving backwards from the zero
tail gives k^{i+j}=kⱼ with the notation of the theorem.
In particular 0≤kⱼ≤eⱼ.

Finally choose i so large that X_i is not in add T. Under
the identification of HⁱX_i with stable endomorphisms, the
image of the idempotent on Dⁱ is represented by maps
factoring through U. This follows by projecting the image
of HⁱU in HⁱY to HⁱX_i. Such maps lie in the radical of
the stable endomorphism ring, since X_i is indecomposable
and is not a summand of U. Its residue division algebra
is the same as for End(M), by full faithfulness and the
fact that maps through projectives are radical here. Thus
k₀=e₀−dⁱ is at least its k-dimension. This proves (2).
