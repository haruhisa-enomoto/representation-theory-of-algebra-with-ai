# Splitting the regular module from a large corner coefficient

Date: 2026-11-18T18:08:36+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let L be a brick of a generating corner of a finite-dimensional
algebra A and let R be an indecomposable of a cogenerating corner,
over an algebraically closed field. Write F=End(R), f=dim F and V
for the F-module of rows Hom_{vAv}(vAu⊗_{uAu}L,R), with postcomposition
as the action. Write v₀=dim V. Consider the A-bricks whose restrictions
are powers Lˢ,Rᵗ and which are generated and cogenerated on the two
indicated corners.

**Theorem.** If F is Frobenius, infinitely many such bricks give an
infinite semibrick of one ordinary dimension vector, for every V.
For arbitrary F the same conclusion holds provided

    v₀ > f(1+f b),
    b = max(dim Ext¹_F(k,F), dim Ext¹_{Fᵒᵖ}(k,Fᵒᵖ)).

Here k denotes the unique simple on the indicated side. The result
also applies to the cogenerated subspace lifts of powers of one
indecomposable after a loopless vertex deletion, with V its
coinduction quotient. No brick lift on a single copy is required in
the deletion statement.

## An embedding of regular modules

Suppose the algebra has finitely many bricks of each ordinary
dimension vector. With unbounded input there are arbitrarily large
s,t with an open orbit of admissible brick matrices in Mat_{t,s}(V).
The orbit dimension gives

    s²−v₀st+ft² = 1.                                                 (1)

