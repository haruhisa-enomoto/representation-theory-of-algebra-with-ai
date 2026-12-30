# Two independent projective summands give a scalar eigenvalue witness in codimension two

Date: 2026-11-18T16:36:44+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let L be the old algebra of the [one-point coextension test](2026-11-18-161954-the-marked-projective-quotient-and-its-stabilizer-compute-the-lower-boundary.md#the-ordinary-modules-and-the-faithful-quotient), W its mixed right module, and Q=span(q,qj) with j²=0. The finite target is (S,A,d_N), and f_S:S→A sends u to d_N(q⊗u). Admissibility of a triple (Y,V,d) means f_Y:y↦d(q⊗y) is injective on ker(j|Y). Work geometrically. Put K=ker(j:L→L), with j acting by left multiplication, and G=W/qK as a right L-module. In a faithful failure q:K→W is injective, since q and qj separate all elements of L.

**Theorem.** Suppose q is injective on K. If orthogonal idempotents e₁,e₂ of L satisfy

    G e₁ ≠ 0,       G e₂ ≠ 0,       e₁ j e₂ = e₂ j e₁ = 0,

there is a finite witness for every finite admissible target. Its old module is L e₁⊕L e₂. In a faithful codimension-two failure G is thus supported on at most one central block. A failure on any finite product of old algebras transfers to one factor, preserving the two-dimensional mark bound. In particular every-field finite detection in codimension two is closed under finite products of geometric coefficient algebras. This includes products of split local factors each commutative or of Loewy length at most four.

## The two projective summands

Let S_i=e_i S and f=f_S. Define b_i:S_i→A by b_i(u)=f(j u). Its kernel is S_i∩ker j because j²=0 and f is injective on ker j. For w∈W e_i set a_w:S_i→A, u↦d_N(w⊗u). At w=q e_i the map a_w is injective on ker b_i, with image disjoint from im b_h for h≠i. Indeed both spaces are evaluated by f on ker j, and e_i j e_h=0 makes S_i∩j S_h=0. Equivalently the direct-sum map ker b_i⊕im b_h→A given by a_w on the first term and inclusion on the second is injective. This is an open condition on w. Since G e_i≠0, one can choose w_i in this open set with w_i∉qK e_i. Write a_i=a_(w_i).

Start with the direct sum of the two induced projectives, with old module L e₁⊕L e₂ and sink W e₁⊕W e₂. For a scalar t quotient the sink by the span of

    (w₁, qj e₂),                   (t qj e₁, w₂).

This plane is disjoint from qK e₁⊕qK e₂: the two w_i survive in their respective quotients, whereas qj e_i belongs to qK e_i. The marked q-evaluation on ker(j|L e₁⊕L e₂) is therefore injective. The quotient triple is admissible and nonzero.

A morphism from this triple to the target is uniquely determined by old vectors u_i∈S_i, one for each old generator e_i. To descend across the sink quotient they must satisfy

    a₁(u₁)+b₂(u₂)=0,                   t b₁(u₁)+a₂(u₂)=0.

Put B_i=a_i⁻¹(im b_h) for h≠i. The choice of w_i implies that b_i is injective on B_i. On the subspace b_i(B_i) the assignment b_i(u)↦a_i(u) is thus a well-defined linear map into im b_h. Extend it to a linear map T_hi:im b_i→im b_h. For a solution of the two equations, x_i=b_i(u_i) satisfy x₂=−T₂₁ x₁ and t x₁=−T₁₂ x₂. A nonzero solution requires x₁≠0 by the two injections on B_i. Thus t must be an eigenvalue of T₁₂T₂₁ on the finite space im b₁. Choosing any scalar outside this finite set gives the claimed witness. The argument includes zero image spaces. Finite scalar descent returns a finite witness over the original field when the data were taken to the algebraic closure.

## Removing the other central blocks

In any geometric faithful codimension-two failure the [stabilizer reduction](2026-11-18-162035-a-faithful-two-dimensional-mark-has-one-square-zero-operator-and-one-flag.md#the-square-zero-operator-in-codimension-two) supplies the displayed Q and q is injective on K. For any central product decomposition the cross products e_i j e_h vanish. Hence at most one factor has G e_i≠0.

Retract a witness along f_Y on ker j so its sink identifies with V=ker(j|Y) and f_Y is the identity there. The old space and that kernel split into Y_i=e_iY and V_i=ker(j|Y_i). On each factor where G e_i=0, every w∈W e_i is qk for some k∈K e_i. For y∈Y_i its evaluation is f_Y(k y)=k y∈V_i, since e_i is central and jk=0. The entire attachment on that factor therefore lands in its own V_i.

If the unique factor with G e_i≠0 has nonzero old component, project onto that factor and quotient the sink by the sum of the other V_h. This is a componentwise epimorphism of triples; the killed factors have their whole attachments in the deleted sink. The retained q-evaluation remains injective on its ker j, and the quotient still has no map to the full target by precomposition. If there is no such nonzero factor, all nonzero components have their attachments in their own V_i, so any nonzero projected summand suffices. A nonzero old component has nonzero ker j by nilpotence. The restricted target retains old component e_i S and the full finite sink A. A map from the supported triple to the original target is exactly a map to that restricted target. Conversely any finite witness there inflates to a finite witness in the original data. Thus a failure transfers to a single factor. A faithful quotient respects any given central product decomposition after dropping zero images, so the retained action can also be inflated to its original factor.

Combining this with [finite detection for one split local coefficient of Loewy length four](2026-11-18-163446-codimension-two-finite-detection-on-all-split-local-coefficients-of-loewy-length-four.md) and the [commutative case](2026-11-18-162806-codimension-two-finite-detection-for-all-commutative-coefficient-algebras.md) gives the stated product result. In a primitive orthogonal decomposition within one block, the same construction requires every two positions in the support of G to have a nonzero j component in at least one of the two intervening corners. This finer restriction uses no centrality.

## Canonical implications

A faithful codimension-two failure concentrates the right module W/q ker(j|L) on one block, and its primitive support there is constrained by the off-diagonal components of the single square-zero operator. Independent active positions already supply a finite projective old witness by an eigenvalue parameter.
