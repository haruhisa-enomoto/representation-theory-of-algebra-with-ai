# Finite cone tests for negative-degree second-Serre maps

Date: 2026-10-10T01:53:06+09:00
Agent: /root/regular_ext_construction; record assembled by /root
Status: `proved/agent`, using the cited existing source and computational
inputs. Not independently audited or owner-checked. No new QPA calculation
or expanded phantom endomorphism algebra is used.

The three projected original objects give two substantial families on
which every map Id→S²[-q], q=3,4,5, has a noninvertible component:

1. Every nonzero finite extension of X_F=rF and X_G=rG, and every cone
   of a positive-degree map between their finite direct sums.
2. Every cone of a map X_E[-2]^m→X_F^n⊕X_G^p, where m>0 and n+p>0.

The second statement includes all matrices of such maps, not just the
universal exceptional mutation. Its apparent leading-dimensional escape
35m=168n+1085p is eliminated by a strictly positive next-degree excess.
These are finite construction obstructions. They do not show that all
negative-degree second-Serre cones are conservative, or that there is no
compact Serre-periodic object elsewhere in the phantom.

## 1. Conventions and inherited inputs

Let D=Db(A25-mod), B0=thick(E,F,G), and P=B0^perp. Write j:P→D,
l=j^L, r=j^R, and S for the intrinsic Serre functor of P. The ambient
Serre functor is S_A. Set X_T=rT and identify it with jX_T inside D when
forming ambient Hom complexes. This is the original right-orthogonal
convention. In the later left-orthogonal convention, these correspond
under Serre rotation to the projected inverse-Serre modules, not to the
zero projections of E,F,G themselves.

The ordinary exceptional triple has only forward Ext² groups, with
dimensions5,31,7 for E→F,E→G,F→G. Define

    K_UT=RHom_D(S_A U,T)=RHom_D(U,S_A^(-1)T).

All nine K_UT are concentrated in degree4. Their dimensions, with rows
and columns E,F,G, are

    K = [[100,288,1647],
         [ 23, 67, 384],
         [  4, 13,  76]].                              (1)

This is the existing exact rational certificate in
[inverse-Serre certificate](../../../results/gorenstein-symmetry-counterexample/liu-shen-inverse-serre.md).
It extends the Liu–Shen arXiv2609.27191v1 source table; the source triple
is at local `draft5.tex` lines550–575, and the original inverse-Serre
entries are at lines940–1015. The additional entries and purity are the
lead's preserved QPA calculation, not recomputed here.

The existing X_E calculation gives

    Ext*(X_E,X_E): 1,100,239,140 in degrees0,3,4,5,        (2)

and RHom(SX_E,X_E) has highest degree10, of dimension19600. Its complete
proof is canonical note
[the projected-E calculation](2026-10-10-010700-projected-seed-has-no-shifted-second-serre-period.md).
The current argument develops other objects and their actual cones.

For every object Z, a period S²Z=Z[q] would imply

    RHom(SZ,Z)=D RHom(Z,Z[q]).                           (3)

In particular, if Z has no negative self-Homs, every nonzero group in
RHom(SZ,Z) in a degree greater than q disproves that period. More
generally, a lower bound Ext^i(Z,Z)=0 for i<−h makes its right side
vanish above q+h.

## 2. Explicit projection triangles for X_F and X_G

Right projection is R_(S_AG) R_(S_AF) R_(S_AE). Its three actual
coevaluation triangles for F are

    F1 → F → (S_AE)[−2]^5,
    F2 → F1 → (S_AF)[−1]^24,
    X_F → F2 → (S_AG)[−1]^155 ⊕ (S_AG)^168.              (4)

For G they are

    G1 → G → (S_AE)[−2]^31,
    G2 → G1 → (S_AF)[−2]^7 ⊕ (S_AF)[−1]^155,
    X_G → G2 → (S_AG)[−1]^1009 ⊕ (S_AG)^1085.           (5)

These formulas split only coefficient complexes over k; they do not
split the mutation triangles or replace their maps.

