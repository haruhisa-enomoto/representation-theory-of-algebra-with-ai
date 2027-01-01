# An ordinary singularity comparison for the tensor constructions

Date: 2027-01-01T00:53:36+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Write T_A for the ordinary singularity category of finite **right**
A-modules. Use finite-dimensional algebras over an arbitrary field k,
k-linear triangle functors, homological degrees and minimal syzygies.
The resolutions compared below are on the **left**.

Use the controlled algebras from the following proofs. Include the
disk and pencil tests of the control statements.

* [Two simples with eighth radical power zero or three with fifth
  power zero](2026-12-24-125313-all-finite-projective-dimensions-controlled-on-two-simple-modules.md).
* [Three or four simples with fourth radical power
  zero](2026-12-24-181903-all-finite-resolutions-on-three-simples-at-loewy-length-four.md).
  Use at least one letter in the presentation for the three-simple
  case, adding a redundant letter if necessary.

Either choice of actions works, including products of different and
identical actions on separate factors. Thus the input tensor operations
can use arbitrary finitely presented k-algebras and k-central bimodules
finite projective on the right.

**Theorem.** Suppose A is any of these algebras, B is arbitrary, and
F:T_A→T_B is an ordinary triangle functor with thickly generating image.
There are constants C≥1 and h≥0 such that for every finite left
B-module X of finite projective dimension there is a finite left
A-module W_X of finite projective dimension with

    |Ω_B^{n+h} X| ≤ C |Ω_A^n W_X|,        |Ω_A^n W_X| ≤ C |Ω_B^n X|       (1)

simultaneously for all n≥0. Here |−| is k-dimension and Ω⁰ is the
identity. In particular unbounded little left finitistic dimension
for B implies it for A. Between two algebras on the list an ordinary
triangle equivalence gives (1) in both directions.

There is a version including infinite resolutions. Given λ≥1 one can
choose the presentations and test multiplicities in every construction
on the list so that (1) holds also for every X with

    liminf |Ω_B^n X|^{1/n} < λ.                                         (2)

One keeps the specified number of simples and radical bound. A
finite-pd X always satisfies (2). The hypotheses on the choices for
(2) are given in §§3 and 6. The result for finite pd uses λ=1.

The [enhanced comparison](2026-12-24-061719-what-the-enhanced-left-singularity-category-remembers-about-all-right-resolutions.md)
applies to arbitrary algebras and all X. Here the ordinary category
suffices for (1) in the indicated range. The main point is that one
can recover the admissible representations and their recurrence from
a homological functor. One only has triangle maps, kernels, images
and filtrations. There is no lifting hypothesis on F.

## 2. Homological functors with values in arrays

Fix an index set of rows, here a set of representatives X of the
modules in (2). Use arrays of finite k-spaces indexed by X and n∈ℤ.
Take arrays of linear maps modulo agreement for all X and all n≥N
for some N. Denote the resulting split abelian category by V. Indeed
kernels, cokernels and splittings can be taken pointwise, and changing
a representative changes none of these up to isomorphism. In particular
any finite diagram and its finitely many equations or exactness
conditions hold pointwise after one common cutoff.

Write H_n(U) for an array valued homological functor, using n as the
running index. Thus replacing n by n−1 means reindexing the array,
and H_n(U[1])=H_{n−1}(U). From B one gets such a functor on T_B by

    U ↦ (H_n(U⊗ᴸ_B X))_{X,n}.

A fixed bounded complex of projectives goes to zero with one common
cutoff, so the construction passes through the Verdier quotient.
Pull back by F to T_A and then to Dᵇ(mod-A). Call the pullback H.
For the semisimple right module S_A=A/rad A put

    b_X(n)=|Ω_B^n X|,                   v_X(n)=dim H_n(S_A)_X.

