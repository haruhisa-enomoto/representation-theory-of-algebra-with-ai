# The first radical layer of the Nakayama automorphism under stable equivalence

Date: 2026-12-23T12:52:03+09:00
Agent: Codex
Status: proved/agent. The reduction to matching simples uses the agent proof of stable-simple-rank:38.

## Theorem

Let A be basic selfinjective over a field k, additively k-linearly stably equivalent to a symmetric algebra C. Assume the semisimple quotients on both sides are separable over k, as happens over a perfect field. Discard semisimple blocks and blocks of Loewy length two, treated separately in the [general criterion](2026-12-23-125203-symmetry-from-one-kernel-over-the-socle-quotient.md). Then a Frobenius functional on A can be chosen so that its Nakayama automorphism ν satisfies

    ν(x) ≡ x  mod J²    for all x∈J=rad A,
    ν(a) ≡ a  mod J     for all a∈A.

In particular ν acts trivially on the associated graded algebra. Each remaining block is symmetric in any of the following cases.

* It is isomorphic to its radical grading.
* Its Nakayama class modulo inner automorphisms has finite order invertible in k.
* It has a semisimple Nakayama representative, with k perfect.

In particular this proves symmetry for every Loewy-length-three block under the stated stable-equivalence hypotheses. The conclusion is for the selfinjective algebra being tested. There is no grading, length or order hypothesis on the given symmetric partner. The proof does not impose compatibility with suspension on the additive equivalence.

For all remaining blocks the theorem leaves only a linear test in positive radical degrees, given below. This is the distinction between controlling the first layer and proving symmetry unconditionally.

## Reduction to a simple-preserving comparison

Pass to basic algebras. The length-two blocks give precisely the isolated stable indecomposables with division endomorphism ring and no nonzero maps to or from any other indecomposable. On longer blocks a nonsimple projective-free indecomposable has a top quotient which survives stably. Each simple occurs at the top of a nonsimple projective modulo its socle. These facts also follow from the block description in the [general criterion](2026-12-23-125203-symmetry-from-one-kernel-over-the-socle-quotient.md). Thus the remaining stable categories correspond. Their algebras have no nodes. Indeed a simple with projective middle in the almost split sequence starting there would embed as the socle of its injective hull, with this hull as the minimal left almost split target. If it had length greater than two, the socle inclusion into its radical could not factor through the hull, by essentiality and length.

