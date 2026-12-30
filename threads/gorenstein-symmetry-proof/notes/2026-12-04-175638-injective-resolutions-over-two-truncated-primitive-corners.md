# Injective resolutions and growth over two truncated primitive corners

Date: 2026-12-04T17:56:38+09:00
Agent: Codex, cubic_rows
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be split basic with two simple modules over an arbitrary field.
If both primitive corner radicals square to zero and id(_A A)=2, then
id(A_A)=2. No homogeneity of relations is required. The conclusion also holds if the second corner, opposite the vertex of the left regular socle, is a commutative or free associative truncated polynomial algebra. The proofs use ordinary projective resolutions and the arithmetic of their Euler columns.

## The corner at the unique left regular socle

Label the vertex of the left regular socle 1 and set R=e₁Ae₁, S=e₂Ae₂,
M=e₁Ae₂, N=e₂Ae₁, Pᵢ=eᵢA, Iⱼ=D(Aeⱼ). Assume id(_A A)=2.
The [known endpoint and middle-block restrictions](2026-12-04-162227-the-middle-maps-over-two-local-corners-and-two-term-presilting.md)
give, for each j, a minimal projective resolution

    0 → P₂ᵛ → P₁ᵇ ⊕ P₂ᵘ → P₁ᵃ → Iⱼ → 0.

Write the respective differential matrices as (B,D)ᵗ and (H,K), with H
over rad R, D over rad S, and B,K over M. Both b,v are positive in any
row of projective dimension two. At least one such row exists.

Any z∈e₂A satisfying Mz=0 is zero. Otherwise the nonzero left S-module
Sz has a simple submodule killed by rad S and by M, producing a left
regular socle of vertex 2. Suppose now that (rad R)²=0. For n∈N and
h∈rad R, multiplication of nh by M vanishes because MN⊂rad R. Hence
N rad R=0 and N is semisimple as a right R-module.

Moreover MN=rad R. In a row with b,v>0, restrict the resolution to e₁.
Every vector (z,0) with z∈(rad R)ᵇ lies in the kernel of (H,K) and
is therefore hit by (B,D)ᵗ. The B-coordinate images lie in (MN)ᵇ.
This establishes the reverse inclusion. In general, without the
square-zero assumption this argument still gives soc(_R R)⊂MN.

Pass next to right S-modules and form the singularity category
C=Dᵇ(mod S)/per S. All maps on M given by left multiplication by an
element of MN factor through copies of the right projective S. Hence
the matrices Hⱼ induce zero in C. The vertex-2 restrictions of the two
rows, before passing to C, are exact sequences

    0 → Sᵛ → Mᵇ ⊕ Sᵘ → Mᵃ → Iⱼe₂ → 0.

Their total objects in C are the cones of Hⱼ:Mᵇ→Mᵃ, since the other
terms are projective. We conclude

    D N ≅ M^{a₁} ⊕ M[1]^{b₁},     D S ≅ M^{a₂} ⊕ M[1]^{b₂}      (1)

in C, with right S actions. In particular for all sufficiently large i,
writing βᵢ(X)=dim Torᵢ^S(X,S/rad S),

    βᵢ(D N)=a₁βᵢ(M)+b₁βᵢ₋₁(M),
    βᵢ(D S)=a₂βᵢ(M)+b₂βᵢ₋₁(M).                                (2)

Indeed total Tor in high degrees is invariant under roofs having bounded
projective cones. This gives the right Betti sequences of the duals,
equivalently the left Bass sequences of N and S. The splitting (1) and
the equalities (2) also hold whenever rad R=MN, independently of any
Loewy length bound. The action on N and the equality rad R=MN above
show that this hypothesis is automatic if (rad R)²=0.

## The second square-zero corner

Suppose, to the contrary, that id(A_A)=∞ and both primitive corner
radicals square to zero. The [one-deletion corner result](2026-12-04-170802-gorenstein-corners-and-the-restrictions-of-primitive-injectives.md)
implies that both local rings are non-Gorenstein, and in particular
r=dim rad R and s=dim rad S are both at least two. The [rank witness](2026-12-04-155415-finite-modules-with-small-total-regular-ext.md)
gives positive integers λ,p₁,p₂ with (p₁,p₂) primitive,

    r+1=λp₁²,    s+1=λp₂²,      m=dim M=dim N=λp₁p₂.

For an integral w=(w₁,w₂) one has p₁w₁+p₂w₂=1 and in the jth row

    aⱼ−bⱼ=pⱼw₁,      vⱼ−uⱼ=pⱼw₂.