Here is the coefficient calculation, including the only ranks needed.
For (4), applying RHom(-,S_AF) to its first triangle gives the canonical
Serre trace map k^25→k, of rank1. Its cone is k[1]^24. Applying
RHom(-,S_AG) to the first triangle gives k[1]^155; the next coefficient
map has source k[−1]^168 and target k[1]^155, so is zero by degrees.
This gives the last coefficient in (4).

For (5), the first S_AF coefficient is k[2]^7⊕k[1]^155, since the
relevant map has disjoint degrees. The first S_AG coefficient is
k[1]^960: here the trace map k^961→k has rank1. In the second step the
source is k^49⊕k[−1]^1085 and the target k[1]^960. Again the map is
zero by degrees, yielding k[1]^1009⊕k^1085. The trace maps have rank1
by the perfect Serre pairing, not a numerical rank assumption.

Applying RHom(-,F) or RHom(-,G) to these triangles and using (1) gives

| Object | dim Ext⁰ | dim Ext¹ | dim Ext² | dim Ext³ |
|---|---:|---:|---:|---:|
| X_F | 1 | 1440 | 3623 | 2184 |
| X_G | 1 | 53745 | 136204 | 82460 |

All other self-Hom groups vanish. For example X_F has contributions
5·288, 24·67+155·13, and168·13. X_G has contributions
31·1647+7·384, 155·384+1009·76, and1085·76. The coefficient maps in these
self-Hom calculations have disjoint supports, so no additional rank is
being assumed. Both alternating sums are zero, as required in P.

For later use the complete nonzero groups of RHom(X_F,E) are

    degrees1,2,3: 500,1172,672,

and those of RHom(X_G,E) are

    degrees1,2,3: 3261,7601,4340.                        (6)

For every T in {E,F,G}, the highest groups are

    H³ RHom(X_F,T)=k^(168 K_GT),
    H³ RHom(X_G,T)=k^(1085 K_GT),
    H⁵ RHom(X_E,T)=k^(35 K_GT).                         (7)

The first two complexes vanish above3, and the third above5.
Possible lower-degree maps in cross-Hom calculations, for example with
target G in (4), are not set to zero without a degree argument. They
do not affect (6) or (7).

All negative Homs among X_E,X_F,X_G vanish; their degree-zero Hom algebra
is k³. Moreover Ext¹(X_E,X_F)=Ext¹(X_E,X_G)=0, and

    Ext²(X_E,X_F)=k^5,
    Ext²(X_E,X_G)=k^31.                                (8)

The maps in (8) are exactly the projections of the original Ext² maps.
Indeed the correction terms to RHom(X_E,T) start in degree3, so the
degree-two groups and their maps are unchanged.

## 3. A finite Serre-pairing table

For U,T in {E,F,G}, Serre compatibility gives

    RHom_P(SX_U,X_T)
       = RHom_D(jX_U,jl S_A^(-1)T).                    (9)

The three left mutations in jl S_A^(-1)T are through G,F,E, in that
order. Their coefficient tops have degrees4,5,6, with dimensions

    K_GT,       7K_GT,       35K_GT.                   (10)

For U=F,G, the starting complex RHom(jX_U,S_A^(-1)T) is bounded above
by5. This follows from gl.dim(A)≤2 and the finite filtrations (4),(5):
RHom(S_A V,S_A^(-1)T) is bounded above by6, and the least negative
S_A V shift occurring in those filtrations is [−1].

Apply RHom(jX_U,-) to the three left-mutation triangles. Combining
(7) and (10), their coefficient tops are7,8,9. Thus the successive
cones have exact top degrees6,7,8. Each top is beyond the previous
upper bound, so it cannot be cancelled by an unknown map.

The resulting highest groups are:

| Source U in RHom(SX_U,X_T) | Highest degree | T=E | T=F | T=G |
|---|---:|---:|---:|---:|
| E | 10 | 19600 | 63700 | 372400 |
| F | 8 | 94080 | 305760 | 1787520 |
| G | 8 | 607600 | 1974700 | 11544400 |

