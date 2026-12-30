# Auslander coordinates for functorially finite torsion classes

Date: 2026-10-23T10:09:24+09:00
Agent: Codex

Status: proved/agent for the deductions below; not independently audited or
owner-checked. Novelty is not established. Schlegel already gives the
determined-ideal correspondence. Finiteness of torsion parts and its
numerical bound are Enomoto's results, not results of this investigation.

## 1. The fixed-determiner family

Let A be a finite-dimensional algebra over an arbitrary field k. All
modules below are finite-dimensional left A-modules. Fix C in mod A.
For a functorially finite torsion class T, write

```text
a_T : A -> M_T
```

for its minimal left approximation of the regular module. Let F_C be
the set of such T for which a_T is left C-determined. Write t_T(X) for
the largest submodule of X in T.

The following statements give a direct use of the original Auslander
bijection, on the left-morphism side.

1. The map T -> t_T(C) is an order embedding of F_C into Sub_A(C).
2. There are two finite Hom-space tests, after one inverse Auslander
   construction, for a fully invariant submodule U of C to lie in this
   image. When they hold, the construction gives a_T itself.
3. F_C is finite. If d=dim_k C, then

```text
|F_C| <= |{U <= C : Hom_A(U,C/U)=0}|
      <= sum_(s=0)^d binomial(d,s) 2^(s(d-s)).
```

Thus A has finitely many functorially finite torsion classes if and only
if there is one finite module C left determining all the maps a_T.
By Adachi--Iyama--Reiten, this is also a characterization of tau-tilting
finiteness. More strongly, in any family of distinct functorially finite
torsion classes, each fixed C determines only finitely many of their
minimal left approximations of A. No nesting assumption on the family
is needed.

The statement does not say that the entire Auslander lattice is finite.
It can have infinitely many submodules; only the points that arise from
ordinary torsion classes form the finite subset described here.

## 2. Recovering the approximation from a submodule

A submodule U of C is fully invariant if every A-endomorphism of C maps
U into U. Equivalently, it is a sub-bimodule for the commuting A and
End_A(C) actions. Identify Hom_A(A,C) with C by evaluation at 1. Then

```text
H_U = {h:A->C : Im h is contained in U}
```

is an End_A(C)-submodule of Hom_A(A,C). The left Auslander bijection
produces, uniquely up to left equivalence, a left C-determined map

```text
f_U : A -> M_U,     Im Hom_A(f_U,C) = H_U.
```

Choose its left minimal representative. For a module X put

```text
t_U(X) = intersection_(h:X->C) h^(-1)(U).
```

This is an additive subfunctor of the identity. In particular t_U(C)=U:
the identity gives one inclusion, and full invariance gives the other.
Each displayed intersection is computed from a finite k-basis of the
corresponding Hom space.

The two tests are

```text
(i)  t_U(M_U) = M_U;
(ii) t_U(C/U) = 0.
```

When both hold, T_U=Fac M_U is a functorially finite torsion class,
f_U is its minimal left approximation of A, and t_(T_U)=t_U. Conversely,
every member of F_C arises this way. Thus these are sufficient and
necessary tests for U to be the coordinate of a member of F_C.

Concretely, test (i) asks whether every map M_U->C lands in U. For (ii),
take a basis h_1,...,h_m of Hom_A(C/U,C), let q:C->C/U be the quotient,
and test injectivity of the map with components q h_i. These are finite
module calculations after the Auslander inverse has been obtained.

Failure of the tests does not assert that the class of objects fixed by
t_U is not functorially finite. It asserts that this particular
preradical is not the torsion radical of a member of F_C.

## 3. Why the tests work

Define an ideal I_U by

```text
I_U(X,Y) = {g:X->Y : Im g is contained in t_U(Y)}.
```

Equivalently, h g has image in U for every h:Y->C. Its membership is
preserved by composition on either side. It is also preserved by
cancelling an epimorphism on the right: if p is epic and g p belongs
to I_U, then g belongs to I_U.

The defining equation for f_U says f_U belongs to I_U. For a map
g:A->Y in I_U, it also says

```text
Im Hom_A(g,C) is contained in Im Hom_A(f_U,C).
```

Left C-determination now gives g=b f_U for some b:M_U->Y. Thus f_U
is a left I_U-approximation of A. This is the step where the factorization
conclusion of Auslander's bijection is used.

For any X, choose an epimorphism p:A^n->X and form the pushout

```text
A^n --f_U^n--> M_U^n
 |p              |
 v               v
 X ----g_X-----> P_X.
```

The map g_X belongs to I_U, because g_X p belongs to I_U and p is epic.
Any map X->Y in I_U factors through g_X: compose with p, factor through
f_U^n, and use the pushout property. Thus g_X is a left ideal
approximation. Notice that P_X is a quotient of M_U^n.

