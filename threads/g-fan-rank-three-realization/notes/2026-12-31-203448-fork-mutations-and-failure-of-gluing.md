# Arbitrary complementary halves from one starting fan, and a gluing obstruction

Date: 2026-12-31T20:34:48+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

Use the [projective-cover and double-mutation formulas](2026-12-31-203233-complementary-half-and-double-mutation.md)
and [gluing criterion](2026-12-31-203328-gluing-by-a-common-quotient.md).
Work first over any fixed field K with elementary rank-three algebras.
Conclusions excluding realization allow arbitrary basic algebras over
any field.

## 1. Freedom on both sides of a mutation

At a chosen vertex i let F⁺ be the positive half of the ordinary
outgoing fork i→j, i→k, and F⁻ the negative half of the incoming
fork. Given **any** two elementary g-fan halves H⁺,H⁻ on the
respective sides of x_i=0 with the coordinate fan as common section,
there exists a connected elementary algebra A such that

    Σ⁺(A)=H⁺,       Σ⁻(A)=F⁻,
    Σ⁺(L(A))=F⁺,    Σ⁻(L(A))=H⁻.                             (1)

The input halves need not be complete. In particular one may fix the
entire starting fan to be the nine-ray incoming fork, take the same
mutation vertex and prescribe any such complementary half afterwards.
This also fixes the change of basis of the half-fan correspondence.

Here is the construction. From an algebra realizing H⁺ retain the
outgoing modules U_a with left ring R⁺ at i and right rings S⁺_a
at a=j,k. From one realizing H⁻ retain the incoming modules W_a
with left rings S⁻_a and right ring R⁻. All local rings have residue
K. The coordinate section forces both cross blocks between j,k
to be zero, so these retained data suffice by the gluing criterion.

Form the following products of local rings, all fiber products over
the common residue K:

    T_a = S⁺_a ×_K S⁻_a ×_K R⁻,
    R   = R⁺ ×_K S⁺_j ×_K S⁻_j ×_K S⁺_k ×_K S⁻_k ×_K R⁻.

