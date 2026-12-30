# Even periodic pairings escape the short-local rank bound

Date: 2026-09-09T05:21:30+09:00
Agent: /root/boundedness_construction and /root; canonical integration by /root
Status: proved/agent
Provenance: /root/boundedness_construction found the five-dimensional pair,
proved the probe obstruction and wrote the primary proof. /root developed
the tensor polarization, normalized realization and general residual-module
extension, and checked the entire proof. /root/gsc_n2 independently audited
the pairing, transgression and common-map arguments;
/root/gsc_n2/tau_orbit_transport_audit independently checked the exact
omission sequences and signs in the general residual-module extension.

## 1. A five-dimensional scalar-Euler counterexample

Over any field k, put

    B=k[x,y]/(xy,x²−y³).

The algebra has basis 1,x,y,y²,s, where s=x²=y³. Its radical has fourth
power zero and third power ks; its socle is ks. It is a split local
symmetric algebra of dimension 5. The annihilators are

    ann(x)=yB,           ann(y)=xB.

For K=B/xB (dimension 3) there is therefore an exact minimal resolution

    ... → B --x→ B --y→ B --x→ B → K → 0.

Set Y=B/(x−y)B. Since xy=0, the quotient has x=y=ε and ε²=0;
thus dim Y=2. Applying Hom_B(-,Y) makes every differential multiplication
by ε. Consequently

    Ext_B^n(K,Y)=0 for every n>0,
    dim Hom_B(K,Y)=1.

The proposed scalar formula would instead give dim K dim Y/dim B=6/5.
In fact the sources B,K and targets B,Y have all positive cross-Ext zero
and Hom matrix

    [[5,2],[3,1]],

whose determinant is −1. This is a genuine rank-two finite pairing over
a one-simple algebra, not merely an undefined or asymmetric Euler sum.
K is nonprojective and 2-periodic, so it is not self-orthogonal.

The same construction works for

    B_p=k[x,y]/(xy,x^p−y^(p+1)),          p≥2.

Write q=p+1 and D=p+q. A basis is

    1,x,...,x^(p−1),y,...,y^(q−1),s=x^p=y^q.

Thus dim B_p=D and soc B_p=ks. The coefficient-of-s functional gives
a nondegenerate symmetric associative pairing: 1 pairs with s, the x
powers pair by x^i x^(p−i)=s, and the y powers pair similarly. This
proves symmetry over every field. Put

    K_x=B_p/xB_p,       K_y=B_p/yB_p,       Y=B_p/(x−y)B_p.

Their dimensions are q,p,2. The exact-zero-divisor pair x,y gives their
alternating rank-one resolutions. In particular

    Ext^>0(K_x,Y)=Ext^>0(K_y,Y)=0,
    Homdim(K_x,Y)=Homdim(K_y,Y)=1,
    Homdim(K_x,B_p)=q,   Homdim(K_y,B_p)=p.

The first displayed rank-two matrix generalizes to
[[D,2],[q,1]], still of determinant −1. The term “exact zero divisors”
means ann(f)=gB and ann(g)=fB. For a primary definition, see Şega and
Sireeshan, *dg module structures and minimal free resolutions modulo an
exact zero divisor*, arXiv:2208.04452v2, local source
`references/items/arxiv/2208.04452v2/source/arxiv-source.tex`, at the definition
beginning line 385. The algebra, annihilator, and Ext computations here are proved
directly; no novelty claim is made.

By Künneth, tensoring r copies gives a symmetric split local algebra
B_p^(⊗r) with 2^r sources and targets whose positive cross-Ext all vanish
and whose Hom matrix is [[D,2],[q,1]]^(⊗r). Its rank is 2^r. The odd
return hypotheses of the existing scalar-pairing theorem fail: the two
syzygies in this rank-one even return have unequal dimensions.

## 2. The entire NRS matrix can be obtained from Ext-free pairs

This polarization is the root agent's construction, independently checked
here. The NRS head with m colours has second-Ext dimension matrix

    F=cJ_m−I_m,      c=(m−1)(m−2)+1.

For m≥3, choosing p=c−1,q=c in the preceding algebra and tensoring m
factors gives F directly: take T_i with K_y in factor i and K_x in all
other factors, and U_j with B_p in factor j and Y elsewhere. Each factor
pair is positive-Ext-free, and Hom(T_i,U_j) has dimension p on the
diagonal and q off it. This proves that the numerical matrix itself is
compatible with all-degree vanishing over a finite symmetric local old
corner.