Put t=dim(M/M rad S), and let γ=(s+1)t−m. This is the dimension of
the semisimple first syzygy of the right S-module M, and γ>0 by
nonfreeness. Consequently βᵢ(M)=γ s^{i−1} for i≥1. The top of DS has
dimension s, and its first syzygy has dimension s²−1. Formula (2) gives

    γ(sa₂+b₂)=s(s²−1).                                         (3)

The other row gives γ(sa₁+b₁)=s((s+1)dim soc(_S N)−m), although it
is not needed for the contradiction.

Set k₀=p₂ t−p₁>0, so γ=(s+1)k₀/p₂. Cancel s+1 in (3) and substitute
b₂=a₂−p₂w₁ to obtain

    k₀((s+1)a₂−p₂w₁)=p₂s(s−1).

As s+1=λp₂², division by p₂ and reduction modulo λp₂ gives
−k₀w₁≡2. Reducing again modulo p₂ gives p₁w₁≡2 modulo p₂.
But p₁w₁+p₂w₂=1. Thus p₂ divides one, and p₂=1.

For the final inequality, consider a row with b,v>0. Exactness on
e₁ identifies ker H(R) with ker D(N), using z↦(z,0) and the first
differential (B,D)ᵗ. The first kernel contains (rad R)ᵇ and the second
has dimension at most vm. In the e₂ restriction the injective first
differential sends (rad S)ᵛ into (M rad S)ᵇ⊕0 since (rad S)²=0. Hence

    br≤vm,          vs≤b(m−t),          rs≤m(m−t).              (4)

Now p₂=1 gives r=λp₁²−1, s=λ−1 and m=λp₁. Nonfreeness of M implies
t≥p₁+1. Consequently (4) would give

    (λp₁²−1)(λ−1) ≤ λp₁(λp₁−p₁−1),

or λ(p₁−1)+1≤0. This contradiction proves the assertion.

The proof uses the actual matrices in the resolution twice, first to
force a stable splitting and then for the two opposite dimension bounds
in (4). The Euler and endpoint weight conditions alone do not give (3).

## Growth inequalities without a Loewy assumption

For any split two-simple dimension-two failure, both primitive injective
rows have vⱼ,bⱼ>0. For sufficiently large i let Dⱼ,ᵢ denote the map
induced by Dⱼ on Torᵢ^R(N,k), and Hⱼ,ᵢ the map induced by Hⱼ on
Torᵢ^S(M,k). Put Y₁=DR, Y₂=DM as right R-modules and Z₁=DN, Z₂=DS as
right S-modules. Superscripts on β below specify the corner algebra.
There are exact equalities of integers

    βᵢ₊₁ᴿ(Yⱼ)=uⱼβᵢᴿ(N)+vⱼβᵢ₋₁ᴿ(N)−rank Dⱼ,ᵢ−rank Dⱼ,ᵢ₋₁,
    βᵢˢ(Zⱼ)=aⱼβᵢˢ(M)+bⱼβᵢ₋₁ˢ(M)−rank Hⱼ,ᵢ−rank Hⱼ,ᵢ₋₁.        (5)

For the first equality, the e₁ restriction in the singularity category
is Cone(Dⱼ:Nᵛ→Nᵘ)[1]. For the second it is Cone(Hⱼ:Mᵇ→Mᵃ).
Taking high Tor yields the cokernel in one degree and the kernel in
the neighboring degree. These formulas also follow from the ordinary
long exact sequences by removing the projective terms.

Each Torᵢ^R(N,k) is a finite left S-module by the original bimodule
structure; each Torᵢ^S(M,k) is a finite left R-module. Since the matrix
entries belong to the respective radicals, its cokernel contains at least
as many dimensions as the top of the target, and its kernel contains the
socle of the source. For a split local algebra L, a module of dimension
d has both top and socle dimensions at least d/(dim L), by its free cover
and its injective envelope. Thus the first line of (5) lies between
1/(dim S) and 1 times uⱼβᵢᴿ(N)+vⱼβᵢ₋₁ᴿ(N); the second lies between
1/(dim R) and 1 times aⱼβᵢˢ(M)+bⱼβᵢ₋₁ˢ(M).

The Betti sequences on each side therefore have the same growth, up to
two fixed positive multiplicative constants independent of the index:

    βᵢᴿ(DR) ≍ βᵢᴿ(DM) ≍ βᵢᴿ(N),
    βᵢˢ(DS) ≍ βᵢˢ(DN) ≍ βᵢˢ(M).                                (6)

