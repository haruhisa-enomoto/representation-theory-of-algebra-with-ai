# A finite presentation of the actual torus group law by triangular registers

Date: 2026-12-08T16:08:30+09:00
Agent: OpenAI Codex, elementary_successor.
Status: proved/agent, without independent or owner review.


The degree-n mark has three vertex dimensions 1,n,binom(n,2). Its state spaces are the faces of a triangle. The natural insertion adds one row and one column of this triangle. In the raw generators it uses only permutations, old generators, direct sums and zeroes. On the corrected marks the common self is a circle and the fixed self is exceptional, with one off-diagonal boundary line. The relative calculation below proves the return on arbitrary slices and the signed finite-window transfer. The literal forward map on a window has a different adjoint, tested in the last section.

## An equation in one formal variable that enforces the group law in two

A colligation is an invertible map W on E⊕B, with port E and state B. Write W=(r,b;c,d), its transfer H(z)=r+zb(1−zd)⁻¹c, and F(W)=L∘W for adding one output delay. In coordinates F(W)(e,s,u)=(u,ce+ds,re+bs), with state B⊕E. Let V be a second invertible colligation with port B and state C, transfer J(t). Form S=W⊕V and T=g_E⊕F(V); here g is an invertible scalar-port operator without states (fixed equal to 1 in the full diagram). Both gates have port P=E⊕B. Their states are S₀=B⊕C and T₀=C⊕B, respectively. Start with a new invertible state map U:S₀→T₀. The comparison Ξ is W on the ports and U on the states. In the uncorrected chart impose

    Ξ S=T Ξ.

On transfer functions at g=1 this states exactly

    diag(1,t J(t)) W = W diag(H(t),J(t)).

In components r=rH(t), b=bJ(t), tJ(t)c=cH(t), tJ(t)d=dJ(t). Therefore

    H(zt)=H(z)H(t).

Indeed on the coefficient b d^j c, moving J through j state steps gives (b d^j c)H(t)=t^(j+1)b d^j c, and the constant identity is the first block. Conversely every standard delay W=L^n works: B has basis e_i for 1≤i≤n and J(t)e_i=t^(n−i)e_i. Realize J by the direct sum of those delay lines on C with one basis vector (i,k) for 1≤i<k≤n. The two colligations S,T decompose into lines of lengths n,n−1,…,0 and 0,n,…,1. The cyclic permutation W on ports pairs equal lengths and its unique state companion U matches their state positions. The torus group law on any finite-dimensional realization implies H(z)=Σ e_n z^n with orthogonal idempotent coefficients summing to 1: compare the coefficient z^i t^j to get e_i e_j=δ_ij e_i, and evaluate the invertible rational H at the generic parameter to see that the finitely many nonzero orthogonal idempotents span the identity. Invertibility over the rational function field follows from the invertible colligation by the determinant identity obtained using its block inverse, or from the leading coefficient of det(W−z⁻¹p_state) as z⁻¹ tends to zero. A nonminimal extra C-sector can exist when E=B=0; the assertions below concern the specified minimal marks.

In fact the entire finite-dimensional ordinary category of this *uncorrected* g=1 chart is the direct product of finite N-graded vector spaces and finite representations of ℤ². This classification concerns the raw matrix square before the steady and correction localizations. For W, its reachable state B_r=Σd^i cE is J(t)-invariant by tJc=cH and tJd=dJ. On the quotient by E⊕B_r the induced d is invertible, since W is invertible and the invariant space is finite-dimensional. The rational J(t) is invertible and descends to an invertible quotient. Taking determinants in tJd=dJ there forces that quotient dimension to be zero. Similarly on the unobservable subspace ∩ker b d^i one has J-invariance because bJ=b and tJd=dJ, and d is invertible there. Hence W is minimal. Its impulse moments from the character H give W as the indicated direct sum of delay lines: on e_nE, c,d c,…,d^(n−1)c are independent by their output moments, span by reachability, and d^nc=0 by observability. The equations determine J on each such state by t^{n−j}. In particular d_W is nilpotent.

Split C=C_nil⊕C_inv by Fitting for d_V. In the state equation U d_S=d_T U the two state matrices are d_S=diag(d_W,d_V) and d_T=(d_V,0;b_V,0). Their invertible parts are C_inv and the graph of b_V d_V⁻¹ over C_inv; their nilpotent parts are B⊕C_nil and C_nil⊕B. Thus U on the first part is (H,b_inv d_V⁻¹H)^t, with H an invertible endomorphism of C_inv commuting with d_V there. The C_inv projection of the port-to-state equation says H c_inv=c_inv d_W on B, so c_inv=0 because H is invertible and d_W nilpotent. Evaluating the state-to-port equation on C_inv gives d_W b_inv=b_inv d_V⁻¹H, hence b_inv=0 as well. Consequently C_inv is an independent direct factor with arbitrary commuting automorphisms d_V,H and zero other vertices. On C_nil the V gate is automatically reachable and observable: its unreachable quotient or unobservable subspace would have nilpotent state and invertible gate with zero port. Therefore V is the minimal direct sum of the shorter delay lines dictated by J, and U is its unique state comparison for W on ports by reachability. Intertwiners preserve the Fitting factors; on the first they are precisely homogeneous root maps, and on C_inv they are precisely the intertwiners of the two commuting units. This proves the claimed exact product equivalence over every field.

