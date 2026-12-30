# Two mixed attachments with all fourth extension groups zero

Date: 2026-11-18T11:23:21+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Over ℚ we construct two 7156-dimensional seven-simple algebras with
attaching weights 1 and 2. Both preserve pd 4+2m for every old left
M_m, pass the exact graded Cartan test, and have Ext⁴_B(U_j,P_i)=0
at every pair of added vertices. The original alternating summands
and the split thin coefficients have lost their defining sections.
In the first algebra a pair of third extensions still forces the
two new right projectives to have infinite injective dimension.
The second algebra retains only one direction of this pair. Both
new projectives are still infinite by a different tensor calculation.

## Persistence in degree three

Use F,G,h_i,U_j,P_i from the [fourth-extension calculation](2026-11-18-112135-coupling-the-alternating-summands-and-the-fourth-extension-obstruction.md)
and suppose every β_j≠0 and every Ext⁴_B(U_j,P_i) vanishes.
On the new vertices draw an arrow j→i if Ext³_B(U_j,P_i)≠0.
Each vertex on a directed cycle has an infinite right-projective
injective dimension.

Start at C=iV_{0j}. Then F(C) has lowest cohomology in degree −4,
a direct sum of U_i containing U_j. Its next cohomology is also
a direct sum of U_i, since G(C) starts in degree −1. In particular
Tor₅^B(DP_i,−) vanishes on this next group for every i, as it does
on every U_j by the fourth-extension calculation.

Suppose an iterate has lowest degree b, with cohomology a direct sum
of U_j, and its next group has zero Tor₅ against each DP_i. All
Tor terms for h_i of this iterate below b−3 vanish: on the bottom
group Tor₄ and Tor₅ vanish, and on the next group Tor₅ vanishes.
For a present bottom summand U_j and an arrow j→i the nonzero
Tor₃^B(DP_i,U_j) survives in total degree b−3. Its only possible
incoming differential starts at Tor₅ of the next group and its
outgoing targets are below b. The global homological bound is five.

Since G starts at b−2, the new bottom group of F is therefore a
direct sum of U_i containing the vertex reached by the arrow.
In degree b−2 the triangle for F gives an injection from a direct
sum of U_i, with quotient an old module because G has only old
left support. Tor₅ vanishes on the submodule by the previous
calculation and on the quotient by the old global dimension four.
Thus the next group again has zero Tor₅. Induction round the cycle
gives nonzero bottom cohomology in degree −4−3(n−1) after n≥1
steps. This proves the assertion on the actual regular cones.

## The inputs

Use N(m,a)=N(V_m with t=a) and the two-row modules T(λ,c) of the
[mixed-weight construction](2026-11-18-112050-an-alternating-mixed-weight-construction-and-the-graded-cartan-test.md). Write B_i for the thin
submodule receiving β_i. For each row take N_i→D_i on the highest
weight and K_i=ker(N_i→D_i). In the table the indices equal their
attaching weights.

| i | N_i | D_i | B_i | N'_i | T_i |
|---|---|---|---|---|---|
| 1 | N(1,6) | T(2,8) | T(2,5) | N(1,7) | T(3,10) |
| 2 | N(2,1) | T(2,5) | T(2,8) | N(2,12) | T(7,26) |

For both rows, let W_i be the extension of N'_i by B_i obtained by
pulling back the Jordan-block self-extension of B_i through the
lowest-weight functional on N'_i. The self-extension has z=I,
h=λI, s=cI plus the upper off-diagonal entry 1, and e=f=0.
A lift to that block would express this nonzero functional as a
multiple on the right of a+λH−c, which vanishes on the chosen
weight space. Hence W_i does not split. Put V_{0i}=K_i⊕W_i.
Use the highest-weight quotients L_i→B_i for β_i and
L_{i+1}→T_i for θ_i. Take π_i:V_{0i}→T_i on W_i through the
highest-weight quotient of N'_i. On K_i let π_i be a nonzero
map ε_i to the vertex-3 socle of T_i. Set U_{0i}=ker π_i.
For weight μ every displayed quotient satisfies c=a+λμ.

To choose ε_i, note that the vertex-4 and vertex-3 dimensions of
K_i are d_i−1 and 4d_i−1 with d_i=i+1. At vertex 3 a functional
annihilating the five arrow images exists since 4d_i−1>5(d_i−1)
for d_i=2,3. Set the remaining components to zero. As in the
[earlier coupling](2026-11-18-112135-coupling-the-alternating-summands-and-the-fourth-extension-obstruction.md), a section of U_{0i} over its prescribed
K_i would lift ε_i to N'_i. There are no maps K_i→N'_i, by the
distinct central characters of N_i,N'_i and Ext¹(D_i,N'_i)=0.
The latter follows from old Serre duality and the two-term calculation
for T(λ,c). A retraction onto the prescribed B_i inside V_{0i}
would split W_i. Neither specified section is available. A lift of
θ_i would have zero projection to K_i and N'_i by their central
characters, so the bimodule extensions also remain nonsplit on the
old columns.

The thin modules B_i and D_i have identical dimension vectors. Thus
dim V_{0i}=2d_i v and wᵀdim U_{0i}=0, giving the two exact ideal-graded
Euler tests. Here the base has dimension 162, J' has dimension 260
and the two corrections have dimensions 63·33 and 95·49. This
gives dim R=7156. The old left dimensions follow as before from
orthogonality to the two positive central characters.

## Extension groups at the new vertices

