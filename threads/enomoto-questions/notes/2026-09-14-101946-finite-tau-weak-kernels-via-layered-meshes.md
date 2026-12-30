# Minimal weak kernels from finite split τ-quivers

Date: 2026-09-14T10:19:46+09:00
Agent: /root
Status: proved/agent; not owner-checked

## The reconstruction theorem

Fix a field k. Let C be a Hom-finite k-linear Krull–Schmidt τ-category with
finitely many indecomposable isomorphism classes, and suppose
End_C(U)/rad End_C(U)=k for every indecomposable U. The intrinsic AR
τ-quiver determines the source and the minimal weak kernel of every minimal
right add M-approximation, including all summand multiplicities. The dual
statement holds for minimal left approximations and minimal weak cokernels.

The category need not be strict, triangulated, standard, or acyclic. The
field k is part of the fixed setting; this proof does not assert independence
from characteristic or reconstruction from arbitrary nonsplit valuations
without division-ring/bimodule data. In particular the theorem applies over
any fixed algebraically closed field.

The algorithm uses a finite acyclic layered τ-quiver. If J^(l+1)=0 in C,
then 3l+1 layers suffice. The integer l is computed from the original
τ-quiver by the radical-layer recursion. One computes the approximation and
its minimal weak kernel in the layered mesh category, then sums
multiplicities over copies of each original vertex. The proof below shows
that this folding preserves minimality, not just weak exactness.

## 1. The radical bound and the layered category

Write Q for the arrow quiver, with partial intrinsic translation τ=τ⁺.
Let θ=θ⁺ be the incoming-arrow matrix. Iyama's radical-layer theorem gives

```text
r₀(X)=e_X,
r₁(X)=θ e_X,
r_n(X)=(θ r_(n−1)(X)−τ r_(n−2)(X))_+.
```

The U-coordinate is dim_k J^n(U,X)/J^(n+1)(U,X). Define l to be the
largest n for which one of these vectors is nonzero. This is finite because
C is finite and Hom-finite. For a semisimple C, take l=0.

For an integer R≥0 form Q_R with vertices (U,i), 0≤i≤R. Each arrow U→V
of Q gives an arrow (U,i)→(V,i+1). Parallel arrows are retained. Put

```text
τ_R(V,j)=(τV,j−2) if τV≠0 and j≥2;
τ_R(V,j)=0 otherwise.
```

This is a split τ-quiver: for a translated endpoint, the arrows entering
it are paired with the arrows leaving its translate, exactly as in Q.
Choose any bijection between the parallel arrows in each such pair and
impose the mesh relation that the sum of paired two-arrow paths is zero.
Let D_R be the additive mesh category. Its quiver is acyclic, so it is
finite-dimensional and completion is unnecessary. Iyama I, 8.4, makes it
a τ-category with this intrinsic τ-quiver.

Every path from (U,i) to (V,j) has length j−i. Comparing the radical-layer
recursions gives, for 0≤i≤j≤R,

```text
dim_k D_R((U,i),(V,j)) = dim_k J^(j−i)(U,V)/J^(j−i+1)(U,V).     (1)
```

Indeed, up to layer n≤j, the lifted recursion is the original recursion
with its n-th vector placed in grade j−n. The removed translations below
grade zero cannot affect these layers. Hom spaces vanish if i>j, or if
j−i>l. In particular J_D^(l+1)=0 as well.

## 2. A functor to the original category

There exists a k-linear functor

```text
G:D_R→C,       G(U,i)=U,
```

whose arrow images are irreducible maps and form a basis of each relevant
irreducible space. It is not asserted that G is periodic in the grade,
or that C is the mesh category of its original quiver.

Construct the arrow images grade by grade. Suppose the arrows ending below
grade j have been chosen. Fix (V,j).

If τV=0, or j<2, choose arbitrary irreducible representatives for the
arrows entering (V,j). If τV≠0 and j≥2, all arrows leaving
(τV,j−2) have already been chosen: they end in grade j−1. Together their
images give a minimal left almost split map

```text
ν:τV→θV.
```

Here the split hypothesis identifies the two middle-term multiplicities.
The chosen irreducible bases generate rad C(τV,−) by the finite-length
Nakayama lemma, and give its minimal projective cover, so ν really is left
almost split. Transport a τ-sequence ending in V along the isomorphism
between its first map and ν. Its second map μ:θV→V supplies the incoming
arrow images, with the prescribed pairing, and satisfies μν=0. Thus the
mesh at (V,j) is respected. This changes none of the earlier arrow images.

For every original indecomposable U and every j≥l, the resulting map

```text
Φ_(U;V,j): ⊕_(i=0)^R D_R((U,i),(V,j)) → C(U,V)                 (2)
```