Use the [realization theorem](../../stable-simple-rank/notes/2026-12-05-163727-realizing-simple-minded-systems-by-stable-equivalences-of-morita-type.md) for the images of the A-simples on the symmetric side. These are a generating orthogonal family by [cone transport](../../stable-simple-rank/notes/2026-11-19-092159-descent-by-composition-factors.md#transport-of-extensions). The objectwise syzygy input there is Martínez-Villa's theorem as stated by Xi–Zhang, [arXiv:2207.10848v5](https://arxiv.org/abs/2207.10848v5), source arxiv251013.tex lines 543–553. The division rings are separable by the assumption on A. The resulting algebra C' has an exact tensor stable equivalence of Morita type to C carrying its simples to that same family.

For clarity C' is symmetric. With M the C–C' bimodule of that construction and N=Hom_C(M,C)≅DM, the bimodule N⊗_C M is self-dual. Its dual identifies with Hom_C(M,DN)≅Hom_C(M,M)≅N⊗_C M by left projectivity. It is the direct sum of C' and an enveloping-projective bimodule. Each nonsemisimple diagonal block is indecomposable and nonprojective as a bimodule, since a projective diagonal would be separable. The same holds for its dual by Frobenius duality. Krull–Schmidt, keeping the central supports, gives DC'≅C'. The construction has no simple projective summands. It has no length-two blocks by the preceding isolation argument.

We therefore have a simple-preserving additive stable equivalence F from a basic symmetric algebra to A. In the rest of the proof only this comparison is used. The argument for a given simple-preserving comparison works without the realization step.

## Four objects and their boundary maps

Use the following notation separately on the two sides. Write D for k-duality and H for the socle of the regular module. Put

    S=A/J,    L=A/H,    L₂=A/J²,    I=DL,    I₂=DL₂.

All are projective-free. Write p:L→L₂, i=Dp:I₂→I. The two L's have top maps π,π₂ to S. The two I's have dual socle inclusions ι,ι₂ from DS. We use the convention that h_t:L→I takes 1 to t, so h_t(a)(b)=t(ba), and likewise for L₂.

These objects and the displayed maps can be identified across F as follows.

* F identifies the semisimple subcategories, where ordinary and stable maps agree. Identify the two S's via the simple labels, so the right multiplication algebras identify the two semisimple rings. Make the compatible identification on DS. More explicitly the equivalence on semisimple modules is naturally isomorphic, by the regular generator, to transport along this ring isomorphism. This preserves the scalar evaluation σ↦σ(1)(1) on Hom(S,DS).
* F carries the objects I and L to their counterparts. Indeed I is the radical of the regular module up to isomorphism, hence ΩS, and L is the cosyzygy of the semisimple socle of the regular module. Each simple occurs there once by basic selfinjectivity. Use objectwise syzygy transport and its inverse. In choosing these identifications one can match π and ι, since maps to and from semisimple modules on projective-free representatives are ordinary maps even after stabilization. The universal top and socle are therefore preserved. Any needed automorphism of the top of L or socle of I lifts to the module by the regular quotient or dual description.
* F preserves the class of objects killed by J². These are exactly extensions of two semisimple modules, using transport of extension middle terms in both directions. The maps p and i are minimal left and right approximations by this class. For p, factorization is ordinary truncation and minimality follows on tops. Use duality for i. Hence choose the smaller identifications to agree with p and i, which also matches π₂ and ι₂.

To see the assertion on maps to and from semisimple modules, a nonzero projective factorization onto a simple would give a surjection to its projective cover. Dually a nonzero factorization from a simple would embed its injective hull. Neither is possible for a projective-free module.

## A relation visible from the stable category

Consider radical maps of projective-free modules

    I —a→ X —b→ L,       ba=0 stably,

such that pb and ai each factor stably through a semisimple module. Take arbitrary ordinary representatives. Write g=ba. We show the two bilinear forms

    (t,s) ↦ s(p g(t)),          (t,s) ↦ t(g i(s)),       t∈I, s∈I₂,       (4)

are encoded by the stable diagram, using the spaces of **stable classes** of h_t and h_s as variables.

First, one may replace pb by any stably equal ordinary representative when computing pba. The difference factors through a projective Q. The resulting I→X→Q has image in J²Q. Indeed the second map lands in JQ, and the composite I→JQ is radical because a is radical. All radical maps between radicals of projectives have image in the radical of the target module. To verify this, their indecomposable summands are syzygies of simples, so a radical component is zero stably, by the stable syzygy autoequivalence. A map through a projective from a reduced module into JQ lands in J²Q. This proves the assertion since J²L₂=0. Dually one may replace ai in bai by any stably equal representative, using b radical. The dual argument applies because D takes projectives to projectives for selfinjectives, with the roles of I and L interchanged.

Take a semisimple factorization pb=z e stably with e:X→T, z:T→L₂. Factor

    e a h_t = r π,          h_s z = ι₂ l.

Here r:S→T and l:T→DS are uniquely determined by the stable maps, since one end is semisimple. Evaluating lr at 1 and then at 1 gives s(p g(t)). Indeed h_s z e a h_t=ι₂ l r π as ordinary maps by the replacement just proved. For the second expression use a semisimple factorization ai=z' e' with e':I₂→T' and z':T'→X. Factor

    e' h_s = r' π₂,          h_t b z' = ι l'.

The same evaluation of l'r' gives t(g i(s)). In particular equality of the forms, and the rank of either form, pass across F. This argument avoids assigning a value to a composite which is zero stably by arbitrarily lifting all its factors.

## Applying the relation

On the symmetric side start with a symmetrizing functional λ. Identify I with J by λ(−x)↦x as in the [kernel proof](2026-12-23-125203-symmetry-from-one-kernel-over-the-socle-quotient.md). Take X=J/H, a the quotient, b the inclusion into L. Both maps are radical. On each projective component the quotient has nonzero kernel and the inclusion has proper image, and the source of the quotient and target of the inclusion are indecomposable. The composite factors through the regular module. The map pb has semisimple image and ai does too, because J² annihilates the elements corresponding to I₂ and their products by J lie in H.

In (4) we obtain λ(xy) and λ(yx) for x∈J and y∈ann(J²). Thus the forms agree and the first has rank dim_k J/J². Transport the relation to A. The rank required there is the same, since the multiplicities of rad L₂ are determined by its socle on a block without simple projectives or length-two projectives, and the vertex division rings agree. Consequently the transported g has p g of rank dim_k J/J². In fact g factors through a projective and hence has image in rad L. Nakayama's lemma gives equality there. By the kernel proof g comes from a Frobenius functional on A.

For this functional λ we have λ(xy)=λ(yx) for x∈J, y∈ann(J²). Nondegeneracy gives ν(x)−x∈J² since the right orthogonal to ann(J²) is J². For a∈A apply this to ax and use multiplicativity to obtain (ν(a)−a)J⊂J². The left S-action on J/J² is faithful in the absence of simple injectives, proving the assertion on S. Products now give the assertion in every degree.

## From the radical layers to actual symmetry

An automorphism acting trivially on all radical layers is a unipotent linear operator. If ν^m is inner with m invertible in k, the following argument gives innerness. In positive characteristic the linear operator has p-power order. In characteristic zero write ν^m as conjugation by u. The residue of u commutes with S and all arrows in J/J². Such a residue lifts to a central unit by a Wedderburn section and an S-bimodule splitting of J→J/J². Indeed the section and the lifted arrows generate A. Hence we can arrange u∈1+J. Its binomial m-th root v lies in 1+J and conjugation by v is unipotent. Unipotent operators have unique unipotent m-th roots in characteristic zero by the finite logarithm and exponential series. Thus ν is conjugation by v.

Suppose a Nakayama representative θ is semisimple and k is perfect. Write θ=Ad(u)ν. Its action on the graded algebra is conjugation by ū. In particular ū is fixed. Since θ is semisimple there is a θ-fixed lift w of ū, necessarily a unit. Its semisimple part w_s lies in k[w], is fixed and reduces to the semisimple part of ū. Conjugation by that part gives the full graded action since this action is semisimple. One sees this after scalar extension by multiplying the commuting semisimple and unipotent conjugations from the Jordan decomposition. Now Ad(w_s)⁻¹θ is semisimple by commutativity, and is unipotent by its graded action. It is the identity.

If A is radically graded, identify it with a graded algebra generated by S and degree one. Every vertex projective has its simple socle in a single degree. The vertices are fixed by the Nakayama permutation. These degrees agree across every arrow. Indeed for a nonzero homogeneous arrow x∈e_j J e_i choose a reverse homogeneous y in ann(J²) with λ(xy)≠0. This is possible by the perfect pairing on the first layer with ann(J²)/H, projecting to the compatible component since socles are diagonal. Then λ(yx)≠0 also. Both products are in H and have the same degree. Hence on each block H is homogeneous of one degree d. Keeping just the degree d part of λ gives a homogeneous Frobenius form. Its Nakayama automorphism is graded by nondegeneracy on complementary degrees. It differs from ν by conjugation, so its action on the associated graded is conjugation by a unit of S. As it is graded, this makes it inner on A. For Loewy length three the grading exists by choosing a Wedderburn section and an S-bimodule complement to J² in J.

Finally for a general remaining block the explicit test is whether the linear equations

    (1+r)ν(a)=a(1+r)     on algebra generators a

have a solution r∈J. Any unit giving innerness can be so normalized by removing a central lift of its residue as above. A Frobenius algebra is symmetric precisely when a Nakayama representative is inner, by changing the functional by a unit. Thus only the indicated linear correction in J is left. No general vanishing of that obstruction is asserted.

## Literature and evidence scope

The [book question](../QUESTIONS.md#p11-stable-equivalence-to-a-symmetric-algebra) is about an additive stable equivalence. The 23 December book citation check retrieved 1883 OpenAlex records and had a Semantic Scholar 404. The [earlier record](2026-09-08-160410-finite-field-uniserial-symmetry-and-stable-lifts.md) treats a finite-field uniserial case. For comparison, Ivanov–Volkov, [arXiv:1212.2619v3](https://arxiv.org/abs/1212.2619v3), §2, source lines 466–478, give a quotient restriction for **stably inner** automorphisms. We did not assume that the Nakayama functor is naturally the identity on stable modules. The input here is the generator relation (4) transported after the realization step. No priority claim is made.
