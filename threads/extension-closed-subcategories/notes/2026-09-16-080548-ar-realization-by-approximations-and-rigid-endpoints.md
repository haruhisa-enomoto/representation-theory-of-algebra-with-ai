# Exact extension realization through approximations and Hom equalities

Date: 2026-09-16T08:05:48+09:00
Agent: /root
Status: proved/agent for the reconstruction criteria; verified-computationally
for the explicitly stated finite-field D₂ tables. General enumeration remains
open. No standardness hypothesis is used in the criteria.

We seek the actual middle terms of `0→U→E→V→0`, with prescribed
indecomposable U,V, from the marked valued AR graph. The split middle U⊕V
is always included separately. The first construction below works for
representation-finite Artin algebras. The geometric criterion in §3 is over
an algebraically closed field.

## 1. Recognizing extensions that are approximations

Write `h_X(T)=length_R Hom(T,X)/length_R Δ_T`, where
`Δ_T=End(T)/rad End(T)`. Let H be the incoming normalized Hom matrix.
For a proposed middle term E, define

```text
δ(T) = h_U(T)+h_V(T)−h_E(T),       S={T:δ(T)>0}.
```

Require δ≥0 and δ(P)=0 at every projective vertex. These are necessary
for an exact sequence and are calculated from H. Set
`C=add(ind A \ S)`; in particular, C contains all projectives.

**Proposition.** Suppose U,V are indecomposable, E is not U⊕V, and δ
vanishes on all indecomposable summands of E. Then the desired short
exact sequence exists if and only if the minimal right C-approximation
of V has source E and kernel U.

**Proof.** Suppose the exact sequence exists. For T∈C, applying Hom(T,−)
shows that Hom(T,E)→Hom(T,V) is surjective, since its cokernel has
normalized length δ(T)=0. Since E∈C, its epimorphism f:E→V is a
right C-approximation.