Give W_a the T_a-bimodule actions through S⁻_a and R⁻.
At a take the split square-zero extension S_a=T_a⋉W_a, with product
(t,w)(t',w')=(tt',tw'+wt'). This is a local ring. At i take R.
Use U_a for the outgoing modules through R⁺ and S⁺_a, and take

    V_a=T_a

for the incoming modules, with left and right actions through the
projections S_a→T_a and R→T_a. Set every product of two off-diagonal
blocks to zero. These bimodules with zero pairings define A. Its
nonzero V_a connect all three vertices. The positive half is H⁺.

We use a small observation for the other half and the mutation.
For an outgoing fork with branch modules T_j,T_k regular over their
own local rings on both sides, suppose the common ring maps onto
each branch ring separately and each outer ring maps onto its branch
ring. Assume the two other vertices have no cross blocks. Then the
positive half is F⁺, even when the two common-ring actions are
coupled. Indeed the unit on either branch gives its only mixed
rank-two ray, being a cyclic generator on both sides. With i alone
positive put P=e_i, J=−e_j, K'=−e_k and take the two units A₁,A₂
as differentials, together with their row H=[A₁ A₂]. The row has
no redundant source, so is indecomposable. The outgoing mixed piece is

    P A₁ A₂,   A₁ A₂ H,   A₁ J H,   A₂ K' H,   J K' H.

In the homotopy arrays M d+e N, H as target allows arbitrary entries
by the two independent outer-ring actions. With H as source and a
single unit as target, set the other column first by the common
action and the remaining one by its outer ring. For either unit to
the other, the common ring already suffices. These tests and the
one-branch tests give all five cones as in the
[short-path note, §4](2026-12-31-200809-opposite-pairings-and-short-path-realizations.md).
In the other mixed pieces only one branch is active. Taking opposites
proves Σ⁻(A)=F⁻.

In the notation of the projective-cover formula, S=S_j×S_k and
P=S covers V_j⊕V_k by its two projections. Thus the incoming module
after mutation is W_j⊕W_k. Every lift of an action of R on P is right
multiplication by a pair s_a∈S_a lifting the given pair t_a∈T_a.
On W_a this acts precisely by the common R⁻ component. Conversely
all these actions occur. Therefore the mutated negative half is H⁻,
using again the criterion for a coordinate section. For the positive
half, the outgoing block after mutation is the full dual P*=S, since
the discarded maps d u in the formula are products V_a U_b and all
are zero. The action on each S_a is onto the regular left action,
since R projects onto T_a and its lifts to S_a are arbitrary.
The same fork calculation gives F⁺. This proves (1).

Taking H⁺ coordinate gives the asserted fixed starting fan. Take H⁻
with just one incoming branch and any mixed rank-two chain, realized
by AHIKM II as in the September note. With m noncoordinate rays on
that branch the resulting fan has exactly 9+m rays and is complete.
Taking the chain e_j−r e_i for 1≤r≤m gives nonconvex examples for
m≥3 by its coordinate section. Alternatively take two parallel incoming
arrows from j and no other arrows for H⁻. By the
[radical-square-zero criterion](2026-09-09-210722-gluing-and-half-fan-rotation.md)
its fan is incomplete, necessarily on this side since its positive
half is coordinate. Thus even completeness of the mutated fan cannot
be inferred from the complete marked starting fan and the vertex.

## 2. A common subdivided section is insufficient

For this example order the vertices i,h,j and mutate at the middle h.
The following two halves each come from a mutation of a complete
algebra and agree on x_h=0. Even the links of e_h and −e_h project
to the same fan. Nevertheless the union cannot be a g-fan.

For the positive half use the algebra A with arrows y:i→h, z:h→j,
a loop t at h and relations t²=0, yt=0. Thus z'=tz is nonzero and
x=yz spans the i,j block, with yz'=0. Paths multiply from left to
right. For the negative half take B with the same endpoint rings,
middle ring K[t]/t², blocks i→h and h→j regular on their middle
sides and i→j one-dimensional. Use the coefficient of t in the
product as the pairing into the last block. Its fan is complete by
[gluing chains at matching extremes, §2](2026-12-31-201555-two-orthant-paths-and-dual-number-gluing.md)
with a=2.

Here are the fan checks for A. Its negative half has the ps piece
of the short-path note at i alone positive, using x=yz and y, a
single i→h unit chain when i,j are positive, and the remaining
coordinate pieces. At h alone positive the chain on h→j has the
mixed rays e_h−e_j, e_h−2e_j, coned to −e_i. When h,j are positive
the piece is coordinate. For i,h positive use the opposite algebra
and the notation

    P=−e_j,   J=e_i,   K'=e_h,   A₁=e_i−e_j,
    B₁=e_h−e_j,   F=e_h−2e_j,   T=e_i+e_h−2e_j.

The cones are

    P A₁ F,   A₁ F T,   B₁ F T,   J A₁ T,   J B₁ T,   J B₁ K'.

Indeed use the reversed x,z and the column (z,z')ᵗ as the respective
differentials for A₁,B₁,F. The stalk J and B₁ are compatible by
yz=x in the original order. A₁ and F are compatible by the two
independent rows of F in one direction and independent multiples of x
in the other. The single-branch pairs follow from the unit and the
column. From B₁ into A₁[1] the sole missing entry is z', with zero
extension in reverse. The two common neighbors F,J are incompatible,
since multiplication by y gives only (x,0)ᵗ from F. As in
[§5 of the short-path note](2026-12-31-200809-opposite-pairings-and-short-path-realizations.md)
the nonsplit triangle for the missing entry gives an indecomposable
two-term middle complex with vector T, compatible with both endpoints
and both common neighbors. Geometrically the displayed cones are the
pr piece subdivided at J+F=T, proving coverage. This proves completeness
for A.

In both algebras the corner S on i,j is the path algebra i→j. At h the
outgoing module is a sum of copies of e_j S and the incoming module
a sum of copies of S e_i. The first algebra has Y₀=0 since yz=x,
and B has both kernels zero by perfect pairing. Thus A=L(D(A)) and
B=D(L(B)) up to labelled isomorphism, with D(A) and L(B) both
complete by the projectivity case of the double-mutation result.

The common section is Σ(S), with its one mixed ray e_i−e_j. The
projected stalk links are both coordinate by the pieces above and the
matching-extremes description of B. The fan obtained by taking A on
x_h≥0 and B on x_h≤0 is therefore a well-defined complete sign-coherent
nonsingular fan. Its two relevant extremes are

    G=2e_i−e_h,          F=e_h−2e_j.

The edge G,−e_j is present in the negative half by the perfect
pairing, whereas F,e_i is absent in the positive half by the missing
second entry. This contradicts the
[one-ray multiplication test](2026-12-31-200809-opposite-pairings-and-short-path-realizations.md)
with equal extremes. The exclusion holds over every field.

In the [September operation list](../../../results/g-fan-rank-three-realization/subdivision-probe.md)
this is exactly operation 255, counting from zero. The starting fan is
the fan of B (entry 17), and the sole change is the subdivision at
e_i+(e_h−2e_j), replacing the two cones through J,F above. Thus this
example also passes the positivity, wall-normal and order tests of that
list. The identification is incidental to the direct obstruction.
