# Discreteness can depend on the bounded heart

Date: 2026-09-27T19:47:28+09:00
Agent: /root
Constructing author: /root/paper_candidates
Status: proved/agent; Broomhead–Pauksztello–Ploog Conjecture 2.7(i), (ii),
and (iv) refuted in their stated arbitrary-field scope; not independently
audited or owner-checked.

## Outcome and provenance

Over every finite field, the bounded derived category of the four-dimensional
Kronecker algebra is discrete relative to its standard heart and is cone finite,
but has a bounded heart containing infinitely many pairwise nonisomorphic
objects with one Grothendieck class. This settles a different assertion from
the preceding finite-heart result.

The constructing author's complete proof below is preserved unchanged.
The lead performed source matching and record integration, without independently
rechecking the mathematical argument. No computational evidence is used.
The [source manifest](../../../results/homological-implications/bpp-heart-discreteness.md)
records the frozen proof hash and source/status coverage.

## Frozen constructing proof

# Discreteness can fail after changing a bounded heart

Date: 2026-09-27. Constructing author: `/root/paper_candidates`.

Evidence: `proved/agent`; complete constructing argument, not independently audited and not owner-checked. No computational assertion is used.

## Statement and exact target

Let k be any finite field. Let Q be the Kronecker quiver with two parallel arrows a,b from vertex 1 to vertex 2, let H be its category of finite-dimensional k-representations, and put D = D^b(H). Thus H is a module category of a connected four-dimensional hereditary k-algebra. We use representations with arrow maps from the vector space at vertex 1 to the vector space at vertex 2. This fixes all conventions without choosing a path-multiplication convention; using right modules instead merely replaces the presenting path algebra by its opposite if needed.

**Theorem.** The category D is Hom-finite and Krull–Schmidt, and is discrete with respect to its standard bounded heart H. It has a second bounded heart B which is not abelian discrete: infinitely many pairwise nonisomorphic objects of B have the same class in K_0(B). Consequently D is not discrete with respect to B. In addition, D is cone finite.

This refutes Broomhead–Pauksztello–Ploog Conjecture 2.7(i), the target allocated in this campaign. The same argument also refutes part (ii), and the implication from cone finiteness to heart-relative discreteness in part (iv). These are distinct statements from the already closed finite-heart part (iii); the starting heart H here is not finite.

The target is formally recorded in *Discrete triangulated categories*, arXiv:1512.01482v3, `references/items/arxiv/1512.01482v3/source/dtc.tex:364–372`. The general field is fixed at line 134. Definitions at lines 237–245 and 257–264 use all isomorphism classes of objects in the prescribed Grothendieck-class fibre, not only indecomposable objects. In particular, an abelian category is discrete precisely when every fibre of Obj(B) → K_0(B) is finite. This exact definition is used below.

The source file containing all four formal parts was already in the repository before this campaign's renewal. The eighteenth-campaign source screen and current Claim 206 identify only part (iii) as closed. No proof of that earlier result is used here.

## 1. Two explicit families of modules

For n ≥ 0 define representations P_n and I_n as follows:

```text
P_n:  k^n     --a,b--> k^(n+1),
      a(x_1,...,x_n) = (x_1,...,x_n,0),
      b(x_1,...,x_n) = (0,x_1,...,x_n);

I_n:  k^(n+1) --a,b--> k^n,
      a(x_1,...,x_(n+1)) = (x_1,...,x_n),
      b(x_1,...,x_(n+1)) = (x_2,...,x_(n+1)).
```

For n = 0 these mean P_0 = (0 → k) and I_0 = (k → 0). Their dimension vectors are

```text
dim P_n = (n,n+1),       dim I_n = (n+1,n).
```

We require no classification of Kronecker representations and no assertion about indecomposability of these modules. The following vanishing is the only fact about their morphisms that enters the construction.

**Lemma.** Hom_H(I_n,P_m) = 0 for every m,n ≥ 0.

**Proof.** Write A_m,B_m:k^m → k^(m+1) for the two inclusions defining P_m. Both are injective, including when m=0. A morphism I_n → P_m consists of maps

```text
f:k^(n+1) → k^m,       g:k^n → k^(m+1).
```

Write u_0,...,u_n for the columns of f and v_0,...,v_(n−1) for those of g. Commutativity with the two arrows says

```text
v_j = A_m u_j = B_m u_(j+1)       (0 ≤ j < n),
A_m u_n = 0,                    B_m u_0 = 0.
```