Indeed consecutive Betti numbers of an infinite resolution over a
fixed split local L are uniformly comparable. Minimality gives
βᵢ₊₁≤(dim rad L)βᵢ. At positive stages the kernel of the matrix with
source L^{βᵢ} contains soc(_L L)^{βᵢ}, so (dim L)βᵢ₊₁≥βᵢ. Use vⱼ>0
in the first line and aⱼ>0 in the second. In particular unbounded Bass
growth of a corner rules out a bounded-Betti cross module in the
indicated direction, including a periodic one. Equality of growth
rates alone does not exclude local rings for which all these modules
already have the same rate.

If only S has square-zero radical dimension s, the modular argument
also imposes a restriction on the other corner. Write

    L = ker((M/M rad S)⊗ₖ rad S → M rad S).

This left R-module is annihilated by MN: it lies in copies of
M/M rad S, on which MN acts as zero since M(NM)⊂M rad S. Its underlying
vector space is the first syzygy of M as an S-module. The higher syzygies
are its successive tensors with rad S, and an R-endomorphism acts there
on the L component. This description of the action at the first syzygy
is independent of the vector-space section used for the projective cover,
since changing the lift only contributes a factor (rad S)².
Consequently, for h=rank(H₂:L^{b₂}→L^{a₂}), the second line of (5) gives

    γ(sa₂+b₂) − (s+1)h = s(s²−1),       h ≡ −1 (mod p₂).       (7)

The congruence follows by the same reduction as after (3). In particular,
if p₂>1 the action of the diagonal H₂ on the explicitly specified
R/MN-module L must have rank at least p₂−1. If rad R=MN then h=0 and
p₂=1, even without a square-zero assumption on R.

## Truncated polynomial corners

Suppose (rad R)²=0 at the left-socle vertex, and suppose the other
corner S is the commutative truncated polynomial algebra on q≥2 variables
with all monomials of degree L≥2 zero. The same argument applies to the
truncated free associative algebra with this cutoff. Write c=dim S,
σ=dim J^{L−1} for J=rad S, and t=dim M/MJ. Then in a failure one needs

    (dim R−1)(c−1) ≤ m(m−t),       p₁(p₂t−p₁)<p₂².             (8)

In particular p₂≥2 and p₁<p₂². Thus any squarefree dimension c suffices
to exclude a failure, including higher Loewy lengths. For each fixed S
the possibilities for the other Cartan weight are finite, since p₂²|c.

To see this let K⊂JSᵗ be the kernel of a minimal free cover of an
arbitrary finite right S-module M. Put hᵢ=dim Jⁱ/Jⁱ⁺¹. Give K the
filtration induced from Sᵗ. In the associated graded submodule, take
leading monomials of a basis at each degree using a multiplication-compatible
ordering and retaining the free-coordinate label. The next degree contains
at least all distinct nonzero one-variable extensions of these monomials.
For commutative monomials of degree i, choose a uniformly random monomial
with exponents α and add one to its jth exponent with probability
(αⱼ+1)/(i+q). The resulting monomial is uniform at degree i+1: for output
β its probability is Σⱼ βⱼ/((i+q)hᵢ)=1/hᵢ₊₁. Hence the fraction occupied
at degree i+1 is at least the fraction at degree i, applied separately to
each free-coordinate label. In the free associative algebra all q one-letter
extensions are distinct. Thus for 1≤i<L the dimension of grᵢK is at most
hᵢ dim(K∩J^{L−1}Sᵗ)/σ. Summing these inequalities gives

    dim(M J^{L−1}) ≤ tσ − σ dim K/(c−1) = σ(m−t)/(c−1).

The injection on the last projective of a row with b,v>0 sends
(J^{L−1})ᵛ into (M J^{L−1})ᵇ. The other endpoint kernel bound is
b(dim R−1)≤vm. Combining them gives the first inequality of (8).
Substituting c=λp₂² and m=λp₁p₂ gives t≤p₁/p₂+p₂/p₁−1/m.
Since p₂t−p₁ is a strictly positive integer, this proves the claimed
strict inequality and the assertions following it.

In fact no commutative truncated polynomial S in this class can occur,
even when its length is divisible by squares. This holds for any number
of variables, every truncation and every characteristic. For L=2 this
is the square-zero-corners theorem, and a single variable gives a
Frobenius corner. Suppose d≥2 variables and L≥3, and now write c=dim S.

