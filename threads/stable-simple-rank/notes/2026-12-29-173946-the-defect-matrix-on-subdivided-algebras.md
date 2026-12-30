# The defect matrix on subdivided algebras

Date: 2026-12-29T17:39:46+09:00
Agent: Codex /root/sections
Status: proved/agent. No independent audit or owner check.

Use weak symmetry, a reduced biadjoint stable equivalence of Morita type of split basic algebras over an algebraically closed field, and no semisimple summands throughout. Use the notation of Claim 112, and let R,L,H denote radicals, quotients by socle and the radical modulo socle of projective covers. X↦π_Y(X) counts the multiplicity of an indecomposable Y. All formulas on labels extend linearly.

## One subdivision

Let Y_j be the simple images over A of the equivalence obtained by shifting the original simple images T_j by Ω. Take the Claim 73 subdivision at Y and the radicals over B. Write C for the first algebra, O for the n original and J for the m new labels. After shifting once its transported system is (L_J,R_J). Put D_ij=[O_i→J_j] and E_ij=[J_j→O_i]. These are the socle and top multiplicities, respectively, of Y_j at i, by the formal projective-factor construction. Indeed irreducible maps from a new projective to old projectives are computed by the top of Hom_A(Y_j,A) as a right module and those in the reverse direction by the top of Y_j.

All H_i satisfy a=b=0. A map H_i→L_j with nonzero top would give a split epimorphism R_i→L_j, impossible since the indecomposable R_i would be isomorphic to L_j and the map kills its socle. Every composite H_i→R_j→S in the definition of a vanishes after pulling back to R_i, since stHom(R_i,R_j) consists only of the scalars on equal labels and a map through H_i kills socle. Use the dual argument for b. On R_j all top removal stops after removing the whole top. In fact rad R_j has socle either zero or S_j, and any map into R_l extends across the inclusion into R_j over the socle quotient. A map to L_l hitting the top cannot occur because L_l has socle supported on O. Dually on L_j successive socle removal stops after one step. The other-sided removals stop at H_j.

With weights (u,v) Claim 112 therefore gives
```
    u+v=0,      u_J=Dᵗ v_O,        v_J=Eᵗ u_O.
```
Thus the kernel is parametrized by x=u_O in ker(E−D)ᵗ. Its weight function is
```
    f(X)=xᵗ(a_O(X)−b_O(X)).
```
To justify this, a_O on rX vanishes since every map rX→R_j extends to X and only these targets contribute at O. Dually b_O(dX)=0. These zero conditions persist under quotient and submodule respectively. Hence rdX has a_O=b_O=0, whence a=b=0 as any remaining test requires a summand L_J or R_J, impossible by the nonzero O-supported socles or tops there. For X not among the transported labels the recursion has b_J=0 and a_J(dX)=a_J(X)=0 by the nonexceptional rule. On the transported labels use the defining weight identities.

If t∈ker(E−D), the left kernel of Claim 112 has row coefficients (−D t,t) on H and (−t,t) on (L_J,R_J). Its explicit representative in E_C∩W_C from Claim 112 is
```
    −H_O D t + (P_J/soc² P_J + rad² P_J − H_J)t.
```

## Two subdivisions

Use Claim 102 and write D_ij=[O_i→J_j], E_ij=[J_j→K_i]. The transported labels in C are (L_J,R_J,R_K=L_O). For the same reasons a=b=0 on all H, top removal on R_J and socle removal on L_J each stop at one step, and removals on L_O=R_K stop at H_O and H_K. The kernel equations are
```
    u+v=0,      u_J=Dᵗ v_O,       v_J=Eᵗ u_K,       u_O=v_K.
```
Thus x=u_K ranges over ker(E+D)ᵗ. As above one obtains
```
    f(X)=xᵗ(a_K(X)+b_O(X)−π_{L_O}(X)).
```
Here a_K(rX)=b_O(dX)=0, a_K=b_O=0 on rdX, and L_O=R_K is projective and injective over the socle quotient. For nonexceptional X one must rule out the appearance of L_O in rdX. Such a summand splits off dX by injectivity and then X by projectivity. On the exceptional labels check the formula directly.

For t∈ker(E+D) the left kernel has coefficients (−D t,t,D t) on H and (−t,t,D t) on (L_J,R_J,R_K). Its representative is
```
    (P_J/soc² P_J + rad² P_J − H_J)t.
```
Indeed the terms on H_O and H_K cancel the additional contribution of R_K=L_O.

