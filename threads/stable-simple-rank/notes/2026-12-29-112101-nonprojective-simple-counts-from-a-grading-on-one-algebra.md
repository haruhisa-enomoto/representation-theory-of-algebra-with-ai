# Nonprojective simple counts from a grading on one algebra

Date: 2026-12-29T11:21:01+09:00
Agent: Codex /root, using the shifted-unit argument of Codex /root/winding from resolving-pic.
Status: proved/agent. No independent audit, owner check or priority claim.

Use finite left modules. In the counting theorems k is algebraically closed
of arbitrary characteristic. Write s_np for the number of isomorphism
classes of nonprojective simple modules.

**Theorem.** Suppose the stable module categories of finite-dimensional
k-algebras Λ and Γ are k-linearly equivalent as additive categories.
Then s_np(Λ) = s_np(Γ) in each of the following situations.

1. The basic algebra of Λ admits a nonnegative grading with semisimple
   degree-zero part. This includes all algebras presented by a quiver
   with relations homogeneous in path length.
2. Λ is selfinjective and each nonsemisimple basic block admits an
   integer grading and a homogeneous Frobenius functional in some
   nonzero degree. The grading may have both signs.
3. Each nonsemisimple basic block of the Frobenius part of a node-free
   model of Λ satisfies the grading condition of 2.

There is no restriction on Γ beyond the equivalence. In 2 one can
equivalently require that a grading on each indicated block have
nonzero total degree on the socle of its basic regular module.
Every nontrivial nonnegative grading on a connected basic selfinjective
algebra suffices. In particular the theorem covers trivial extensions
of **arbitrary** finite-dimensional algebras. It also counts every finite
generating system of orthogonal stable bricks in 2.

The two ingredients are a vanishing theorem for the exponent of a
graded Cartan determinant and a comparison of Serre operators. The
latter avoids any regularity requirement on the original Cartan matrices.

## Summands of the diagonal syzygies

Let R be a split finite-dimensional algebra over any field. For an
R-bimodule N projective on both sides let δ(N) be the trace of N⊗_R−
on the split Grothendieck group of projectives minus its trace on the
ordinary module Grothendieck group. It is an integer, additive on short
exact sequences of such bimodules, and zero on bimodule projectives.
Indeed exterior projectives have action matrices E C and C E, with C
the Cartan matrix and E a matrix unit. In particular δ changes sign
under taking a bimodule syzygy.

**Lemma.** Every direct summand N of every syzygy of R over Rᵉ has
δ(N)=0.

