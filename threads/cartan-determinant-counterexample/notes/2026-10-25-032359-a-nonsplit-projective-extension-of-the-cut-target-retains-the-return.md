# A nonsplit two-projective target and its relative return

Date: 2026-10-25T03:23:59+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` proposed replacing the unused cut target
by an extension by ordinary projectives, then identified the relevance of
the quotient back to T_w. The directed-head approximation of rad P1 is
the constructing input of `/root/field_reductions`. Status: `proved/agent`
over Q; not independently audited or owner-checked. No computation is used.

The construction below gives an indecomposable nonsplit replacement with
the required Hom defect. Its actual evaluator is basic and retains the
negative-unit Cartan matrix up to an elementary column operation. A new
fullness argument nevertheless closes it by a relative return.

## 1. Fixed inputs and the new target

Use the repaired algebra R and the two distinct coefficient cuts from
`2026-10-25-020607-two-distinct-cut-targets-have-the-required-path-map-and-projective-factorizations.md`.
Write d=dim T=318351. The relevant supplied identities are

```text
z=fy,       w=ry,       z,w linearly independent,
fx=rx=0,   fw=hw=0,
{t:tx,ty in kz}=kf+k zeta,
{t:tx,ty in kw}=kr+k zeta.
```

The coefficient ideal of R has square zero. All coefficient vectors
appearing below are in its terminal position (2,2), unless another
vertex is specified. Put

```text
N=(P2^(1)+P2^(2))/k(w,-z).                               (1)
```

The relation is a genuine S2 submodule. The second inclusion and the
first-coordinate quotient give an exact sequence

```text
0 -> P2 --i--> N --p--> T_w -> 0,
i(v)=[0,v],       p([u,v])=u mod kw.                      (2)
```

The inclusion is injective, since the relation has nonzero first
coordinate. This is the pushout of `0->S2_w->P2->T_w->0` along the
map sending w to z in the second P2.

Sequence (2) is nonsplit. A section would send the top of T_w to a
vector with head coordinates (1,b), plus coefficient vectors. Its
product with w would be (w,bw), which can vanish in (1) only if
bw=-z. This contradicts independence of w,z. Equivalently the
pushout class is the nonzero class of z modulo kw.

The dimension vector and total dimension are

```text
dimvec N=(2d-2,2d,2d+1),       dim N=6d-1.                (3)
```

## 2. Split localness and the complete Z-source calculation

Every endomorphism of N lifts along its projective cover P2^2. Let
B be its two-by-two matrix on the ordinary top. Preservation of the
relation (w,-z) forces

```text
B(w,-z)=lambda(w,-z).
```

Independence of w,z gives B=lambda id. Conversely every scalar lifts.
After subtracting that scalar, both head images are arbitrary vectors
of the terminal coefficient space `T^2/k(w,-z)`. Every such map is
well-defined and kills all coefficient vectors. These maps form a
square-zero ideal. Therefore

```text
End_R(N)=k id + J_N,       J_N^2=0,
dim J_N=2(2d-1),          dim End_R(N)=4d-1.               (4)
```

In particular N is split indecomposable. It has no T_w direct summand
and no ordinary projective direct summand, despite containing the
projective submodule in (2).

A map Z->N has a vertex-one coefficient pair (t1,t2). Its c and d
products must lie in the relation line. The two cut-space formulas
in Section 1 first give

```text
t1=a r+b zeta,       t2=c f+e zeta.
```

Their x products vanish. Their y products are (a w,c z), so the
remaining equation is c=-a. A basis of Hom_R(Z,N) is consequently

```text
j_1: (zeta,0),       j_2: (0,zeta),       j_3: (r,-f).     (5)
```

Each notation specifies the identical coefficient pair at vertices
one and two. In particular

```text
h(Z,N)=3,
delta(N):=h(Z,N)-dim N_1+dim N_0=1.                       (6)
```

The two basis maps into T_w lift under p: its old coefficient-socle
map lifts by j_1, and its exceptional map j_r lifts by j_3. Thus
Hom(Z,p) is onto. This is an actual lift through the nonsplit
extension, not a consequence of its dimension vector.

For reference, every N->Pj map has two projective-head images whose
products with w and z agree. These products lie in the independent
lines kw and kz, so both vanish. Hence

```text
Hom(N,(P0,P1,P2))=(2d+6,2d+4,2d),
h(N,Z)=2,       beta(N)=2,                               (7)
```

where `beta(F)=h(F,Z)-Hom(F,R) C_R^(-1)(0,1,1)^tr`.
Equation (7) is auxiliary; the return below uses the quotient (2).

## 3. Maps needed for the new evaluator

Retain the constructed tower pushout W=W_m and its minimal ordinary
cover

```text
p_W:P_W=P0+P2^(m+2) -> W_m,       m>=1.
```

The exact tower inputs are in
`2026-10-25-020607-an-iterated-coefficient-line-extension-controls-the-quotient-hom-defect.md`.
In particular W_m has no ordinary projective summand, and every map
W_m->T_w factors an old projective. The same is true of T_z->T_w.

Every map T_z->N has zero ordinary-head image. A head pair (a,b)
would have to satisfy (az,bz) in k(w,-z), which forces a=b=0.
Such a map lifts through the coefficient rows of P2^2.

Every map W_m->N is also radical-valued. To see this using the
actual pushout, first consider its tower Y_m. The first tower
relation z_1 forces the first head pair to vanish by the preceding
calculation. Inductively, the relation z_i-f_(i-1) forces the next
head pair to vanish, because the previous coefficient image kills f.
Thus every Y_m->N map is coefficient-valued, kills the coefficient
rows of Y_m, and kills the pushout map alpha. It extends across W_m
by zero on Q_A. Subtract that extension from an arbitrary map
W_m->N; the remainder factors through A.

Every A->N map has zero head image as well. For its c head, multiply
by the coefficient 1-f: c(1-f)=0, whereas a nonzero N head has a
nonzero product with 1-f in the uncut vertex-one coefficient row.
For its d head use f and hf=0. The coefficient row of A maps into
coefficient rows of N. This proves the assertion for W_m.

The epimorphism p in (2) therefore gives exact Hom sequences for
every source among

```text
P0,P1,P2,Z,S2,W_m,V,       V=P0+T_z+P2.                   (8)
```

For old projectives this is projectivity. For Z use (5); for S2 use
coefficient-terminal lifts. For W_m and V, every map to T_w factors
old projectives and therefore lifts through the epimorphism p.
Consequently

```text
h(F,N)=h(F,P2)+h(F,T_w)       for every F in (8).           (9)
```

## 4. The actual asymmetric evaluator and its basic Cartan matrix

Keep the fixed second quotient

```text
pi:V=P0+T_z+P2 -> A_C=A/kz_2,
L=ker pi=rad P0+X+J_(1-f) subset rad_R V.
```

Define

```text
U=P_W+N_zero,       q=(p_W,0):U->W_m,       K=ker q,
M=Hom_k(A_C,K),     B=R semidirect M,
E=U(first)+V(second),
(u,v)theta=(theta pi(v),0),
G=R+Z+S2+E,        H=Hom_B(G,-).                          (10)
```

Full linear evaluation gives

```text
EM=K(first),       ann_M E=U(first)+L(second),
E/EM=W_m(first)+V(second).                               (11)
```

The elementary rank-one evaluation identities give a single scalar
lambda in every endomorphism. Its remaining blocks are exactly

```text
F11=lambda id_U+alpha q,       alpha:W_m->U,
F12=b,                         b:V->U,
F21=gamma q,                   gamma:W_m->L,
F22=lambda id_V+eta,           eta:V->L.                  (12)
```

Indeed compatibility with every rank-one map A_C->K forces F11 on
K and the map induced by F22 on A_C to be the same scalar; it also
forces F21 to kill K and have image in L. These conditions are
sufficient, giving (12).

All W_m->U maps are radical-valued: Section 3 treats N, and a map
to an old projective with nonzero head would split a projective
summand from W_m. Both lower blocks in (12) land in rad V. Thus
only F12 can act on ordinary tops when lambda=0. The square of the
zero-scalar ideal raises the ordinary radical filtration, so that
ideal is nilpotent. End_B(E) is split local, with scalar quotient k.
Every radical endomorphism of E has image in ann_M E.

The three old projectives, Z and S2 are split indecomposable and
pairwise distinct. The nonzero M-action distinguishes E from every
inflated summand. Hence G is basic with six summands.

There is an exact matrix comparison, not just a determinant analogy.
Let C_old be the actual six-object matrix with first target T_w from
`2026-10-25-023143-retaining-the-terminal-simple-gives-an-exact-two-defect-determinant-formula.md`.
Incoming maps use (11), outgoing maps use W_m+V, and

```text
End_B(E)=1+h(W_m,U)+h(V,U)+h(W_m,L)+h(V,L).
```

Equation (9) proves that the whole new matrix is obtained by adding
the old P2 column to the old evaluator column. All other columns
are unchanged, including their evaluator-row entries. This includes
the evaluator diagonal because its increase is
`h(W_m,P2)+h(V,P2)=h(E_old,P2)`.

Therefore

```text
det C(End_B(G))=m+3-d.                                   (13)
```

At m=d-4 the construction is an actual basic negative-unit algebra.
Its total algebra dimension exceeds the old six-object dimension
by `(m+9)d+1`, the sum of the old P2 column. Neither localness nor
the determinant here is inferred from a nonbasic aggregate object.

## 5. The quotient to T_w is full for the changed generator

Sequence (2) is a sequence of inflated B-modules. It becomes

```text
0 -> H(P2) -> H(N) -> H(T_w) -> 0.                        (14)
```

To prove the last epimorphism, check the actual retained sources.
Old projectives lift through p, Z lifts by (5), and S2 lifts through
coefficient socles. Every E->T_w map factors the quotient W_m+V
in (11), and every map from those two modules lifts p by Section 3.
Thus (14) is H-exact. Its left term is projective.

The two-step cut-target prefix also remains full for this new G:

```text
0 -> H(R1) -> H(P1)+H(S2)^2
  -> H(P2)+H(Z) -> H(T_w) -> 0,       R1=rad P1.           (15)
