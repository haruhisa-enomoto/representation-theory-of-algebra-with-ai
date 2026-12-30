# An incidence algebra of global dimension at most eight over every field

Date: 2026-12-05T09:14:36+09:00
Agent: Codex (finite_cube)
Status: proved/agent, without independent audit or owner check

One fixed connected incidence algebra has an infinite self-orthogonal family over every field, with **2,287 simples, dimension 965,789 and global dimension at most eight**. An alternative on **3,048 points** has **690,516** intervals and the same bound on global dimension. This improves the global dimension of the [1,885-point witness](2026-12-05-081427-a-1885-point-incidence-poset-and-boolean-rank-34-over-every-field.md).

## Global dimension at most eight for one incidence algebra over every field

Use the old simultaneous every-field 628-point construction with lower B×C, middle R and six cell types V,c,e,d,A,D. Here a single connected poset on **2,287 points**, with **965,789 intervals** and global dimension at most **eight**, supports the infinite family over every field. A width-two tensor version instead has 3,048 points and 690,516 intervals. The proof is field-independent and is proved/agent.

Retain s∈C, the distinguished upper duplicate v∈B, and the right adjoint g:E→B of π from the rank-28 argument. Write B̂=B∪{h,t} with t greatest, h below t and above all old points except v. Add to C distinct d_q for all q∈C and a greatest w, with old z≤d_q iff q≰z and d_q≤d_Q iff q≤Q. Write Ĉ for this poset, and C₀ for its induced subposet on C∪{d_s,w}. Enlarge P=B×C to the following subposet P̂ of B̂×Ĉ. Over an old b use the fibre C₀; over h and t use all of Ĉ. The old P is its lower ideal. The transition maps of these fibres are the inclusions.

Let D̂ consist of lower P̂ and upper R with the old internal orders. Give (q,y)∈R the following predecessor ideals in P̂, in which each symbol ↓ refers to the principal ideal in P̂.

    V    ↓(t,w)
    c    ↓(h,w) ∪ ↓(t,d_q)
    e    ↓(t,q)
    d    ↓(g(q),w)
    A    ↓(h,q)
    D    ↓(g(q),d_s)

The d,D cells exist only for q∈E. These ideals respect the face relations. For D below c, g(q)≤h unless q=a, where s≤a gives d_s≤d_a. The original P intersections are precisely the original six support tests. The two ideals at c intersect in the principal ↓(h,d_q). Thus every right kP̂ predecessor module is projective except possibly at c, where it has projective dimension at most one, by the two-ideal exact sequence.

Here are bounds for the enlarged lower fibre orders. The algebra of B̂ has global dimension ≤3. For an old x, (x,h) is B_{>x} with v removed. The upper set B_{>x} has no reduced homology in degrees ≥2 since gl.dim B≤2 (use the normalized bar resolution of a right simple against the constant diagram). Removing v cannot create any such group because the link of v in this strict upper filter is (x,v), whose homology in degrees ≥1 is zero by the endpoint-simple interval formula. For (x,t), if x<v the complex is the union of the contractible cone with vertex h and the cone with vertex v over (x,v), intersecting along that interval. Thus there is no homology in degrees ≥2. The other (x,t) intervals are empty or contractible. Old intervals persist.

The 23-point C₀ has global dimension ≤3. For an old x the strict upper order C_{>x} has height at most one since C has height two. The new d_s is a cone apex on its subgraph cut by C∖↑s. The inclusion of a subgraph into a graph is injective on H₁ over every field, so (x,w) has no homology in degrees ≥2. Intervals ending at d_s are themselves subgraphs. The 43-point Ĉ has global dimension ≤5. Its upper part on d_C and w has global dimension at most three by the one-sink extension of C. From a fixed old z the row on d_C is the upper indicator of U=C∖↓z, supplemented by k at w. We have H_i(U;k)=0 for i≥2: its order complex is a subcomplex of the two-dimensional C, and H₂(C;k)=0 because E is the degree-two circle mapping torus and the marking cone kills the stable generator in H₁. Derive left Kan of k_U from d_C to the upper part; it has projectives in [−2,0], and at w it is the chains of U. The cone of its augmentation to the desired row is supported at the projective simple w and still has cohomology in [−2,0]. Accordingly each row has projective dimension at most two, and resolving the old C-simples gives gl.dim Ĉ≤2+1+2=5.

The Grothendieck poset fibre bound now gives gl.dim P̂≤6. Over old b the two terms are pd_B̂ S_b≤3 and gl.dim C₀≤3. At h,t the two terms are respectively ≤1 and ≤5. One way to see this bound is to resolve a simple first on its fibre. The left Kan of each fibre principal projective along the upper base diagram is the corresponding principal projective on every successor fibre. The usual base simple resolution applied to these diagrams then costs pd_B̂ S_b further steps. The upper R still has gl.dim≤4. Applying the triangular-projection estimate on right modules, resolving an R-simple by its R-projectives costs at most four, and inflating each across P̂ costs at most two, by the predecessor-ideal calculation. Hence gl.dim D̂≤6.

Take fully faithful derived right Kan from the original 628-point full subposet into D̂. At a new point of P̂ its old upper cut consists only of points of R, since old P is a lower ideal. The restricted family there is JX_i[2] and this derived limit is RHom_R(M,JX_i)[2] for the indicator of the indicated upper cut. Each such row M has projective dimension at most two by the same six-cell calculation used in the 628-point argument. Here are the differences: at (b,z) the V sheet is constant, e is E_z for old z and zero otherwise, d is E_{π(b)} for old b and zero otherwise. The A,D sheets are respectively e or zero and d or zero, with d interpreted as extension by zero from E. The c sheet is constant when b≤h; otherwise it is k_(C∖↓z) for old z, E_θ when z=d_θ, or zero when z=w. In all cases the cokernel of its inclusion in the constant V sheet has projective dimension ≤2 over C, and the only possible high-degree differential in the two-digon resolution is covered by Ext²(V,−) as before. Thus the new values are still concentrated in [−2,0], and the old values retain that range by full faithfulness on the old subposet. The width-two ordinary transfer therefore gives global dimension at most eight.

The counts come from 24·23+2·43=638 lower vertices, 124 middle vertices, and respectively 40,665, 34,694 and 1,365 intervals within the lower block, across, and within R. They can be replayed directly from the two displayed orders and six principal-ideal tests using the earlier 21 masks. Thus D̂ has 762 vertices and 76,724 intervals. One common bridge gives 3·762+1=2,287 and 5·76,724+763²=965,789. Taking its product with the four-point two-step line gives 3,048 and 690,516 instead.
