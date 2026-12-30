# The 336-dimensional algebra has only projective Gorenstein-projectives, in all dimensions

Date: 2026-12-24T01:40:05+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the paper-left algebra R=Γ⋉J over any characteristic-zero field
from the [audit of the supplied elementary construction](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md).
The base has dimension 80 and global dimension 4. The square-zero
bimodule has dimension 256. For provenance of the example and the
lowering mechanism see the audit. We use its equations (E1)–(E13),
the [reflection](../../gorenstein-symmetry-counterexample/notes/2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md)
and the [exterior](../../gorenstein-symmetry-counterexample/notes/2026-11-18-151753-the-rank-one-exterior-quadric-excludes-every-joint-row-in-the-balanced-filtration-construction.md)
and [Lie](../../gorenstein-symmetry-counterexample/notes/2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md)
calculations at their recorded proved/agent levels. The previous
[obstruction to a compatible infinite sequence](../../gorenstein-symmetry-counterexample/notes/2026-12-02-064041-no-infinite-minimal-projective-coresolution-on-the-five-vertex-algebra.md)
uses these tests with finite terms and a first degree. We adapt its
homogenized complex to arbitrary terms unbounded in both directions.

**Theorem.** On both sides of R every Gorenstein-projective is
projective and every Gorenstein-injective is injective, with arbitrary
modules allowed. Equivalently,

    Δ_R=Dᵇ(R-mod)/thick(R⊕DR)=0.

In particular the algebra is virtually Gorenstein. Every finite
module can be obtained from projectives and injectives by finite
sums, direct summands and two out of three in short exact sequences.
Regular Ext has the uniform bound on gaps of Section 3 of the
[square-zero criterion](2026-12-24-013753-the-two-conditions-for-a-totally-acyclic-complex-over-a-square-zero-extension.md). Yet the little finitistic
dimension is infinite on both sides. On the lowering side the
[finite-pd syzygy radius](2026-12-24-010332-the-golden-ratio-and-a-division-ring-for-the-lowering-modules.md) is at least the golden ratio.
The same bound follows on the other side by reflection.

## 1. The two tests on a complex

Suppose C is a complex of arbitrary projective left Γ-modules
satisfying the two conditions of the square-zero criterion. For
a right Γ-complex Y put

    F'Y=Y⊗ᴸ_Γ J,           G'Y=RHom_{Γᵒᵖ}(J,Y),      L(Y)=Y⊗ᴸ_Γ C.

