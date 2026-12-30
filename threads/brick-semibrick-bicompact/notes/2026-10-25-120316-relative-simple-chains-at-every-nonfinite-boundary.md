# Relative simple chains at every nonfinite torsion boundary

Date: 2026-10-25T12:03:16+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked.

Let A be a basic finite-dimensional algebra over an algebraically closed
field, with exactly two simple modules. Assume U(A): these simples are
the only two-element semibrick. Use finite left modules. The conclusions
below apply in particular over C, the field of the current proof attempt.

The [previous chain construction](2026-10-25-111608-torsion-chains-and-two-sided-brick-limits.md)
selected a monobrick subsequence above a particular noncompact limit.
Here the entire collections of relative simples give paired chains at
**every** torsion pair that is not functorially finite. This also supplies
a bound on their cross-Hom spaces and excludes all finite intermediary
modules on sufficiently long tails. It does not exclude the chains
themselves, so finite-size uniqueness remains open.

## 1. Relative simples and maps across a torsion pair

For a torsion pair (T,F), an F-simple is a nonzero X in F whose proper
quotients belong to T. Dually, a T-simple is a nonzero Y in T whose proper
submodules belong to F. These are simple objects for the inherited exact
structures. They are bricks; nonzero maps between F-simples are monic,
and nonzero maps between T-simples are epic. Every object of either class
has a finite filtration by its relative simples.

These facts hold in any abelian length category. One useful consequence,
which needs no finiteness or uniqueness assumption, is

    X F-simple, Y T-simple, 0 != f:X -> Y
        implies that f is monic or epic.                 (1)

Indeed, if f is not monic, its image is a proper quotient of X and thus
belongs to T. If it were also a proper submodule of Y, it would belong
to F. The intersection T intersect F is zero, contrary to f being nonzero.

## 2. The two full chains

Let (T,F) now be a torsion pair of A that is not functorially finite.
Neither class is zero or mod A. A nonzero torsion class contains an
ordinary simple quotient, and a nonzero torsion-free class contains an
ordinary simple submodule. Either class containing both ordinary simples
would be mod A, by extension closure. We may therefore name the simples
so that S_1 belongs to T and S_2 belongs to F.

Neither T nor F contains a two-element semibrick: the only such semibrick
in mod A contains both S_1 and S_2. Consequently any two nonisomorphic
relative simples on the same side admit a nonzero morphism in one
direction. It is epic on the T side and monic on the F side. Equal lengths
would force an isomorphism. Each side's relative simples therefore have
distinct positive integral lengths.

There are infinitely many relative simples on each side. If T had only
finitely many, their direct sum would generate T as a torsion class,
because they filter every object of T. This would make T compact. The
inherited rank-two consequence of U says that every compact torsion class
is functorially finite, a contradiction. Apply the dual statement to F:
finitely many F-simples would cogenerate F as a torsion-free class and
make the torsion pair functorially finite.

Enumerate the two collections in increasing length. They give strict
chains

    S_1=R_0 <- R_1 <- R_2 <- ... ,       all arrows epic,
    S_2=X_0 -> X_1 -> X_2 -> ... ,       all arrows monic,   (2)

where every nonzero map in the displayed direction has the stated
property and all reverse Hom spaces between distinct members vanish.
Moreover,

    T = union_j T(R_j),         F = union_i F(X_i).         (3)

For example, a finite filtration by R_j uses only finitely many indices.
All those relative simples are quotients of the largest one, so the
filtered object belongs to its generated torsion class. The argument for
F is dual.

The inherited implication U(A)=>P(A) in rank two, where P(A) means that
every wide subcategory is functorially finite, and Claim 61 show that the
successive kernels in the first chain and cokernels in the second chain
are unbounded in dimension on every tail. No choice of the maps in (2)
changes these dimensions.

## 3. Cross maps and the absence of covers

For every i,j, torsion-pair orthogonality gives Hom(R_j,X_i)=0. Uniqueness
then gives

    Hom(X_i,R_j) != 0 unless (i,j)=(0,0).                 (4)