Since B_m is injective, u_0=0. The displayed recurrence then gives u_1=0, followed inductively by every u_j=0. Hence all v_j=0 as well. The same boundary equations cover n=0. Thus f=g=0. ∎

## 2. A torsion pair containing the two families on opposite sides

Define a full subcategory T of H by

```text
T = {X in H : Hom_H(X,P_m)=0 for every m≥0},
F = {Y in H : Hom_H(T,Y)=0 for every T in T}.
```

The subcategory T is closed under finite direct sums, quotients and extensions. For example, Hom(−,P_m) sends an epimorphism to a monomorphism, and its left exact sequence shows extension closure. These observations apply simultaneously for every m.

We give the finite-length argument that (T,F) is a torsion pair, because no functorial-finiteness assumption is required. For any X in H choose a T-submodule tX of maximum length; such a choice exists because 0 is one and submodule lengths are bounded by the length of X. Sums of T-submodules belong to T: a sum is a quotient of their direct sum. Therefore tX contains every T-submodule of X.

Let Z in T and consider a morphism Z → X/tX. Its image belongs to T by quotient closure. The inverse image of that image in X is an extension of two objects of T, namely tX and the image, and therefore belongs to T. Maximality of tX forces the image to be zero. Consequently X/tX belongs to F. We have obtained, for every X, the required exact sequence

```text
0 → tX → X → X/tX → 0,
```

with tX in T and X/tX in F, and Hom_H(T,F)=0 by definition. Thus (T,F) is a torsion pair.

The lemma implies I_n ∈ T for every n. The definition of T implies P_n ∈ F for every n. In particular, neither side is zero.

## 3. The second bounded heart

Use cohomological shifts, so a module F shifted to F[1] has its sole standard cohomology in degree −1. The HRS tilt at (T,F) is the heart

```text
B = {E in D : H^i(E)=0 for i≠−1,0,
                  H^(−1)(E) in F and H^0(E) in T}.
```

Here all H^i refer to standard H-cohomology. Explicitly its t-structure is

```text
U = {E : H^i(E)=0 for i>0,  H^0(E) in T},
V = {E : H^i(E)=0 for i<−1, H^(−1)(E) in F}.
```

This is Happel–Reiten–Smalø, *Tilting in abelian categories and quasitilted algebras*, Chapter I, Proposition 2.1, printed page 12 (the precise local source is recorded below). It requires only an abelian category with a torsion pair. It imposes no condition on the ground field or functorial finiteness.

Boundedness follows directly from the formulas: the new aisle U lies between the standard aisles D^≤−1 and D^≤0, and the new coaisle V lies between D^≥0 and D^≥−1. Thus boundedness of the standard t-structure implies boundedness of the new one.

For completeness, the standard HRS t-structure assertion can also be seen directly from these formulas. Orthogonality Hom(U,V[−1])=0 reduces via standard truncations to Hom_H(T,F)=0. To truncate E at the new degree zero, let Y=τ^≤0 E, compose Y → H^0(E) with the quotient H^0(E) → H^0(E)/tH^0(E), and take its cone shifted by −1. This gives an object E_U in U. The octahedral axiom applied to E_U → Y → E gives a triangle E_U → E → E_V, where E_V has standard cohomology zero in negative degrees, standard H^0(E_V)=H^0(E)/tH^0(E) in F, and the same positive cohomologies as E. Hence E_V ∈ V[−1]. Shift stability of U and V is immediate. These are the t-structure axioms.

Both I_n and P_n[1] belong to B. Therefore

```text
X_n = I_n ⊕ P_n[1]       (n≥0)
```

belongs to B.

## 4. One Grothendieck class with infinitely many representatives

The two vertex-simple modules identify K_0(H) with Z² through dimension vectors. The inclusion of any bounded heart into its triangulated category induces an isomorphism on Grothendieck groups: the inverse sends a complex to the alternating sum of its heart-cohomology classes. Thus

```text
K_0(B) ≅ K_0(D) ≅ K_0(H) ≅ Z².
```

Since a shift by one negates a Grothendieck class, the objects just constructed satisfy

```text
[X_n] = [I_n] − [P_n]
      = (n+1,n) − (n,n+1)
      = (1,−1)
```

for every n. This is equality in K_0(B), using the displayed canonical isomorphisms.

The X_n are pairwise nonisomorphic in D and hence in B. Indeed, their standard degree-zero cohomologies are I_n, which have different dimension vectors for different n. Equivalently, their standard degree-minus-one cohomologies are P_n, also with different dimension vectors.

