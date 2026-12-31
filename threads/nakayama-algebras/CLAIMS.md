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

### 5. Finite global dimension on a cycle

Status: proved/agent

Statement: Over every field the number of split cyclic Nakayama
series on a numbered n-cycle with finite global dimension is
aₙ=4ⁿ/2−binom(2n,n). With exactly l simples of projective dimension
one it is Σₕ (4ʰ−binom(2h,h)) binom(n,2h) binom(n−2h,l−h), for
1≤h≤min(l,n−l). The number of isomorphism classes is
Σ_{d|n} φ(n/d) a_d / n.

Evidence: [Circular words, pruning and cut subtraction](notes/2026-12-31-201247-counting-cyclic-nakayama-algebras-of-finite-global-dimension.md) · [Coefficient checks](../../results/nakayama-algebras/cyclic-counts.md)

Dependencies: none.

### 6. Auslander-regular cyclic Nakayama enumeration

Status: proved/agent

Statement: Put B=y/(1−x+y−B(xy,y(1+x))) and let A(0,y)=0,
A(x,y)=A(xy,y(1+x))+log((1−x)B/y). For basic split cyclic Nakayama
algebras the Auslander-regular labelled count at n vertices is
bₙ=n[zⁿ]A(z,z), with x marking simples of projective dimension one
and y the remaining simples. Rotation classes are counted by
Σ_{d|n} φ(n/d) b_d / n.

Evidence: [Auslander condition and the two insertion series](notes/2026-12-31-201247-counting-cyclic-nakayama-algebras-of-finite-global-dimension.md) · [Coefficient checks](../../results/nakayama-algebras/cyclic-counts.md)

Dependencies: 5, linear-nakayama-enumeration:1, Shen arXiv:2607.17497v2 as located in the proof.

### 7. Little finitistic dimension of the stable Auslander algebra

Status: proved/agent

Statement: In Claim 3, findim B=findim Bᵒᵖ. For infinite gl.dim A,
put f=findim A and let r≥2 be the number of components on the
integer cover with arrows i→i+cᵢ for the projective lengths cᵢ.
The common value is 3f for even f, 3f+1 for odd f and r=2, and
3f+2 for odd f and r≥3. It exceeds fG(B) by one exactly in the
last case. In particular coKupisch [4,4,4,3] gives five on both sides.

Evidence: [Last projective summands and a sharp interval sequence](notes/2026-12-31-201709-little-finitistic-dimension-of-stable-auslander-algebras.md)

Dependencies: 2, 3, 4, 5, height and opposite formulas of arXiv:2611.14057v1 as located in the proof.

### 8. Higher shod classification on a line

Status: proved/agent

Statement: For split linear Nakayama algebras over any field, both
(n,m)-shod and strong (n,m)-shod admit forbidden configurations on
the Kupisch series for all n,m≥0, decidable in linear time using the
descendant heights in two rooted trees. For each positive pair other
than (1,1), neither class is closed under classical pattern containment
in the Krattenthaler correspondence of arXiv:2403.11359v1.

Evidence: [The marked vertices and the adjacent swap](notes/2026-12-31-202356-a-forbidden-configuration-for-every-higher-shod-pair.md)

Dependencies: none.

### 9. Piecewise heredity with arbitrary linear relations

Status: proved/agent

Statement: A split linear Nakayama algebra on n vertices is piecewise
hereditary iff the Euler matrix in reverse projective order lies in
the signed braid orbit of the projective matrix of an oriented tree
or a three-arm canonical algebra on n vertices. This depends only on
the Kupisch series. Membership is decidable by interleaving integer
mutation with a finite-field path search. A successful word gives
a tilting realization over ℤ compatible with every base change.

Evidence: [Orbit criterion, integral realization and decision algorithm](notes/2026-12-31-203404-an-integer-mutation-criterion-for-piecewise-hereditary-linear-nakayama-algebras.md)

Dependencies: Chen–Ringel's path criterion, Happel's classification, canonical tilting, derived Hochschild invariance and braid transitivity as located in the proof.

### 10. Fixed-window Brauer–Thrall and a finite-type bound

Status: proved/agent

Statement: For a finite-dimensional algebra A over an algebraically
closed field, if D^[1−m,0](mod A) has infinitely many indecomposable
isomorphism classes, infinitely many have one tuple of cohomology
dimensions. For representation-finite A even their cohomology
modules can be fixed. An explicit bound in dim A and m suffices
to test finite type by counting bounded complexes of projectives.

Evidence: [Subfunctors, cardinal bounds and approximation tree](notes/2026-12-31-203903-deciding-finite-type-of-windows-for-arbitrary-nakayama-relations.md)

Dependencies: brauer-thrall-ii-simpler-proof:9, 15 (subfunctor argument), 17, 19.

### 11. Threshold for finite extended module categories

Status: proved/agent

Statement: For a split basic connected Nakayama algebra of arbitrary
relations, the last m of finite type in Claim 10 is computable from
the Kupisch series for all fields, with a common value outside an
effectively finite set of positive characteristics. It is infinite
on the line iff Claim 9 holds with positive definite symmetrized
Euler form. On a cycle it is infinite iff the defining ideal is
generated by paths of length two.

Evidence: [Transfer and the all-windows criterion](notes/2026-12-31-203903-deciding-finite-type-of-windows-for-arbitrary-nakayama-relations.md#all-fields-and-all-window-sizes-for-split-nakayama-algebras)

Dependencies: 9, 10 and Vossieck's classification as located in the note.

### 12. Rank, defect and global dimension

Status: proved/agent

Statement: Let B_d count connected lines, A_d count numbered cycles
with weight 1/n, both of global dimension ≤d, with x marking defect
and y the remaining vertices. For all split Nakayama algebras put
(X,Y,w)=(xy/(1−x)²,y/(1−x)²,1−x), and for the Auslander-regular
subclass put (X,Y,w)=(xy,y(1+x),1). Then B₀=y, B₁=y/(1−x), A₀=A₁=0
and for d≥2

    B_d=y/(1−x+y−w B_{d−2}(X,Y)),
    A_d=A_{d−2}(X,Y)+log((1−x)B_d/y).

In rank n the labelled cyclic counts at global dimension two are
2ⁿ−2 and the n-th Lucas number minus one respectively.

Evidence: [Surviving cuts and the capped recurrence](notes/2026-12-31-204331-joint-counts-by-rank-defect-and-global-dimension.md) · [Coefficient checks](../../results/nakayama-algebras/joint-counts.md)

Dependencies: 5, 6.
