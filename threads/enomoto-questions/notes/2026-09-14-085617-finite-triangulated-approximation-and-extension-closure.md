# Approximation triangles and extension closure from finite AR graphs

Date: 2026-09-14T08:56:17+09:00
Agent: /root
Status: proved/agent; not owner-checked

## Statement and scope

Let T be a Hom-finite k-linear Krull–Schmidt triangulated category, where
k is algebraically closed, with finitely many indecomposable isomorphism
classes and with Auslander–Reiten triangles. Write Σ for suspension and
τ for the actual AR translation. This includes the cluster category of a
Dynkin quiver over k. The input is the AR translation graph with arrow
multiplicities, together with object multiplicities or subcategory supports.
No standardness assumption or choice of mesh relations is made.

The graph determines:

1. The source E and fibre K, with all summand multiplicities, of a minimal
   right add M-approximation completed to a triangle K→E→X→ΣK.
2. Dually, the target and cone of a minimal left approximation.
3. All extension- and summand-closed additive subcategories, their inclusion
   poset, and the extension-and-summand closure of any support.

The fibre is the object cone(E→X)[−1], up to isomorphism. It is not an
ordinary categorical kernel; no functorial choice of cones is asserted.
Extension closure means that A,C in the subcategory and a distinguished
triangle A→B→C→ΣA imply membership of B. Shift closure is not required.
The statement here restricts to the split field setting; it does not claim
the general extriangulated extension.

## 1. Finite functor categories

Let h_U=T(−,U), h^U=T(U,−), and S_U=h_U/rad h_U for indecomposable U.
The category mod T of finite presented contravariant functors is equivalent
to finite modules over the finite-dimensional endomorphism algebra of an
additive generator. In particular, it is a length category with injective
hulls and projective covers. All representables are injective as well as
projective. One can see injectivity directly: complete a map in a projective
presentation to a triangle, extend the resulting projective resolution by
rotating the triangle, and apply Hom(−,h_U). The resulting complex is exact
by the covariant Hom sequence of the triangle, so Ext¹(−,h_U)=0.
Since there are equally many indecomposable projectives and injectives,
every injective is representable.

AR–Serre duality gives a Serre functor S=Στ. Thus

```text
I(S_Y) = D h^Y = h_(S Y) = h_(ΣτY),
```

where D is k-duality. The socle of this indecomposable injective is S_Y.
Every additive summand-closed subcategory is functorially finite: choose
bases for the finitely many relevant Hom spaces to construct approximations,
and remove redundant summands to make them minimal.

## 2. The fibre is recovered by an injective envelope

Fix a minimal right add M-approximation f:E→X and a triangle

```text
K --g--> E --f--> X --h--> ΣK.
```

Let Q=T/[add M], and regard F=Q(−,X) as a functor on T. Since every map
through add M factors through f, the Hom sequence identifies

```text
F = coker(h_E→h_X) = im(h_X→h_(ΣK)),
0 → F → h_(ΣK) --h_(Σg)--> h_(ΣE).                   (1)
```

The inclusion in (1) is an injective envelope. Here is the minimality
argument, which also controls summands belonging to add M.
Extend F→h_(ΣK) to its injective hull I(F). This extension is monic because
F is essential in I(F), and splits because I(F) is injective. If (1) is
not an injective envelope, write h_(ΣK)=I(F)⊕J with nonzero injective J.
Then J∩F=0, so h_(Σg) restricts to a monomorphism J→h_(ΣE), which splits.
Write J=h_L. Yoneda gives a split monomorphism L→ΣE factoring through
Σg. After shifting back, a nonzero direct summand of E is annihilated by
f, since fg=0. Projection away from this summand is a noninvertible
endomorphism a of E with fa=f, contradicting right minimality.

Write s_Y=[soc F:S_Y]. By (1) and the description of simple injective hulls,

```text
ΣK ≅ ⊕_Y (ΣτY)^(s_Y),
K  ≅ ⊕_Y (τY)^(s_Y),
[K:τY] = dim_k (soc Q(−,X))(Y).                      (2)
```

Consequently, quotienting out add M does not lose the multiplicities of
K that belong to add M. The socle is supported on surviving Y, but its
translation τY is allowed to belong to add M. Translation in (2) is the
actual ambient AR translation, not the possibly truncated translation in Q.

For X in add M the identity approximation gives F=K=0. For M=0,
F=h_X and (2) gives K=Σ⁻¹X, as required for the triangle
Σ⁻¹X→0→X→X. These are useful boundary distinctions from ordinary kernels
in an abelian category.

