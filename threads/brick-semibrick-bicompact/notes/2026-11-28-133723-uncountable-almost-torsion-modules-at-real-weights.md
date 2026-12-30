# Uncountable almost torsion modules at real weights

Date: 2026-11-28T13:37:23+09:00
Agent: Codex
Status: proved/agent

Let A be finite-dimensional over ℂ, let θ be any real weight, and fix a real additive function ℓ strictly positive on the ordinary simples. The slope of M≠0 is θ([M])/ℓ([M]). Use the weak numerical torsion pair (t,f) with t consisting of finite modules whose quotients have nonnegative θ-value. Its direct-limit extension to all modules is (T,F).

**Theorem.** Suppose G∈F has uncountable dimension over ℂ and G/U∈T for some finite submodule U. For every ε>0 there is a composition vector d such that uncountably many pairwise nonisomorphic modules of vector d are stable of slope s=θ(d)/ℓ(d) with 0≤s<ε. Consequently θ is in the closure of the missing rational weights. The hypothesis on G/U holds for every nonzero finite U if G is almost torsion.

For an arbitrary small torsion pair, even one which is not numerical, existence of such a G of uncountable dimension forces E-infinitude. Conversely every E-infinite algebra over ℂ has an uncountable-dimensional almost torsion module at a rational weight. Thus E-finiteness is equivalent to every simple of every large HRS heart induced from finite modules having at most countable-dimensional ordinary cohomology. The condition can equivalently be tested on all shifted F-objects that are finitely generated in those hearts.

## Bounding the dimension using maps from finite modules

Here is a counting observation for any field. Suppose Z is covered by images of finite modules filtered by members of a countable set of finite modules B and that dim Hom_A(B,Z)≤ℵ₀ for each B in the set. Then dim Z≤ℵ₀.

Put Z₀=0. Given Zₘ, take Zₘ₊₁/Zₘ to be the sum of the images of all maps B→Z/Zₘ from the specified modules. At a countable-dimensional stage, each such Hom space has at most countable dimension by the exact sequence

    Hom(B,Z) → Hom(B,Z/Zₘ) → Ext¹(B,Zₘ).

The last space has at most countable dimension by a finite projective presentation. The images of a basis of each Hom space span all its images, and their sum over the countable set of B is countable-dimensional. Finally a map from a length-m filtration by the specified modules has image in Zₘ, by induction on its stages. Their union is Z.

For a general small torsion pair (t,f), every finite t-object is filtered by objects of t having no nonzero proper t-subobject, by taking such a subobject of least length and passing to its quotient. These objects are bricks, since the image of a nonzero endomorphism is again in t. All objects in T are unions of finite t-objects. For Z=G/U as in the theorem and B∈t the space Hom(B,Z) embeds in Ext¹(B,U) by Hom(B,G)=0, hence is finite-dimensional. If A is E-finite there are countably many finite bricks up to isomorphism, since it is brick-discrete. The counting observation gives dim G≤ℵ₀. It also works with any countable-dimensional U, using countable bounds throughout.

A shifted object G[1] is finitely generated in the large heart precisely when G/U∈T for some finite U⊆G. Indeed G[1] is the directed colimit of the U[1]. Finite generation means one of these maps is epic, which by tilted cohomology of the inclusion is precisely G/U∈T. Conversely U[1] is finitely presented, so an epic image is finitely generated. The unshifted simples of the large heart are finite: an unshifted torsion object is a union in the heart of its finite t-submodules. Simplicity forces one of them to be the whole object. The remaining simples are precisely the shifted almost torsion modules. In E-infinite type some rational weight is missing and has a generic almost torsion module by [the existence theorem](2026-11-25-224528-generic-almost-torsion-bricks-at-missing-rational-weights.md). Its dimension over ℂ is uncountable: its infinite-dimensional endomorphism division ring contains ℂ(x), and acts faithfully on every nonzero generator of a one-dimensional subspace over that ring. [The cardinality argument at a rational cut](2026-11-28-133104-stable-families-at-the-prescribed-missing-weight.md).

## Stable factors in a one-sided slope interval

Return to a real numerical θ and Z=G/U. We may take U≠0. Enlarging U by finitely many elements keeps the quotient in T. For every finite submodule L⊂Z its preimage in G is finite and has strictly negative θ-value. Hence θ([L])<−θ([U]). In particular each submodule L in the weak torsion class of θ−εℓ satisfies

    εℓ([L]) ≤ θ([L]) < −θ([U]).

There is a largest finite submodule of Z in this class: the finite submodules in question are closed under sums and their lengths are bounded because ℓ is strictly positive on the finitely many ordinary simple types. Replace U by the preimage of this largest submodule. Now Z=G/U has no nonzero finite submodule in the weak torsion class of θ−εℓ, since its preimage would be a larger finite extension in that same class.

This Z is still a union of finite t-submodules. The Harder–Narasimhan factors for slope θ/ℓ in each such module all have slopes in [0,ε). The last factor is a quotient and has nonnegative weight by membership in t. If the first factor had slope at least ε, that factor, being a semistable submodule, would belong to the forbidden weak torsion class. A Harder–Narasimhan filtration exists here by successive maximal slopes among finite submodule vectors, and its semistable factors have finite Jordan–Hölder filtrations at their slopes. Thus Z is covered by modules filtered by slope-stable bricks from that interval. Every such brick B belongs to t. As before Hom(B,Z) embeds in Ext¹(B,U). The counting observation forces uncountably many isomorphism types of these stable bricks. There are countably many composition vectors, so some fixed d has uncountably many types. They all have the same slope s determined by d.

Put v=θ−sℓ. The chosen bricks are v-stable. For this fixed d, the union of the proper nonzero submodule vectors occurring in the family is finite. Each gives a strict negative inequality at v. Rational weights are dense in the rational hyperplane d^⊥, so v admits arbitrarily close rational weights preserving all these inequalities. At each of them the fixed family is stable, and the weight is missing by silting reduction. Since 0≤s<ε and ε is arbitrary, these rational missing weights approach θ. The one-sided conclusion about slopes does not require θ or ℓ to be rational.

In a proposed E-finite counterexample, any missing real weight with an uncountable-dimensional almost torsion module would therefore give a contradiction nearby. The existence result at a missing real weight guarantees an infinite-dimensional module. Countably infinite-dimensional almost torsion modules with scalar endomorphisms occur at irrational slopes even for the three-arrow Kronecker quiver. [Explicit examples at irrational slopes](2026-11-18-120110-irrational-almost-torsion-bricks-for-the-three-arrow-kronecker-quiver.md).
