# One fixed Frobenius extension detects the full counting defect

Date: 2026-10-20T23:27:29+09:00
Agent: /root/tensor_goodness; integrated by /root
Status: proved/agent for the conditional reduction and matrix obstruction.
No independent audit or owner check. Goodness ascent remains unproved.

## Statement over the full Artin base

Let R be a commutative Artin ring, and let A be an Artin R-algebra.
All modules are finite left modules. Let T be a good Wakamatsu tilting
A-module, and put B=End_A(T)^op. Its R-action is central.

Let Q be the oriented two-cycle, with one arrow in each direction
between its two vertices. Put

```text
Lambda_R = RQ/(all paths of length two).
```

This is R-free of rank four and Frobenius over R. Its Nakayama
automorphism interchanges the vertices and the arrows, so it is not
symmetric. Set

```text
A' = A ⊗_R Lambda_R,
B' = B ⊗_R Lambda_R,
T' = T ⊗_R Lambda_R.
```

**Conditional theorem.** If T' is good over A', then

```text
|T|_A = s(A).
```

Consequently, preservation of goodness under tensoring with this one
fixed R-free Frobenius algebra, for every Artin base R, would prove
resolving PIC over all Artin algebras. There is no splitness or field
assumption in this reduction. It is a sufficient condition; no converse
is claimed.

The A'-modules are finite 2-periodic complexes of A-modules: the two
arrows are the two differentials, and the relations say their successive
composites vanish. Under this identification, add(T⊗Lambda_R) is the
category of contractible 2-periodic complexes with terms in add T.
Thus the missing ascent can be stated as existence of a complete
hereditary cotorsion pair in finite 2-periodic complexes with precisely
this core. It need not be the standard degreewise/dg lift of the
original pair; that standard construction can fail, as shown below.

## The auxiliary algebra and its Cartan data

Let e_1,e_2 be the vertices and a:1→2, b:2→1 the arrows. The R-linear
functional

```text
lambda(e_1)=lambda(e_2)=0,  lambda(a)=lambda(b)=1
```

defines a perfect associative bilinear form (x,y)↦lambda(xy).
For example its matrix in the path basis is a permutation matrix.
The Nakayama automorphism swaps e_1 with e_2 and a with b.
Thus Lambda_R is Frobenius over R; this does not require R itself
to be self-injective.

The projective Lambda_R e_j has an R-split filtration with one top
copy of R supported at vertex j and one bottom copy supported at the
other vertex. The corresponding relative injective
Hom_R(e_j Lambda_R,R) has the same two vertex multiplicities; it
is the projective indexed by the other vertex. Thus both the projective
and the injective vertex-multiplicity matrices equal

```text
D = [[1,1],
     [1,1]].
```

The filtration is a filtration by Lambda_R-submodules, with its
displayed successive factors R-free. It remains exact after tensoring
with any R-module. It is not a claim that the factors R are simple
when R is not a field.

## Simple modules and the two Cartan matrices

Write P_1,...,P_n for the indecomposable projective A-modules and
I_1,...,I_n for the correspondingly indexed indecomposable injectives.
Write C_A^P and C_A^I for their integer composition-multiplicity
matrices, using the simple A-modules as rows. Here n=s(A).

