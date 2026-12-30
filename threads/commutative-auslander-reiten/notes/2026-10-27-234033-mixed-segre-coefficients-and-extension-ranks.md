# Mixed Segre coefficients and the rank of a coefficient extension

Date: 2026-10-27 23:40:33 JST
Agent: /root
Status: proved/agent, with the identified exact cross-map certificate and literature gradability input. Not independently audited or owner-checked; novelty is unassessed.

## 1. The mixed coefficient theorem

Let S₀,I₀,N₀,R₀ be the explicitly presented graded Segre coefficient
construction in the [double-dual note](2026-10-27-231313-double-dual-idempotents-and-segre-couplings.md),
over any characteristic-zero field. Let S,R,I,N denote the corresponding
localizations at the homogeneous maximal ideals or their completions.
For every compatible R-action on

    M|_S ≅ S^p ⊕ I^q ⊕ N^r,

the three conditions

    Ext_R¹(M,M)=Ext_R¹(M,R)=Ext_R²(M,R)=0

force r=0, p=q and M≅R^q. All multiplicities and all ungraded actions are
included. The stronger two-first-Ext obstruction for pure powers N^r in
the [isotypic note](2026-10-27-232833-all-isotypic-segre-coefficient-actions.md)
remains valid.

For graded modules a stronger statement holds: if the S₀-restriction is
any finite sum of independently shifted copies of S₀,I₀,N₀, then the two
regular-target vanishings in degrees one and two alone force graded
freeness. No self-Ext assumption is needed for this graded assertion.

## 2. Cross maps on the double dual

Put H₀=N₀**. The updated
[exact certificate](../../../results/commutative-auslander-reiten/segre-gluing-coefficients.md)
computes the full dual of H₀: it has generator degrees 0,1,1,1,1,1,1.
Thus none of End(S₀), End(H₀), Hom(S₀,H₀), Hom(H₀,S₀) has negative
degrees. Their degree-zero cross spaces each have dimension one, generated
by maps

    j:S₀→H₀,     π:H₀→S₀,
    πj=0,        jπ=ε,

where End(H₀)_0=k[ε]/(ε²). In the certificate's coordinates,

    j=(1,0,0,0,0,0,0)ᵗ,
    π=(0,d,a,−e,−f,−b,−c).

Moreover j(S₀)⊂N₀ and π|_{N₀}=(a,e,0), so π(N₀)=I₀.
These image assertions, both compositions and the entire dual-module
generation are checked natively in Macaulay2. Consequently every
degree-zero cross map preserves all relevant coefficient lattices: maps
from S₀ or I₀ into H₀ land in N₀, and maps from N₀ into a free hull land
even in I₀.

## 3. Constant actions at one grading level

Consider U=S₀^p⊕I₀^q⊕N₀^r with all shifts equal to zero. Its double dual
is F=S₀^{p+q}⊕H₀^r, and I₀F⊂U. Compatible graded actions therefore
correspond to idempotents in E=End_{S₀}(F)_0 by claim 70.

In E, let J be the span of the cross maps and the ε-entries in the
H₀-to-H₀ block. The displayed composition rules give

    J³=0,     E/J ≅ Mat_{p+q}(k) × Mat_r(k).

Every element of J preserves U. Given an idempotent D, let D₀ be the
block-diagonal lift of its image in E/J, with constant scalar entries.
Idempotents congruent modulo a nilpotent ideal are conjugate by 1+J.
Explicitly V=DD₀+(1−D)(1−D₀) lies in 1+J and satisfies DV=VD₀.
Both V and its finite geometric-series inverse preserve U.

It follows that this action splits into r branch copies of N₀ and an
action on S₀^p⊕I₀^q defined by a constant scalar idempotent. The latter
action decomposes into copies of

    S_A, S_B, I_A, I_B, R₀.

Here subscripts denote the two branch projections. To see the last
assertion, split the scalar hull W=W_A⊕W_B by the idempotent and let
V⊂W be the p-dimensional subspace defining the lattice S₀^p⊕I₀^q
modulo I₀W. Split off V∩W_A and V∩W_B. The remaining part of V is a
graph between subspaces of W_A and W_B; put this graph in diagonal form
over k and choose complementary bases. The intersections give branch
S₀-summands, the unused complements give branch I₀-summands, and each
diagonal graph gives the standard lattice R₀⊂S_A⊕S_B. This argument
classifies the constant action in arbitrary dimensions.

## 4. Two low Ext groups detect every nonfree grading level

For B equal to either branch S₀-module, the earlier branch calculation gives
Hom_{R₀}(B,R₀)=I₀ and Ext_{R₀}¹(B,R₀)=0. The regular-pair presentation
of I₀ and the presentation of N₀ give

    Ext_{R₀}¹(I_B,R₀) = (I₀/I₀²)(2),
    Ext_{R₀}¹(N_B,R₀) = (I₀/(a,e,cf)I₀)(2).

Each starts in internal degree −1, with dimension two in that degree.
From 0→I_{opposite}→R₀→B→0 one also obtains

    Ext_{R₀}²(B,R₀) ≅ (I₀/I₀²)(2).