Let Q=k[x₁,…,x_d], let V be the span of its variables, and let
C_i be the image over S of the ith Koszul differential
δ_i:S⊗∧ⁱV→S⊗∧ⁱ⁻¹V, for 1≤i≤d. Set C_{d+1}=0. One has

    Ωk=C₁,          ΩC_i=C_{i+1}⊕k^{h_i}                         (9)

for nonnegative h_i. In coefficient degrees below L−1, the equations
δ_i z=0 are unchanged by passing to S, and the polynomial Koszul
complex is exact there. All remaining kernel elements are represented
by a complement in coefficient degree L−1, a semisimple summand.
The columns of δ_i give the minimal free cover of C_i, since there
are no constant relations.

The modules k,C₁,…,C_d are pairwise nonisomorphic indecomposables.
For C_i a lifted endomorphism on its free cover induces a scalar matrix
on its top ∧ⁱV, as follows. The degree-one relations are exactly the
images of ∧ⁱ⁺¹V under the polynomial Koszul differential, since L≥3.
For any (i+1)-subset A of the coordinates, its relation has nonzero first
tensor components only in the coordinates of A. Applying 1⊗g for the
map g on ∧ⁱV preserves that condition. A linear combination of Koszul
relations with this condition contains only the relation for A: for an
outside first coordinate j, the basis components indexed by the distinct
sets containing j cannot cancel one another. It follows that g acts on
each i-face of A by the same scalar. The graph of i-subsets joined when
they are faces of a common (i+1)-subset is connected when i<d. When
i=d the top is one-dimensional. Thus the endomorphism ring is local:
the kernel of its action on the top is nilpotent. The ordered pair of
top dimension and number of linear relations is
(binom(d,i),binom(d,i+1)). The ratio of its entries distinguishes i,
and every C_i has nonzero radical, as its linear matrix has a nonzero
quadratic multiple.

On their additive category define the integral additive function

    ℓ(k)=1,          ℓ(C_i)=dim C_i−c binom(d−1,i−1).

It satisfies ℓ(ΩZ)=−ℓ(Z). In fact the free cover of C_i has rank
binom(d,i), and (9), dimensions and Pascal's identity give the claim.
For k use dim C₁=c−1. If all sufficiently high syzygies of a finite
module Z lie in this category, set ℓ(Z)=(−1)ⁿℓ(ΩⁿZ) for n large.
This is well defined, additive and congruent to dim Z modulo c,
since a syzygy negates ordinary dimension modulo c.

We calculate ℓ(DS) and at the same time show it is defined. The
polynomial resolution of Q/(x₁,…,x_d)^L has linear maps after the
first, which has degree L. One elementary proof lists the degree-L
monomials in decreasing lexicographic order. If j is the largest
index dividing the next monomial u, the colon of the preceding monomial
ideal by u is (x₁,…,x_{j−1}). Resolving each such quotient by the
Koszul complex and attaching its shift by L gives free generators in
degree L+i−1 at homological degree i≥1. The maps are minimal by degree.
Dualizing this resolution over Q and reversing it gives a polynomial
resolution of DS, up to an internal shift, with its final free rank one
and its final map of degree L, and with all its other differential
matrices linear. For the duality, use the complete intersection
Q/(x₁^L,…,x_d^L), whose Q-dual is its shift by d from the Koszul
complex and which is Frobenius by the pairing of complementary monomials.
Derived Hom adjunction then identifies Ext_Q^d(S,Q) with DS up to
internal shift and kills all other degrees.

Let r₀,…,r_d=1 be the free ranks of this resolution of DS. Reduce its
maps to S and denote their images by D_i for 1≤i≤d, putting D₀=DS.
Its final image D_d is zero. Every D_{i−1} has a minimal free cover
of rank r_{i−1}, and

    ΩD_{i−1}=D_i⊕k^{u_i},      1≤i≤d.                          (10)

At i=1 this is right exactness of tensor, with u₁=0. At later stages
the outgoing differential is linear. Its kernel in coefficient degrees
below L−1 is the image of the incoming polynomial matrix, by polynomial
exactness. In the final stage that incoming matrix has degree L so
contributes nothing. The complement in coefficient degree L−1 is an
ordinary semisimple direct summand. No constant relation is introduced
by truncation. This proves (10), and descending induction gives that
every D_i eventually has all syzygies in add(k,C₁,…,C_d).

