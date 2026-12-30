# A distinguished simple factor in a module over the positive wide category

Date: 2026-12-29T15:08:02+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the notation of [the two universal modules](2026-12-29-150802-two-universal-modules-and-the-extension-graph-of-the-positive-paths.md) under the
upper chain assumption. In W there is an indecomposable X with a
submodule L of simple top T_a and with

    R=rad_W L,       X/R=J/Iᵢ₋₁=:P⁻,       X/L=P.

Both R and P have full support on a tail. The socle of P⁻ is the
single T_a. Every W-submodule of X contains L or is contained in R.
In particular the first-extension graph of W is strongly connected.

In fact the actual W-submodules of X are determined by their
composition classes, hence form a finite distributive lattice.
The restrictions below on parts of this lattice use the ordinary
length |−| on the lower part and θ on the upper part.

## The two sides of the simple factor

For any r with Ext¹(T_r,I)≠0, pushout gives an injection

    Ext¹(T_r,I) → Ext¹(T_r,T_a)

along the positive projection I→T_a. Indeed the nonzero extension
has middle X_(r,1), in the chain at r. Every map from this middle
to T_a vanishes on I. For r≠a this follows by the separation of
the chains in the [interlaced intervals](2026-12-29-150802-two-interlaced-families-of-intervals-in-the-chain-case.md), and for r=a
by uniqueness of the projection. This proves injectivity.

The module P⁻ represents Ext¹(−,Iᵢ₋₁) on W by the same argument
as for P. Apply Hom(T_r,−) to the sequence for I with kernel Iᵢ₋₁.
The preceding injection gives

    Hom(T_r,P⁻) ≅ Hom(T_r,T_a).

Thus P⁻ has simple socle T_a. The pushout X=L⊕_I J is an extension
of P by L in W. Since L/R=T_a=I/Iᵢ₋₁ with the indicated maps, one has
X/R=P⁻ and L/R is its socle. A W-submodule of X not contained in
R must therefore intersect L in a submodule surjecting onto T_a.
It contains L since L has simple top. In a direct sum decomposition
one nonzero summand would contain L and each other summand would
lie in R, which proves indecomposability. The full-support quotient
and submodule with simple socle and top T_a give paths both ways
between a and each vertex of the extension graph.

## Submodules above R

Write Y⊆P⁻ for a W-submodule, and Z for its inverse image in J.
Then Hom(Z,J) is one-dimensional. Indeed in the tilt at e,
Iᵢ₋₁[1] has just one J[1] among its simple factors since
[Iᵢ₋₁]=[I]−[T_a], and Iᵢ₋₁⊆J. Thus the earlier inclusion spans
Hom(Iᵢ₋₁,J). The quotient Y is in W, so Hom(Y,J)=0. The
[unique inclusion theorem](2026-12-16-194102-the-cokernel-of-a-unique-inclusion-between-bricks.md)
applies to Iᵢ₋₁⊂J and the torsion class e. In particular these Y
are determined by class and Z is a brick.

Here Z∈e^⊥ as a submodule of J. The multiplicity of J[1] in
Z[1] is one by its class. Every nonzero module in e^⊥ has strictly
positive such multiplicity after shifting, since the other simple
classes in this tilt are ordinary. Thus Z cannot have both a
nonzero t-radical and a nonzero f-quotient, since both would
belong to e^⊥. In the f case it cannot have a nonzero proper
f-quotient either, for the same reason. Consequently

    θ[Y] < p(Iᵢ₋₁)    iff    Z∈f,

and then Z is a negative label among I_j, j≥i−1, since Z also
lies in gᵢ₋₁. Equality of weights is impossible. This part of
the submodule lattice is linearly ordered. Indeed I_j embeds in
I_k for j≤k, and both inclusions into J span their Hom spaces.

## Submodules below L

For Y⊆L in W take the inverse image V of Y[1] in I[1] in the
tilt at d, using the sequence with subobject B. Equivalently V
is determined by

    0 → V → I[1] → (L/Y)[1] → 0.

Here Hom(V,I[1]) is spanned by this inclusion. Indeed restriction
to B is injective since Hom(Y,I)=0 and B occurs precisely once
as a factor of I[1]. The ordinary cohomology of V consists of
the kernel K and cokernel D of I→L/Y in degrees −1 and 0.
Thus K∈f and D∈d. Each nonzero one would contribute at least
one occurrence of B. For K[1] this follows from Hom(T_r,K)=0
for all r, and for D it follows from its positive ordinary class.
Thus exactly one is nonzero.

If |Y|<|B| then V=D∈d. If |Y|>|B| then V=K[1] for a negative
label K. To see negativity apply the same multiplicity argument
to a hypothetical proper nonzero quotient of K in f and its
kernel. Moreover hom(K,I)=1 forces K to be long uniformly as
i increases, by [the uniform growth test](2026-12-29-135725-linear-growth-for-fixed-tests-in-the-tilted-heart.md).
Thus K belongs to 𝒦 and is one of the I_j, j≤i, on a tail.
There is no equality of lengths. The part with |Y|>|B| is
linearly ordered by composing embeddings of the I_j and using
hom(K,I)=1.

For two Y of equal class the V both have the same type, ordinary
or shifted, with equal ordinary classes after removing the common
shift. The oriented equal-class test in 𝒦 supplies a nonzero
map in both directions. Composing with the inclusions into I[1]
forces equality of the actual subobjects in the tilt and hence
of the Y. This uses no equal-class hypothesis on the whole tilt.

This proves uniqueness throughout X by the comparability with
R and L. Distributivity follows since a diamond in a finite-length
modular lattice of submodules would have distinct middle terms
of the same class, by the isomorphisms of their factors over
the lower term.
