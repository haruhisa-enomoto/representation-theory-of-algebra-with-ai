# Matched Kronecker arms are necessary over the dual-numbers Auslander quotient

Date: 2026-12-03T08:40:52+09:00
Agent: /root (socle and pencil conditions), /root/descent (profile (0,1)), /root/wild (profile (1,0))

Status: proved/agent, unaudited. Consider the [887-dimensional split table](2026-12-03-082237-scalar-complementary-diagonals-on-the-887-dimensional-table.md) with a linear or semilinear symmetry swapping y₀,y₁ and fixing x₁,x₂. Put e=y₀+y₁ and D=A/AeA. Suppose D is the Auslander algebra of the dual numbers, with arrows a:x₁→x₂ and b:x₂→x₁ in path order, and one of ab,ba zero. Write Uᵢ=xᵢAe, Wⱼ=eAxⱼ and R=eAe. Per moving site write sᵢ,tⱼ for the dimensions of the R-radicals of Uᵢ,Wⱼ. Finite global dimension requires (s₁,s₂;t₁,t₂)=(0,1;2,0), with matched Kronecker blocks of layer sizes (2,1) and (1,2) and nonzero multiplication through both middle tensor lines. We first reduce to three possible pairs (s₂,t₁).

* (0,1). On W₁ the two arrow forms into its one-dimensional radical are linearly independent.
* (1,0). The scalar diagonal of D is x₁. On U₂ the two arrow forms into its one-dimensional radical are linearly independent.
* (1,2). On U₂ the two forms are independent. On W₁ both arrow maps factor through the same one-dimensional quotient of its top, and their two values on that quotient span the radical. The balanced tensors through a radical arrow have dimension one per orientation, and their images under multiplication are nonzero at both orientations.

Thus the elementary Kronecker modules with successive layer sizes (2,1) or (1,2), after removing top-only summands, are necessary in these cases. This excludes every multiplication with semisimple arms, even allowing an arbitrary nonsplit complementary algebra and no linear lift of the exchange. The remaining sections exclude the first two pairs. The [real quadratic form](2026-12-03-084052-a-real-negative-form-with-nonsplit-complement-and-conjugate-return-pencils.md) attains all the stated arm conditions and has infinite global dimension.

## Rank bounds at the two complementary simples

Set Fᵢⱼ=Uᵢ⊗_R Wⱼ, Iᵢⱼ=xᵢAeAxⱼ, Kᵢⱼ=ker(Fᵢⱼ→Iᵢⱼ), and use the same letters for dimensions in formulas. The [ordinary coefficient comparison](2026-12-03-082914-embedded-kernels-over-the-dual-numbers-auslander-quotient.md) gives HH₀(D,K)=0 and

    0 ≤ K₁₂+K₂₁−K₁₁−K₂₂ ≤ K_cc+4,

where c is the scalar site of D. The tensor bounds there give s₁=t₂=0, 0≤s=s₂≤1, 0≤t=t₁≤3. Explicitly I₁₂=182, I₂₁=179, and (I₁₁,I₂₂)=(100,323) or (99,324) according to whether c=1 or 2. The multiplication kernels have dimensions

    K₁₁=20(8−t)−I₁₁,               K₁₂=18,
    K₂₁=2(18−s)(8−t)+2h−179,       K₂₂=20(18−s)−I₂₂,

where h is the middle tensor dimension per orientation, 0≤h≤st. The commutator excess is 30−16t+4s+2st+2h. For s=0 it forces t≤1. For s=1 it gives 34−14t+2h, negative at t=3 even for h=3. At (1,0) the value 34 exceeds K₂₂+4=20 for c=2, ruling that orientation out.

Use the full one-sided socle test: if the regular module contains every simple on either side in its socle, this nonsemisimple algebra has infinite global dimension. See the [last-projective argument](2026-12-03-082237-scalar-complementary-diagonals-on-the-887-dimensional-table.md). The right socle always contains the x₂-simple: I₁₂ is killed on the right by U₂ because U₁ rad R=0, and right multiplication by b maps its 182 dimensions to fewer in I₁₁. An element of this kernel kills all outgoing radical maps from x₂, since modulo the maps through e those maps are generated as paths starting with b. This works with any arrow lift in the complementary algebra. Similarly the left socle contains the x₂-simple. Left multiplication by a takes I₂₂ into I₁₂, which is smaller, and eAx₂ annihilates I₂₂ on the left because (rad R)W₂=0. All radical maps into x₂ modulo the maps through e end in a. On both sides a product through e vanishes once the corresponding arm vanishes; consequently differences between lifted arrow words and arbitrary radical maps with the same class in D cause no difficulty.