Consequently the fibre over (1,−1) of Obj(B) → K_0(B) is infinite. Therefore B is not abelian discrete in BPP's exact sense. Moreover, when computing B-cohomology of X_n, each X_n is concentrated in degree zero. Taking the function v:Z → K_0(D) with v(0)=(1,−1) and v(i)=0 for i≠0 gives infinitely many objects with the prescribed B-cohomology classes. Thus D is not B-discrete.

## 5. Discreteness for the standard heart and cone finiteness

The path algebra of Q is hereditary. Every object E of D is therefore isomorphic to the finite direct sum

```text
E ≅ ⊕_i H^i(E)[−i].
```

One elementary proof is induction on the cohomological range using the standard truncation triangle. The obstruction to splitting off the top cohomology lies in Ext groups of degree at least two between H-modules, all of which vanish because H is hereditary.

Fix a function v:Z → K_0(D). If it is realized by standard cohomology, it has finite support and every value is a nonnegative dimension vector. For any given vector (r,s), a representation of Q is specified, after choosing vector-space bases, by two s×r matrices over k. There are finitely many such pairs because k is finite. Hence there are finitely many isomorphism classes of representations with that dimension vector. The splitting above now gives only finitely many objects E with [H^i(E)]=v(i) for every i. If v is not realizable, its fibre is empty. This proves H-discreteness.

The same hereditary splitting shows that D is Hom-finite and Krull–Schmidt: module Hom and Ext¹ spaces are finite-dimensional, higher Ext groups vanish, and finite-dimensional modules have finite Krull–Schmidt decompositions. Idempotents split in the bounded derived category, or equivalently its indecomposables are the shifts of indecomposable H-modules.

Finally, for any E,F in D, the vector space Hom_D(E,F) is finite-dimensional over the finite field k, so it is a finite set. Each morphism has a cone determined up to isomorphism. Therefore only finitely many cone isomorphism classes occur between E and F, and D is cone finite.

## 6. Exact conclusions and scope

For part (i), the hypothesis is D H-discrete with H a bounded heart. Sections 3–5 meet those hypotheses but supply a bounded heart B which is not abelian discrete. This refutes the allocated statement over every finite field.

For part (ii), the same pair of bounded hearts has D H-discrete and D not B-discrete, so heart-relative discreteness is not invariant under changing the bounded heart.

For part (iv), use the pair (D,B): D is cone finite but is not B-discrete. Thus the asserted equivalence fails in that direction. The other direction is not addressed by this construction.

The same witness corrects the entry in the source's Section 5 table that marks the finite-field Kronecker category as having discrete hearts: `dtc.tex:647–648` defines that row using every bounded heart, and its final-column entry at line 675 is affirmative. The heart B above disproves that table entry. This is a consequence of the same construction, not a further campaign target.

This construction concerns the exact all-object finiteness definitions in BPP. It does not claim to refute a replacement definition counting only indecomposable objects of a fixed class. It does not address an algebraically closed-field restriction: the finiteness of k is essential to the standard-heart discreteness proof. The starting algebra is the ordinary connected Kronecker algebra, of dimension four and global dimension one.

There is no finite computation whose correctness is needed. The explicit matrices and their symbolic Hom-vanishing recurrence provide the witness for all n,m and every finite field. A bounded numerical sample would not prove the infinite fibre, so no computational certificate is claimed or required.

## Primary sources and provenance

1. Broomhead–Pauksztello–Ploog, *Discrete triangulated categories*, arXiv:1512.01482v3, DOI 10.1112/blms.12125: `dtc.tex:134` fixes an arbitrary field; lines 237–245 define relative discreteness; lines 250–251 give the heart/derived Grothendieck-group identification; lines 257–264 distinguish finite hearts and abelian discreteness; lines 364–372 state the formal target and the adjacent parts. The current version and author-manuscript comparison were checked in the eighteenth-campaign source screen. The root owns the current target-specific status and ownership supplement.

2. Happel–Reiten–Smalø, *Tilting in abelian categories and quasitilted algebras*, Memoirs AMS 120 (1996), no. 575, Chapter I, Proposition 2.1, printed page 12. Original local PDF: `[local literature archive: ha/happel-reiten-smalo/tilting-in-abelian-categories-and-quasitilted-algebras.pdf]`. Existing repository-prepared text: `references/derived/text/happel-reiten-smalo-tilting-in-abelian-categories.txt:775–779`, PDF page 19. The proposition gives exactly the two subcategories U,V used above. No geometric derived equivalence or classification of Kronecker modules is needed.

   The constructing author also visually checked that printed proposition using the repository-rendered image `references/derived/pages/hrs-tilt-1996/tilting-in-abelian-categories-and-quasitilted-algebras_p19.png`. The original PDF has SHA256 `4437aa4957bb8f488159094ebcc8a132b37122db0ebb5a6243a68514dc9db9dc`. This was a primary-source scope check, not an independent review of a mathematical proof.

