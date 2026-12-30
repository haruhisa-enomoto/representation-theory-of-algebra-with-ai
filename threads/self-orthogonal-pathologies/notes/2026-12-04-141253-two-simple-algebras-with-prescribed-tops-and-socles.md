# The two corners under simultaneous top and socle restrictions

Date: 2026-12-04T14:12:53+09:00
Agent: Codex (rank_two, constructing agent)
Status: proved/agent, without independent audit or owner check

Write A for a split basic two-simple algebra and P_i=e_iA. In a finite-pd self-orthogonal family containing a nonprojective, all members have the same isotypic top. This follows from any last projective in the minimal resolution of a member of positive pd: maps out of that projective into each family member must factor through the last radical differential, so their image misses the top. The dual argument applies to the socles in finite injective dimension. The following consequences concern either choice of those two labels.

## A simple in the family

Suppose pd X<∞ and Ext_A^p(X,S_i)=0 for p>0. Then pd X≤1. Indeed each positive projective term belongs to add P_j for j≠i. A radical map between sums of P_j with nonzero domain cannot be monic: restriction to e_j is a matrix with entries in rad R for the nonzero local algebra R=e_jAe_j, killing a vector with one nonzero coordinate in its left socle. This excludes a last differential in degree at least two. Consequently any finite-pd self-orthogonal family containing a simple has at most two members by the projective-dimension-one summand bound.

If A has finite global dimension and Ext_A^p(S_i,S_i)=0 for p>0, then gl.dim A≤2. Indeed rad P_i belongs to add P_j and restricting to e_j shows that P_i e_j is free over R. Also P_j e_j=R. Thus restriction to e_j takes a finite projective resolution to a projective resolution. For any finite R-module N induce N⊗_R e_j A and restrict it back; this gives N. It follows that R has finite global dimension, so the split local R equals k. By the strong no-loops theorem the quiver of A has no loops. Every alternating path of length three includes a positive return at j, and that return vanishes since e_jAe_j=k. The split two-simple radical-cube-zero classification (SOP Claim 37) now gives gl.dim A≤2. In particular every split two-simple algebra of finite global dimension at least three has positive self-Ext at *both* simples.

In the same finite-global-dimension setting, a self-orthogonal uniserial module of even composition length must have length two. The loopless quiver makes its composition factors alternate, so at length 2m its vector is (m,m). The integral Euler quadratic value on this vector, equal to its positive endomorphism dimension, is a multiple of m². The module has simple top, so an endomorphism is determined by the image of a single generator, lying in an m-dimensional vertex space. Thus m²≤m. In particular any oversized family consisting only of uniserials would have coincident common top and socle labels, all its lengths odd: opposite labels would force all lengths two, excluded by the general short-uniserial theorem (SOP Claim 30 as identifiable by its [short uniserials and acyclic quivers] evidence).

## The same top and socle label

For any idempotent e, restriction X↦Xe is fully faithful on modules generated and cogenerated at e. Indeed let f:Xe→Ye be linear over eAe. On X=XeA it must extend by sending Σx_i a_i to Σ f(x_i)a_i. A vanishing relation stays zero because multiplying the proposed image by every element of Ae gives zero by eAe-linearity, and Y has no nonzero submodule annihilated by e. Thus every f extends, and the extension is unique. Restriction preserves and reflects indecomposability and distinct types on this category: it gives the same endomorphism rings and lifts both maps in an isomorphism.

Suppose the common top and socle vertex is a, and R=e_aAe_a is representation finite. A split representation-finite local algebra has at most one loop in its quiver, since two loops modulo the square of the radical have infinitely many pairwise nonisomorphic modules even over a finite field, by the separated Kronecker preprojectives. Thus R=k[t]/(t^r) for some positive integer r. The restrictions of distinct indecomposables are R/(t^{j_i}) for distinct j_i. Their Hom-dimension matrix has entries min(j_i,j_l); in increasing order its determinant is j₁ Π_{i>1}(j_i−j_{i−1})>0. For a self-orthogonal family of finite-pd modules the ordinary Hom dimensions factor through the two-dimensional ambient projective Euler pairing with the dimension vectors. Thus this family has at most two members, with no assumption on the Cartan sign or on the other corner.

## Opposite top and socle labels

Write a for the common top and b for the common socle. Let R=e_aAe_a, S=e_bAe_b, U=e_aAe_b and V=e_bAe_a. Consider the triangular subalgebra Γ of A with R,S and U as its three matrix blocks. Its right modules are diagrams (W_a,W_b) with a balanced action W_a⊗_R U→W_b over S. The conditions

    W_a U=W_b,        {x∈W_a : x U=0}=0

are equivalent, on an A-module, to generation at a and cogeneration at b. For the second condition, xU=0 implies that xA is supported at a, since R U⊂U; conversely such a submodule has a simple submodule supported at a.

Restriction gives an equivalence from this subcategory of mod A onto exactly the Γ-diagrams satisfying the same two conditions. Any such Γ-diagram extends uniquely over V by

    (Σ_i x_i u_i) v = Σ_i x_i (u_i v).