## 3. Graph computation of the quotient socle

A triangulated category with AR triangles is a τ-category. The ideal
quotient Q is again a τ-category by Iyama's quotient theorem. Its graph is
obtained by deleting the vertices of add M and restricting the left and
right middle and translation operators. A restricted translation must be
set to zero if its corresponding restricted middle is zero. The same
convention applies to a zero-middle ambient AR triangle when passing to
the intrinsic τ-category operators. It does not change the actual τ in (2).

The argument in Section 2 of the
[ENO-018 note](2026-09-14-075808-eno018-minimal-approximation-reconstruction.md)
uses only finite τ-category structure and therefore applies to Q. For
completeness, its split-field formulas are as follows. Let θ⁺ and θ⁻ be
its right and left middle operators, and τ⁻ its left translation operator.
For a surviving vertex Y, let μ_Y:θ⁺Y→Y be right almost split and define

```text
T_Y = coker(Q(Y,−)→Q(θ⁺Y,−)),
w_0 = [θ⁺Y],
w_1 = (θ⁻w_0−e_Y)_+,
w_n = (θ⁻w_(n−1)−τ⁻w_(n−2))_+   for n≥2.
```

Positive part is coordinatewise. The reverse ladder theorem identifies
w_n with the actual radical-layer multiplicities of T_Y, so
`t_Y(X)=Σ_n(w_n)_X=dim_k T_Y(X)`. Finite-dimensionality makes the
categorical radical nilpotent, so the layers terminate.
The ordinary factor ladder also computes `G(U,X)=dim_k Q(U,X)`.
Evaluating the definition of T_Y gives

```text
s_Y = G(Y,X) − Σ_Z[θ⁺Y:Z]G(Z,X) + t_Y(X).             (3)
```

Equations (2) and (3) determine K from the graph. The quotient-functor
socle computed in Q is also its socle after inflation to T, since the
quotient sends radicals onto radicals and the functor vanishes on add M.
No additive equivalence with a mesh category is used.

## 4. The approximation source

The source can also be recovered without inverting a Hom matrix. Define

```text
v_Z = dim_k Q(Z,X),
B e_Y = e_Y−[V_Y]+e_(τY),
```

where τY→V_Y→Y→ΣτY is the actual ambient AR triangle. Then

```text
[E] = e_X + [K] − Bv.                                 (4)
```

First suppose X is indecomposable outside add M. The sequence
h_E→h_X→F→0 is a minimal projective presentation: h_X covers F, and
right minimality of f makes h_E the projective cover of its image.
Hence [E:T]=dim_k Ext¹(F,S_T).

For an indecomposable T, put Y=τ⁻¹T and V=V_Y. Dualizing the covariant
Hom sequence of the AR triangle T→V→Y→ΣT gives the beginning of an
injective resolution

```text
0 → S_T → D h^T → D h^V → D h^Y → … .
```

The natural equality Hom(F,D h^U)=D F(U) shows

```text
dim Ext¹(F,S_T)
 = dim F(V) − rank(F(Y)→F(V)) − rank(F(V)→F(T)).
```

The first rank is v_Y−s_Y: V→Y is right almost split, so its kernel on
F is the socle at Y. The second is v_T−δ_(T,X): T→V is left almost
split, so the image Q(V,X)→Q(T,X) consists exactly of radical maps in
Q(T,X). The quotient is one-dimensional when T=X and zero otherwise.
These statements remain valid when T or Y is killed in Q. Thus

```text
[E:T] = dim F(V) − v_Y + s_Y − v_T + δ_(T,X).
```

In the split setting, the multiplicity of Z in the left AR middle starting
at T equals the multiplicity of T in the right AR middle ending at Z:
both equal dim_k Irr(T,Z). Using s_Y=[K:T] gives exactly (4).

For X in add M, (4) holds with E=X, K=0 and v=0. General X follows by
direct sums; direct sums of projective covers ensure right minimality.
Applying the argument to the opposite triangulated category proves the
left-approximation statement.

The abelian proof of (4) used HB=I. That identity is unavailable here:
with H_(U,V)=dim_k T(U,V), the AR-triangle Hom sequence instead gives
HB=I+P_(Σ⁻¹), where P_(Σ⁻¹)e_Y=e_(Σ⁻¹Y). The matrix H can be singular.
The Ext¹ calculation above establishes (4) independently of this issue.

## 5. Extension and summand closure is double Hom orthogonality

For a full additive summand-closed subcategory C define

```text
C^⊥₀ = {Y : T(C,Y)=0},
^⊥₀D = {X : T(X,D)=0}.
```

Then

