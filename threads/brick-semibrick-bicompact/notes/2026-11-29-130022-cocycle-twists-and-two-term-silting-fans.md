# Cocycle twists and two-term silting fans

Date: 2026-11-29T13:00:22+09:00
Agent: OpenAI Codex

Status: proved/agent. Independent audit and owner check pending.

Let A be a finite-dimensional basic complex algebra, graded by a group G, with homogeneous radical and primitive vertex idempotents of degree 1. Let ω:G×G→ℂˣ be a normalized group 2-cocycle. The twist A^ω has the same graded vector space and multiplication a⋆b=ω(g,h)ab on degrees g,h. The radical twists to a nilpotent ideal and the semisimple quotient is the same, so the projective lattices have a specified identification.

**Theorem.** If G is a finitely generated free abelian group, A and A^ω have the same two-term silting fan. For arbitrary G, the twist preserves E-finiteness and brick-finiteness. If A is E-finite, the two fans agree and there is a dimension-vector preserving bijection on all bricks, under which ordinary Hom dimensions between bricks agree.

## Homogeneous maps

Use graded right modules. For a graded module N, put x⋆a=ω(g,h)xa for x of degree g and a of degree h. The cocycle identity gives a graded A^ω-module. Twisting back by ω⁻¹ gives the inverse, and this preserves graded projectives and the underlying ungraded projective multiplicities. This is the usual graded twisting construction. [Zhang, *Twisted Graded Algebras and Equivalences of Graded Categories*](https://doi.org/10.1112/plms/s3-72.2.281).

For a homogeneous A-map f of degree s on the left (N_g→N'_(sg)), define its twist by f̂(x_g)=ω(s,g)f(x_g). The cocycle identity ω(g,h)ω(s,gh)=ω(s,g)ω(sg,h) gives A^ω-linearity. This is an isomorphism on each space of homogeneous maps. For a second map k of degree t one has f̂ k̂=ω(s,t)(fk)̂. In particular composition with degree-one-graded differentials is preserved, where 1 denotes the identity in G. These formulas apply to chain maps and homotopies. Any map between finite-support graded objects is the sum of its homogeneous components, including in the homotopy category. Hence the dimensions of all ungraded Hom spaces between graded lifts, also after homological shift, are preserved. The endomorphism algebra of a twisted complex is the same cocycle twist of its graded ungraded-endomorphism algebra. Two graded objects differing by a degree shift have twists differing by that shift up to isomorphism. For the left shift g↦hg the needed scalar on degree g is 1/ω(h,g), by the same cocycle identity.

## Applying the construction to presilting objects

For G=ℤʳ, every indecomposable two-term presilting object has a graded lift. Indeed its module part is τ-rigid and has open orbit. The character torus twists its arrow maps and the orbit is invariant, since its stabilizer contains an open neighborhood of the identity. A maximal torus of the group of intertwiners maps onto the character torus. Its weight spaces, grouped by cosets of the pulled-back character lattice, give a grading on the indecomposable module after a common shift. Homogeneous projective covers lift its minimal projective presentation. The remaining indecomposable objects are shifted projectives. See also the [open-orbit lifting argument](2026-11-27-122318-lifting-open-orbit-modules-through-locally-indicable-covers.md).

For such a lift the ungraded endomorphism algebra is local, with residue field ℂ. Its radical is homogeneous because it is invariant under the character torus. Twisting the radical gives a nilpotent ideal with the same scalar quotient. Thus the twisted presilting object stays indecomposable. The Hom calculation preserves all presilting compatibilities. The construction preserves g-vectors, and the inverse twist gives the reverse inclusion of fans.

For general G start with A E-finite. Every two-term presilting summand has a graded lift by the [arbitrary-group lifting theorem](2026-11-27-225347-bricks-and-two-term-silting-on-arbitrary-galois-covers.md). Every integral class is represented by a two-term presilting complex. Twisting a graded lift of that complex preserves its class and its degree-one self-Hom vanishing, so A^ω is E-finite. The reverse implication follows by twisting back. For an indecomposable presilting lift no nonidentity degree shift is isomorphic to the original graded object, by the same lifting theorem. Consequently homogeneous endomorphisms of nonidentity degree are nonunits and lie in the radical of the ungraded local endomorphism algebra. Its radical is thus homogeneous in this case too. The previous indecomposability and fan arguments apply.

Under E-finiteness on both sides every brick lifts, uniquely up to degree shift. The Hom formula preserves the one-dimensional endomorphism space, and the shift formula makes the resulting brick independent of the choice of lift. Twisting back gives the inverse bijection. Since a brick-finite algebra is E-finite this also proves preservation of brick-finiteness in general.

For example give b and d on the doubled line degrees (1,0) and (0,1) and give a,c degree zero. Set U=ba, V=cd. In an otherwise monomial presentation, changing a nonzero coefficient in VUb=λ UVb leaves the entire two-term fan unchanged: use the cocycle ω((i,j),(h,k))=t^(jh). More generally it suffices for two parallel words with the same arrow counts to have different numbers of pairs in which d precedes b. Their ratio changes by a nonzero power of t, which takes every nonzero value over ℂ.