3. The same HRS construction is recalled in the current local source Adachi–Mizuno–Yang, arXiv:1708.08168v3, `source/arxiv-source.tex:849–859`, including boundedness and the formula F[1]*T for its heart. The algebraically closed assumption in that paper's later discreteness subsection at line 1847 is unrelated to this general construction.

All mathematical construction in this note is by the named constructing agent. The prior BPP part (iii) proof was neither used nor independently reviewed.


## Exact source and status supplement

The selected target is part (i) of Broomhead–Pauksztello–Ploog,
*Discrete triangulated categories*, [arXiv:1512.01482v3](https://arxiv.org/abs/1512.01482),
Conjecture 2.7, with parts (ii) and (iv) as consequences of the same example.
The entire formal conjecture was already present at
`references/items/arxiv/1512.01482v3/source/dtc.tex:364–372` before this
renewal. Its source provenance was preserved in commit `64071c6d9`.
The preceding closure, Claim 206, covered only (iii). Internal searches of
thread records and the settled-conjecture index found no previous closure or
separate allocation of these remaining parts. No external target discovery
was used.

The source fixes an arbitrary field at line 134, explicitly discusses finite
fields at line 208, and defines discreteness using all objects in a fixed
Grothendieck-class fibre at lines 237–264. The historical algebraically closed
Vossieck comparison does not restrict Conjecture 2.7. The author's final-after-
referee v3 remains current in the same-day history check. The separate
[Lancaster author manuscript](https://eprints.lancs.ac.uk/id/eprint/89801/1/dtc.pdf),
page 7, has the same four parts and field scope. Publisher-formatted journal
full text was not accessed; the claim is tied explicitly to the checked sources.

The [preceding source screen](2026-09-27-191947-bpp-finite-heart-counterexample.md)
preserves the same-day citation query, all nine distinct citing works, exact
versions, access limits and source locators. Its 11 merged records include
preprint/journal and early/current-title duplicates. Semantic Scholar retrieved
11/11 records for the correct paper identity; OpenAlex retrieved 6/6 for the
Lancaster institutional identity, not a separately established exhaustive
journal-DOI graph. That fresh query is reused rather than repeated.

For the current parts, the lead separately read the closest positive statements:

- Adachi–Mizuno–Yang, arXiv:1708.08168v3, source lines 1844–1873, assumes
  algebraically closed K and an ST-pair. Its theorem establishes discreteness
  for all bounded hearts from a discrete length heart with finitely many simples.
  This is a substantive positive result in its stated setting and does not
  cover the finite-field example.
- Yao–Yang, arXiv:1811.03798v1, assumes algebraic closedness at line 283;
  its cone-finiteness corollary at lines 860–883 explicitly addresses BPP (iv)
  within its ST-triple setting and specified length heart. It does not assert
  the unrestricted bounded-heart statement used here.

Focused public queries for the conjecture, its arXiv identifier, counterexamples,
Kronecker categories and finite-field HRS tilts found the original paper and
unrelated results, with no matching prior settlement. The exact queries and
provider identities are in the source manifest. This is a bounded source/status
screen, not exhaustive coverage or certification of publication priority.

The only named construction input is Happel–Reiten–Smalø, *Tilting in abelian
categories and quasitilted algebras*, Chapter I, Proposition 2.1, printed p.12,
PDF page 19. The existing catalog copy and repository text were used, and the
exact t-structure formula was visually compared with the rendered original page.
It gives H^-1 in the torsion-free class and H^0 in the torsion class. This is
primary-source matching, not an independent review of the author's argument.

## Canonical implications

Claim 207 records the failure of heart independence and of the cone-finite to
relative-discrete implication over every finite field. Parts (i), (ii) and (iv)
enter the settled-target index. Claim 206 remains independently useful: its
starting heart has finitely many indecomposables, whereas the standard
Kronecker heart here does not. No algebraically closed variant is refuted by
this construction, and no assertion about the other direction in (iv) is made.
The nineteenth campaign is complete at constructing-agent evidence level.
