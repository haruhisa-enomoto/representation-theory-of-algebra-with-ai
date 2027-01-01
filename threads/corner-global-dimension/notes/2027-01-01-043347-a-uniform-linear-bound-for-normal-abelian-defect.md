# A uniform linear bound for every block with normal abelian defect

Date: 2027-01-01T04:33:47+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let k be any field of characteristic p. Suppose a block B of kG
has a nontrivial normal abelian defect group P of rank r. For each
p-power q≥2 write r_q for the multiplicity of q among the elementary
divisors of P. Then

    rep.dim B ≤ ∑_{r_q>0} (r_q+b(q,r_q)) < 4r,

where

    b(q,h) = max { 2s+t : s,t≥0 integers, t≤h, qs+t≤(q−1)h }.

The same result holds if B is any block with abelian defect group
P that is derived equivalent over k to its Brauer correspondent in
the normalizer N_G(P). This last statement is conditional on the
specified equivalence. In particular the bound applies to any
group algebra with a normal abelian Sylow p-subgroup of rank r.
For that assertion one can apply the construction directly to the
whole algebra since the normal Sylow subgroup is the defect group
of every block, as also follows below.

The result uses neither a bound on the exponent of P nor a
monomiality condition on the action of its normalizer. We first
observe that the proof for elementary abelian groups gives
generators invariant under finite linear groups on spaces of
variables with a common higher truncation. We then justify the
choice of such spaces for a normal abelian defect group and
include scalar descent.

## A finite space of variables

Let F be a finite field of characteristic p inside a field K.
Take h variables with common exponent q=pᵃ and set

    S=K[x₁,…,xₕ]/(x₁ᑫ,…,xₕᑫ).

Use all weak flags U in the h-dimensional F-space spanned by the
variables. Take the distinct nonzero cyclic quotients of S by

    ∑_{j=1}^{(q−1)h+1} (Uⱼ)ʲ,

where U_{(q−1)h+1} is the full space and (Uⱼ) denotes the ideal
of linear forms from Uⱼ. Their sum M is a generator, and

    gl.dim End_S(M) ≤ h+b(q,h).                                  (1)

This is the [linear rank proof](2027-01-01-042111-a-linear-rank-bound-for-blocks-of-elementary-abelian-defect.md)
with q in place of p as truncation exponent and F in place of
the prime field as field of the subspaces. We spell out why these
changes are allowed.

* Every F-linear change of variables preserves S by the q-th
  power identity. Simultaneous coordinates for two flags therefore
  give exactly the same monomial computations, with individual
  cap q−1. In particular the socle is the last radical layer.
  Indeed in adapted coordinates, start with a permitted monomial
  and increase its exponents in flag order, subject to the caps
  on all prefixes, until no increase is possible. At the last
  tight prefix all later variables then have full exponents, so
  the degree is maximal by that prefix bound, with the empty
  prefix allowed. Multiplying a nonzero linear combination using
  any one of its monomials of least degree retains its nonzero
  contribution at that maximal degree. This proves the required
  last-layer property directly.
* The incidence contractions, expanded flag category, and
  homological comparison there use only finite flags of subspaces,
  the individual cap and the indicated simultaneous coordinates.
  Here the algebra is already graded, so (1) of that proof for
  socle maps follows directly without passing to an associated
  graded group algebra.
* In the relative bar calculation the one-variable resolutions
  alternate x and x^{q−1}, giving internal degree qa+ε at
  homological degree 2a+ε. The same estimate is therefore
  h−1+b(q,h) on the socle category. The comparison to the full
  endomorphism algebra by removing the last layers gives (1).

Each summand is cyclic with local endomorphism algebra and residue
field K. Finally the additive closure of M is invariant under all
semilinear permutations of the F-space of variables induced by
field automorphisms of K preserving F and linear coordinate changes
over F. Indeed these simply permute the defining flags.

## Reduction to an action of order prime to p

Write b for the block idempotent and C=C_G(P). We use the
[Brauer image and trace arguments](2027-01-01-031033-block-bounds-and-groups-with-trivial-intersections-of-sylow-subgroups.md).
First every central idempotent z of kG belongs to kC. In fact
if z≠0 its image modulo P is nonzero by nilpotence of the kernel.
A P-coset with nonzero coefficient sum is stable by P-conjugation,
so some element of C has nonzero coefficient. Thus Br_P(z)≠0.
Since P is normal, Br_P(z) is itself a central idempotent of kG.
The central idempotents z(1−Br_P(z)) and Br_P(z)(1−z) both have
zero Brauer image at P, so both vanish. This proves z=Br_P(z).
The argument works over every extension field too. If P is Sylow,
this already shows every block has defect group P.

Choose a sufficiently large finite field F of characteristic p
splitting C and all the subgroups of G. Such a field exists by
first splitting the finite list over an algebraic closure of the
prime field and taking the finitely many coefficients needed for
the simple matrix quotients and radical bases. Put K=kF, a finite
Galois extension of k. The block idempotents of KC are defined over
F, since the blocks over F remain split with local center after
extension. The group G acts by conjugation and Δ=Gal(K/k) acts
on the coefficients. The idempotent b is a sum of primitive central
idempotents of KC, whose set is stable under G×Δ.

