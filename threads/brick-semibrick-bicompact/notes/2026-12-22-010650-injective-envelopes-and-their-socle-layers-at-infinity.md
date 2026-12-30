# Injective envelopes and their socle layers at infinity

Date: 2026-12-22T01:06:50+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field k, put κ=|k|^{ℵ₀}, and choose
any torsion pair (t,f) in finite modules which is not functorially
finite. Write Σ for the infinite almost torsion modules, one
of each isoclass. In other words, H∈Σ when H is infinite and
H[1] is simple in the large HRS heart induced by t.

Work in either of the [categories of transfinite filtrations](2026-12-22-010304-transfinite-filtrations-by-possibly-infinite-bricks.md)
by Σ, ordinary C or pure P. Their Ext¹, denoted below by E¹,
is ordinary or pure Ext¹ in Mod A respectively. Their simples
are exactly Σ. Use their internal socle series. In C it agrees
after shift with that in the heart, and for objects of P
both series agree.

**Theorem.** The injective envelope I of each H∈Σ has
k-dimension κ and Loewy length exactly ω₁. There are κ types
G∈Σ, depending on H but independent of the ordinal, such that

    soc_{β+1} I / soc_β I   contains G^{(κ)}
    for every 1≤β<ω₁ and each of these G.

Each multiplicity here is exactly κ. One can use the same G
in the two categories. The injective envelope in P is the
largest P-subobject of the one in C. The theorem about length
and multiplicity of G still holds in the categories generated
by **just H and one such G**.

## Universal extensions

We spell out the transfinite version of the universal extension
construction, cf. [Lukas, §§3–5](https://arxiv.org/abs/2402.13142v4)
for finitely presented bricks. Start at I₀=0, I₁=H. For β≥1
take the universal extension

    0 → I_β → I_{β+1} → ⊕_{S∈Σ} S^{(B_S)} → 0,

where B_S is a basis of E¹(S,I_β) over End(S) acting by
pullback. Pulling back along the specified copies realizes
that basis. One obtains the sequence by taking the direct sum
of representative extensions and pushing out along the sum map
of their kernels. The connecting maps from Hom out of simples
into the displayed quotient are isomorphisms onto E¹(S,I_β),
by orthogonality and finite support of maps from simples to
coproducts. The latter follows by intersecting with the finite
subsums, or by the finite test of the filtration criterion.
Consequently E¹(S,I_β)→E¹(S,I_{β+1}) vanishes. At limits take
the union, stopping at I=I_{ω₁}.

We have soc_{β+1} I / I_β = I_{β+1}/I_β for β<ω₁, inductively.
Indeed consider a simple subobject of I/I_β and its earliest
stage, necessarily a successor by intersection with the
earlier terms. If it is first in I_{δ+1}/I_β with δ>β, its
nonzero projection to I_{δ+1}/I_δ defines a nonzero class in
E¹(S,I_δ) which vanishes modulo I_β. This puts it in the
image of E¹(S,I_β), zero by construction (also if β=0).
Thus the entire socle modulo I_β is precisely the next
semisimple layer. Limits follow by definition.

Each S is countably dimensional by the
[simple object theorem](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md).
Every class in E¹(S,I) comes from some I_β with β<ω₁.
For ordinary extensions use a countably generated free
presentation and a map on its kernel. For pure extensions use
the countable telescope of finite submodules, mapping into I.
In either description only countably many elements of I occur,
so they lie in one term. Thus E¹(S,I)=0 by the next step.
This implies injectivity since every object is filtered by Σ.
One can extend a map along a monomorphism by successively
lifting over the simple factors of its cokernel, and taking
unions at limits. As every nonzero subobject of I contains
a simple and the socle is H, this proves essentiality and
the envelope assertion.

The sum of all P-subobjects of the C-envelope lies in P,
by its closure under sums and C-quotients. It is injective
in P by extending into the C-envelope and taking the image,
and contains H essentially. This proves the comparison.

## Size of the layers

Every I_β has dimension at most κ. This follows by induction
since |Σ|=κ, at most ω₁ stages are used, and a countably
generated relation module has at most κ^{ℵ₀}=κ maps to a
module of dimension at most κ. For pure extensions use the
ordinary bound. Note that the field has size at most κ.

Choose the κ types G≇H from the
[uniserial extension theorem](2026-12-22-010510-uniserial-bricks-through-the-first-uncountable-ordinal.md),
so End(G) is finite-dimensional and both PExt¹(G,H) and
PExt¹(G,G) have dimension κ. For each countable β≥1 there
is an object M of length β, with first factor H and all
further factors G, and a κ-dimensional subspace of PExt¹(G,M)
such that **every** nonzero class gives a uniserial object
of length β+1 with essential socle H. Embed M into I by
extending the identity on H, using essentiality for injectivity.
Its image lies in I_β by functoriality. Pushing the indicated
subspace into E¹(G,I_β) is injective. Indeed if one of the
nonzero classes died, the embedding into I_β would extend
over the longer uniserial object. This would be an injection
again by essentiality, impossible by the socle series. All
these arguments work in C for the pure constructions too,
because the subobjects agree. The multiplicity in the next
layer is therefore κ, proving the theorem.

## Recognizing E-finiteness

For **any** finite-dimensional A over any field, the following
are equivalent.

* A is E-finite.
* In the pure filtration category on all infinite almost torsion
  modules for every finite-module pair, no simple is injective.
* In every such category the injective envelope of every simple
  has Loewy length ω₁.

The empty case is vacuous. The collections of simple types in
question are sets also without E-finiteness. One can use the
Grothendieck heart, or bound the dimension of an almost torsion
module H by considering H/N for a nonzero finite submodule N.
It is generated by t, and for finite T∈t one has an injection
Hom(T,H/N)→Ext¹(T,N), giving a bound from a set of generators.

For the converse, the [exceptional heart construction](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md)
in the E-infinite case gives a pair with a single infinite
almost torsion G, finite-dimensional over its division
endomorphism ring D. Every pure extension by G splits. Here
is a direct proof. To find a section choose lifts of a k-basis
of the quotient and correct them by elements of G so the
A-action equations hold. Every finite set of equations and
variables can be solved, by purity on the finite submodule
generated by the relevant basis elements of the quotient.
These equations are D-linear since the A-action commutes with
D. In a finite D-basis of G this becomes a system over a
division ring in scalar unknowns with finite rows. Finite
solvability makes the prescribed values consistent on the
span of the rows. Extend the corresponding linear functional
to the free space on all columns, using the appropriate side
for the coefficients. This solves all equations at once.
Thus G is already injective in P. In fact every sum of copies
of G is pure-injective, since products have the same splitting
property coordinatewise, and a sum is a summand of the product
by tensoring a division-space splitting with G, using its
finite D-dimension. So P here is semisimple.

In particular the transfinite behavior is a criterion on
infinite modules and their pure extensions. The Loewy length
in it is intrinsic to the filtration category.
