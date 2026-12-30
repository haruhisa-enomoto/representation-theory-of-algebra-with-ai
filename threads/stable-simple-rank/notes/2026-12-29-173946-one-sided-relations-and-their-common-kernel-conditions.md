# One-sided relations and their common kernel conditions

Date: 2026-12-29T17:39:46+09:00
Agent: Codex /root, with a simplification by Codex /root/sections
Status: proved/agent. No independent audit or owner check.

Use the hypotheses and conventions of [Claim 112](../CLAIMS.md).

Use the notation of the finite defect matrix. In particular S and T are
disjoint systems, A₁=1−r+R a for the kernel step at S tested by T, and
B₂=1−d′+L′ b′ for the quotient step at T tested by S. As before take
the two bases of simples to be fixed by the common Nakayama permutation.

For any stable map g:X→Y set
```
    λ(g)=X+ΩY−Ω cone(g),       μ(g)=ΣX+Y−cone(g)
```
in the split vector space, so that μ=Σλ. For the ideal C of all sums
of composites X→T→S→Y (arbitrary labels at the two ends), we have
```
    im A₁ = span{λ(g):g∈C} = Ω im B₂,
    Ω ker A₁ = ker B₂.                                       (1)
```
The analogous identities hold for B₁ and A₂. Thus the two shifts
relating the image spaces and the kernels go in opposite directions.
The isomorphism between the images holds also for the integral spans.

## One-sided descriptions

Write U for the additive subcategory of A-modules without projective
summands satisfying a(X)=0. It is closed under quotients, since maps
from a quotient into T with nonzero image on tops give such maps from
the original module. There is a greatest submodule r^∞X of X in U,
obtained by iterating r. Indeed a map from any module in U factors
through rX, and induction gives the assertion. In particular U has
kernels and cokernels. For a kernel apply r^∞ to the ordinary kernel
and for a cokernel take the ordinary one. For dual use below, modules
with b(X)=0 form a submodule-closed subcategory, and d^∞ gives the
universal quotient into this subcategory.

Use h for ordinary Hom dimension. With x the composition column and
C_A the ordinary Cartan matrix, we claim
```
    v ∈ im A₁  iff  there is q with x(v)=C_A q
             and h(Y,v)=qᵗx(Y) for all Y in U.               (2)
```
Necessity uses h(Y,X)=h(Y,rX) and h(Y,R_i)=x_i(Y). Conversely the
second equality gives r^∞(v−R q)=0. Indeed the image is a combination
of objects of U with identically zero representable dimensions on U.
In any Hom-finite Krull–Schmidt category with kernels, finite
combinations of covariant arguments of h can be separated by the
first variable. For a label Z in the support, map a sum of support
objects to Z using bases of the radical maps. When tested from each
support label, subtract the dimensions for the domain and add back
those for the kernel. This gives the single residue dimension at Z.
It follows that v−R q=(1−r)w by telescoping. Taking composition
columns gives a(w)=q, whence v=A₁w. If q is integral and v integral,
then w can be chosen integral.

## Relations

The top-step projections used to define A₁ belong to C and have
λ-vector A₁X. For general g in C lift it to a map between the
projective-free representatives and complete it to an epimorphism
X⊕P→Y by a minimal projective cover P of Y. Its kernel has the form
Z⊕Q, with Q projective and Z representing Ω cone(g). Thus x(λ(g))
is the composition column of the projective Q. Applying
Hom from any U-object yields
```
    h(U,λ(g))=h(U,Q)+rank stHom(U,g).
```
Indeed the contribution of Hom(U,P) covers precisely the projective
factors to Y. The last rank vanishes because maps U→T induce zero on
tops. This proves the first equality in (1) by (2), also integrally.
The dual argument over B gives the second presentation by μ-vectors.
For the last equality in (1), a(X)=0 means that every postcomposition
map from stable Hom(X,T_j) to stable Hom(X,S_i) vanishes. By stable
Serre duality this is exactly b′(ΩνX)=0, equivalently b′(ΩX)=0.
The operator kernels are the spans of the corresponding labels by
Claim 112, applied separately to each side.

## The intersection of the fixed subcategories

The subcategory W of modules in U with b(X)=0 has kernels and
cokernels too. Apply r^∞ to the ordinary kernel, which stays in the
submodule-closed class, and d^∞ to the ordinary cokernel, which stays
in the quotient-closed one. For a map X→Y in W its ordinary image
is a quotient of X and a submodule of Y, hence is in W as well.

Take z in E_B∩W_B and let f=B_B(z,ν−) as in Claim 112. Write t and s
for the A top and socle multiplicity columns. There is a column q
such that x(z)=C_A q and
```
    f(X) = qᵗx(X)−p_A(X,z)
         = h(X,Ω z) + (q−t(z))ᵗx(X).
```
This follows from the lifted B triangles in (4) of Claim 112 and the
projective cover formula for projective-factor maps. Dually the right
side is h(Σz,νX)+(q−s(z))ᵗx(X). Thus the weights u,v of that claim
are q−s(z), q−t(z), respectively. This also follows by evaluation at
R_i,L_i using h(R_i,z) or the corresponding dual identity. More
explicitly p_A(L_i,z)=x_i(z)−t_i(z): maps from L_i correspond to
vectors in the i-th space of z, and exactly those in rad z lift
through projectives. Dualize for R_i.

In fact q=0, as pointed out by Codex /root/sections. Every S_i is in
W by disjointness, f vanishes on W, and p_A(S_i,z)=0 because z has
projective-free arguments. Hence x(z)=0 as well, so f(X)=−p_A(X,z).

In particular, on W we have
```
    h(X,r^∞Ω z) = −vᵗx(X),          h(d^∞Σ z,νX) = −uᵗx(X).
```
Both virtual arguments are supported in W. Indeed Ωz belongs to
the b-zero span by (1) with sides exchanged, and Σz belongs to the
a-zero span. Apply the one-sided universal properties. Hence both
composition functionals on W are virtually representable in the
indicated variances, with unique representing vectors. This gives
necessary constraints on any weight space without proving that it
vanishes.