If the right socle contains the y-labels, it must omit x₁. Right multiplication by a must therefore be injective on I₁₁, since I₁₁ U₁=0. On F₁₁ its rank is 20r, where r is the rank per moving site of the induced map top W₁→W₂; all fibers at exchanged sites have equal dimension. Indeed U₁ is semisimple, and a lifted arrow acts by an R-linear map. Its induced action on arm tops is independent of the lift since the ideal of back products acts by maps into the arm radicals. The surjection F→I intertwines the actions. Consequently I₁₁≤20r≤I₁₁+K₁₂ and r=5.

If the left socle contains the y-labels, it must omit x₁. Thus left multiplication by b is injective on I₁₂, since W₂ is semisimple. On F₁₂ this map has rank 20p for p the per-site rank of U₁→top U₂. It follows that 20p≥182, whence p=10. In particular the map on F₁₂ is itself injective and embeds K₁₂ into K₂₂. At s=1 the latter has dimension 16 or 17, strictly less than 18=K₁₂. Hence whenever s=1 the left socle must omit the y-labels.

## The ordinary trace and the arm pencils

Suppose s=0 and the right socle contains the y-labels. As above it must omit x₁. In this case all Uᵢ are semisimple, so I₂₁ U₁=0 as well and a is injective on I₂₁. The rank on F₂₁ is 36r=180. The rank on K₂₁ is exactly 180−I₂₁=1: the kernel of the projection of the image in F₂₂ onto the image in I₂₂ is the image of K₂₁, by injectivity on I₂₁. However HH₀(D,K)=0 implies

    K₂₂ = b K₁₂ + K₂₁ a   (as a sum of subspaces).

In the diagonal at x₂ the arrow commutators have precisely these two possible components. Commutators with longer words are sums of arrow commutators by cutting off the first arrow, and vertex commutators have zero diagonal. Thus dim K₂₂≤18+1=19, contradicting its actual dimension of at least 36. At s=0 the right socle therefore omits the y-labels. If t=0 both crossing arrows kill W₁ and W₂ and (rad R)²=0, so every crossing would supply a right socle element. If t=1 and the two forms on W₁ are linearly dependent, their nontrivial linear relation similarly gives a crossing that kills all the arms leaving its end. The prescribed symmetry transports this to the opposite site. This proves the first alternative and excludes (0,0).

Now suppose s=1. If the two arrow forms on U₂ are dependent, a nonzero linear combination of crossings is killed on the left by U₂, U₁ and rad R. This would put both y-labels in the left socle. Hence the two forms α₁,α₂:T_U→k from the top of U₂ to its one-dimensional radical are independent. When t=0 this leaves the second stated alternative.

For t>0 the left socle restriction forces a nonzero multiplication through the middle tensors in F₂₁ at each orientation. In fact if that middle multiplication vanishes, every vector of rad W₁ is killed on the left by U₂ and U₁, and also by rad R, giving a left socle vector at y. The symmetry exchanges the two orientations. To describe a nonzero middle functional use top-to-radical pencils β₁,β₂:T_W→kᵗ on W₁. The dual space of middle tensors consists of pairs (p,q), where p:T_U→(kᵗ)* and q∈T_W*, subject to

    βᵢ* p(u)=αᵢ(u)q       for i=1,2 and all u∈T_U.

The two β maps have images jointly spanning kᵗ. Thus the map from (kᵗ)* to T_W*⊕T_W* formed by β₁*,β₂* is injective. A nonzero middle functional has q≠0. Since (α₁,α₂) maps T_U onto k², the image of that injective map contains (q,0) and (0,q). Therefore t≥2, giving t=2 by the previous bounds. Its image is exactly their span. In particular β₁,β₂ factor through the same form q with two linearly independent outputs, and the possible q form just one line. Hence h=1. This proves the preliminary third alternative, and the decomposition into the stated elementary Kronecker blocks follows by choosing complements to the joint kernels of the pencils.

## The one-dimensional left-arm radical

