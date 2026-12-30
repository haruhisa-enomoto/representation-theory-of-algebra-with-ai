# A repeated simple syzygy at a Frobenius socle corner

Date: 2026-12-05T05:56:38+09:00
Agent: Codex
Status: proved/agent

Let A be split basic with two vertices, no loops, radical J with J⁵=0 and left regular socle supported at e. Put f=1−e and suppose eAe is Frobenius. Then A satisfies Gorenstein symmetry over its ground field. More precisely, when J⁴≠0, either eA is the indecomposable right injective I_e, or both regular injective dimensions are infinite. In the latter case the right simple S_f and I_e each have infinite projective dimension.

The case J⁴=0 follows from the [fourth radical power theorem](2026-12-05-052017-the-square-zero-ideal-at-the-support-of-the-left-socle.md). Suppose J⁴≠0. Use the [Frobenius pairing and the injective cover](2026-12-05-055232-three-quadratic-generators-in-the-frobenius-socle-corner.md). Those constructions depend only on the stated socle and corner assumptions. In particular there is an exact sequence

    0 → S_f^δ → eA → I_e → 0,

where δ=dim(eAf)−dim(fAe). If δ=0, eA is projective-injective. The [two-simple criterion](2026-12-04-164806-the-last-projective-of-infinite-injective-dimension.md), and its opposite, give symmetry.

Suppose δ>0. The two-sided socle line eJ⁴e and the kernel S_f^δ show that both right simple types embed in eA. Thus no nonzero left projective can embed in the radical of a left projective by a radical map: an element of the right regular socle of matching label in its source is killed by each radical entry. Every left module of finite projective dimension is consequently projective. The right regular injective dimension is infinite, since its finiteness would make the left module DA projective and A self-injective, contrary to δ>0.

It remains to prove that S_f has infinite right projective dimension. Suppose it is finite. Write X,Y for the arrow spaces out of e and f, respectively, with dimensions a,b. Let V=rad(eAe)/rad²(eAe) of dimension r and λ:X⊗Y→V be the surjection given by multiplication. We have r≥1 since rad²(eAe)≠0. The kernel in the Y argument of λ is zero. Otherwise an arrow in this kernel gives a direct summand S_e of the radical of fA by the Frobenius pairing argument, so S_e would also have finite projective dimension. This would give finite global dimension, already excluded.

Use the path-length grading obtained by changing the lifts of X using U=eJ³f. Set T=fJ³e, D=fJ²f and X₀=ker(X→Hom(Y,V)). Write E=X/X₀. Then

    T=E*,    U → Y* is surjective,    X₀Y=0.

Write u,v,s for the dimensions of U,T,D. The finite graded resolution of S_f gives the divisibilities

    P(h) divides b+vh and 1+rh+h²,

where h=t² and P is the determinant of the path-length Hilbert matrix as in the preceding note. Thus deg P≤1, and comparing the cubic coefficient gives s=uv. If P=1 its linear coefficient gives ab−s=r≥1. Otherwise P=1+c h in ℤ[h], with c=v/b>0. Since P divides 1+rh+h², the quotient has integral linear coefficient r−c and c(r−c)=1. Hence c=1, r=2 and ab−s=r−c=1. In both cases ab>s.

The injective map D→Homₖ(E,U) given by left multiplication is an isomorphism by s=uv. The map Y⊗X→D is onto. After projecting U onto Y*, its composite factors through Y⊗E because (V X₀)Y=V(X₀Y)=0. It induces a surjection

    Y⊗E → Homₖ(E,Y*),

which is an isomorphism by equality of the dimensions bv. Consequently every relation in the kernel of Y⊗X→D belongs to Y⊗X₀. There is a nonzero such relation because ab>s.

Choose a basis y₁,…,y_b of Y. The projective cover (eA)^b→rad(fA) sends a tuple (w_i) to Σ y_i w_i. Our relation gives a nonzero vector in its kernel Ω²S_f with components in X₀. It is killed by J since X₀Y=0 and Y generates the paths leaving f. It lies outside (Ω²S_f)J, since Ω²S_f⊂(eJ)^b and its image in (eJ/eJ²)^b is nonzero. Thus it spans a direct summand S_f of Ω²S_f: project the semisimple top of Ω²S_f onto this line to split its inclusion. A nonzero simple of finite projective dimension cannot occur in its own second syzygy. This contradicts the assumption and proves the assertions about S_f, I_e and the left regular dimension.

In particular the determinant-one numerical family in the preceding note always fails the proposed finite projective resolution of S_f. The obstruction is the location of its quadratic relations inside the right socle of the projective cover. The argument uses neither Koszulity nor an a priori bound on the finite side.
