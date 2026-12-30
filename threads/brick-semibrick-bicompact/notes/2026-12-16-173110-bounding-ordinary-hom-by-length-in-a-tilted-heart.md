# Bounding ordinary Hom by length in a tilted heart

Date: 2026-12-16T17:31:10+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Let B be a finite-dimensional algebra over an algebraically
closed field. For a functorially finite torsion class v write
w=v^⊥ and let L be length in the finite heart H=w[1]*v.
For every ordinary finite module Z put

    λ(Z) = L(t_v Z) + L((f_v Z)[1]),

using its torsion submodule and torsion-free quotient. This
is total H-cohomology length. Thus it satisfies all three
triangle inequalities in a short exact sequence. In addition,
for any ordinary map a:X→Y,

    λ(ker a) + λ(coker a) ≤ λ(X)+λ(Y).                          (1)

Indeed the left side is exactly the total H-cohomology length
of the cone. In the triangle with outer terms (ker a)[1] and
coker a the cohomology degrees are respectively {−1,0} and
{0,1}, with all connecting maps zero.

## Hom

Suppose for each nonzero Z of λ(Z)≤r that every module of the
same ordinary composition class receives a nonzero map from Z.
For l=λ(X), m=λ(Y) with l+m≤r,

    hom_B(X,Y) ≤ lm(l+m).                                        (2)

In particular no cutoff is needed for an E-finite algebra by
[Claim 9](../CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction).
For X,Y both in v or both in w we have the better bound lm by
the length calculation in H. The same bound holds for
ext¹_B(Y,X) when Y∈v and X∈w.

Filter the two torsion pieces on each side by ordinary
relative simples for (v,w). For the v part take successively
a minimal nonzero submodule in v and pass to the quotient.
Every proper submodule of that factor is in w. Use the dual
construction for w. In each of these filtrations λ is additive.
By subadditivity of Hom dimensions and summing the products
of lengths it therefore suffices to prove (2) for X a negative
relative simple in w and Y a positive relative simple in v.

These are bricks and each nonzero X→Y is monic or epic by
the tests on proper images. Equality of sizes is impossible
for a nonzero map. First assume that all the nonzero maps
are monic, and fix one such b. Write C_a=Y/aX for any such
map a. These modules all lie in v with length l+m in H, by
the exact sequence Y→C_a→X[1] in H. The equal-class hypothesis
gives a nonzero map C_a→C_b. Thus every nonzero a is killed
by some nonzero q:Y→C_b. We have

    hom(Y,C_b) ≤ 1+ext¹(Y,X) ≤ 1+lm.

The image of q is in v as a quotient of Y. It is a subobject
of C_b in H, since its ordinary cokernel is in v. Also ker q
is in w by the proper-submodule test. Thus

    L((ker q)[1]) = L(im q)−m ≤ l.

If the inequality is strict then hom(X,ker q)≤l(l−1). Otherwise
q is epic, ker q has the ordinary size of X and every nonzero
map X→ker q is an isomorphism, so hom(X,ker q)≤1.

The incidence of lines [q] and maps a with qa=0 has base of
dimension at most ext¹(Y,X) and fibers of dimension at most
max(1,l(l−1)). Projection to the a space is onto. This gives

    hom(X,Y) ≤ ext¹(Y,X)+max(1,l(l−1)) ≤ lm(l+m).                (3)

When the nonzero maps are epic, dualize. This uses the
equal-class test on the ordinary kernels, in w of λ=l+m.
Both directions between any two kernels are available.
In (3) the maximum now uses m in place of l.

## Uniformity along lower sequences

Use the [minimum model of Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
and any [lower sequence](2026-12-16-171203-the-two-sided-socle-in-chambers-approaching-a-strict-cut.md)
v⊂t eventually containing every fixed member of t. For each
fixed r, T∈t, V∈f=t^⊥, eventually

    λ(Z)≤r   ⇒   Hom(T,Z)=0=Hom(Z,V).                             (4)

Indeed the limiting heart f[1]*t has no simple objects. A fixed
nonzero object there has filtrations of arbitrarily many nonzero
factors. Every fixed such filtration is exact in H eventually,
since its finitely many terms and factors belong to H eventually
and the triangles are unchanged. In particular every fixed
nonzero quotient of T has length tending to infinity, as does
every shifted nonzero submodule of V. This is uniform on these
quotients and submodules. All the quotients lie in v once T does,
all the submodules in w, and the length in either case depends
only on the class in ordinary K₀, with only finitely many classes
to consider.

Now a nonzero map from T gives an image in v inside t_v Z, a
subobject there in H. A nonzero map to V gives an image in w
which after shifting is a quotient of (f_v Z)[1] in H. Both
contradict this length divergence. This proves (4). Taking
V=N₀ for K={}^⊥N₀ gives the equal-class hypothesis above by
[Claim 109](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md).
Thus (2) holds eventually at every fixed cutoff.

## A category of sequences

One consequence is a Hom-finite abelian category over the
ultrapower field for each nonprincipal ultrafilter on the
sequence. Take the full subcategory of the ultraproduct of the
ordinary module categories on sequences with uniformly bounded
λ on an ultrafilter set. It is closed under kernels, cokernels
and extensions by (1) and the triangle inequality. Its Hom
spaces are finite dimensional by (2). If nonzero objects have
the same class as sequences of ordinary composition vectors,
there is a nonzero morphism between them in each direction by
(4). In particular this applies to equality in the Grothendieck
group of this category.

Its Grothendieck group is free of rank the number n of simples
of B. In fact choose a numbering of the simples of each H,
stabilizing the signs on an ultrafilter set. Their signed
ordinary classes form a basis at each index. Ordinary class
in these bases gives a homomorphism to ℤⁿ since the coordinates
are bounded. The sequences of underlying simple labels give
the signed unit vectors. To see generation, filter t_v Z and
(f_v Z)[1] by heart simples in H, using at most λ(Z) steps.
For each term E of those filtrations the two ordinary cohomology
modules have total λ equal to L(E), by the canonical exact
sequence in H. The ordinary cohomology exact sequences of the
filtration triangles therefore give the required relations in
the sequence category. The number of steps and list of factor
indices can be taken constant on an ultrafilter set.

This does not give ordinary finite length in the sequence
category. The bound controls λ and Hom, with no corresponding
bound here on all extension dimensions.
