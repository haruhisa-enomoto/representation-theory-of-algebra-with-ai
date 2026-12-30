# Adding a height-h point in phase ±2 to three concurrent lines

Date: 2026-12-02T09:38:49+09:00
Agent: Codex, finite_side
Status: proved/agent over Q. The ordinary three-line family consists of k(p), the intrinsic twists 1,2 on three distinct lines through p, the diagonal gluing Y and its first repair W; include also the two twists of the first line L₀ in phase +1. In the twisted Beilinson stable orbit add E_h[q], where E_h=D(R/m^h), h≥2, q∈{−2,+2}. The two primitive injectives at this mark have infinite projective dimension, independently of which other points of the σ-orbit of p lie on the three branches.

Here p_n=σ^n p, σ=diag(1,2,3) and p=[1:1:1]. The curve supplying the shifted pair is distinguished. The two reciprocal graded Cartan obstructions have opposite nonzero residues at z=−1. In the normalized basis below the entries at the first old projective have residues R and −R, where
* R=h² if q=−2 and p₁∈L₀, or if q=+2 and p₋₁ belongs to any branch;
* R=h(h+1) otherwise.

Only p₁ and p₋₁ can enter the ordinary Euler-matrix calculation. A given noncentral point belongs to at most one branch. Also p₋₁,p,p₁ do not lie on one line, as their affine slopes from p are 3/4 and 1/2. Thus there are 13 assignments of the two signed incidences to three distinct labelled directions, including the empty assignment. These include arrangements where transport sends the line through p₋₁,p exactly to the line through p,p₁.

## Normalizing syzygies relative to the host projectives

Work with the graded Frobenius modules, lifting each indecomposable projective and permitting weight shifts over Z[z,z⁻¹]. Write H(X,Y) for the graded ordinary Hom polynomial and S_i(X,Y) for the graded stable Hom polynomial of (X,Σ^iY). Extend both bilinearly to virtual modules with the usual inversion of z in the first variable. For a cosyzygy lift ΣX define the virtual generator JX=I_X−ΣX from its graded injective-envelope sequence. On projectives J is the identity. The corresponding construction for Ω is inverse in the split group, since ΩΣX and ΣΩX equal X up to the associated split projective summands. Independent changes of lifts modify the formulas only by projective coordinates or units.

Applying Hom on each side to the injective-envelope sequence gives
    H(JX,Y)=H(X,Y)−S₀(X,Y),      H(X,JY)=H(X,Y)−S₁(X,Y).
For the first formula the image Hom(I_X,Y)→Hom(X,Y) consists exactly of the projective factorizations, since host projectives are injective. For the second formula use Ext¹(X,Y)=stable Hom(X,ΣY). These identities give H(JX,JY)=H(X,Y): in the first formula the stable contribution of JY is minus the contribution of ΣY. Consequently for labels in phases a,b the normalized entry is H(X,Y) minus the following sum, n=a−b:
    n>0: Σ_(j=0)^(n−1) (−1)^j S_(−j)(X,Y);
    n<0: Σ_(j=0)^(−n−1) (−1)^j S_(j+1)(X,Y);
    n=0: 0.
This is simultaneous application of J in both arguments followed by iteration in one argument. Replacing an actual shifted label Σ^aX by J^aX amounts to multiplying its class by a sign and adding old projective classes, hence gives an invertible Laurent-integral change. If C*=C(z⁻¹)ᵗ, the two comparisons C*C⁻¹ and C⁻¹C* transform by conjugate basis changes. A pole in the new label’s row or column still obstructs that specific primitive because the old projective-indexed injectives are already projective. Every projective resolution of a gradable primitive with finite length yields the requisite integral Laurent solution, by taking graded projective covers.

## The entries involving the extra mark

For ordinary Beilinson labels on this slice, H(X,Y) in weight zero is the ordinary sheaf Hom dimension. For coherent sheaves the graded S_i polynomial sums the dimensions of Ext^(i+3j)(X,(σ⁻ʲ)*Y ⊗ O(−3j)) with weight z^j. Degrees outside 0,1,2 vanish.