The E row follows from the same existing X_E endpoint proof, with the
last coefficient140,455,2660 for T=E,F,G. The new F and G rows are
672·(140,455,2660) and4340·(140,455,2660).

In particular X_F and X_G have no period S²X=X[q] for any q: (3) would
force q=8 and the highest group to have dimension End(X)=1, contrary
to the diagonal entries. This extends the individual-seed obstruction
without computing the whole phantom generator's endomorphism algebra.

## 4. Extensions and positive-degree cones using X_F,X_G

Let U,V be nonzero objects formed by finite successive extensions of
finite direct sums of X_F and X_G. Then

    Hom(U,V[i])=0 for i<0,
    H^i RHom(SU,V)=0 for i>8,
    H^8 RHom(SU,V)≠0.                                 (11)

Negative vanishing and the upper bound are preserved by extensions.
For the last assertion, use a filtration of U and V. An extension
triangle U1→U→U2 gives a surjection
H⁸RHom(SU,V)→H⁸RHom(SU1,V), because H⁹RHom(SU2,V)=0. An extension
triangle V1→V→V2 gives a surjection
H⁸RHom(SU,V)→H⁸RHom(SU,V2). Iterating reduces to a nonzero entry in the
F,G square of section3. Filtrations have nonzero factors; the zero object
is omitted. This argument requires no choice of extension classes.

Thus every such nonzero Z has no period S²Z=Z[q] with q<8, in particular
none for q=3,4,5.

There is also a shifted cone version. For any d≥1 and any actual map

    f:U[−d]→V,
    Z=Cone(f),

with U,V as above, put h=d−1. Then

    RHom(SZ,Z) has exact highest degree8+h,
    Hom(Z,Z[i])=0 for i<−h.                             (12)

For the first statement, apply Hom to SU[−d]→SV→SZ. The complex
RHom(SZ,U[−h]) has exact top8+h, inherited from RHom(SV,U[−h]),
because the other term RHom(SU[−d],U[−h]) has upper degree7.
Meanwhile RHom(SZ,V) has upper degree8. Now apply RHom(SZ,-) to
V→Z→U[−h]. It gives a surjection onto that nonzero top8+h group; for
h>0 it is an isomorphism there. The upper bound follows from the same
triangles. The self-Hom lower bound follows from the two-cell
filtration with cells V and U[−h], whose pairwise negative Hom bound
is −h. Formula(3) and (12) force q≥8 for every second-Serre period.

Every cone here is an actual compact object: all cells are perfect, and
only a finite cone is taken. No localization or infinite telescope is
being used to manufacture a periodicity relation.

## 5. All original degree-two cones out of X_E

Let m>0, n,p≥0, n+p>0, and take any map

    f:X_E[−2]^m→X_F^n⊕X_G^p,
    Z=Cone(f).                                         (13)

By (8), f is the projection of an actual original-block map
E[−2]^m→F^n⊕G^p. Let Y be its cone in D, so Z=rY.
The two-cell Hom bound and Ext¹(X_E,X_F⊕X_G)=0 give

    Hom(Z,Z[i])=0 for i<0.                              (14)

We prove that RHom(SZ,Z) has a nonzero group in degree8,9,or10.

First apply RHom(-,E) to (13). The map between its two coefficient
complexes in highest degree3 is

    k^(4(168n+1085p)) → k^(140m).                       (15)

If (15) has nonzero cokernel, H⁴RHom(Z,E) is nonzero. If it is
surjective with nonzero kernel, H³RHom(Z,E) is nonzero. The only
remaining case is that (15) is an isomorphism. Then necessarily

    35m=168n+1085p.

In degree2 its source and target dimensions are1172n+7601p and239m.
Under the displayed equality their difference is

    1172n+7601p−239m=(124n+960p)/5>0.                   (16)

The degree-two map therefore has nonzero kernel, which is a quotient
of H²RHom(Z,E). Thus the highest degree e of RHom(Z,E) satisfies

    2≤e≤4.                                             (17)

One compatibility fact is needed to propagate the upper bounds. For
every target T in {E,F,G}, the degree-three map analogous to (15) is

    C_f ⊗ Id_(k^(K_GT)),
    C_f:k^(168n+1085p)→k^(35m).                         (18)

