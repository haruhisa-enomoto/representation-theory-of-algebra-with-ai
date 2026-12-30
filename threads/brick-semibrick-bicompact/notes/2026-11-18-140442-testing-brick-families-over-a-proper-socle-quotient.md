# Testing brick families over a proper socle quotient

Date: 2026-11-18T14:04:42+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be basic over an algebraically closed field. Fix a radical
two-sided socle element a∈eⱼAeᵢ spanning an ideal ka, and put B=A/ka.
For an ordinary A-brick X let x,p,q be the ordinary dimension, top and
socle multiplicity vectors. Put t=pᵢ, s=qⱼ, and r=rank(a on X).
Take the projective cover P₀↠X and injective envelope X↪N₀. Write
K₀ and C₀ for their kernel and cokernel, respectively. Both are
B-modules: K₀⊆(rad A)P₀, and aN₀⊆soc N₀⊆X.

Let u and v be integers with 0≤u≤t−r and 0≤v≤s−r. Choose a u-dimensional
subspace D of the kernel of aP₀→aX, and a subspace Z⊆aN₀ of codimension
v containing aX. These are submodules since aP₀ and aN₀ are isotypic
ordinary socle modules. Define

    K_D = K₀/D,                C_Z = {n∈N₀:an∈Z}/X.

With Cartan entries L_{jh}=dim eⱼAe_h, set

    ξ = qᵀ L p − (p+q)ᵀ x + 1.

**Theorem.** If for some choices one has

    dim Hom_B(K_D,C_Z) < ξ − u(s−r) − v(t−r) + uv,                  (1)

then A has infinitely many bricks of vector x. If X is θ-stable the
family can be chosen θ-stable. For each fixed u,v the minimum Hom on
the left is attained for generic D,Z in the two ordinary Grassmannians.
Thus the test asks for finitely many generic ranks over the one proper
quotient B, once a candidate X is specified.

## Projective and injective modules with the socle rank prescribed

The space aP₀ is Sⱼᵗ. One copy of Aeᵢ contributes ka and the other
projectives contribute zero. Dually aN₀=Sⱼˢ, the entire j-socle
of N₀. The quotient P'=P₀/D still surjects onto X with kernel K_D.
The submodule N'={n∈N₀:an∈Z} still contains X and its quotient of X
is C_Z. It is a submodule because right multiplication on the socle
line ka factors through the i-th simple character. When u=t−r and
v=s−r, both new modules have exactly the socle rank r of X.

The restriction Hom_A(P₀,N₀)→Homₖ(aP₀,aN₀) is onto. On each
projective at i one can prescribe the a-image of the chosen top
generator arbitrarily in aN₀. The maps factoring through P' and
landing in N' are precisely those for which this scalar matrix kills
D and takes values in Z. Compared with Hom(P₀,N₀), the dimension
loss is ts−(t−u)(s−v). Similarly the loss from Hom(P₀,X) to
Hom(P',X) is ur. The loss from Hom(X,N₀) to Hom(X,N') is rv,
since every map aX→aN₀ extends to X→N₀ by injectivity. Finally

    dim Hom(P₀,N₀)=qᵀ L p,    dim Hom(P₀,X)=pᵀx,
    dim Hom(X,N₀)=qᵀx.

The [fixed-image dimension test](2026-11-18-140330-a-kernel-and-cokernel-test-for-families-of-brick-images.md)
at P'↠X↪N' now gives exactly (1), since ordinary A-Hom on K_D,C_Z
is B-Hom. The choice u=v=0 recovers the ordinary projective and
injective test. At full removal its right side is ξ−(t−r)(s−r).

## The two ordinary Grassmannian tests

Regard each Hom_B(K_D,C_Z) as a subspace of the fixed space
L₀=Hom_B(K₀,C₀). It consists of f with f(D)=0 and image in C_Z.
The map C₀→aN₀/aX given on representatives by n↦an mod aX is
well-defined as a linear map; its domain quotient C₀ has trivial
a-action. The second condition thus asks for the image of f under
this fixed linear map to lie in Z/aX. These two tests vary regularly
as linear maps to the appropriate universal bundles over the two
Grassmannians. Their common kernel dimension is upper semicontinuous.
The product of the Grassmannians is irreducible, so its nonempty
open minimum suffices for the strict test.

In a least all-wide counterexample B is brick-finite and each large
brick is stable at some integral weight. All instances of (1) must
therefore fail. This makes the remaining numerical obstruction an
ordinary Hom space over the brick-finite quotient with explicit
kernel and image constraints. Brick-finiteness of B alone gives no
upper bound here that forces (1).
