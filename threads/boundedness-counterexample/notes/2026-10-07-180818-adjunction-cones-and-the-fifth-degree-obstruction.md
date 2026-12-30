# Adjunction cones and the fifth Ext obstruction

Date: 2026-10-07T18:08:18+09:00
Agent: /root
Status: proved/agent. The six-simple specialization uses the certified
GF(17) grade-two table. This construction does not refute Boundedness.

There is a coefficient construction that cancels every original second
Ext direction, including the directions fixed by scaling. For the
eight-module input it produces eight distinct indecomposable modules of
projective dimension five over an ordinary six-simple algebra. Their
pairwise Ext groups vanish in degrees 1 through 4, but degree 5 has
dimension 16129 for every ordered pair. The surviving degree is determined
by a second application
of the Ext functor, rather than by an uncomputed comparison map.

## 1. The adjunction attached to the encoding

Use R=R_m, B=B_r and V_i=M(P_i) from claim 76, where m=2^r. Let
X=M(R), retaining its left R-action. It is an R–B-bimodule and is
free of rank three as a left R-module: its three vertex spaces are R.
Define derived functors on right modules

```text
F=−⊗_R X : D^b(mod-R) → D^b(mod-B),
G=RHom_B(X,−) : D^b(mod-B) → D^b(mod-R).
```

F is exact on modules and G is bounded because pd_B X≤2. They form
an adjoint pair F ⊣ G. Put E=GF and Φ=FG, and write η:Id→E for
the unit on D^b(mod-R).

For each projective P_j, the input calculation gives

```text
H^0(E P_j)=P_j,
H^2(E P_j)=W_j= P_j^(2m−1) ⊕ ⊕_(i≠j) P_i^(2m),
H^t(E P_j)=0                                      (t≠0,2).       (1)
```

The identification in degree zero comes from the full faithfulness of
M on module Hom. Under it, η_(P_j) is the identity in degree zero.
Both displayed cohomology modules are projective R-modules, so

```text
E P_j ≃ P_j ⊕ W_j[−2],                            (2)
```

with η_(P_j) the inclusion of the first summand. To see the splitting
directly, truncate E P_j: its connecting map is in
Ext_R^3(W_j,P_j)=0. The possible ambiguity of a splitting is in
Ext_R^2(W_j,P_j)=0. This uses projectivity of W_j, not semisimplicity
of R.

Let W denote the additive functor H²E on proj-R. Applying E to (2)
gives

```text
H^0(E²P_j)=P_j,
H^2(E²P_j)=W_j⊕W_j,
H^4(E²P_j)=W(W_j),                                (3)
```

and no other cohomology. The two maps

```text
η_(E P_j), E(η_(P_j)) : E P_j → E²P_j
```

agree on H^0. On H^2 they are the two complementary inclusions of
W_j into W_j⊕W_j. Indeed E(η_(P_j)) includes the E P_j summand of
E(P_j⊕W_j[−2]), whereas naturality of η on the W_j[−2] summand
places its H² in E(W_j)[−2] through that module's unit.

## 2. The comparison maps are explicit

For the perfect triangular construction with coefficient functor Φ,
take both diagonal inputs to be V_i=F(P_i), and choose

```text
φ_i=F(η_(P_i)) : V_i → Φ(V_i).
```

Adjunction identifies its diagonal and off-diagonal groups with

```text
Hom_B(V_i,V_j[t]) = Hom_R(P_i,E P_j[t]),
K_ij^t = Hom_B(V_i,Φ(V_j)[t]) = Hom_R(P_i,E²P_j[t]).
```

Under these identifications the comparison is

```text
δ_ij^t(g,h) = η_(E P_j)[t] g − E(η_(P_j))[t] h.                (4)
```

For example, the adjoint of Φ(g)φ_i is η_(E P_j)[t] times
the adjoint of g; the adjoint of φ_j[t]h is E(η_(P_j))[t]
times the adjoint of h. This proves (4) without replacing the
functor action by a dimension count.

In degree zero, (4) is (g,h)↦g−h. It is onto and its kernel is
Hom_R(P_i,P_j). In degree two, the complementary inclusions in
(3) make (4) an isomorphism. In degree four its domain is zero
and its target is Hom_R(P_i,W(W_j)). All other diagonal and
off-diagonal cohomology degrees are zero.

The cone comparison of claim 75, or its bounded-coefficient
realization in claim 77, consequently gives

```text
Hom(Z_i,Z_j[t]) ≅ Hom_R(P_i,P_j)                  (t=0),
Hom(Z_i,Z_j[t]) ≅ Hom_R(P_i,W(W_j))               (t=5),
Hom(Z_i,Z_j[t]) = 0                              (t≠0,5).       (5)
```

The degree-zero identification respects composition. The direct sum
of the Z_i therefore has endomorphism algebra End_R(⊕P_i)≅R.
In particular every Z_i is a brick. Restricting a cone to its first
algebra corner recovers V_i, so the Z_i are pairwise nonisomorphic.

Put d=2m²−1. Each W_j has d projective summands counted with
multiplicity, and Hom_R(P_i,W(P_s)) has dimension d for every i,s.
It follows that