If v₀²<4f the positive definite form bounds the sizes. Otherwise
write α₋≤α₊ for the positive roots of r²−v₀r+f. Every ratio
s/t from (1) lies outside their closed interval. Pass to one side
along a subsequence. On the large side take the k-annihilator of
the injective column kˢ→Vᵗ, which gives a brick with coefficient
V* over Fᵒᵖ and new source multiplicity v₀t−s. The reflected
multiplicity is positive for all large sizes by (1).
[Column reflection and its action on Hom](2026-11-18-180651-reflecting-arbitrary-free-corner-coefficients-and-their-duals.md#open-orbits-and-two-changes-of-sizes).

We may thus use an acting algebra B and a left module W equal to
(F,V) or (Fᵒᵖ,V*), and rename the resulting sizes s,t. They
satisfy (1) and r=s/t<α₋. For any brick matrix (zⱼᵢ) at this size
there is an injective left B-module map

    Bᵗ → Wˢ,      (hⱼ) ↦ (Σⱼ hⱼ zⱼᵢ)ᵢ.

A nonzero kernel vector would supply one row of a nonzero matrix
on the target annihilating the entire brick matrix. It would give
an endomorphism whose scalar source map is zero. Write Q for the
cokernel of this injection. From (1) we know its exact dimension:

    dim Q = v₀s−ft = (s²−1)/t.                                    (2)

## Frobenius endomorphisms

Suppose B is Frobenius. Its regular left module is injective, so
the embedding splits. Decompose W=Bᵉ⊕N with N having no regular
summand, and put w=dim N. Krull–Schmidt gives t≤es. In particular
e≥1. If w≥1 then v₀=ef+w≥f+1. The quadratic r²−v₀r+f is
nonpositive at 1, so α₋≤1. Hence

    t/s > 1/α₋ = (v₀−α₋)/f ≥ e.

This contradicts the splitting. Consequently W is free. In the
original orientation either V is projective or V is injective,
depending on whether the annihilator was taken. In both cases
the [reflection theorem for free modules and their duals](2026-11-18-180651-reflecting-arbitrary-free-corner-coefficients-and-their-duals.md)
excludes the unbounded sequence in a brick-discrete algebra. This
proves the first assertion since F is Frobenius exactly when its
opposite is.

## The defect when regular copies need not split

For any B, decompose W=Bᵉ⊕N as above and put b_B=dim Ext¹_B(k,B).
The embedding defines an extension class in Ext¹_B(Q,B)ᵗ.
After a scalar change of basis on Bᵗ, at most dim Ext¹_B(Q,B)
coordinates are nonzero. Projection to all the zero coordinates
extends to a map on Wˢ, by the connecting homomorphism for the
extension. Thus at least t−dim Ext¹_B(Q,B) copies of B split off
Wˢ when this number is positive. Since the composition length of
Q equals dim Q, the long exact sequences for a composition series
give dim Ext¹_B(Q,B)≤b_B dim Q. We obtain

    t ≤ es + b_B (s²−1)/t.

Divide by s, multiply by f and use v₀=f/r+r−1/(st) from (1).
The residual nonprojective dimension satisfies

    w = v₀−ef ≤ (1+fb_B)(r−1/(st)) < (1+fb_B)α₋.                  (3)

If w≥1 then α₋>1/(1+fb_B). The function x↦f/x+x decreases
strictly on (0,√f], with α₋≤√f. Therefore

    v₀ = f/α₋+α₋ < f(1+fb_B)+1/(1+fb_B).

The right side is at most f(1+fb_B)+1, which gives the claimed
integer bound v₀≤f(1+fb_B) whenever W is not free. A free W is
already excluded on unbounded input by the reflection theorem.
Using the larger of the two side-dependent values gives the
stated criterion in the original orientation.

## The maps out of an open brick orbit

There is a further restriction on the cokernel in (2) which is
valid on either side of the interval. Fix a formal brick matrix
Z of positive size (s,t) satisfying (1), and use the regular-module
embedding above in its current orientation. Assume s>1. With
π:Wˢ→Q the quotient map, write πᵢ:W→Q for its restriction to
coordinate i. For each w∈W define

    D(w):kˢ→Q,          (xᵢ) ↦ Σᵢ xᵢπᵢ(w).

These linear maps form a stable Kronecker representation of
dimension (s,dim Q), with one arrow for each basis vector of W
and weight (dim Q,−s). To see this, let Z′ have sizes s′,t′.
After choosing its scalar map a:kˢ→kˢ′, a morphism Z→Z′ exists
precisely when each row of Z′a is in im(Bᵗ→Wˢ), and its B-matrix
is then unique. Equivalently a is in the kernel of the t′ by s′
block matrix with entries D(z′ⱼᵢ). At Z′=Z this kernel is the
line of scalar identities. For any proper nonzero X⊂kˢ, the
subspace of scalar matrices whose row vectors lie in X contains
no nonzero identity. Restriction to this subspace is therefore
injective and gives

    s dim X ≤ t dim Σ_{w∈W} D(w)X.

Since dim Q/s=s/t−1/(st), all these proper subspaces satisfy the
strict stability inequality. At X=kˢ the images span Q by
surjectivity of π. Target-only subrepresentations also have
strict negative weight.

In particular, suppose Z and Z′ are two formal bricks at sizes
(s,t) and (s′,t′) each satisfying (1), with s>1. Their exact
morphism dimension is

    dim Hom(Z,Z′) = max(0, ss′+f tt′−v₀s t′).

Indeed the block matrices D(z′ⱼᵢ) are independently variable.
If ss′≤t′ dim Q their matrix space has no shrunk subspace, by
the source stability inequality and contraction against the
multiplicity space. If ss′≥t′ dim Q the dual space has no shrunk
subspace, by the dual semistability inequality. A full-rank
evaluation exists after multiplying s′,t′ by a common order h,
by the rectangular tensor blowup criterion. At those sizes
Z′ repeated h times itself has an open orbit: its endomorphisms
have dimension h², which is exactly h²q(s′,t′). The open orbit
therefore intersects the maximal-rank open set. Hom into this
direct sum has dimension h times the dimension into Z′, proving
the formula by (2). [Rectangular matrix substitutions](2026-11-18-123402-extension-spaces-of-embedding-pencils-and-finite-brick-families.md#matrix-substitutions-and-the-finite-conclusion).

## One deleted vertex

For a loopless deletion, let R be the fixed indecomposable on the
remaining corner and V its coinduction quotient at the deleted
vertex. A cogenerated lift over Rᵗ is specified by a subspace of
Vᵗ. Taking a basis gives exactly an injective column kˢ→Vᵗ with
the same two change-of-basis groups and the same matrix morphism
equations as above. At each pair of sizes the ordinary vectors
are fixed, so an infinite input in a brick-discrete algebra must
give the unbounded sequence in (1). [Subspace lifts and their
morphisms](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#submodules-over-the-corner).

The only rank condition here is injectivity, which is nonempty
precisely for s≤v₀t. At a free or cofree coefficient, the proof by
reflections therefore applies with the admissible interval [0,v₀].
The mutually orthogonal matrices produced at an interior ratio
meet this open condition and give two lifts in the same
Grassmannian family. The common-component criterion produces
an infinite semibrick of some fixed vector. For all other
coefficients the splitting argument and the bound (3) apply as
written. Duality also gives the result for generated lifts.
[Common-component criterion](https://arxiv.org/abs/2407.20877v2).