It is right minimal. Otherwise write E=E'⊕W, with W≠0 and f|W=0.
Then `U≅ker(f|E')⊕W`. Indecomposability of U forces ker(f|E')=0
and W≅U. Since f is onto, f|E' is an isomorphism onto V, so the
original sequence splits, a contradiction. The converse follows directly
from the asserted approximation and its kernel. ∎

The previously proved finite AR approximation reconstruction computes both
objects, with all multiplicities. Thus this is an exact AR-only criterion
on the indicated candidates, not a search through actual morphisms.

Dually define δ'(T) using normalized outgoing Hom lengths. If δ' vanishes
on the summands of E, the exact sequence exists precisely when the minimal
left `add(ind A \ supp δ')`-approximation of U has target E and cokernel V.
That subcategory contains the injectives.

There is also a direct finite generation procedure: enumerate supports C
containing the projectives, compute their minimal right approximations of V,
and retain the sequences whose kernel is U. Do the dual construction for U.
Its outputs are genuine extensions; it lists exactly the nonsplit extensions
satisfying one of the two vanishing conditions above. It uses vertex subsets
and τ-calculus, without weights or a mesh-category equivalence. There is no
claim that every extension satisfies these conditions.

## 2. The quotient-hammock bound and saturation

For any genuine sequence let
`F=coker(Hom(−,E)→Hom(−,V))`. It has dimension vector δ. Since F
vanishes outside S, it is a functor on `Q_S=(mod A)/[add(ind A\S)]`.
The natural map from the representable functor onto F factors through a
surjection

```text
Q_S(−,V) →> F.
```

Indeed every map factoring through an object where F vanishes acts as
zero on F. Consequently

```text
δ(T) ≤ h_V^{Q_S}(T)       for every T.                         (1)
```

The quotient and its Hom hammock are AR-computable by Iyama's quotient
and ladder theorems. The analogous bound holds for the covariant defect
and its outgoing quotient hammock.

For a nonsplit sequence with indecomposable end terms, equality everywhere
in (1) is equivalent to the right-approximation condition of §1. One
implication follows by factoring through the right approximation. For the
other, equality makes the displayed surjection an isomorphism. Its minimal
projective resolution is therefore the one supplied by the minimal right
approximation from the complement of S. The projective resolution
`0→h_U→h_E→h_V→F→0` of the given sequence is minimal: neither the
injection nor the epimorphism has an invertible indecomposable component,
since either would split the sequence. Uniqueness of minimal resolutions
identifies its middle with the approximation source. In particular that
middle belongs to the complement of S. The dual statement is identical.

The following additional necessary conditions are useful over a split field;
here all Hom and Ext numbers are ordinary k-dimensions:

```text
0 ≤ δ(T)  ≤ min(dim Hom(T,V), dim Ext¹(T,U)),
0 ≤ δ'(T) ≤ min(dim Hom(U,T), dim Ext¹(V,T)).                  (2)
```

They follow from the connecting maps in the two long exact Hom sequences.
For a nonsplit sequence, `δ(V)>0` and `δ'(U)>0`, because the identity
maps of the end terms have nonzero connecting images. Quotient ladders
and AR duality compute the Ext dimensions in (2). Conditions (1)–(2) are
necessary filters; sufficiency has not been established. The finite-field
checks below leave extra candidates, so they cannot be asserted sufficient
in that scope.

## 3. A complete criterion for rigid end terms

Let k be algebraically closed and A any representation-finite finite-dimensional
k-algebra. Suppose `Ext¹(U,U)=Ext¹(V,V)=0`. Standardness, acyclicity of
the AR quiver, and rigidity of any other indecomposable are not assumed.

**Theorem.** For E with the same ordinary K₀ class as U⊕V, the sequence
`0→U→E→V→0` exists if and only if

```text
h_E(T) ≤ h_U(T)+h_V(T)      for all indecomposable T,
h_E(U) = h_U(U)+h_V(U).                                      (3)
```

**Proof.** Necessity follows by applying Hom(T,−), with equality at U
because Ext¹(U,U)=0. For sufficiency, the finite-type Hom-order theorem
makes E degenerate to N=U⊕V. The orbit of V is open because V is rigid.
The equality in (3) is exactly the other hypothesis of Bongartz's
Lemma 4.4, applied to the split sequence `0→U→N→V→0`. That lemma
supplies `0→U→E→V→0`. ∎

This is a finite discrete AR-only algorithm: bound E by the projective Hom
rows, enumerate its multiplicities below h_U+h_V, and retain exactly the
vectors with equality at U. No polynomial rank test or weight solver is
needed. Rigidity itself is determined by AR duality and the costable
quotient hammock. The dual criterion replaces the final equality by
`dim Hom(E,V)=dim Hom(U,V)+dim End(V)`.

There is a slightly broader sufficient criterion: V may be any module with
open orbit, and (3) still suffices without rigidity of U. Openness is itself
AR-computable in finite type: V has open orbit exactly when no distinct
module M of its K₀ class satisfies h_M≤h_V. There are finitely many
orbits in that dimension, and the complement of the orbit of V is closed
exactly when none of the other orbit closures contains V. Hom order tests
these containments. Necessity of the equality also follows if every map
U→V factors through a projective, since its connecting map is then zero.
The stable quotient tests that additional condition from AR data.

## 4. Source audit

- Bongartz, *On degenerations and extensions of finite dimensional modules*,
  Advances in Mathematics 121 (1996), 245–287,
  DOI `10.1006/aima.1996.0053`: Theorem 2.4, p. 252, transports embeddings
  and quotient degenerations under equality of Hom(U,−); Lemma 4.4,
  p. 261, adds openness of the quotient orbit and produces the exact
  sequence with prescribed end terms. Both statements and the proof of
  Lemma 4.4 were checked in rendered source pages. Neither assumes
  standardness or directing modules. The following Theorem 4.5 has stronger
  hypotheses and is not the theorem used here.
- Zwara, *Degenerations for modules over representation-finite algebras*,
  Proceedings of the AMS 127 (1999), 1313–1322,
  DOI `10.1090/S0002-9939-99-04714-0`: Theorem 1 and its corollary,
  p. 1314, identify Hom and degeneration orders for arbitrary finite type
  over an algebraically closed field. Incoming and outgoing Hom comparisons
  agree for equal K₀ classes, as recalled in §2.2. The existing Artin
  Hom-order audit also supplies the incoming formulation directly.
- Iyama's quotient and ladder input and the approximation formulas retain
  the source audit in
  [the approximation note](../../enomoto-questions/notes/2026-09-14-075808-eno018-minimal-approximation-reconstruction.md)
  and [the τ-calculus comparison](../../enomoto-questions/notes/2026-09-15-212603-tau-ladders-hammocks-and-extension-closure.md).

Local Bongartz images:
`references/derived/pages/bongartz-extension-realization/on-degenerations-and-extensions-of-finite-dimensional-modules_p8.png`
and the corresponding `_p17.png`. The derivative text is
`references/derived/text/bongartz-degenerations-extensions.txt`, with
Lemma 4.4 at lines 855–868. Zwara's derivative is
`references/derived/text/zwara-degenerations-representation-finite.txt`.
No novelty is claimed for the geometric lemma; (3) records its useful
AR-combinatorial consequence for this investigation.

## 5. A genuine nonstandard test and the remaining obstruction

The [computation report](../../../results/extension-closed-subcategories/ar-extension-realization.md)
gives complete QPA tables for the standard D(2)' and nonstandard D(2)
algebras over F₂ and F₄. Their marked AR graphs, Hom/Ext dimensions and
ordered middle-term tables agree at each field. There are 20 indecomposables,
hence 400 ordered pairs per case. The graphs have eight rigid vertices.

At each field, the two approximation constructions recover 360 nonsplit
pair/middle entries. This is every nonsplit entry over F₂. Over F₄ there
are 390 nonsplit entries, leaving 30 that satisfy neither approximation
condition. These are finite observations, not a field-independence theorem.
The two-sided bounds (1)–(2) leave 805 entries including 400 split ones;
15 of these are absent over F₄. They are not proved absent over the
algebraic closure. The rigid-endpoint criterion agrees with the observed
finite-field tables on all 64 ordered rigid pairs in each case, giving 94
entries including splits; its general proof still has algebraically closed
field scope.

Thus the remaining problem is concrete: reconstruct defects that are
proper quotients of both relevant quotient hammocks, particularly when the
end terms have self-extensions. The approximation construction cannot simply
be declared complete. Its exact criterion and the rigid-endpoint algorithm
are genuine reconstruction results without standardness, but do not yet
settle all prescribed pairs.

## Canonical implications

The target retains its no-standardness requirement. Add the approximation
realization criterion in Artin scope and the complete rigid-endpoint
criterion in algebraically closed scope. Preserve the D₂ comparison as
finite computational evidence, not a general invariance result. Existing
closure claims are unchanged; general exact-middle-term enumeration stays
open.
