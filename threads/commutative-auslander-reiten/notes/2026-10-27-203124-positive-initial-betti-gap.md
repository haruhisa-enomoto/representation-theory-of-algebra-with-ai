# A regular-orthogonal coefficient module with an initial Betti gap

Date: 2026-10-27T20:31:24+09:00
Agent: /root/structural_route; augmented presentation proposed by /root.

Status: `proved/agent`, not independently audited or owner-checked. This is
a construction over Q(ξ), with ξ transcendental. It is not an ARC
counterexample. No rational value of ξ is asserted to satisfy the
all-degree conclusions below.

## 1. The explicit result

Let F=Q(ξ), and let

```
B = F[v,x,y,z]/(v²,z²,xy,vx+2xz,vy+yz,vx+y²,vy−x²).
```

Thus B has Hilbert series 1+4t+3t². Define

```
      [ v         −x       ξ y  ]
A₀ =  [−2y        v+3z      x   ],
      [−12x/7      y        v+5z]

Ψ = [vx,0,0],

C = coker A₀,
N = coker [A₀; Ψ] : B³ → B⁴.                 (1)
```

Matrices act on columns. Then:

* C has Hilbert series 3+9t and a linear minimal resolution with every
  free rank equal to three;
* Ext_B¹(C,B) is one-dimensional, and Ext_B^i(C,B)=0 for every i≥2;
* K=ΩC, normalized so that its top is in degree zero, is torsionless and
  regular-orthogonal, and K* has three linear minimal generators and one
  additional quadratic minimal generator;
* N is projective-free, Ext_B^i(N,B)=0 for every i>0, and its Betti
  sequence is (4,3,3,3,…);
* N has dimension 20 and radical layers (4,13,3). With the first three
  free generators in degree zero and the fourth in degree −1, its graded
  Hilbert series is t⁻¹+7+12t.

In particular the initial Betti gap in the campaign's existing
approximation criterion can be positive. This refutes the stronger
possibility that every projective-free regular-orthogonal module over this
coefficient algebra must have two radical layers. It does not contradict
the short-ring ARC theorem.

The result also holds after embedding F into any extension field. For
example one may fix a transcendental complex value of ξ and obtain a
20-dimensional module over the corresponding complex coefficient algebra.

## 2. Inputs and constructing provenance

The ring, the initial-gap interface, and the linear syzygy chart are
imported from the following canonical notes without a new audit:

* [the initial-gap criterion](2026-10-27-193343-initial-betti-gap-and-quadratic-dual-generators.md);
* [the linear syzygy chart](2026-10-27-200203-central-coefficient-matrix-charts.md).

The new ingredients here are the rank-three cyclic invariant family, the
Laurent expansion proving its all-degree behavior, and the resulting
module (1). Root proposed the particular quadratic row Ψ after receiving
the rank-three construction; the proof that it gives the required
universal extension is included in Section 8. Root pursued a complementary
parameter asymptotic during construction; the proof below uses the
ξ→∞ expansion developed by `structural_route`.

Write p₀=vx, q₀=vy and r₀=vz for a basis of B₂. The multiplication table
needed below is

```
vx=p₀, vy=q₀, vz=r₀, x²=q₀, y²=−p₀,
xz=−p₀/2, yz=−q₀,
v²=z²=xy=0.
```

Products of total degree three vanish. The scalar symbols p,q,r used
below are invariants of coefficient matrices and are unrelated to
p₀,q₀,r₀.

## 3. A cyclic invariant family of linear matrices

For indices modulo three, let

```
X e_i = x_i e_(i−1),
Y e_i = y_i e_(i+1),
Z e_i = z_i e_i,
A = vI+xX+yY+zZ.
```

Set

```
u_i=1−z_i/2,  v_i=1−z_i,
w_i=1+z_i/2,  h_i=1+z_i,
D_i=u_(i−1)v_(i+1)+x_(i−1)y_(i+1).
```

The linear syzygy chart splits into three two-by-two blocks. If every
D_i is nonzero, its next matrix is again cyclic, with