```

For clarity, the maps are the old projective quotient plus j_r into
T_w, whose literal kernel is Z_d with a'=(1,0), c=0, d=(0,1),
followed by P1+S2^2->Z_d. Their exact ordinary kernels and maps are
constructed in
`2026-10-25-023143-the-distinct-cut-target-has-a-full-two-step-radical-prefix.md`.
Their fullness is checked here for the changed source: E maps into
T_w factor old projectives, while E maps into Z_d factor the
retained S2 through the unchanged quotient W_m+V. The other
retained sources are unchanged. This proves (15), without
transferring a previous global-dimension conclusion.

## 6. The new radical cover returns N

The actual directed maps from W_m to R1 have basis

```text
ell_i: tower head i -> a'-c,       1<=i<=m,
d_i:   tower head i -> d,          1<=i<=m,
j_A:   W_m -> A -> R1.
```

The second T_z supplies ell_* and d_* with the same two head images.
These ordinary map calculations and the factorization of the
ordinary cover P0+P2^3->R1 are the constructing input in
`2026-10-25-023143-the-loopless-negative-unit-tower-retains-an-actual-cut-target-return.md`.
Compose the first maps with q on first U and retain the two second
maps. Their sum is

```text
Theta:E^(2m+3) -> R1.                                   (16)
```

It is full for the new generator. The ordinary-cover factorization
uses the unchanged P_W inclusion. The remaining old, Z and S2 maps
lift that cover, and the E-source calculation uses exactly the
unchanged quotient W_m+V in (11).

It is right minimal. The 2m+3 independent directed-head functionals
kill all compositions with radical endomorphisms (12). On first W_m
this follows from radical-valued alpha and the radical lower block.
On second T_z it follows from Section 3 and the radical-valued maps
T_z->old projectives; applying q preserves that radical image. The
remaining lower block also lies in rad V. Thus the independent
head classes survive modulo rad End(E), proving minimality.

Let C=ker Theta and C_ann=C intersect (ann E)^(2m+3). Every map
from an inflated generator to C lands in C_ann. For E->C, write its
components as scalar identity plus a radical map. Applying the
directed-head functionals to the kernel equation forces every scalar
to be zero. Equation (12) then gives the natural equality

```text
H(C)=H(C_ann).                                          (17)
```

Every component of (16) kills its first N_zero. Inside ann E that
is a literal inflated direct summand. Consequently

```text
H(N)^(2m+3) is a direct summand of Omega H(R1).            (18)
```

This splitting is proved after the actual sourcewise annihilator
calculation. It is not inferred merely from an ordinary summand of
the evaluation kernel.

## 7. The nonsplit replacement still has infinite global dimension

The projective cover (16) has nonzero kernel by (18), so H(R1) is
not projective. Suppose H(T_w) had finite projective dimension t.
By (15), H(R1) then has projective dimension t-2, with t>=3.
Since the left term in (14) is projective, dimension shifting in
(14) gives pd H(N)=t. Equation (18) would imply

```text
t <= pd Omega H(R1)=t-3,
```

which is impossible. Hence H(T_w), H(N), H(R1), and End_B(G) have
infinite projective or global dimension.

This holds for every positive m in the specified tower construction,
including the negative-unit value m=d-4. The new target really has
no T_w direct summand, and its projective extension really is
nonsplit. What remains is the full quotient back to T_w and the
corresponding return of H(N). No assertion is made about other
nonsplit targets or other first quotients.

Source provenance: frozen scratch SHA256 `887a8faf4517a9ff7c4e2a9d0f485f6b773552efc2fd79b5550029e62f291c7b` before date, link, and current-status normalization.