```text
C is extension-closed  ⇔  C = ^⊥₀(C^⊥₀).             (5)
```

Indeed, C is contravariantly finite by finite representation type. If C
is extension-closed, Iyama–Yoshino's triangulated Wakamatsu lemma makes
(C,C^⊥₀) a torsion pair: every X admits a triangle C_X→X→D_X→ΣC_X
with C_X in C and D_X in C^⊥₀. For X in ^⊥₀(C^⊥₀), the map X→D_X
is zero, so C_X→X is split epic and X belongs to C. This proves the
nontrivial inclusion in (5). Conversely, a left Hom orthogonal is closed
under extensions by the long exact Hom sequence, and under sums and
summands. This proves (5).

The ordinary Hom dimensions, and hence their zero pattern, are computed
by the ambient τ-category ladders. Therefore (5) is a graph-only test.
For any initial support A, its extension-and-summand closure is exactly

```text
^⊥₀(A^⊥₀).
```

To check minimality, if A⊆C and C is extension- and summand-closed,
then C^⊥₀⊆A^⊥₀ and hence ^⊥₀(A^⊥₀)⊆^⊥₀(C^⊥₀)=C.
This proof supplies the triangulated extension of the ENO-011 conclusion;
it does not assert a triangulated version of its particular mesh-weight
criterion or use Artin Hom order.

## 6. A fibre lying in the deleted subcategory

In the type A₂ cluster category label the AR five-cycle by X_i, with
arrows X_i→X_(i+1), indices modulo five, and τX_i=X_(i−2).
The mesh gives a triangle X₀→X₁→X₂→ΣX₀. Put M=X₀⊕X₁.
The Hom spaces into X₂ from these two vertices are respectively zero
and one-dimensional, so X₁→X₂ is the minimal right add M-approximation.
Its fibre X₀ belongs to add M.

After deleting X₀ and X₁, Q(−,X₂) is the simple at X₂. Formula (2)
therefore returns K=τX₂=X₀. This is an explicit instance where retaining
the actual ambient translation recovers a summand killed by the quotient.

## Sources and provenance

- Osamu Iyama and Yuji Yoshino, *Mutation in triangulated categories and
  rigid Cohen–Macaulay modules*, Invent. Math. 172 (2008), 117–168,
  [arXiv:math/0607736v3](https://arxiv.org/abs/math/0607736v3).
  Local source: references/items/arxiv/math-0607736v3/source/arxiv-source.tex,
  lines 478–487 (torsion theories, without shift closure), 490–525
  (the Wakamatsu proposition and its proof). The extension-closure
  equivalence in (5) is a direct finite-type consequence of this result.
- Osamu Iyama, Hiroyuki Nakaoka and Yann Palu, *Auslander–Reiten theory
  in extriangulated categories*, Trans. Amer. Math. Soc. Ser. B 11 (2024),
  248–305, [arXiv:1805.03776v3](https://arxiv.org/abs/1805.03776v3).
  Local source: references/items/arxiv/1805.03776v3/source/arxiv-source.tex,
  lines 126–138 (AR–Serre duality), 2398–2425 (triangulated τ-categories
  and zero-middle translation distinction), 2453–2485 and 3726–3761
  (radical-layer recursion and Hom combinatorics).
- Iyama, *τ-Categories I: Ladders*, Algebr. Represent. Theory 8 (2005),
  297–321, DOI 10.1007/s10468-005-0968-5, 3.3(2), 4.1, 7.1 and 7.3;
  and *τ-Categories II: Nakayama Pairs and Rejective Subcategories*,
  ibid. 8 (2005), 449–477, DOI 10.1007/s10468-005-0969-4,
  1.3(5) and 1.4(2)–(3). Source checks, including the side of the
  semisimple-cokernel hypothesis, are inherited from Section 6 of the
  ENO-018 note. Only its general τ-category ladder calculation is
  transported; its abelian projective-resolution argument is replaced.

A forward-citation lookup for Iyama–Yoshino completed pagination in
Semantic Scholar (576 records) and OpenAlex (320 retrieved, 321 reported).
It is a discovery index, not a review of all citing papers or a novelty
certificate. The result here is an agent proof using classical machinery.
No independent-agent verification, owner proof check, implementation change,
manuscript edit, or durable computational census is asserted.

## Canonical implications

The approximation and extension-closure conclusions extend to the finite
triangulated scope stated above, including Dynkin cluster categories.
Primary ownership is enomoto-questions:11. The representation-finite Artin
claims remain separately applicable and are not replaced. Counts in the
original 57-question catalog do not change.
