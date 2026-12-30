Date: 2026-09-07T16:23:46+09:00
Agent: Codex
Status: proved/agent

# Leaf presentations of the characteristic-two mesh marks

## 1. Result and scope

Let k be any field of characteristic two. Let C be one of the residual
periodic mesh models in the [integration theorem](2026-09-07-144241-all-residual-mesh-coordinates-integrate.md):

- D_n with N=n−2, s+1≤N<2s, and pure translation for odd s or the
  short-arm interchange for even s;
- reflected E6 with s=4;
- E7 with s=3 or 7;
- E8 with s=3 or 13.

Normalize its scalar mesh coefficients to one. Composition is left to
right. These are abstract local models; their module realization is
not an assumption or a conclusion here. Write d=2s+2 for the unique
positive correction degree. The earlier center-row representative is p.

There is a leaf vertex v and a literal path q, supported in its mesh
row alone, with the following properties. If a:u→v is the sole incoming
arrow and b:tau v→u is its mate, then

```text
r_v=ba,             q=bwa,
w:u→u is a path of length 2s.                           (1)
```

In the correction cokernel, q and p have the same class, with coefficient
exactly one. For every lambda in k, the separated completed presentation

```text
B^leaf_lambda = k<<Q>>/closure(r_t : t≠v,
                              ba−lambda bwa)           (2)
```

is finite, has its natural associated grading C, and is filtered
isomorphic to the center-row B_lambda, inducing the identity on C.
In (2) the middle loop satisfies

```text
w^2=0,         (1_u+lambda w)^2=1_u,
b(1_u+lambda w)a=0.                                    (3)
```

For lambda≠0 the middle unit is a nonidentity involution. Thus every
residual local deformation has a presentation in which a single leaf
mesh contains a square-zero unipotent middle factor.

The same leaf representatives can be used in the global normal form
of a supplied filtered mesh category E. However, in E a leaf of the
periodic subquiver can have additional incoming arrows from outside
that subquiver. Its full relation then retains their two-arrow terms.
The square-zero and involution assertions in (3) concern the local
periodic deletion quotient. They are not assertions about w in E.

## 2. Literal representatives and endpoint conventions

Root each tree at its branching vertex. As in the exact
[D](2026-09-07-134233-exact-characteristic-two-type-d-mesh-obstructions.md)
and [E](2026-09-07-140953-exact-characteristic-two-exceptional-mesh-obstructions.md)
calculations, x and y denote root returns of path length two. In D
they use the two short arms. In E put z=x+y for the return along the
unique arm of length one; x uses an arm of length 2, 3, or 4 in
E6, E7, or E8, respectively, while y uses an arm of length two.
The root corner relations in E are

```text
x^m=0,       y^3=0,       (x+y)^2=0,
m=3,4,5 for E6,E7,E8.                                  (4)
```

Choose the x-leaf in D and the z-leaf in E. The words W below describe
the middle path w after forgetting integer sheets. A word letter is
a two-arrow root return, so every displayed W has word length s and
path length 2s.

| Model | Parameter notation | W |
| --- | --- | --- |
| D, pure translation | s=2h−1 | y(xy)^(h−1) |
| D, short-arm interchange | s=2h | (yx)^h |
| E6, reflection | s=4 | x^2 y^2 |
| E7 | s=3 | x^3 |
| E7 | s=7 | x^3 y x^3 |
| E8 | s=3 | x^3 |
| E8 | s=13 | x^3 y x^4 y x^4 |

Here is a precise way to lift this table. Start with the root-return
word xW in D or zW in E, as a degree-d path in the twisted trace
used for the original center row. Cut its first outward arrow to
the end, applying the trace twist to that arrow. The resulting path
is b w a in the leaf row; choose the integer sheet obtained by this
rotation. This specifies q even in the two reflected models.