At p, write A for an old unshifted sheaf, treating both copies of a line twist as its same underlying sheaf. Put t_A=dim Hom(A,E_h) and s_A=dim Hom(E_h,A). In the ordering k, the six lines, Y, W one has
    t_A = 1,  h (on each line),  3h−2,  6h−3;
    s_A = h,  0 (at all curves).
Here E_h is the dual of the Artin truncation so t_A=length(A_p/m^h A_p). For W_p=N⊕R/(f) this is 3h+3h−3, by the degree-wise Hilbert function of the three-line equation. In the diagonal gluing Y a constant common value is followed by all positive-degree branch values. The image of degree h binary forms spans all three branches for h≥2, so the length is 1+3(h−1). The two Ext triples for (A,E_h) and (E_h,A) are (t_A,t_A+s_A,s_A) and the reversal. This uses surface duality and vanishing of the Euler pairing by codimensions (equivalently the local Koszul resolution).

On a smooth branch away from p, the old curve ranks are one on their own branch at each line label, one on every branch for Y, and two on every branch for W. The new point at p_j sees that rank times h in both Hom(curve,E_h) and Ext¹(curve,E_h), zero in Ext²(curve,E_h); reversing source and target reverses these three degrees. For W the generic ranks follow from its square local presentation at p. Off p the defining kernel for the first repair is an extension of pure dimension-one sheaves: its punctual source vanishes there, the unshifted sources are curve sheaves, and the target is a shifted curve sheaf. Thus W or its normalized dual is pure there. Since the reduced equation kills it generically, purity implies annihilation by that equation, and it is free along a smooth branch. This also accounts for its complete support outside p. Line twists on any punctual sheaf do not affect the dimensions.

For the new self-entry, H(J^qE_h,J^qE_h)=length(R/m^h)=h(h+1)/2. The old projective pairings with an ordinary E_h are its ordinary dimension vector, all three entries equal to this length; simultaneous normalization leaves the same entries for its shifted copy.

## Exact polynomial identity

The checker verify_deep_phase_chords.py includes the integer dimensions and ordinary Hom matrix of the unshifted nine proper marks of the 218-dimensional family. Three labelled directions through a given point are projectively equivalent before the deck operation, so these ordinary data apply to the arbitrary triple considered here. After adjoining the shifted copies of the L₀ pair, the normalized base matrix has its old Frobenius block B+zBᵗ for B=[1 0 0;3 1 0;6 3 1]. The dimension-vector columns repeat the two original line columns. A shifted line to an unshifted mark has entry zero: degree-zero maps between ordinary marks are precisely their stable geometric maps. From unshifted A into a shifted copy of an L₀ twist the entry is Hom−Ext¹=χ−Ext². It is minus the degree of A at a curve, and −1 at k. For the curve marks Ext² vanishes by surface duality: normalizations of the old curves have upper intrinsic degree at most two so every map from a marked line into their (−3)-twist vanishes. For W, the absence of maps to each lower twist together with the two maps to each upper twist and its branch rank two gives normalization bundle O(2)² on each branch by splitting on P¹. For the point k, Ext² has dimension one. There is no translated degree in these degree-one stable pairings. This proves all entries used in the fixed base matrix C₀ of determinant (1+z)³.

Let P,R be the new column and row restricted to the 14 old labels, calculated by the alternating stable Hom formula. Let d=h(h+1)/2. For every choice the Schur complement d−R C₀⁻¹P equals d. Multiplying the bordered inverse by its reciprocal transpose yields the residues in the first paragraph. The checker expands these rational functions in Q(h,z), tests the Schur and residue identities separately for each of the 13 incidence assignments and both phases, and saves the exact old-coordinate rational functions. In these sums |a−b|≤3, so a remote translated intersection contributes no term in the permitted local Ext degrees. In particular even incidences at p₂ and p₋₂, or further away, do not change the two residues at these phases.

From the repository root run `uv run python experiments/gorenstein-symmetry-counterexample/verify_deep_phase_chords.py --verify data/gorenstein-symmetry-counterexample/deep-phase-chords.json`. The 26 symbolic comparisons use independent indeterminates h,z.
