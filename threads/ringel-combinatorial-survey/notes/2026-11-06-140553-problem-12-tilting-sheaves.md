# Full Kronecker embeddings for tilting sheaves

Date: 2026-11-06T14:05:53+09:00
Agent: Codex

Status: proved/agent, using the standard weighted-projective-line facts
identified in section 7. Not independently audited or owner-checked; no
claim of historical novelty. This is a positive class for Problem 12,
not a resolution for arbitrary tame algebras.

## 1. Statement and scope

Let X be a Geigle–Lenzing weighted projective line over an algebraically
closed field k. Let T be a tilting sheaf in coh X, and set B=End_X(T),
with composition as multiplication and right-module conventions. Write
T=V⊕Z, where V is a vector bundle and Z has finite length. For an
ordinary point x (one of weight one), write S_x[n] for the unique
length-n torsion sheaf with support x.

There is a k-linear fully faithful exact functor

```text
F: mod K(2) → mod B
```

whose image contains Hom_X(T,S_x[n]) for every ordinary x and every n≥1.
For each x these images constitute an entire homogeneous Auslander–Reiten
tube, and n is their quasi-length. Consequently F restricted to Ringel's
subcategory L is a controlled exact embedding, with zero control class,
containing all these tubes simultaneously.

Moreover, if e∈B is the projection onto Z, then

```text
ann_B Hom_X(T,S_x[n]) = BeB       for every ordinary x and every n≥2.
```

In particular, when T is a tilting bundle, the second module in each
ordinary tube is faithful. The hypotheses do not require B to be tame;
the tame instances are positive cases of Problem 12. No assertion is
made that every homogeneous tube of an arbitrary tame algebra has this
description. Tilting complexes with summands in different degrees are
not included in the statement.

## 2. Forgetting flags preserves rigidity of vector bundles

Use the quasi-parabolic description of vector bundles on X. A bundle W
is an ordinary vector bundle E on P¹ equipped with a descending flag in
the fiber at each weighted point. Morphisms preserve these flags. Choose
the convention in which O_X(mc) has underlying bundle O_P¹(m) and all
proper flag spaces zero; c is the common degree p_i x_i of the weights.

The forgetful map

```text
Ext¹_X(W,W) → Ext¹_P¹(E,E)
```

is surjective. To see this, start with an extension of ordinary bundles
0→E→D→E→0. At each weighted point, choose a splitting of the sequence
of fibers and put the direct-sum flag on D's fiber. The resulting flags
make the sequence exact at every flag space. In the local graded model
this is an extension of vector bundles on X. Forgetting its flags gives
the original extension. A splitting on X also gives an ordinary splitting.

If W is rigid, E is therefore rigid. By the Birkhoff–Grothendieck
decomposition and H¹(P¹,O(d))=0 exactly when d≥−1, this says

```text
E ≅ O(s)^u ⊕ O(s+1)^v
```

for some integer s and u,v≥0: two line summands differing by at least
two would give a nonzero Ext¹ between them. Dualizing a bundle and
tensoring it by a line bundle preserve rigidity. Thus this conclusion
also applies to the underlying bundle of V*⊗L for every line bundle L
on X.

For later use, the same flag convention gives

```text
Hom_X(O_X,W(mc)) ≅ H⁰(P¹,E(m)),
Ext¹_X(O_X,W(mc)) ≅ H¹(P¹,E(m)).
```

For Hom, the source has zero proper flags, so there is no flag condition.
For Ext, an ordinary extension of O by E has a unique compatible flag
structure on its middle term: its proper flags are the images of those
of E. This gives the asserted bijection on extension classes. Since V
is locally free, tensor-Hom adjunction then computes Hom and Ext from
V to a line bundle using V* tensored with that line bundle.

## 3. Choosing a line bundle perpendicular to the torsion summands

First, a rigid object in a standard tube of rank p omits at least one
simple composition factor. Identify the tube with nilpotent representations
of the cyclically oriented p-cycle. If the object's dimension vector d
were positive at every vertex, the nilpotent locus would be a proper
closed subset of the irreducible affine space Rep_d of all representations
of that quiver. It is proper because one can put an identity around a
cycle of one-dimensional subspaces. But the hereditary quiver formula

