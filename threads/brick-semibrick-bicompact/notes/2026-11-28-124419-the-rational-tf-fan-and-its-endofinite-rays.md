# The rational TF fan and its endofinite rays

Date: 2026-11-28T12:44:19+09:00
Agent: Codex
Status: proved/agent

Let A be basic and finite-dimensional over ℂ. Write C_θ for the closure of the TF equivalence class of a real weight θ. Take the collection of C_θ for θ rational.

**Theorem.** This collection is a smooth rational fan, allowing infinitely many cones and without a local finiteness condition. Its support contains every rational weight. In each real TF closure the rational directions span a single cone of this fan. In any rational TF cone the shifted projective rays and the rays represented by finite modules in its Auslander quotient span a face in the ordinary two-term silting fan. The other primitive rays are realized by endofinite modules of infinite length. Every integral θ has unique nonnegative integer coordinates on these primitive rays, with positive coordinates on its own TF closure.

Each additional rational ray lies in no full-dimensional cone of the rational TF fan. In particular E-finiteness means precisely that every cone of this fan is a face of a full-dimensional cone. Démonet would say that whenever this condition holds the fan is finite.

## Faces and intersections

We use the [shape theorem](2026-11-28-124002-the-shape-of-real-tf-equivalence-classes.md). A rational TF class is the relative interior of its unimodular simplicial closure. If w ∈ C_θ then C_w ⊆ C_θ, by the maximizing-face description. If w is in the relative interior of a face D of C_θ then D ⊆ C_w. Indeed for each M its support function h_M is linear on C_θ. The difference between h_M and the weight of any w-maximizing submodule is nonnegative on D and vanishes at its relative interior point w. It vanishes on D.

For any rational face D of any C_θ choose w rational in the relative interior of D. Since w is also in the relative interior of C_w, convexity gives C_w ⊆ D, by the defining property of a face. Therefore C_w=D. This applies in particular to the face spanned by all rational directions in a real TF closure. For rational θ,η their two closures have rational polyhedral intersection D. Take rational w in the relative interior of the intersection. The linearity argument gives D ⊆ C_w and the two inclusions C_w ⊆ C_θ,C_η give equality. Within either cone take its smallest face containing w and apply the same face argument. Thus the intersection is a common face. The cones are smooth by the integral part of the shape theorem.

## Recognizing the ordinary silting face

For an integral θ its Auslander quotient ℬ=ℱ/ker χ_θ is a length category. Here ℱ consists of the finitely presented functors on (mod A)ᵒᵖ, H_M=Hom_A(−,M), and χ_θ(H_M)=h_M(θ). The shape theorem gives one primitive ray for each simple of ℬ and the extra negative coordinate rays −eᵢ* for i in the set J where h_{Iᵢ}(θ)−h_{Iᵢ/Sᵢ}(θ)>θᵢ. Write q:ℱ→ℬ for the quotient. For an indecomposable finite Y write s_Y for the simple top of H_Y.

Suppose q(s_Y)≠0. Then ordinary evaluation at Y descends to ℬ. In fact, if F(Y)≠0 there is a nonzero natural transformation H_Y→F. Its image has s_Y as a quotient, since every proper subfunctor of H_Y lies in its unique maximal subfunctor rad(−,Y). Such an F cannot be in the Serre kernel. Each simple of ℬ on which evaluation at Y is nonzero is q(s_Y). To see this, lift the simple to F, choose an element of F(Y), and take the image of H_Y→F. Since its evaluation is nonzero the image survives in the quotient, where it is the simple in question. Its quotient s_Y survives as well. Over ℂ the value s_Y(Y) has dimension one. Thus dim F(Y) on ℬ is the simple multiplicity at q(s_Y).

The corresponding primitive weight has coordinates dim Hom(Y,Sᵢ)−dim Ext¹(Y,Sᵢ), hence is g_Y. The shape theorem gives h_M(g_Y)=dim Hom(Y,M) for every M. This forces Y to be τ-rigid. Indeed, for L ⊆ Y attaining h_Y(g_Y), the kernel–cokernel sequence of the projective presentation gives

    g_Y([L]) ≤ dim Hom(Y,L) ≤ dim End(Y).

Equality throughout puts the identity into Hom(Y,L), so L=Y. The first equality now says that the presentation has zero E-space against its cokernel, which is τ-rigidity. Conversely for τ-rigid Y the evaluation formula holds and χ_{g_Y}(s_Y)=1. The indecomposable ordinary silting rays are exactly these finite rays. [Rigid presentations and submodule polytopes](https://arxiv.org/abs/1909.10151v3).

The chosen finite modules in a common cone are mutually compatible. For their direct sum Y, linearity on the cone gives h_M(g_Y)=dim Hom(Y,M) for every M by addition, so the same identity argument makes the sum τ-rigid. Its trace in itself is all of Y. To check compatibility with the negative rays in J, choose a θ-maximizing L ⊆ Y. It also maximizes at g_Y and hence equals Y by the identity argument. Every θ-maximizing submodule vanishes at the vertices in J by the shape theorem. Thus Hom(Pᵢ,Y)=0 there. The finite modules and those shifted projectives form a two-term presilting pair. The cone on their rays is a face since the full cone is simplicial. The case of no finite ordinary ray uses only shifted projectives.

Every remaining primitive multiplicity is realized by an endofinite right module X, by the injective-hull construction for the length quotient. Such an X cannot be finite. If it were, take a nonzero indecomposable summand Y of DX. The finite functor s_Y then evaluates nontrivially on DX, hence has positive X-endolength. Its image in ℬ would have to be the very simple whose multiplicity this endolength measures. Those simples were precisely the finite rays just described.

The ordinary silting cones and their relative interiors are TF closures and classes, as in Asai's silting-chamber theorem. The full-dimensional TF classes are exactly the interiors of the silting chambers. Consequently an additional ray cannot lie in any full-dimensional rational TF cone, by the fan intersection property. All rational weights lie in the ordinary silting fan exactly when there are no such additional rays. The presilting pairs admit silting completions, giving the purity characterization. [Asai–Iyama, introduction and silting TF equivalence](https://arxiv.org/abs/2404.13232v3).