Otherwise these two different bricks would be a two-element semibrick.
The exceptional pair is precisely {S_1,S_2}. Combining (1) and (4), every
nonzero cross map is monic when length(X_i)<length(R_j), and epic when
the inequality is reversed. Equal lengths are impossible outside the
exceptional pair. In particular, all nonsimple members of the two chains
have dimension vectors linearly ordered componentwise. In rank two a
nonsimple brick is sincere: a brick supported at one vertex is a brick
over a local algebra and hence is its simple module.

There are no upper or lower covers of T in tors A. Indeed, an upper cover
would have a label that is a maximal F-simple: it could not map nontrivially
to a different F-simple. But every X_i maps monomorphically to X_(i+1).
The lower-cover argument is dual, using R_(j+1) ->> R_j. Thus neither
side of this nonfinite boundary has a canonical cover label. The presence
of infinitely many relative simples should not be confused with an
infinite semibrick of such labels.

## 4. A quantitative bound on cross-Hom spaces

We use the elementary constant-rank bound: if V is a k-linear subspace
of Hom_k(k^a,k^b), with 1<=a<=b, and every nonzero element is injective,
then

    dim_k V <= b-a+1.                                    (5)

For a=1 this is the ambient dimension bound. For a>1, the projective
variety of matrices of rank at most a-1 has codimension b-a+1 in the
projective matrix space. A projective linear space disjoint from that
variety has dimension less than its codimension, giving (5). The
surjective version follows by transposition.

Write x_iv=dim_k e_v X_i and r_jv=dim_k e_v R_j. For i,j>=1, (1)--(4)
and sincerity imply

    1 <= dim_k Hom_A(X_i,R_j)
       <= 1 + min_(v=1,2) |x_iv-r_jv|.                  (6)

To see this, assume X_i is shorter, so all nonzero maps are monic. At
each vertex, restriction embeds the Hom space into the corresponding
matrix space: a nonzero module map has an injective, nonzero component
there. All nonzero matrices in that subspace are injective. Apply (5) at
each vertex. The longer-source case is dual. The same argument applies
to two members of the monobrick chain or two members of the epibrick
chain, in their nonzero-Hom direction.

For example, equality of one vertex dimension forces the cross-Hom space
to be one-dimensional. Formula (6) bounds Hom dimensions in terms of
the difference between the modules; it does not bound either module's
dimension or their difference.

There is also an exact factorization obstruction. For any fixed finite
module C, once

    min(length X_i, length R_j) > length C,

every composite X_i -> C -> R_j is zero. A nonzero composite would, by
(1), have image length equal to the smaller endpoint length, whereas
factorization through C bounds its image length by length C. The same
vanishing holds for factorizations through any object of add C, since
such a composite is a sum of composites through C. Taking C=A or DA
shows that cross-Hom is unchanged by passing to the stable or costable
quotient on a sufficiently long tail. It does not say that an
Auslander--Reiten translate is an ordinary brick.

## 5. Literature inputs and the remaining proof obligation

The relative-simple facts, maximality criterion and cover labels are
recalled in Francesco Sentieri, *Wide subcategories and brick-finiteness
for length categories*, [arXiv:2607.15991v1](https://arxiv.org/abs/2607.15991v1),
local `source/wide_subcategories_finite_bricks.tex`, lines 146--216 and
326--329. The relative-simple filtration theorem and maximality criterion
are attributed there to Enomoto's monobrick paper. Claims 61 and 65--66
retain the provenance of their existing evidence; they are not re-audited
here.

The missing step is to exclude the paired chains in (2), with (4)--(6)
and unbounded jumps. The full-rank property is already a general fact
about relative simples on opposite sides of a torsion pair; it is not
by itself a consequence strong enough to force finiteness. No bound on
the dimensions of faithful nonrigid bricks has been obtained. The
unrestricted n-simple target also retains its higher-rank reduction gap.

## Canonical implications

Strengthen Claim 151 and the rank-two route in ACTIVE.md to use the full
relative-simple chains at every non-functorially finite torsion pair.
Keep the finite-size uniqueness conjecture open and the proof goal active.
No computational result or new data file is part of this proof package.
