# The image completion moves the recurrence to the complementary row

Date: 2026-10-24T23:46:21+09:00
Agent: /root/graded_realization
Recorded by: /root
The source and unbuffered evaluator are constructed in
`2026-10-24-234621-a-hereditary-coefficient-algebra-and-its-balanced-simple-return.md`. The full Hom matrix and
split basicness are supplied by /root/field_reductions in
`2026-10-24-234621-the-triangular-balanced-image-completion-has-a-singular-cartan-matrix.md`; they are used with that provenance,
not independently audited. /root selected this exact image completion.
Status: proved/agent over Q, not independently audited or owner-checked.
No computation is used here.

## 1. The actual completed generator

Retain all notation of the source note, and put

```text
G+=P0⊕P1⊕P2⊕E_e⊕E_f⊕E_s⊕J_e⊕Z,
H=Hom_B(G+,-),       Lambda+=End_B(G+).
```

The last two modules are inflated R-modules and X=J_e⊕Z. Thus H(X)
is projective and the full cover P2→S2 gives pd H(S2)=1. This removes
the particular unbuffered simple recurrence; it does not justify
reusing the unbuffered approximation U⊕E_T→X.

Write Q=Q_f=(k,k,k;a=a'=1,c=d=0), so J1=J_e⊕Q. The new return below
uses Q, which has not been adjoined, and R0=rad P0, of dimension 15.

## 2. A full cover of Q

Let tau:P0→Q send e0 to the f-row generator at vertex zero, and let
j:Z→Q be the inclusion at vertices one and two. The actual sequence

```text
0 → R0 → P0⊕Z --(tau,j)→ Q → 0                (1)
```

has the following maps. The projection of its kernel to P0 lands in
R0, since j has zero vertex-zero component. Conversely tau(R0) lies
in jZ. If ell:R0→Z is the unique map with j ell=tau|R0, then
r↦(r,-ell(r)) is the inverse to that projection. Thus (1) is an
ordinary exact sequence of inflated B-modules, with the stated kernel.

It is also a full right add(G+)-approximation. Old R-projective maps
lift because the map is onto. Maps from the retained Z lift through
its summand, and Hom_R(J_e,Q)=0. For coefficient sources, use the
actual quotient E_i/E_iM=X_i⊕U_i. The X_i are

```text
J_e,    Z,    Q_c⊕S0.
```

The first and third have no maps to Q. For J_e this is the equation
Hom_T(eT,fT)=0 on the coefficient row. For Q_c, commuting with c
forces the vertex-two map to vanish, and then a,a' force all maps
to vanish; the same a equation kills a map S0→Q. The remaining
Z source factors through j. Finally U_e=P0² and U_f=P1 are
projective, while U_s=P0⊕Y and Hom_R(Y,Q)=0 because a kills the
generator of Y but is injective on Q0. This proves fullness on
every summand of G+.

Applying H to (1) therefore gives an actual projective presentation

```text
0 → H(R0) → H(P0)⊕H(Z) → H(Q) → 0.            (2)
```

## 3. A full cover of R0

The ordinary source map (a,b):P1²→R0 is onto and has kernel
J1⊕S2². The coefficient-row embedding and the two simple vectors are

```text
j ↦ (-e j,j),
s_c ↦ (-z12(1),c),
s_d ↦ (-z12(n),d).                             (3)
```

Formula (3) follows directly from left b=L_e, bc=z02(1), bd=z02(n).
The coefficient-row map is R-linear, and both terminal vectors are
annihilated by rad R. The dimensions are 9+2=11, equal to
dim P1²-dim R0=26-15. Hence the exact sequence is

```text
0 → J1⊕S2² → P1² --(a,b)→ R0 → 0.             (4)
```

We now prove fullness for the completed source, rather than importing
an earlier cover. Maps from J_e to R0 have coefficient-row image and
lift uniquely through a:J1→J0. A map Z→R0 sends its vertex-one
generator to lambda a+mu b+z01(t). The c,d equations give

```text
lambda=0,       mu·1+t e=0,       mu n+t n=0.
```

Since t e lies in ke, the first coefficient equation forces mu=0.
The remaining conditions say t lies in span(f,n). These coefficient
chains again lift through a. Thus every retained Z map lifts.

For the first quotient components X_i of E_i, the J_e and Z cases
are the ones just treated. A map S0→R0 is zero because a is injective
on the vertex-zero coefficient row J00. For a map Q_c→R0, the
vertex-zero image is z00(t); the a and a' equations transport t.
The c equation gives t e=t, and the d equation gives t n=0. Their
only common solution is t=0. Consequently Hom_R(Q_c⊕S0,R0)=0.

For the second quotient components U_i, projective summands lift
through (4). The remaining Y has no maps to R0, again because its
generator is killed by a and a is injective on R00. This handles
all E_i sources. Old R-projective sources lift by surjectivity.
Thus (4) is a full right add(G+)-approximation and gives

```text
0 → H(J_e)⊕H(Q)⊕H(S2)² → H(P1)² → H(R0) → 0. (5)
```

## 4. The new recurrence and its scope

The split-basicness construction in the companion Hom note says that
the displayed eight objects are pairwise distinct split indecomposables.
Their evaluations under H at the inflated regular R module are their
annihilators. The old projectives have dimensions 16,13,9; J_e and Z
have dimensions 6,2; the three evaluation objects have annihilator
dimensions 58,24,34. No sum of these dimensions is 3. Therefore the
three-dimensional evaluation Q=H(Q)|R cannot be the evaluation of
a projective Lambda+-module. In particular H(Q) is nonprojective.
This argument uses annihilators of the evaluation objects, not their
whole underlying R-modules.

Combining (2) and (5), a second projective kernel of H(Q) contains
H(Q) itself as a direct summand. Since H(Q) is nonprojective, finite
projective dimension is impossible. Thus

```text
pd_Lambda+ H(Q)=infinity,      gldim Lambda+=infinity.
```

This is the exact row-module return for the specified image completion.
It coexists with the independently constructed determinant-zero Hom
matrix in the companion note. It introduces no further completion
objects and asserts nothing about adjoining Q or changing the evaluator.

## Canonical implications

This closes the specified triangular-coefficient operation at its stated
scope. It does not constrain arbitrary coefficient algebras or other
generators. The campaign remains open. The constructing-agent argument is
not independently audited or owner-checked.

Source provenance: frozen scratch SHA256 `4ce567046dd34b1f1326fbf011a4cfb8711d174db3646ea44ace2db5e5e91882` before date, link, and
record normalization.
