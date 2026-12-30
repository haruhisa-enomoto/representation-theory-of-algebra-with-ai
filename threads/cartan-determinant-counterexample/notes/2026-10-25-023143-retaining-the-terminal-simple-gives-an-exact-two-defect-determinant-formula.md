# Retaining the terminal simple gives a new negative-unit equation

Date: 2026-10-25T02:31:43+09:00
Agent: /root
Status: proved/agent over Q, not independently audited or owner-checked.
The ordinary source, coupled tower, evaluator Hom matrix and basicness
are constructing inputs from the preceding checkpoint. The new Hom
border below is derived directly. Only its scalar Schur calculation is
computed; there is no algebra/module computation.

## 1. The precise current source

Use the full-cut-domain source of
`2026-10-25-020607-the-full-cut-domain-removes-the-extra-socle-and-retains-the-negative-unit.md`, with the distinct target T_w and
the tower pushout W_m, for any positive integer m. In particular

```text
d=dim T=318351,       s=dim fT=297,
Q_A=P0+P2^2 -> A=J_f+kc+kd,
L=ker(Q_A->A)=R0+X+J_(1-f),
V=P0+T_z+P2 -> A_C=A/k(fy)_2,       ker=L,
P_W=P0+P2^(m+2),       U=P_W+T_w,
q:U->W_m,       q|T_w=0,       K=ker q,
B=R semidirect Hom_Q(A_C,K),
E=U(first)+V(second),       (u,v)theta=(theta pi(v),0).
```

The source inputs give the actual image, annihilator and quotient

```text
EM=K(first),       ann_M E=U(first)+L(second),
E/EM=W_m(first)+V(second).
```

Let S2 be the old ordinary simple at vertex two, inflated to B. The new
generator is G+=R+Z+E+S2. The original generator R+Z+E is already basic.
The one-dimensional S2 is a brick and is distinct from the three old
projectives, Z and the noninflated E. Thus G+ is basic with six summands.

## 2. The complete new Hom border

Projective evaluation gives

```text
Hom((P0,P1,P2),S2)=(0,0,1)^tr.
```

The vertex-two socle of each old projective is its coefficient row T.
For P0 the directed terminal basis acts on the coefficient ideal by
1,x,f,h; these are linearly independent. For P1 the corresponding
actions are 1,f,h and are independent. For P2 the directed top acts
by the identity. Hence no nonzero directed combination is in that
socle. Consequently

```text
Hom(S2,(P0,P1,P2))=(d,d,d).
```

Since a' is the identity on Z, any map Z->S2 is zero. The terminal
socle inclusion gives Hom(S2,Z)=Q. Also End(S2)=Q.

Every map E->S2 factors through the displayed inflated quotient. The
minimal ordinary covers of W_m and V have respectively m+2 and two
P2 tops. Therefore

```text
dim Hom_B(E,S2)=m+4.
```

For incoming maps use the actual annihilator U+L. The projective part
P_W of U has m+3 indecomposable projective summands, each with a
d-dimensional vertex-two socle. The cut T_w has socle of dimension
d-1 at that vertex: its coefficient row loses exactly the line kw;
its directed top is not in the socle, since its action on the uncut
coefficient position (2,1) is still the identity. Thus

```text
dim Hom_R(S2,U)=(m+4)d-1.
```

In L=R0+X+J_(1-f), the three vertex-two socle dimensions are d,d,d-s.
The R0 statement follows from the same independent terminal actions
as for P0. Both coefficient-row summands are annihilated by the
coefficient ideal and have no outgoing directed arrow. Hence

```text
dim Hom_R(S2,L)=3d-s,
dim Hom_B(S2,E)=(m+7)d-s-1.
```

In old-generator order (P0,P1,P2,Z,E), the exact border is therefore

```text
column into S2 = (0,0,1,0,m+4)^tr,
row from S2   = (d,d,d,1,(m+7)d-s-1),
End(S2)       = 1.
```

All terms count actual maps. No nonbasic aggregate object is used.

## 3. Determinant and the chosen tower length

The supplied old-projective block is

```text
C_R=[[d+1,d,d-1],[d+2,d+1,d],[d+4,d+3,d+1]],
det C_R=-1.
```

Appending the border above to the supplied full-cut evaluator matrix
and eliminating C_R gives, in remaining order (Z,E,S2),

```text
[[0,          1,            0],
 [m+4-2d,     2m-2s+4,      1],
 [1-d,       -s-1,          1]].
```

Its determinant is d-m-3. Consequently the actual basic Cartan
determinant of End_B(G+) is

```text
m+3-d.
```