Put E(Z)=(dim Z−ℓ(Z))/c on this class. By (10) and the free covers,
E(D_{i−1})+E(D_i)=r_{i−1}, since E(k)=0. The full alternating sum of
the polynomial ranks is zero because DS has finite length over the
positive-dimensional domain Q. It follows that

    E(DS)=r₀−r₁+⋯+(−1)^{d−1}r_{d−1}=(−1)^{d+1},
    ℓ(DS)=c(1−(−1)^{d+1}).                                     (11)

By (1), in sufficiently high degrees ΩⁿDS is the direct sum of
a₂ copies of ΩⁿM and b₂ copies of Ωⁿ⁻¹M. To justify the ordinary
isomorphism, lift a roof in the singularity category to bounded-above
projective resolutions; a bounded projective cone has a contractible
left tail. The resulting stable syzygy isomorphism is an ordinary
one because positive minimal syzygies over a split local algebra have
no projective summands. Indeed any radical matrix from a nonzero free
module kills a nonzero left-socle column. As a₂>0 and the category above
is closed under summands, ℓ(M) is defined. Write ℓ(M)=m+cz with z integral.
Then (1), (11), and a₂−b₂=p₂w₁ yield

    1−(−1)^{d+1}=w₁(p₁+p₂z).

The left side is zero or two. The congruence p₁w₁≡1 modulo p₂ therefore
forces p₂=1. Inequality (8) rules this out.

## Commutative Golod corners and rational Bass series