Actual NRS Tor modules obey an additional complementary-sum constraint,
which the following smaller polarization respects. Assume m≥4 and set

    p=m−2,       q=m−1,       A=B_p^(⊗m).

For j=1,...,m let C_j have factor K_x in position j and K_y elsewhere.
Let U_l have factor B_p in position l and Y elsewhere. Then

    Ext_A^>0(C_j,U_l)=0,
    Homdim(C_j,U_l)=p+[j=l].                              (1)

Put T_i=⊕_(j≠i) C_j. It follows that

    Ext_A^>0(T_i,U_l)=0,
    Homdim(T_i,U_l)=c−[i=l].                             (2)

For the first relevant Boundedness size m=5, this uses p=3,q=4 and
dim A=7^5=16807. Each C_j has dimension4·3^4=324; each T_i has
dimension 1296; each U_l has dimension 7·2^4=112. The matrix in (1)
has diagonal 4 and off-diagonal 3; (2) has diagonal 12 and off-diagonal 13.
The potential triangular algebra would have only four simple types.

These data have not been realized as the Tor and induced modules of a
single connecting bimodule. Neither (1) nor (2) is a Boundedness witness.

The reverse Ext groups also vanish. The base modules K_x,K_y,Y are
k-dually isomorphic to themselves, and B_p is symmetric and commutative.
The same alternating complex computes Tor^>0(K_x,Y)=Tor^>0(K_y,Y)=0.
Duality and Künneth consequently give Ext_A^>0(U_l,C_j)=0 as well.

## 3. Exact simultaneous-realization constraints

Let H_m have arrows a_j:1→2 and b_j:2→3, with a_j b_k=0 for j≠k.
For an H_m–A-bimodule L write

    L_v=e_vL,     A_j:L_2→L_1,     B_k:L_3→L_2,
    A_j B_k=0 for j≠k.

The [NRS resolution and conventions](2026-09-09-005844-injective-factorization-and-terminal-tor-obstructions.md)
give the right colour V_i the resolution

    0→P_3^((m−1)²)→P_2^(m−1)→P_1→V_i→0,

where the degree1 blocks have indices j≠i and the degree2 blocks have
indices (j,k), j≠i,k≠j. The degree2 map sends the (j,k)-th block by B_k
to block j. Therefore, for every L, not merely a coordinate construction,

    Tor_2^H(V_i,L)=⊕_(j≠i) C_j(L),
    C_j(L)=ker([B_k]_(k≠j):L_3^(m−1)→L_2).              (3)

This explains the elementary matrix I+(m−2)J_m in (1): if (2) is required,
the Hom matrix W of the C_j(L) must satisfy (J−I)W=cJ−I, and hence
W=I+(m−2)J over the rationals.

Write D_j=Σ_(k≠j)im B_k and E_j=L_2/D_j. If all first Tor modules vanish,
then ker A_j=D_j: test a vector supported in block j in the tensor
resolution of any colour i≠j. Moreover the induced embeddings E_j→L_1
have the property that any m−1 of their images form a direct sum. Thus

    V_i⊗_H L = L_1 / ⊕_(j≠i) E_j.                      (4)

Equations (3)–(4) are linked by the same maps B_k; independent pair data
do not automatically supply them.

There is also an exact map condition beyond the Hom dimensions. Let
q_l:L_1→U_l be the quotient and set f_l=q_l A_l B_l:L_3→U_l. View C_j(L)
inside L_3^(m−1), with coordinate projections pr_k for k≠j. The
transgression on its j-th block is represented by the maps

    f_l pr_k|C_j(L),       k≠j.                          (5)

If j≠l, the map with k=l is zero: apply A_l to
Σ_(k≠j) B_k t_k=0 and use all the mixed relations. Precisely that
coordinate represents a boundary in the head Ext computation.
Consequently, for the desired dimensions in (1), the transgression is
an isomorphism if and only if the remaining m−2+[j=l] maps in (5)
form a k-basis of Hom_A(C_j(L),U_l), for every ordered pair j,l.
The direct decomposition (3) makes this equivalent to the condition
for all original colour pairs i,l. This is an actual spanning condition
on one family of structure maps f_l, not a freely selectable vector-space
isomorphism.