For each of R₀,S_A,S_B,I_A,I_B,N_A,N_B, Hom into R₀ has no negative
degrees. Their first Ext into R₀ has no degrees below −1. For R₀ and
the S-branch modules, that first Ext is zero.

Now order the shifts in an arbitrary graded coefficient restriction.
Nonnegative degrees in all hull Hom spaces imply that the sum of all
coefficient summands with shifts less than d is an R₀-submodule. Each
successive quotient is a one-level action from Section 3, shifted by −d.

At the highest level, split off any free R₀-quotient summands: they are
graded projective, so these splittings lift to the full module. If the
remaining highest quotient Q contains I- or N-branch summands, its first
Ext is nonzero in degree −d−1. Hom from the lower-level submodule L has
no component in that degree. Hence the sequence

    Hom(L,R₀) → Ext¹(Q,R₀) → Ext¹(M,R₀)

injects the nonzero component into Ext¹(M,R₀).

If Q contains only S-branch summands, Ext²(Q,R₀) is nonzero in degree
−d−1. The filtration bounds Ext¹(L,R₀) below by −d, since every shift
in L is at most d−1. The sequence

    Ext¹(L,R₀) → Ext²(Q,R₀) → Ext²(M,R₀)

then gives a nonzero second Ext. The Hom and Ext¹ bounds used here follow
inductively from the corresponding long exact sequences for the filtration.
If no nonfree quotient remains at any level, successive projective
splittings show that M is graded free. This proves the graded theorem.

## 5. Ungraded actions and completion

The completions of S₀,I₀,N₀ are pairwise nonisomorphic indecomposables with
local endomorphism rings. For I₀ this uses End(I₀)=S₀; for N₀ it is the
previously certified localness argument. Their degree-zero endomorphism
rings are respectively k,k,k[ε]/(ε²).

The homogeneous-component splitting proof in Section 3 of the isotypic
note therefore applies to each of these three modules: any finite graded
S₀-module whose completion is S^p⊕I^q⊕N^r is a sum of shifts of these
same modules. One splits off a summand by taking the degree-zero part of
a completed split identity; a finite sum equal to one in its local
degree-zero endomorphism ring has a unit summand. Krull–Schmidt
cancellation permits iteration.

If M is rigid, Keller–Murfet–Van den Bergh, arXiv:0803.0720v3,
Proposition 7.1, gives a graded model of M over R₀. Its exact hypotheses
and source locators are recorded in the isotypic note. Applying the previous
paragraph and Section 4 shows that the two additional regular-target Ext
vanishings make M free. Comparison of indecomposable S-summands gives
r=0 and p=q. Flat extension of the rational certificate covers every
characteristic-zero field; faithful flatness of completion gives the
localization case. No extra gradability assumption is being imposed.

## 6. Balanced coefficient extensions and the next rank constraint

Consider any S-module extension

    0 → S^p → W → I^q → 0.

Its class is a p-by-q matrix C over T=S/I. Here

    T = k[b,c,d,f]/(bd,cd,bf,b³+c³,c²f,cf²,d³+f³).

The nilradical of T is precisely k·cf. Indeed cf is a nonzero socle
element, and T/(cf) is the fiber product over k of
k[b,c]/(b³+c³) and k[d,f]/(d³+f³). These two rings are reduced in
characteristic zero, as their defining binary cubics are squarefree.
Thus T/(cf) is reduced, while (cf)²=0 and m_T(cf)=0.

Suppose W admits an R-action with Ext_R¹(W,R)=Ext_R²(W,R)=0. At a prime
of S corresponding to a minimal prime of T, its local quotient T is a
field. Let t be the rank of C over this field. Elementary changes of
bases in the extension give

    W_local ≅ S_local^{p+t} ⊕ I_local^{q−t}.

The free-plus-conductor theorem, claim 69, forces

    p+t=q−t,     hence t=(q−p)/2.

In particular this rank must be the same on every minimal component.
It must satisfy 0≤t≤p and t≤q. Thus q≥p, q−p must be even, and q≤3p.

When p=q, the rank is zero on every component, so every entry of C lies
in k·cf. Constant row and column operations reduce C to diagonal copies
of cf and zeros. Consequently

    W ≅ N^r ⊕ S^{p−r} ⊕ I^{p−r}

for some r. The theorem proves that every rigid regular-orthogonal action
on such a balanced extension is free. This includes arbitrary ungraded
extension parameters, not only a chosen nilpotent matrix.

For an extension route outside this exclusion, the first possible pair is
(p,q)=(1,3), with rank one on every minimal component. A row such as
(b,c,d) has that property: its common zero on Spec T is supported only at
the maximal ideal. These numerical and generic conditions are necessary
conditions, not Ext vanishing or an ARC witness.

## Canonical implications

The mixed S/I/N coefficient class and all balanced extensions are now
excluded without a matrix-size bound. A rectangular extension with
p<q≤3p and the specified generic rank changes the coefficient problem;
so do coefficient modules outside this extension construction. The result
does not prove ARC for the gluing itself or for arbitrary local rings.
