# The three early lifting defects do not force the sign

Date: 2026-10-25T04:51:03+09:00
Agent: /root/geometric_orientation
The parent requested a relation between the determinant equation and
the three necessary lifting conditions. The exact covers are constructing
inputs of `/root/graded_realization` and `/root/field_reductions`.
Status: `proved/agent` over Q, not independently audited or owner-checked.
No computation or module census is used.

This note proves an exact defect identity and constructs a specific
domain satisfying all three early vanishings together with determinant
-1. It therefore separates these early tests from the stronger head-
kernel argument. It does not claim finite global dimension.

## 1. The actual three defects

Use the simple-first source

```text
0 -> S2 -> B_b --q0--> R0 -> 0,
M=Hom_k(D,S2),       E=B_b(first)+D(second),
G=R+Z+S2+E.
```

For any finite ordinary module D, define

```text
s0 = dim coker[Hom(D,B_b) -> Hom(D,R0)],
sb = dim coker[Hom(D,P1^2+S2) -> Hom(D,B_b)],
sA = dim coker[Hom(D,P0+P2^2) -> Hom(D,A)].              (1)
```

These use the actual maps q0, (a_N,b_N,s), and Q_A->A.
The kernel sequences are

```text
0 -> S2 -> B_b -> R0 -> 0,
0 -> Jrest+A -> P1^2+S2 -> B_b -> 0,
0 -> R0+X+Jrest -> P0+P2^2 -> A -> 0.                  (2)
```

Their full-generator and degree uses are constructed in
`2026-10-25-045103-the-simple-first-kernel-has-exact-radical-and-attached-row-approximations.md`.
Only ordinary Hom left exactness and the literal sequences (2)
are needed for the identity below.

Put p_i=h(D,P_i), t=h(D,S2), x_D=h(D,X), and abbreviate
the remaining Hom dimensions by the target labels. Then (2)
gives exactly

```text
r0=b-t+s0,
b=2p1+t-j-a+sb,
a=p0+2p2-r0-x_D-j+sA.
```

Eliminating b,r0,a,j yields

```text
x_D=p0-2p1+2p2+sA-sb-s0.                               (3)
```

This identity does not assume that any cover of X is full.
In particular the simultaneous vanishings in (1) imply
x_D=p0-2p1+2p2, and nothing in this elimination supplies the
missing X lifting statement.

## 2. The determinant functional

The actual source calculation in
`2026-10-25-045103-the-radical-first-quotient-has-exact-source-and-evaluator-defects.md`
gives

```text
det End_B(G)=-[d-2+F(D)],
F(D)=beta(D)+(d-1)gamma(D),
```

where beta and gamma are the ordinary retained-Z and S2 Schur
functionals. Using the explicit inverse columns of C_R gives

```text
F(D)=h(D,Z)+(d-1)t
       +(2d-3)p0-(3d-5)p1+(d-3)p2.                     (4)
```

Thus the negative-unit condition is F(D)=3-d. Under the three
vanishings, equation (3) rewrites (4) as

```text
F(D)=h(D,Z)+(d-1)(t+p1-3p2)+(2d-3)x_D.                 (5)
```

The remaining terms in (5) have no positivity forced by (3).
The next sections give an actual domain showing that the desired
negative value is compatible with all three vanishings.

## 3. A fixed row from the one-point coefficient extension

Let g be the new one-point vertex of the coefficient algebra T.
The original extension and its specified Morita amplification are
the constructing inputs in
`2026-10-25-004405-an-actual-augmentation-simple-gives-the-required-finite-dimensional-coefficient-input.md`
and
`2026-10-25-004405-a-two-generator-morita-encoding-gives-an-explicit-eleven-simple-negative-unit-algebra.md`.

The g multiplicity is one, as is the augmentation-f multiplicity.
The lower-triangular extension has no old-to-g corner. Consequently

```text
Tg=kg,       gT=kg+k zeta,       fTg=0,
epsilon(g)=epsilon(zeta)=0.                             (6)
```

Here zeta is the unique right augmentation-socle element in gTf.
In particular g belongs to I, so gI=gT. Define the actual ordinary
coefficient row

