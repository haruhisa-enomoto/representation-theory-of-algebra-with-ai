# Signed finite resolutions forced by a terminal homological functor

Date: 2027-01-01T03:01:16+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. A necessary condition over arbitrary algebras

Use finite-dimensional algebras over a field k. The singularity
categories T_A,T_B use finite **right** modules. Write S=A/rad A.
Assume that

* F:T_A→T_B is an ordinary k-linear triangle functor with thickly
  generating image, and
* B has infinite little **left** finitistic dimension.

No representation dimension or Loewy length hypothesis is made.

For each m≥1 choose a finite right A-module G containing A, DA
and ΩⁱS for 0≤i≤m+1 in add G. One can prescribe additional
summands of G arbitrarily. The following data then exist for
0≤n≤m+1.

* Finite right modules Z_n,M_n with Z₀=M₀=M₁=0, and M_n in
  add G without injective summands.
* Finite injectives I_n for 0≤n≤m, with I₀ nonzero. There are
  exact sequences

      0 → Z_{n+1} → I_n ⊕ M_n ⊕ M_{n+1} → Z_n → 0.                    (1)

* At Z=Z_{m+1}, M=M_{m+1} one has

      |Ext^m_A(S,Z)| − |Ext^m_A(S,M)| = |Hom_A(S,I₀)| > 0,
      |Ext^{m+1}_A(S,Z)| = |Ext^{m+1}_A(S,M)|.                        (2)

  Here |−| means k-dimension.
* For every prescribed finite list of indecomposables X one
  can arrange simultaneously that

      multiplicity of X in Z_n ≥ multiplicity of X in M_n             (3)

  for every n. For this assertion include X and the middle and
  final terms of its almost split sequence starting at X in
  add G, skipping the sequence when X is injective.

There is a stronger version for arbitrary fixed Ext tests in
§4. The modules in the two positions of each difference are
actual finite modules and fit together by (1). The negative
terms are the remaining obstruction. For example if every
indecomposable of infinite injective dimension in add G has
its almost split sequence starting there entirely in add G,
then (2)–(3) imply little left finitistic dimension of A is
at least m whenever it is not already larger. Indeed cancel
common summands of Z and M. The remaining negative summands
have finite injective dimension. If the little left dimension
were less than m, these summands would contribute zero to
both tests in (2). The remaining positive module would have
injective dimension m, a contradiction by k-duality.

In general if the little left dimension of A is <m, then for
**every** such G there must be an indecomposable X in add G
of infinite injective dimension with Ext^{m+1}(S,X)≠0, whose
almost split sequence starting there is not entirely in
add G. In fact there must be such an X among the uncancelled
negative summands. Otherwise the remaining positive module
has injective dimension ≤m by (2), hence <m by hypothesis.
The strict inequality in (2) is then impossible.

## 2. Terminal coefficients

Write D for k-dual. Use the split abelian category of
sequences of finite k-spaces modulo eventual equality, as
in the [marked-object criterion](2027-01-01-021514-arbitrarily-large-grade-from-the-ordinary-singularity-category-with-its-injective-object.md).
Choose finite left B-modules X_r of projective dimensions
t_r tending to infinity. Taking homology in degree t_r−i
after derived tensor with X_r, then pulling back by F and
the quotient at A, gives covariant functors H^i on Dᵇ(mod-A)
forming a cohomological sequence. Indeed fixed perfect complexes
give eventually zero sequences at each i. All the H^i vanish
for i sufficiently negative on each object by boundedness
of a representative over B. They are not all zero on S since
the original sequence on T_B is nonzero on B/rad B by
minimality, and the image of S thickly generates.

Shift the indices so that H⁰(S)≠0 while H^i(S)=0 for i<0.
By composition series H^i(V)=0 on every finite right module
for i<0. The rest of the proof only uses the existence of
such a sequence of functors with H^i(A)=0 for all i. Fixed
finite collections of diagrams, maps, equations and exact
sequences can all be read at a single position sufficiently
far along the sequence. We will do so at a position with
H⁰(S)≠0, which is possible after any fixed finite list of
requirements.

## 3. Resolutions on a finite additive category

Let C=add G, Γ=End_A(G). Covariant functors on C are left
Γ-modules and contravariant ones are right Γ-modules, by
evaluation at G. We work with additive k-linear functors.
For each i≥0 in the finite range needed, write N_i=D H^i|_C.
These are actual finite contravariant functors at a common
position by the finite multiplication table. Take the minimal
projective resolution of N_i with terms

    Hom_A(−,Y_{i,p})|_C,                       p≥0,   Y_{i,p}∈C.

They need not terminate. Since N_i(A)=0, evaluation at A
gives an exact chain of right modules ending at Y_{i,0}→0.
Collect these chains by total degree

    E_n=⊕_{i+p=n} Y_{i,p},                   d_n:E_n→E_{n−1}.

Set E_{−1}=0, Z_n=im d_n. The resulting complex is exact.

For a fixed finite covariant functor s on C we use the
second page

    T_{p,i}(s)=Tor_p^Γ(N_i,s)          ⇒ D H^{p+i}(D s(DA)).           (4)