is an isomorphism. To prove surjectivity, expand a map into compositions
of the selected irreducible representatives, starting at the fixed target
(V,j) and working backwards. At each step these representatives span the
incoming irreducible spaces. The remaining error moves one step deeper
into J. Since J^(l+1)=0, paths of length at most l span, and j≥l leaves
enough grades for all of them. Identities handle degree zero. By (1), the
dimension of the source of (2) is

```text
Σ_(n=0)^l dim_k J^n(U,V)/J^(n+1)(U,V)=dim_k C(U,V).
```

Therefore the surjection is an isomorphism. Direct sums give the same
statement for a target Z of D_R all of whose summands have grade at least
l. These isomorphisms commute with postcomposition by maps between such
targets. Also G sends radical maps to radical maps: every radical entry
in D_R is a linear combination of positive-length paths, and all arrow
images belong to J_C.

## 3. Approximation and weak kernel upstairs

Take R=3l and an indecomposable X outside add M. Let M_R be the sum of
all copies (U,i) of all indecomposable summands U of M. In D_R choose

```text
f̃:Ẽ→(X,R)       a minimal right add M_R-approximation,
g̃:K̃→Ẽ         its minimal weak kernel.
```

They exist by projective covers in the finite functor category. Every
summand of Ẽ maps nontrivially to (X,R), since f̃ is right minimal.
Equation (1) forces its grade to lie in [R−l,R]. Every summand of K̃
likewise maps nontrivially to a summand of Ẽ, so its grade lies in
[R−2l,R]. Thus all summands of (X,R), Ẽ, and K̃ have grade at least l,
and (2) applies to all three targets.

Put f=G(f̃):E→X and g=G(g̃):K→E. Any map U→X with U in add M is a
sum of images of maps from copies of U by (2). Each lifted map factors
through f̃, proving that f is a right add M-approximation.

For any original U, take the direct sum over all copies (U,i) of the exact
sequence

```text
D_R((U,i),K̃) → D_R((U,i),Ẽ) → D_R((U,i),(X,R)).
```

Using (2) at the three targets gives exactness of

```text
C(U,K) → C(U,E) → C(U,X).
```

Hence g is a weak kernel of f.

## 4. Why folding preserves minimality

For a map a:A→B in a finite Krull–Schmidt category, write h_a:h_A→h_B.
Then

```text
a is right minimal  ⇔  ker h_a ⊆ rad h_A.                       (3)
```

Indeed, h_A→im h_a is an epimorphism from a projective functor. Right
minimality means that this epimorphism is a projective cover, equivalently
that its kernel lies in the radical of h_A.

Apply (3) upstairs to f̃. If a:U→E satisfies fa=0, use (2) to write a
uniquely as a sum of images of maps a_i:(U,i)→Ẽ. Naturality and the
injectivity of (2) at (X,R) imply f̃a_i=0 for every i. Right minimality
upstairs gives a_i∈rad D_R((U,i),Ẽ). Since G preserves radical maps,
a belongs to rad C(U,E). Thus f is right minimal by (3).

The same argument with K̃ and Ẽ proves that g is right minimal. No
assumption that different grades fold to different indecomposables is
made: the radical argument applies to the resulting matrices even when
several copies fold to the same original object.

Therefore K is the minimal weak kernel, with multiplicities

```text
[K:U] = Σ_i [K̃:(U,i)].                                        (4)
```

In particular, summands belonging to add M are retained with their exact
multiplicities. The stable-socle correction from the previous note is
computed implicitly by this construction. If desired its rank is recovered
by subtracting the multiplicity (4) from the translated quotient-socle
multiplicity. Identity approximations and zero approximations have weak
kernel zero. Direct sums handle decomposable targets.

For an acyclic original Q, the same basis construction can instead be
performed directly in a topological ordering of Q. It gives an equivalence
from the mesh category to C: fullness follows from radical nilpotence and
faithfulness from equality of Hom dimensions. This gives a smaller
implementation in that case, but acyclicity is not required by the theorem.

## 5. Extended module windows and natural fibres

Let A be a finite-dimensional algebra and

```text
C_d = mod A[d] * mod A[d−1] * … * mod A
    = D^[−d,0](mod A).
```

Assume C_d has finitely many indecomposables. This finiteness is an actual
hypothesis; representation-finiteness of A alone is not substituted for it.
Zhou's AR-triangle existence theorem gives the τ-sequences at the
extriangulated nonprojective/noninjective vertices, with zero-middle
sequences reduced to the intrinsic zero translation. At an indecomposable
projective module P in degree zero the sink is rad_A P→P and has zero
weak kernel. Indeed, Hom(U,L)=Hom_A(H⁰U,L) for a module L, so this
inclusion is a categorical monomorphism. A non-retraction U→P factors
through it: a surjection H⁰U→P would split and its section lifts to P→U
because P is projective. Dually, at I[d] the source is
I[d]→(I/soc_A I)[d] and is a categorical epimorphism. These boundary
sequences make C_d a τ-category. In the split setting, the theorem above
therefore reconstructs its minimal approximation weak kernels from the
intrinsic τ-quiver, without supplying its embedding or suspension.