The common raw chart has the analogous classification with a grading-preserving automorphism g. Indeed H(z)H(t)=g H(zt), by the same block computation with g b=bJ. Applying associativity in three variables gives [H(z),g]H(ts)=0 and hence [H(z),g]=0 by generic invertibility. Consequently g⁻¹H is an honest character, and g acts on each weight separately. The rest of the preceding proof is the same, with weighted last output g on each standard line and on each matching line in V. Thus the ordinary common category is the product of finite N-graded k[λ,λ⁻¹]-modules and finite k[ℤ²]-modules, with the second factor supported only at C. Specialization g=1 sets the automorphism at every weight to the identity. In particular the ordinary extension category at one marked weight already has precisely the familiar Laurent-polynomial circle, independently of the dg correction.

This classification also holds for representations on finite projective modules over any commutative ring R, as an equivalence of the pointwise exact categories with base change. For the determinant arguments one may work separately on the finitely many clopen rank strata. The scalar denominator det(1−td_W) has unit constant coefficient and the numerator of det H(t) has invertible leading coefficient: multiply the block matrix W−t⁻¹p_state by W⁻¹ and take the Schur complement in both orders. Therefore an operator independent of t annihilating H(t) is zero, by multiplying by its adjugate and comparing the leading coefficient of the numerator. In the associativity argument use this with the additional variable s, where the leading coefficient picks up a power of the independent formal variable t, which is a non-zero-divisor. This avoids treating arbitrary formal series over a non-Noetherian base as a domain. The coefficients of g⁻¹H are pairwise orthogonal idempotents. They vanish for n larger than the global rank bound of B: their projective images vanish on every fibre by the field result. Their finite sum is 1 by the determinant argument.

For E_n the projective image of the n-th coefficient, the map from ⊕_(n≥1) E_n^n to B on generators by d_W^j c_W, 0≤j<n, is an isomorphism since it is so on every fibre of finite projective modules. The rows e_n g⁻¹ b_W d_W^(n−1−j) on these summands are its literal inverse by the transfer moments. Thus vanishing of all output moments detects zero exactly, including over nonreduced rings, which proves d_W^n c_W E_n=0 and gives the weighted line model of W integrally. The tJ intertwining now determines J exactly.

To split the auxiliary C without a field assumption, let s be the locally constant predicted rank of its nilpotent part, the sum of the lengths of these J lines with their graded projective multiplicities. On a common rank stratum write the characteristic polynomial of d_V as t^s g₀(t)+r₀(t) with deg r₀<s. Fibrewise r₀=0 and g₀(0) is a unit. The finitely many coefficients of r₀ are nilpotent and generate a nilpotent ideal I, while g₀(0) is a unit already over R. Modulo I the two displayed monic factors are coprime. Lift their factorization one square-zero step at a time through I^k/I^(k+1): the two polynomial corrections with degree less than their respective monic factors solve the required error uniquely by the Bézout identity, or equivalently by division in the two coprime quotients. This gives coprime monic factors f,g with f≡t^s mod I and g(0) a unit. Cayley–Hamilton and their Bézout identity split C into ker f(d_V) and ker g(d_V). On the first d_V is nilpotent because f≡t^s mod a nilpotent ideal, and on the second it is invertible. These submodules are canonical as the eventual kernel and image of powers, hence projective and preserved by scalar extension. The preceding state/port equations now split off the commuting pair of units exactly, since the nilpotent/invertible intertwiners vanish over every ring. On the nilpotent factor the moment-row/fibre argument used for W gives the actual projective J-delay model of V. Finally U on the weighted reachable spaces is uniquely determined by the port correspondence; this action and all the splittings preserve morphisms and the pointwise exact structure.

## The exact two-dimensional deformation complex

For source x and target y, put s=x+y. The raw g=1 mapping complex is equivalent, integrally on the standard marks, to

    k → k[z] of degree ≤s → P_xy,
    a ↦ (z^x−z^y)a,
    A ↦ A(zt)−t^x A(z)−z^y A(t).

Here P_xy has the monomial basis (h,e)=z^h t^e satisfying 0≤h,e≤s and −y≤e−h≤x. An algebraic proof is as follows. First cancel the pure C gauge against its kernel on V variations and the pure comparison-state variations against their kernel on the terminal gate residual. For a pair of standard delay lines their state gauge has kernel zero, its variations have zero transfer, every monomial through the sum of their lengths occurs by a matrix unit, and dimensions show the state gauge is exactly the kernel, with integral splitting by reduction over every field. Do this per source-target sector of the direct sum.

Use i=0,…,x and j=0,…,y for source and target port indices of S, with i=0 the root. Reindex the target T ports by W, so j=y is its constant E port. They now have lengths a_i=x−i and b_j=y−j. Let k_ji be the W-variation after undoing the target port permutation, and let B_ji(t) be the J transfer variation for i,j≥1. The H transfer variation is A(t)=Σ_ji k_ji t^(y−j+i), by the delay-line input/output paths. On the terminal (j,i) transfer sector, of degree at most b_j+a_i, the residual is up to a fixed sign

    (t^b_j−t^a_i) k_ji
    + [j<y and i<x] t B_(j+1,i+1)(t)
    − [j,i≥1] B_ji(t) − [j=i=0] A(t).