```text
dim Hom(Z_i,Z_j)=1,
dim Hom(Z_i,Z_j[5])=d².                           (6)
```

Thus all the original second-Ext directions have been cancelled,
but the double application W² survives one degree above K^4.
It is nonzero for every colour and every m≥2.

## 3. An ordinary finite-dimensional host

The functor Φ is represented by the bounded B-bimodule complex

```text
P=RHom_B(X,B) ⊗_R X.                              (7)
```

To justify (7), resolve X as a right B-module by its length-two
vertex-arrow-relation resolution, keeping its left R-action. Each
term is a direct sum of X_v⊗_k e_wB. Its dual over B is a
B–R-bimodule complex in degrees [0,2]. Ordinary tensor over R
with X computes derived tensor because X is left R-free. For a
bounded projective right B-complex Y, the evaluation identification

```text
Y⊗_B Hom_B(Q_X,B) ≅ Hom_B(Q_X,Y)
```

then identifies tensor with (7) with FGY, naturally in Y.

Section 1 of the bounded-coefficient realization note turns (7)
into an ordinary triangular host with 3+3·3=12 simples. Its
complexes Z_i are supported in [−5,0]. For m=16 this supplies
sixteen distinct perfect bricks over a twelve-simple ordinary
algebra, with Hom only in degrees 0 and 5; the latter dimension
is 511²=261121 on every ordered pair. More generally m can be
any power of two. This is a symbolic construction over fields
containing the specified primitive root, not a new QPA search.

### The smaller characteristic-17 specialization

For m=8, k=GF(17), q=2, the grade-two table shows that
RHom_B(X,B) has just one cohomology module, in degree two. Put

```text
H=Ext²_B(X,B),       F_0=H⊗_R X.
```

The same statement holds over every extension of GF(17). In the
derived category of B–R-bimodules,
RHom_B(X,B)≃H[−2], so Φ is tensor with F_0[−2]. Use the
ordinary algebra

```text
Γ_0=[[B,F_0],[0,B]].
```

Shift the second-corner input to V_i[2]; then its off-diagonal
Hom into V_j⊗ᴸ_B F_0 is exactly K_ij from section 2. The maps
φ_i become V_i[2]→V_i⊗ᴸ_B F_0. Their perfect cones have
support [−5,0], satisfy (5), and Γ_0 has six simples.

The grade table also gives an explicit size. Since
X=⊕_(i=0)^7 V_i and B=E_0⊕E_1⊕E_2,

```text
dim H   = 8(1688+344+56)=16704,
dim F_0 = 3 dim H=50112,
dim Γ_0 = 2·53+50112=50218.
```

The factor three is the left R-rank of X. Hence this is an
ordinary 50218-dimensional six-simple algebra with eight distinct
perfect bricks. All 64 ordered pairs have Hom dimensions 1 in
degree zero and 127²=16129 in degree five, and vanish otherwise.
No large-matrix QPA run is asserted: the coefficient and maps
are defined by the displayed adjunction, and their Hom calculation
is the proof in section 2, using the certified grade table only
for this shorter ordinary realization.

In fact these eight cones are ordinary modules. From (2) one gets

```text
V_i⊗ᴸ_B F_0 ≃ V_i[2] ⊕ F(W_i).
```

The shifted map φ_i identifies V_i[2] with its degree −2 summand.
The first-corner induced complex V_i⊗ᴸ_B eΓ_0 has cohomology (0,V_i) in
degree −2 and the ordinary induced module

```text
U_i = V_i⊗_B eΓ_0 = (V_i, V_i⊗_B F_0)
```

in degree zero. The map from J(V_i[2]) is an isomorphism on the
degree −2 cohomology. Its cone is therefore U_i, concentrated in
degree zero, and V_i⊗_B F_0≅F(W_i).

Each U_i has dimension vector

```text
(8,8,8,1016,1016,1016)
```

and total dimension 3072. Its displayed perfect resolution has
length at most five, and its nonzero fifth self-Ext makes the
projective dimension exactly five. Thus U=⊕_(i=0)^7 U_i is basic,
has eight summand types over six simples, and has finite projective
dimension. Its failure of the target is precisely

```text
dim Ext^5_Γ_0(U_i,U_j)=16129
```

for every ordered pair; all other positive degrees vanish.
Also gldim Γ_0=5: it is directed with six scalar vertex corners,
giving the upper bound five, while pd U_i=5 gives the lower bound.

## 4. What remains

This construction resolves the first cancellation-map problem:
the two unit maps have independent images on second Ext. It does
not resolve finite-pd Boundedness, because every Z_i has positive
self-Hom in degree five. A further construction must remove the
W² contribution while retaining the lower-degree cancellations
and enough distinct summands. Taking more colours alone does not
remove it; its dimension increases to (2m²−1)².

## Canonical implications

Claim 79 records the explicit adjunction construction and its exact
remaining fifth-degree Hom. The current attack now has a coupled
coefficient and verified comparison maps, rather than only dimension
requirements. The campaign remains active and unresolved.