This follows from the natural last S_AG mutation layer in (4),(5) and
in the existing X_E projection: those degree-three groups come only
from that layer, and the remaining factor is RHom(S_AG,T). Equation(18)
does not prescribe the rank of C_f. It shows that if (15) is surjective,
all RHom(Z,T) vanish above3; otherwise they are bounded above by4.

Now put Y'=S_A^(-1)Y. Since the original map is E[−2]^m→F^n⊕G^p,
the complex RHom(T,Y') has groups only in degrees4 and5, with the
degree-five group of dimension mK_TE. Consequently the coefficients
for the three left mutations L_G,L_F,L_E have exact highest degrees
5,6,7 and last highest dimension140m.

The starting complex RHom(jZ,Y') has upper degree7. Indeed (4),(5)
put jX_F,jX_G in cohomological degrees[−1,3], the existing X_E
filtration puts jX_E[−2] in[−1,3], hence jZ lies in[−2,3]. Also Y'
lies in[0,3]; gl.dim(A)≤2 gives the bound7.

If e=4, the first two left mutations give upper bound9 before the E
stage, while its coefficient has top e+7=11. Thus the final cone has
nonzero degree10. If e=3, (18) bounds the preceding term by8 and the
E coefficient has top10, producing degree9. If e=2, the same upper
bound8 holds and the E coefficient has top9, producing degree8.
In every case the long exact sequence surjects onto the nonzero
coefficient top, so unknown lower maps cannot remove it.

Finally S^(-1)rY=lS_A^(-1)Y identifies this final Hom complex with
RHom(SZ,Z). Combining it with (14) and (3) excludes all periods q≤5.
The rank-balanced case (16) is included; no genericity assumption on
f or on its matrix entries is made.

## 6. A characteristic-action detector for any further candidate

There is a separate finite necessary condition that does not identify
map spaces merely by dimension. Let q∈{3,4,5}, let
α:Id→S²[−q], and let η∈HH^q(P), viewed as a central natural map
Id→[q]. Then

    α[q]η ∈ Nat(Id,S²).

The latter space is one-dimensional. Its degree-zero generator has zero
component on every object, by canonical claim35. Therefore, on every
compact Z,

    α_Z[q] η_Z=0.                                      (19)

If α_Z were invertible, the entire characteristic map

    HH^q(P) → Ext^q_P(Z,Z)

would have to be zero. Thus any nonzero evaluated Hochschild class in
that degree excludes all invertible α_Z of the corresponding negative
degree. This is a composition identity using the actual characteristic
map, not an inference from equality of dimensions. It does not assert
that the characteristic maps are nonzero on all objects.

For a new finite cone Z, (19) can be tested using the ambient projector
kernel J and its actual action on the chosen finite projective model:
an η is a map J→J[q], and its characteristic component is obtained by
derived tensor evaluation on the ambient representative of Z, with the
projector identifications retained. The previously established ambient
second-Serre formula supplies the dual α-space; no allocation of the
expanded End of the whole phantom generator is required merely to state
or assemble this test.

## 7. Remaining construction gap

The calculations give no nonzero object killed by a negative-degree
second-Serre cone. They exclude the specified extension and one-cone
families, including their arbitrary finite multiplicities and actual
maps. General iterated mixed-shift cones, retracts not supplied with one
of these filtrations, and objects from the whole phantom generator
remain outside the statements.

No localization is asserted to contain a nonzero compact periodic
witness. Formally inverting a Serre-period relation would not establish
that a given α becomes invertible, that the quotient is nonzero, or
that its perfect witness survives; all three require separate evidence.
The finite endpoint test and characteristic-action test above can be
applied before attempting such an enlargement.

## Canonical implications

Claim35 includes the characteristic-action necessary condition for an
invertible negative-degree second-Serre component. The displayed finite
extension and matrix-cone families supply a stronger current boundary;
arbitrary mixed-shift iterated cones remain open. No periodic witness or
one-sided finite regular dimension is established.