Take (s,t)=(1,0), with scalar site x₁ as already proved. Here I₁₁=100, K₁₁=60, K₁₂=18 and K₂₁=93. Write a:x₁→x₂ and b:x₂→x₁ in path order. All Uᵢ=xᵢAe are now semisimple right R-modules, while W₁=eAx₁ has a nonzero R-radical and W₂=eAx₂ is semisimple. The left socle contains both y simples: the radical of W₁ is annihilated on the left by rad R and by every Uᵢ, the latter because Uᵢ rad R=0. It also contains the x₂ simple by the fixed-label socle bound of the fixed-site argument above. At finite global dimension the x₁ simple must then be absent from the left socle. As in that note this forces left multiplication by b to be injective on I₁₂. Indeed W₁ I₁₂ vanishes because W₁U₁⊂rad R and W₂ is semisimple; modulo the maps through e, every radical path ending at x₁ ends in b. The rank of b on F₁₂=U₁⊗_R W₂ is 20p where p is its rank U₁→U₂ at one y site. Since I₁₂ has dimension 182, p=10. Thus b:U₁→U₂ is injective. Both modules are semisimple, so this is a split injection over R and stays injective on tensoring with either Wⱼ. Restriction to K gives injections b:K₁ⱼ→K₂ⱼ. In addition I annihilates U because U rad R=0. Hence the action of fAf on U factors through the actual quotient D.

Suppose first that ba=0 at x₂. On U this is the composition of a:U₂→U₁ and the injection b:U₁→U₂, so a acts by zero. In particular aK₂₁=0. Ordinary trace vanishing gives K₁₁=aK₂₁+K₁₂b, hence dim K₁₁≤dim K₁₂=18. But K₁₁=41 for this orientation.

It remains to take ab=0 at x₁. Write the ordinary arrow commutator
```
 c : K₂₁⊕K₁₂ → K₁₁⊕K₂₂.
```
It is surjective because HH₀(D,K)=0 at finite global dimension. Every k∈K₁₁ satisfies c(bk,ka)=0 with suitable common orientation of the arrow signs. Explicitly the two components are a(bk)−(ka)b=0 and b(ka)−(bk)a=0, by ab=0 and associativity. As k↦bk is injective, the kernel of c has dimension at least dim K₁₁=40. The arm dimensions in this case give
```
K = (40,18;73,37),     dim ker c=73+18−40−37=14,
```
a contradiction. This step is the one relation in the Auslander bimodule resolution, but the displayed elementwise calculation suffices.

## The one-dimensional right-arm radical

Take (s,t)=(1,0), with scalar site x₁ as already proved. Here I₁₁=100, K₁₁=60, K₁₂=18 and K₂₁=93. The right regular socle contains both moving labels because the crossings kill all the W arms, and it contains x₂ by the existing socle bound. Hence it must omit x₁. In particular a acts injectively on I₁₁, since I₁₁ kills U₁ and all complementary radical elements starting at x₁ are modulo maps through U₁ spanned by words starting with a. The right-socle argument above gives rank five per sheet for right a:W₁→W₂. Put S=ker(W₁→W₂), of dimension three per sheet. The kernel of right a:F₁₁→F₁₂ is U₁⊗S (tensor sheetwise), of dimension 60. Injectivity on I₁₁ puts that kernel in K₁₁. Equal dimensions give K₁₁=U₁⊗S.

Let V be the image of a:U₂→U₁, of dimension q per sheet. This map factors through top U₂ because U₁ is semisimple. Arrow commutators span the diagonal components of all commutators, by cutting longer words. Thus HH₀(D,K)=0 gives K₁₁=aK₂₁+K₁₂b. The first summand lies in the intersection of V⊗W₁ and U₁⊗S, which is V⊗S. As K₁₂ b has dimension at most 18, the dimension of (U₁/V)⊗S is at most 18. This reads 6(10−q)≤18, hence q≥7.

Every W arm is semisimple as an R-module, so F₂₁ is the sheetwise tensor (top U₂)⊗W₁. The image H in I₂₁ of its subspace (top U₂)⊗S has dimension at least 2·17·3−93=9. Every v in H kills a on the right, by the choice of S. Consequently v kills V=aU₂. Its products with U₁ belong to rad_R U₂, since each W₁U₁ return belongs to rad R (same-site radical returns are zero). There is therefore a linear evaluation map

    H → ⨁_y Hom_k((U₁/V)y, (rad_R U₂)y),     v ↦ (u ↦ vu).

The target has dimension 2(10−q)≤6, because rad_R U₂ has dimension one at each sheet. A nonzero v in its kernel kills both a and U₁. All radical arrows and paths from x₁ are generated by a modulo the ideal through e, whose row at x₁ factors through U₁. Hence v annihilates the radical on the right and supplies the missing x₁ to the right regular socle. A nonsemisimple algebra of finite global dimension cannot have all right simple labels in its right regular socle. This contradiction excludes the profile for all such multiplication laws.
