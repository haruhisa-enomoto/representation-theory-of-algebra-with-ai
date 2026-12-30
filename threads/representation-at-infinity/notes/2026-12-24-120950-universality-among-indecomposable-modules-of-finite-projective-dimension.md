# Universality among limits of indecomposable modules of finite projective dimension

Date: 2026-12-24T12:09:50+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

An operation given by a bimodule finitely generated projective
on the right over a finitely presented k-algebra induces a map
on its closed cone of scaled finite matrix ranks, as in the
[rank transfer theorem](2026-12-24-115155-the-dynamics-of-an-exact-tensor-operation-inside-syzygy-on-finite-pd-limits.md). A useful
question is whether one can still see such dynamics if each
approximant must be indecomposable.

Here we give two results, one for general operations and
one for a single sequence. Throughout we use the
[realization with two pairs of arrows](2026-12-24-120756-realizing-an-exact-tensor-operation-by-syzygies-of-indecomposables.md)
with d=10 and one extra vertex. The output is a connected split
basic algebra A with 93 simples, radical fourth power zero, both
right finitistic dimensions zero and Δ=0. Work over any field k.
Write Ω for minimal syzygy on finite left modules, S for its
action on outgoing Hom profiles and s for the normalized
operation on profiles of mass one, defined when the new mass
is nonzero. We use the same notation as in the
[first universality theorem](2026-12-24-115605-every-compact-metric-homeomorphism-in-the-limits-of-one-sequence-of-syzygies.md).

## 1. Joining all the summands at their roots

Let Λ be the [cycle algebra](2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md). Its
simple finite-dimensional modules C_l have dimension l+1
with root of dimension one given by e and state space given
by f=1−e. On every finite module every nonzero submodule has
a nonzero root, and the roots generate the whole module.
These facts follow directly from the description as sums of
the C_l.

For any finitely presented k-algebra R start with
B₀=Λ⊗R. Adjoin two letters z₊,z₋ with only the relations

    z_±=e z_± e,

giving B. Every finite nonzero B₀-module V becomes absolutely
simple over B by numbering a basis of eV and letting z₊,z₋
be the forward and backward shifts on that list, with zero
at the missing ends. Indeed these shifts generate the full
matrix algebra on eV by using 1−z₊ z₋ there for the first
projection. This includes a list of size one. A nonzero
submodule must thus contain the whole list, which generates V.
The same proof works after scalar extension.

Write F₀ for the product of deletion and an exact tensor
operation T on R as above, presented on a right summand of R^m
by σ. On B₀ its matrix of the unit is f⊗σ(1). We extend this
operation to B. In the deletion formulas use the universal
blocks b, c̄ from the cycle algebra, so

    b c̄=e−r,                  c̄ b=σ_Λ(e),