Assume (i). Let D_U={X:t_U(X)=X}. This class is closed under finite sums
and quotients by naturality. It contains M_U, so Fac M_U is contained
in D_U. Conversely, an epimorphism A^n->X with X in D_U belongs to
I_U and therefore factors through f_U^n. The resulting map M_U^n->X
is epic. Hence D_U=Fac M_U. The pushouts above now have P_X in D_U
and are ordinary left D_U-approximations.

In fact t_U is idempotent. For y in t_U(Y), the map A->Y sending 1 to y
factors through f_U. Every map M_U->Y lands in t_U(Y), since M_U is in
D_U. Finitely many such maps therefore exhibit t_U(Y) as a quotient of
a finite sum of copies of M_U. Thus t_U(Y) is in D_U and
t_U(t_U(Y))=t_U(Y).

Next, test (ii) is equivalent to t_U being a radical, that is,
t_U(X/t_U(X))=0 for every X. Necessity follows by taking X=C. For
sufficiency, a basis of Hom_A(X,C) gives an embedding

```text
X/t_U(X) -> (C/U)^m.
```

Since t_U preserves monomorphisms and finite sums, (ii) makes its value
on the left zero.

An idempotent radical has an extension-closed fixed class. Explicitly,
if 0->L->E->N->0 has L,N in D_U, then L is contained in t_U(E).
Consequently E/t_U(E) is a quotient of N, hence belongs to D_U. Its
t_U value is also zero by the radical property, forcing E/t_U(E)=0.
Thus D_U is a torsion class. It is covariantly finite by the pushout
construction and contravariantly finite by its torsion radical. This
proves the sufficiency of the two tests without appealing to another
characterization of functorially finite torsion classes.

Conversely, let T belong to F_C and put U=t_T(C). A map A->C factors
through a_T exactly when its image lies in U. Indeed, either its
factorization passes through an object of T, or it factors through the
inclusion U->C and then through the approximation. Thus a_T is the
Auslander inverse of H_U and M_U belongs to T.

For x in X, write g_x:A->X for a |-> ax. Left C-determination gives

```text
x in t_T(X)
 <=> g_x factors through a_T
 <=> h(x) in U for every h:X->C
 <=> x in t_U(X).
```

Therefore t_T=t_U, proving both tests and the asserted inverse
correspondence. Finally U contained in V implies t_U contained in t_V,
while T contained in T' implies t_T(C) contained in t_T'(C). This proves
the order-embedding statement.

## 4. Finite torsion parts turn the chart into a finite set

For every torsion class T, the torsion sequence at C gives

```text
Hom_A(t_T(C), C/t_T(C)) = 0.
```

Enomoto's finiteness theorem says that the set of actual submodules
U<=C with Hom_A(U,C/U)=0 is finite, over every field. Its stated bound
is the sum in Section 1. This is
[ringel-brick-chain-filtrations:1](../../ringel-brick-chain-filtrations/CLAIMS.md),
in its finite-dimensional field scope, and is published in the versioned
arXiv source cited below. Applying the injection proved above gives the
finite-chart theorem and its bound immediately. We do not independently
reaudit that input here.

Every such U is fully invariant: for e in End_A(C), the composite
U->C--e-->C->C/U vanishes by the Hom condition. Hence one may start the
construction in Section 2 with this already finite set of candidates,
rather than all fully invariant submodules. The two tests select precisely
F_C. This is a finite mathematical parametrization, not a claim that a
general-purpose efficient enumeration algorithm has been implemented.

If there are finitely many functorially finite torsion classes, choose a
left determiner for each a_T by Auslander's first theorem and take their
direct sum. This gives a common C. Conversely, a common C puts all
classes in the finite set F_C. This proves the characterization in
Section 1. The support-tau-tilting interpretation uses the standard
Adachi--Iyama--Reiten bijection, not any derived-category construction.

There is a further restriction on the interval fibers of the torsion-part
map. If T belongs to F_C and U=t_T(C), then

```text
T^perp = Sub(C/U),             T = ^perp(C/U).
```

To prove this, C/U lies in T^perp, giving one inclusion. If X is in
T^perp, then t_U(X)=0 and the embedding in Section 3 places X in
Sub(C/U). Taking Hom-orthogonals proves the second equality. Thus a
C-determined class, when it exists in the fiber
[T(U), ^perp(C/U)], must be its upper endpoint. We do not claim that
every such upper endpoint has a C-determined approximation, or is
functorially finite.

## 5. Why intersections require the tests: a complete small chart

Take A=k(1->2), and write P=(k->k) for the indecomposable projective at
vertex 1, S_1=(k->0), S_2=(0->k). Then A=P direct_sum S_2. Let
C=S_1 direct_sum S_2 direct_sum P, an additive generator. Every map is
left C-determined, so F_C consists of all five torsion classes.

Let i:S_2->P and q:P->S_1 be the inclusion and quotient. Fully invariant
submodules of C are triples (U_1,U_2,U_P). The first two entries are
either zero or the corresponding simple, and U_P is 0, i(S_2), or P.
The only constraints are