For such a primitive idempotent e let H be its stabilizer in G,
so C⊆H. It is a central idempotent in KH. Every block summand
of e in KH has defect group P. Indeed it has nonzero Brauer
image at P as above, whereas at any p-subgroup strictly containing
P its image is zero because it is a summand of b and P is a
defect group of b. Here the Brauer projection on elements of KH
agrees with the one in KG when evaluated at subgroups of H.

Consequently e is a relative trace from P to H, by the cited
trace proof applied to the individual blocks. Projecting this
identity onto KC, which is H-equivariant since C is normal,
and taking the intermediate trace via C gives

    e = ∑_{h∈H/C} h z h⁻¹,                 z ∈ Z(KC).

Multiply by e and take residues in the local center e Z(KC).
Its residue field is K since the block is split. Conjugation by
H acts trivially there. The residue identity is therefore
1=[H:C] times a scalar, proving p∤[H:C].

## A simultaneous choice of higher-power variables

Let T≤G×Δ stabilize e. It acts on FP by group conjugation and
field automorphism, with C×1 acting trivially. We need equivariant
choices for T, including its field action, to descend the bound.
The kernel of T/C→Δ is H/C, of order prime to p. Therefore all
maps of finite-dimensional F-spaces with this semilinear T/C-action
which are surjective have equivariant F-linear sections. First
average a section by H/C. To average the result over the image
Δ₀ in Δ, choose u∈F of trace one to the fixed field of Δ₀. This
exists by separability, since Δ acts faithfully on F. Multiply
the section by u and sum its conjugates over Δ₀, using any lifts.
This is an F-linear section and is equivariant by construction.

Let J be the augmentation ideal of FP and V=J/J². For each
p-power q use the subspace

    Z_q = { x∈J : xᑫ=0 },                 V_q = image of Z_q in V.

These are invariant F-subspaces since FP is commutative of
characteristic p. In the usual presentation by cyclic generators
minus one, V_q is spanned by those of orders at most q. Indeed
the q-th powers of the remaining variables are distinct nonzero
monomials in degree q, and higher terms cannot cancel them.
For each q occurring in P choose an equivariant section of

    Z_q → V_q / V_{q/p}.

Let E_q be its image. These spaces have dimension r_q and the
union of their bases maps to a basis of V by the filtration.
The variables in the chosen bases therefore generate FP, by
successive powers of J. All relations xᑫ=0 for x∈E_q hold.
Dimension comparison now gives a presentation of KP as a tensor
product of the algebras in (1) on the F-spaces E_q. The action
of T preserves each of these spaces, which was the purpose of
the choices.

Take the tensor product M of the generators in (1) for all q.
The endomorphism algebra has global dimension at most

    d = ∑_{r_q>0} (r_q+b(q,r_q))

by tensoring resolutions of split simples. Its additive closure
is invariant under T. In particular the H-action preserves this
closure, and P is normal in H. Mackey decomposition and the
block transfer thus give

    gl.dim End_{e KH}((Ind_P^H M)e) ≤ d.

Here and below projection to the indicated blocks is understood,
with the same transfer on each block summand.

## Returning to k

Let e′ be the sum of the G-conjugates of e, counted once each.
The corner e(KG)e equals e KH, since outside H the two relevant
conjugates are orthogonal. Also e is full in e′ KG by its orbit.
Transporting the last generator through this Morita equivalence
gives the KG-module

    X_e = ((Ind_P^H M)e) ⊗_{KH} KG

with the same endomorphism bound. For clarity this tensor is the
Morita functor using eKG, since the first factor is supported on e.

Choose the data once per G×Δ orbit among the idempotents under b
and transport along G×Δ. Since the stabilizer T preserves add M,
the additive closure of each transported module X_e is independent
of the transporter. Conjugating e by G gives the same additive
closure of KG-modules, since the resulting automorphism of KG is
inner and induction commutes with transport. Summing one X_e
per G-orbit gives a generator X over K⊗ₖB. The different G-orbits
are supported on orthogonal central idempotents e′, so the global
dimension bound d holds on the entire endomorphism algebra.
By construction add X is invariant under the field group Δ.

Restrict X to B and extend back to K. The result is the direct
sum of the field twists of X, hence has the same additive closure.
Restriction is a generator since K⊗ₖB was in add X. Its endomorphism
algebra extends to the endomorphism algebra of the re-extended
module by finite base change, and the global dimension bound is
reflected by faithful flatness on Ext. This proves the result
over k. The bound is strictly below 4r because
b(q,h)≤⌊(3−4/q)h⌋.

Finally, if the original block instead has a derived equivalence
to its Brauer correspondent in N_G(P), the latter has normal
abelian defect. The self-injective
[derived transfer](2027-01-01-042915-exact-dimensions-of-type-a-hecke-blocks.md#reduction-to-a-wreath-product)
preserves representation dimension, proving the last assertion.