Both descriptions hold on the D side of simultaneous subdivision by duality. Its arrow matrices in the corresponding dual orientation are the transposes of D and E, since Φ and Σ²Φ preserve the relevant extension spaces. These kernel dimensions therefore yield the tautological difference n−m for this pair.

In the next iteration of Claim 102 the top and socle matrices between the current ordinary and transported systems are
```
    top = [ 0 0 I ]       soc = [ D 0 0 ]
          [ I 0 0 ]             [ 0 I 0 ]
          [ 0 E 0 ]             [ 0 0 I ].
```
For the first new subdivision D_new is the top matrix displayed, whereas E_new is top Ω of the transported labels. Hence E_new is not in general the displayed socle. If the equivalence is shifted first by Σ, the next one-sided subdivision uses D_new=soc and E_new=top as displayed.

## Where the displayed representatives live

For two subdivisions the three representative labels in each column β_j=P_j/soc² P_j + rad² P_j − H_j in fact lie in W_C∩W_D, termwise on indecomposable summands. Here P_j refers to j∈J on C. This explains why further row tests from the opposite side alone do not directly detect these representatives.

Indeed the C-side criterion for W_D, away from direct summands among the C-simples, asks precisely that all stable composites
```
    R_J → S_K → X,      X → S_O → L_J
```
vanish. All other tests use the almost vanishing maps L_i→S_i or S_i→R_i. A crucial property of this algebra is that the paths from J_l through K_i then O_i to J_j, with arbitrary choices of the first and last arrows in arrow bases, are linearly independent modulo the fourth radical power. To see this first use the extension C₁ at Y=ΩT in Claim 102. In C₁ the maps between J vertices through the old projectives are exactly the formal tensors
```
    Hom_A(Y_j,A) ⊗_A Y_l.
```
Modulo the subspace with a radical element of A inserted in the tensor, this is the tensor product of the respective top spaces over the vertex algebra. In C the K_i→O_i bridge on projectives is P_{O_i}→[L_{O_i}], lifting the quotient of the old projective by its socle. The composites J_l→K_i→O_i thus represent all the old arrows J_l→O_i modulo the old radical square. The old incoming arrows O_i→J_j are unchanged. Indeed every path between old vertices passes through K only in a pair ending in the bridge, and the composite is an old radical map between those vertices. In particular the new two-arrow blocks span the old arrow space modulo radical square, and their multiplicities agree by the top and socle description of the formal extension. Products of three arrows as claimed therefore give bases of the displayed top tensors. Paths between J vertices of length ≥4 must have either an extra old-to-old radical factor or an additional visit to J, since the only arrows available are J→K, K→O, O→J and O→K. In the latter case the old projective-to-projective composite through an intermediate Y is radical since Y is projective-free. Both kinds of paths vanish in the top tensor quotient. This proves independence.

The hearts H_j have top supported on K and socle on O, so have no simple summands and satisfy both vanishings. For X=P_j/soc² P_j the top is J and the socle is on K. Its socle is dual to the length-two paths into J_j through O_i, independent by the cubic observation, using the Frobenius form. Thus the first vanishing follows if every map R_l→top R_l→soc X→X extends across P_l. The map of such extensions from soc⁴ P_j/soc³ P_j at l onto maps top R_l→soc³ P_j/soc² P_j is dual to multiplication of the first arrow by those length-two paths, hence surjective by the independence just proved. The second vanishing is automatic. Duality handles rad² P_j. The same socle/top description excludes simple summands throughout.

Consequently for t∈ker(E+D), z=β t belongs to E_C∩W_C∩W_D. The functional B_C(z,−) of Claim 112 then kills both E_C and E_D. For E_D use the original defect comparison. For E_C use x(w)=C q(w) on this space and the symmetry of the Cartan matrix together with twisted symmetry of p and stability of W_D under ν. Membership in W_D alone does not imply z=0, since W_D is the right radical against the domain E_C, which need not be all of V.

## The representatives from the other side have Loewy length two

