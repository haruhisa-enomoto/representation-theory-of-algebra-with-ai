# Exactly h+1 line pairs meet the graded Cartan test

Date: 2026-12-02T08:51:19+09:00
Agent: finite_gluing
Status: proved/agent.

Put E_i=D(k[x,y]/(x,y)^i), i=1,…,h, at the rational point p. Mark these ordinary Beilinson modules and the two ordinary modules O_L(1), O_L(2) for each of m distinct projective lines L through p. For the endomorphism algebra over the twisted trivial extension F, use return degree one on the dual part and degree zero on the ordinary Beilinson modules. The two projective/injective graded Cartan lattices agree exactly when m=h+1. The conclusion applies for all h≥1 and m≥0. In particular (h,m)=(2,3) and (3,4) pass the full matrix test. At every other m the reciprocal determinant remains a unit, but an individual point row obstructs one-sided finiteness.

Use source rows and target columns, and set M*=M(z⁻¹)ᵗ. In the order old labels O,O(1),O(2), line pairs, and points, the ordinary graded Cartan is
```
C(z)=[B+zBᵗ  U]
     [ zUᵗ   H],       B=[1 3 6; 0 1 3; 0 0 1].
```
The point column in U is d_i v, with d_i=i(i+1)/2 and v=(1,1,1)ᵗ. Each successive pair of line columns is V=[a,b], a=(2,1,0)ᵗ and b=a+v. These are the global sections on L after twisting by O, O(−1), O(−2); each H¹ vanishes. The contragredient twist in the return part preserves the three dimension-vector entries. The ordinary H is upper block triangular. Its line part has m diagonal copies of A=[1 2;0 1] and zero inter-line blocks. Its point part G has
```
G_ij = d_i − d_max(i−j,0).
```
This is dim Hom(U_j,U_i) for the cyclic local modules U_i. Each line-to-point row is sᵗ=(1,…,h), since the kernel of the line equation acting on E_i has dimension i. There are no maps in the other direction, by purity of O_L. Successive column differences make G lower unitriangular and its last column is d. Thus det H=1, G⁻¹d=e_h and sᵗG⁻¹=e_hᵗ−e_(h−1)ᵗ, where e₀=0. The last identity follows by subtracting rows h and h−1.

The old Schur complement is P=B+z(Bᵗ−Q), where Q=UH⁻¹Uᵗ. A single line pair contributes
```
VA⁻¹Vᵗ = vvᵗ+vaᵗ−avᵗ,       VA⁻¹(1,1)ᵗ=v.
```
The point diagonal contributes d_h vvᵗ and the off-diagonal correction contributes −mh vvᵗ. Thus
```
Q=[d_h−m(h−1)]vvᵗ + m(vaᵗ−avᵗ).
```
The following direct three-by-three identities contain all denominators, with n=(1,−2,1)ᵗ:
```
det P=(1+z)³,      vᵗP⁻¹=nᵗ/(1+z),
aᵗP⁻¹=((m−1)z+2, −(2m−1)z−5, mz+3)/(1+z)².
```
They can be checked by multiplying the two row formulas by P and expanding its determinant. In particular det C* /det C=z⁻³ for every choice of m and h.

For the j-th proper right injective write its coefficients on projectives as a row (p_j,y_j) with old and proper parts. Solving (p_j,y_j) C=e_jᵗ C* gives
```
p_j=e_jᵗ (Uᵗ−z Hᵗ H⁻¹ Uᵗ) P⁻¹,
y_j=(e_jᵗ Hᵗ−p_j U) H⁻¹.
```
For E_i this gives
```
p_j = [d_i−z(G_hi−mi)] nᵗ/(1+z).
```
Indeed the line pair in H⁻¹Uᵗ has rows −aᵗ+(h−2)vᵗ and aᵗ+(1−h)vᵗ, whose sum is −vᵗ; its G block is e_h vᵗ. At z=−1 the point numerator is d_i+G_hi−mi=i(h+1−m). In particular every point row fails at every other m. The line rows have old parts
```
p_(L,1) = ((1+z)aᵗ−z(h−2)vᵗ) P⁻¹,
p_(L,2) = p_(L,1)+nᵗ.
```
Both residues at z=−1 are (h+1−m)nᵗ. In the second line formula, the extra term follows from subtracting the two right-hand rows before multiplication by P⁻¹, giving (1+z)vᵗ.

At m=h+1 the old rows collapse to constants
```
p_(L,1)=(2,−5,3),       p_(L,2)=(3,−7,4),       p_(E_i)=d_i nᵗ.
```
Thus every proper row is integral and concentrated at weight zero. For either line row its proper part starts with (1,−1) at each of the m line pairs, plus (1,−2) on its own pair for a twist-one row or (2,−3) on its own pair for a twist-two row, and its point part is e_hᵗ−e_(h−1)ᵗ. The proper part of the E_i row is i(1,−1) at each line pair and row i of GᵗG⁻¹ at the points. The old injective rows are z⁻¹ times their old projective rows (the twist fixes the vertices). As a result C*C⁻¹ has Laurent-integral entries, and its determinant z⁻³ is a unit. It is invertible over the integral Laurent ring, so the opposite containment also holds. Conversely a Laurent-integral solution for either full containment forces equality, since the determinant ratio is always a unit. An individual obstructed point row therefore excludes either finite regular dimension. At m=h+1 this is solely a necessary condition for regular finiteness.

## The normalization quotient realizes the last jet

Let D be the reduced union of the m lines, m≥2. In its normalization sequence the final sheaf is E_(m−1):
```
0 → O_D(k) → ⊕_L O_L(k) → E_(m−1) → 0.
```
The trivialization of the twist at p in the final identification is immaterial. To see this, complete at p, put R=k[[x,y]]/(∏_i ℓ_i), and write N=∏_i k[[t_i]] for its normalization, using linear parameters on the branches. The inclusion R→N in degree d sends a homogeneous polynomial to its evaluations on the m directions times the corresponding t_i^d. These evaluations cover k^m for every d≥m−1. In degree d<m−1, no nonzero coordinate vector lies in the image, since a polynomial supported at a single direction would vanish at m−1 distinct points of P¹. Thus the conductor in N is exactly ∏ t_i^(m−1)k[[t_i]], and its preimage in R is the (m−1)-st maximal ideal power. Indeed multiplying by the branch idempotents rules out lower initial degree, while all higher-degree vectors occur in the image. The Gorenstein curve ring R has canonical module R. Applying Hom_R(−,R) to 0→R→N→Q→0 identifies Ext¹_R(Q,R) with the quotient of R by the conductor: Hom_R(N,R) consists of the conductor multiplications, and Ext¹_R(N,R)=0 because N is maximal Cohen–Macaulay. Local duality identifies Ext¹_R(Q,R) with the Matlis dual of Q, which for finite length is the ordinary vector-space dual. Therefore Q≅D(R/m^(m−1))=E_(m−1). This supplies a sheaf-theoretic realization of the height m−1 singled out by the Cartan calculation; the [branch resolutions](2026-12-02-085119-resolving-all-injectives-with-lines-through-the-moving-point.md) determine the primitive projective dimensions in the surviving case.

At z=1 the determinant of the ordinary Cartan matrix is eight. The classes of the projectives therefore generate a subgroup of index eight in the free group on the simples. Finite global dimension would express each simple as an integral alternating sum of projectives. Thus global dimension is infinite for every h,m with these twists, including the case in which both regular dimensions equal four. [Exact Cartan checks](../../../experiments/gorenstein-symmetry-counterexample/verify_pencil_line_count.py).