```
x_i' = (−w_i x_i v_(i+1)−h_i y_i y_(i+1))/D_i,
y_i' = ( w_i x_i x_(i−1)−u_(i−1)h_i y_i)/D_i,
z_i' = −z_i.                                      (2)
```

These formulas follow by applying the chart in the cited note to the
i-th column: its two unknown coefficients solve

```
[u_(i−1)  −y_(i+1)] [x_i'] = [−w_i x_i].
[x_(i−1)   v_(i+1)] [y_i']   [−h_i y_i]
```

Thus AA'=0. If all successive D_i remain nonzero, the resulting complex
is exact with constant free rank three: each matrix has image dimension
12, and each consecutive product is zero. The coefficient vI makes the
maps minimal and their degree-zero columns independent.

The initial parameters for (1) are

```
z=(0,3,5),
x=(−12/7,−1,1),
y=(−2,1,ξ).                                      (3)
```

At an even step z=(0,3,5); at an odd step z=(0,−3,−5).

## 4. Four scalar invariants

Introduce

```
p=x₂y₁,   q=x₃y₂,   r=x₁y₃,   l=x₁x₂x₃.
```

All are initially nonzero. The product y₁y₂y₃ is pqr/l. Define

```
D₁=u₃v₂+q,  D₂=u₁v₃+r,  D₃=u₂v₁+p,

α₁=(−w₁v₂−h₁pq/l)/D₁,
α₂=(−w₂v₃−h₂qr/l)/D₂,
α₃=(−w₃v₁−h₃pr/l)/D₃,

β₁=(w₁l/p−u₃h₁)/D₁,
β₂=(w₂l/q−u₁h₂)/D₂,
β₃=(w₃l/r−u₂h₃)/D₃.
```

Equation (2) is x_i'=x_iα_i and y_i'=y_iβ_i. Consequently

```
p'=pα₂β₁,
q'=qα₃β₂,
r'=rα₁β₃,
l'=lα₁α₂α₃.                                    (4)
```

The initial invariants are

```
p=2, q=1, r=−12ξ/7, l=12/7.
```

We work in Laurent series at ξ=∞. In particular r initially has a simple
pole. Every use of O(r⁻²) below refers to this valuation; at later even
steps r is another rational function with a simple pole.

## 5. The two-step expansion

Put c=12/7. Suppose an even step has

```
p=2+P/r+O(r⁻²),
l=cq+L/r+O(r⁻²),
q=q_*+O(r⁻¹),
```

with q_* a nonzero rational number. In formulas for the leading
coefficients below write q for q_*.

One substitution in (4) gives the following odd-step leading terms:

```
p_odd=−(4q+7)/(q+3)+O(r⁻¹),
q_odd=−4/3+O(r⁻¹),
r_odd=(5/[3(q+3)])r+O(1),
l_odd=(140/[9(q+3)])r+O(1).                    (5)
```

After the second substitution, write the new even quantities in the
same normalized form, with coefficients q_new,P_new,L_new and r_new.
Then

```
q_new=(2q−14)/(1−3q),
r_new=−80r/[19(3q−1)]+O(1),

P_new=4(490L−420Pq+3312q²+7251q)
       /[361q(3q−1)],

L_new=(4/49)q_new P_new.                       (6)
```

These are identities for the first two Laurent coefficients of the
rational functions (4). They can be verified by ordinary substitution
and retaining those coefficients. An exact standalone symbolic check of
all the identities (5)–(6), together with the scalar closed-form
identities below, is preserved as `experiments/commutative-auslander-reiten/initial_gap_parameter_identities.py`. It performs
only rational-parameter algebra, not algebra or module operations.

There is no missing first-order coefficient of q in (6). One can use the
actual q as the expansion coordinate in `l=cq+L/r+O(r⁻²)`. Alternatively,
on writing q=q_*+Q/r, Q cancels from P_new and from the coefficient of
`l_new−c q_new`; their leading terms are respectively constant and c times
the new q leading term.

At the initial step P=L=0. Thus (6) proves inductively that

```
L_k=(4/49)q_kP_k,
P_(k+1)=(−1520P_k+13248q_k+29004)
         /[361(3q_k−1)].                      (7)
```

The leading q recurrence has the explicit solution