The semisimple quotient of A' is two copies of that of A. Indeed the
ideal from the arrows of Lambda_R, together with rad(A) at both
vertices, is nilpotent, and the quotient is (A/rad A)×(A/rad A).
Therefore s(A')=2n. An indecomposable projective indexed by (i,j) is

```text
P_i ⊗_R Lambda_R e_j.
```

Its endomorphism ring modulo its natural nilpotent ideal is
End_A(P_i)/rad, a division ring. These are thus precisely the
indecomposable projectives. Tensoring the preceding vertex filtration
and then using a composition series of P_i proves

```text
C_(A')^P = C_A^P ⊗ D.                       (1)
```

This argument permits non-split division endomorphism rings.

For injectives, let E_R be a minimal injective cogenerator of R-mod,
and write D_R=Hom_R(-,E_R). Since Lambda_R is finite free over R,
there is a natural bimodule isomorphism

```text
D_R(A⊗_R Lambda_R)
  ≅ D_R A ⊗_R Hom_R(Lambda_R,R).            (2)
```

This is the standard finite-free tensor-dual identification. The
Frobenius pairing identifies its right-hand side, as a left A'-module,
with D_R A⊗_R Lambda_R; as a bimodule there is a Nakayama twist on
the auxiliary factor. At the primitive idempotent (i,j), the
corresponding indecomposable injective is
I_i⊗_R Hom_R(e_j Lambda_R,R), namely I_i tensored with the projective
at the other vertex. The auxiliary columns both equal (1,1), so
the permutation has no effect on the Cartan matrix. The vertex
filtrations therefore give

```text
C_(A')^I = C_A^I ⊗ D.                       (3)
```

The argument does not use C_A^I=(C_A^P)^transpose, which need not hold
without valuations. The analogous statements apply to B.

## The shift-equivariant stable Grothendieck module

Let L=Q[t,t^-1]. For any Artin R-algebra A define

```text
G(A)=coker_L(C_A^P+t C_A^I).
```

To see the categorical meaning, consider finite-support modules over
the repetitive algebra of A, equivalently finite graded modules over
the trivial extension A⋉D_R A. This category is Frobenius, and its
exact Grothendieck group is the free Z[t,t^-1]-module on one slice of
the n simple modules. An indecomposable repetitive projective has
P_i in one slice and I_i in the adjacent slice. Killing these classes
and tensoring with Q gives the displayed presentation of G(A).
Replacing the degree-shift convention replaces t by t^-1 and has no
effect on any of the ranks used below.

A good Wakamatsu bimodule produces a triangle equivalence between
these stable graded trivial-extension categories, commuting with
external degree shift. Hence

```text
G(A) ≅ G(B).                                (4)
```

This input is valid over Artin R-algebras, not only over fields.
Chen–Wei, arXiv:1610.09649v1, set up the construction for Artin
R-algebras with central R-action at TeX lines 217–225; good bimodules
and the equivalence are at lines 378–424; the graded/repetitive version
is at lines 436–441. The construction is translation invariant in
the graded component index, so its triangle equivalence commutes
with that shift. The componentwise formulas in Wei,
arXiv:1601.01390v1, TeX lines 1081–1164, make this explicit. The
repository's prior complete argument is
[repetitive K0 note](../../proj-inj/notes/2026-07-21-081621-repetitive-k0-cartan-obstruction.md).

## The matrix calculation

Let

```text
S = [[1, 1],
     [0,-1]].
```

Then S^transpose D S=diag(1,0). By (1) and (3), multiplication on
the left and right by the invertible matrices I_n⊗S^transpose and
I_n⊗S transforms the pencil for A' into

```text
C_A^P⊗diag(1,0) + t C_A^I⊗diag(1,0).
```

Permuting the tensor basis identifies this with

```text
diag(C_A^P+t C_A^I, 0_n).
```

This proves the L-module isomorphism

```text
G(A') ≅ G(A) ⊕ L^n.                         (5)
```

For m=s(B), similarly

```text
G(B') ≅ G(B) ⊕ L^m.                         (6)
```

## Proof of the conditional theorem

Induction and finite freeness give

```text
End_(A⊗Lambda_R)(T⊗Lambda_R)^op
    ≅ End_A(T)^op ⊗ Lambda_R
    = B'.
```

For example, adjunction identifies the endomorphisms with
Hom_A(T,T⊗Lambda_R), and the finite R-basis of Lambda_R identifies
this with End_A(T)⊗Lambda_R; composition accounts for the opposite
on the regular Lambda_R factor.

If T' is good, its repetitive equivalence therefore gives
G(A')≅G(B'). Taking L-ranks in (5), (6), and (4) yields

```text
rank_L G(A)+n = rank_L G(B)+m,
rank_L G(A)   = rank_L G(B).
```

Thus n=m. Finally m=s(B)=|T|_A by Krull–Schmidt theory.
This proves the theorem.

More generally, any auxiliary symmetric R-free algebra with a symmetric
singular integer Cartan matrix D of size d and rank r would yield

```text
rank_L G(A⊗Lambda)
  = r rank_L G(A) + (d-r)s(A),
```

provided the corresponding projective and injective Cartan product
formulas hold. The chosen Lambda_R has d-r=1 and works uniformly over R.

## An eight-dimensional symmetric alternative

If a symmetric auxiliary algebra is preferable, let H_R be the path
algebra of the two-arrow Kronecker quiver and put

```text
Sigma_R = H_R ⋉ Hom_R(H_R,R).
```

Here Hom_R(-,R) is the Frobenius dual, not D_R. The algebra Sigma_R
is R-free of rank eight and symmetric over R: the functional
lambda(h,f)=f(1) gives the perfect symmetric associative form with
lambda((h,f)(h',f'))=f'(h)+f(h').
Both projective and injective vertex matrices are

```text
[[2,2],[2,2]],
```

since each projective has top R at its own vertex, two middle copies
at the other vertex, and socle R at its own vertex. In this case
there is a genuine bimodule isomorphism

```text
D_R(A⊗Sigma_R) ≅ D_R A⊗Hom_R(Sigma_R,R)
               ≅ D_R A⊗Sigma_R.
```

The same congruence gives diag(2,0), and 2 is a unit in the rational
Laurent ring L, irrespective of the characteristic of R.
Therefore G(A⊗Sigma_R)≅G(A)⊕L^{s(A)}. Goodness ascent for this fixed
symmetric algebra is another sufficient condition for full Artin PIC.

## Why nonsingular auxiliary Cartans cannot suffice formally

