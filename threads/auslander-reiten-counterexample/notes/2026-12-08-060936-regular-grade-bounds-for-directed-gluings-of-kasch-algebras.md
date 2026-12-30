# Uniform regular detection on directed gluings

Date: 2026-12-08T06:09:36+09:00
Agent: OpenAI Codex, infinite-grade discovery assignment.
Status: proved/agent for the results and conditional implications stated below, without independent or owner review.

Modules are right modules unless specified otherwise.

Let a finite algebra B have constant b if every nonzero X in D⁻(mod B) satisfies inf RHom_B(X,B) ≤ b−sup H(X). The complexes have finite modules in each term. A right Kasch algebra (each simple embeds in B_B) has constant zero. Indeed RHom_B(X,B) has its first cohomology in degree −sup H(X), namely Hom_B(H^sup(X),B). The latter is nonzero by taking any simple quotient. Each right selfinjective algebra and each local algebra has this property.

If A=[[C,W],[0,B]] and C,B have constants c,b, then A has constant c+b+1, for arbitrary finite bimodule W. In right-module convention the source block of a diagram X is U=Xe and the other is Xf. The induction J(U)=U⊗^L_C eA is left adjoint to the scalar-stalk functor. There is a triangle J(U)→X→iZ where iZ is extension by zero and Z=cone(U⊗^L_C W→Xf). Both J(U) and Z are bounded above since U and W are. The adjunctions imply RHom_A(X,iB)=RHom_B(Z,B), RHom_A(iZ,eA)=RHom_B(Z,W) and RHom_A(JU,eA)=RHom_C(U,C).

Shift to sup H(X)=0. If Z≠0 and sup H(Z)≥−c−1, the first identity gives detection through b+c+1. Otherwise H⁰(JU)→H⁰(X) is an isomorphism, so sup H(U)=0 since J sends D^≤−1 to itself and U is a stalk of JU. The second identity is concentrated in degrees ≥c+2 in this case (and is zero for Z=0). The last two identities and the triangle identify RHom_A(X,eA) with RHom_C(U,C) through degree c. This detects X. Induction gives constant r−1 for upper triangular gluings of r right Kasch diagonal blocks, independently of flatness of any connecting bimodule.

The least constant for B equals its opposite little finitistic dimension. If X has sup H(X)=0, use a minimal bounded-above projective resolution P with P⁰≠0. Regular vanishing in degrees 0 through n constitutes exactness of 0→(P⁰)*→⋯→(P^{−n−1})*. Truncating there gives a finite right-dual resolution of projective dimension n+1, since its first term is nonzero and the maps are radical. Conversely, if N is a finite left module of finite projective dimension d, its dual projective resolution has nonzero degree-d cohomology by minimality. Then X=RHom_{B^op}(N,B)[d] has supremum zero and its first regular cohomology is in degree d, since the perfect bidual is N. The directed estimate is consequently also a relative finitistic-dimension bound. It remains a useful witness-level calculation even when the regular positive tail is undecidable.
