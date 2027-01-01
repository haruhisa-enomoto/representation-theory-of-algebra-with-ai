# Five-dimensional symmetric test and four successive modules for wildness

Date: 2027-01-01T09:54:51+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be finite dimensional over an algebraically closed
field k. Use finite right modules. A single algebra tests
the version of [Atlas Conjecture 2.10](../../fd-atlas-problem-resolution/status/FDA23-010.md)
in which the prescribed endomorphism quotients admit
algebra sections. For the test itself even an algebra
projection can be dropped.

Put

    B = k[x₀,x₁,x₂] / (xᵢxⱼ for i≠j, x₀²−x₁², x₀²−x₂²).

It has basis 1,x₀,x₁,x₂,z where z=x₀² and z annihilates
all xᵢ. Taking the coefficient of z gives a nondegenerate
symmetric multiplication pairing. Thus B is symmetric over
every k, including in characteristic two.

**Theorem.** The following are equivalent.

1. A is wild.
2. Every finite algebra is a split quotient of End_A(M)
   by a nilpotent ideal, with M allowed to vary.
3. B admits a unital algebra embedding into some End_A(M)
   for which B is a direct summand **as a B-bimodule**.
4. Some End_A(M) contains three elements a₀,a₁,a₂ such that
   aᵢaⱼ=δᵢⱼ z′ with

       z′ ∉ Σᵢ [aᵢ,End_A(M)].

   Here the brackets denote the images of the commutator
   maps. The condition uses their sum as vector spaces.
5. There are finite A-modules L,M,N,P, with maps

       L  ──xᵢ──▶  M  ──yⱼ──▶  N  ──wᵢ──▶  P,       0≤i,j≤2,

   such that for some u:L→N and v:M→P

       yⱼ xᵢ = δᵢⱼ u,      wᵢ yⱼ = δᵢⱼ v.

   There are linear forms λ on Hom_A(L,N) and μ on
   Hom_A(M,P) with λ(u)=μ(v)=1 and

       λ(h xᵢ) = μ(wᵢ h)      for all h:M→N and 0≤i≤2.            (1)

The last condition permits unrelated modules at all four
positions. In the test by just B, the embedding can be
required on an indecomposable M, by (2) and locality of B.
These results leave open the implication from arbitrary
nilpotent-kernel quotients without sections.

## Proof

The implication 1⇒2 is the
[finite-control theorem](2027-01-01-093905-every-wild-algebra-over-an-algebraically-closed-field-is-finitely-controlled-wild.md).
For 2⇒3 use a section and its corresponding retraction.
For 3⇒4 take the three images of the variables. The
bimodule retraction followed by the z-coefficient is a
linear form taking z′ to 1 and killing the specified
commutators, since B is commutative. For 4⇒5 take all
four modules equal and use aᵢ for all three families of
maps. Take for both forms a linear functional 1 on z′
and zero on the indicated sum.

For 5⇒1, consider the functor from mod A to three-arrow
Kronecker modules

    F(X) = ( Hom_A(M,X), Hom_A(L,X);  h ↦ h xᵢ ).

It is additive but need not be exact. We show that each
Kronecker diagram (V,V;B₀=1,B₁,B₂) splits off F(X) for
an X of dimension at most (dim N)(dim V).

Take for X the image of

    g=Σⱼ yⱼ⊗Bⱼ : M⊗V → N⊗V,

and write g=q p with p onto X and q its inclusion. The
map from V to Hom_A(M,X) induced by p, together with the
map from V to Hom_A(L,X) induced by p(x₀⊗1), gives a
morphism of diagrams to F(X). Indeed g(xᵢ⊗1)=u⊗Bᵢ so
injectivity of q gives the arrow equations. In the other
direction use

    h:M→X  ↦ (μ⊗1)((w₀⊗1) q h),
    t:L→X  ↦ (λ⊗1)(q t).

These are V-valued, using the canonical Hom identifications
for a vector-space tensor factor. For compatibility with
arrows we have

    (λ⊗1)(q h xᵢ) = (μ⊗1)((wᵢ⊗1) q h)
                   = Bᵢ (μ⊗1)((w₀⊗1) q h).

The first step uses (1), and the second follows by composing
(wᵢ⊗1) q with the epimorphism p, which gives v⊗Bᵢ.
The two composites on V are identities by the normalization
of λ,μ. This proves the splitting.

Here are details that the summand statement forces wildness.
For d-dimensional modules write m(d) for the maximum
dimension of a constructible indecomposable stratum with
given orbit dimension s, minus s, taking the maximum over
s as in §1 of the linked proof. Omit empty strata. Let
n=dim V, and vary B₁,B₂ in the nonempty open of pairs
generating the full matrix algebra. The diagrams are
indecomposable and their simultaneous-conjugacy orbits
have dimension n²−1. By Krull–Schmidt each such diagram
splits off F(Y) for an indecomposable A-module Y of some
dimension d≤(dim N)n.

On each d,s stratum the incidence of such a summand with
a pair is constructible. This follows from the linear Hom
equations and rank strata to choose bases, then matrices
for a section and retraction. For a fixed Y the fiber is
a finite union of pair orbits, by Krull–Schmidt again.
For a fixed pair each nonempty fiber contains a whole orbit
of dimension s. Thus the dimension covered in the pair
space on this stratum is at most m(d)+n²−1. There are
only finitely many strata for the given n and the total
dimension to cover is 2n². Consequently

    max_{d≤(dim N)n} m(d) ≥ n²+1.

Using this bound in place of the wildness hypothesis in
§1 of the finite-control proof, the rest of that argument
constructs a controlled representation embedding. This
completes the equivalence without a dichotomy input.

## More general bimodule retractions

For any B embedded unitally in R=End_A(M) with B-bimodule
retraction ρ, every submodule Y of Bⁿ which is a kernel
of some map f:Bⁿ→Bᵐ occurs as a B-summand of Hom_A(M,X)
for dim X≤n dim M. Indeed identify Bⁿ with the corresponding
columns of endomorphisms of M, and let X⊂Mⁿ be the sum of
the images of the columns belonging to Y. This gives a
B-linear inclusion Y→Hom_A(M,X). Every map M→X as a
column over R is killed by f, because the action of f
already kills X. Applying ρ entrywise therefore gives
a column in Y and a retraction. This is the trace method
of Cabanes in the form used for symmetric algebras by
Qiyue Tang, [hexagon:2612.00452v1](https://hexagonmath.org/2612.00452v1),
Part III, Four_Problems_in_Algebra.tex lines 2829–2939,
with a summand conclusion to accommodate the larger
endomorphism algebra.

In particular an embedding with bimodule retraction of
**any** wild self-injective B forces A wild. Indeed all
finite B-modules embed in finite free modules with rank at
most a fixed multiple of their dimension, and their
cokernels embed in free modules too. Thus all are kernels
as required. Apply the same incidence argument to a
wildness embedding into mod B, with Hom_A(M,−) restricted
to B as the additive functor. One may again use the
three-arrow diagrams of the proof as input, since the
wildness embedding is algebraic there and preserves and
reflects the required isomorphism classes.
