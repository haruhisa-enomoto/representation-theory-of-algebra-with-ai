# Infinite predecessors, a simple ring with a canonical rank, and the continuous factor

Date: 2026-12-16T13:08:47+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use left modules over a field k. Let A be a split basic finite-dimensional
directed algebra with at least two vertices and S its vertex subalgebra.
Suppose F on all left modules is induced by a matrix substitution with
strictly positive multiplicity matrix T₀ (images of simples as columns).
Assume F is exact fully faithful and gives isomorphisms on first
extensions. This includes the [five-level self-embedding](2026-12-12-gorenstein-symmetry-simplified-proof.md).
Indeed there F acts on the heart even for the unbounded localization
and its full faithfulness gives these first extensions in the heart.

Let C=F A be the bimodule giving F and write C^m for its m-th tensor
power over A. Form the ordinary rings

    E_m = End_{right A}(C^m),        E = colim_m E_m,

with transitions by tensoring on the right with C. Thus E₀=A. The
rings are unital, although a transition need not be injective.
Write λ for the Perron eigenvalue of T₀, r for its positive right
eigenvector with entries summing to one, and ρ for a positive left
eigenvector. Distinguish the two. For the five levels, r is
proportional to the heights in the [rectangles on the torus](2026-12-16-122322-a-punctured-torus-for-the-entire-multiplicity-matrix.md),
while the [rank ρ](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md) is given by the widths.

**Theorem.**

* The map A→E is a ring epimorphism with Tor₁^A(E,E)=0. Its essential
  image by restriction is precisely the A-modules having arbitrarily
  many predecessors under F. It is a nonzero abelian category, and
  F is an autoequivalence there. No nonzero member has finite length
  over its endomorphism ring.
* The unique maximal proper two-sided ideal J of E is nilpotent.
  The factor E/J is simple and infinite-dimensional. It is the ring
  obtained by using operators detectable on the iterated simples.
  In the five-level example **J is nonzero**, and the epimorphism
  A→E/J has nonzero first self-Tor.
* E has exactly one normalized Sylvester matrix rank, with kernel J.
  Its completion after separation is the algebraic von Neumann
  continuous factor over k. If D is a finite rectangular matrix over
  A and rk_X D denotes the ordinary rank of its action on X, then

      rk D = lim_{m→∞} rk_{F^m X} D / dimₖ F^m X                       (1)

  for every nonzero finite X. The convergence is exponentially fast,
  uniformly in X for fixed matrix size. More precisely one has

      rk_{F^m X} D = λᵐ (ρ(X)/ρ(r)) rk D + O(θᵐ dimₖ X),             (2)

  for some θ<λ, with ρ evaluated on dimension vectors.
* The positive projective K₀ of E is the direct limit under T₀ᵗ.
  When T₀ is unimodular, its group pairs perfectly with K₀ of the
  coherent heart under the pairing at stage zero explained in §5.