where σ_Λ:Λ→fΛf gives deletion and r projects to the cycle
of length parameter zero. The second equality follows from
the description of the new root in
[the inverse to insertion](2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md#4-insertion-and-deletion-on-the-whole-category).
On the new letters set

    σ_B(z_±)=p (c̄ z_± b)^{⊕m} p,              p=(c̄ b)⊗σ(1).

These matrices respect the only extra relations. They give
an exact tensor operation F with underlying B₀-operation F₀.
In particular **every finite B-module terminates**, since
deletion lowers every length, including when T is an
automorphism. Taking the new letters zero also gives a
section on ranks commuting with the operations.

We will use two facts about this construction.

1. When dim eV / dim V tends to zero, turning on the letters
   above makes no difference to any limiting normalized
   matrix rank. Expand the difference for each word by
   telescoping. Each term through a new letter has rank
   at most dim eV.
2. If T is restriction by an automorphism, use m=1. On
   writing V=⊕ C_l ⊠ U_l, the new root list after F is
   precisely the old list with the C₀ entries removed and
   the same matrices compressed to the remaining entries,
   using a concatenation of bases of the U_l. The maps b,c̄
   identify the last state of each positive length with the
   recovered root. Thus if C₀ occupies a suffix of the list
   the two shifts compress to the two shifts on the shorter
   list. The underlying coefficient vector spaces are unchanged.

## 2. General tensor operations on indecomposable limits

Write θ for the action of T on ℛ(R), the closed cone of
scaled ranks of actual finite R-modules. We may and do
first add one extra factor k to R, extending T by the
identity there and extending ranks by zero on the new
factor. We still write R,T for these enlarged inputs in
the construction. Restriction back to the old factor
uses its idempotent. Apply the
[dyadic measure theorem](2026-12-24-115023-exact-deletion-becomes-the-dyadic-adding-machine-on-rank-limits.md) to carry ℛ(R)
to ℛ(B₀) using the uniform distribution on the dyadic
boundary, then set the extra letters zero. Write J for this
composite. Thus P J=J θ where P is the action of F, and
restriction to R gives a left inverse to J.

Allow the extra letters described below when defining B,F
and J. Use X and Φ of the [indecomposable realization](2026-12-24-120756-realizing-an-exact-tensor-operation-by-syzygies-of-indecomposables.md)
for B,F. On the closed finite-pd profile cone of A,

    S^10 Φ J=Φ J θ,             L' Φ J=θ²,

with L' the test back followed by restriction. **Every
nonzero Φ Jρ, after normalization, belongs to the closure
of the profiles of absolutely indecomposable modules of
finite pd tending to infinity.** In particular every compact
θ-invariant set on which θ is invertible embeds on the cone
and, for sets of mass one, also after normalization for s^10.

To prove the closure assertion we verify that the **second**
iterate of an approximant can be chosen absolutely simple.
Approximate Jρ for ρ≠0 by scaled sums V=⊕ C_l ⊠ U_l with
the minimum l tending to infinity and both letters zero.
This is the finite approximation to the uniform distribution
in the dyadic theorem. The scaling can normalize mass to
that of ρ. If Φ Jρ is nonzero, then θ²ρ is nonzero, by
the size bound of (1) in the realization. Hence F² V is
eventually nonzero. It need not be possible to prescribe
arbitrary operators on its root by a fixed repeated
compression of the shifts on the original list. To handle
this, make the following modification for general T.

For each sign add m² extra root letters indexed by a,b and
m⁴ further ones indexed by a,b,c,d, all indices from 1 to m.
For the image of z take the above formula with its diagonal
matrix replaced by the matrix of the first extra root letters
in positions a,b, flanked entrywise by c̄ and b (the cycle
map). For the image of each first extra letter use its matrix
of further letters, with the same two flanking maps. Use zero
images for the further letters. Both compressions use p as
in §1. This still lifts F₀ and still respects the zero section.

On F² V the attainable actions of the two z on the root are
now arbitrary. In fact, before the second compression there
are m² ambient copies of the original root, since there are
two matrix indices for each input or output. Deletion
identifies the roots at both steps since all l≥2. The further
letters prescribe an arbitrary m² by m² block matrix on
those copies. After the two compressions the result is
its compression by the idempotent of the second iterate.
More explicitly, the outer compression is by the entrywise
image of the previous p. It is subordinate to the diagonal
sum of the m inner projections, so the inner projections
can be removed. On the cycle side the two root inclusions
and projections compose, independently of the coefficient
idempotents. Any operator on a summand extends to the
ambient space by zero on the complement. This proves the
claim. Choose the two shifts there, making F²V absolutely
simple by §1. None of the extra letters on V change any
limiting ranks, since |eV|/|V| is bounded by the reciprocal
of the shortest cycle dimension.

For unbounded pd one can include at each stage a single
C_l on the auxiliary k factor with l tending to infinity,
repeating the other summands first to make the relative
cost of this addition tend to zero. Use the same connection
on the resulting second iterate. The extra summand survives
l steps on restriction, so (1) of the realization proves the
required unboundedness. These closure assertions use nets
if needed. The embedding assertions now follow from the
test back and invertibility on the given compact set,
recovering the scalar by the prescribed mass in the
normalized case.

## 3. One sequence for all compact metric homeomorphisms

**Theorem.** Over each field one can take a single algebra
with the properties above, left finite-pd syzygy radius one,
and one sequence of nonzero absolutely indecomposable finite
left modules satisfying

    Ω^10 X_{n+1} ≃ X_n,             pd X_n=10 n+a,       0≤a<10.

The subsequential limits of their normalized profiles
contain a compact copy of every compact metric homeomorphism
for the tenth power of normalized syzygy. The same sequence
can be chosen with

    c(n+1) ≤ |X_n| ≤ C(n+1) g(n)                 (n sufficiently large)

for any given nondecreasing g tending to infinity. Even
distinct members of the sequence have zero Hom between
their images under the test back on the module category.

We only claim indecomposability at the specified times.
The intervening nine syzygies still give a compatible
sequence starting at a nonzero projective after including
the last a syzygies of X₀. There is no need for the extra
factor k or extra indexed letters of §2 in this result.

Take R and its automorphism of
[the shift construction](2026-12-24-115605-every-compact-metric-homeomorphism-in-the-limits-of-one-sequence-of-syzygies.md#2-a-shift-detected-in-finite-group-actions).
Use §1 with the two letters alone. On finite B-modules
the size under F never increases, and on arbitrarily long
cycles the ratio at any fixed iterate approaches one. This
proves the asserted radius. Take the B₀-modules V_n of
[the single sequence](2026-12-24-115605-every-compact-metric-homeomorphism-in-the-limits-of-one-sequence-of-syzygies.md#4-one-sequence-of-actual-syzygies).
Those modules start consecutive lists of new copies at
chosen times, then continue them indefinitely by increasing
the length and using inverse restriction on the coefficient.
Every time n includes the first summand started at zero.
Number the root basis in order of time of introduction,
using any fixed order on ties. Use the same vector-space
bases on continued copies. Give V_n the two shifts of §1.
At each deletion the length-zero copies form exactly the
suffix introduced last, or are absent, so we have absolutely
simple B-modules with

    F V₀=0,                         F V_{n+1}≃V_n.

At the selected times of that proof all lengths tend to
infinity even in the last group of copies introduced. Thus
the two letters do not affect the indicated limits. The
target ranks are the uniform dyadic section, with letters
zero, on the embedded probability measures of the binary
shift there.

Put X_n=X(V_{n+2}). This is absolutely indecomposable
since F²V_{n+2}≃V_n. The shifts and projective dimensions
follow from (1) of the realization and V₀≠0. The size
bounds follow directly from the comparison to |V_n|.
Distinct V_n have different termination times and hence
no nonzero maps between them by simplicity. The assertion
about limits follows by applying Φ at the selected times,
with the fixed reindexing by two. Indeed the test back
followed by restriction to R gives the square of the
coefficient action there. This action is invertible and
preserves mass. Thus normalization is injective on the
compact image and s^10 induces the coefficient action.
The embedding of all the compact systems now follows from
[the probability construction](2026-12-24-115605-every-compact-metric-homeomorphism-in-the-limits-of-one-sequence-of-syzygies.md#3-from-the-shift-to-every-compact-metric-system).

There is also a particularly simple linear example, even
without any extra letters. Use just deletion on Λ. Then
X(C_{n+2}) has size Θ(n+1), projective dimension 10n+a
and tenth syzygy X(C_{n+1}) for n≥1. All are absolutely
indecomposable. This time the set of limits is **exactly**
the dyadic integers with s^10 acting by subtraction of
one. The [dyadic theorem](2026-12-24-115023-exact-deletion-becomes-the-dyadic-adding-machine-on-rank-limits.md) gives the limits
before applying Φ. Recovery of the rank after two deletions
separates all of them and proves the assertion.