Indeed a length-2s root path advances the sheet index by s. The root
is fixed by the diagram automorphism, so its endpoints become equal
downstairs. Thus w is an endomorphism of the middle root object u.
In the D interchange model the last outward arrow upstairs uses the
other short arm, but the deck relation identifies it with the arrow
a into the chosen leaf downstairs. This is why the twisted cut still
has the factorization in (1).

One must retain this lifting convention when multiplying loops: in a
reflected model the second lifted copy of W can be its diagram image.
The proof of w^2=0 below does not replace that product by an untwisted
word square.

## 3. Equality with the original correction classes

For the residual degree d, the exact lift/forget theorem in Section 2
of the D note identifies the correction cokernel with

```text
T_theta(Pi Delta)_d / <c−rho(c)>,
theta=rho^((1−d/2)/s)=rho^(-1).                         (5)
```

A cut sends [UV] to [V theta(U)]. The map is exact after all
contextual mesh relations, and row rotation has coefficient one in
the normalized characteristic-two gauge. Therefore equalities below
prove equality of the actual correction classes, rather than an
equality in a corner quotient that might only map onto them.

For D the original p is the alternating word of word length s+1
starting with x. It is literally xW in both rows of the table.
The single-arrow cut described in Section 2 therefore gives q.

For reflected E6 the original word is x^2 y x^2. Using y=z+x and
x^3=0 gives

```text
[x^2 y x^2] = [x^2 z x^2]
            = [z x^2 theta(x^2)]
            = [z x^2 y^2].                             (6)
```

The reflection fixes the short z-arm, so the final cut gives the
claimed z-leaf row.

For E7 with s=3 the original yx^3 equals zx^3 because x^4=0.
For s=7 its original (yx^3)^2 equals z x^3 y x^3: replacing the
first y by z+x adds x^4 yx^3=0. Both are algebra identities before
passing to the ordinary trace.

For E8 with s=3 the difference between yx^3 and zx^3 is x^4.
Its ordinary trace class is zero because it is a pure power on a
fixed arm. This uses the vector-space quotient by fixed-arm powers
in the exact arm-elimination lemma, not an assertion that x^4=0 in
the E8 root algebra.

For E8 with s=13 the original word is yx^3 yx^4 yx^4. Replacing
its first y by z+x adds x^4 yx^4 yx^4. Its ordinary trace is

```text
[x^4 yx^4 yx^4] = [yx^4 yx^8] = 0,                    (7)
```

using x^5=0. Thus the class is [z x^3 yx^4 yx^4], as required.

Finally cut the first outward arrow of the x-return or z-return.
Equation (5) takes each resulting b w a to the original p with
coefficient one. In particular q is nonzero in the correction
cokernel and as a degree-d path class in its row.

## 4. Exact leaf presentations, including higher corrections

Start with the already integrated center presentation B_lambda.
Its grading is C. Equality [p]=[q] supplies a degree-(d−1) arrow
correction that changes its degree-d mesh defects from lambda p
to lambda q. Terms involving two corrected arrows have degree
2d−2>d; replacing arrows inside the degree-d path q also changes
it only in degrees greater than d.

At every subsequent degree e>d the correction map D_(e−1) is
surjective on this local model. Apply the finite correction induction
to the differences r_t−lambda q_t, not just to the quadratic meshes.
Changing an arrow in degree e−1 affects the quadratic defect in
degree e and affects q only in degree at least d+e−2>e. Hence it
removes the degree-e differences without undoing a preceding step.
Nilpotence makes the process finite.

The resulting arrow lifts in B_lambda satisfy (2) exactly and generate
the category. They give a surjection B^leaf_lambda→B_lambda. The
completion upper bound from Section 2 of the integration note gives
dim B^leaf_lambda≤dim C, while dim B_lambda=dim C. Thus this
surjection is an isomorphism and its associated graded map is the
identity. This also proves the claimed finite presentation for
every lambda over every characteristic-two field.