The motivating comparison is the [algebra of operators on long labels](../../brick-semibrick-bicompact/notes/2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
and its [least Sylvester rank](../../brick-semibrick-bicompact/notes/2026-12-13-002435-ranks-on-the-simple-target-and-limits-along-negative-labels.md)
in the brick thread (Codex, `proved/agent`, there under a conditional
hypothesis). Here no conjectural failure concerning bricks is assumed.
The identical transition at each step and a sink of the quiver give
uniqueness and a quantitative approximation. The nilpotent ideal is
important for the first Tor assertion.

## 1. The limit category

Take the graph with T₀(i,j) edges written i←j. A path γ of length m
is written i₀←i₁←⋯←i_m and we call i_m the last label. The arrow
points opposite the order in which we append edges. As right modules,

    C^m = ⊕_γ e_{i_m} A,              n_{m,j}=# {γ : i_m=j}
                                            = (1ᵗ T₀ᵐ)_j.

Indeed these are the underlying multiplicity spaces of the iterated
substitution. As every label occurs, C^m is a finite projective
generator. Thus E_m is Morita equivalent to A and restriction to
A along A→E_m is exactly Fᵐ after this equivalence. In particular
restriction is fully faithful, so the action on a fixed A-module in
its image is unique. An object belonging to all these images has
compatible E_m-actions, by uniqueness, and hence an E-action.
Moreover all A-linear maps between such objects are E-linear.
This proves the ring epimorphism assertion, equivalently that
E⊗_A E→E is invertible, by the counit of extension and restriction.
The image is extension-closed since the image of each power is.
In particular Ext¹_A(E,D E)=0 for D E the k-dual of the right
regular E-module, as every such extension comes from one with
projective source over E. This is the dual of Tor₁^A(E,E).

The inverse of F on its image preserves the intersection by full
faithfulness and the existence of all further lifts. Nonvanishing
follows also from the unital matrix subrings in §2. If an object
of this intersection has finite length over its endomorphism ring,
all predecessors do too, and the vectors of lengths are related
by T₀. Indeed their endomorphism rings are identified and the maps
on multiplicity spaces are direct sums of the original maps. Positive
integral length increases strictly at every nonzero step. This
excludes such an object other than zero.

## 2. The scalar matrices and the nilpotent ideal

Let D_m=∏_j M_{n_{m,j}}(k) inside E_m using scalar entries between
paths of the same last label. This splits reduction modulo the
radical. Under the transition such entries repeat on identical
continuations. Thus D_∞=colim D_m is a unital ultramatricial subring
of E with injective transitions. Its matrix sizes tend to infinity.

If an element of E at any representing stage has nonzero semisimple
reduction, its two-sided ideal contains a diagonal matrix unit.
Indeed project onto the corresponding row and column. The entry
lies in e_i A e_i=k, so one has an actual nonzero scalar entry
there. At the next stage this unit has a copy at every label,
and the scalar matrices generate the whole identity from them.
Consequently any proper ideal consists of elements reducing to
zero at every subsequent stage. Such elements form an ideal J,
since one can compare them at a common stage and nonzero scalar
entries persist. This ideal is nilpotent, of exponent at most the
Loewy length of A, by multiplying at any common stage. This proves
the ideal assertions including J=rad E. The reductions at level m
are precisely evaluation on the n simple E_m-modules C^m⊗_A S_j,
which explains detection on iterated simples.

For the [original path requirements](2026-12-12-gorenstein-symmetry-simplified-proof.md#providing-the-paths)
there are elements that survive in E but not on those simple tests.
Take an old step arrow α with an unused tag. Such tags exist for
large parameter since the number of names before padding is linear
in the parameter and the number of tags quadratic. This old arrow
is nonzero, as seen on a representation supported at the two ends
of its step with only the one arrow acting. Its substituted operator
is zero. Choose q_α and then l as in the path requirements with
scalar zero and a single q_α in the row family, at a reserved output
y distinct from b_L. Thus

    F(q_α) = α[x],               F(l) = l[b_L] + q_α[y].

Here entries are old paths with just the indicated input and output
as in that construction. The path q_α is nonzero, hence so is l.
Every further substitution still has l as an entry by following b_L.
Precisely, picking that matrix position before another substitution
gives the whole substituted block with no other contribution. Yet
l acts as zero on every iterated simple by induction, since the same
is true of q_α and α. Thus l gives a nonzero member of J.

Finally Tor₁^A(E/J,E/J)≃Tor₁^E(E/J,E/J)=J/J². Indeed the comparison
uses E⊗ᴸ_A E→E between the two factors E/J. Its fibre is in homological
degrees ≥2 by §1 and stays there after these derived tensors. The last
equality follows from the ideal sequence. A nonzero nilpotent ideal
has nonzero J/J².

## 3. The rank estimate

A normalized Sylvester matrix rank here has value one on 1, is zero
on zero matrices, is additive on block diagonals, bounds the rank of
a product by the smaller rank, and is superadditive on the diagonal
blocks of a block triangular matrix. We use the usual consequences
of these axioms, including subadditivity, invariance under invertible
row and column operations, and additivity on orthogonal idempotents.
For instance the last follows by multiplying the row and column of
the idempotents in the two orders. On a product of matrix algebras
a rank is therefore ordinary rank weighted by the ranks of one
primitive idempotent in each block.

On D_m these weights are necessarily λ^{−m}r_j. Indeed if u_m is
the column of weights then u_m=T₀u_{m+1}, with sum one at m=0.
Positivity and Perron convergence force each u_m onto the Perron
ray by taking arbitrarily late stages. Conversely the given weights
are compatible. Write N for the resulting rank on D_∞.

Choose a sink t of A. Let e≥0 be a stage and a∈E_e an element
or more generally take a matrix over E_e. Expand to E_{e+l} by substitution.
A column path extending an old path has only scalar entries if
its last label at **any** stage from e to e+l is t. Indeed at that
stage the entries in that column can only be paths starting at t,
hence scalar at t or zero. All further substitutions of that column
are scalar. Consequently the difference of the expanded matrix and
its reduction to D_{e+l} is supported on columns avoiding t
through all these stages. This uses no special identities among
the arrows.

Deleting the row and column of t strictly decreases the spectral
radius by positivity. Choose θ<λ larger than that smaller radius,
larger than 1 and larger than the absolute values of the non-Perron
eigenvalues of T₀. The number of exceptional columns is
O_e(θ^l) for fixed matrix size by matrix powers. The idempotent
selecting them has rank O_e((θ/λ)^l). Thus every extension of N to
E must assign to a the limit of the ranks of the reductions, by
the product bound and subadditivity.

Such a rank exists. Pass to the completion of D_∞ in the rank
metric. The successive reductions of each a are Cauchy, since
all later changes are supported on continuations of those same
exceptional columns. At any fixed level reduction is an algebra
map. Their limits therefore define a unital algebra map from E to
the completion, extending the inclusion on D_∞. Equivalently take
limits of the ordinary normalized matrix ranks of the reductions,
which preserve the rank axioms. The kernel is J by §2 and the
nonzero rank of the identity. This also proves that the separated
completion of E agrees with that of D_∞.

For (2) let a_m be the column of ranks of the actions of D on Fᵐ S_i.
Comparing the reduced matrix at level m to its action on F S_i
gives, in any fixed norm,

    a_{m+1} = T₀ᵗ a_m + O(θᵐ).

Indeed on the semisimple reduction the formula holds exactly,
and the exceptional columns contribute at most their number times
the largest dimension of a simple image. Similarly

    rk_{F^m X} D = a_mᵗ dimvec X + O(θᵐ dimₖ X).

We know λ^{−m}rᵗa_m→rk D by the construction, with error
O((θ/λ)^m). On the complementary subspace ker rᵗ, iteration of the
first recurrence gives O(θᵐ), by comparison with a geometric series
of smaller ratio for the restriction of T₀ᵗ. Thus

    a_m = λᵐ ρᵗ (rk D)/ρ(r) + O(θᵐ)

with ρ written as a row. This proves (2), and the case D=1 gives
(1). The estimates depend only on the number of columns and the
fixed initial data.

## 4. Identification of the completion

The completion is isomorphic as a k-algebra with rank to

    𝓜_k = completion of colim M_{2^j}(k),     x ↦ diag(x,x),

the algebraic continuous factor. For context and the general
uniqueness theorem see [Ara–Claramunt](https://arxiv.org/abs/1705.04501v3),
local arxiv-source.tex lines 255–276, 322–347 and 739–760. In
particular the right side is a simple regular self-injective ring
with continuous range of ranks. We give the approximation argument
in our case so that applying the identification does not require
an extra regularity assumption on the ring E.

Both systems of finite matrix products have the following property.
Fix a source stage with sizes n_i and primitive weights a_i. In each
block of size m_j of a late stage, if the inclusion has multiplicity
b_{ji} on the old i-th block, then b_{ji}/m_j tends to a_i uniformly
in j. This is immediate for the powers of two, and for our system
it follows from Perron convergence for T₀. In both systems the
minimum late block size tends to infinity.

Between a fixed stage of one system and a sufficiently late stage of
the other use a possibly nonunital block map with multiplicities
⌊m_j a_i⌋ in each target block, leaving the remaining space zero.
It is rank-nonincreasing. Its loss on the identity can be made
arbitrarily small, so the same holds uniformly on the unit ball
of elements in that stage by the formula for ranks. Alternate such
maps in the two directions along subsequences. One can ensure that
each two-step composite differs from the actual inclusion by rank
at most a summable error, uniformly on the whole source stage.

Here are details of the last assertion. If the loss bound on the
first arrow is δ per target block in normalized rank, then in every
last block the composite multiplicities divided by the last block
size are at most the original a_i. The sum of their deficits weighted
by n_i is at most δ plus the analogous bound on the second arrow.
Choose the last stage large enough that its actual inclusion
multiplicities, normalized and with the same weighted absolute
errors, differ from (a_i) by at most the second bound. Conjugate
the second arrow in each target block so the minimum of the two
copy counts at each i agrees on identical summands. The complement
has relative size at most the first bound plus twice the second.
This controls the difference on every element and the conjugations
leave the multiplicities unchanged for the next step. Take bounds
2^{−l} at successive steps l.

Transporting a fixed element along its own system and applying the
successive cross maps now gives a Cauchy sequence by the two-step
estimates and rank contraction. Its limit gives a rank isometry.
It preserves multiplication, addition and the unit by continuity
and the vanishing loss. The two limit maps are inverse by the same
estimates, as desired.

## 5. The two orders on classes

A finite idempotent or equivalence of projectives over E is defined
at some finite stage, since finite systems of matrix identities
descend in a filtered colimit. Thus ordered K₀ is the direct limit
of the finite-stage projective groups. In the primitive path bases
the maps are T₀ᵗ, by extension of a prefix. Reduction modulo J
has the same ordered group by nilpotence, or by lifting idempotents.
When T₀ is unimodular these groups are ℤⁿ with positive cone
zero and rᵗy>0 by positivity and the power convergence. The unit
has class the all-ones column and the state is rᵗ.

On the [coherent heart](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md), the ordered group instead
uses T₀ and the functional ρ. Identify both groups at stage zero
to pair them integrally by xᵗ y. In stage indices j,m this means

    (x_j,y_m) ↦ (T₀^{−j}x_j)ᵗ (T₀ᵗ)^{−m} y_m.

The actions T₀ and (T₀ᵗ)⁻¹ preserve the pairing. They are the
actions of the twist on the heart and of the autoequivalence F
on projective E-modules. Indeed for the level-zero projective E e_i
the functor Hom(E e_i,F−) is vertex evaluation after F, represented
by the corresponding row of T₀ on the vertex projectives. This
computes F⁻¹ on those projectives.

In the five-level example the heights in the [surface partition](2026-12-16-122322-a-punctured-torus-for-the-entire-multiplicity-matrix.md#3-cutting-at-the-marked-points)
are 1 at p and z_i/(1−1/λ) at the other vertices. Their sum is λ
and their normalized column is r. The widths give ρ. Thus the
oppositely oriented readings of the same rectangles account for
the two positive functionals.
