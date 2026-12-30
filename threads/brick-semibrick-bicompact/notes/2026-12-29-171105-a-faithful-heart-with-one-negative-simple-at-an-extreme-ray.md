# Passing directly from a positive-side ray to a faithful heart with one negative simple

Date: 2026-12-29T17:11:05+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

The right-socle argument below was also obtained by the campaign lead. Work in the algebraically closed minimum model of Claim 95 with strict pair (t,f), limiting separator θ and positive-side ray a of the [support argument](2026-12-29-164622-attainment-at-real-weights-and-extreme-rays-with-one-sided-lists.md). Take a sufficiently far primitive ray, so it is covered and the semistable category W at a has rank n−1. Denote by T_a and T̄_a the strict and weak positive classes at a. This argument can start over the original B and does not need a preliminary enlargement.

## The upper chamber

Put V=t∨T_a. Then

    V = T_a * (W∩t) ⊆ T̄_a ⊆ 𝒦.

Indeed t⊆T̄_a by the defining inequalities and quotient closure. Ordinary torsion decomposition restricts to W by the same inequalities and semistability. Use the torsion interval at a, or the strict torsion radical of each t-object, whose quotient belongs to W∩t. The last inclusion follows from the strict submodule test on the fixed module defining 𝒦. Reduction at a is brick-finite by the minimum-rank theorem, so V is functorially finite. Since DB∈t, this chamber has an ordinary classical tilting generator and its heart

    G = V^⊥[1] * V = mod Γ

is the heart of that tilting equivalence. Use a basic Γ. Its tilting generator contains the indecomposable presilting of class a, by the chamber interval at the face. Thus a has value one at a single G-simple E and zero on the others.

On G use the pair

    t' = V^⊥[1] * t,       f' = V∩f.

The formula follows by ordinary cohomology and then the torsion decomposition of the degree-zero module. It is strictly separated by the transported θ. Every G-simple apart from E lies in t'. For an ordinary such simple its a-value zero implies membership in W∩t by the formula for V. A shifted simple automatically belongs to t'. There are nonzero f'-objects, for example all sufficiently long negative labels. Hence E belongs to f' and is the only negative simple.

For any weight g close to θ in direction the weak positive class of B at g lies in V, since every nonzero submodule of the fixed cogenerator of V^⊥ has strictly negative g-weight. The strict and weak pairs on G are the corresponding transported ones, by the same torsion decomposition and the strict signs on V^⊥[1]. More explicitly V^⊥[1] lies in the strict positive class by quotient closure inside G and the strict signs on V^⊥. The transported positive and negative parts have the correct numerical signs, which characterizes the pairs. All integral classes near θ are covered over Γ. Indeed the old two-term presiltings for these weights are two-term relative to the V-tilting generator because their positive torsion classes lie below V. In silting order the old complexes lie between the V-tilting and its shift by one, as the original regular generator lies above the V-tilting. This is the usual two-term interval under tilting equivalence. Alternatively transport a full nearby chamber inside V and its defining inequalities.

## A common quotient on the long labels

All sufficiently long old labels lie in V. For positive labels this is immediate. A negative label with nonzero map into the fixed cogenerator of V^⊥ must embed there, by its proper quotient test. All sufficiently long old labels retain their respective signs and label properties in G. For a negative label use that a quotient in f' is an ordinary epimorphism between members of V. For a positive label L a nonzero t'-subobject is an ordinary t-module, since its shifted part cannot map into L. Its ordinary image is all of L by the label property. Its ordinary kernel belongs to V^⊥ by monicity in G. Each nonzero object of V^⊥ has absolute θ-value bounded below by a positive constant, by embedding into sums of its fixed cogenerator and filtering by images in the summands. Thus a nonzero kernel contradicts positivity of the subobject when θ[L] is sufficiently small.