Conversely, these conditions are sufficient. If all first Tor groups are
zero, the modules in (3) equal the chosen T_i, all positive Ext_A(T_i,U_l)
vanish, and the basis condition (5) holds, the induced modules X_i over
Γ=[[H_m,L],[0,A]] are self-orthogonal. Indeed the derived-induction
triangle gives Ext_Γ¹(X_i,X_l)=Ext_H¹(V_i,V_l)=0, identifies Ext_Γ² and
Ext_Γ³ with the kernel and cokernel of the transgression, and gives
Ext_Γ^n(X_i,X_l)=Ext_A^(n−3)(T_i,U_l) for n≥4. Underived adjunction
gives Hom_Γ(X_i,X_l)=Hom_H(V_i,V_l)=δ_il k. Thus a simultaneous
realization with this basis condition would really refute Boundedness
for m≥5; it is precisely the remaining construction problem.

## 4. A normalized realization and its obstruction

The root agent gave the following concrete subclass of realizations.
Choose a common module M and a submodule R⊂M^m. Put

    L_3=M,       L_2=M^m/R,
    R_j=pr_jR,  E_j=M/R_j,
    L_1=⊕_j E_j.

Let B_k be coordinate inclusions into M^m/R and A_j the j-th projection
modulo R_j. Every mixed relation holds and every first Tor is zero.
The induced old modules are U_j=E_j, while the elementary kernels are
C_j=ker(pr_j:R→M). Thus simultaneous realization of the polarized data
would give m maps between the same modules R,M, with exact sequences

    0→C_j→R --f_j→ M→U_j→0.                             (6)

Here the transgression basis maps become π_l pr_k|C_j, with
π_l:M→M/pr_lR=U_l, and the same indices as in (5).

For m≥5, no such R,M and maps exist for the data of Section2. This rules
out the whole normalized subclass, not merely a direct-sum choice of R.

### 4.1 A test module orthogonal to all required cohomologies

Here p=m−2≥3. Over B_p define

    Z=B_p/(x+y^(q−1))B_p.

The elements u=x+y^(q−1) and v=y−x^(p−1) satisfy uv=0. Their principal
ideals have dimensions p and q respectively; since these add to D,
ann(u)=vB_p and ann(v)=uB_p. Thus Z has an exact 2-periodic rank-one
resolution. It has basis 1,y,...,y^(q−1), with x=−y^(q−1).

Apply the resolutions of K_x,K_y to Z. Multiplication by x and y has
ranks1 and q−1=p, respectively. Hence the positive Ext groups vanish,
and

    Homdim(K_x,Z)=p,       Homdim(K_y,Z)=1.

For Y, the exact-zero-divisor pair is x−y and x^(p−1)+y^(q−1). On Z
these act as −y−y^(q−1) and y^(q−1), of ranks q−1 and1; p≥3 is used
to make x^(p−1) act by zero. Consequently

    Ext_Bp^>0(Y,Z)=0,      Homdim(Y,Z)=1,
    Homdim(B_p,Z)=q.

Fix k and let W_k have factor B_p in position k and Z in all others.
By Künneth every pair (C_j,W_k) and (U_j,W_k) has zero positive Ext, and

    Homdim(C_j,W_k) = q      if j=k,  p² if j≠k;
    Homdim(U_j,W_k) = D      if j=k,  2q if j≠k.

Therefore

    χ(U_j,W_k)−χ(C_j,W_k)
      = p                   if j=k,
        2q−p²               if j≠k.                     (7)

These are unequal for p≥3, since their difference is
p²−p−2=(p−2)(p+1)>0. For m=5 they are 3 and −1.

### 4.2 Euler constancy for maps between fixed modules

The [module-family Euler lemma](2026-09-09-045218-short-local-euler-pairings-and-arbitrary-triangular-semibricks.md)
extends to bounded
families of complexes, with a common bound on their degrees, whenever
their underlying term dimensions are fixed and their action and
differential matrices are regular on an integral parameter variety.
Resolve the terms of the first complex by their functorial free bar
resolutions and totalize. Against the second bounded complex, each Hom
degree has only finitely many contributions, of fixed dimensions, and
the differential matrices remain regular. The complex is bounded below.
At an Ext-finite fibre, the two consecutive ranks past the cohomology
tail attain their generic ranks, exactly as for module families.
Telescoping from the common lower bound proves constancy of the finite
derived Euler characteristic. Neither cohomology dimensions nor the
Ext-finiteness of individual cohomology pairs need be constant.

