# Durable claims: Nakayama algebras

### 1. Global dimension is equidistributed with Dyck-path height

Status: proved/literature

Statement: Fix an algebraically closed field `k` and an integer `n >= 1`.
Let `A` range over isomorphism classes of connected basic linear Nakayama
`k`-algebras with `n` simple modules, and let `D` range over Dyck paths of
semilength `n-1`. Then

```text
sum_A q^(gldim A) = sum_D q^(height D).
```

Evidence:

- Klász–Marczinzik–Mellit–Rubey–Stump, *On the global dimension of Nakayama
  algebras*, [arXiv:2503.18415v1](https://arxiv.org/abs/2503.18415v1),
  `source/arxiv-source.tex`, lines 144–148 and 191–203,
  theorem labelled `thm:equidistributed`.
- [Initial source check](notes/2026-09-13-205605-recent-trends-and-questions.md#checked-prerequisite).

Dependencies: none.

### 2. Three-distance formula for stable Auslander projectives

Status: proved/literature

Statement: Let A=kQ/I be a connected, split, nonsemisimple Nakayama algebra
over any field, X a basic additive generator of right mod A, and
B=End_stable,A(X). For an indecomposable nonprojective right module M put
Pbar_M=Hom_stable,A(X,M), a right projective B-module. Set
a=id_A Omega(M), b=id_A P(M), c=id_A M and d=min(a,b,c). If d is finite,
id_B Pbar_M is 3d-1 when a=d, 3d when b=d<a, and 3d+1 otherwise.
If all three dimensions are infinite, id_B Pbar_M is infinite. Every
finite value is even. For M=e_iA/e_iJ^k, 1<=k<c_i, extend the projective
lengths c_i and injective lengths d_i periodically to Z and use the forest
with arrows j→j-d_j. Then a,b,c are respectively one less than the
distances between (i+k-1,i+c_i-1), (i-1,i+c_i-1), and (i-1,i+k-1);
distance between components is infinite.

Evidence:
- Giatagantzidis–Hartung–Jain–Marczinzik–Rubey–Schmitz,
  [arXiv:2611.14057v1](https://arxiv.org/abs/2611.14057v1),
  `source/main.tex`, lines 945–1047 and 1075–1122,
  `three:distance:formula` and `prop:even`.
- [Proof audit and corrections](notes/2026-11-11-230937-stable-auslander-gorenstein-paper-audit.md#homological-input-and-the-first-zero).

Dependencies: none.

### 3. Gorenstein symmetry and dimension classification for stable Auslander algebras

Status: proved/literature

Statement: Let A=kQ/I be a connected, split, nonsemisimple Nakayama algebra
over any field and B its stable Auslander algebra of right modules.
Let F be the forest on Z with arrows i→i-d_i, where d_i are the periodically
extended injective lengths of A. A floor consists of vertices meeting a
common ancestor after equally many steps; each floor contains one vertex
on its component's doubly infinite spine. A left vertex is smaller than
that spine vertex on its floor. Then id(B_B)=id(_B B), and this common
value is infinite exactly when F has at least three components and a left
vertex. Write fG(R) for the supremum of finite injective dimensions of
nonzero finitely generated projective right R-modules, with value infinity
if none exist. Then fG(B)=fG(B^op)<infinity. If gldim A=infinity and
f=findim A, fG(B)=3f for even f and fG(B)=3f+1 for odd f; whenever B has
finite self-injective dimension, that dimension equals fG(B).
If A is Iwanaga–Gorenstein, so is B, and if also gldim A=infinity then
id(B_B)=3 id(A_A).

Evidence:
- Giatagantzidis–Hartung–Jain–Marczinzik–Rubey–Schmitz,
  [arXiv:2611.14057v1](https://arxiv.org/abs/2611.14057v1),
  `source/main.tex`, lines 1328–1431, 1706–1812 and 1855–1900;
  `cor:finGordim&findim`, `prop:iwanaga-gorenstein`,
  `theo:three:components:left:vertex`, `proposition:Gorenstein:symmetry`
  and `fingordim.symmetry`.
- [Audit, scope and proof completions](notes/2026-11-11-230937-stable-auslander-gorenstein-paper-audit.md).

Dependencies: 2.

### 4. Simple modules attain the finitistic Gorenstein dimension

Status: proved/literature

Statement: Let A=kQ/I be a connected, split, nonsemisimple Nakayama algebra
over any field, X a basic additive generator of right mod A, and
B=End_stable,A(X). Every Pbar_S=Hom_stable,A(X,S), for S a simple
nonprojective right A-module, has finite injective dimension, and
fG(B)=max_S id_B Pbar_S, with fG as in claim 3. If g=gldim A is finite,
then gldim B=fG(B)<=min(3g-1,6 ceil(g/2)-2). The simple-attainment
statement need not hold for general representation-finite A.

Evidence:
- Giatagantzidis–Hartung–Jain–Marczinzik–Rubey–Schmitz,
  [arXiv:2611.14057v1](https://arxiv.org/abs/2611.14057v1),
  `source/main.tex`, lines 1256–1286, 1328–1395 and 1480–1689,
  `prop:finite:height`, `prop:infinite:height`, `thm:idim-simple-finite`
  and `theorem:simples`; limitation at `not.at.simples`, lines 1911–1975.
- [Audit](notes/2026-11-11-230937-stable-auslander-gorenstein-paper-audit.md)
  and [rational A4 verification](../../results/nakayama-algebras/audit-2611-14057-a4.md).

Dependencies: 2, 3.
