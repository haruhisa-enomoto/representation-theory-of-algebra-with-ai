# A categorical obstruction to composing visible cone maps

Date: 2026-09-16 05:43:17 JST
Agent: Codex (`/root`)
Status: proved/agent. This constructs a necessary obstruction, not a
nonembedding example or a general realization.

## 1. Outcome

The individual splitting sequences of the
[preceding note](2026-09-16-053350-visible-splitting-obstruction.md)
admit a categorical refinement. Using only the old extriangulated
category, we construct a full, identity-on-objects functor

```
π: Q → K
```

between additive categories, with square-zero kernel J. Every
triangulated realization supplies an additive, identity-on-objects
functor section of π. The kernel J need not vanish, even on the
already algebraically realized commutator-quotient example.

If C is linear over a field, π splits on individual Hom groups.
Its failure to admit a composition-preserving section is measured
by an explicit degree-two cocycle. Taken over the prime field, a
nonzero class would obstruct arbitrary triangulated realizations,
not just linear or enhanced targets. No such nonzero class has
been produced from a verified extriangulated category.

The square-zero kernel here concerns selection of the visible image.
It is not the invisible ideal in an actual first cone layer, and
constructing a section would not yet solve the realization problem.

## 2. Presentation category and the cross-coordinate ideal

Use a small collection of old presentations closed under finite
direct sums, in an essentially small extriangulated C:

```
W_U --(α_U,b_U)→ I_U⊕P_U --(a_U,β_U)→ D_U --κ_U⇢,
```

with I_U injective and P_U projective. The collection may be all
such presentations in a fixed skeleton. No global enough-object
hypothesis is needed; enough projectives and injectives allow these
presentations to describe all prospective first cones.

Let P be the category of the paired cokernel profiles of these
presentations, retaining the presentation labels. The preceding
note gives representatives f:U→V by (w_f,d_f), where

```
d_f a_U factors through a_V,
b_V w_f factors through b_U,
χ(f)=d_f*κ_V=(w_f)_*κ_U.
```

Representatives are taken modulo d_f↦d_f+a_Vℓ and
w_f↦w_f+z b_U. Composition is represented by the composites
of the two endpoint maps. Put

```
Z(U,V)=ker χ_{U,V}.
```

**Lemma.** Z is an ideal of P.

Indeed, for composable f:U→V and g:V→W,

```
χ(gf)=d_f*χ(g)=(w_g)_*χ(f).                            (2.1)
```

If either χ(f) or χ(g) is zero, so is χ(gf). Define the
intrinsic quotient category

```
K=P/Z.                                                  (2.2)
```

The intrinsic surjectivity theorem identifies K(U,V) as a group
with K₀(U,V)=ker θ_{a_U,b_V}. Its composition is inherited from
P, or computed by (2.1); it is not a freely chosen product on
extension groups. Its identity at U is represented by κ_U.

## 3. The forced subgroup and its normalizer

The subgroup R(U,V)⊆Z(U,V) consists of the paired maps represented
by

```
d=β_V b,                 w=−c α_U,
b_V c=b a_U,                                          (3.1)
```

where c:I_U→W_V and b:D_U→P_V. Equivalently it is the
commutative-square quotient in Section 2 of the preceding note.
That note identifies Z(U,V)/R(U,V) with the old-Hom intersection
quotient O(U,V). We do not assume that R is an ideal of P.

Define its two-sided normalizer N by

```
N(U,V)={f∈P(U,V):
    f R(T,U)⊆R(T,V) and R(V,T) f⊆R(U,T) for every T}.
                                                               (3.2)
```

We first verify R⊆N and sufficient surjectivity, rather than
presupposing that (3.2) gives a quotient category.

Recall B_up, the image of morphisms of old presentations with an
upper-triangular middle component. If f:U→V has such a component

```
m=[i l; 0 p],
```

the endpoint equations include

```
b_V w_f=p b_U,              d_f β_U=a_V l+β_V p,
α_V w_f=i α_U+l b_U,        d_f a_U=a_V i.             (3.3)
```

For r:T→U represented by a commuting square (c,b), the composite
fr is represented, after discarding an a_V factor, by the square
(w_f c,p b). It commutes because b_V w_f c=p b_U c=p b a_T.
For r:V→T represented by (c,b), the composite rf is represented,
after discarding a b_U factor, by the square (c i,b d_f).
It commutes because b_T c i=b a_V i=b d_f a_U. Thus

```
B_up⊆N.                                                 (3.4)
```

