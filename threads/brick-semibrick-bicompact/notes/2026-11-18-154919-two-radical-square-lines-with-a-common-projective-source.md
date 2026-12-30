# Two radical-square lines with a common projective source

Date: 2026-11-18T15:49:19+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be basic and finite-dimensional over an algebraically closed
field. Suppose J², for J=rad A, consists of two off-diagonal lines at
projective maps i→j₁ and i→j₂, with j₁≠j₂. The radical cube vanishes
by the [two-line product argument](2026-11-18-154711-two-independent-radical-corners-and-morphisms-on-dynkin-kernels.md#consequence-at-radical-square-of-dimension-two).
The conclusions below have a dual form for a common target.

If A is E-finite but brick-infinite, some sign partition has i
negative and both j₁,j₂ positive. Its signed ordinary quiver Q is
Dynkin and has a negative vertex p with arrows to both j₁,j₂.
The source i and both targets belong to the same connected component
of Q. Some compatible Dynkin summand in that component has both an
incoming and an outgoing surviving coefficient. Moreover a radical
map i→p must act on the two outgoing arrows of p through a single
line with both coordinates nonzero. The postcomposition constraints
out of i must differ for the two targets.

In particular stable brick Brauer–Thrall II holds for algebras with
dim J²≤2 whose ordinary quiver has three levels and arrows only from
the first to the second and from the second to the third. This allows
arbitrary numbers of vertices and arbitrary relations. The proof gives
a signed-quiver test outside this class as well.

## The only translation which can couple the two targets

In a sign partition with positive and negative sums e,f the radical
products across the partition satisfy

    (rad fAf)(fAe)+(fAe)(rad eAe) = fJ²e.

Indeed in any product of two radical elements the intermediate
idempotent belongs to one of the two sides. Thus Q has exactly the
ordinary quiver arrows from negative to positive projective vertices,
using categorical composition. Under E-finiteness every such Q
is Dynkin by the first-layer orbit projection. Orthants that see
at most one product corner have finite presilting type by the
[single-corner theorem](2026-11-18-154453-arbitrary-semisimple-radical-layer-in-one-projective-corner.md).

Fix a partition that sees both corners and a compatible list of
Dynkin summands. Denote a sum on the list by F. For r=1,2 let Iᵣ
consist of the arrows i→q of Q which have a nonzero postcomposition
with a radical map q→jᵣ in A. Put

    Kᵣ(F) = ⋂_{q∈Iᵣ} ker(F_i→F_q),       W(F) = K₁(F) ∩ K₂(F).

The postcompositions at separate targets are independent. A source
radical map i→p contributes at both targets only if Q has both arrows
p→j₁ and p→j₂. There is at most one such p in a forest. The image of
the radical maps i→p by these two compositions is a subspace of k²
after choosing bases at the two corners. Unless this subspace is a
line with both coordinates nonzero, its two translates can be made
independently in their respective coordinate images. In that case
the [two independent matrix theorem](2026-11-18-154711-two-independent-radical-corners-and-morphisms-on-dynkin-kernels.md#two-matrix-spaces-over-one-dynkin-representation)
gives finite type, also when the raw source vertices coincide.

Suppose the coupled line occurs. For each r divide F_{jᵣ} by the sum
of the images of the arrows p′→jᵣ with p′≠p for which precomposition
by a radical map i→p′ has a nonzero coefficient. Denote the result
by Dᵣ(F). Let aᵣ:F_p→Dᵣ(F) be the remaining arrow, scaled by its
nonzero coordinate on the coupled line. After the independent
translations, the two matrices Kᵣ(F)→Dᵣ(F) are subject just to
simultaneous additions aᵣv|_{Kᵣ(F)}, for arbitrary v:F_i→F_p. Define

    E(F) = coker(F_p → D₁(F)⊕D₂(F)),       Eᵣ(F) = coker aᵣ,

using the joint arrow in the first cokernel. Write Z=E* and Zᵣ=Eᵣ*
for the dual functors. The coordinate inclusions put Zᵣ inside Z.

For a source summand X and a target summand Y, the dual of the
remaining matrix block is the following subspace of
X_i⊗(D₁(Y)*⊕D₂(Y)*):

    W(X)⊗Z(Y) + K₁(X)⊗Z₁(Y) + K₂(X)⊗Z₂(Y).

To see this, the joint addition requires that the pair of tensors
in K₁(X)⊗D₁(Y)* and K₂(X)⊗D₂(Y)* have sum of contractions with a₁,a₂
zero in X_i⊗Y_p*. Choose complements to W(X) in the two kernels.
These complements and W(X) form a direct sum. On the complement in
Kᵣ(X) the condition only uses aᵣ; on W(X) it uses the joint arrow.
This proves the formula, which is natural independently of the
auxiliary splittings.

If W vanishes on the list, or if Z=Z₁⊕Z₂ at every summand, there are
only two independent rectangles. Each Eᵣ is an ordinary joint arrow
cokernel, so the two-matrix theorem applies. If both Iᵣ are equal,
the sole rectangle is W⊗Z. More generally the same holds if every Kᵣ
with a nonzero Zᵣ agrees with W on the list. Under coverage one
rectangle of any two additive functors on the original Schur
summands has finite type by the single-matrix incidence argument.

## The two effective endpoint spaces are lines

We may suppose W is nonzero on some summand. The one- and two-label
orbit test bounds every surviving block dimension by one and kills
every diagonal. It follows from W⊗Z that each Z(Y) is at most a line,
and if any Z occurs, the same holds for each W(X). Define the source
functor

    P = W + Σ_{r : Zᵣ nonzero somewhere on the list} Kᵣ.

Each Kᵣ in this sum has dimension at most one on each summand, by
testing against a nonzero Zᵣ. We claim that P(X) itself is at most a
line. This is immediate if at most one Zᵣ occurs.

Suppose both Zᵣ occur and first take p≠i. Since J³=0, a radical map
i→p giving a nonzero product has nonzero image modulo J², so there
is an ordinary arrow i→p. E-finiteness bounds the number of distinct
ordinary successors different from i by three: retain all of them
on the positive side with i negative, and four would give an affine
star in the signed quiver. The vertex p is negative in the present
partition. Thus i has at most two neighbors in its present Q.

The joint outgoing map along I₁∪I₂ has maximal rank on every sum
of the list since it uses distinct freely variable arrows. As it
has a kernel on one summand, it is surjective on every summand:
otherwise the direct sum would have both kernel and cokernel. If
K₁(X),K₂(X) were distinct lines, then W(X)=0 and this joint map
would be an isomorphism on X. There would be a nonzero neighbor in
each of I₁∖I₂ and I₂∖I₁. These exhaust the neighbors of i, so
dim X_i equals the sum of their dimensions and is at least two.
The symmetric Dynkin root pairing of dim X with the simple root at
i would then be dim X_i≥2. Distinct roots of squared norm two have
pairing at most one, and X cannot be that simple. This rules out
distinct lines.

If p=i, each aᵣ:F_i→Dᵣ(F) has maximal rank on every sum of the list:
once the other incoming arrows are fixed, the arrow from i is free
to vary, including after projection to Dᵣ(F). Formally this
maximal-rank condition is open on the dense stratum where the other
incoming joint arrow has its generic rank, hence holds on the open
orbit. Since both Eᵣ occur, dim Dᵣ(X)≥dim X_i for every summand X
and both r. On a summand X with W(X)≠0 we get dim E(X)≥dim X_i>0.
Then W(X)⊗Z(X) is a nonzero diagonal block, a contradiction.
This proves the line claim in all cases.

## The connected-component test

The surviving dual block now lies in P(X)⊗Z(Y). Each nonzero block
is that whole tensor line. Both functors preserve all compositions.
If no label carries both a live incoming and a live outgoing block,
the active source and target changes are independent incidence
groups. Within each side order labels by nonzero actions on their
lines, using the covariant functors P and E. Composition on a line
gives transitivity, and a cycle of comparisons through distinct
summands would belong to the radical while acting invertibly on a
line. Naturality of the dual block subspace gives the cross
comparisons of a bipartite poset: for a surviving arrow x→y,
x≤x′ gives x′→y and y′≤y gives x→y′. Bases for P and Z normalize
each surviving dual cell to the corresponding tensor matrix unit.
A comparison preserving a live cell acts with the usual incidence
coefficient. Thus the orbit problem is precisely the prinjective
problem of this poset, as in the
[thin-endpoint incidence argument](2026-11-18-153831-acyclic-residual-arrows-and-bipartite-posets-at-thin-socle-endpoints.md#the-incidence-algebra-when-every-live-label-is-a-source-or-a-sink).
Integral coverage gives weak positivity and hence finite type.
Decompositions lift through the translation quotients.

An unbounded list must therefore have a label X with P(X) and E(X)
both nonzero and live arrows on both sides. Its support contains i
and at least one jᵣ. An indecomposable representation has connected
support, and the two arrows out of p connect j₁ and j₂ to each other.
This proves the necessary condition in the statement. The radical
square hypothesis has been used in bounding the signed degree at i
when p≠i; the fibre formula itself works in a semisimple two-line
layer in any sign partition.

In a three-level quiver with consecutive-level arrows, a negative
first-level vertex and a positive third-level vertex are always in
different components of the signed quiver. A middle vertex can
occur as a positive target of arrows from level one or as a negative
source of arrows into level three. Every edge adjacent to that
middle vertex in the signed quiver belongs to the same one of these
two parts. This excludes the connected case for a shared source
and its dual for a shared target. The other supports of dim J²≤2
are already covered by the two independent corner theorem. If the
algebra is brick-infinite, the resulting missing integral vector
gives infinitely many bricks of one ordinary dimension vector
stable for one integral weight.