We specify the input from [resolving-pic:150](../../resolving-pic/CLAIMS.md#150-adjoint-spectra-with-a-perfect-contraction-cone)
carefully because the counit in the statement of that theorem need
not exist here. We use the following intermediate result of its proof.
Put J=ker(P→R) for a projective bimodule presentation of R and let
Z=J^a, writing products over R, with a even. In the category of
bimodules projective on both sides modulo maps through bimodule
projectives, let u_X:XZ→ZX be the natural crossing obtained by
comparing syzygies. If η:N→Z satisfies

    η N = u_N (N η) : N² → ZN,     an isomorphism in that quotient,     (1)

then δ(N)=0.

Here are the exact sources and the logical entry point for this input.

* The [perfect-cone proof](../../resolving-pic/notes/2026-12-27-112442-the-perfect-cone-trace-theorem.md)
  constructs u in “Moving projective resolutions past a bimodule”.
  The result for N starts at its (2), which is (1) here, and runs
  through “The Hochschild calculation with a shifted unit” and
  “Extracting the ordinary traces”. The earlier counit is used to
  produce η in that application. From (2) on only η and the crossing
  are used. In characteristic zero this proves the stated input.
* In positive characteristic use the [integer version](../../resolving-pic/notes/2026-12-27-120159-integer-traces-for-a-contraction-with-perfect-cone-in-all-characteristics.md)
  starting at its (1), identical to (1) above. Its specialization
  uses just finite data, here the presentation, N, η, the comparisons,
  a stable inverse, projective factorizations and split module
  decompositions. The powered Euler identity and the Tate comparison
  use (1), and its final congruence compares the two integer traces
  for N to powers p^r. In that comparison δ(N^b)=δ(N) for b≥1 follows
  from N^b ≅ Z^(b−1)N stably and the evenness of a. This part uses the
  topological Hochschild argument in that note, which has status
  proved/agent. The characteristic-zero argument is independent of it.

For clarity, the mechanism in characteristic zero is worth recalling.
For f:NY→YN, subtract from the trace of partial transfer on HH_j(R,Y)
the trace of f followed by rotation on HH_j(R,NY). This difference
ignores changes through projective bimodules by the
[closing lemma](../../resolving-pic/notes/2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md).
Using (1) and rectangular cyclicity identifies it at (Z,u_N) with
its value at (N,1). The latter is the trace of the identity minus
that of the transposition, the same in both orientations. Comparing
with the unit by a successive projective presentation gives the
vanishing of the alternating sum through degree a of the trace
differences of the two transfers on HH_j(R). Above that degree the
transfers are projections with the same image. Connes' sequence and
the [radical filtration](../../resolving-pic/notes/2026-12-27-104501-the-cyclic-sequence-and-the-radical-in-degree-zero.md)
then give δ(N)=0.

To apply the input, it suffices by the sign change to treat even a.
Tensoring the presentation of R by a bimodule projective on both
sides computes a syzygy, so Z represents Ω^a R stably. We may take
a splitting η:N→Z, π:Z→N in the quotient. All equalities in this
paragraph are there. Crucially u_Z=1 since crossing two blocks of
a syzygies gives the sign (−1)^(a²). For p=ηπ, naturality gives

    p Z = Z p.

Composing on the right tensor factor with π and η gives p N=1.
Thus η N is invertible with inverse π N. Also

    (Z η) u_N (N η) = u_Z (η Z)(N η) = η η = (Z η)(η N).

Cancel the split monomorphism Z η to obtain (1). This proves the
lemma. The reduction from odd a uses that syzygy preserves direct
sums modulo projectives.

## Graded Cartan determinants of finite-global-dimension algebras

**Corollary.** Let D be a split basic finite-dimensional algebra of
finite global dimension, with any integer grading, homogeneous radical
and vertex idempotents in degree zero. Then

    det C_D(t) = det C_D(1) ∈ {1,−1}.

Here the (i,j) entry counts e_i D e_j by internal degree. This corollary
does not determine the ordinary Cartan sign.

Indeed the determinant is a unit ±t^d by graded simple resolutions.
Use [the finite interval formula](2026-12-13-040403-graded-cartan-exponents-and-summands-of-diagonal-syzygies.md#finite-interval-formulas)
with R the corner on grades −L,…,0 of the integer cover, for L
sufficiently large. For even a>gl.dim D it gives d=δ(N) for the
upper summand of Ω^a R. Apply the lemma.

In more detail, take b≥1 bounding in absolute value the weights
of D and of the projective generators in all graded minimal simple
resolutions, and take L>10b. The interior simples have their full
resolutions on restriction. The terms above gl.dim D of the diagonal
resolution split between the two ends, by the boundary support
argument of the interval formula. With C the interval Cartan and E the
alternating sum of exterior multiplicity matrices through degree a−1,
the two matrices of Ω^a R are I−EC and I−CE. Thus δ(N) is the sum
of the upper diagonal entries of CE−EC. Only terms crossing the
midpoint survive. There E has the full inverse coefficients, giving

    δ(N) = [t⁰] tr(t C_D'(t) C_D(t)⁻¹) = d.

These are integer computations even over a field of positive
characteristic.

## The Serre determinant on a generator

Let A,B be basic selfinjective algebras without semisimple factors over
an algebraically closed field. First take a stable equivalence of
Morita type. Assume A has a grading with a Frobenius functional
supported in degree c≠0. We raise degrees by ⟨1⟩. Use
[Rouquier, arXiv:1008.1971v1](https://arxiv.org/abs/1008.1971v1),
`arxiv-source.tex` 2574–2608, to grade B and a reduced bimodule inducing
the equivalence F from A to B. We use F on graded modules. Write G for
its graded right adjoint and F′ for the graded right adjoint of G.
All three are exact, commute with grading shifts and preserve
projectives, by one-sided projectivity and Frobenius duality. Each
adjunction passes to the graded stable categories. There F is an
equivalence, G its inverse and F′ isomorphic to F. Thus no assertion
about equality of the two adjoints on ordinary graded modules is
required.

The radical is homogeneous and primitive idempotents can be taken
in degree zero. Indeed the grading torus preserves the radical,
acts trivially on a basic semisimple quotient, and taking the
zero component surjects onto this quotient, with nilpotent kernel.
A graded lift of an ungraded indecomposable is unique up to shift
when it exists. Decompose a pair of inverse maps into homogeneous
pieces and use locality on their degree-zero composites. When
removing projective summands from a graded module, all ordinary
projective summands can be removed by graded splittings up to shifts,
by the same argument applied to inclusion and retraction of one
indecomposable projective at a time.

For the graded simples L_j of B choose individual shifts so that
the projective-free parts of G L_j start in degree zero. These
parts are nonzero since there are no projective simples. Use the
corresponding shifts for their projective covers. In these bases
both graded Nakayama functors act on the respective simple sets
by a permutation followed by ⟨−c⟩. On A this follows from the
homogeneous Frobenius form, as ν_A is a degree-preserving twist
followed by ⟨−c⟩. On B, ν_B takes each graded simple to a shifted
simple since B is selfinjective. Stably G intertwines the two
Nakayama functors because they are Serre followed by suspension
and G induces a triangle equivalence. Comparing least degrees
in the projective-free representatives gives shift −c. The same
permutations and shifts apply to the projective covers. See the
[graded duality argument](2026-11-19-074802-graded-hereditary-count-and-radical-cube-zero.md)
and the [normalization of the lifts](2026-12-05-183351-permutation-characters-under-independent-positive-gradings.md#graded-representatives-on-both-sides).
Neither step uses positivity.

Use the [generator construction](2026-12-05-183132-serre-operators-on-generator-endomorphism-algebras.md)
of /root/ausgen. Take U the basic sum of the nonzero radical truncations
of A-projectives, with generators in degree zero, and V the shifted
B-projectives above together with the projective-free parts of F X
for nonprojective summands X of U. Let L_A,L_B be the free
ℤ[t,t⁻¹]-modules on these two lists, shifts acting by t, and let
P_A,P_B be the submodules on the original projectives. The three
functors carry the respective additive closures with shifts into
one another. Modulo projectives the matrices of F and F′ both send
the remaining basis to the corresponding basis. The matrix of G is
inverse there.

Both opposite endomorphism algebras have finite global dimension.
For U this is the Auslander–Dlab–Ringel construction, see
[Conde, arXiv:1506.07923v2](https://arxiv.org/abs/1506.07923v2),
`QH_Struc_EndG.tex` 145–161, 302–332. For V one can also see this
directly on the ungraded lists. Precomposition with F on contravariant
functors takes representables to representables by adjunction with
G. Precomposition with G does the same by G ⊣ F′. Both are exact.
The composite on functors on add V contains the identity as a summand
since FG contains the identity on B-mod, using the reduced ungraded
biadjoint pair of Morita type as in the generator construction.
This bounds the projective dimensions on add V by the global
dimension on add U. Equivalently use the induced Morita-type
equivalence of that construction.

On either list use the sesquilinear form h with Gram matrix H given
by the dimensions of homogeneous maps in all degrees,

    h(X,Y) = Σ_d dim Hom_d(X,Y) t^d,       h(x,y)=x* H y,

where * means transpose and t↦t⁻¹. These are the graded Cartan
matrices of the two opposite endomorphism algebras. In particular
both determinants are constant by the corollary. Set S=H⁻¹H*,
so h(y,Sx) is the conjugate of h(x,y), and det S=1. For an original
projective P, projective duality identifies S[P] with [νP].
Consequently S preserves the original projective submodule and

    det(S_A | P_A) = ±t^(−c s(A)),      det(S_B | P_B) = ±t^(−c s(B)).

By adjunction,

    h_B(y,S_B F x) = conjugate(h_B(F x,y))
                    = conjugate(h_A(x,G y))
                    = h_A(G y,S_A x) = h_B(y,F′ S_A x).

Thus S_B F=F′ S_A. Modulo P_A and P_B, the two maps F and F′ agree
and are isomorphisms. The induced Serre operators on the quotients
are therefore conjugate. Their determinants agree. Since both full
determinants are 1, the two displayed projective determinants agree.
Comparison of exponents gives s(A)=s(B), as c≠0. Neither original
Cartan matrix was inverted.

## Additive equivalences and the source conditions

By [realization](2026-12-05-163727-realizing-simple-minded-systems-by-stable-equivalences-of-morita-type.md),
a finite generating system of pairwise orthogonal stable bricks on A
is realized by a stable equivalence of Morita type from a selfinjective
algebra having one simple per member. Generation here uses unshifted
extensions, finite sums and summands. Thus every such system has s(A)
members. For a product the members lie in single blocks and generation
restricts to each block. One can also reverse and rescale the individual
gradings to use a common c.

For an arbitrary additive stable equivalence to a selfinjective source,
the images of the nonprojective simples form such a system by
[Koenig–Liu, arXiv:1009.1427v1](https://arxiv.org/abs/1009.1427v1),
`arxiv-source.tex` 256–302, 345–385, 474–482, 693–697, as detailed in the
[simple-system argument](2026-11-19-074802-graded-hereditary-count-and-radical-cube-zero.md).
Indeed their auxiliary terms over the selfinjective algebra are
projectives or nodes, and every node is already in the system.
For node-free selfinjective pairs it suffices to use
[transport of extension middle terms](2026-11-19-092159-descent-by-composition-factors.md#transport-of-extensions).
We have used exactness for the new bimodule functor only. This
proves 2. For 3 apply the [Xi–Zhang reduction](2026-08-05-221636-representation-finite-and-frobenius-finite-audit.md)
to the node-free models. Semisimple factors contribute zero.

Here is the grading normalization for a connected basic selfinjective
algebra. Give P_i top degree zero. Write

    ν P_i ≅ P_{π i}⟨−d_i⟩,

so d_i is the degree of the simple socle of P_{π i}. For a common
multiple l of the cycle lengths of π, the functor ν^l shifts each
projective by −b_i, where b_i is the sum of the l successive d's.
A nonzero graded Hom space summed over all degrees has finite nonempty
degree support. Its invariance under ν^l forces b_i=b_j whenever
Hom(P_i,P_j)≠0. Thus all b_i equal b by connectedness. In particular
b≠0 precisely when Σ d_i≠0. Multiply all degrees by l and choose
integer shifts a_i of the new projectives satisfying

    a_{π i} − a_i = b − l d_i.

The right sides sum to zero around each cycle. In the resulting
grading on the opposite endomorphism algebra of these projectives
all simple socles have degree b. This is the same ungraded basic
algebra. A linear functional supported in degree b and nonzero on
each simple socle is Frobenius since the regular socle is
multiplicity-free and essential. If the initial grading is nonnegative
and nontrivial, the positive-degree ideal meets the socle, so b>0.
For a trivial extension use degrees zero and one on the original
algebra and its dual, respectively, with the evaluation-at-unit form.
Passing to a full basic corner here gives the trivial extension of
the corresponding basic corner.

Finally, the Frobenius part of the node-free model is, up to basic
and opposite conventions, an idempotent corner of the original
basic algebra. This follows from [Xi–Zhang, arXiv:2207.10848v5](https://arxiv.org/abs/2207.10848v5),
`arxiv251013.tex` 487–531, 853–869, as detailed in the
[corner deduction](2026-12-23-110712-chen-xing-zhang-simple-minded-systems-and-the-stable-simple-count.md#frobenius-parts).
The idempotent can be chosen as a sum of degree-zero primitive
idempotents. A nonnegative grading with semisimple degree-zero part
restricts to one of the same kind. Every nonsemisimple block of
that corner has a nontrivial grading, so 3 proves 1.

## Canonical implications

The exponent in Claim 70 vanishes also for mixed degrees.
This is a one-sided graded source theorem for C5. It does not yet
handle arbitrary algebras over any chosen field. In particular a
grading concentrated in degree zero gives no comparison of exponents.