Every member (3.1) has the upper-triangular middle completion
ι_{P_V}b n_U−j_Vcπ_{I_U}; its lower-left block is zero.
Consequently R⊆B_up⊆N. In particular R is closed under its
own compositions. Definition (3.2) then makes N a unital
preadditive subcategory of P and R an ideal of N. It contains
the canonical direct-sum inclusions and projections, since these
are upper triangular. Hence N and its quotient

```
Q=N/R                                                   (3.5)
```

are additive categories.

The preceding note, Section 6, proves that B_up→K is full:
its middle-map obstruction ω:P→O/A can be killed by subtracting
a zero-cross map, without changing χ. Thus N→K and π:Q→K
are full. The latter has kernel

```
J=(N∩Z)/R ⊆ Z/R=O                                    (3.6)
```

on each Hom group. Formula (3.6) does not make all of O a
K-bimodule; the normalizer restriction is essential.

## 4. The kernel J is square-zero

Let f∈N(U,V)∩Z(U,V), g∈N(V,W)∩Z(V,W). By the intrinsic
zero-cross description, write their representatives as

```
f: (d,w)=(β_V b,−c α_U),
g: (d',w')=(β_W b',−c' α_V).
```

For f, its cokernel conditions give a c₀ with b a_U=b_V c₀.
Subtract the element of R represented by (c₀,b). The remaining
paired map f_L has zero H-component. For g choose b₀ with
b_W c'=b₀ a_V and subtract the element of R represented by
(c',b₀). The remainder g_H has zero L-component. Both remainders
remain in N, because R⊆N. Their composite is zero: its H-component
contains the zero H-component of f_L, and its L-component contains
the zero L-component of g_H.

Since R is an ideal in N, gf and g_H f_L have the same class
modulo R. Thus gf∈R, proving

```
J²=0.                                                   (4.1)
```

In particular J has a canonical K-bimodule structure: act using
any lift in Q of a K-map. Two lifts differ by J and hence act
identically on J. This also covers zero objects of K. If
id_U=0 in K, its lift id_U in Q belongs to J, and (4.1)
forces id_U=id_U²=0 in Q.

## 5. The section forced by every realization

Suppose C has a realization in an arbitrary triangulated category.
Choose compatible cones for the presentation labels and identify
their paired profiles with those defining P. Let B⊆P denote the
image of their actual morphisms. It is closed under composition
and contains identities. The intrinsic cross-composite theorem gives

```
B(U,V)∩Z(U,V)=R(U,V),        B(U,V)→K(U,V) onto.         (5.1)
```

Because Z is an ideal of P, (5.1) makes R an ideal of B.
Thus B⊆N, and B/R→K is an identity-on-objects isomorphism
of preadditive categories. Its inverse, followed by B/R⊆Q,
is an additive functor section of π. No linearity of the target
has been used.

Conversely an additive, identity-on-objects functor section σ:K→Q
defines a unital, composition-closed preadditive subcategory B⊆N
by taking the inverse image of σ(K) on every Hom group. It
satisfies (5.1). This gives an exact reformulation of the
composition-closed selection problem at this level.

This converse alone does not identify B as an actual cone layer.
If one requires B to contain the specified direct-sum inclusions
and projections of P, impose the corresponding equalities on σ;
they are additional prescribed-map conditions. More generally the
invisible extension and the extriangulated axioms are not supplied
by a section. The forward necessary condition does not require
resolving these further issues.

## 6. An explicit composition cocycle over the prime field

Suppose C is linear over a field k, and let F be its prime field
(F_p in positive characteristic and Q in characteristic zero).
All the categories and ideals above are F-linear. Choose F-linear
sections of the surjections Q(U,V)→K(U,V), jointly denoted s,
with s(id_U)=id_U. Such choices exist: the Hom groups are vector
spaces, and the zero-identity case was handled after (4.1).

For composable maps x:U→V and y:V→W in K, define

```
μ(y,x)=s(y)s(x)−s(yx) ∈ J(U,W).                        (6.1)
```

This is F-bilinear and zero if either argument is an identity.
Associativity in Q implies, for z:W→T,

```
z·μ(y,x) − μ(zy,x) + μ(z,yx) − μ(z,y)·x = 0.           (6.2)
```

To check it, expand the two bracketings of s(z)s(y)s(x).
The two occurrences of s(zyx) cancel; products involving μ
are precisely the well-defined K-actions on J from Section 4.

If s is replaced by s+t, where t assigns an F-linear map
K(U,V)→J(U,V) to every pair and t(id_U)=0, then J²=0 gives

```
μ_new(y,x)=μ(y,x)+y·t(x)−t(yx)+t(y)·x.                 (6.3)
```

Define H²_F(K,J) as the normalized bilinear solutions of (6.2)
modulo the expressions on the right of (6.3) contributed by t.
These are the degree-two Hochschild cochains of this F-linear
category with its displayed bimodule; equations (6.2)–(6.3)
specify the convention completely. The class [μ] is independent
of the sections and satisfies

```
[μ]=0  ⇔  π admits an F-linear, identity-on-objects
           functor section.                            (6.4)
```

Indeed such a section has μ=0; conversely (6.3) changes s into
a multiplicative unital section when μ is a coboundary.
This is a cocycle calculation, not an appeal to enhancement theory.

Every additive map between F-vector spaces is F-linear for these
prime fields. Therefore the section supplied by an arbitrary
triangulated target in Section 5 is F-linear, and

```
C realizable in any triangulated target  ⇒  [μ]=0.       (6.5)
```

Using H²_k instead would test k-linear sections, which are not
automatically supplied by an arbitrary additive target. Restriction
to F prevents that scope error. The use of the prime field does
not require finite-dimensional Hom groups.

Thus the separate abelian-group splitting obstruction can vanish
while a genuine composition obstruction remains to be tested.
No nonzero [μ] from extriangulated input is established here.

### A finite algebra test for one presentation

Take the collection of finite direct sums of a single presentation U.
All the constructions are then matrix extensions of their endomorphism
groups at U. In particular the normalizer is computed from the algebra
P_U=P(U,U) and its subalgebra R_U, by the finite-object condition

```
N_U={a∈P_U:aR_U⊆R_U and R_Ua⊆R_U}.
```

Testing at U suffices for all its finite sums because R on those
sums consists of matrices of elements of R_U. The resulting
square-zero extension of unital algebras is

```
0→J_U→N_U/R_U→P_U/Z_U→0.                              (6.6)
```

Every realization gives an additive unital algebra section of (6.6).
If C is Hom-finite over the prime field F, all these algebras and
spaces are finite-dimensional: P_U is a quotient of a subspace of
C(D_U,D_U)⊕C(W_U,W_U). After choosing a linear section, equations
(6.2)–(6.3) turn the existence of an F-linear algebra section into
a finite system of linear equations for t, including t(1)=0.
The products of correction terms vanish because J_U²=0.

Thus a single presentation with a nonsplit algebra extension (6.6)
would provide a finite all-target obstruction. No calculation of
such a nonsplit extension is claimed. This is a reduction of a
possible witness test, not a census or a realization criterion.

## 7. The new kernel need not vanish: a realized test

Use the already verified algebraic Frobenius category C_com from
[the commutator-quotient note](2026-09-16-051736-upper-triangular-model-refuted.md).
Its nonprojective object X has End(X)=k[ε]/(ε²), its only
indecomposable projective is Q, and ε is killed by every map
X→Q. The elementary conflation is X→Q→X with class δ.
Let U=SX and V=JX have the two presentations in that note.
Then

```
P(U,V)=k²,    Z(U,V)=k²,    R(U,V)={(a,−a):a∈k}.
```

Consider f=(1,0), whose H-component sends δ to ε and whose
L-component is zero. We verify f∈N for the collection of all
projective/injective presentations, not just the two displayed labels.

For every T, a map r∈R(T,SX) has zero H-component because
P_{SX}=0 and its representative d=β_{SX}b is zero. Thus
fr=0 on both profiles. A map r∈R(JX,T) has zero L-component
because I_{JX}=0; its H-component is represented by β_T b
for b:X→P_T. The object P_T is a sum of copies of Q, so
bε=0. It follows that rf=0 on H as well as on L: checking
the generator δ suffices by the Yoneda cokernel presentation.
Hence f annihilates R on both sides and belongs to N.

Since f∉R, its image is nonzero in J(U,V). Moreover J(U,V)
is a subgroup of the one-dimensional O(U,V), so

```
J(SX,JX)≅k.                                            (7.1)
```

The category C_com is realizable, so its prime-field composition
class vanishes by (6.5). This example separates a nonzero kernel
from a nonzero extension class. It is a symbolic consistency test,
not a computational result and not a nonembedding example.

## Canonical implications

- The composition-selection problem now has an intrinsic categorical
  obstruction: the square-zero extension N/R→P/ker χ must have
  an additive functor section in every realization.
- Over the prime field its class is explicitly given by (6.1)–(6.3).
  It need not disappear merely because separate Hom-group splittings
  exist. No verified extriangulated input with nonzero class is known.
- The normalizer kernel is genuinely nonzero in an already realized
  example. Its vanishing is not a general shortcut.
- Further prescribed-map conditions, the invisible extension, and
  triangulation remain unconstructed. The general question is open.