These are just the four block variations of the preceding transfer equation. Eliminate each B in its own interior row, recursively along diagonals. At a boundary i=0 or j=0, every k_(j+q,i+q) appears in the sum with coefficient t^b_j−t^a_i, since its q predecessor steps add t^q. These sums are exactly the coefficients a_h of A, h=y−j+i. The remaining B vertex gauge is the ordinary W state gauge and removes all variations with these coefficient sums zero. Multiply the h-row by t^i, where i=max(0,h−y), to get the claimed bivariate formula. It lands in monomials with i≤e≤x+min(h,y), exactly the stated polygon. A variable g in the constant T port adds an independent scalar column at (x,x), since this slot is the matched zero-length sector j=y,i=x at domain degree i=x. All signs can be fixed globally by the direction of the residual; this column is unimodular.

For h≠x,y the h-th differential column is (h,h)−(h,x)−(y,h), with an independent unit pivot at (h,h). At h=x and h=y the column is −(y,x), and these are the same input when x=y. This proves H⁰=k at equality and zero otherwise, H¹=0, and H² free of rank 1+s+binom(x,2)+binom(y,2)+2xy−δ before the corrections. The matrix and the rank were derived here from the group law.

The six correcting arrow types in the next section are forced by this count when keeping the single displayed comparison relation and adding degree-zero variables vanishing on the marks. An arrow from type i to type j contributes q_i(x)q_j(y) dimensions, q=(1,n,binom(n,2)). To obtain one fixed off-diagonal boundary and an exceptional diagonal, the deficit is s+binom(x,2)+binom(y,2)+2xy. Independence of these nine binomial polynomial products over ℤ fixes each coefficient: one E↔B in each direction, one E↔C in each direction, two B→B, and none of the other three types. The conclusion is about this specified cell architecture and retains the same terminal relation.

## Six elementary corrections and one scalar evaluation

In terminal normalized **input** coordinates write

    Δ = T⁻¹ Ξ S − Ξ.

A correction K is a map from the entire input P⊕S₀ of S to the entire input P⊕T₀ of T. The unnormalized equation uses T K. Write i_S,i_T for state inclusions, p_S,p_T for port inclusions, and stars for projections. Within P=E⊕B use e and b₀ for the two summand inclusions. Within S₀=B⊕C write e_B for the first-state inclusion, and within T₀=C⊕B write π_last for projection to the second state. Introduce independent maps

    Z_B:E→B,  Z_C:E→C,  w_B:B→E,  w_C:C→E,
    D_+:B→B,  D_-:B→B .

Define L by the four terms

    i_T (Z_C,Z_B)^t e* p_S*
    + i_T U e_B D_+ b₀* p_S*
    + p_T W e (w_B,w_C) i_S*
    + p_T W b₀ D_- e_B* i_S* .

All six arrows vanish on the marks. The first two terms fill the region h>e, the last two fill e>h. To verify this, label any source input coordinate by a pair (i,k) with 0≤i≤k≤x where the port is k=i and a state at step q has k=i+q. The source E is (0,0), port B gives (i,i), state B gives (0,k) for k>0, and C gives 1≤i<k≤x. Label a normalized target input coordinate by (a,b) with 0≤b≤a≤y. In a line of length a its normalized port contributes b=a, while the state at step q contributes b=a−q; the whole following target gate is applied in T L. The target E port has (0,0), W e picks the unique port (y,y), and W b₀ picks the other ports (a,a) with 0≤a<y. The target T₀ states parametrize all (a,b) with b<a. The old source H-line states e_B transported through U parametrize exactly the length-y target line states, i.e. (y,b), 0≤b<y. Along the previously eliminated diagonals an arbitrary matrix unit on these source/target coordinates gives the monomial

    (h,e)=(a+i,b+k).

Thus P_xy is the lattice-point Minkowski sum of the two opposite state triangles. The first term gives every (a,b) with 0≤b<a≤y using (0,0) in the source. The second adds (i,i), 1≤i≤x, to (y,b), 0≤b<y, giving all h>y with h>e. For the third add (y,y) to 0≤i<k≤x, giving all e>h with h≥y. For the fourth add (a,a), 0≤a<y, to (0,k), 1≤k≤x, filling the remaining e>h. These four ranges are pairwise disjoint and exhaust every off-diagonal lattice point, also when a height is zero.

Localize at 1−d_W and 1−d_V on the respective state spaces; these are invertible on all standard marks by nilpotence. For any colligation A=(r,b;c,d) with that property write a_A=(1,(1−d)⁻¹c)^t for its steady input and o_A=(1,b(1−d)⁻¹) for its steady output. The same inverses for S,T exist automatically by their blocks. Define the root value

    λ(L)=o_W o_T T L a_S a_W,
    K=L−p_T W e λ(L) e* p_S*.

Here a_W:E→P is read in source-port order, and o_W:P→E in the target output-port order. On standard marks the value of every lattice matrix unit in L at z=t=1 is 1, because all matching delay-line steady coefficients are 1. The correction K for each input is therefore its particular off-diagonal (h,e) minus the one universal diagonal (y,y). Impose Δ=K by a full matrix of degree −1 symbols. This is a smooth finite localized cellular chart; only its specified hom groups on the marks are asserted here.

