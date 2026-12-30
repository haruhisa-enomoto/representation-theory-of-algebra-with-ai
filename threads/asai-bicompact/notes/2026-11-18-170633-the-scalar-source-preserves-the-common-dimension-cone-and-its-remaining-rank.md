# The scalar source preserves the common dimension cone and its remaining rank

Date: 2026-11-18T17:06:33+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let D be a finite-dimensional k-algebra with complementary idempotents u,v and an element h∈uDv. Write N₀=Dₖ(uD/hD), where Dₖ denotes field dual, and choose a finite old module M₀ with vM₀≠0. Adjoin a scalar source with coefficient Dv. Modules over the enlarged algebra are triples (U,X,p:U→vX). In the [scalar-source construction](2026-11-18-165147-two-bricks-of-homological-dimension-one-on-each-side-test-unrestricted-asai.md#encoding-the-torsion-free-generator-by-two-bricks), the incoming module is M=(vM₀,M₀,id) and the two outgoing modules are Nᵥ and Nᵤ defined below. Let N contain any positive number of copies of each of those two modules.

Use the [quotient and submodule dimension cones](2026-11-18-170516-bounded-projective-maps-for-dimension-separators-give-uniform-finite-detection.md#integral-separating-weights-and-their-maps) C_M,C_N and their joint cone J of weak separating weights. Write r for the number of ordinary simple positions and s for dim span J. The projective evaluation vector of a new module has the form (a,z), with a=dim U and z the old evaluation vector. For w=[Dv] one has w·z=dim vX.

**Theorem.** The common cone C_M∩C_N of the new tests is the graph z↦(w·z,z) over the common cone C_{M₀}∩C_{N₀} of the old tests. The projection (c,γ)↦γ+cw maps the new weak separating weights onto all the old weak separating weights. Its kernel within the new cone is the nonnegative ray through (1,−w). Consequently both r and s increase by precisely one. The same conclusions in dual coordinates hold for the scalar-sink construction. Neither statement requires that the old two tests already generate a torsion pair.

## The quotient cone and the equality face for submodules

Every quotient of (vM₀,M₀,id) has old part an old quotient X of M₀ and has a surjective attachment. Conversely the identity attachment on any such X is a quotient by exactness of evaluation at v. The source simple is also a quotient since vM₀≠0. It follows that the complete incoming cone is

    C_M = {(a,z) : z∈C_{M₀}, a≥w·z}.

For z₀=v or u let I_{z₀}=Dₖ(z₀D), and use x=v or h respectively. The outgoing module N_{z₀} is the submodule of the identity attachment on I_{z₀} whose old part is all of I_{z₀} and whose source is the kernel of evaluation ℓ_x:vI_{z₀}→k at x. In particular every submodule of N has an injective attachment, giving a≤w·z throughout C_N.

An old submodule Y⊆I_{z₀} has its identity attachment inside N_{z₀} precisely when ℓ_x(vY)=0. This is equivalent to every y∈Y vanishing on xD. Indeed the left action on I_{z₀} has (t y)(x)=y(xt), and vt y belongs to vY. For x=v the right ideal vD is the entire argument of I_v, so Y=0. For x=h the condition says exactly that Y is an old submodule of Dₖ(uD/hD)=N₀. On a direct sum a submodule is filtered by submodules of the individual summands. Equality a=w·z forces equality at each stage since w·z−a is always nonnegative. The same holds for nonnegative real combinations defining the cone. Hence

    C_N ∩ {a=w·z} = {(w·z,z) : z∈C_{N₀}}.

Together with the quotient formula this proves the assertion about the common cone.

## All lifts of a separating weight

Let θ be an old weight. The new weight (c,θ−cw) evaluates on (a,z) as θ·z+c(a−w·z). For a new separating weight the source-simple quotient forces c≥0. The identity attachments on the old quotient and submodule faces force θ to separate the old tests. Conversely such an old θ and any c≥0 give the correct sign on the whole new quotient cone and on the equality face of the new submodule cone. On every individual submodule vector off that face the remaining inequality is exactly

    c ≥ θ·z / (w·z−a).

There are just finitely many dimension vectors and each denominator is positive. Thus every old separator lifts, with c ranging through the ray above the maximum of these numbers and zero. For an integral θ one may take c=‖θ‖∞ max(dim Iᵥ,dim Iᵤ), independently of repetitions in N. In fact it suffices to check submodules of the two individual summands by their filtrations. Their positive denominators are integers and Σᵢzᵢ≤dim Y for any old part Y, since the direct sum of the distinct indecomposable projectives is a summand of D. Taking θ=0 identifies the kernel ray, and the linear span therefore has dimension s_old+1.

## The single negative index unit

Both scalar steps in the [single-unit reduction](2026-11-18-165920-one-negative-index-unit-at-a-simple-injective-source-tests-unrestricted-asai.md) meet the nonzero-evaluation hypothesis. For the first use the dual formula at the scalar sink and eY′≠0. For the second use vM′≠0. The intermediate Morita equivalences preserve every projective evaluation under the corresponding indecomposable projectives. Consequently both scalar vertices together increase r and s by two and preserve the difference r−s. If the initial pair admits only the zero weak separator, the framed pair has exactly two independent separating directions, irrespective of the chosen index surplus b.

At the final source the index sum κ has coordinates (−1,g_D(M′)+[Du]). On the graph over old dimensions it evaluates exactly as g_D(M′)+[Du]−[Dv]. Here Dv corresponds to the original second copresentation term enlarged by the regular summand at that Morita step. Thus evaluation subtracts the full source coefficient even when every displayed old coordinate of κ is large and positive. The uniform finite-witness theorem for r−s≤1 and the single-unit equivalence measure genuinely different conditions. A failed old pair would retain its residual dimension r−s≥2 throughout these scalar constructions.