As in [§3 of the enhanced comparison](2026-12-24-061719-what-the-enhanced-left-singularity-category-remembers-about-all-right-resolutions.md#3-proof-of-1-and-growth-laws),
there are N,t,L such that for n≥N, uniformly in X,

    v_X(n) ≤ L ∑_{|i|≤t} b_X(n+i),     b_X(n) ≤ L ∑_{|i|≤t} v_X(n+i).      (3)

In fact F(q_A S_A) and q_B S_B each thickly generate T_B. Every
finite construction with sums, summands, shifts and triangles gives
the upper bound by finitely many translates. Evaluation on q_B S_B
gives the dimensions of the tops of Ω_B^n X, comparable with b_X(n)
by the bound on projective covers. Every fixed object tested by H is
likewise bounded by a finite sum of translates of b_X with fixed
multiplicities. The same holds for subquotients of finite sums of
such objects in V.

One consequence will be used several times. Suppose y_X(n) is
nonnegative and bounded as just described and, uniformly on a tail,

    y_X(n+p) ≥ c y_X(n),               p≥1, c≥λ^p.

Then y vanishes on a common tail. Indeed a positive value on the
tail in any row would give exponential lower bounds on an arithmetic
progression. For each large n choose a point of that progression at
a fixed bounded distance ahead such that every translate in the
upper bound there has index ≥n. The one-step inequality
b_X(j+1)≤K b_X(j) would give liminf b_X(n)^{1/n}≥λ in this row.
This contradicts (2). In particular the approach works even if the
low values in (2) occur very sparsely.

## 3. Why the tests vanish

Write A=G⋉I_G with square-zero ideal I_G as in the constructions.
Inflate right G-modules to A. Suppose S_b⊗D is a direct bimodule
summand of I_G with S_b a left vertex simple and the right module D
having a top at b. Then Ω_A D contains D as a summand. Indeed the
kernel of the projective cover of D contains the entire ideal part.
Inside the radical of the cover the projection onto this copy of D
is A-linear, since (rad G)S_b=0 and the ideal squares to zero.
The same argument gives c copies for c summands. More generally
if the top of a right module Y contains a vector at b admitting a
lift annihilating S_b⊗D, then Ω_A Y contains D by the same projection.
In the singularity category q_A D≃q_A(Ω_A D)[1].

Here are the checks on the tests. Use the notation of the two control
proofs in §1 and the coefficient conventions there.

* In the directed bases each disk is present on each left simple,
  so take b at the top of that disk. A pencil at 1,0 has top at
  1 and is present on S₁.
* In the two-vertex base Γ′, the tests are D⊗_Γ U from
  [§2 of the two-simple control](2026-12-24-125313-all-finite-projective-dimensions-controlled-on-two-simple-modules.md#2-tests-by-simple-summands).
  They occur on S₁. In the formula with spaces D₀⊕D₂ and
  D₁⊕D₀⊕D₂, the D₁ at vertex 1 gives a top there for the first
  disk and pencils, the last D₂ at 1 for the second disk.
* In the three-simple fourth-power case use the
  [three types of tests](2026-12-24-181903-all-finite-resolutions-on-three-simples-at-loewy-length-four.md#2-the-linear-terms-of-an-arbitrary-resolution)
  on S₁. The first test has top at 1. In the other two, the top
  at 3 has a lift in the cover whose product with c₁ is a nonzero
  vector in Ω_A D at 1. Here c₁ is an arrow of index **one**,
  acting by zero on D. This vector lies outside the radical of
  Ω_A D by its path length, and kills the indicated ideal summand
  since c₁ S₁=0. Thus Ω_A² D contains D.

Omit vacuous zero tests. With multiplicity c the argument gives
Ω_A^p D containing c copies of D, with p=1 or 2 as indicated.
Consequently

    H(D)=0                                                              (4)

by §2 if c≥λ^p. For λ=1 all the original tests suffice. Arbitrarily
many extra copies are harmless since all these summands are acyclic
on the prescribed admissible inputs.

## 4. Passing from projective resolutions to homological functors

We record the device used when the base G has infinite global
dimension. Let H be a k-linear homological functor on Dᵇ(mod-G)
with values in V, in the sense of §2. We use the same letter for
its restriction along inflation. Write Z_n=H_n(G) with the induced
left G-action. Suppose Z_n has a representative of uniformly bounded
projective dimension ≤a at every position on a common tail.

For a finite right G-module M use a projective resolution P with
finite terms. Write P_{≤r} for its brutal truncation through r,
K_r=Ω_G^r M for the corresponding kernels, with K₀=M. There are
natural functors on right modules with long exact sequences, fitting
into a natural exact sequence

    … → Hᶜ_n(M) → H_n(M) → Hˢ_n(M) → Hᶜ_{n−1}(M) → …,                  (5)

where

    Hᶜ_n(M) = colim_r H_n(P_{≤r}),
    Hˢ_n(M) = colim_r H_n(K_r[r]).

The maps on the right use the connecting morphisms of the projective
resolution. Hˢ vanishes on projectives. Both colimits here are
represented in V by subquotients of fixed finite terms of their
systems. There is a natural spectral sequence

    E²_{i,j} = Tor_i^G(M,Z_j)  ⇒  Hᶜ_{i+j}(M).                          (6)

Interpret this as a spectral sequence of arrays for fixed shifts of
the running index. Only columns 0 through a survive to E². In
particular, when the surviving columns are at most two adjacent
ones, they give a natural filtration of the answer.

Here are details on these assertions in the array category. First
apply Hom_V(E,−) for arbitrary E and take ordinary filtered colimits
of vector spaces. These Hom functors are exact since V is split.
The triangles P_{≤r}→M→K_{r+1}[r+1] give (5). Projective comparison
maps make the constructions functorial. A homotopy on the resolutions
restricts on truncations after increasing the target truncation by
one. On kernels a change of lift factors through a projective, killed
at the next connecting map. The horseshoe construction for any
short exact sequence of modules gives long exact sequences on
the colimits, using the usual shift signs for connecting maps.
In particular one can compute Hˢ on short exact sequences. For
clarity, the connecting maps for the syzygy sequences and the
vertical connecting maps in a horseshoe anticommute before shift
signs. This follows from the diagram of the two successive short
exact rows and the projective row between them, or the corresponding
triangles of truncations. Multiplying the horizontal connecting map
at stage r by (−1)^r makes these compatible.

For the first colimit use the filtration by truncations. Its first
differential is exactly the complex on P_i⊗_G Z_j, since the
identification holds for projectives and maps between them. This
gives (6). We spell out stabilization to avoid taking any countable
cutoff in V. In a fixed total degree write A_i=H(P_{≤i}),
V_i=H(P_i[i]), suppressing shifts. Use consecutive maps

    A_{i−1} → A_i → V_i → A_{i−1}[−1]

where the final shift here denotes lowering the homology index.
The differential V_i→V_{i−1} is the composite through A_{i−1}.
For i>a the images of A_{i−1} in A_i map isomorphically to the
images of A_i in A_{i+1}. Indeed the V_i component of an element
of A_i is a cycle, hence a boundary. Subtract the corresponding
connecting image from V_{i+1} to lift from A_{i−1}. Conversely,
an element from A_{i−1} killed in A_{i+1} comes from V_{i+1}
with zero differential, hence comes from a boundary there and is
zero. This proves stabilization. The usual bounded filtration
spectral sequence on a truncation with last column r>2a+3 now gives
(6) on the stabilized image. Only column r can be extra at E².
No differential can reach columns 0 through a from it. Indeed
compare to any much longer truncation. The extra column maps
to zero at E², while on columns 0 through a the comparison
remains an isomorphism page by page by naturality. Equivalently
take the filtered colimit page by page.
For each fixed column only finitely many outgoing pages exist,
and all incoming pages after a+1 vanish on this colimit. Exactness
at the limit follows also by filtering the colimit by the images
of A_i, exhaustive and constant from i>a.

For the second colimit put B_i=H(K_i[i]). Use the exact sequences
V_i→B_i→B_{i+1}→V_i with the appropriate running-index shifts.
The first differential through B_i is again V_i→V_{i−1}. For
i>a+1 the same argument gives stabilization of the images.
An element of B_i maps to a cycle in V_{i−1}. Subtract an image
from V_i to lift from B_{i−1}. A lifted element killed in B_{i+1}
comes from a cycle in V_i and therefore vanishes. All these arguments
after Hom_V(E,−) are natural in E. Thus both colimits are represented
by the stabilized images in V. Exactness and the finite filtrations
descend by the same Hom tests. In particular actions by left
multiplication on bimodules are respected throughout.

For finite global dimension Hᶜ=H directly. Otherwise (5) gives a
way to establish this identity on all modules by checking Hˢ on
generators.

## 5. Reading the columns on directed bases

Start with the directed bases G with three or four vertices. Write
d=1 or 2 respectively. Use the resolutions P(Z) from
[§2 on three vertices](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#2-a-three-vertex-algebra-determined-by-a-presentation)
and [§2 on four](2026-12-24-175026-four-simples-and-fourth-radical-power-zero.md#2-a-four-term-resolution-with-zero-cokernel-space-at-the-last-vertex).
They have one term G e_i⊗Z in each position 0≤i≤d+1, and
cokernel N(Z). Denote the right vertex simples by L_i. Put

    U_{n,i}=H_n(L_i).

For each arrow from i−1 to i its dual extension of right simples
gives a map U_{n,i}→U_{n−1,i−1}. A module supported on that pair
with the prescribed arrow matrices has connecting map the same
linear combination, by naturality and additivity. In particular
(4) on the disks makes the index-zero maps isomorphisms. Identify
the spaces U_{j+i,i} by them and write Z_j for U_{j,0}.

We recall why the arrow coefficients satisfy the length-two
equations even though there is no complex lifting H. Filter
the right regular G by powers of J=rad G. For any filtered right
module with semisimple layers, the first differential of the
homological spectral sequence is the connecting map between
adjacent layers. This follows by taking the two consecutive
steps modulo the next one. For G itself it is given by right
multiplication by each arrow on the associated graded G tensored
with its connecting map on the U's. In particular its square out
of layer zero is zero, giving every coefficient equation along
the paths of length two, with multiplication in composition order.
In the presentations above the slides give equality of the tuples
for successive arrow families, and the other equations say exactly
that these operators make Z_j a module for the input algebra R.
Here R includes both factors in the different-action case. The
pencil tests in (4) give precisely the required isomorphisms
on Z_j. These finite algebraic diagrams in V give actual finite
admissible R-modules at every position on a common tail.

For a right G-module M, filter by the vertices in increasing order,
so the part through i is the sum of the spaces at 0 through i.
The first page splits into the columns M⊗_G P(Z_j) just described.
For M=G the second page is concentrated at vertex zero, giving

    H_n(G) ≃ N(Z_n).

This respects the left action since the vertex filtration does.
For M=I_G the second page has positions d−1,d, by the bimodule
computations in the original constructions. They have values
N(T₀Z_j), N(T₁Z_j), respectively, with total index j plus the
position. Here T₀,T₁ are the two specified exact tensor operations
on R-modules, possibly identical. Both pages collapse since a
higher differential crosses at least two vertices.

The exact sequence I_G→A→G and H(A)=0 give

    H_n(G) ≃ H_{n−1}(I_G)

as left G-modules in V. It follows that Z_n has a two-step filtration
with factors

    T₀ Z_{n−d},             T₁ Z_{n−d−1}.                              (7)

Indeed every module N(Z) is generated at 0 and the kernel of the
row of first arrows from copies of the space at 0 is the graph
of the operators with index-zero projection an isomorphism.
Every map between these modules therefore induces an R-map at 0.
Applying that exact vertex functor to the filtration proves (7).
We also have

    v_X(n) = ∑_{i=0}^{d+1} |Z_{n−i}|_X.                                (8)

Here and below the subscript X selects the row of an array and
these identities hold uniformly on a tail.

## 6. Two vertices

Use the [notation of the two-simple control](2026-12-24-125313-all-finite-projective-dimensions-controlled-on-two-simple-modules.md#2-tests-by-simple-summands).
Thus G=Γ′, Γ is the directed three-vertex base, U is the Γ–G-bimodule
projective on the left, and I_G=Φ(I⊗_Γ U). Apply §5 through the
calculation of the two second pages to the functor

    M ↦ H(M⊗_Γ U)                    on Dᵇ(mod-Γ).

It is homological since the tensor is exact, and the tests vanish
by §3. We get H_n(U)≃N(Z_n), and H_{n−1}(I⊗_Γ U) is an extension
of N(T₀Z_{n−1}) and N(T₁Z_{n−2}). Its middle term is N(L_n) where
L_n is an extension of the corresponding R-modules, by
[extension closure on the directed base](2026-12-24-125313-all-finite-projective-dimensions-controlled-on-two-simple-modules.md#3-from-exactness-of-the-tests-to-the-representations).
For clarity one can use the horseshoe resolution there. The two
index-zero arrow matrices are block triangular with invertible
diagonals. The same slides and relations recover the representation
and the maps at 0. All calculations apply at individual positions
after a common cutoff.

The functor Φ on the left uses fixed sums and matrices of structure
maps. Thus the ideal sequence gives H_n(G)≃ΦN(L_n), of projective
dimension at most two by
[the two-vertex resolution](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#4-two-vertices).
Apply §4. We show Hˢ vanishes on every right G-module.

In the path table there, the right simple L₁ has projective
dimension at most one, since rad(e₁G) is the sum of the copies
a_i e₀G, each freely isomorphic to e₀G. Put

    D₀=e₀G / (E* G),              e=dim E.

Write D for its quotient retaining e₀ and b₀ only. The kernel of
D₀→D is a sum of copies of L₁. Moreover E* G≃D^e by the table,
each basis vector having only its product by b₀ in the radical.
Consequently

    Hˢ_n(D₀) ≃ Hˢ_n(D) ≃ Hˢ_{n−1}(D)^e.

If e=0 this gives zero at once. Otherwise take e≥λ, always true
for positive e when λ=1. One can arrange arbitrarily large e by
adding letters with defining relations. The bound in §2 applies
to the dimensions of Hˢ(D) by the stabilized-image description in
§4, so Hˢ(D)=0. The quotient of D by its L₁ submodule is the
remaining simple, and now exactness gives the assertion.

It follows from (6) that H_n(U)≃N(L_n), since tensor with U takes
the given resolution of ΦN(L_n) to that of N(L_n) plus identity
disks. The graph at 0 identifies Z_n≃L_n, proving (7) with d=1.
The minimal resolution of ΦN(L_n) has vertex sequence 0,1,0.
For the right simple L₁ only column 1 survives. For L₀ columns
0,2 could have a differential between them. Instead use the
summand of U on the right cut out by the vertex-0 projection
of Γ. It is D by the explicit U formula. The short exact
sequence with D and L₁ shows that the subcategory generated
by them contains L₀. Conversely both are built from simples.
We already know H_n(D) is the space at 0 of N(Z_n), and
H_n(L₁) is the single column Z_{n−1} from (6). These give both
bounds needed here. After replacing S_A in (3) by D⊕L₁, the
replacement for (8) is

    v_X(n)=|Z_n|_X+|Z_{n−1}|_X.                                         (9)

In particular the shift-width of the comparison stays bounded.

## 7. Three vertices with fourth radical power zero

Use d=2 and the path table and resolution in
[§1 of the three-simple construction](2026-12-24-180812-three-simples-with-fourth-radical-power-zero.md#1-the-base-algebra).
Write U_n,V_n,W_n for H_n on the right simples at 0,1,3. As in
§5 the first differential along radical layers defines the linear
maps α_{n,i}, β_{n,i}, γ_{n,i}, δ_{n,i} for the arrows a_i,b_i,c_i,d_i.
Its square for G gives all length-two equations. Suppress the
index i when i=0.

For the first test of §3 all products of arrows vanish. The exact
sequence with its two layers and (4) show that the map

    ( α_n    0   ) : V_n ⊕ W_n → U_{n−1} ⊕ V_{n−1}
    ( β_n    γ_n )

is invertible. For the second test use the three-layer filtration.
Its middle position at the second page receives and supports no
higher differential, so

    W_{n+1} → V_n → U_{n−1}

is exact in the middle for γ_{n+1}, α_n. We have therefore obtained
precisely the hypotheses of
[the linear calculation](2026-12-24-181903-all-finite-resolutions-on-three-simples-at-loewy-length-four.md#2-the-linear-terms-of-an-arbitrary-resolution).
To recall the argument, split V_n into the kernel of
α_{n−1}β_n and the image of γ_{n+1}. The latter is ker α_n
and β_n carries it isomorphically onto the quotient by im γ_n.
The free ca equations make the α's kill the second part and the
γ's land in it. The r_i equations, after applying α, force the
β's into the first part. The ba slides then make all β's kill
the first part, and the r_i equations give δ_{n,i}=0. The
remaining slides and relations identify the linear terms with
the direct sum of shifted resolutions P(Z_j) on Z_j=U_j,
in positions 0,1,1,3 (vertices), with its two middle slots the
first and second parts. Here P is the resolution of ΦN in that
construction. For pencil tests the upper arrow γ is injective,
so the first position on the second page is zero. The other two
must vanish by (4) and give exactly invertibility of the pencil
on each Z_j.

Filter the right G by radical powers. The computation of its first
differential just made identifies the second page in total degree n
with the graded pieces of ΦN(Z_n), in layers 0,1,2. Indeed the
differential preserves the sum of path length and position in each
P(Z_j), and that resolution is linear with only its cokernel as
homology. No higher differential can occur. The only possibility
would go from layer zero to layer two, but the former is supported
at left vertex 0 and the latter away from 0. Left idempotents act
throughout. Left multiplications by homogeneous elements of degree
r are maps of filtration degree r and therefore also act on the
associated graded by the computed maps. It follows that

    gr H_n(G) ≃ ΦN(Z_n)                                                  (10)

as graded left G-modules. The filtration is the radical filtration
since the associated graded is generated in degree zero.

In particular each H_n(G) has a minimal resolution with linear part
P(Z_n). Indeed lift generators in layer zero to obtain the projective
cover. Its associated graded is surjective, hence it is strict for
the finite filtrations. Repeating on its kernel with filtration
shifted by one lifts the successive linear maps of P. The last
kernel vanishes by its associated graded. This proves the projective
dimension bound three for §4.

Each of the first two tests D satisfies Hᶜ(D)=0. In fact the only
higher corrections to the maps of P, from the bottom up, use ba,
r_i, and cb or cbb, by the path table. The tests kill all those
paths, and their linear tensors are exact by the identity arrows.
Apply (6). Now Hˢ(D)=0 for both by (4),(5). Also Hˢ(L₀)=0 since
the right simple L₀ is projective. The first test therefore gives
an isomorphism from Hˢ_n(L₁)⊕Hˢ_n(L₃) to Hˢ_{n−1}(L₁) using the
two connecting maps β and γ. The second test makes γ surjective
since L₀ contributes zero. Thus Hˢ vanishes on all simples, hence
on every module. In this last argument one may use the long exact
sequences for the layer filtrations alone. In the second test the
bottom layer vanishes and the other two layers have the indicated
extension, so γ is actually invertible. This also shows why no
comparison on an unbounded resolution has been assumed.

It remains to compute (6) on I_G. The higher corrections to P
just listed do not change the homology of I_G⊗_G P. This is the
[elimination in §3 of the control proof](2026-12-24-181903-all-finite-resolutions-on-three-simples-at-loewy-length-four.md#3-higher-path-lengths).
In detail, r_i and cbb act by zero. The extra ba entries go from
the Y₂ disk slot in position 1 to D₀ in position 0 and are removed
by a shear using the identity on that disk. The cb entries land
in K inside the extra Y₁ in position 2 and are removed by a shear
using K→Y₁ from position 3. These are left module operations, and
all tests also kill the corrections. Thus just positions 1 and 2
survive to the second page, giving ΦN(T₀ Z_j), ΦN(T₁ Z_j) on
row j by the original tensor computation. By (5),(6) and the
ideal sequence, H_n(G) has a filtration by ΦN(T₀ Z_{n−2}) and
ΦN(T₁ Z_{n−3}).

Recover the operators using the kernel of the row of a_i from
copies of the space at 0 to the first radical layer at 1. This
works by (10) also on the middle module. Every module map induces
the corresponding R-map on the space at 0 since the graph is
functorial. That vertex functor is exact, proving (7). Equation
(8) already follows from the linear terms.

## 8. Realizing the size bounds by one module

We now have actual finite admissible R-modules Z_j in each row,
satisfying (7) beyond a fixed index, with a fixed set of translates
in (8) or (9). We use only exactness of each T_i and the compatibility
of admissibility with the chosen tensor operations. This accommodates
extensions in (7), including those for identical actions.

Give the letters 0 and 1 weights d and d+1 respectively. For any
admissible R-module Y put

    s_Y(r)=∑_{wt(w)=r} |T_w Y|,

using compositions in word order, the identity for the empty word
and zero for r<0. Write M(Y) for the inflated cokernel on Y. The
minimal resolutions by columns in the two original constructions,
[for d=1](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#6-one-step-of-minimal-syzygy)
and [for d=2](2026-12-24-175026-four-simples-and-fourth-radical-power-zero.md#5-the-minimal-resolution),
give

    |Ω_A^r M(Y)| ≍ ∑_{i=0}^{d+1} s_Y(r−i)                 (r≥0),          (11)

with uniform positive constants. Indeed resolving each branch by
its column and lifting the two shifted outputs into the ideal gives
the next branches. All composites between successive such maps
vanish since the ideal squares to zero. The ideal sequence pairs
off each new column with its image by a quasi-isomorphism, leaving
the starting cokernel. Entries are radical and in each degree
only finitely many branches occur. The top of that projective
term therefore has exactly the displayed size. This also applies
when starting in a second factor on which the operations vanish,
or with both outputs identical.

Fix l large enough for (7) throughout from l onwards. Suppress X
temporarily. For every r≥0,

    s_{Z_l}(r) ≤ |Z_{l+r}| ≤ ∑_{j=0}^d s_{Z_{l+j}}(r−j).                 (12)

For the left inequality expand (7) backwards from l+r down to
the first index ≤l on each path. Exactness allows the filtrations
to be refined after every operation. The leaves at l alone give
the left side. For the other inequality stop at the first index
≤l+d. All leaves have indices in the strip l through l+d and
all are counted on the right.

Take the actual left A-module

    W_X = ⨁_{j=0}^d M(Z_{l+j}).

Write w_X(n)=|Ω_A^n W_X|. By (8) or (9), (11), (12), and the
one-step bound on syzygy sizes, for constants independent of l, X
and n≥0,

    w_X(n) ≤ C₁ ∑_{i=−d−1}^d v_X(l+n+i),
    v_X(l+n+d+1) ≤ C₂ w_X(n).                                          (13)

For the first inequality, each nonnegative-index contribution
s_{Z_{l+j}}(n−i) is bounded by |Z_{l+j+n−i}|. For the second,
use the right side of (12) on Z_{l+n+d+1−i}. The terms
are bounded by the projective sizes at indices n+d+1−j of the
corresponding summands of W_X by (11). These indices are ≥n.

Choose l large enough that (3) applies at all indices of the first
bound and the smallest B-index there is ≥n. Then w_X(n)≤C b_X(n)
by the one-step bound. Choose h large enough that the smallest
A-index in the second part of (3) at n+h is ≥l+n+d+1.
Equation (13) and the same one-step bound give b_X(n+h)≤C w_X(n).
This proves (1), including simultaneous vanishing on tails.

## 9. Consequences

For any comparison in the theorem, if b_n(B) denotes the supremum
of |Ω_B^n X|/|X| on nonzero finite left modules of finite pd, and
m_B(r) the least size of such a module of pd at least r (infinity
if empty), then

    b_{n+h}(B) ≤ C² b_n(A),           m_A(r) ≤ C m_B(r+h)       (r≥0).

Indeed (1) at zero bounds |W_X|, and projective dimensions of
nonzero witnesses can drop by at most h. The exponential growth
rates and the size laws up to these comparisons are therefore
invariant between algebras on the list under ordinary triangle
equivalence on the opposite side.

The same comparison transfers existence of the two-sided orbits
O, E and Eₑ of the
[eight tests](2026-12-24-045846-which-kinds-of-unbounded-finite-resolutions-imply-each-other.md)
from B to A. To see this, take such an orbit g_t on B in the
closed cone generated by outgoing Hom profiles of finite-pd
modules. Approximate g_{−j} by positive finite combinations of
such profiles and apply syzygy j+t times. For each finite window
of t and prescribed finite collection of coordinates these
converge to g_t by continuity, choosing j arbitrarily large.
Use the same combinations of W_X on A. Their profiles in each
fixed position t have sizes bounded by C times the approximating
sizes on B, and at least 1/C times those at t+h on B. Take
a subnet over increasing windows, finite coordinate sets and
accuracy, including sizes in every window. This is possible by
compactness of bounded-size profile sets and the product topology,
putting zero outside each window. The limit is a two-sided orbit
by continuity and satisfies

    |g_{t+h}|/C ≤ |f_t| ≤ C |g_t|.

It is nonzero, with vanishing and exponential bounds preserved
at the indicated ends. R transfers by the b_n inequality and
[the interval theorem](2026-12-24-010156-the-syzygy-spectrum-of-modules-of-finite-projective-dimension.md).
The remaining tests B, C and Cₑ already have ordinary opposite
singularity criteria by
[the pointwise functor calculation](2026-12-24-012707-compatible-strings-of-syzygies-in-the-opposite-singularity-category.md).
Thus all eight truth values agree for two algebras on the list
with equivalent ordinary opposite singularity categories.

This argument gives existence of orbits and bounds on their
sizes. It leaves open a conjugacy of whole orbit cones under
ordinary equivalences and the comparison for arbitrary algebras.

## 10. An infinite family with the same eight answers and radius

Over each field there are infinitely many connected split basic
examples with two simples and eighth radical power zero, pairwise
admitting **no** k-linear ordinary triangle functor with thickly
generating image between the right singularity categories in either
direction. All eight tests on the left hold and all finite-pd
growth radii on the left are one. Both right finitistic dimensions
are zero and the bounded derived category of left modules is
generated as a thick subcategory by projectives and injectives.
One can alternatively impose three simples and fourth radical power
zero.

For j≥1 put w_j=2^{2^j}, N_j=w_j³. Partition the positive integers
computably into infinite sets I_p, for example by their 2-adic
valuations p≥0. Use

    g_p(n)=∑_{j∈I_p} w_j min(1,n/N_j),          u_p(n)=2^{g_p(n)}.

These are uniformly lower semicomputable, by taking finite partial
sums and approximating positive powers of two from below.
The g_p are finite and subadditive since the summands are and
∑w_j/N_j<∞. That same summable bound and termwise convergence
give g_p(n)/n→0. Thus u_p is increasing in the weak sense,
submultiplicative, u_p(0)=1 and u_p(n)^{1/n}→1.
For j∈I_p and q≠p,

    g_p(N_j) ≥ w_j,
    g_q(N_j) ≤ ∑_{i<j} w_i + N_j ∑_{i>j} w_i^{−2} = o(w_j).

This uses w_{j+1}=w_j². Hence u_p(n)/u_q(n) is unbounded in both
orders for distinct p,q.

By the [arbitrary growth law construction](2026-12-24-125528-which-resolution-phenomena-already-occur-on-two-simple-modules.md#3-arbitrary-laws-and-decision-complexity)
choose the different-action inputs giving b_{n+20}≤K u_p(n),
u_p(n)≤K b_n. Include also the
[cycle deletion](2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md)
as another different-action factor, taking the product on inputs.
Deletion has supremal normalized iterate sizes one, hence the same
bounds with changed constants since u_p(n)≥1. It supplies actual
predecessors of a nonzero projective of sizes O(n+1) by
[the minimal resolution formula](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md).
Thus Cₑ holds, giving all eight properties. The resulting b_n is
comparable to u_p(n) since u_p is nondecreasing. By §9 a thickly
generating functor in either direction would bound one law by
a constant times the other, impossible. For three simples use
[the one-syzygy refinement and its applications](2026-12-24-181903-all-finite-resolutions-on-three-simples-at-loewy-length-four.md#6-one-syzygy-per-operation)
with shift 41 in place of 20.