For an actual map f:E→X in any such window, there is also a useful natural
weak kernel. Complete f to an ambient triangle

```text
K_T→E→X→K_T[1].
```

Then L=τ^{≤0}K_T belongs to C_d: K_T has cohomology only in [−d,1].
Since U∈D^{≤0}, truncation gives Hom(U,L)≅Hom(U,K_T). Thus L→E is a
weak kernel. Its right-minimal summand is the object reconstructed above.
One must not identify L with that minimal summand without checking
minimality. At 0→X, L=τ^{≤0}(X[−1]) can be nonzero although the minimal
weak kernel is zero.

There is a simpler formula when A is representation-finite hereditary.
Every indecomposable is N[i], 0≤i≤d. For i≥1, the inverse Serre translate
of N[i] lies in C_d: it is τ_A⁻N[i−1] for noninjective N, and P[i] when
N is the injective corresponding to P. Serre duality then makes h_(N[i])
an indecomposable injective functor, so it has simple socle. For i=0,
the socle of h_N is supported on the degree-zero projective modules,
whose intrinsic τ is zero. To see the latter assertion, any nonzero map
U→N is detected by some map P→U from a degree-zero projective module;
if U is not itself such a projective, this is a radical map and prevents
U from supporting soc h_N. The previous stable-socle formula consequently
has zero correction at every relevant translate whenever the approximation
is nonzero. This also holds for degree-zero targets in a finite window
over an arbitrary A. For hereditary windows it covers every target.

## 6. Background and exact source checks

- Nao Mochizuki, Hiroyuki Nakaoka, Yasuaki Ogawa, *Extended heart
  construction (I): the heart of n-cotorsion pairs on triangulated
  categories*, arXiv:2608.03212v1. Versioned TeX fetched from arXiv;
  `references/items/arxiv/2608.03212v1/source/main_submission.tex`,
  lines 340–375 identify extended hearts and their compatible
  pretriangulated/extriangulated structures; lines 4444–4458 give the
  main abelian n-truncated heart theorem. The window C_d uses n=d+1,
  after shifting their [0,n−1] convention. This supplies the background
  for natural left triangles; it is not a τ-quiver reconstruction theorem.
- Yu Zhou, *Tilting theory for extended module categories*,
  arXiv:2411.15473v2, `source/arxiv-source.tex` lines 824–830 identify
  projectives/injectives, and lines 965–1034 state and prove AR-triangle
  existence. Lines 1061 onward describe the hereditary full-subquiver
  case. The boundary τ-category argument above is supplied separately.
  The higher-translation comparison in Remark `rmk:Iyama` is not used.
- Osamu Iyama, *τ-Categories I: Ladders*, Algebr. Represent. Theory 8
  (2005), 297–321, DOI 10.1007/s10468-005-0968-5. The existing source
  audit of 2.1–2.3 supplies τ-sequences and their almost-split maps;
  7.2 supplies the radical-layer recursion (local derivative
  `references/derived/text/iyama-tau-categories-i.txt`, lines 1410–1449);
  8.3–8.4 supplies split mesh realization (lines 1561–1600). The finite
  layered functor and minimality argument are proved here at agent level.

## 7. Computation

The implementation is [finite_tau_mesh_qpa.py](../../../lib/finite_tau_mesh_qpa.py).
It constructs the finite layered τ-quiver, forms the opposite mesh algebra
in QPA, computes a minimal approximation between its right projectives,
takes a projective cover of the module kernel, and folds the resulting
multiplicities. It checks the cover's representable dimensions against
the τ-ladder dimensions.

The [verification manifest](../../../results/enomoto-questions/finite-tau-layered-kernel-check.md)
records all 2,176 support/target pairs over GF(2) in three fixed examples:
the six-object A₂ window, the seven-object acyclic correction example,
and a seven-object cyclic quotient of a D₄ mesh category. The cover
algorithm agrees with direct QPA calculations in the specified categories
in every case. The two seven-object categories have respectively ten and
six nonzero approximations requiring a nonzero socle correction.
These computations test the algorithm on explicit mesh categories; the
argument in Sections 2–4 supplies its applicability to nonstandard C.

## Canonical implications

Claim 15 records general minimal weak-kernel reconstruction in the fixed
split-field setting. Claim 14 remains useful as the stable-socle identity
and the simpler formulas in its stated cases. The correction rank is now
computable in the split setting; reconstruction from a merely valued
τ-quiver in the nonsplit setting remains open here. No new assumption of
strictness, triangulated structure, or standardness is imposed on C.