Modulo the correction columns, all off-diagonal basis vectors are identified freely with c=(y,y). The old differential at h≠x,y is now (h,h)−2c. The endpoint column is −c, independently of whether x=y. Consequently at equality all remaining diagonals are filled and the map is injective on the polynomial-plus-correction source. At inequality the two endpoint columns agree, with kernel the old gauge, and the only missing diagonal is (x,x). Therefore the fixed chart has exceptional self and k in degree two at every unequal pair, the latter freely generated by the root relative slot. Allowing g fills that last line at inequality while giving a scalar tangent at equality, so common cohomology is H*(S¹;k) on the diagonal and zero off it. These calculations are by integral unit pivots.

## Linear insertion of the triangle

Set E'=E, B'=B⊕E and C'=C⊕B. Put

    W'=F W,       V'=(F V)⊕g_E

with the obvious port permutation and g'=g. Then S'=F S⊕g_E. The target T'=g_E⊕F(V') identifies with F T⊕g_E by permuting the summands: its old target E port is the *new* E summand inside B', its new constant E port is the added standalone g_E, and its B port stays the old B. Old target C states stay in C, its first added B-delay in C'=C⊕B is the old final B state of T, and the next B-delay is the new delay of F T. The new E delay at the end belongs to the old target E. Under these reorderings put Ξ'=F(Ξ)⊕1_E, where F of a port/state block morphism extends its state map by its port map. Its new port map is exactly W', and its new state map U' is literally U⊕W after the fixed reorderings. These identities hold on the free matrices even if Ξ does not intertwine S,T. Comparing the two delayed gates cancels their final delays in the normalized defect, so Δ' is the old mixed Δ on old input/output coordinates, with zero on every complementary coordinate.

Transport the correcting arrows by

    Z'_B=0,                 Z'_C=(Z_C,Z_B)^t,
    w'_B=(w_B,0),           w'_C=(w_C,0),
    D'_±=i_B D_± π_B        in B'=B⊕E.

Then each of the four terms of L' is the old L term extended by zero in the same old S,T frames. For the target states the two components (Z_C,Z_B) enter precisely C' as described above. U' on the old state B is U into the old target state frame. For the port terms W'e and W'i_B are exactly the retimed old W e and W b₀, since W'(e,s,0)=(0,ce+ds,re+bs). The source e and both old state inclusions are literal old coordinates.