Choose m=d-4=318347, a positive integer. Then the displayed determinant
is exactly -1. This is a change in the coupling multiplicity prescribed
by an exact determinant equation, rather than a parameter search.
The tower and all source maps are already constructed for every positive
m; their Hom formulas therefore apply at this value.

## 4. The removed map and the remaining obligation

The preceding reverse-row map W_m->A->X sends c to the coefficient
unit, d and J_f to zero. It factors through the actual terminal quotient
A->S2 selecting the c head, followed by S2->X sending its generator to
1 in X2. After the specified inclusion X->L, this gives a factorization
E->S2->E in the new generator. The earlier loop functional is therefore
not an obstruction for this new source.

This factorization alone proves neither that all evaluator loops vanish
nor that global dimension is finite. Those are separate tasks for the
full enlarged generator. In particular the infinite-global-dimension
verdict on End_B(R+Z+E) is not transferred to End_B(G+).

The subsequent constructing proof
`2026-10-25-023143-retaining-the-terminal-simple-removes-all-evaluator-loops.md` proves that
every evaluator radical endomorphism factors through R+S2. The old
projective vertices also have no loops: their diagonal radical
coefficient rows factor as J00=a J10, J11=a' J21, and J22=J21 a',
using the identity left a,a' and right a' actions. These are products
through different old vertices. Finally Z and S2 are bricks. Thus
the entire new basic algebra has a loopless Gabriel quiver.

Nevertheless `2026-10-25-023143-the-loopless-negative-unit-tower-retains-an-actual-cut-target-return.md`
constructs an actual return through H(rad P1) and H(T_w), for
H=Hom_B(G+,-), proving infinite global dimension for every positive
m in this family. That is a new full-generator resolution argument,
independent of the old loop obstruction.

## 5. The terminal-simple formula for an arbitrary first quotient

There is a useful extension of the preceding determinant formula.
Use the arbitrary-W construction of
`2026-10-25-020607-the-two-cut-targets-and-two-domains-have-one-exact-schur-formula.md`, fixing N=T_w and D=A_C.
Thus W is any nonzero finite R-module without an ordinary projective
direct summand, and P_W is its projective cover. Define

```text
beta(W)=h(W,Z)-Hom(W,R) C_R^(-1)(0,1,1)^tr,
gamma(W)=h(W,S2)-Hom(W,R) C_R^(-1)(0,0,1)^tr.
```

Here h denotes the dimension of Hom, and Hom(W,R) is the source-row
vector of dimensions with targets P0,P1,P2. The same localness and
basicness theorem applies to E, so adjoining S2 again gives a basic
six-object generator.

The old-R Schur complement, in order (Z,E,S2), is

```text
[[0,          1,          0],
 [beta(W)+1,  eta,        gamma(W)],
 [1-d,        -s-1,       1]].
```

To see the new outgoing entry, maps E->S2 factor through W+V.
The contribution of V is gamma(V)=0: h(V,S2)=2 and
Hom(V,R)=(1,0,2) C_R-(1,1,1), while
(1,1,1) C_R^(-1)=(-1,1,0). The incoming entry is independent of
the projective-cover multiplicities. If p is their total number,
then h(S2,P_W)=pd, h(S2,T_w)=d-1 and h(S2,L)=3d-s.
Consequently h(S2,E)=(p+4)d-s-1. Each old projective has
dim(Pj)_1-dim(Pj)_0=1, while the differences for T_w and L are
1 and 3. Thus old-R elimination subtracts
d[dim(ann E)_1-dim(ann E)_0]=d(p+4), leaving -s-1.
The other entries follow from the supplied beta formula and the
fixed ordinary border of Z and S2.

Multiplying the determinant of this Schur matrix by det C_R=-1
therefore gives the exact identity

```text
det C(End_B(R+Z+E+S2))=beta(W)+1+(d-1)gamma(W).
```

For the constructed W_m, gamma(W_m)=1 and
beta(W_m)=3-2d+m, recovering m+3-d. This general formula asserts
neither looplessness nor finite global dimension for arbitrary W.
The return theorem above retains the specified W_m and its actual
approximations; it is not an arbitrary-W exclusion.

## Canonical implications

Claim 120 acquires the displayed exact retained-S2 formula for
N=T_w,D=A_C. The explicit tower realizes determinant -1 and has
no loops after the adjunction, but the separately constructed
relative return excludes that tower family. No counterexample is
certified.

Source provenance: frozen scratch SHA256 `025c8b1ec1f79dd3c9e0200617339754a5f1f7a816319ab3e1e7e386cda3c2e9` before date, link, and record normalization.