Here is a separate exact matrix obstruction over a field.
Take linearly independent u,v in Q² and put C=u v^transpose.
For any d×d rational matrix H,

```text
C⊗H + t C^transpose⊗H^transpose
```

is equivalent over L to diag(H,t H^transpose). Indeed, with U=[u v],

```text
C⊗H+t C^transpose⊗H^transpose
 = (U⊗I_d) [[0,H],[t H^transpose,0]] (U^transpose⊗I_d),
```

and a block-row permutation gives the assertion. Consequently,

```text
coker_L(C⊗H+t C^transpose⊗H^transpose)
 ≅ L^{2(d-rank_Q H)}.                       (7)
```

In particular this module vanishes for every nonsingular H.

For a realizable Cartan example take

```text
C = [[1,1],
     [2,2]],
u=(1,2)^transpose, v=(1,1)^transpose.
```

This is the Cartan matrix of the split radical-square-zero algebra
with two arrows 1→2, one arrow 2→1, and one loop at vertex 2, using
the convention e_j alpha e_i=alpha for an arrow i→j. The quotient
by all paths of length two has exactly the indicated projective
composition multiplicities.

Direct products of arbitrarily many copies of this algebra have
different numbers of simples but all give zero repetitive Grothendieck
module after tensoring with every auxiliary algebra whose Cartan matrix
is nonsingular. Thus even proving goodness preservation for all
finite-global-dimension auxiliary algebras would not by itself make
this family of numerical invariants determine the count.

## What remains open

No complete hereditary cotorsion pair with core add(T⊗Lambda_R) has
been constructed from a given pair with core add T.

The usual dg lift to finite periodic complexes does not suffice
formally. Take A=k[x]/(x²), C=proj A, V=mod A and T=A. A special
approximation of the stalk simple S=k by a finite degreewise-projective
2-periodic complex P, with acyclic kernel, would give

```text
H_0(P)≅k, H_1(P)=0.
```

For every finite 2-periodic complex, rank-nullity gives

```text
dim_k P_0-dim_k P_1
  = dim_k H_0(P)-dim_k H_1(P).
```

The right side here is one, whereas the left side is even because
each finite projective A-module has even k-dimension. Thus such an
approximation does not exist. In particular the standard pair with
left class dg-projective complexes and right class acyclic complexes
is not complete inside finite 2-periodic complexes in this example.
This argument only uses that dg-projectives have projective terms;
it does not depend on a choice among dg-projectivity conventions.

This does not refute goodness ascent: T⊗Lambda_R is the regular
algebra in this example, so it is good through the complete pair
(proj(A⊗Lambda_R),mod(A⊗Lambda_R)). It shows precisely why a
different complete pair may be essential, and why a theorem about
arbitrary-module periodic complexes cannot be used without checking
finiteness.

The dual-looking acyclic lift also fails finitely. Take the same
A=k[x]/(x²), but start with (C,V)=(mod A,proj A). Let X be the
resolving subcategory of all finite acyclic 2-periodic complexes.
It contains all disk complexes D_j(M), for arbitrary finite M.
If X were contravariantly finite, a minimal right approximation of
the stalk simple would be a surjection and Wakamatsu's lemma would
give

```text
0 → K → X_0 → stalk(k) → 0,
Ext^1_(2-periodic)(X,K)=0.
```

The disk/evaluation adjunction gives
Ext^1_(2-periodic)(D_j(M),K)=Ext^1_A(M,K_j), up to the harmless
choice of the disk index. Since every disk belongs to X, both
components K_j must be injective A-modules. On the other hand the
homology sequence gives H_0(K)=0 and H_1(K)=k. Again Euler dimension
is impossible because both injective components have even dimension.
Thus X is not contravariantly finite. The same regular tensor core
is good through a different pair, so this is another obstruction
to a prescribed lift, not a counterexample to goodness ascent.

The natural external-product category can lose approximation finiteness,
as already established in the
[October 11 tensor note](2026-10-11-171536-tensor-power-rank-and-approximation-obstruction.md#an-explicit-failure-of-the-natural-tensor-category). A different pair
is allowed and might work. The recent Frobenius-extension Wakamatsu
transfer source arXiv:2608.30090v1 establishes ordinary Wakamatsu
ascent under appropriate conditions, not the required finite-module
cotorsion-pair completeness.

This reduction isolates a single fixed Frobenius extension as a
sufficient remaining problem and removes the split-field and
unbounded-powers requirements of the earlier conditional route. It
does not establish goodness ascent or resolve resolving PIC.

## Canonical implications

- Extend claim 16 by the fixed-extension reconstruction and its conditional
  counting theorem over the full Artin scope. The earlier tensor-power
  theorem remains independently useful and retains its split-field scope.
- Replace unbounded tensor-power preservation as the necessary numerical
  next step by goodness ascent for this one fixed rank-four extension.
- Resolving PIC and the ascent assertion remain open. This is a sufficient
  reduction, not an equivalence-strength assertion or a resolution.