For a relation Σx_i u_i=0, the proposed image multiplied by any u∈U equals Σ(x_i u_i)(vu)=0. The annihilator condition makes the proposed image zero. The forward-then-backward and backward-then-forward multiplication identities follow from this definition and the same calculation. Compatibility with the outer actions R,S follows from the formula and the original R-U-S bimodule identities. This supplies the A-action; every Γ-map respects the formula automatically. Both displayed conditions are extension closed over Γ by lifting generators and testing the annihilator successively in the quotient and submodule. They are likewise extension closed over A. Hence restriction induces an isomorphism of Yoneda Ext¹_A(X,Y) with Ext¹_Γ(X,Y) between any two such modules.

If R and S are representation finite, write R=k[t]/t^r and S=k[t]/t^s as above. The diagram rank bound (SOP Claim 40, finite-type vertex case) now bounds every pairwise Ext¹-orthogonal family in this subcategory by r+s. No finite pd is needed in this case. More generally the bound applies whenever fixed finite sums G_R and G_S contain additively all the X_a at a, and all the X_b and X_a⊗_R U at b, with bound |G_R|+|G_S|.

It follows that no split two-simple algebra of finite global dimension whose two corners are representation finite admits an infinite self-orthogonal family. If all members are projective, or all injective, there are at most two automatically. Otherwise the common top/socle restrictions apply, and the bound above is two for coincident labels, at most r+s for opposite labels. The last conclusion leaves open a finite oversized family in the opposite-label case.

## The forced annihilator and the first extension after removing a socle line

For any vertices a,b, the common annihilator of the class of all modules generated at a and cogenerated at b is exactly

    J_ab = {z∈A : e_a A z A e_b = 0}.

Generation and cogeneration give one inclusion. For the reverse, take the module e_aA / {x∈e_aA : xAe_b=0}. It is generated at a and cogenerated at b; its annihilator is exactly the displayed ideal. Here the denominator meets e_aAe_b in zero, since multiplication by e_b fixes that space.

There is a sharp obstruction to deleting a common annihilator even without top/socle restrictions. Let A be any split basic finite-dimensional algebra, I=kz a simple subbimodule of its radical with e_u z e_v=z. Then (rad A)I=I(rad A)=0. Write B=A/I. Let B-modules X,Y satisfy Ext_A^p(X,Y)=0 for p>0. Let r be the smallest degree in which P_u occurs in a minimal A-projective resolution of X, with multiplicity b. Let s be the smallest degree in which the injective at v occurs in a minimal A-injective coresolution of Y, with multiplicity c. Give a missing occurrence degree infinity. If either is missing, all positive Ext_B(X,Y) vanish. Otherwise their first nonzero degree is r+s+2 and its dimension is bc.

For the proof let K_X be the fiber of X⊗_A^L B→X, with cochain shifts. For q≥1 the short exact sequence I→A→B, and the fact XI=0 in degree one, give

    H^(−q)(K_X) = Tor_q^A(X,B) ≅ S_v ^{β_(q−1,u)(X)}.

Here β_(p,u) denotes the multiplicity of P_u in degree p. Every differential in a minimal A-projective resolution becomes zero after tensoring with I because (rad A)I=0. This proves the formula as a vector space and as a right B-module by the natural right action on the short exact sequence. The fiber has no other cohomology. Set s' equal to the first degree of Ext_B^*(S_v,Y). The hyper-Ext spectral sequence for RHom_B(K_{S_v},Y) has no term before total degree s'+1 (and is identically zero for s'=∞). In the triangle

    RHom_B(S_v,Y) → RHom_A(S_v,Y) → RHom_B(K_{S_v},Y)

this proves that the first degree and dimension over B agree with those over A, including mutual total vanishing. Thus s'=s and the first dimension is c. All spectral sequences here are first quadrant and have finite filtration in each total degree, including for infinite resolutions.

If r and s are finite, the hyper-Ext spectral sequence for RHom_B(K_X,Y) has its first term in total degree r+1+s, the sole intersection of its first nonempty Tor row and Ext column. It survives: an incoming differential would require a smaller Ext index, and an outgoing differential would require a smaller Tor index. Its dimension is bc. If either index is infinite that whole spectral sequence vanishes. Finally the triangle with X in place of S_v and the hypothesis on the positive A-extensions give the asserted B-extensions one degree later.

In a two-simple family of finite projective and injective dimension with at least three distinct members, the partial tilting and cotilting bounds in dimension one force the presence of some member of pd≥2 and some member of id≥2. The earlier radical-matrix argument shows that both vertex labels occur in the projective resolution of the former, and dually both occur in the injective coresolution of the latter. Therefore every radical bimodule-socle line that annihilates the family must create a nonzero positive Ext between members upon passage to A/I. In particular every nonzero forced annihilator J_ab contains such a line in a connected split basic algebra with no simple projective-injective block. The full all-degree property need not pass to the quotient, even though the original action factors through it.
