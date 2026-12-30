# Restricting residue fields of a finite host

Date: 2026-11-19T15:11:54+09:00
Agent: /root/transport
Status: proved/agent, not independently audited or owner-checked.

## Projective covers over the smaller ring

Let A be a finite-dimensional basic algebra over k with primitive
idempotents e_j, radical J and A/J=∏ D_j a product of division algebras.
Choose a division k-subalgebra K_j⊂D_j at each vertex, with right
dimension d_j=dim_(K_j) D_j. Let B be the inverse image of ∏ K_j
in A. No splitting of the projection A→A/J is required. The radical
of B is J since J is nilpotent with semisimple quotient. The e_j
are still primitive. Write R_j=e_j J and res for restriction to B.
All modules are right modules.

For an A-module M with n_j old top copies at j there is an isomorphism

    Ω_B(res M) ≅ res(Ω_A M ⊕ ⊕_j R_j^{n_j(d_j−1)}).             (1)

In fact a B-projective cover uses n_j d_j copies of e_jB. Extend
its top generating vectors to an A-map from the corresponding sum
of e_jA to M. It is surjective, with n_j(d_j−1) redundant projectives
at j. Explicitly the minimal A-cover splits off this cover and
a projective on which the map is zero; this follows by lifting a
map to the minimal cover and applying Nakayama to split the redundant
summands. The sum of e_jB in the original cover embeds componentwise
in the sum of e_jA, and both have exactly the same radical. Since
the original B-cover is minimal, its kernel is precisely the
intersection of the A-map's kernel with this common radical. Decomposing
the A-cover as above gives Ω_A M on the minimal summand and R_j on
each redundant summand. An invertible change of A-projective coordinates
preserves the radical and identifies the resulting kernels as A-modules
inside that radical. This proves (1). In particular no flatness of
A over B is used. The initial syzygy of the new simple is

    Ω_B S_i^B = res R_i,       R_i=Ω_A S_i^A.

Let U be the set of j with d_j>1. For finite-global-dimension A draw
on U an arrow i→j if Ext_A^r(S_i^A,S_j^A) is nonzero for some r≥1.
Then

    gldim B<∞  iff  gldim A<∞ and this graph is acyclic.           (2)

If A has infinite global dimension, its simple syzygy terms survive
as direct summands under iteration of (1), after the first step with
R_i. If A has finite global dimension, a chain starting at R_i that
follows only the old syzygies terminates in bounded time. The extra
terms in (1) can restart it at R_j precisely when j∈U and the top
of one of Ω_A^r(S_i^A), r≥1, contains S_j^A. This is exactly the
stated Ext arrow, by a minimal projective resolution. A directed
cycle gives actual repeated summands by concatenating the corresponding
finite strings of syzygies; each R_i on such a cycle is nonzero. If
the graph is acyclic, each branch can restart only finitely many
times, with uniform bound |U| on the number of distinct restricted
vertices visited after an unrestricted initial vertex. Each intervening
old portion has length at most gldim A+1. This proves (2).

With source-row Cartan convention put Δ=diag(d_j−1). The new Cartan
matrix is

    C_B=C_A+(C_A−I)Δ.

Indeed every old composition factor of R_i at j yields d_j new
composition factors and the new simple top still contributes one.
When A has finite global dimension the determinant ratio is

    det C_B / det C_A = det(I+(I−C_A^(-1))Δ).

Here C_A^(-1) is the alternating sum of the matrices of indecomposable
projective multiplicities in the old minimal simple resolutions
(with homological degree zero giving I). Thus off-diagonal support
of I−C_A^(-1) is contained in positive Ext support, and its diagonal
can be nonzero only if there is a positive self-Ext. Expanding along
the identity columns outside U reduces the last determinant to the
U-principal block. If the Ext graph there is acyclic, its positive
Ext multiplicities are all strictly upper triangular after topological
ordering. Hence the reduced determinant is one and det C_B=det C_A.
This includes arbitrary simultaneous restrictions and unequal residue
division algebras.

## A finite two-head host and a negative restriction

Take k=F_3, K=k(t), D=K[T]/(T³−t). The simplest host is the scalar
extension to D of the following finite k-algebra Γ. There are two
vertices; X={x,x',x''} are arrows 1→2, y,r are arrows 2→1 and
c is one further arrow 1→2. Order the four types X<y<c<r, allowing
precisely the strictly increasing composable paths. For a positive
arrow a the kernel of e_end(a)Γ→aΓ is the direct sum of bΓ over the
composable forbidden next arrows b, by monomial path bases. Types
strictly decrease in a minimal resolution and the four-letter forbidden
chain r,c,y,x attains the bound. Thus gldim Γ=4. Counting increasing
paths gives C_Γ=[[11,7],[3,2]], of determinant one.

For a nonsplit finite host with the same data use instead the Ore
construction of [the Ore extension](2026-11-19-151154-minimal-resolutions-under-a-purely-inseparable-ore-extension.md) over K. Set δ_0(x')=x'',
zero otherwise, s=x+y+c, z_0=xr, δ=δ_0+ad(s), and z=z_0+s³. The
quadratic ideal is preserved. The derivation δ_0 annihilates s,z_0,
satisfies δ_0³=0 and commutes with ad(s). The socle path z_0 is
central. Consequently δ³=ad(z), δ(z)=0, and z is noncentral outside
the socle (s³=xyc and s³r=xycr≠0). Adjoin [u,a]=δ(a), u³=t+z.
With v=u−s, [v,a]=δ_0(a) and v³=t+z_0. The homogeneous path x r
is a degree-two obstruction to a residue section at vertex 1:
every lift of its fixed residue root has form e_1 v+q with q of
path length at least two. Modulo the third radical power its cube
is t e_1+xr+δ_0²(q)=t e_1+xr. Indeed terms with two q-factors
vanish modulo that power and the three single-q terms give ad(v)²q
in characteristic three. The square of δ_0 on path coefficients
vanishes since an increasing path contains at most one X-arrow;
the powers of v commute with v. Thus this host has no K-section
at its first vertex. Ore induction carries the minimal resolutions
just described to this host, so it has global dimension four and
Cartan [[11,7],[3,2]] too.

In either version of the host restrict only vertex 1 from D to K.
The resulting ordinary algebra B has right Cartan

    C_B = [[31,7],[9,2]],       det C_B=−1.

The finite host has a positive self-Ext at vertex 1 from the two
forbidden arrows c,y. More precisely, over Γ each x-type right ideal
is projective (there are no smaller composable types), and cΓ has
one forbidden next arrow, y. Hence the old R_1 has top supported
only at vertex 2, and Ω_A R_1 has a copy of S_1^A in its top, via
the summand yA for the split host, or the induced yΓ for the Ore
host. Applying (1) first to R_1 and then to Ω_A R_1 shows

    Ω_B²(res R_1) contains (res R_1)² as a summand.

Thus Ω_B^(2t+1)(S_1^B) contains at least 2^t copies of res R_1
for every t≥0. The sign flips but projective resolutions cease to
terminate. No ungradability assertion concerning the smaller ring
B is needed.

An indecomposable returning summand is obtained by taking M=res(cΓ
induced to A). Its top lies at the unrestricted vertex 2 with a single
copy, so M is indecomposable. Its first B-syzygy is res(yΓ induced
to A), by the unique forbidden continuation and absence of a redundant
vertex-2 cover. The latter has old top S_1^A, so its B-syzygy contains
two copies of res R_1, each containing M. Thus Ω_B²M contains M²
as a direct summand.
