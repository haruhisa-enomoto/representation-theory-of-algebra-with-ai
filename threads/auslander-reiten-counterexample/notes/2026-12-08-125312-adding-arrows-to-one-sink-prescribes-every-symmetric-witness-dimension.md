# Adding arrows to one sink prescribes the dimension of the symmetric witness

Date: 2026-12-08T12:53:12+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent over every field, without independent or owner check.

Fix the [normalized augmented algebra A](2026-12-08-114503-quillens-universal-central-extension-of-the-augmentation-ideal-gives-the-counterexample.md) with scalar ε:A→k and augmentation socle kh. For each d≥2 there is a finite-dimensional symmetric algebra with an indecomposable, nonprojective, self-orthogonal d-dimensional module whose ordinary and stable endomorphism rings are both the dual numbers. Its entire marked stable category is the same in every dimension. For d=2 use the normalized trivial extension T(A). For d≥3 put l=d−2 and use the elementary ordinary triangular algebra

    P_l = [ A   k^l ] ,             E_l = T(P_l).
          [ 0     k ]

Here A acts on each new arrow on the left by ε. In quiver language we add one sink and l arrows from the scalar point, with all preceding augmentation-ideal paths on those arrows set to zero. The dimension of E_l is 2 dim A+2(d−1). The same construction over the fixed integral A uses only free direct summands and integer maps, so a single order and free rank-d module work in every characteristic for each chosen d.

## The module and its extensions

Let R be the Kronecker quiver algebra with l arrows a_i from s to v and augmentation at s. Then P_l=A×_k R by ordinary matrix multiplication. Put m=ker(R→k) and J=kh⊕m. Use the [homological quotient and its stable category](2026-12-08-125111-splitting-the-augmentation-filtration-gives-homological-quotients-of-symmetric-algebras.md)

    E_l → Q=R⋉Jᵛ,       (p,φ)↦(π(p),φ|_J).

The module is X=e_sQ inflated along it. It has basis e_s, hᵛ, a₁,…,a_l where hᵛ is the functional dual to the chosen generator of the socle line. The first vector is its top. Right multiplication on it by a_i gives the respective a_i, and the functional on h gives hᵛ. The other d−1 basis vectors lie in the radical of X and are killed by the radical of Q. In particular this is a module with two radical layers whose dimension is visible from the arrows alone. Both e_s R e_s and e_s J e_s are one-dimensional, so the corner e_s Q e_s, hence the ordinary endomorphism ring, is the dual numbers.

The regular Q has stable end ring k[δ]/δ² under the explicit map (r,ψ)↦ε(r)+ψ(h)δ. Its complementary idempotent e_v maps to zero. The corresponding summand e_vQ is therefore projective over E_l, since its identity factors through a projective. It follows that X is stably isomorphic to Q and nonprojective. Its stable end ring equals its ordinary two-dimensional end ring. Its positive self-Ext vanish since it is a summand of the regular module of a homological quotient. Symmetry gives vanishing in positive degrees into E_l. The same proof identifies its stable endomorphism dg algebra with k[δ]/δ²⊗Λ(u), |u|=−1.

More generally let R be finite-dimensional augmented and choose a primitive idempotent e of augmentation one. For Q as above, (1−e)Q is projective upstairs by the same factorization, so eQ carries the entire stable witness. The identity e_s J e_s=k in the quiver calculation is the special case eRe=k. Under this condition eQ has the dual numbers as its ordinary end ring and dimension dim eR+dim Re, since dim Je=dim Re. If this dimension d is greater than two, then e≠1, dim(eR+Re)=d−1, and 1−e is outside that sum. Thus dim R≥d. The stated l-arrow input has exactly d basis paths and realizes equality within this class of fiber-product constructions.