For a non-Gorenstein commutative artinian Golod corner, its Bass sequence
grows at least exponentially. The hypotheses in the treatment by
Christensen–Striuli–Veliche hold since its socle dimension is at least
two, and embedding dimension one would give a hypersurface. The same
growth conclusion holds for a commutative non-Gorenstein radical-cube-zero
corner. Consequently (6) forces exponential lower growth for the two
crossed sequences compared to this corner. The comparison up to constants
does not imply that each consecutive ratio of a crossed sequence is
greater than one. [Christensen–Striuli–Veliche, Main Theorem, arXiv v2,
TeX lines 598–623 and 895–903](https://arxiv.org/abs/0812.4672v2).

If rad R=MN, the stronger exact splitting (1) applies. At all sufficiently
large n it even gives isomorphisms of ordinary minimal syzygies

    Ωⁿ(DS) ≅ (ΩⁿM)^{a₂} ⊕ (Ωⁿ⁻¹M)^{b₂}

and the same assertion with DN,a₁,b₁. Indeed a stable isomorphism of
bounded complexes lifts after sufficiently many syzygies to an isomorphism
modulo projectives. This follows by lifting a roof to bounded-above
projective resolutions: a bounded projective cone has a contractible
left tail. Minimal positive syzygies over a split local algebra have no
free summand, as no nonzero free module embeds by a radical matrix into a
finite free module. Thus the stable isomorphism of syzygies is an ordinary
one. In particular DS cannot have indecomposable syzygies arbitrarily far
out in its resolution in this case.

Suppose the Bass series is C(t)/Δ(t) with C,Δ in ℤ[t] and Δ(0)=1, as
for artinian Golod S by the rational Bass formula in the same source
(TeX lines 817–839). If a=a₂ does not divide b=b₂, then a necessary
arithmetic condition is

    C(t) ∈ (a+bt, Δ(t)) ℤ[t].                                  (12)

In fact (2) gives P_{DS}−(a+bt)P_M a polynomial. The tail coefficients
uᵢ of ΔP_M, which are integers, therefore satisfy a uᵢ+b uᵢ₋₁=0.
In lowest terms the denominator of b/a exceeds one, so integrality
of all future uᵢ forces them all to vanish in this tail. Thus ΔP_M is
an integral polynomial, proving (12). A prime modulo which Δ and a+bt
have a root where C does not vanish will obstruct the row. If a common
denominator for the Bass series and P_M is already known, the same
condition holds with that denominator without any restriction on a,b.
This test does not give a contradiction for arbitrary Golod corners.

## The noncommutative truncated free algebra

Suppose (rad R)²=0 and S=k⟨x₁,…,x_q⟩/Jᴸ, where J is the ideal of the
variables and q,L≥2. Then id(_A A)=2 again implies id(A_A)=2. Every
primitive projective row used here is a row of the ordinary algebra A.
We may assume L≥3 by the two square-zero corners result.

Set c=dim S and σ=q^{L−1}=dim J^{L−1}. The right S-module M is faithful
by the left regular socle condition. Joint multiplication embeds J^{L−1}
in Homₖ(M/MJ,MJ^{L−1}), so σ≤t dim MJ^{L−1}. Together with the shadow
bound proved before (8) this gives

    c−1 ≤ t(m−t).

These inequalities apply to either kind of truncation considered above.
They exclude p₁=1. Indeed (8) already gives p₂≥2 and t≤p₂ when p₁=1.
Here c=p₂ m. If t<p₂ then t(m−t)<c−1. If t=p₂ then t(m−t)=c−p₂².

Put T_h=S/Jʰ for 1≤h<L. Every positive syzygy is a sum of these modules,
and ΩT_h=T_{L−h}^{qʰ}. For the first assertion take K⊂JSᵗ inside a
minimal free cover and use the filtration induced by the ambient free
module. In its degree-i piece choose a complement W_i to the extensions
of the piece of degree i−1 by one letter. Right multiplication identifies
the ambient piece of degree i with that of degree i−1 tensored with the
letter space, preserving direct-sum decompositions. Thus the successive
extensions of all W_i form a graded direct sum giving gr K. Lift bases
of W_i to K. Any lift of initial degree i generates a copy of T_{L−i}
because all its extensions through degree L−1 have independent leading
terms, and all longer extensions vanish. The resulting sum maps
isomorphically to K by the associated graded isomorphism. The quotients
T_h are indecomposable with distinct lengths. On sums of them Ω² acts
by taking qᴸ copies.

As a right S-module DS is generated by the duals of words of length L−1.
Grade DS by reversed word length. In coefficient degree i, 0≤i<L, the
kernel in its graded free cover has dimension σqⁱ−q^{L−1−i}. Subtracting
q times the preceding dimension gives the number of new generators in
degree i≥1. Therefore

    ΩDS = ⊕_{h=1}^{L−1} T_h^{(q²−1)q^{h−1}}.

Write ΩM=⊕ T_h^{d_h}, β=Σ d_h, C=q²−1 and a=a₂,b=b₂. Taking sufficiently
large even syzygies in (1), then cancelling equal positive factors qᴸ
in the indecomposable multiplicities, gives Ω²DS=(Ω²M)^a⊕(ΩM)^b. At
each h this reads

    a q^{L−h} d_{L−h} + b d_h = C q^{2(L−h)−1}.                (13)

Let k₀=p₂t−p₁. The dimension of ΩM is c k₀/p₂. The top of DS has
dimension σ and the top of ΩDS has dimension (q+1)(σ−1), hence
dim Ω²DS=c q(σ−1). Taking the dimensions of the same isomorphism gives

    a β = q(σ−1)+w₁ k₀ ≡ −q (mod p₂).

Here qᴸ−1=(q−1)c and p₁w₁≡1 modulo p₂, so q is a unit modulo p₂.
The dimension formula for T_h gives Σ qʰd_h=β+(q−1)dim ΩM≡β modulo p₂.
Summing (13) now yields −2q≡q^{2L−1}−q, or q²≡−1. The equations at 1
and L−1 give Cq≡Cq^{2L−2} since the left side for h=L−1 is q times
that for h=1 modulo p₂, using a≡b and qᴸ≡1. Consequently p₂ divides
C(q³−1), and the other congruence reduces this to p₂|2(q+1). Since
gcd(q²+1,2(q+1)) is 1 for even q and 2 for odd q, we obtain p₂=2
and q odd. The bounds (8) and the exclusion of p₁=1 now give p₁=3
and t=2. The divisibility 4|c forces L even because q is odd.

For the last bound, N(MJ^{L−1})=0 and (rad R)MJ^{L−1}=0, by NM⊂J
and rad R=MN. Thus MJ^{L−1} is in the left regular socle of Ae₂.
Dualizing that socle gives the top of I₂, so a≥dim MJ^{L−1}≥σ/2.
For L≥4 this ensures a>C. In (13) the equation at h=L−1 therefore
forces d₁=0 and b d_{L−1}=Cq. The equation at h=1 then gives
a/b=q^{L−3}. If L≥6, the bound a≥σ/2 also gives a>Cq. The equation
at L−2 similarly forces d₂=0, and its pairing with the one at 2 gives
a/b=q^{L−6}. These ratios contradict each other. For L=4 the first
ratio gives a=bq, and the equation at h=2 reads

    b(q³+1)d₂=(q²−1)q³.

This would make q³+1 divide q²−1 since q is coprime to q³+1, which
is impossible. This excludes all lengths and all numbers of generators.
