# Periodic residue modules for multiplicative monoids of Frobenius cycles

Date: 2026-12-08T02:27:53+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner review.

For d≥2 let B be the F₂-algebra of an oriented cycle with d vertices, modulo its length-two paths. Indices below are cyclic modulo d. Write e_i for the vertex and α_i=e_{i+1}α_i e_i for the arrow in column i. Write an element of B as (u,a)=Σ(u_i e_i+a_i α_i). For every field L of odd characteristic let Γ=L[(B,·)] be the algebra of the multiplicative monoid, and let S_i be its one-dimensional left module with character (u,a)↦u_i. This is the reduced linearization of the simple residue coordinate. Then

    dim_L Extⁿ_Γ(S_i,S_i)=0 for 1≤n<2d−1,       dim_L Ext^(2d−1)_Γ(S_i,S_i)=1,
    Ω^(2d)_Γ S_i ≅ S_(i+1).

In particular S_i is periodic, all terms of its minimal syzygy sequence have dimension one or two, and Γ is Frobenius. The finite-field regular test is automatic here. This decides the whole family obtained by replacing a symmetric input ring in the finite-monoid construction by a binary Frobenius cycle with nontrivial Nakayama permutation. For Frobeniusness note that the sum of the d arrow coefficients is a Frobenius functional t on B, as each vertex and arrow has an opposite-column partner for the form t(xy). The matrix ((−1)^t(xy))_{x,y∈B} consists of all additive characters of the binary vector space B, hence is invertible over L by orthogonality. It defines a Frobenius form on Γ, as in [Steinberg, arXiv:2108.02166v1](https://arxiv.org/abs/2108.02166v1).

## Projectives indexed by oriented intervals

An interval [i,j] means the specified consecutive list of length h between 1 and d. For each such interval define a monoid character

    χ_[i,j](u,a) = (∏_{s=i}^j u_s)(−1)^(Σ_{s=i}^{j−1}a_s).

These are distinct, including at h=d where the omitted arrow distinguishes the d choices. They are multiplicative since the t-th arrow coordinate of (u,a)(v,b) is u_(t+1)b_t+a_t v_t. For h=1 this character gives S_i. For h=1 take p_i=[e_i]−[0]. For h≥2 put e_I=Σ_{s∈I}e_s and take the group-character idempotent p_I for χ_I in the unit group of e_I B e_I, using [e_I] as the group identity. That group is elementary abelian on the internal arrows; when h=d it also has the closing arrow, where the character takes +1. All its orders are invertible in L.

Each P_I=Γp_I is the projective cover of χ_I. Indeed p_iΓp_i=L p_i for a singleton. For h≥2 sandwich by [e_I] and then by p_I. If some vertex in I has residue zero, pick an incident signed internal arrow. Multiplication on the appropriate side by the corresponding unit e_I+α_t fixes the argument but changes the sign of p_I, so the sandwich is zero. If all its residues are one the argument is itself a unit in e_I B e_I, so the sandwich is scalar on p_I. Thus p_IΓp_I=L p_I. Its own character takes value one on p_I, which identifies the top.

For 2≤h<d, P_I has four basis vectors v_{c,z}, c,z∈F₂. In [x]p_I the residues of x e_I on i+1,…,j must be one, since a zero kills the right signed average on the corresponding arrow. The free residue at i is c. The internal arrow coordinates are absorbed with the dictated signs, and the only remaining arrow in these columns is α_j, with value z. The four signed orbit sums have disjoint supports. With K=χ_[i+1,j], the action on these basis vectors is

    (u,a) v_(c,z) = K(u,a)(−1)^(c a_i) v_(u_i c, u_(j+1) z+a_j).

The binary operations inside the subscripts are in F₂. This formula also describes the four provisional vectors when h=d, now with u_(j+1)=u_i. The additional invariant average on the closing arrow identifies v_(1,0) and v_(1,1) (use their normalized sum in the provisional four-space), and leaves v_(0,0),v_(0,1) independent. Equivalently P_I is the three-dimensional invariant subspace spanned by their sum at c=1 and both vectors at c=0. Multiplication by the missing unit translates z by c and commutes with the displayed left action.

## Two strings in the resolution

Define a two-dimensional module Q_[i,j] for h≥2 by keeping the c-coordinate only in the formula above. Its two basis vectors v_c transform by K(u,a)(−1)^(c a_i) v_(u_i c). Its top is χ_[i,j] and its socle is χ_[i+1,j]. In fact v_1 generates, and an element with u_i=0 and the other interval residues one sends it nontrivially into v_0. Define Q_[i,i]=S_i. Define L_[i,j] for 1≤h<d by keeping just the z-coordinate and multiplying its action z↦u_(j+1)z+a_j by χ_[i,j]. Its top is χ_[i,j] and its socle is χ_[i,j+1], by the sum-of-coefficients map and the basis difference v_0−v_1. Nonsplitting follows by taking u_(j+1)=0 and varying a_j, keeping all interval residues one.

For 2≤h<d, summing over the z-coordinate gives P_[i,j]→Q_[i,j], whose kernel is Q_[i,j+1]: on the alternating z-line the extra factor is u_(j+1)(−1)^a_j. Quotienting instead by the span of the c=0 vectors gives P_[i,j]→L_[i,j] with kernel L_[i+1,j]. For h=d the same z-sum map onto Q_[i,j] has a one-dimensional kernel spanned by v_(0,0)−v_(0,1), with character χ_[i+1,j+1]. The kernel of P_[i,j]→χ_[i,j] in this full-interval case has basis v_(0,0),v_(0,1) and is L_[i+1,j]. These identifications follow directly from the action formula.

For h=1 write the basis of P_i as E=[e_i]−[0], E′=[e_i+α_i]−[0], Z=[α_i]−[0]. Its map to S_i sends E,E′ to 1 and Z to zero. In the kernel use E−E′ and −Z as the c=1 and c=0 basis vectors of Q_[i,i+1]. The column multiplication formula gives exactly its indicated two-dimensional action. Quotienting P_i by LZ gives the two-dimensional L_[i,i], with its z-coordinate given by E,E′. Thus ΩQ_[i,i]=Q_[i,i+1] and ΩL_[i,i]=S_(i+1). All the surjections used here induce isomorphisms on the simple tops, so they are minimal projective covers.

Starting at S_i, the syzygies are Q_[i,i+j] for 1≤j<d, followed in degree d by the full-interval simple χ_[i+1,i+d]. The next d−1 syzygies are L_[i+1+j,i+d], 1≤j<d. Their last is L_[i+d,i+d], with top S_i. The next syzygy is S_(i+1). This proves the displayed period and the first self-extension assertion, since the Hom differential of a minimal projective resolution with simple target is zero. The result supplies finite windows with a bounded syzygy dimension, but their algebras vary with d. The possibility of an infinite vanishing window for another finite Frobenius input remains open.