```
a_k=−7·8^k+20(−5)^k,
b_k= 3·8^k+10(−5)^k,
q_k=a_k/b_k.                                  (8)
```

In particular b_k is nonzero, and q_k never takes any of the values

```
0, −3, 1/3, −2, −7/4.
```

For example these equalities would respectively require

```
7·8^k=20(−5)^k,
8^k=−25(−5)^k,
24·8^k=50(−5)^k,
8^k=40(−5)^k,
7·8^k=150(−5)^k.
```

They are impossible by signs or comparison of the powers of two. The
same argument proves b_k≠0. These elementary exclusions also show that
all leading terms in (5) and (6) used in the induction are nonzero.

It follows in particular that every original chart denominator is
nonzero. At even steps their leading terms are

```
D₁=q_k+3,  D₂=r,  D₃=3/2;
```

at odd steps they are

```
D₁=38/3,  D₂=r_odd,
D₃=(1−3q_k)/[2(q_k+3)].                      (9)
```

Here the entries involving r have a simple pole and nonzero leading
coefficient. Moreover p,q,r,l remain nonzero at both parities, so the
invariant formulas never divide by an identically zero function. This
completes the induction proving that (2) defines an exact original
resolution in every degree.

## 6. The first defect does not recur

We first show P_k≠0 for every k≥1. Set W_k=b_kP_k. Using
`3a_k−b_k=−b_(k+1)`, equations (7)–(8) become

```
W_(k+1)=(80/19)W_k
         +(5724/361)8^k−(555000/361)(−5)^k,
W₀=0.
```

The solution is

```
W_k=(159/38)8^k+(22200/133)(−5)^k
      −(45513/266)(80/19)^k.                  (10)
```

This follows either by substitution or by summing the three geometric
progressions. For k≥1, multiply (10) by 266·19^k. The result is

```
1113·152^k+44400·(−95)^k−45513·80^k.
```

Modulo 19 the first two terms vanish and the third is
`−8·4^k`, which is nonzero. Thus W_k and P_k are nonzero for every k≥1.

We next translate this into transposed ranks. A functional annihilating
the image of the transposed degree-one multiplication map is represented
by vectors P,Q,R. As in the preceding chart note, its equations are

```
XP+YQ+ZR=0,
(I−Z/2)P+XQ=0,
−YP+(I−Z)Q=0,
R−XP/2−YQ=0.
```

Eliminate R. In the cyclic pattern these split into three three-by-two
systems, with unknowns P_j,Q_(j+1):

```
u_j P_j+x_(j+1)Q_(j+1)=0,
−y_j P_j+v_(j+1)Q_(j+1)=0,
w_(j−1)x_jP_j+h_(j−1)y_(j+1)Q_(j+1)=0.       (11)
```

The determinants of the first two rows are

```
E₁=u₁v₂+p,
E₂=u₂v₃+q,
E₃=u₃v₁+r.
```

At every odd step, their leading terms are respectively

```
5/(q_k+3), 41/3, r_odd,
```

so all three systems have zero kernel. At an even step 2k the second
determinant has leading term 2+q_k and the third has a simple pole.
For k≥1 the first determinant is

```
E₁=p−2=P_k/r+O(r⁻²),
```

which is nonzero by (10). Hence every transposed map after A₀ is
surjective from B₁³ onto B₂³.

At the initial step the first system in (11) has a one-dimensional
kernel, with P₁=Q₂=1; its third equation vanishes because

```
(7/2)(−12/7)+6=0.
```

The other two systems have zero kernel: their first determinants are
3 and `−3/2−12ξ/7`. Thus the initial transposed map has cokernel
dimension exactly one. In the full functional notation this cokernel is
detected by

```
P=e₁, Q=e₂, R=e₃/7.                           (12)
```

This establishes the original and dual behavior in every degree. In
particular it disproves the proposed universal propagation assertion:
the first transposed defect need not force failure of any subsequent
original rank.

## 7. The regular Ext groups of C

The resolution furnished by (2) has the form

```
… → B³(−3) → B³(−2) → B³(−1) --A₀→ B³ → C →0.
```