```text
J_g=(gT,gT,gT)=gX.                                     (7)
```

Its a,a' maps are identities, c,d act on the right by x,y, and
the ordinary coefficient ideal acts zero. It has dimension six.
It is the row of the already present one-point projective; no
search among coefficient modules is used to choose it.

## 4. Literal Hom maps and vanishing of all three defects

Maps between full coefficient rows are right-T-linear, because
a,a' identify the components and x,y generate T. Any map J_g
to an old projective P_i is coefficient-valued: independence
of its directed coefficient multipliers excludes a directed
image from a coefficient-annihilated source. The possible row
parameters form

```text
Hom_T(gT,T)=Tg=kg.
```

The vertex-zero restriction for P2 causes no loss, since gT
is contained in I. Thus all three Hom spaces have the same
literal generator, the coefficient-g row inclusion, and

```text
h(J_g,P0)=h(J_g,P1)=h(J_g,P2)=1.                        (8)
```

Also Hom(J_g,Z)=0 because a is onto in J_g and Z_0=0;
Hom(J_g,S2)=0 because a' is onto. Equations (4),(8) therefore
give

```text
F(J_g)=-1.                                             (9)
```

The maps needed in (1) are equally explicit. The ordinary
coefficient annihilator of R0 is its full row J0. Hence
Hom(J_g,R0) is the single coefficient-g inclusion. It lifts
q0 by the same row in B_b, proving s0(J_g)=0.

The coefficient annihilator of B_b is J_N+S2_s. Since a'
is onto in J_g, its maps have no S2_s component. Again the
only map is the coefficient-g inclusion. It has the actual
factorization

```text
J_g -> P1_a -> B_b,
row t |-> z1j(t),       e1 |-> a_N.                    (10)
```

This proves sb(J_g)=0. Finally ann_J(A)=J_f, so

```text
Hom_R(J_g,A)=Hom_T(gT,fT)=fTg=0.                       (11)
```

Thus sA(J_g)=0. No approximation or resolution of X was used
in these three arguments.

## 5. The exact sign-compatible domain

Now set

```text
D=J_g^(d-3).
```

The current d=318351 makes this a nonzero finite module with
318348 copies, of dimension 1910088. Additivity of the Hom maps
and cokernels in (1) gives

```text
s0(D)=sb(D)=sA(D)=0,
F(D)=-(d-3)=3-d.                                      (12)
```

The source theorem proves evaluator split localness for every
nonzero D, including this decomposable domain. Hence this is
an actual basic six-object evaluator source with determinant -1.
Its evaluator is loopless as well: the exact remaining loop
quotient is Hom(D,B_b)/[R+Z+S2], and (10) kills it.

This proves that the implication

```text
F(D)=3-d  =>  at least one of s0(D),sb(D),sA(D) is positive
```

is false for the current fixed source. The concrete counterexample
is only to that proposed three-test implication, not to the Cartan
determinant conjecture or to a stronger homological obstruction.

For comparison, h(J_g,X)=1, while all maps J_g->Q_X into
the old X cover have zero composite: maps into its old
projectives are coefficient-valued and are killed by rho_X,
and maps into its Z,S2 terms vanish. Thus the old X cover has
one genuine defect on J_g and d-3 on D. This is precisely
the kind of additional source data not captured by (1).

The successor theorem constructed separately by the graded agent in
`2026-10-25-045103-every-nonsplit-semisimple-first-kernel-retains-the-head-return.md`
addresses this missing layer and proves infinite global dimension
for every nonzero second domain in the present simple-first source.
Its more general semisimple-kernel statement specializes here to
one copy of S2 and terminal attachment (kappa_c,kappa_d)=(0,1).
Thus the concrete domain (12) is excluded by that stronger
head-kernel return. This status uses the graded agent's constructing
proof as a separate input; the result proved in this note is that
the three early defects and the determinant equation alone do not
provide that exclusion.

Source provenance: frozen scratch SHA256 `4344e2d02150050585654cd480742bcedcee084f1199dcf0299322112c47992f` before date and reference normalization.
