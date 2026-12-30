# Ext and homological consequences of the twisted periodic counterexample

Date: 2026-09-08T23:00:56+09:00
Agent: /root, with independent consequence audits by
/root/boundedness_construction and /root/phantom_presilting
Status: proved/agent consequences; source theorems identified below

Let Λ=Λ(q) be the algebra of [the construction note](2026-09-08-222812-twisted-periodic-algebra-with-a-nonperiodic-module.md),
over an algebraically closed field k with q of infinite multiplicative
order. Modules are finite-dimensional right modules, and paths multiply in
traversal order. These consequences do not supply a second refutation of
a still-open classical conjecture.

## Complete Ext calculation

Write P_i=e_iΛ. The two-dimensional module U_λ has dimension vector
(1,1,0), with a=λ, A=1 and all other arrows zero. The established exact
minimal sequence is

```text
0 → U_(qλ) → P2 --left(a−λA)→ P1 → U_λ → 0.
```

The inclusion sends the vertex-1 generator to BC+qλbc. Thus the entire
minimal resolution has terms P_(2m)=P1 and P_(2m+1)=P2, with

```text
d_(2m+1) = left(a−q^mλ A),
d_(2m+2) = left(BC+q^(m+1)λbc).
```

Applying Hom_Λ(−,U_μ) gives one-dimensional cochain spaces. Its even
differential is multiplication by μ−q^mλ and its odd differential is
zero. Hence, for every m≥0, as vector spaces,

```text
Ext^(2m)(U_λ,U_μ) ≅ Ext^(2m+1)(U_λ,U_μ)
                 ≅ k if μ=q^mλ, and 0 otherwise.          (1)
```

Here Ext^0 means Hom; no multiplicative identification between different
degrees is asserted. In particular,

```text
End(U_λ)=k,  Ext¹(U_λ,U_λ)=k,  Ext^i(U_λ,U_λ)=0 for i≥2.
```

Since Λ is self-injective and U_λ is nonprojective, pd U_λ=∞ and
Ext^i(U_λ,Λ)=0 for i>0.

## Failures of already-refuted universal assertions