The scalar λ is also preserved on these old blocks. For F A, restriction of its steady input to the old port/state equals a_A, and restricting o_(F A) (F A) to old inputs equals o_A A (the delayed port output reappears with coefficient one). Adding a direct g_E block leaves these restrictions unchanged. In the outer time, a_(F W) restricted to E and old state B is a_W. One has o_(F W)=(1,b(1−d)⁻¹,1), so it restricts on the old target portal embedding (e,s)↦(0,s,e) to o_W. Thus λ(L')=λ(L), and the rank-one subtraction with W'e extends the old one. It follows Δ'−K' is the old correction residual extended by zero. Insertion strictly preserves both steady-state inversions since 1−d_(F A) has diagonal blocks 1−d_A,1. It sends the full relation generator by the same old inclusion. In particular the **forward raw** substitution on W,V,U,g and all six independent signal arrows is of weight at most one, with no products needed at any iteration, in stark contrast with the register shuffles in the binary resampling split.

## Ordinary predecessor from the endpoint

In this section the full chart has g=1, and the variable g on a slice of a full face therefore acts by the identity. Use same-port coordinates on dividing the equation by Ξ. Put z=U⁻¹(Z_C,Z_B)^t, with entries z_B,z_C, and write M=e(w_B,w_C)+b₀D_-e_B*, L₀=z e*+e_BD_+ b₀*. On every ordinary module its equation becomes

    A=Ξ⁻¹T⁻¹ΞS=(1−eλe*, M; L₀,1).

First invert the single additional root map 1−λ in the chart, in both common and full versions. This holds on all marks and is preserved strictly by insertion. The steady-state inversions and the structural gate units remain in force. Let W=(r,b;c,d), W⁻¹=(r̄,b̄;c̄,d̄) and V=(r_V,b_V;c_V,d_V), using analogous inverse notation. The following two conditions identify the eventual full ordinary image:

    1−λ−r is invertible,
    1−w_B c̄−(1−λ−w_C z_C)r̄ is invertible.

Indeed the port E row of ΞS=TΞA, on the E port, gives r²=r(1−λ). For the other direction take the target E port, fixed by T⁻¹ there. Its preimage q=Ξ⁻¹e in the source port is W⁻¹e=(r̄,c̄). Then A S⁻¹q=q. The port and state parts of S⁻¹q are

    (r̄², r̄_V c̄),         (c̄r̄, c̄_V c̄).

Its C-state equation gives c̄_V c̄=−z_C r̄²; its E-port equation gives

    r̄=w_B c̄ r̄+(1−λ−w_C z_C)r̄².

The designated two inversions force r=r̄=0. On an inserted module the first tested map is the initial 1−λ and the second is the identity since c̄'=τ and w'_Bτ=0. No inversion of 1−w_B c̄ on arbitrary earlier modules is needed.

Write W=F W₀ by its canonical state splitting B'=B₀⊕τE with τ=c̄ and ρ=b, as follows from r=r̄=0. Use i,π for the ordinary old-state split summand. Then c=c_+=(c₀,r₀)^t and d=U_+π, with U_+=(d₀,b₀)^t into B'; d̄=iU_- and b̄=c_- are the inverse frame rows to (U_+,c_+). Here the subscript 0 denotes old W blocks, not the earlier inclusion b₀ of the bulk port. The rest of the computation determines V and U and all correcting inputs.

The E-port row of the same unnormalized equation on all source ports and states says

    b r_V=b,        b b_V=r w_C,         r b=r w_B+bD_-.

With r=0 this gives b b_V=bD_-=0. Therefore the fresh port covector ρ of V is fixed by V. The remaining B-port and B-state parts of A S⁻¹q=q with r̄=0 give

    r̄_V τ=τ,       c̄_V τ=0,            D_+τ=0.

Thus V⁻¹ fixes the fresh port vector τ, hence V fixes it. Split this identity port from V, retaining a colligation V̂ on B₀⊕C'.

The B-port output of ΞS=TΞA sees only the last delay state of F(V), so on source state and port inputs respectively it gives

    π_last U=(c b,d b_V),
    Z_B=c r,            d r_V=(π_last U e_B)D_+=c bD_+.

Now Z_B=0. Substitute d=U_+π and c=c_+; independent frame columns imply π r_V=0 and ρD_+=0. Alongside ρ r_V=ρ this gives r_V=τρ, hence r_V̂=0. Both rows of D_+ outside the old block therefore vanish (the earlier D_+τ=0 supplies the other side).

For the reverse take instead q_B=Ξ⁻¹b₀, the preimage of the target B' port. Its port entries are (b̄,d̄). Since T⁻¹ sends this whole port to the last delay state, A S⁻¹q_B=i_S U⁻¹ i_last. With r̄=0 the port and state parts of S⁻¹q_B are

    (0,r̄_V d̄),          (τ b̄,c̄_V d̄).

The B-port equation is 0=r̄_V iU_-+D_-τ c_-. Splitting the source frame gives r̄_V i=0 and D_-τ=0. Together with r̄_Vτ=τ this proves r̄_V̂=0 and puts D_- in its old block too. The E-port equation 0=w_Bτ c_-+w_C c̄_V iU_- likewise gives w_Bτ=0 and w_C c̄_V i=0. We may canonically split V̂=F V₀ by its two zero root compressions; then c̄_V i is precisely its final B₀ state inclusion. Thus w_B and w_C both kill their newly adjoined state summands. All the steady inversions descend through these splittings, since the state matrix of a final delay is triangular.

Finally the source port in S⁻¹q_B now vanishes, so its state equation shows

    U⁻¹ i_last=(τ b̄,c̄_V d̄)^t,
    π_last U=(c b,d b_V).

In the canonical split coordinates these formulas identify the two newly introduced source delay states E,B₀ with the entire last target B'=B₀⊕E by W₀, in the fixed port ordering. Indeed b=ρ selects the final E source state; b_V on the C' state selects its final B₀ summand and lands in the old B₀ port. The two rows are (c_+,U_+) on these two summands and zero on old source states. The inverse column is their frame inverse and has zero component on the old source states. Consequently U=U₀⊕W₀ in the retimed frames. The surviving Z_C is an arbitrary column in C'=C₀⊕B₀, hence exactly the old (Z_C,Z_B). The old arrows, λ and old full residual now recover by the strict insertion formulas. Every splitting and inverse commutes with morphisms and other vertex actions. This proves the complete ordinary image description on arbitrary full modules, without any finite-dimensionality or nilpotence hypothesis on old states.

## Relative derived comparison on arbitrary full endpoints

Let X,Y be any ordinary full objects and compare the relative symbol cochains on their insertions. All manipulations below are operations on formal rectangles with arbitrary source and target coefficient rings. The g variable in the common diagram at two full endpoints is an identical old slot and is removed first. Write Φ=ΞS−TΞ𝒜 where 𝒜=(1−eλe*,M;L₀,1) is the expression in the ordinary arrows. Multiplication of the original normalized defect on the left by T gives exactly this residual. Also use the inverse residual

    Ψ=𝒜 S⁻¹Ξ⁻¹−Ξ⁻¹T⁻¹ = −Ξ⁻¹T⁻¹ Φ S⁻¹Ξ⁻¹.

At ordinary endpoints its derivative is obtained by these same one-sided factors, as Φ=0 on each.

The relative equation rows have a simple independent coordinate system. In the retimed FS⊕g,FT⊕g frames the original raw inputs form the old P⊕S₀. The other input slots are the new P delay and the separate E port. On the target the old normalized residual enters the old P⊕T₀; after multiplication by T'=FT⊕g, its image is exactly the *entire* new state T₀⊕P, via the invertible old T. Thus modulo old rows use all new target port rows of Φ on every source input. On target port columns use the projection of Ψ to the old source input P⊕S₀. Indeed S'⁻¹Ξ'⁻¹ sends the new target ports isomorphically to the complementary source inputs (new delay and separate E). On the outputs, Ξ'⁻¹T'⁻¹ sends the entire new target state isomorphically to the old source inputs, and its new target ports to the complementary source inputs. This is a direct block decomposition with only one-sided gate or comparison changes of basis. In reading inverse expressions below one can therefore use any discarded complementary component of Ψ after first subtracting its already included corresponding forward port row; it adds no equation.

First cancel the new vertex gauges against the gate variables. For W'=FW, the extra B' state gauges kill all extra gate entries except δr,δr̄. Explicitly in input coordinates (old E⊕B, final E) and outgoing coordinates (new state, new port), FW is the old W frame and the identity. A gauge iaρ+τbπ+τcρ has entries −b,−c on the port output from the old state and the new final state, and −U_+a on the state output from the new final state. Thus the remaining root output of the old E and minus the c_- component of the state output from the new final state are δr,δr̄. The old gate variation is the whole remaining old rectangle. Apply the same cancellation to V'=(FV)⊕1 on its main FV block, using the extra C' state gauges. Its old variation and gauges leave exactly the two old-B-port compressions δr_V̂,δr̄_V̂, all mixed maps from or to the independent identity E port, and the variation of that identity E→E entry. The separate identity port has no state; none of its cross terms is removed by these C' gauges. Changes in other gates or U under these gauges can be subtracted triangularly. The remaining U variables are the new rows and columns of U' relative to U in U⊕W. In the signal arrows, Z_C' is wholly old (the two old Z arrows together). The new Z_B' is wholly extra. In w_B,w_C it is just the new final input spaces that are extra. In each D_± these are the border row and column under the B' split.

The forward port rows are exactly the derivatives of the eight identities in the ordinary proof:

    r²−r(1−λ),           b r_V−b,
    r b−r w_B−bD_-,      b b_V−r w_C,
    c r−Z_B,             d r_V−(π_last U e_B)D_+,
    c b−π_last U e_B,    d b_V−π_last U e_C.

The first returns −δr(1−λ_X), invertible by the initial root localization. For the inverse root row, replace the E-port component of Ψ on the target E by subtracting w_C times its C-state component, as in the identity for r̄. If the latter C-state component belongs partly to the complementary source slot, use its forward-port row instead by the preceding frame equality. This is a triangular row replacement, with coefficient one on the E-port row. Its derivative is minus δr̄ up to a uniform sign: w'_Bτ=0 and r̄=0 on both ends. It uses no units other than those already indicated. We can now set both extra W variations to zero (and subtract the old W slot), so its two frames and τ,ρ are fixed throughout the remaining relative calculation.

The forward E row on the B' ports and C' states, after removing the r terms, is the entire τ-port **output row of δV** on its respective port and state inputs. This accounts for the identity-port diagonal and all its outgoing cross entries. The E row on the B' state gives −ρδD_-, including its corner. The other forward E-input column gives −δZ_B. The two last equations give all last-target-state rows of δU, since c,d,b are fixed and the δb_V terms are known or can be subtracted using the variable δb_V underneath their identity pivots on δU. Replace the remaining forward B'→B' row by using the just-read π_last U e_B=c b. Its derivative, up to sign, is

    U_+ π δr_V − c_+ ρ δD_+ .

The complementary target frames separate the remaining old-B output of δr_V (on *every* B' port input) and the entire new row of δD_+. Thus together the forward rows account for all of δr_V, the output τ components of δb_V, both new D rows, Z_B and the last U rows. The overlap of the τ→τ corner of δr_V with its output row was only counted on the E row; the B'→B' split uses the projection π.

For the inverse target E column suppress the root row already used. After r̄ is removed its remaining port B' and state C' parts are δr̄_V τ and δc̄_V τ. These are the components of δV⁻¹ on the fresh identity-port input τ. Their projections to old B and old C give **all still free input-τ cross variations**. In fact the already assigned forward rows make δVτ lie entirely in the main states C_old⊕last B, and (FV)⁻¹ maps this state space isomorphically onto old B⊕C_old with zero last-state component. So there is neither loss nor duplicate in taking the stated old projections. Having removed these parts the old B projection of the inverse E column's remaining state-B row is πδD_+τ; its fresh-row component was already removed by the forward rows. This exhausts that column.

On the inverse target B' columns the old B-port projection, after the preceding eliminations, is

    π(δr̄_V)i U_- + πδD_-τ c_- .

Its two source frames separate the remaining inverse compression δr̄_V̂ and remaining new input column of D_-. At this point every extra V variation has been removed: the two main root compressions and the entire border connecting the identity E to the FV gate were precisely its earlier listed complement. Set the remaining old V variation to zero. The E-port row of the same inverse columns becomes

    δw_B τ c_- + δw_C τ_B U_-,

where τ_B is the newly added B state of FV. Its two source pieces are exactly the two extra w input columns. The remaining old source state projection on these inverse columns is simply the corresponding projection of −δ(U⁻¹)i_last. This is because the source-port part of S⁻¹q_B is zero and all its variations involving W,V have already been removed. Together with the known last rows of δU these are *all* remaining U columns: at U⊕W the map from the old-output/new-input block of δU to the old-input projection of δ(U⁻¹)i_last is multiplication on the two sides by invertible old U⁻¹ and W⁻¹, up to sign.

Every indicated pivot has now been assigned once in the explicit two sets of relative equation coordinates. When one displayed row uses a variable pivoted later, subtract its linear coefficient from the corresponding row at that stage; the triangular order starts with the independent root pivots above, then V border and D rows, and may postpone the actual substitution for the already solved δU rows to the end. All such off-diagonal operations are elementary. The identity and the single source-side 1−λ are the root pivots; all other invertible changes come from a source or a target gate or its inverse, port/state permutations or their direct summands as explicitly identified. The source B' and target B' frames in a rectangular pivot act independently. This gives a split contraction over the formal ordinary enveloping ring on every pair of full ordinary slices, including the common presentation on such endpoints. Its based torsion lies in the subgroup from the separate sides. Relatively, the term λ never requires differentiating a fixed-point inverse: its coefficient in the positive root relation is multiplied by r=0 on both sides, and in the negative root relation by r̄²=0.

## Sphere and signed realization

The common root class is an actual Laurent family. Over ℤ[λ,λ⁻¹], take W and each summand of V to be its standard delay line with last output multiplied by λ; at length zero this is the scalar λ. Take g=λ and the six corrections zero. S and T then have the same scalar-weighted lines after the port pairing W, with the reachable-state isomorphism U. Its only imposition on the matched zero-length line is complex-scalar commutation. Thus the dg chart supports this family and dgΣ(g−1) fixes its scalar with unit derivative at λ=1. As the common tangent is one-dimensional, the endpoint E detects all of it. Here dgΣ denotes adjoining a free degree minus one generator with differential g−1. Specializing this contractible pair gives the full chart.

All label sets, finite cells, initial steady inversions and pure root test are integral. The source vertex vector on mark n is (1,n,binom(n,2)); values at n=0,1,2 (or 1,2,3) give a unimodular integer matrix. Insertion on vertex classes has the integral unimodular Pascal shear corresponding to (E,B,C)↦(E,B⊕E,C⊕B). The finite product, proper-face and signed graph arguments described step-by-step in section “The root boundary, finite localization and the signed algebra” of [the two-clock finite window](2026-12-08-160830-two-first-exit-equations-give-a-rank-109-ordinary-factor-and-an-integral-signed-window.md) now apply to this three-vertex diagram as well. The two predecessor roots and the arbitrary-pair contraction just proved establish the local equivalences on full and punctured products after ordinary truncation; the variable g is specialized at both ends of each common-coordinate test on a full face. K₀ separation uses the independent three-element evaluation matrices in each coordinate. K₁ separation uses the formal arbitrary-slice contraction above and the original finite window, face bar and signed triangle reductions. Thus this diagram for the literal torus group law gives the same integral signed single-sphere ARC realization, over every field. The root–complex dimensional condition of the one-degree marking still uses d=2, for which the signed mark has precisely degrees 0 and −1.

This proves existence of the perfect signed kernel and its genuine adjoint by the known compact-transfer theorem. A cheaper direct finite kernel on the new degree-one realization is not yet established. The rank-109 binary source has its independent complete proof and its smaller numerical window in [the two-clock finite window](2026-12-08-160830-two-first-exit-equations-give-a-rank-109-ordinary-factor-and-an-integral-signed-window.md).

## A finite polynomial window with a literal same-layer forward map

Even the steady-state inversions can be removed from the forward substitution on the window. For A=W,V with blocks r_A,b_A;c_A,d_A add three generators

    I_A=(1−d_A)⁻¹c_A,       O_A=b_A(1−d_A)⁻¹,       H_A=r_A+b_A I_A

using the defining degree minus one residuals E_I=(1−d_A)I_A−c_A, E_O=O_A(1−d_A)−b_A, E_H=H_A−r_A−b_A I_A. After the prescribed 1−d_A inversion these three variables and relations eliminate by one-sided matrices or identity, preserving the entire localized dg chart and its torsion calculation. Put

    I_all=(1,I_W,I_W,I_V I_W)^t,
    O_all=(g,O_W H_V,O_W O_V,O_W),
    λ(L)=O_all L I_all.

The order of source inputs is E,B;B,C and that of target inputs E,B;C,B. At the localized chart these formulas are exactly the earlier steady-state tests: for example o_(F V)(F V) sends the port to H_V, the old state to O_V and the final delay state to 1, by b_V+O_V d_V=O_V. Use the definition O_all L I_all in the unlocalized polynomial model.

For A↦F A take I↦(I,H)^t, O↦(O,1) and H↦H. The three residuals then go to (E_I,E_H)^t, (E_O,0), and zero **on the free generators**. For V'=(F V)⊕g, the I and O on the separate port are zero and its H block is g; the same substitutions give its relation entries. Under the retimed old source and target inclusions, I_all' projects to I_all and O_all' restricts to O_all identically even before imposing the equations: in particular O_W' H_V'=(O_W H_V,g) and O_W' O_V'=(O_W O_V,O_W) in the new split coordinates. Therefore λ(L')=λ(L) strictly in the polynomial presentation. For its full residual use Φ=ΞS−T(Ξ+K); no division by T occurs. Under insertion Φ' is the old Φ on the old inputs followed by the *constant* output inclusion (old total output port becomes a final delay); it is zero on the other inputs. Thus the degree minus one symbols also transform by old inclusion with coefficients only 0,1. The root specialization g−1 goes to itself.

Give all forward entries weight one (constant entries have weight zero), and all degree minus one symbols common weight eight. Indeed I_all and O_all have degree at most two, the four terms of L have degree at most two, λ at most six, K at most seven and the final Φ at most eight. The substitution does not increase weights on any generator. At a finite directed window of length at least eight it therefore defines a genuine endofunctor: each object at layer l goes to the prescribed sum of objects of the same layer, and each entry is advanced by a linear expression in its same-step letters or the identity layer links as appropriate. In homogeneous paths the constant entries are padded by links; the strict polynomial identities guarantee that all homogenized relation differentials commute. The folded polynomial window uses only 3·9=27 vertices. The inserted orbit is advanced on it by ordinary restriction, with its explicit finite projective graph and no taller target layers.

The true left adjoint of this *same-layer* forward graph fails to return the marks at layer zero. When computing the left Kan extension at the initial target layer, the directed window has no incoming letters from higher source layers. Only the three semisimple objects of the first layer contribute. The object map is E↦E, B↦B⊕E and C↦C⊕B, so at the initial root the induction of a restricted mark has dimension 1+(n+1)=n+2, instead of 1. The complete adjoint-returned orbit established above uses the separate compact gluing. This initial-layer calculation leaves taller terminal-layer constructions open.

## The elementary Kan graph still fails after arbitrary terminal padding

For this actual polynomial presentation, choose weight 2 on the six steady-response relation symbols and weight 8 on the whole final matrix (and on the full root-specialization cell if retained). These choices still make the substitution weight-nonincreasing. For matrices below use target rows, source columns, and set

    G=(3,3,1; 3,6,3; 1,3,2),      B=(1,1,0; 1,1,1; 0,1,0),      v=(1,2,1)^t.

G counts all 25 forward letters: the entries of W,V,U,g and the six corrections supply (2,2,1;2,5,2;1,2,2), and the two triples of steady-response names contribute B. B also counts the incidence of those six defining relations. The 16 comparison entries have incidence vvᵗ, since both input and output contain E, two copies of B, and C. For the full graph adjoin the root cell. Its virtual graded generator matrix is encoded by

    E(t)=I−Gt+Bt²+vvᵗ t⁸                  (common),
    E(t)=I−Gt+Bt²+(vvᵗ+e₁e₁ᵗ)t⁸          (full).

This calculation concerns the pre-localization finite primary polynomial window, before its gate and steady matrices or layer links have been inverted, exactly as required for its true finite left Kan adjoint. Its Hom Euler matrix for layers l apart is the coefficient of t^l in H(t)=(1−t)⁻¹ E(t)⁻¹. Indeed in the truncated free cellular chart the alternating path series is the geometric series on its virtual alphabet; differential words do not affect Euler characteristic. Homogenizing links gives one placement of any admissible letter word in every larger length, after the commuting squares, hence the additional factor (1−t)⁻¹. The finite dg resolution by the usual link/letter and commutation symbols gives the same result.

Fix a small source window of width n≥8 and a target height N≥n; extend by the same layer-preserving insertion into the longer window, read the old mark on all source layers and restrict the induced result to the final n+1 layers. This is the one-variable padded Kan construction for a linear substitution. Write m=(1,h,binom(h,2))^t for a height-h module, and T=(1,0,0;1,1,0;0,1,1) for the object shear on its dimensions. In the unbounded forward window the repeated restricted input has constant dimension Tm. In the projective basis its Euler series is H(t)⁻¹ Tm/(1−t)=E(t)Tm. It is therefore supported in layers 0 through 8, so truncation to any source width n≥8 gives exactly the same projective coefficients. Left Kan sends each such projective to its prescribed direct sum of same-layer target projectives, by the transpose Tᵗ. Thus the series of layerwise Euler differences from the desired m is M(t)m, where

    M(t)=[E(t)⁻¹ Tᵗ E(t)T−I]/(1−t).

Its coefficients up to any finite test height compute precisely the indicated finite induction and are integral. Initial root overcounting is its constant term. Both common and full series M(t) have an actual real pole in 0<t<1/5. To see this, E(0)=I and at t=1/5 the all-ones vector has negative quadratic form: the sum of the entries is 3−25/5+6/25+16/5⁸ (or with 17 in the last numerator). Let τ be the first smallest-eigenvalue zero. All off-diagonal entries of E are strictly negative throughout (0,1/5], so its zero kernel at τ is one-dimensional spanned by a vector with all coordinates positive, by the Perron theorem applied to cI−E for c sufficiently large. If M were regular there, evaluation in E[I+(1−t)M]=TᵗET would force E(τ)T to kill that vector as well (multiply by the left kernel and use invertibility of T). The only eigenline of T is its third-coordinate axis, which excludes a positive eigenvector. This proves the pole.

Finally (1−t)E(t)M(t)=TᵗE(t)T−E(t) has degree at most eight, with constant matrix I in the left multiplier. Consequently after degree eight the coefficients follow a linear recurrence using at most the preceding nine values. Nine consecutive zero matrices in nonnegative degrees would force all later coefficients zero, contradicting the pole. The three marked vectors at heights 0,1,2 (or 1,2,3) form a unimodular basis. Hence no terminal window of width n≥8 returns even these three marks simultaneously by this elementary finite Kan graph. This is an obstruction for this specified padding family; the separate compact graph above does return every mark.