For any fixed finite A-modules R,M,W, the two-term complexes

    Q_f=[R --f→ M],        f∈Hom_A(R,M),

with R in degree−1 and M in degree0, form an irreducible affine family.
Their ordinary free bar resolutions totalize to complexes with fixed
finite-dimensional Hom terms in each degree and polynomial differential
matrices in f. Exactly the two-neighbour-rank argument of the existing
irreducible-family Euler lemma shows that

    χ RHom_A(Q_f,W)

is constant wherever RHom_A(Q_f,W) is bounded. This requires no eventual
Ext vanishing for R or M separately.

If maps (6) existed, Q_(f_j) would have cohomology C_j in degree−1 and
U_j in degree0. Section4.1 makes their derived Hom into W_k bounded,
with finite Euler value χ(U_j,W_k)−χ(C_j,W_k). Constancy contradicts
(7). This argument works over every field; the parameter space is the
irreducible affine vector space Hom_A(R,M), and the rank argument may
be made at its generic point.

## 5. Necessary infinite Ext tails in a general realization

The root agent's extension isolates the additional modules a general
bimodule would need. It does not assume the normalized construction.
Continue the notation of Section3 and put M=L_3. Define

    K=ker([B_j]_j:M^m→L_2),     F=coker([B_j]_j),
    P=ker(⊕_j E_j→L_1),        Q=coker(⊕_j E_j→L_1).

Assume all first Tor modules vanish, so every E_j embeds in L_1 and
every m−1 of them have direct sum there. Taking the j-th coordinate of
K and using the definitions gives

    0→C_j→K→M→E_j→F→0.                                  (8)

The full-sum kernel P injects into each coordinate E_j: a vector with
zero j-th coordinate would be a relation among the other m−1 images.
Quotienting the full-sum map by those images therefore gives

    0→P→E_j→U_j→Q→0.                                    (9)

Fix any probe W_k from Section4.1. Suppose that F,P,Q were all
Ext-finite against W_k. The U_j are already Ext-finite against W_k;
the two short exact sequences obtained from (9) show that every E_j
is also Ext-finite. Then E'_j=ker(E_j→F) is Ext-finite, and (8) gives
maps K→M with kernel C_j and cokernel E'_j. Their finite Euler values
are

    χ(E'_j,W_k)−χ(C_j,W_k)
      =χ(U_j,W_k)−χ(C_j,W_k)
        +χ(P,W_k)−χ(Q,W_k)−χ(F,W_k).

The last three terms are independent of j. Euler constancy for maps
between the fixed modules K and M therefore contradicts (7), just as
before. Thus any general realization of these pair data must satisfy:

    For every k, at least one of F,P,Q has nonzero
    Ext_A^n(-,W_k) for infinitely many n.

The offending module may depend on k. In the normalized construction
F=P=Q=0, recovering Section4. No assertion that the required infinite
tails are impossible has been made.

## 6. Exact remaining gap

The finite Euler/projective-row obstruction genuinely fails in Loewy
length4, and even the full NRS matrix admits all-degree Ext-free module
pair realizations. Thus a rank argument alone can no longer exclude
this old corner or these tensor pairings.

The polarized pair data cannot arise from the normalized common-R,M
construction in Section4 at the Boundedness size m≥5. A general bimodule
must have the infinite auxiliary Ext tails of Section5, and must satisfy
the actual transgression basis condition (5). These are exact remaining
requirements; matching dimensions alone does not establish either a
realization or self-orthogonality.

No QPA or other algebra computation was used. No data outputs were made.

## Canonical implications

Boundedness claim 93 now includes bounded complex families. Claim 96
records unbounded finite Euler rank over symmetric split local algebras
and the polarized NRS pair data. The short-local theorem of claim 95
remains valid and its radical-cube-zero hypothesis cannot simply be
removed. A general connecting bimodule must meet the transgression
condition and the necessary infinite residual Ext tails above. These
results do not resolve Boundedness or another classical conjecture.