For a global E under the intrinsic-marking theorem, use these q_Gamma
as the chosen representatives in its finite correction induction.
Periodic localization identifies the global cokernel with the direct
sum of the periodic cokernels, so these rows are a full set of
representatives. The same degree estimate for previously retained
higher paths proves the induction. It gives

```text
r_t − sum_Gamma lambda_Gamma (q_Gamma)_t.               (8)
```

This is an exact presentation of the supplied E by the same completion
upper bound. Deleting to Gamma gives (2); the integration just proved
also permits the original proof that this deletion commutes with
associated grading. Thus its nonzero coordinates give exactly the
intrinsic marking already defined. In the algebraically closed case
the independent global component dilations still make these coordinates
zero or one: each q_Gamma has the same degree and internal support as
the former representative.

For a fixed already realized graded module category C, every support
in (8) is realized as well. This follows directly from the arbitrary
higher-mesh perturbation theorem in Section 4 of the
[binary-forms note](2026-09-07-154130-binary-mesh-forms-and-split-prime-field-models.md).
It does not assert realization of an arbitrary abstract stable model.

## 5. The middle loop is square-zero in the local algebra

The integrated local algebras retain their homogeneous top degrees:

```text
L=2N for D;       L=10,16,28 for E6,E7,E8.              (9)
```

In D, w^2 has path length 4s>2N because N<2s. It is therefore
zero. This covers both diagram actions without an assumption about
the lifted word square or the deformed short-arm relation.

For E6 at s=4, E7 at s=7, and E8 at s=13, respectively, the
same argument uses 16>10, 28>16, and 52>28.

In E7 and E8 at s=3, w is the lift of x^3 and the diagram action
is trivial. Its square is the lift of x^6. All meshes on the x-arm
are unchanged in (2), including its terminal zero mesh. Moving a
pure x-return power outward along that arm, using only these arm
meshes, still proves x^4=0 in E7 and x^5=0 in E8. This argument
does not use the altered z-leaf mesh. Hence w^2=0 in these last
two cases too.

The path w itself is nonzero: otherwise its leading class would be
zero in C, whereas b w a has the nonzero correction class proved
in Section 3. With w^2=0 and char k=2, the last two identities in
(3) follow directly. If lambda≠0, then lambda w≠0, so the unit
has order exactly two rather than one.

## 6. What the leaf presentation leaves open

The normal form gives a uniform local expression for the surviving
defect. It does not yet give a normed multiplicative basis of the
original representation-finite algebra.

There are two concrete distinctions. First, let E_Gamma be the quotient
deleting all objects outside Gamma. The leaf has one incoming arrow
in Gamma, but its full mesh in E has the shape

```text
ba + sum_(c:t→v, t outside Gamma) (sigma c)c
      = lambda b w a.                                 (10)
```

Also w^2=0 is proved in E_Gamma. In E it says only that w^2
belongs to the ideal generated by the deleted identities. Consequently
the unit 1+lambda w is an involution modulo that ideal; it has not
been proved to be an involution in E itself.

Second, the chosen leaf and middle root are indecomposable-module
objects. There is no established identification with a penny-farthing
in the original algebra's projective corner. Other mesh relations can
still make two paths with the same leading projective ray differ by
higher terms. Closing all ray representatives under multiplication,
including products whose ray product is zero, remains the active goal.

Although a square-zero operator on a finite-dimensional vector space
can be put into Jordan blocks of sizes one and two, that observation
alone gives no compatible bases for the maps of this category. No
permutation action, cover, or multiplicative basis is inferred from (3).

## Canonical implications

The local integration and classification theorem can be strengthened
to include an equivalent leaf presentation and its square-zero middle
loop. The global normal form can use these leaf representatives with
the same intrinsic marking. This is further proved/agent progress
inside the active characteristic-two basis goal. Its projective-corner
construction and the old marked-fold dictionary remain open. No new
specialized literature input, computer calculation, or manuscript edit
is involved.
