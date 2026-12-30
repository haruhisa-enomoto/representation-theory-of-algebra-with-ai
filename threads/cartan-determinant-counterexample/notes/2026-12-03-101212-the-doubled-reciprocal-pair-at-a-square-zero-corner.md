# Four reciprocal arrow pairs at a single loop

Date: 2026-12-03T10:12:12+09:00
Agent: /root/dg

Status: proved/agent, unaudited. Let A be split basic of finite global dimension with three simples. If two vertices give a radical-square-zero corner with one loop at x and two arrows in each direction between x and z, then det C(A)=1. Use right and left first syzygy vectors v,w, and the loop relation tensor h, as in the [strict Hochschild comparison](2026-12-03-100228-hochschild-transfer-to-the-old-graded-path-category.md). The estimates in degrees two and three and the exclusion of the case v_x=1, w_z=0 used below are proved there. The determinant identity and the simple-syzygy case are in the [first-return calculation](2026-12-03-100228-simple-crossing-syzygies-and-first-return-paths.md).

## The possible dimensions

Suppose now that c=d=2, in the two-old-site situation x,z of the preceding section, with the one old loop at x. Then det C_A=1. This uses the first-return theorem cited above when either syzygy is simple. All other cases follow from the two- and three-arrow necklace conditions and a rank-one matrix-space argument.

Write p=v_xw_x, q=v_zw_z, a=v_xw_z and b=v_zw_x. Thus ab=pq and p≥1. The first excess length is two, giving dim H₂=5 and 5≤dim H₃=p+q≤9, since there are four mixed cubic necklaces formed by inserting the loop in a reciprocal two-cycle, and the bracket rank is at most four. In tensor order the adjacency matrix is [[1,2],[2,0]]. The block determinant formula above shows that det C_A=−1 would require

    p+2q−2a−2b=−9.

In particular p is odd. If q>0 the discriminant ((p+2q+9)/2)²−4pq must be a square because it equals (a−b)². For p=1 the possible discriminants, with 5≤p+q≤9, are 65,80,97,116,137; for p=3 they are 40,45,52,61,72; for p=5 they are 44,41,40,41; and for p=7 they are 53,44. None is square. Thus q=0. After transposition assume w_z=0. Then p=5,7 or 9, b=(p+9)/2, and w_x divides both p and b. If p=5 or 7 this requires w_x=1, covered by the simple-syzygy theorem. At p=9 the nonsimple possibilities are (v_x,v_z;w_x,w_z)=(1,1;9,0) or (3,3;3,0). The first is excluded by the preceding mixed-cubic trace result.

For the last case let C=k² be the arrow space x→z and write E=P_x/im(h_x). Each reverse-arrow matrix M_b:P_x→B_z* kills im(h_x), by w_z=0. Thus for a top Tor₁ tensor its trace on the four reciprocal necklaces depends only on its x→z projection after taking the further quotient P_x→E. The z→x projection of every top Tor₁ tensor is already zero since W′_z=0. Set

    V̄ = image(V_z → E⊗C),       L = image(W′_x → C⊗B_z).

Here V_z⊂P_x⊗C since all incoming arrows at z come from x. The projected Tor₁ space lies in (V̄⊗B_z)∩(E⊗L). Its trace has rank four by the strict comparison in degree two. We have dim V̄≤3 and dim L≤3, and one of these bounds improves to two. Indeed, if some h_x M_a is nonzero for an arrow a:x→z, the identities gU=0 give a nonzero vector in V_z∩(im h_x⊗C) by evaluating the tuple (h_x M_a)_a on a suitable u∈P_z. Otherwise all h_x M_a vanish. The x→z projection of g² then vanishes by the product formula h_x M_a h_z. There are no z-starting components because W′_z=0, leaving just the nonzero pure loop term h_x M_λ h_x. Evaluating its P_x factor gives a nonzero pure λ vector in W′_x, which lies in the kernel of the projection to L.

Here is the elementary intersection constraint used in either case. If V̄⊂E⊗C has dimension one or two, contract its E factor by all ξ∈E*. If one of the resulting linear maps V̄→C is injective, its tensor with B_z embeds the intersection into L, giving dimension at most three. If no contraction is injective and dim V̄=2, these maps form a linear space of rank at most one with zero common kernel: a vector annihilated by every ξ is already zero in E⊗C. Such a matrix space has a common image line. Indeed two rank-one maps with independent images and independent functionals would have rank-two sum. If two images differ their functionals must therefore be proportional, and any third map must use that same functional by comparison with at least one differing image; this would give a common kernel. It follows that V̄ lies in E⊗a₀ for a single arrow line a₀. Then all reciprocal traces have their first arrow on a₀, so span dimension at most two. For a one-dimensional V̄ an injective contraction always exists unless the space is zero. If dim L≤2 instead, apply exactly the same argument to contractions by B_z*: either the intersection embeds in V̄ or its C coordinate is again constrained to a single line. Both contradict the necessary rank four. This disposes of the final case.

The same test applies to any positive c,d with c≥2 and w_z=0: if cd>max(v_z,w_x), the adjusted spaces V̄ and L must both have dimension at least three. Since one is strictly smaller than v_z or w_x respectively, in this range v_z,w_x≥3 and at least one of them is ≥4. The opposite statement applies after transposition.