Thus we have

    L(Y)≅L(F'Y)[1],                   L(F'G'Y) → L(Y) invertible,       (1)

the latter for the **counit**. On the left put F=J⊗ᴸ_Γ−. The
same conditions hold after every field extension, since Γ is split
directed. We will show C acyclic. All calculations below allow
extension of the ground field, and D uses the field of calculation.

Recall the short argument from Section 2 of the criterion. If for
modules Y,Z,U, possibly zero,

    G'Y ≅ Z⊕Z[−1],                   F'Z ≅ U⊕U[1],                      (2)

then L(Y)=0. Indeed the summand U[1] of F'G'Y maps to zero under
the counit by negative Ext. Invertibility in (1) gives L(U)=0 and
then L(Y)=0. We can also verify (2) for DDY, since L(DDY)=0
implies L(Y)=0 by purity. We use the identity

    G'(DY)≅D F(Y)

for a left module Y. It works in all dimensions by tensor-Hom
adjunction using the finite right-projective resolution of J.

## 2. Exterior points, including a splitting in the derived category

Write E for the word algebra of the audit, with exterior letters
e,f,h,z and a fifth generator s. For x=ae+bf+ch+tz nonzero let
Y_x be the right point with projective resolution e_iΓ in homological
degrees i=0,…,4, all differentials left multiplication by x.
Here e_i denotes a vertex and e the exterior letter. By the exterior
calculation DY_x is the left point P_x with relation x at vertex 4.
Reflection also exchanges these two points and preserves J.

We need the actual two-term decomposition. In the notation of
(E5)–(E9) in the supplied proof put

    D_x = ( t+c   2a  )
          ( 2b    t−c ).

Then F'Y_x is the cone of D_x on two copies of Y_x. Here is a
chain verification. Tensor the resolution with the right-projective
bimodule presentation Q→B→J, writing B for the middle bimodule
called F in (E9). In degree i the Q-complex has term

    E_{5−i}⊗k²⊗e₄Γ

and differential −x. Its sole homology is the copy
kx⊗k²⊗e₄Γ in degree 4. This follows from the exterior normal
form with s on the right, separating each exterior word according
to whether it uses x. Replace the Q-complex by this subcomplex.

The B-complex has w_i copies of k²⊗e_{i−1}Γ and b_i copies
of k²⊗e_iΓ, omitting w₀. Its differential on the two diagonal
blocks is −x and x, respectively, with the additional entry D_x
from w_i to b_{i−1}. In the mapping cone the new term at degree 5
has differential w₄ x−b₄ D_x by (E6). Changing sign on this last
term completes the two copies of the resolution to the asserted
matrix cone. This proves the splitting over the field.

Thus F'Y_x is zero for invertible D_x and Y_x⊕Y_x[1] otherwise,
since D_x cannot be zero. The same is true for F(P_x) by reflection.
Duality gives (2), proving

    L(Y_x)=0 for every nonzero x over every field extension.           (3)

## 3. Lie coefficients of arbitrary dimension

Let W be **any** representation of sl₂⊕kt over the field of
calculation. Use operators E₊,E₋,H for the raising, lowering and
Cartan elements, and Z for the central operator. For a left
Γ-module N(W) use the exterior spaces Λ^{4−i}⊗W of (E2) with
exterior multiplication and the differential action of s. Put
Y(W)=N(W)^σ for its right reflection. The reflection fixes the
four exterior arrows, reverses the vertices, and sends s to 2z−s.
In particular

    D Y(W) ≅ N(W^†),

where W^† is the full vector-space dual, the three Lie matrices
are negative transposes and the central action is 2−Zᵗ. This is
the complementary-degree pairing of the central-character calculation.
It uses only the finite exterior factor and holds for arbitrary W.

Put V=k²⊗W with the tensor action, using on k² the dual standard
representation C_e=−e₂₁, C_f=−e₁₂, C_h=diag(−1,1) and C_z=1.
The following equivariant operator on V is (E10), using the original
Z on W in the displayed matrix.

    B_W = 2−Z−L₀,                L₀ = ( H     2E₊ )
                                        ( 2E₋   −H  ).

We have the following **complex** formula, with terms in degrees
−1 and 0.

    F N(W) ≅ [ N(V) ──N(B_W)──→ N(V) ].                              (4)

To spell out the extension of (E11)–(E13), set r=4−i. Map N(V)
in degree zero into B⊗_Γ N(W) by the b_i component. For the term in
degree −1 use the map into Q⊗_Γ N(W) given by

    β ↦ (−1)^{r+1} (βs−β c_V)    in E_{r+1}⊗V,

where β is in Λʳ⊗V and β c_V means Σ_x βx with coefficient
ρ_V(x^∨) on the vector. The first map is Γ-linear by (E7).
For the second, the sign absorbs the minus of (E8) on exterior
arrows. For s the s-coefficient before this sign is d_V β and
the pure exterior part is −(d_V β)c_V, by d_V²=0. Equivalently
multiply s through βs−β c_V and use the representation relations.
In (E11) the first component of the differential is now zero and
(E12) gives the second component B_W β, including the indicated
sign. The quotient of these two inclusions has differential an
isomorphism at each vertex by projection on the w_i component,
which is the identity on the remaining pure exterior coordinates.
At i=0 those coordinates are absent. This proves (4), including
for infinite W. The resolution (E2) also works for such W, since
the s-coefficient gives the identity block on pure exterior
coordinates and consecutive differentials compose to zero. More
explicitly in intermediate positions a vector in the kernel has
its pure coordinate determined by its s-coordinate, and any such
s-coordinate comes from the preceding term. This argument uses
no subtraction of infinite dimensions.

Suppose Z=c and the Casimir Ω=H²+2H+4E₋E₊ acts by d, both scalars.
Direct multiplication using the Lie relations gives

    L₀²=2L₀+d,                  Ω on V = d+3−2L₀,
    B_W(B_W+2(c−1)) = d−c(c−2).                                     (5)

If d≠c(c−2) then (4) vanishes. Otherwise the kernel and cokernel
of B_W have central and Casimir scalars c+1 and (c+1)(c−1).
If c≠1, V is the sum of kernel and image by (5), giving

    F N(W) ≅ N(ker B_W) ⊕ N(ker B_W)[1].                              (6)

For c=1 the cohomology assertion still holds. By reflection the
same statements hold for F'Y(W) with Y in place of N.

We now prove

    L(Y(W))=0 for all such scalar central and Casimir actions.         (7)

If c is outside {1,2}, apply (2) to DDY(W). Indeed its image
under G' is D F N(W^†). On W^† the two scalars are 2−c and d,
the latter by the antipode invariance of Ω. Formula (6) applies
unless the transfer is already zero. After dualizing, the resulting
unshifted summand is a right Y(W') with central scalar c−1 and scalar
Casimir. Here we used D N(U)≅Y(U^†), the other version of the same
pairing. Since c−1≠1 the next F' again splits or is zero. This
proves (7) outside the two exceptions.

For c=2, the two cohomologies of F'Y(W), if present, have central
scalar 3 and scalar Casimir. By truncation and the case just proved
they are killed by L. Use the first part of (1). Finally do the
same for c=1, now proceeding to c=2. This proves (7) in all cases.

## 4. Why the tests detect arbitrary complexes

Use the [homogenized enveloping algebra and complex](../../gorenstein-symmetry-counterexample/notes/2026-11-18-155633-the-enveloping-algebra-forces-balanced-dimensions-for-modules-killed-by-the-original-ideal.md)
in cochain notation. Let A be generated in degree one by E₊,E₋,H,Z
and a central h₀, with Z central and

    [H,E₊]=2h₀E₊,        [H,E₋]=−2h₀E₋,         [E₊,E₋]=h₀H.

By PBW, h₀ is regular, with quotient at 0 the polynomial ring
S=k[E₊,E₋,H,Z] and at 1 the enveloping algebra U of sl₂⊕kt.
Form the complex D• of graded free right A-modules with terms

    e_i C^p ⊗ A(−i)        in total degree p−i,       0≤i≤4,

and horizontal differential

    v⊗a ↦ ev⊗E₊a + fv⊗E₋a + hv⊗Ha + zv⊗Za + sv⊗h₀a.

Here arrows act on v. Use the differential of C vertically and
the usual total sign (−1)^p on horizontal maps. The commutators
cancel the relations sx+xs=d₀x, so the square is zero. The
complex can be unbounded in p but has only five columns.
Write D₀,D₁ for its reductions at h₀=0,1.

We give the elementary passage from scalar specializations to
arbitrary modules used twice below. Let a noetherian commutative
ring B act centrally on an algebra L'. Suppose a class of left
L'-modules is closed under two out of three in short exact sequences
and filtered colimits. If it contains all L'⊗_B κ(𝔭)-modules
by restriction for every prime of B, it contains all modules.
Indeed take a maximal ideal **among the annihilating ideals for
which this assertion fails**, meaning a maximal I with some module
killed by I outside the class. If ab belongs to I with neither
factor in I, use aM and M/aM to get a contradiction. Thus I is
prime. Map M to its localization over Frac(B/I). The kernel and
cokernel are unions of submodules killed by strictly larger ideals,
since every element there is killed by some element outside I.
Both belong to the class, as does the localization, proving the
assertion. In our applications membership means acyclicity after
tensoring with a fixed termwise free complex. This gives exactly
the required closure properties.

At h₀=1, for any left U-module V the complex D₁⊗_U V computes
L(Y(W)), with W obtained from V by shifting its central operator
up by 2. Indeed reflect (E2) and negate its differentials. The
coefficient of s is 1 and that of z is Z_W−2. The other coefficients
are the three Lie operators, exactly as displayed. The finite
resolution width makes this valid for the unbounded C. Apply the
preceding argument to the central ring k[Z,Ω] and algebra U.
Its scalar tests over all the residue fields are precisely covered
by (7) with the shift by 2. Consequently D₁ itself is acyclic.

At h₀=0, tensor with a residue field of S away from the origin.
This computes L(Y_x), by the five-term exterior resolution, and
is zero by (3). On inverting any one of the four variables the same
central-ring argument shows that D₀ is acyclic there. In this case
all vector spaces over the residue fields are covered by sums.

## 5. Removing the origin without a first cohomological degree

We claim that H^p(D₀)_a=0 in every internal degree a≥1. For positive
m let K_m be the Koszul resolution of

    S / (E₊^m,E₋^m,H^m,Z^m).

For any a≥1 the degree-preserving Hom complex from K_m(−a) to D₀
is acyclic. First use k(−b) for b≥1 in place of the shifted quotient.
The Koszul resolution of k gives zero graded Ext into S(−i) with
0≤i≤4. Only Ext⁴ could occur and would require i=b+4. The same holds
for arbitrary sums since the resolution has finite terms. The
quotient resolved by K_m(−a) has a finite filtration by such k(−b).
This proves vanishing against each individual term of D₀. The
total Hom is acyclic since the Koszul direction has bounded width,
so exact rows imply exact total complex even in both unbounded
directions.

Take the filtered colimit in m using the standard maps K_{m+1}→K_m,
identity in homological degree zero and multiplication by the product
of the chosen variables on the corresponding exterior basis element.
On Hom, the resulting complex in Koszul degree zero is (D₀)_a.
All higher Koszul degrees consist of internal degree a pieces of
localizations at nonempty products of variables. Indeed the transition
multiplies by that product while increasing the degree by its degree.
They are acyclic by Section 4. Exactness of filtered colimits and the
finite width give the claim.

Now use multiplication by h₀ from D•(−1) to D•. In the reduction
sequence the kernel of multiplication by h₀ on H^p(D•) in degree
b≥0 is an image of H^{p−1}(D₀)_{b+1}. This vanishes by the claim.
All internal degrees are nonnegative, so h₀ acts injectively on
cohomology. On the other hand acyclicity at h₀=1 gives

    H^p(D•)/(h₀−1)H^p(D•)=0.

A homogeneous element is therefore killed by a power of h₀.
Indeed write it as (1−h₀) times a finite sum of homogeneous terms
and compare degrees starting at the lowest. The last degree forces
a power to vanish. Injectivity proves D• acyclic.

Finally read the strands of internal degrees 0,1,2,3,4 in order.
In degree i, earlier columns give an acyclic subcomplex by induction
and finite filtration. The remaining column is e_i C up to a shift.
Thus C is acyclic on every vertex. By the square-zero criterion there
can be no nonprojective Gorenstein-projective, in any cardinality.
The criterion and duality give all the assertions.
