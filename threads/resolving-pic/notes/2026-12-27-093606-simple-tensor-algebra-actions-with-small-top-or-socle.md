# Tensor algebra actions with simple top or socle

Date: 2026-12-27T09:36:06+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Here is a version of the [tensor algebra argument](2026-12-27-082224-polynomial-growth-and-bimodule-traces.md)
with no growth condition. It provides an exact finite-field
congruence and a necessary configuration for trace discrepancy.

Use a split basic finite-dimensional algebra R over k=𝔽_q, a
finite R-bimodule M projective on both sides and N=T_R(M).
Let P_i,I_i be the indecomposable projectives and injectives
at the vertex simples S_i. Write A,B for the matrices of
M⊗_R− on projective and simple classes as in the polynomial
growth argument, and J=rad R. For each nonzero R-module X put

    a(X)=# { [f] ∈ ℙ Hom_R(M⊗_R X,X) :
                f makes X a simple N-module }.

Scalar multiples indeed have the same invariant submodules.
The restriction to nonzero actions is included in projectivization.
All vector spaces, submodules and simplicity are over k.

**Proposition.** One has, modulo q−1,

    tr A − tr B ≡ Σ_i Σ_{W⊆JP_i, soc(P_i/W) nonsimple} a(P_i/W)
                  − Σ_j Σ_{soc I_j⊆X⊆I_j, top X nonsimple} a(X).  (1)

In particular the terms involving modules simultaneously cyclic
with simple top and cocyclic with simple socle cancel. Over ℂ
the analogous formula is an ordinary equality with Euler
characteristics of constructible sets in place of counts, with
the outer sums interpreted by Euler integration.

## Proof

The projective action space on P_i has an open part where the
action map is surjective. Its cardinality is congruent to A_ii,
since surjectivity is equivalent to a nonzero composite with the
top projection and

    Hom_R(M⊗P_i,P_i) → Hom_R(M⊗P_i,S_i)

is onto by projectivity, with target dimension A_ii. The
cardinality of projective n−1 space is congruent to n, including
the empty case n=0.

For each such action the module P_i has a unique simple N-quotient
up to quotient isomorphism. In fact any proper N-submodule is an
R-submodule lying in JP_i. Their sum is therefore also proper.
The simple quotient has nonzero action, by surjectivity. For a
prescribed W⊆JP_i and simple projective action class on P_i/W,
the lifts to P_i form an affine space. Choose a representative
of the quotient action, compose with M⊗P_i→M⊗(P_i/W) and lift
along P_i→P_i/W using projectivity. Normalizing the prescribed
action removes the scalar ambiguity. Each lift is surjective by
the top test and has W as its unique maximal N-submodule. Hence

    tr A ≡ Σ_i Σ_{W⊆JP_i} a(P_i/W).

The dual calculation on right modules gives

    tr B ≡ Σ_j Σ_{soc I_j⊆X⊆I_j} a(X)

by duality of left and right N-modules.

For fixed i,j take the set of pairs consisting of a nonzero
map P_i→I_j up to scalar and a simple projective action class
on its image. Count by the kernel W first. The quotient P_i/W
must have simple socle S_j. Every embedding of this quotient
in I_j up to scalar corresponds to one map with that kernel,
and the set of embeddings up to scalar is affine. Indeed the
restriction to S_j is onto by injectivity of I_j, and after
prescribing a nonzero restriction any such map is monic by
essentiality of the socle. Thus modulo q−1 the count is the
first sum restricted to this socle. Counting instead by the
image X gives the second sum restricted to top S_i, since
epimorphisms from P_i onto that image up to scalar form an
affine space by projectivity and the top test. This proves
the cancellation.

Over ℂ use the same argument with the constructible Euler
characteristic. All the sets and maps are constructible by
stratifying by dimensions, taking matrix coordinates on
Grassmannians, and projecting out possible proper invariant
submodules. The unique maximal N-submodule in the first count
can equivalently be specified as the kernel yielding a simple
quotient. The affine fibers have Euler characteristic one, so
additivity and the fiber formula give (1) without a modulus.

## Consequence

Over ℂ or over split finite fields after extension to arbitrarily
large finite fields, a trace difference forces a finite-dimensional
simple N-module with simple R-top and nonsimple R-socle, or the
opposite. The witness has dimension at most the dimension of R.
One can also take it geometrically simple over an algebraic closure
of a finite field. Indeed over any of the finite fields a
simple N-module with simple R-top has endomorphism division
algebra embedded in k by its top action. It is therefore
absolutely simple, as follows from the full matrix simple
quotient acting on it. The simple-socle case is dual.
This does not prove cancellation of the two remaining sums.
