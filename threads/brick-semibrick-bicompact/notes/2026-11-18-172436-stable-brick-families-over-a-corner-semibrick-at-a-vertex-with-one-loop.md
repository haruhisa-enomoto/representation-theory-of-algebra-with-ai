# Stable brick families over a corner semibrick at a vertex with one loop

Date: 2026-11-18T17:24:36+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be basic over an algebraically closed field, i a primitive
vertex, e=1−eᵢ, B=eAe and R=A/AeA. Let V₁,…,Vₖ be a finite
B-semibrick stable at one integral weight θ, with linearly
independent ordinary composition vectors. These two conditions
hold for any semibrick of a brick-finite B. Write
Wⱼ=J(Vⱼ)/I(Vⱼ), the R-module at i measuring the difference
between coinduction and intermediate extension.

**Theorem.** Suppose i has at most one ordinary loop. Among the
A-bricks cogenerated at e with restriction in add(V₁⊕⋯⊕Vₖ) there
are finitely many isomorphism classes or a fixed-vector infinite
family stable for one integral A-weight. The alternative is decided
as follows. A nonuniserial Wⱼ gives a family. Otherwise discard
the zero Wⱼ and put hⱼ=dim Wⱼ. A family exists precisely when at
least one of the following holds:

- at least four coefficients remain;
- one coefficient has length at least four;
- two different coefficients have length at least two;
- at least three remain and one has length at least three.

The dual criterion uses generated lifts and the induction kernels.
In particular, if B is brick-finite and infinitely many A-bricks
have pairwise Hom-orthogonal brick summand types on restriction to B,
then A satisfies stable brick Brauer–Thrall II. This permits any
nilpotence index for the ordinary loop and arbitrary relations with
the other vertices.

## Quotients of the coefficients and ordinary stability

Write M=⊕ Vⱼ⊗Eⱼ, with nⱼ=dim Eⱼ. A cogenerated lift of M is the
inverse image X of an R-submodule U inside coinduction. Equivalently,
choose a surjection

    f: ⊕ Wⱼ⊗Eⱼ → N,                    U=ker f.

