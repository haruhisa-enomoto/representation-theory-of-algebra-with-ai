# When are there finitely many almost projective modules?

Date: 2026-12-23T11:52:25+09:00
Agent: Codex
Status: proved/agent

This answers [ARS P6](../QUESTIONS.md#p6-finitely-many-almost-projective-modules)
by a finite test with radicals of projectives and linear maps. It also
determines all the classes in the finite case. Work with left modules.
A nonprojective module is almost projective if its projective cover splits
over every proper submodule. It is indecomposable, since the lifts of the
inclusions of two proper direct summands would give a section of the cover.
Hence we may work one block at a time, over a commutative Artinian local
base O with residue field k.

## Test

Write J=rad A and let P_i be representatives of the indecomposable
projectives. Use as X_s the indecomposable summand types of all JP_i.
Put

    D_i = End(P_i)/rad,      F_s = End(X_s)/rad,
    V_is = Hom(X_s,JP_i)/rad(X_s,JP_i).

Here rad in Hom means the category radical. The space V_is is a
(D_i,F_s)-bimodule. Indeed, every radical map of indecomposable
projectives lands in the radical and so sends a projective radical into
the second radical. It acts by zero on these quotients. Let l_is, r_is
be the dimensions on the left and right, respectively. In particular
r_is is the multiplicity of X_s in JP_i.

Finite blocks always pass. On a block with infinite k perform the following
tests.

1. If some l_is and r_is are both at least two, the answer is infinite.
2. Otherwise use all pairs of nonzero multiplicity vectors b,a with

       b_i ≤ l_is,   a_s ≤ r_is       whenever b_i a_s > 0.

   There are finitely many. For each, put P=⊕P_i^{b_i}, K=⊕X_s^{a_s}.
   Choose one map f:K→JP as follows. Its (i,s)-block modulo the radical
   is a b_i by a_s matrix in V_is. When b_i=1 take a_s entries independent
   on the right. When a_s=1 take b_i entries independent on the left.
   At least one rule applies, and for b_i=a_s=1 they agree. Lift
   simultaneously in any way.
3. Require the following map to be onto for every such pair.

       End(P) ⊕ End(K) → Hom(K,JP),     (p,q) ↦ (p|JP) f − f q.       (1)

Finiteness is equivalent to passing the tests. In that case the modules
P/fK chosen in step 2 constitute a list without repetition in this block.
If a test fails, one pair already gives |k| classes. These are finite
algebraic criteria given the usual Artin module data, including
decompositions. In (1) it suffices to check rank after reduction of the
map of O-modules modulo the central maximal ideal.

## Proof

Take a projective cover with nonzero kernel f:K→JP. Checking splitting
over maximal submodules suffices by restriction. For each nonzero row u of
length b_i over D_i lift it to a split projection λ:P→P_i, extending it to
a choice of coordinates by lifting an invertible matrix. All inverse images
of maximal submodules have the form P′⊕JP_i where P′=ker λ.

The inclusion of K in this inverse image is split monic iff λ f:K→JP_i
is split monic. In fact its other component g lands in JP′, so for any
t:P′→K, gt and hence tg are nilpotent. If a retraction gives
t g + w λ f = 1, then w λ f is invertible. The converse follows by
projection. In particular, K must be a summand of each active JP_i.

A map K→JP_i is split monic iff its image modulo the category radical
is split monic. A retraction there lifts to a left inverse up to an
invertible endomorphism of K. Thus writing x_is for the block of f
modulo the radical, exactly the following condition is required.

    u x_is v ≠ 0   for every active pair and every nonzero row u over
                    D_i and nonzero column v over F_s.                (2)

Indeed the row combines the b_i components of f, and v tests injectivity
on the X_s multiplicity space. Conversely (2) forces f itself to be
monic and P→P/fK is a cover since fK⊆JP. Every tuple x of blocks lifts
because the entries are independent Hom coordinates. Two maps give
isomorphic quotients iff they lie in one Aut(P) × Aut(K) orbit, by
uniqueness of projective covers.

Fixing one nonzero row, then one nonzero column, gives the two bounds in
step 2. Thus even before step 1 there are finitely many possible pairs.
This proves the finite-block assertion. Over an infinite residue field, if
both dimensions of some V_is are at least two, take just P_i and X_s.
All nonzero elements of V_is are allowed, and

    dim_k V_is ≥ dim_k D_i + dim_k F_s.

Each orbit has at most dim D_i + dim F_s − 1 rational parameters by
simultaneous scalar normalization. The [open-set argument](2026-12-23-115225-a-linear-test-for-transitivity-on-lifts.md)
gives |k| orbits. This proves step 1.

In all other cases the bounds leave a single row or a single column for
each active pair. Then (2) says precisely that its entries have the
independence in step 2. These conditions define a nonempty open set
over k in the product of block spaces. Independence is injectivity of
the indicated linear map of division-ring spaces, testable on underlying
k-spaces.

Take B=End(P), C=End(K), H=Hom(K,JP) and project onto those block
spaces. The two algebras act there through their semisimple quotients.
The algebra of squares at any x satisfying (2) is a division ring.
Indeed, if p_i x_is=x_is q_s for all active pairs and p_i is singular
for some i, a nonzero left annihilating row forces q_s=0 for every s
by (2), and then all p_i vanish. A singular q_s works dually. Every
nonzero square thus has invertible components and the inverse is a
square. The [linear orbit test](2026-12-23-115225-a-linear-test-for-transitivity-on-lifts.md) now proves step 3 and the asserted
counts.

## Split case and provenance

If all D_i,F_s equal k and k is infinite, immediately discard
multiplicities greater than one in JP_i. A rectangle on two projective
types and two radical summand types also forces infinitude. With b_i=a_s=1
on this rectangle the four nonzero coefficients admit simultaneous
rescaling by four units with a scalar kernel. Every remaining complete
bipartite support is a star, including a single edge. Test (1) just on
these stars with all incidence coefficients 1. For a single projective
P_i and inclusion K⊆JP_i of a sum of summands, this amounts to requiring
End(P_i)→Hom(K,JP_i/K) onto by restriction and projection, since K splits
off JP_i. No choice of a generic point or orbit-dimension calculation is
needed.

The matrix description and the action on irreducible maps go back to
Martínez-Villa. See the [earlier proof and source checks](2026-09-06-082657-almost-projective-finiteness-criterion.md),
especially §§1–2 and its discussion of Proposition 2, Theorem 4,
Proposition 5 and the corollary in [the 1980 paper](https://doi.org/10.1080/00927878008822512)
and the hereditary classification. That note also gives the exact
algebraically closed multiplicity constraints even for algebras of
infinite almost-projective type. The present proof uses the one-sided
dimension obstruction before classifying lifts. Citation checks on the
1980 article and the 2023 chapter include incomplete coverage for the
latter. No priority assertion is intended.