Here End_A(DA) acts on s(DA), giving the indicated right
module after duality. Unlike the
[three-step calculation](2027-01-01-023950-ordinary-singular-functors-from-algebras-of-representation-dimension-at-most-three.md),
we use a first-quadrant spectral sequence and require no
global-dimension bound.

To see (4), take a fixed sufficiently long initial segment
of the projective resolution of s with terms Hom_A(Y_p,−)|_C.
Evaluation at DA followed by D gives a sequence

    0 → D s(DA) → Y₀ → Y₁ → ⋯ → Y_d → U → 0

which is exact upon supplying the last cokernel U. Thus the
complex starting with Y₀ in degree zero represents D s(DA).
Apply H to its stupid filtration and dualize the exact couple.
The first page uses D H^i(Y_p), with differential decreasing
p by one. The second page in the range asserted is (4),
with differential from (p,i) to (p−r,i+r−1) on page r.
All i<0 are zero before taking positions in the sequences,
including for U. Therefore a fixed total-degree range through
m+2 only requires the columns up to m+3, and choosing
d≥m+5 suffices. This justifies the abutment without any
unbounded convergence assertion. All the fixed tests can
be used together, taking a common position as in §2.

Apply (4) first to all simple s. The second page then has
terms s(Y_{i,p}) by minimality. A simple s corresponds to
one indecomposable C-object X, and the dimensions on this
page count multiplicities of X times the dimension of the
endomorphism division algebra. Each rank on subsequent pages
is a multiple of the same dimension, by naturality in s for
its endomorphisms. The abutment is zero for noninjective X
since s(DA)=0. For an indecomposable injective X with socle
T, D s(DA) is isomorphic to T. Indeed the corresponding
simple is Hom_A(X,−) modulo its radical, whose restriction
to injectives agrees with Hom_A(T,−) by restriction to the
socle and injectivity.

For a given n, the multiplicities across total degree n
on the second page split numerically into all outgoing
ranks, all incoming ranks, and the survivors. The outgoing
ranks go to degree n−1. Count them as a C-object M_n for
noninjective X. The incoming ones thus give M_{n+1}.
Collect every injective summand of E_n in I_n, including
any cancelled ones. This proves (1). The outgoing maps on
page r≥2 require p≥2, so M₀=M₁=0, and E₀=I₀. At this
point one must keep track of possible cancellation at
injective vertices as well. In fact there is none in
column zero at degree zero, as shown next.

Indeed no differential on page r≥2 can meet (p,i)=(0,0)
in the first quadrant. Thus the multiplicity of each
injective X in I₀ is |H⁰(T)| divided by the dimension
of End_A(T), giving |Hom_A(S,I₀)|=|H⁰(S)|>0. This also
works with repeated constituents in S.

## 4. The signed formula

For V in C write

    x_n(V)=|Hom_A(V,Z_n)|−|Hom_A(V,M_n)|.

The complex Hom_A(V,E_•) has homology in degree n of
dimension |H^n(V)| by the defining resolutions of N_i.
Since Z_{n+1}=ker d_n, we have

    |Hom_A(V,Z_n)| = rank Hom_A(V,d_n) + |H^{n−1}(V)|.

Using (1) this becomes

    x_n(V)+x_{n+1}(V)=|Hom_A(V,I_n)|+|H^{n−1}(V)|,        x₀(V)=0.     (5)

Take any fixed short exact sequence X→Y→V in C. Use the
alternating sum on the three terms, with signs +,−,+.
For H^i this sum of dimensions equals δ_i+δ_{i+1}, where

    δ_i=|ker(H^i(X)→H^i(Y))|.

Indeed this follows from the long exact sequence. For
Hom_A(−,I_n) the sum vanishes by injectivity. Thus (5)
gives

    x_n(X) − x_n(Y) + x_n(V) = δ_{n−1}.                               (6)

For an almost split sequence starting at X the left side
counts its multiplicity difference in Z_n and M_n times
the dimension of its endomorphism division algebra. This
follows by the defining factorization property for maps
from X that are not split injections. Hence (3).

For a projective cover sequence of Ω^{j−1}V the left side
of (6) is the difference of the two Ext^j dimensions.
The kernel on the right is H^{n−1}(Ω^j V) itself and the
latter is H^{n−1−j}(V) since H kills projectives. We get

    |Ext^j_A(V,Z_n)| − |Ext^j_A(V,M_n)| = |H^{n−1−j}(V)|              (7)

for every j≥1 and V whose syzygies in the calculation have
been included in C. Any fixed finite list of such tests can
be used simultaneously by enlarging G at the outset. Taking
V=S, n=m+1 and j=m,m+1 proves (2).

The same short-exact-sequence formula works for an arbitrary
fixed finite list of maps after replacing each map by an
injection into its target plus an injective, with the
corresponding kernel on the right of (6) for the enlarged
map. It requires the resulting sequences in C.

The argument is numerical. Positivity on finitely many
prescribed indecomposables does not imply positivity at the
other summands of G, since adding tests changes the category
used to make the resolutions.