Its maps are the tuples of linear maps gⱼ:Eⱼ→E'ⱼ and an R-map
c:N→N' satisfying cf=f' (⊕1⊗gⱼ). Indeed the gⱼ give all B-maps
between the restrictions, and preservation of the kernels is
equivalent to existence of the unique c. [Corner morphisms and
the single-brick framing](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#one-corner-brick-with-arbitrary-loops-at-the-deleted-vertex).
A zero coefficient on an occurring type only gives a brick when
that type accounts for the entire restriction with multiplicity one:
its summand projector, and for powers all its multiplicity maps,
preserve U.

Let aⱼ be positive rational numbers with Σ aⱼ nⱼ=dim N. Suppose
that, for every tuple of subspaces Hⱼ⊆Eⱼ that is neither all
zero nor all full,

    dim f(⊕ Wⱼ⊗Hⱼ) > Σ aⱼ dim Hⱼ.                                (1)

Then X is stable for one weight depending only on the aⱼ, ordinary
dimensions and θ. Put dⱼ=dim eᵢI(Vⱼ), wⱼ=dim Wⱼ. By independence
choose a rational B-weight χ with χ[Vⱼ]=aⱼ−dⱼ−wⱼ. Give i weight 1
and the other vertices weight mθ+χ, clearing denominators at the
end. The total weight is zero. A nonzero submodule Z has eZ≠0 and
θ[eZ]≤0 since M is semistable. At strict inequality take m large,
uniformly for every submodule of the fixed ordinary vector. At
equality eZ=⊕ Vⱼ⊗Hⱼ inside M, since the Vⱼ are distinct simples
in the θ-semistable category. Restricting inside J(eZ) bounds the
i-dimension of Z by

    Σ(dⱼ+wⱼ) dim Hⱼ − dim f(⊕Wⱼ⊗Hⱼ).

The bound uses additivity of I and the intersection U∩(⊕Wⱼ⊗Hⱼ).
Now (1) gives strict negativity. When all Hⱼ are full a proper Z
must lose dimension at i. This proves the weight assertion.

There is a consequence for any number of ordinary loops at i.
Suppose two of the Wⱼ have a common nonsimple quotient N. Choose
surjections p,q onto N and let their source multiplicities both
be one. For a nonscalar b∈End_R(N) consider fλ=(p,(1+λb)q) for
the infinitely many λ with 1+λb invertible. Such b exists because
every nonsimple module over a split local algebra has a nonzero
noninvertible map through its common simple top and socle. A map
between parameters must act by a scalar on N, by surjectivity of
p. Comparison on the other summand forces it to vanish at distinct
parameters and leaves precisely scalars at equal parameters. Both
individual source images are N, so (1) holds with a₁=a₂=dim(N)/2.
This gives a common stable family.

Likewise a common nonsimple submodule N of W₁,W₂ suffices. For
embeddings j₁,j₂ use the submodule given by the graph
x↦(j₁x,j₂(1+λb)x). Its intersection with either individual
coefficient is zero, and the same comparison gives scalar
endomorphisms and zero maps between distinct parameters. Apply (1)
to the quotient by this graph, with aⱼ=wⱼ−dim(N)/2. Both numbers
are positive and each individual source maps with rank wⱼ. Thus
if the nonzero coefficients are uniserial and there is no stable
family, any two of length at least two must have different
length-two tops and different length-two socles as R-modules.

## Explicit families for a single loop

Here R=k[t]/(tˡ) for some l≥1, because its radical modulo its square
has dimension at most one. A nonuniserial Wⱼ has infinitely many
submodules of one dimension: some subquotient contains two copies
of the R-simple in its socle and the lines lift to submodules.
These lifts over Vⱼ are stable by the [single-brick stability
test](2026-11-18-170245-corner-restriction-and-the-top-socle-multiplicities-of-large-bricks.md#the-fibres-over-one-corner-module).
Thus take each nonzero Wⱼ=k[t]/(tʰʲ). A map Wⱼ→N is determined
by the image of 1, which must be killed by tʰʲ.

For four nonzero coefficients take Eⱼ=k and N=k² with t acting by
zero. Send the four generators to (1,0),(0,1),(1,1),(1,λ) with
λ∉{0,1}. Maps fixing the first three lines act by a scalar, and
the fourth distinguishes the parameters. Give all four sources
aⱼ=1/2. Every pair of lines spans N, so (1) holds for every proper
subset.

For h₁≥4 take E₁=k² and N=k[t]/(t⁴), sending the two generators
to 1 and t+λt³. A multiplier taking their span into the span at μ
has the form a+b(t+μt³). The coefficient of t² gives b=0
and then a(λ−μ)=0. For a₁=2, every nonzero line of generators
has R-image of length three or four. This verifies (1).

If two hⱼ are at least two, both Wⱼ have the quotient k[t]/(t²).
The preceding two-source construction gives the stable family.

For the remaining infinite case choose three coefficients with
h₁≥3. Take E₁=k², E₂=E₃=k and N=k[t]/(t³)⊕k. At the first source
send the two generators to (1,0) and (t,λ); at the second and third
send them to (0,1) and (t²,1). Take λ≠0. The first source already
generates N. Every endomorphism of N acts by

    (v,y) ↦ ((a+bt+ct²)v+dt²y, p v̄+q y),

where v̄ is the constant term. Preserving the last two lines forces
d=0 and a=q. Sending (1,0) into the plane of the first source at μ
gives c=0 and p=μb. The image of (t,λ) then gives b=0 and
a(λ−μ)=0. Thus maps between distinct parameters vanish and the
endomorphisms at each parameter are scalars.

Use a₁=3/2 and a₂=a₃=1/2. With H₁ zero the two short sources give
independent lines. With H₁ full the image is all of N, and the
inequality holds for every proper choice of the other sources.
For H₁ a line its generator image has length three if the constant
coefficient of v is nonzero and length two otherwise. In both cases
its socle is the line of (t²,0), distinct from either short source
line. With one or both short sources the image therefore has dimension
at least three, strictly greater than 2 or 5/2. With neither it
has dimension at least two, greater than 3/2. All these families
have a fixed vector and satisfy (1).

## Finiteness in the other cases

Write s for the number of nonzero coefficients, L for their maximum
length, and b_d for the number of Jordan blocks of N of length at
least d. Surjectivity forces N to have Loewy length at most L.
The endomorphism kernel on the space of all f has dimension one
for a brick. Since dim End_R N=Σ b_d² and
dim Hom_R(Wⱼ,N)=Σ_{d≤hⱼ} b_d, this gives

    1 ≥ Q = Σ nⱼ² + Σ b_d² − Σⱼ nⱼ Σ_{d≤hⱼ} b_d.

In the remaining nonempty cases s,L≤3, at most the first source
has length greater than one, and (s,L)≠(3,3). Put x=n₁ and y=b₁.
Then Q is the sum of the squares (nⱼ−y/2)² for j>1 and
(b_d−x/2)² for d>1, together with

    (5−L)x²/4 + (5−s)y²/4 − xy.

This last form is positive definite because (5−L)(5−s)>4.
Consequently there are only finitely many arrays and Q=1 for
any nonzero brick array. For each array the R-module N is fixed
up to isomorphism. The orbit of a brick under Aut_R(N)×∏GL(Eⱼ)
has dimension dim End_R(N)+Σ nⱼ²−1, precisely the dimension of
the affine map space because Q=1. Its stabilizer is the scalar
units. Such an orbit is open and there is at most one in that
irreducible space. This proves finiteness, including all choices
with zero multiplicities. If B is brick-finite one can fix the
summand types and the orientation on an infinite subfamily.
Dualizing exchanges generated and cogenerated lifts, giving the
stated corollary.

## Projective and injective summands at a vertex with loops

For any i and a cogenerated brick X with W(eX)≠0, let T consist
of the B-labels whose projective cover and injective envelope
both occur in eX. The [split summand argument](2026-11-18-172207-projectives-and-injectives-in-a-brick-restriction-at-a-loopless-vertex.md#evaluation-on-a-projective-summand-of-the-maps-out-of-i)
still embeds ⊕ₜ∈T eₜD as a vector-space summand of W(D), naturally
in D. Right multiplication on eAeᵢ need not preserve the chosen
splitting; all that is used here is the dimension lower bound.
In particular W(Sₜ)≠0 for each t∈T. Its R-socle gives
Ext¹_A(Sᵢ,Sₜ)≠0 by the [split restriction formula](2026-11-18-171924-extensions-split-on-a-corner-and-commutative-endomorphism-actions.md#extensions-with-a-split-restriction).
Four such labels give an ordinary four-arrow star quotient, hence
a stable family (also the four-line construction above, valid for
arbitrary R). In the generated orientation all four arrows reverse.
Thus even with unrestricted loops, every minimal brick-infinite
algebra with at least five simples and a selfinjective complementary
corner at a vertex has a common-weight stable family: all
projective-injectives occur on restriction for all but finitely
many bricks by the cited summand argument.

With at most one loop, apply the complete criterion above to any
jointly stable corner semibrick with independent classes. If there
is no A-stable family, each member V has Σₜ∈T dim eₜV≤3; two distinct
members cannot both have this sum at least two, and a member with
sum three cannot occur together with two others meeting T. The
same conclusion in the generated orientation follows by field
duality. For a brick-finite selfinjective B and a faithful
restriction we may take T to consist of all B-vertices, so the
sums in these tests are the ordinary lengths of its bricks.