For j≠i the maps into K_i and N'_i from L_j vanish by their
central characters. The old two-term differential on B_i is
invertible for L_j. Thus Hom(L_j,U_{0i})=0. It follows from the
triangular presentation and orthogonality of L_1 and L_2 that
Ext⁴_B(U_i,P_j)=D Hom(L_j,U_{0i})=0.

For its own vertex, both D_i and T_i are orthogonal to L_i. Since
N_i and N'_i are also orthogonal, inclusion of B_i into U_{0i}
induces isomorphisms on RHom(L_i,−). Its cohomology consists of
one copy of k in degrees zero and one. The map from L_i induced
by β_i detects the identity in degree zero and the central class
z⊗id in degree one. Indeed z is the identity on B_i and its
weight functional is nonzero in the cokernel of the diagonal
two-term differential.

Here Ext¹_Γ(L_i,L_i)=k and Ext²_Γ(L_i,L_i)=0 for i=1,2. One
can see this in the old Lie cochain complex. The sl₂ coefficient
End(V_i) decomposes into the highest-weight modules of weights
0,2,…,2i by the elementary sl₂ tensor product rule. A one-cocycle
δ on a nontrivial constituent is inner. For dual bases x_b,x^b
of sl₂ with respect to its invariant form, set u=Σ_b x_b δ(x^b).
Invariance and the cocycle equation give yu=Casimir·δ(y) for
every y. The Casimir scalar on a positive highest weight n is a
nonzero multiple of n(n+2). On the trivial constituent a
one-cocycle vanishes since sl₂ is perfect. Degree two vanishes
by the duality between complementary cochain degrees for the
unimodular three-dimensional sl₂ and its self-dual coefficients.
Tensoring with the exterior cohomology of the central line gives
the two asserted self-Ext groups. Consequently the triangular
exact sequence gives Ext⁴_B(U_i,P_i)=Ext³_B(U_i,P_i)=0 for both i.

The off-diagonal third groups are dual to Ext¹_Γ(L_j,U_{0i}).
For j=2,i=1 the nonzero quotient map L₂→T₁ supplies a class
there, since Hom(L₂,V_{01})=0. For j=1,i=2, T₂ and W₂ are
orthogonal to L₁. But RHom(L₁,K₂)=RHom(L₁,D₂)[−1], with nonzero
degree one because L₁ maps to D₂. Thus both third groups are
nonzero. The cycle theorem proves infinite injective dimension at
both new vertices.

## Removing one third extension

In the second algebra change only N₂,D₂ to N(2,7), T(2,11),
again using its highest-weight quotient. The preceding dimensions,
section arguments, diagonal groups and fourth groups remain valid.
Now D₂ is also orthogonal to L₁, so Ext³_B(U₂,P₁)=0. There is
no cycle of third groups.

Both right projectives nevertheless have infinite injective
dimension. To see the surviving terms, put
E_{j,a}=H_j⊗_Γ^L J^{⊗^L a}, where H_j=D L_j, and
p_{j,a}=h_j G^a. For a≥1 this functor on an old iY is
E_{j,a}⊗^L Y. On P_i it is E_{j,a−1}⊗^L T_i.
The right complex E_{j,a} belongs to thick(H_{j−a})
for a≤j and vanishes for a>j. The extension triangles give

    ⊕_i p_{j,a}(U_i)⊗ h_i(C) → p_{j,a}(FC) → p_{j,a+1}(C) → ,
    ⊕_i h_j(U_i)⊗ h_i(C) → h_j(FC) → p_{j,1}(C) → .

All listed thin modules and N modules are orthogonal to L₀. Hence
E_{1,1}⊗^L U_{0i}=E_{1,1}⊗^L V_{0i}=E_{1,1}⊗^L L_i=0. Moreover
H₁⊗^L T_i=0 for both i by their weight equations. The triangular
presentations of U_i and arbitrary inputs now give
p_{1,1}(U_i)=0 and p_{1,2}=0. Starting with either C=iV_{0j}
therefore gives p_{1,1}(FⁿC)=0 for all n.

For C=iV_{01}, its nonzero h₁(C) persists at every step through
the summand h₁(U₁)⊗ h₁(FⁿC). Indeed χ_B(U₁,P₁)=1 since wᵀdim
U_{01}=0. The first new projective is therefore infinite. For
C=iV_{02}, h₁(C)=h₁(U₂)=0 by the changed orthogonality, so
h₁(FⁿC)=0 for every n. In the weight-two triangles only the
coefficient from U₂ can contribute. Both p_{2,1}(U₂) and
p_{2,2}(U₂) vanish. For the first use orthogonality of H₁ to
U_{02} and L₂ and of H₂ to T₂. For the second use orthogonality
of H₀ to U_{02} and L₂ and of H₁ to T₂. The functor p_{2,3}
vanishes because H₀ is orthogonal to both T_i. Also p_{2,1}(C)
and p_{2,2}(C) vanish initially. Induction shows
p_{2,1}(FⁿC)=0 for every n. Hence
h₂(F^{n+1}C)=h₂(U₂)⊗h₂(FⁿC). The initial value is nonzero by β₂,
and χ_B(U₂,P₂)=1. This proves infinity at the second projective.

## Canonical implications

Vanishing of every fourth group and every diagonal third group is
attainable with nonsplit old columns and integral Euler classes.
Opposite third extensions then suffice for infinite right injective
dimension. Even when their directed cycle is removed, orthogonality
of the old lower-weight terms can leave the new-vertex tensor
recurrence as a direct field tensor with a nonzero coefficient.
A finite-side construction of this type would have to cancel such
a return in the actual extension triangles.
