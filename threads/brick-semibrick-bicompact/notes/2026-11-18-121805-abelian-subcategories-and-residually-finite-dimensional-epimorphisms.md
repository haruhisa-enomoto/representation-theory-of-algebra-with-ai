# Full exact abelian subcategories and finite-dimensional representations of ring epimorphisms

Date: 2026-11-18T12:18:05+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional algebra over an algebraically closed field k.
Write P(A) for functorial finiteness of every wide subcategory of finite
left A-modules. Consider a fully faithful exact functor from an abelian
length category into mod A, with essential image E. Under P(A), E is
functorially finite. More precisely, there is a wide W equivalent to the
finite modules of a finite-dimensional algebra R such that E, inside W,
is the full category of modules over a quotient R/I. The algebra R/I
retains every simple type of R.

Pass to a replete image. The intrinsic simples of E form a semibrick S
in mod A, by full faithfulness. Every object of E lies in the wide
subcategory W = Filt(S), by exactness and finite length. Each member of
S is simple in W, and these are all its simples. Under P(A) this wide
subcategory is functorially finite and has a finite algebra model.
These facts about semibricks and finite models are the inputs in the
[rank descent for wide subcategories](2026-09-08-133640-rank-descent-for-all-wide-ff.md).

The essential image E is closed under W-subobjects and W-quotients of
each of its objects. To see this, take N inside X in W with X in E.
If N is nonzero, take a simple S₀ inside N. The monomorphism S₀ → X
lifts by fullness and is monic in the source since the functor is exact
and faithful. Consequently X/S₀ belongs to E. Induction on the length
of N gives X/N in E. Its quotient map from X also lifts, giving N in
E by preservation of kernels. This argument uses the simple objects of W.

Transport E into mod R. Let I be the intersection of the annihilators
in R of its objects. A finite direct sum M of objects in E already has
annihilator I, since R is finite-dimensional. The evaluation maps on a
basis of M embed the left regular R/I-module in a finite sum of copies
of M. Subobject closure puts R/I in E. Quotient closure and finite sums
now put every finite R/I-module in E. Every simple R-module occurs in
E, which gives the assertion about simple types. The zero image is
immediate. Extension and coextension of scalars along R → R/I take
finite modules to finite modules and give left and right approximations
inside W. Composing with W-approximations in mod A proves the claim.

In particular P(A) is equivalent to functorial finiteness of every
full replete abelian subcategory whose inclusion in mod A is exact.
Such a subcategory has finite length, since its chains of subobjects
map to chains of submodules of a finite A-module. Also P descends along
any fully faithful exact functor mod B → mod A between finite-dimensional
algebras. A one-way zero-Hom pair of equal nonzero composition classes
over B would give such a pair over A by exactness and full faithfulness.
This uses the [finite-module characterization of P](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md).

## Consequences for ring epimorphisms

Let A → B be a unital k-algebra epimorphism in the category of rings.
Allow B to have infinite k-dimension. Restriction is fully faithful,
so the preceding argument applies to the abelian category of
finite-dimensional B-modules. It has a finite-dimensional generator M
whose finite sums surject onto every finite-dimensional B-module.
Indeed, take the preimage of the regular R/I-module in the proof above.
It follows that the intersection J of the kernels of all finite-dimensional
representations of B is ann_B M. Thus B/J has finite dimension.
In particular every residually finite-dimensional target of a ring
epimorphism from A is finite-dimensional under P(A). Here residual
finite dimensionality means that these representations separate the
elements of B. If B has only the zero finite-dimensional module, J=B.

Choose a basic brick-infinite example satisfying P with the fewest
simple types and then the least algebra dimension at that rank, if
there is one. Every proper essential image E as above is brick-finite.
If W is proper, this follows from brick-finiteness of proper wide
categories by [Claim 32](../CLAIMS.md). If W is all of mod A, the proof
identifies E with mod(A/I) and properness gives I≠0. Proper quotients
are brick-finite by the same minimality. In particular every ring
epimorphism to a finite algebra with proper restriction image has
brick-finite target, including epimorphisms whose image is not wide.

The finite or infinite set of bricks of the ambient category need not
lie in a single proper full exact abelian subcategory. Existence of such
a subcategory containing infinitely many bricks would contradict this
minimality. The torsion interval containing the faithful bricks has
an intersection category closed under images and extensions. Its
kernel closure can fail even for a Dynkin algebra, as the
[explicit D₄ example](2026-10-25-134830-finite-torsion-boundaries-and-projective-injective-separation.md)
shows. Thus that interval alone does not supply the abelian subcategory.

## Canonical implications

The all-wide approximation hypothesis controls arbitrary fully faithful
exact abelian images and residually finite-dimensional ring epimorphisms.
In a least counterexample every proper such image is brick-finite.