All matrices have coefficient vI, so their transposes are injective on
degree-zero vectors. For i≥1, the transposed A_i is also surjective from
B₁³ to B₂³, by Section 6. These statements give exactness of the dual
complex after its first cohomology in each internal degree: the possible
kernel in a degree-one piece has dimension 12−9=3 and equals the
preceding degree-zero image, while the next degree-two quotient is zero.

At the first position, the only remaining cohomology is the
one-dimensional cokernel of the initial transposed map B₁³→B₂³.
Consequently

```
Ext_B¹(C,B)≅F, concentrated in internal degree one,
Ext_B^i(C,B)=0 for all i≥2.                   (13)
```

By dimension shifting, K=ΩC is regular-orthogonal. It is torsionless
because it embeds in B³. Normalizing its top into degree zero gives
Hilbert series 3+9t. The canonical initial-gap criterion then identifies
its extra quadratic dual-generator count with (13), so d(K)=1.

## 8. The explicit universal extension N

The row Ψ in (1) has entries in the socle. It therefore annihilates A₁,
since A₁ has linear entries. Exactness of the original resolution shows
that Ψ descends to a B-linear map

```
ψ: K=im A₀ → B.
```

Its class in the cokernel

```
Hom_B(B³,B) → Hom_B(K,B)
```

is nonzero: pairing the row (vx,0,0) with the functional (12) gives one.
It therefore spans Ext_B¹(C,B).

The image of the augmented matrix [A₀;Ψ] is the graph of ψ. Thus (1)
fits into an exact sequence

```
0 → B → N → C → 0.                           (14)
```

The connecting map `Hom_B(B,B)→Ext_B¹(C,B)` sends one to this nonzero
class and is onto. Together with (13), the long exact Ext sequence of
(14) proves

```
Ext_B^i(N,B)=0 for every i>0.
```

There is no free direct summand. Indeed a map N→B is represented on the
free cover by a row (c₁,c₂,c₃,d) satisfying

```
(c₁,c₂,c₃)A₀+dΨ=0.
```

Its degree-one part and the coefficient vI force all constant
coefficients of c₁,c₂,c₃ to vanish. If d were a unit, Ψ would lie in the
image of Hom_B(B³,B)→Hom_B(K,B), contrary to the nonzero class just
proved. Hence every entry of every such row lies in the maximal ideal;
no map N→B is onto. Over the local ring B, this proves projective-freeness.

The graph has dimension 12. Therefore N has dimension 32−12=20. Its
minimal free cover has rank four, its first syzygy is K, and all later
ranks are three. Its radical has dimension 28−12=16. The intersection of
the graph with the socle of B⁴ is its nine-dimensional radical, because
the degree-one columns of A₀ are independent. Thus rad²N has dimension
12−9=3, giving radical layers (4,13,3).

For the grading in Section 1, the source generators have degree one and
the fourth target generator has degree −1, so the augmented map is
homogeneous. Its image has Hilbert series 3t+9t². Hence

```
H_N(t)=(3+t⁻¹)(1+4t+3t²)−(3t+9t²)
      =t⁻¹+7+12t.
```

## 9. Exact symbolic support

The complete proof is the rational recurrence and Laurent argument above.
The [scalar-identity record](../../../results/commutative-auslander-reiten/initial-gap-parameter-identities.md)
preserves the exact experiment, its versioned backend, and regeneration
command. It checks the eleven rational identities (5)–(7), the constants
in (10), and a negative control obtained by changing the P recurrence
by one. The output is stored at
`data/commutative-auslander-reiten/initial-gap-parameter-identities.json`.

This calculation concerns scalar rational functions, not algebra or
module operations. Its all-degree consequence is proved in Sections 5–8.
No rational specialization of ξ is certified in all degrees. Finite
rational diagnostics motivated this construction but are not used as
evidence for its all-degree conclusions.

## Canonical implications

The positive quadratic dual-generator defect is now realized over
Q(ξ), and hence over any field containing an embedded copy of Q(ξ).
It supplies a projective-free regular-orthogonal module with three
radical layers, beyond the two-layer inputs and their zero-defect
closures. Existence over Q itself is not asserted by this construction.
The new task is to exploit N in a further coupling while controlling
self-Ext. No ARC counterexample has been constructed.