```text
dim Rep_d − dim Orbit(M) = dim Ext¹(M,M)
```

would make the orbit of a rigid M open and dense in Rep_d, an impossibility
for an orbit contained in that proper closed subset. The Ext¹ calculation
is unchanged on restricting to nilpotent representations, since that
subcategory is extension closed. This also proves that a rigid sheaf
has no nonzero summand supported at an ordinary point (p=1).

Apply this to the component of τZ at each weighted point. Choose a
missing simple there. The local character of a line bundle L can be
chosen so that Hom_X(L,τZ) evaluates precisely these missing components,
and hence vanishes. Such choices can be made independently at the
weighted points: twisting by x_i changes the character at point i,
and the residues of the x_i generate the independent cyclic character
groups modulo c. Serre duality and the absence of maps from torsion
sheaves to bundles give

```text
Hom_X(Z,L(mc)) = Ext¹_X(Z,L(mc)) = 0       for every integer m.
```

Twisting by c leaves all these local characters unchanged. This is the
only additional choice required when T has torsion summands.

## 4. A Kronecker derived subcategory lying in the module heart

Let E be the ordinary bundle underlying V*⊗L for the L just chosen.
Section 2 gives E=O(s)^u⊕O(s+1)^v. Put a=−s. The two line bundles

```text
Q_0=L((a−1)c),       Q_1=L(ac)
```

form a strong exceptional pair: their endomorphism rings are k,
Hom_X(Q_0,Q_1) has dimension two, Hom_X(Q_1,Q_0)=0, and all their
Ext¹ groups vanish. This follows either from the canonical tilting
bundle or from the ordinary O(m) cohomology calculation in section 2.
Thus Q=Q_0⊕Q_1 has endomorphism algebra K(2), and derived tensor with
Q gives a fully faithful functor

```text
Ψ: Dᵇ(mod K(2)) → Dᵇ(coh X).
```

Concretely, replace the two indecomposable projectives in a bounded
projective complex by Q_0,Q_1. The Hom and Ext calculations above make
this fully faithful, and K(2) has finite global dimension.

Label the Kronecker indecomposables by
dim P_n=(n,n+1), dim I_n=(n+1,n), and regular R_(x,n).
The usual projective-line description, with this choice of Q, gives

```text
Ψ(P_n) = L((a+n−1)c),                 n≥0,
Ψ(I_n) = L((a−n−2)c)[1],              n≥0,
Ψ(R_(x,n)) ≅ S_x[n]                  for ordinary x.
```

These identifications also follow by applying Hom(Q,−) to line bundles,
the Euler sequences, and the cokernels of the linear forms in the
two-dimensional space Hom(Q_0,Q_1). Tensoring by L does not change the
isomorphism class of a sheaf supported at an ordinary point.

Now compose Ψ with the tilting equivalence
Φ=RHom_X(T,−):Dᵇ(coh X)→Dᵇ(mod B). We check its values on all
Kronecker modules, including the two simples P_0 and I_0.

For P_n, its Hom and Ext against V are the H⁰ and H¹ of

```text
E(a+n−1) = O(n−1)^u ⊕ O(n)^v.
```

The H¹ vanishes for every n≥0. For the unshifted line bundle in Ψ(I_n),
the corresponding ordinary bundle is

```text
E(a−n−2) = O(−n−2)^u ⊕ O(−n−1)^v.
```

Its H⁰ vanishes for every n≥0, so the shift [1] leaves cohomology only
in degree zero. The Z contribution vanishes in both cases by section 3.
For every regular module, Ψ gives a torsion sheaf. Ext¹ from V to it
vanishes by Serre duality. The Z contribution is zero as well:
Hom_D(Z,Q[j])=0 for every integer j, so this vanishing extends to
the triangulated subcategory generated by Q. This includes regular
parameters at weighted points;
their images need not be mouths of homogeneous tubes.

Thus ΦΨ sends every K(2)-module to a B-module concentrated in degree
zero. Its restriction F is fully faithful, since both derived functors
are fully faithful. It is exact: a short exact sequence in mod K(2)
gives a triangle, and the cohomology sequence of its image is short
exact because all three images are modules. This proves the embedding.

The integers u and v must in fact both be positive. If v=0, the image
of P_0 would vanish; if u=0, the image of I_0 would vanish. Either
conclusion contradicts full faithfulness. No extra positivity hypothesis
was assumed.

