# Presentations determined up to a ray by semistability

Date: 2026-12-29T13:16:20+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically
closed field k of any characteristic. Let θ be a nonzero primitive
integral weight on right modules. Take disjoint finite left projectives
P,Q with

    θ[Y] = dim(Y ⊗ P) − dim(Y ⊗ Q).

Write R_m=Hom(Pᵐ,Qᵐ). For d in R_m, f in R_n put

    e(d,f) = dim coker( Hom(Pᵐ,Pⁿ) ⊕ Hom(Qᵐ,Qⁿ) → Hom(Pᵐ,Qⁿ) ),
                           (a,b) ↦ b d − f a,

and write e(m,n) for the minimum on *independent* pairs. If both
entries are presentations in degrees −1,0 this measures maps from
d to f[1] modulo homotopy. Thus e(1,1)=0 is tameness of the left
projective class [Q]−[P] in the terminology of [Asai–Iyama](https://arxiv.org/abs/2112.14908v3)
(source lines 1001–1018).
It need not mean that a single d has e(d,d)=0.

Suppose that

    the classes of θ-semistable modules span the hyperplane θ=0.    (1)

Semistability means zero total weight and nonpositive weights on
all submodules. For example (1) holds on every extreme ray of the
common semistability cone of a sincere module, by its tight submodules.

**Theorem.** A general d in R₁ is indecomposable as a map of
projectives. There are just two possibilities.

* If e(1,1)=0, the general map in R_m is a direct sum of m general
  maps in R₁ up to changes of bases, for every m≥1.
* If e(1,1)>0, the general map in R_m is indecomposable for
  **every** m≥1. Moreover e(d,f)≥mn for all d in R_m and f in R_n.

In each alternative the indecomposable general maps referred to
are nonzero, as P and Q are not both zero. Here indecomposability
includes the one-term cases.

The second conclusion answers the question on multiples of a wild
presentation class from [Derksen–Fei](https://arxiv.org/abs/0911.4913v3)
(source lines 500–529)
**under (1)**. We use their direct-sum method. The numerical
bound is already known here at proved/agent from [the stable
E-pairing, claim 151](../../brick-semibrick-bicompact/notes/2026-12-22-001014-integrality-of-the-stable-e-pairing-and-descent-of-tameness.md)
without (1). We give a shorter proof for this bound using coprime
sizes and ordinary determinants. No division algebras are needed.
The additional indecomposability assertion uses (1) essentially.

## 1. Direct sums

For two pairs of projective terms A₁→A₀, B₁→B₀ use the direct-sum
map from the two affine spaces of arrows times the groups of
changes of bases on the combined terms. Its image is dense if
and only if the two off-diagonal e's vanish on a general pair.

Indeed at such a pair the derivative covers the off-diagonal
blocks by the very definition of e, and the diagonal blocks by
the input variations. This implies dominance. Conversely let G
denote the joint group and G_A,G_B the two diagonal groups.
Each fiber at a sum contains the variations from G_A,G_B and
the mixed automorphisms of the arrow. More precisely act on the
two inputs by G_A × G_B, correct the outer basis change and
compose with a stabilizer of the sum. This gives fiber dimension
at least

    dim G_A + dim G_B + dim ker L_AB + dim ker L_BA,

where L denotes the linear map defining e. Indeed the stabilizer
is open in the endomorphisms of the sum, with mixed blocks these
kernels. The overlap with the diagonal action is the product of
the two input stabilizers, cancelling precisely the diagonal
endomorphisms. Subtracting from the source dimension bounds the
image dimension by the target dimension minus the two off-diagonal
e's. This works also for inseparable maps.

Use the generic multiset α_m of term pairs of the indecomposable
summands in R_m. There are finitely many possibilities because
the terms are fixed. Each is constructible by images of direct
sums with changes of bases, using also constructibility of the
indecomposable loci by taking complements. There is a unique
generic multiset by Krull–Schmidt and irreducibility. In particular
mutual vanishing e(m,n)=e(n,m)=0 gives

    α_{m+n} = α_m + α_n.                                            (2)

Vanishing is preserved by repeating either input by any positive
factor. If e(1,1)=0 this proves the direct-sum assertion by
induction, or by taking all off-diagonal pairs at once.

## 2. Why coprime sizes suffice for the numerical bound

For arbitrary fixed P,Q we have

    e(1,1)>0  ⇒  e(m,n)≥mn for all m,n≥1.                           (3)

For coprime m,n the integer e(m,n) is divisible by mn. In fact
the image of the linear map defining e on the generic pair is
a rational subspace equivariant under simultaneous changes of
bases of the m and n copies separately. A scalar on one set of
copies acts on the whole target with weight 1 or −1. Thus the
dimension of the image is divisible by m and by n. To recall the
[Plücker argument](2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md#3-the-operator-on-a-general-presentation),
clear denominators in a generator of its determinant line and
cancel the common polynomial factors. After any group element
this generator still has relatively prime entries and the same
line with the prescribed action. The two generators differ by
a constant. These constants give an algebraic character, by
comparing a fixed nonzero coefficient. Its exponents on diagonal
entries in each group are equal by permutation. On scalar matrices
their sum is up to sign the dimension of the subspace. The target
itself has dimension divisible by mn, proving the claim.

If e(a,b)<ab for one pair, then e(m,n)<mn for all sufficiently
large m,n. Indeed e is subadditive in each argument by direct
sums, imposing the two open conditions for the shared input at
once. Divide m,n by a,b with remainders. The full rectangles give
a proportion at most e(a,b)/(ab) and the remainder strips give
O(1/m+1/n) after division by mn, by the target dimensions.

Thus (2) holds for **all sufficiently large coprime** m,n.
It forces α_m=mβ for a fixed multiset β and all large m. Indeed
compare two splittings of m+n+2. In the free abelian group on
term pairs,

    α_{m+2}−α_m = α_{n+2}−α_n

if gcd(m+2,n)=gcd(m,n+2)=1. For any two large m choose a common
large n by taking n+1 divisible by both m and both m+2. Thus
the differences are constant. Write α_{2j}=jb+a and
α_{2j+1}=jb+c for large j. Apply (2) to consecutive integers
to get a=0, and to two consecutive odd integers to get b=2c.
This gives β=c, necessarily nonnegative.

Now take a general pair on m and m+1 copies. Its degree-one space vanishes. On both sides
select a submultiset β. The terms of these subsums are isomorphic
to P,Q by cancellation. The degree-one space between them is a
direct summand of zero. Hence e(1,1)=0, proving (3).

## 3. Where semistability enters

Choose a finite list of θ-semistables spanning the hyperplane
in (1). For every sufficiently large m and general d∈R_m, all
the maps Y ⊗ d on this list are invertible by the elementary
[incidence estimate](2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md#3-the-operator-on-a-general-presentation).
Consequently **every summand of d has terms Pʳ,Qʳ** for some
integer r>0. Indeed the difference of its projective terms
annihilates the list. Primitivity gives an integral multiple and
disjointness of the original terms forces precisely these terms.

When e(1,1)=0, apply this to general sums of m maps in R₁ by §1.
The summands of any one of the m maps have positive such sizes
adding to one. This proves indecomposability at size one.

Otherwise a general map at a sufficiently large size cannot split.
Indeed a dominant sum with sizes i and m−i would contradict (3)
by §1. If a general map at any smaller size split into two nonzero
maps, there would again be a dominant sum for some fixed pair of
nonzero term pairs. Its off-diagonal spaces generically vanish.
Repeating the two term pairs equally many times preserves that
vanishing, so gives generic decomposition at arbitrarily large
sizes, a contradiction.

The [extension dichotomy in the obstruction](2026-12-29-131620-two-kinds-of-hereditary-obstruction-to-finite-counts.md) uses this
theorem together with a single functorial flag.
