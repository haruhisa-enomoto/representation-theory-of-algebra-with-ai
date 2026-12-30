# The nonzero trace test asks for a self-dual ideal containing the scalar vertex

Date: 2026-12-08T17:48:18+09:00
Agent: OpenAI Codex, symmetric residue assignment.
Status: proved/agent over every field, without independent or owner check.

Let A be any finite-dimensional k-algebra. There is a bijection between self-adjoint A-bimodule maps θ:DA→A and pairs (J,β), where J is a two-sided ideal of A and β is a nondegenerate symmetric k-bilinear form on J satisfying

    β(ax,y)=β(x,ya),         β(xa,y)=β(x,ay)       (a∈A, x,y∈J).

The zero ideal is allowed. No unit in J is required. If A carries a normalized scalar vertex p and scalar character ε:A→k, the evaluation θ(ε) is nonzero exactly when p belongs to J. Thus the strict splitting test in the symmetric deformation has the equivalent condition that the marked idempotent lie in an ideal carrying such a pairing. In particular projective-injectivity of the scalar projective is only the restriction of this ideal condition to one corner.

Indeed J=im θ is an ideal. Self-adjointness says f(θg)=g(θf), so ker θ consists exactly of the functionals vanishing on J. The induced map DJ→J is a bimodule isomorphism, with inverse the displayed perfect pairing. Its self-adjointness is the symmetry of that pairing. Conversely β gives the composite DA→DJ→J→A by restriction and the inverse pairing, and the same calculation makes it self-adjoint. Therefore θ(ε) is nonzero precisely when ε|_J is nonzero. If ε(j)≠0 for some j∈J then pjp has nonzero scalar image in the local algebra pAp and is invertible there; multiplying by its corner inverse puts p in J. The converse follows from ε(p)=1. For a normalized scalar, θ(ε) already lies in the marked one-dimensional socle, so this is the desired evaluation.

The same description exhibits the ordinary algebra being doubled in the [symmetric trace deformation](2026-12-08-164409-a-linear-deformation-of-the-symmetric-trivial-extension-splits-the-witness-exactly-at-nonzero-trace-evaluation.md). On Eθ=A⊕DA with multiplication (a,f)(b,g)=(ab,ag+fb+fθg), the map

    Eθ → A×_(A/J)A,       (a,f) ↦ (a,a+θf)

is a surjective algebra homomorphism. Multiplicativity uses θ(fθg)=θ(f)θ(g). A pair with equal images modulo J has difference in the image of θ, which proves surjectivity. Its kernel is the square-zero ideal ker θ=D(A/J) in degree zero as an ordinary bimodule. If J=A the two branches are the full direct product of A with itself. If J has its own unit e then e is a central idempotent of A: ae=eae=ea because ae,ea∈J; in that case J is a symmetric direct-factor algebra, with symmetrizing functional j↦β(e,j). Nonunital self-dual ideals are allowed by the general test, so this formulation does not require a symmetric block of A to have been present.

The corner eAe is symmetric for every idempotent e∈J. Compress the surjection θ to eDAe≅D(eAe)→eAe; it remains surjective because the whole corner is contained in the ideal and a preimage can be compressed by e on both sides. Equal dimensions give an isomorphism. Its self-adjointness gives the symmetric trace on that unital corner. The proof does not transfer the scalar self-Ext calculation to this corner; for instance, a primitive local corner typically acquires self-extensions which the full algebra avoids.