**Generalized Auslander–Reiten.** The implication
Ext^i(M,M⊕Λ)=0 for i>n ⇒ pd M≤n fails at n=1. This does not refute
ordinary Auslander–Reiten: U_λ has nonzero Ext¹ with itself. The universal
generalized assertion was already refuted by Schulz's quantum exterior
algebra example, as recorded by Diveris, *Finitistic Extension Degree*,
arXiv:1111.7281v2, `source/arxiv-source.tex`, lines 241–246, and
[homological-implications:17](../../homological-implications/CLAIMS.md#17-numerical-garc-is-refuted-and-is-strictly-stronger-than-arc).

**Auslander's eventual-Ext condition AC, and UAC.** Fix U_λ and take
N_m=U_(q^mλ), m≥1. The only nonzero Ext groups from U_λ to N_m occur
in degrees 2m and 2m+1. They eventually vanish, but their last nonzero
degree has no bound depending only on U_λ. Thus AC and its uniform
version fail. Their universal versions were already known to fail; see
Diveris, the same source, lines 82–99, and the Jørgensen–Şega source
recorded in homological-implications:33.

**Finitistic extension degree.** For V_m=U_λ⊕U_(q^mλ), m≥1, formula
(1) gives extdeg(V_m)=2m+1: the reverse cross-Ext is zero in every
nonnegative degree and each diagonal has positive Ext only in degree one.
Thus fed(Λ)=∞, witnessed by modules of dimension four. This concerns
the last nonzero self-extension degree, not projective dimension.

The symmetric Auslander condition also fails: its hypothesis
Ext^{>0}(M,Λ)=0 and Ext^{>>0}(M,M)=0 holds for U_λ, while its conclusion
Ext^{>0}(M,M)=0 fails. The name of this condition imposes no symmetry
assumption on Λ. Duality transports the self-Ext examples to left modules;
for left AC use fixed source DU_λ and targets DU_(q^(-m)λ).

## Positive classical properties of every twisted periodic algebra

Let A be finite-dimensional self-injective over an algebraically closed
field, with Ω^d_(A^e)A≅_1A_φ for some d>0. Then every rigid module
without projective summands is periodic. Consequently every self-orthogonal
module is projective.

Indeed, tensoring the bimodule sequence gives
Ω^(dr)M≅M_(φ^r) in the stable category. For M without projective
summands, both sides have no projective summands, so these are actual
isomorphisms by Krull–Schmidt cancellation. All these modules have
dimension dim M. If Ext¹(M,M)=0, the syzygy equivalence preserves this
rigidity. There are only finitely many isomorphism classes of rigid modules
of a fixed dimension, by Voigt's lemma. Thus two of these syzygies repeat,
giving a positive period p of M. For nonzero M without projective summands,
the resulting stable isomorphism represents a nonzero element of

```text
Ext^p(M,M) ≅ stable Hom(Ω^p M,M).
```

This rules out self-orthogonality. Removing projective summands at the
start is legitimate since projectives are also injective.

The exact rigid-finiteness statement is in Chan–Darpö–Iyama–Marczinzik,
*Periodic trivial extension algebras and fractionally Calabi–Yau algebras*,
arXiv:2012.11927v4, `source/arxiv-source.tex`, lines 921–930. Dugas,
*On periodicity in bounded projective resolutions*, arXiv:1203.2408v1,
the theorem at `source/arxiv-source.tex`, line 129, proves the stronger
complexity-one/open-orbit result. No novelty is claimed for this argument.

Applied to Λ(q), it proves the following positive statements:

- Auslander–Reiten and the self-injective Tachikawa-II property hold.
- Boundedness holds: every basic self-orthogonal module is projective,
  hence has at most three indecomposable summands.
- Every Wakamatsu tilting module T is a projective generator. It is
  self-orthogonal, hence projective, and its defining monomorphism
  Λ→T0, with T0∈add T, splits because Λ is injective. Thus Λ∈add T.
  In particular the Proj=Inj conjecture holds in its Wakamatsu-tilting
  rank formulation |T|=|Λ|=3; the Wakamatsu tilting conjecture holds as well.
- The finitistic projective dimension is zero on both sides, and both
  regular-module injective dimensions are zero. Thus finitistic dimension
  and Gorenstein symmetry hold for this algebra.

The Boundedness and Proj=Inj formulations are those in Enomoto,
*Maximal self-orthogonal modules and a new generalization of tilting
modules*, arXiv:2301.13498v2, `source/arxiv-source.tex`, lines 999–1004.

## Hochschild cohomology and limits of transport

The standard cohomological finite-generation condition Fg fails for Λ.
Under Fg, every complexity-one indecomposable nonprojective module over a
self-injective algebra is periodic. U_λ contradicts that conclusion.
Source: Erdmann–Holloway–Snashall–Solberg–Taillefer, *Support varieties
for selfinjective algebras*, arXiv:math/0311311v1,
`source/arxiv-source.tex`, lines 813–822; Fg1 and Fg2 are defined at
239–246 and 374–384. This is also the contrapositive of the recorded
Fg⇒Periodicity implication, homological-implications:49.

Nevertheless every homogeneous element of HH^{>0}(Λ) is nilpotent, and

```text
HH*(Λ)/N ≅ k,
```

where N is the ideal generated by homogeneous nilpotent elements. This
is an exact consequence of Green–Snashall–Solberg, *The Hochschild
cohomology ring of a selfinjective algebra of finite representation type*,
Proc. AMS 131 (2003), 3387–3393, Theorem 1.6 and its proof, p.3392.
Despite the title, that theorem assumes indecomposability and actual
twisted periodicity, not finite representation type. In the nonperiodic
case Harada–Sai kills sufficiently long compositions representing powers
of positive-degree classes between bounded-dimensional twisted regular
syzygies. The source page was visually checked; the reusable derivative is
`references/derived/text/green-snashall-solberg-selfinjective-finite-type-theorem14.txt`,
PDF page 6.

Thus the example satisfies finite generation modulo homogeneous
nilpotence. No conclusion here determines finite-dimensionality or
Noetherianity of the full HH* ring, or eventual vanishing of Hochschild
homology. In particular no Han counterexample follows.

The Herschend–Iyama untwisting question assumes finite global dimension
(arXiv:0908.3510v2, `source/arxiv-source.tex`, lines 130–156 and 261–269).
Its equivalence with Periodicity concerns ordinary trivial extensions of
finite-global-dimension algebras (CDIM, lines 267–305 and 328–340).
Our Λ is nonsymmetric and therefore cannot be an ordinary trivial
extension, which is always symmetric. Moreover T(Λ) cannot be twisted
periodic: CDIM, lines 836–844, would then force gldim Λ finite. Neither
that finite-global-dimension question nor symmetry-restricted Periodicity
is refuted automatically. Infinite order of stable suspension also does
not by itself settle stable Calabi–Yau identities, which additionally
involve the Serre functor.

## Canonical implications

Claim 7 gains its exact Ext profile and reduced Hochschild ring. Claim 8
records the reusable rigidity argument and its positive classical
consequences. The general Periodicity counterexample remains proved/agent;
the campaign still has one classical resolution. No additional computation
or data output was needed for these deductions.
