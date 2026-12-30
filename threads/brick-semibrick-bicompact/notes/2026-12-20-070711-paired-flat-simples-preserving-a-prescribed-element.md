# Paired flat simples preserving a prescribed element

Date: 2026-12-20T07:07:11+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New proof at the 2026-12-19 Démonet campaign. Uses
Claims 95, 97 and 121 and the idempotent compression construction
of 2026-12-12-161135. No independent audit.

Let F be the simple target and M an arbitrary nonzero left F-module.
Take 0≠m∈M. Given any sequence of negative labels of unbounded
length, there exist flat simple modules H on the right and G on the
left with marked vectors h,g such that

    H⊗_F G = k(h⊗g) ≅ k,               h⊗m ≠ 0 in H⊗_F M.

Here G is the union of a nested subsequence of the prescribed
labels. There is a dual statement on interchanging the sides.

## Construction

Carry out the paired compression of 2026-12-12-161135 with idempotents
e shrinking from 1, keeping em≠0. At every step when we have a
proposed nonzero q≤e with qm=0, we can replace q by

    p = q + q t (e−q)

for t∈F chosen so that q t em≠0. Such t exists by simplicity and
em≠0. We have pm≠0, p≤e, p q=q and q p=p, and p is idempotent.
If qm≠0 simply take p=q.

The scalar compression of a single x∈F uses q with e x q=λq
for some λ∈k, as obtained there by taking a right kernel in eF
of e x e−λe. Then e x p=λp, so p x p=λp still holds. The left
label choice produces a copy in Fq containing q and Tq for any
prescribed finite-dimensional subspace T of F. Right multiplication
by p maps that copy isomorphically into Fp with image containing
p and Tp.

For simplicity on the right replace the right label choice by
the following step. Given a finite-dimensional E⊂eF, there is a
nonzero p≤e with pm≠0 for which every nonzero z∈E satisfies

    p z F = p F.

Take a finite stage A containing E and e, so late that each nonzero
z∈E acts on every simple right A-module with rank at least dim E.
This follows from the uniform fullness argument of 2026-12-12-161135
at a fixed earlier stage and growth of the minimum simple dimension.
Choose a primitive idempotent f≤e in A with fm≠0 by decomposing e.
Let S be the simple top of fA and v the image of f. In S e a generic
row w satisfies w z≠0 simultaneously for 0≠z∈E, by projective
incidence since z=e z. The units u of eAe act transitively on
the nonzero rows in S e, by passing to the semisimple quotient.
They form an irreducible open set. We may therefore take w=v u
also satisfying f u m≠0, another open condition holding at u=e.
Take p=u⁻¹ f u in eAe. The isomorphism pA→fA by multiplication
by u sends p z to f u z, which generates fA by its nonzero image
in the simple top. This proves the assertion, which persists on
shrinking further.

Apply the three steps repeatedly with finite spaces exhausting F
and containing all previously selected copies, using E=eT on the
right. For the resulting idempotents e_i form

    G = colim F e_i,       H = colim e_i F

by right and left projection respectively to the next idempotent.
The marked vectors come from 1. The original proof gives the
tensor calculation and the assertion on G, including simplicity.
Every nonzero member of H maps at some stage to a generator of the
right projective there by the preceding step, hence generates H.
Both modules are flat. The element h⊗m survives in the direct
limit of e_i M by the maintained condition.

## An obstruction to nonzero radicals

Suppose M is finitely presented and 0≠m∈rad M. Choose a finite
stage A containing coefficients of a finite presentation of M and
a representative of m. Let Z be the corresponding finite
A-presentation, with chosen representative m₀, so that M≅F⊗_A Z.
Every A-map Z→U for a sufficiently long negative label U kills m₀
because U embeds A-linearly in F by Claim 95. There are two
possibilities.

1. For arbitrarily long positive labels V some A-map Z→V has
   nonzero value at m₀.
2. For H as constructed, write J_N for the sum of the images of
   all right B-maps D V→H from the duals of positive labels V
   with |V|≥N. Then

    ⋂_N J_N = 0.

Indeed, suppose the first possibility fails. For all sufficiently
long positive V the class of d⊗m₀ in D V⊗_A Z is zero for every
d∈D V, by finite duality.
All right B-maps D V→H are A-linear by the dual stage sign test.
It follows that J_N⊗m maps to zero in H⊗_F M for sufficiently
large N, and in particular h∉J_N. The intersection of the J_N is
an F-submodule since each fixed stage acts on all sufficiently
long D V and the maps are linear over that stage. Simplicity of H
gives the assertion.

In the second case H cannot be a union of a nested sequence of duals of
positive labels. This differs from the conclusion about its partner
G and from the possible simultaneous label choices in Claim 97.