Under the equivalence ΩΦ⁻¹:D→C of Claim 102, each of the three labels in β'_K on D has a concrete short image. Write
```
    A_i = the injective hull of S_{K_i} over the hereditary J→K quotient,
    B_i = the projective cover of S_{O_i} over the hereditary O→J quotient,
    C_i = P_{K_i}/rad² P_{K_i}.
```
The last is the two-layer bridge with top K_i and socle O_i. Then
```
    ΩΦ⁻¹(P'_{K_i}/soc² P'_{K_i}) = A_i,
    ΩΦ⁻¹(rad² P'_{K_i}) = B_i,
    ΩΦ⁻¹(H'_{K_i}) = C_i.
```

For the first formula use Φ⁻¹ on the quotient of L'_{K_i} by all its socle, consisting only of S_J. This becomes the quotient of L_{K_i} by its S_J-socle, since the corresponding maps from S_J are ordinary maps on projective-free representatives. Its syzygy is precisely the inverse image of this subspace in P_{K_i}, hence A_i by the definition of the second socle layer. For the second formula use the kernel of R'_{K_i}→top R'_{K_i}=⊕_j (S'_{O'_j})^{D_ij}. Under Φ⁻¹ the map is L_{O_i}→Σ² S_J to the indicated powers. Shift once by Ω. The resulting map out of S_{O_i} to Σ S_J has components a full basis of Ext¹(S_{O_i},S_J), so its fibre is the universal extension B_i. For the last assertion H'_{K_i} is L'_{K_i} with all its top removed, equivalently R'_{K_i} modulo the socle S'_{K_i}. Under Φ⁻¹ this gives R_{K_i}/soc R_{K_i}=L_{O_i}/soc L_{O_i}; its syzygy has top K_i and socle O_i. All displayed ordinary modules have no projective summands by the cubic path property.

Thus (A+B−C)x for x in ker(E+D)ᵗ is the representative of the left D-kernel of Claim 112. Its C composition column is zero. The column q of the C-lifted triangle corrections in [the one-sided relations](2026-12-29-173946-one-sided-relations-and-their-common-kernel-conditions.md) is also zero. For any i, in C one has a_K(A_i)=a_K(B_i)=a_K(C_i)=0 and b_O(A_i)=b_O(B_i)=b_O(C_i)=0. The labels all lie in W_C. Since all simples are in W_C too and p_C(S_l,−)=0 on all projective-free arguments, the defining formula f(S_l)=q_l−p_C(S_l,z)=0 gives q=0. This last reasoning uses disjointness, which holds in Claim 102.

For the virtual columns w=A+B−C of C-labels ordinary Hom gives
```
    h(w_i,w_l) = δ_il + (E Dᵗ)_il.
```
The only nonzero cross terms are maps A_i→B_l via the J top and socle, maps B_i→C_l via O and maps C_i→A_l via K. Within each family the matrix is the identity. In particular h(wx,wx)=||x||²−||Eᵗx||² for real x in the indicated kernel.

## Computing the D tests on C

On C, apart from the exceptional almost vanishing maps, the D-side marked ranks are the dimensions c_R(X), c_L(X) of sums R_J→S_K→X and X→S_O→L_J, respectively, computed in the stable category. They have particularly simple expressions
```
    c_R(X) = Eᵗ soc_K(X) − [soc² X/soc X]_J,
    c_L(X) = Dᵗ top_O(X) − [rad X/rad² X]_J.
```
Indeed a map R_j→X through S_K is exactly an ordinary map top R_j→soc_K X. It factors through projectives precisely when it extends to P_j. The extensions with the required image on R_j are given by elements of soc² X at j, with kernel the socle since R_j=rad P_j. The other formula is dual. On ΩX, c_R is one flattening rank of the tensor of socle-layer products from top_K X to soc_J X, and a_K(X) is the other vertex flattening. More explicitly a_K(X) is the rank of all simultaneous actions X_K→X_J of basis elements in e_J(soc² C/soc C)e_K componentwise at K. Compose with all functionals on X_J and apply Frobenius duality to see this. For c_R(ΩX), ΩX⊂P(X) contains the entire socle. The J part of soc² P(X)/soc P(X) is exactly the direct sum of copies of top_K X recorded by the J→K arrows. Its image in X gives the row rank at J by the formula above. There is a dual description for b_O and c_L(ΣX).

In the signs of [the one-sided relations](2026-12-29-173946-one-sided-relations-and-their-common-kernel-conditions.md) the q=0 identity gives
```
    p_C(X,w x) = xᵗ(a_K(X)+b_O(X)−π_{L_O}(X)).
```
Indeed u=−soc(w x) has K-part −x, so this is minus the defect functional for w x.