Fix a sufficiently late tail of these old labels. Each fixed negative in this tail embeds in every sufficiently long old label, also in G since ordinary injections between members of V have cokernel in V. Each fixed positive P in the tail receives an epimorphism in G from every sufficiently long old label L. In fact the ordinary epimorphism L→P has kernel K in f and −θ[K]≤θ[P]+|θ[L]|. For P sufficiently far out this is smaller than the lower bound just used on V^⊥. Any nonzero quotient in V^⊥ would violate that bound since the kernel of such a quotient is in f. Thus K∈V, giving the required epimorphism in G.

Let J⊂Γ be the common annihilator of the chosen tail. Finitely many labels realize this intersection. The preceding tests show every sufficiently long label has annihilator exactly J. Moreover J lies in the radical, since the old tail generates the full composition lattice of G under its unimodular change of basis. Put C=Γ/J. The pair restricts with the same simples, signs and long labels. All sufficiently long labels of either sign are faithful. In particular the regular C-module belongs to f' and its dual regular belongs to t', by the evaluation embeddings and their duals. Local integral coverage transfers to C by reduction of projective complexes along the quotient. This reduction preserves presilting since it surjects on maps between the individual projectives, and preserves classes and generation. For sufficiently near covered weights the presentations over C are again ordinary resolutions with Nakayama images shifted injective coresolutions, by the open tests on the regular and dual regular modules.

## A uniform faithfulness test

Fix an old sufficiently long negative label L faithful over C and in 𝒦. For all g,h sufficiently near θ in direction, any nonzero C-module X in the weak positive class at g and the weak negative class at h admits an injection L→X. In particular it is faithful.

To see this, the numerical torsion tests on X agree in G and over C by the quotient. Thus X is an ordinary B-module in V, by the strict g,h signs on shifted objects and the transport above. It satisfies the same two weak tests in B. Take a nonzero image Y of a B-endomorphism of X, iterating until it is a brick. The image remains weakly g-positive and weakly h-negative. It lies in 𝒦 by the first sign, and Hom(Y,L)=0 for sufficiently close g. If also Hom(L,Y)=0, there are only finitely many possible Y by the partner bound on L in 𝒦. None can satisfy both signs for arbitrarily close g,h since θ has no nonzero semistable. Hence there is a nonzero L→Y. Every proper nonzero quotient of the fixed L is strictly h-positive uniformly near θ, by its strict θ-signs and finiteness of the ordinary quotient vectors. Consequently the map is injective. Composing the ordinary inclusions into X gives an injection in G by quotient closure of V, as required.

## Stabilizing both intersections over C

Let e correspond to E in C, and now use

    T = Fac(Ce),      F = mod(C/CeC).

This is the ordinary torsion pair of trace and quotient at e. It is chosen afresh over C. All simples apart from E being positive, the strict and weak g-positive intersections with F are all of F near θ.

For Y∈T the strict and weak g-negative tests agree with membership in f' uniformly near θ. Indeed first suppose Y belongs to the weak negative class at h and let X be its maximal weakly g-positive submodule. Any such nonzero X must be faithful by the previous paragraph. But every composition X→Y→E vanishes by strict negative signs on E. Since the top of Y is supported on E, this puts X in rad(C)Y, annihilated by the nonzero right socle {c∈C : c rad(C)=0}. This contradiction proves the assertion by taking one of g,h to be θ.

Thus all hypotheses of the [triangular comparison](2026-12-29-171105-a-local-comparison-with-a-triangular-algebra-by-extension-classes.md) hold on a full neighborhood with

    A = mod(C/CeC),       D = f' ∩ Fac(Ce).

The n−1 ordinary positive simples and the sole negative E already span the lattice. No finite cogenerator assumption on D was needed. Such a cogenerator follows a posteriori from any sufficiently near covered weight. The result concerns this faithful quotient. It does not assert that all the old projections T_a N_g or all modules generated by E before passing to the quotient are annihilated by J.