## 5. The ordinary families are whole tubes

For an ordinary x, the almost split sequences in coh X are

```text
0 → S_x[n] → S_x[n−1] ⊕ S_x[n+1] → S_x[n] → 0,
```

where S_x[0]=0. All their terms are sent by Φ to modules. The induced
triangles are Auslander–Reiten triangles, since Φ is an equivalence.
Consequently their degree-zero sequences are almost split sequences
in mod B. The modules N_n=Hom_X(T,S_x[n]) are indecomposable and
pairwise nonisomorphic. These sequences give all their predecessors and,
by τ-periodicity, successors. Hence they form a whole homogeneous tube
with mouth N_1 and quasi-length indexing n. In particular, the statement
is stronger than realization of a parameterized family.

## 6. Detection of the annihilator at the second module

Let E_V be the ordinary bundle underlying V. By section 2 it has two
adjacent splitting degrees. Thus

```text
Hom_P¹(E_V,E_V(−2x))=0
```

for every point x. End_X(V) injects into End_P¹(E_V), since its
endomorphisms are precisely the flag-preserving bundle maps.
If an endomorphism of V acts as zero by precomposition on
Hom_X(V,S_x[2]), its restriction to the length-two neighborhood of x
is zero. Indeed V is locally free there and its dual over k[t]/(t²)
separates endomorphisms. The underlying bundle map therefore factors
through E_V(−2x), so it is zero. This proves faithfulness of
Hom_X(V,S_x[2]) over End_X(V).

There are no maps Z→V, and Hom_X(Z,S_x[n])=0 for ordinary x.
The quotient of End_X(V⊕Z) by the ideal BeB is consequently End_X(V):
the V-to-V corner of the factorization ideal is zero. The preceding
faithfulness calculation proves ann_B N_2=BeB. For n≥2, the tube
inclusions N_2→N_n and the fact that BeB annihilates every N_n give
ann_B N_n=BeB.

## 7. Source checks and attribution

The construction above combines standard inputs with the displayed
arguments. It is recorded at constructing-agent level, not as a newly
discovered theorem of the cited authors.

- W. Crawley-Boevey, *General sheaves over weighted projective lines*,
  [arXiv:math/0512079v2](https://arxiv.org/abs/math/0512079v2), local
  `source/arxiv-source.tex`, lines 1743–1804: line-bundle conventions,
  ordinary torsion presentations, and canonical tilting bundle;
  lines 2057–2070: the quasi-parabolic model and its line-bundle
  normalization. Lines 2131–2160 give the related balanced-underlying-bundle
  statement for a general sheaf. Section 2 here proves the rigid-object
  assertion directly by lifting extensions, rather than assuming a
  rigid object is generic.
- X.-W. Chen and H. Krause, *Introduction to coherent sheaves on weighted
  projective lines*, [arXiv:0911.4473v3](https://arxiv.org/abs/0911.4473v3),
  local `source/wpl.tex`, lines 243–290: arbitrary algebraically closed
  fields and the sheaf categories; lines 1374–1384: nilpotent cyclic-quiver
  model; lines 1754–1761: the tilting derived equivalence. The displayed
  definition of Serre duality is at lines 1251–1263.
- M. Barot, D. Kussin and H. Lenzing, *Extremal properties for
  concealed-canonical algebras*,
  [arXiv:1208.3761v2](https://arxiv.org/abs/1208.3761v2), local
  `source/arxiv-source.tex`, lines 655–662: tilting-sheaf definition and
  identification of tilting-bundle endomorphism algebras as concealed
  canonical. This is terminology and context, not a cited resolution of
  Problem 12. The versioned source was fetched and its selected catalog
  audit passed.

No claim depends on the QPA walks in the preceding tilting note. No
computational certificate or new data output is used here.

## Canonical implications

This supplies global control, not only tube transport, for the ordinary
tubes obtained from tilting sheaves on weighted projective lines.
For these tubes the annihilator obstruction is impossible already at
quasi-length two. Further searches for a counterexample should therefore
use tubes outside this description, or a different obstruction. The
statement does not identify arbitrary tame algebras with endomorphism
algebras of tilting sheaves, and does not settle Problem 12 in general.
