Date: 2026-12-31T21:15:41+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent for the stated class, without independent audit
or owner check. Zhang's unrestricted conjecture remains open.

# Finite weak systems represented by modules and first cosyzygies

This settles the mixed trivial-extension case isolated in the
[September handoff](../../../results/homological-implications/campaign-28-boundaries/papers/wsms-mixed-trivial-extension-boundary.md)
of Zhen Zhang's Conjecture 5.18,
[arXiv:2509.24184v2](https://arxiv.org/abs/2509.24184v2),
TeX lines 221–249 and 2252–2254. The proof works more generally for
selfinjectives with the indicated ordinary Hom vanishings.

Let \(A\) be a finite-dimensional selfinjective algebra over any field.
Use finite right modules and write \(H\) for stable Hom,
\(\Sigma=\Omega^{-1}\), and \(\nu\) for the Nakayama functor.
A finite weakly simple-minded system is a finite orthogonal family of
stable bricks \(\mathcal S\) such that \(H(\mathcal S,X)\ne0\)
for every nonzero stable \(X\). Stable endomorphism division algebras
are allowed. The goal is generation by finite unshifted extensions
in the stable category.

## Theorem

Suppose the family splits as
\[
                  \mathcal S=\mathcal D\ \sqcup\ \Sigma\mathcal U,
\]
where \(\mathcal D,\mathcal U\) consist of projective-free modules.
Suppose each is an ordinary semibrick and
\(\operatorname{Hom}_A(\mathcal D,\mathcal U)=0\).
Then \(\mathcal S\) generates by extensions. Its cardinality is the
number of nonprojective simple \(A\)-modules.

In particular, let \(I\) be a two-sided ideal with
\(\{a\in A:aI=0\}\subseteq I\).
Assume that \(\nu\) preserves the subcategory annihilated by \(I\), as is automatic for symmetric \(A\). If each member is represented either by a module killed by \(I\)
or by the first cosyzygy of such a module, the conclusion holds.
Taking \(A=T(B)=B\ltimes DB\), \(I=DB\), gives the mixed case for
**every** finite-dimensional \(B\). No condition on the global
dimension or representation type of \(B\) is needed.

## From stable detection to a torsion pair

Discard semisimple blocks. Every remaining ordinary simple is now
nonprojective. By Chen–Xing–Zhang,
[arXiv:2612.34085v1](https://arxiv.org/abs/2612.34085v1),
TeX lines 345–385, the Nakayama functor permutes the family.
Apply the result blockwise if necessary. It preserves the two parts
separately. Indeed if \(\nu D\simeq\Sigma U\) in the stable category,
Serre duality would give
\[
       H(D,U)^*\simeq H(U,\Omega\nu D)\simeq H(U,U)\ne0 ,
\]
contrary to the assumed vanishing. Finiteness and the use of
projective-free representatives now give \(\nu\mathcal D=\mathcal D\)
and \(\nu\mathcal U=\mathcal U\) even on module isoclasses.

For every nonprojective indecomposable \(X\), detection and
\(H(\Sigma U,X)^*\simeq H(X,\nu U)\) imply that at least one of
\[
            \operatorname{Hom}_A(\mathcal D,X),\qquad
            \operatorname{Hom}_A(X,\mathcal U)                 \tag{1}
\]
is nonzero. The same holds for an indecomposable projective \(P\).
Otherwise the first group vanishes on its simple socle and the
second vanishes on its simple top. Since
\(\nu(\operatorname{soc}P)\simeq\operatorname{top}P\), the second
group also vanishes on the socle, a contradiction.

Put \(\mathcal T=\operatorname{Filt}(\operatorname{Fac}\mathcal D)\)
and \(\mathcal F=\operatorname{Filt}(\operatorname{Sub}\mathcal U)\).
Here Fac and Sub allow finite sums and Filt takes finite extension
closure. The ordinary cross vanishing implies
\(\mathcal T\subseteq{}^\perp\mathcal U\) and
\(\mathcal F\subseteq\mathcal D^\perp\). These perpendiculars are
taken in the module category. The quotient of any
\(X\in{}^\perp\mathcal U\) by its maximal \(\mathcal T\)-submodule
lies in both perpendiculars, hence vanishes by (1). Dually every
member of \(\mathcal D^\perp\) belongs to \(\mathcal F\). Thus
\((\mathcal T,\mathcal F)\) is a torsion pair generated and cogenerated
by finite families. The
[Artin bicompactness theorem](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md)
(asai-bicompact Claim 1) gives a length HRS heart
\[
                  \mathcal H=\mathcal F[1]*\mathcal T
                  \ \subset D^b(\operatorname{mod} A).
\]

## Identifying the simple objects

The pair \((\mathcal F[1],\mathcal T)\) is a torsion pair in
\(\mathcal H\), so every simple object is in one half. Every nonzero
\(Z\in\mathcal T\) receives a nonzero map from some \(D\in\mathcal D\)
by (1). Dually each nonzero \(Z\in\mathcal F[1]\) maps nontrivially
to some \(U[1]\).

If \(L\) is simple in the first of these tests, a nonzero
\(D\to L\) is epic in \(\mathcal H\). Its kernel belongs to
\(\mathcal T\), which is subobject closed in the heart. If nonzero
this kernel receives a nonzero map from \(\mathcal D\), giving a
nonzero map to \(D\) that cannot be an isomorphism. This contradicts
the ordinary semibrick condition. Thus \(L\simeq D\). Conversely
every simple quotient of \(D\) belongs to \(\mathcal T\), since
\[
  \operatorname{Hom}_{\mathcal H}(D,U[1])
       =\operatorname{Ext}^1_A(D,U)=H(D,\Sigma U)=0
\]
and any nonzero object of \(\mathcal F[1]\) maps to some \(U[1]\).
For this last implication compose that map with the epimorphism.
Thus each \(D\) is simple by the semibrick property. Dually the simples
in \(\mathcal F[1]\) are exactly \(\mathcal U[1]\). In particular
the stable images of all the simples of the heart are precisely
\(\mathcal S\).

## Unshifted generation

The heart and its bounded \(t\)-structure are invariant under \(\nu\).
By Koenig–Yang,
[arXiv:1203.5657v4](https://arxiv.org/abs/1203.5657v4),
TeX lines 1076–1126 and 1368–1392, this \(t\)-structure corresponds
to a silting complex \(P\) of projectives, uniquely up to additive
closure. Its heart consists of the \(X\) for which
\(\operatorname{Hom}(P,X[j])=0\) whenever \(j\ne0\). Thus
\(\operatorname{add}\nu P=\operatorname{add}P\), and Serre duality
on perfect complexes gives
\[
  \operatorname{Hom}(P,P[-j])^*
       \simeq \operatorname{Hom}(P,\nu P[j])=0\quad(j>0).
\]
So \(P\) is tilting and belongs to \(\mathcal H\). It is a projective
generator of this heart. Indeed \(\operatorname{Hom}(P,-)\) is exact
there, vanishes on no nonzero object since \(P\) generates the
perfect complexes, and is finite-dimensional. Evaluation therefore
gives an epimorphism from a finite sum of copies of \(P\).
Dually \(\nu P\) is an injective cogenerator, by the pairing
\(\operatorname{Hom}(P,X)^*\simeq\operatorname{Hom}(X,\nu P)\).

Pass to the quotient by perfect complexes, identified with the stable
module category by the selfinjective case of the Buchweitz equivalence.
Every object of the heart maps to a finite extension of members of
\(\mathcal S\). Moreover the image of the heart is closed under both
shifts. Kernels of the above epimorphisms and cokernels of the dual
monomorphisms realize the inverse and forward shifts, since both
\(P\) and \(\nu P\) vanish in the quotient. Bounded cohomology
filtrations for the tilted \(t\)-structure therefore give generation
by unshifted extensions in the stable category. The simple count
follows by comparing the ranks of \(K_0(\mathcal H)\) and
\(K_0(\operatorname{mod} A)\) after discarding semisimple blocks.

## The ideal criterion

For modules killed by \(I\), any map factoring through a projective
is zero. Indeed a map to \(A\) lands in the annihilator
\(\{a:aI=0\}\subseteq I\) and every map out of \(A\) to such a
module kills \(I\). Thus the two families are ordinary semibricks.
It remains to justify the ordinary cross vanishing, since the
original orthogonality involved a shift.

Choose the first part to contain all members represented by modules
annihilated by \(I\). Nakayama stability of the family and the
invariance hypothesis on this subcategory show that \(\nu\) preserves
each part separately. Thus
\[
     H(D,U)^*\simeq H(\Sigma U,\nu D)=0
\]
by orthogonality of the original system. This is ordinary Hom vanishing
by the preceding factorization observation. The theorem applies.
For \(T(B)\) the ideal \(DB\) is its own annihilator because \(DB\)
is faithful over \(B\), and the algebra is symmetric.

This argument uses ordinary Hom only for the two unshifted families
and their cross vanishing. In an arbitrary weak system those ordinary
conditions need not be part of the stable data. Thus the unrestricted
Conjecture 5.18 is not inferred.