```text
U_P=P => U_1=S_1,       U_2=S_2 => i(S_2) is contained in U_P.
```

Indeed, besides endomorphisms of the summands, the only nonzero Hom
spaces between distinct summands are generated by i and q. There are
therefore exactly eight fully invariant submodules. Their Auslander
inverses and the two tests are as follows. In the table f_U starts at
A=P direct_sum S_2, and rad P denotes its specified submodule i(S_2).

| U=(U_1,U_2,U_P) | M_U | f_U | (i) | (ii) | T_U when both pass |
|---|---|---|---|---|---|
| (0,0,0) | 0 | 0 | yes | yes | 0 |
| (S_1,0,0) | S_1 | (q,0) | yes | yes | add S_1 |
| (0,S_2,rad P) | S_2 | (0,1) | yes | yes | add S_2 |
| (S_1,0,P) | P direct_sum P | diag(1,i) | yes | yes | add(S_1 direct_sum P) |
| (S_1,S_2,P) | A | identity | yes | yes | mod A |
| (0,0,rad P) | P | (0,i) | no | yes | -- |
| (S_1,0,rad P) | S_1 direct_sum P | diag(q,i) | no | no | -- |
| (S_1,S_2,rad P) | S_1 direct_sum S_2 | diag(q,1) | yes | no | -- |

All entries follow from the displayed Hom spaces. The maps are left
minimal, and their Hom(-,C) images are the specified triples. Because C
is an additive generator, these properties identify the Auslander
inverses. The t_U values on the three indecomposables are just the three
entries of U, so the tests can also be read directly. This is an
all-field analytic example, not a machine computation or a new
classification of type A_2.

In particular let T_1=add S_2 and T_2=add(S_1 direct_sum P). Their
intersection is zero, but their coordinates intersect in

```text
t_(T_1)(C) intersect t_(T_2)(C) = (0,0,rad P),
```

which is nonzero. Its Auslander inverse is (0,i):A->P. This is the
pushout of the two left approximations of A and universally represents
maps factoring through each class separately. Its target P is not in
T_1 intersect T_2, exactly the failure detected by test (i). Thus an
intersection in the ambient Auslander submodule lattice cannot simply
be declared to compute an intersection of ordinary subcategories.

## 6. Attribution and scope

- Auslander supplies the inverse morphism, its uniqueness, and the
  implication from containment of Hom images to factorization. These
  are used in Section 3 to construct ordinary approximations. The
  bijection is not an interpretation added after a separate proof.
- Schlegel already parametrizes left C-determined torsion ideals by
  fully invariant submodules of C. The ideal I_U and its role belong to
  that existing theory. The finite tests above explicitly isolate the
  points which are ordinary torsion radicals.
- Enomoto supplies finiteness of torsion parts and the numerical bound.
  The deduction for determined approximation maps uses that result and
  the injectivity supplied by Auslander. It is not a new proof of
  torsion-part finiteness.
- These are constructive and quantitative consequences within a fixed
  determiner. They do not decide whether an arbitrary torsion class is
  functorially finite, provide a structural bound on a common determiner
  from A alone, or prove new closure of functorially finite classes under
  intersections. No novelty claim is made.

Source locators, all read in local versioned TeX:

1. Ringel, *The Auslander bijections: how morphisms are determined by
   modules*, arXiv:1301.1251v2, `arxiv-source.tex`, lines 640--705 and
   1030--1162: determination, the first theorem, and the lattice
   bijection. The left version follows by applying duality to the
   opposite algebra: Hom_(A^op)(DC,DA) identifies with Hom_A(A,C),
   and the corresponding image is Im Hom_A(f_U,C).
2. Schlegel, *Ideal Torsion Pairs for Artin Algebras*,
   arXiv:2405.19023v1, source Section 3, theorem `det` and lemma
   `conn` (the latter immediately after the theorem): the ideal
   correspondence and its relation to the approximation of A.
3. Enomoto, *Finiteness and growth of brick chain filtrations*,
   arXiv:2609.10217v2, `main.tex`, lines 338--395,
   proposition `prop:torsion-parts`; lines 464--498,
   theorem `thm:solid-finite`; lines 652--661,
   proposition `prop:solid-bound`. This paper uses right modules;
   applying it to A^op gives exactly the left-module statements here.
4. Adachi--Iyama--Reiten, *tau-tilting theory*, arXiv:1210.1036v4,
   source lines 746--756, theorem `basic bijection`: support tau-tilting
   modules and functorially finite torsion classes.

## Canonical implications

- The current application is a finite parametrization of ordinary
  functorially finite torsion classes with a fixed determiner, together
  with construction of their approximations by the inverse bijection.
- The global fixed-determiner condition is equivalent to finiteness of
  the collection of functorially finite torsion classes; the finite
  bound uses the owner's established torsion-part theorem.
- The earlier Ext^2 obstruction remains a separate result and does not
  serve the present Auslander-bijection objective.
