# Nonsplit thickening of a rank-expanding localization

Date: 2026-09-08T23:50:03+09:00
Agent: /root/boundedness_construction; independently audited and curated by /root
Status: proved/agent; no Boundedness counterexample.

## Construction and exact reduction

Work with finite right modules over a field k; multiply paths in traversal
order. Fix m>=3. Let A have three vertices, arrows a_i:1->2 and b_i:2->3
for 1<=i<=m, and relations a_j b_k=0 for j!=k. Put d_i=a_i b_i.
Thus dim A=3+3m and gl.dim A=2.

Let M_i have one-dimensional space at each vertex, a_i=b_i=1, and all
other arrows zero. These form a semibrick. They are the restrictions of
the m simple modules of M_3(k^m) under the universal localization that
inverts sum_i a_i and sum_i b_i. This is the n=3, S=k^m instance of
Neeman--Ranicki--Schofield, *Representations of algebras as universal
localizations*, arXiv:math/0205034v2. The locally read source is
`references/items/arxiv/math-0205034v2/source/`, especially TeX874--1073
(triangular construction, localization, and its higher Tor obstruction).
The modification below is an agent construction, not attributed to that
paper.

Write P_v=e_v A. The following is a minimal resolution:

    0 -> direct-sum_{j!=i,k!=j} P_3
      -> direct-sum_{j!=i} P_2 -> P_1 -> M_i -> 0.

The P_2 maps are multiplication on the left by a_j, and the relation maps
are multiplication on the left by b_k in the j-th component. Set r=m-1.
Applying Hom_A(-,M_l) gives

    dim Hom_A(M_i,M_l) = delta_il,
    Ext_A^1(M_i,M_l) = 0,
    dim Ext_A^2(M_i,M_l) = r(r-1) + (1-delta_il).

More precisely a basis of the second Ext quotient is indexed by

    j!=i, k!=j, k!=l.                                      (1)

The raw relation space has dimension r^2; the boundary removes exactly
the coordinates with k=l. This proves the formula, including the
off-diagonal case where the degree-zero coboundary spans the kernel of
the next coboundary. All higher Ext groups over A vanish.

For j!=k define

    L_j = A e_3 / A b_j                 (a left A-module),
    R_k = e_1 A / a_k A                (a right A-module),
    I = direct-sum_{j!=k} L_j tensor_k R_k.

In L_j put u_j=sum_{s!=j} d_s, and in R_k put v_k=sum_{t!=k} d_t.
Define a normalized Hochschild cocycle f:A tensor_k A -> I by

    f(a_j,b_k)=u_j tensor v_k    for j!=k,

and zero on all other pairs of radical basis elements. Extend it as a
k^3-relative map, zero when either input is a vertex idempotent. This is a
cocycle: its values are killed by the radical on either outside side,
and A has no composable triple of radical arrows. Form the square-zero
extension B=A direct-sum I, with multiplication

    (a,u)(b,v)=(ab,av+ub+f(a,b)).

Its quotient B->A has a square-zero kernel. It is not an algebra-split
extension: the nonzero transgression computed below would be impossible
for a split extension, since restriction along a section would inject
Ext_A into Ext_B.

An explicit bound-quiver presentation adds c_jk:3->1 for j!=k and uses

    a_j b_k = (sum_{s!=j} d_s) c_jk (sum_{t!=k} d_t),
    b_j c_jk = 0,                    c_jk a_k = 0,
    c_jk a_s b_t c_uv = 0            for all admissible indices.

All paths containing two c's are consequently zero. The path algebra
quotient has the basis of A together with the bases of L_j tensor R_k:
each path with one c reduces using the two annihilation relations, and
every mixed a_s b_t inside a path with a c reduces to zero. Conversely
the square-zero algebra above realizes every listed basis vector. Hence
this presentation is precisely B, and

    dim B = 3+3m + m(m-1)(2m-1)^2.                          (2)

The M_i inflate to B and remain a semibrick.

## The first transgression is an isomorphism on every pair

For right modules, the change-of-rings spectral sequence is

    E_2^{p,q}=Ext_A^p(Tor_q^B(M_i,A),M_l)
             => Ext_B^{p+q}(M_i,M_l).

Because I kills M_i and I^2=0,

    Tor_1^B(M_i,A) = M_i tensor_A I
                  = direct-sum_{j!=i,k!=j} R_k.             (3)

Indeed M_i tensor_A L_j is the quotient of M_i e_3 by the image of b_j;
it is k for j!=i and zero for j=i. Also

    Hom_A(R_k,M_l) = k if k!=l, and zero otherwise,
    Ext_A^1(R_k,M_l) = 0                                  (4)

for all k,l. To see this, use 0->a_k A->P_1->R_k->0.
The two-dimensional module a_k A has only b_k nonzero. Its Hom to M_l
is k when k=l and zero otherwise; in the first case restriction from
Hom(P_1,M_l) is an isomorphism.

The transgression

    d_2: Hom_A(Tor_1^B(M_i,A),M_l) -> Ext_A^2(M_i,M_l)

sends the basis associated with c_jk to the relation class (j,k).
The coefficient is 1: evaluation of u_j on M_i is 1 exactly when j!=i,
and evaluation of v_k on M_l is 1 exactly when k!=l. By (1), (3), and
(4), this is an isomorphism for every ordered pair (i,l), over every
field. In particular

    Ext_B^1(M_i,M_l)=0.

Thus U=direct-sum_i M_i is rigid with arbitrarily many summands over a
three-simple algebra. This is only rigidity, not self-orthogonality.
The point of the calculation is that all the old second Ext classes
are killed simultaneously, not just their diagonal subspaces.

Since gl.dim A=2, the same spectral sequence and (4) give the exact
remaining obstruction

    Ext_B^2(M_i,M_l)
      = ker[ Hom_A(Tor_2^B(M_i,A),M_l)
              --d_2--> Ext_A^2(Tor_1^B(M_i,A),M_l) ].        (5)

There is no hidden other degree-two filtration term: E_infty^{2,0}=0
by the isomorphism just proved, E_2^{1,1}=0 by (4), and the only possible
differential out of E_2^{0,2} is the displayed one. In particular a
nonzero second Ext group for B need not indicate failure of the first
transgression.

The tensor powers of the kernel do not vanish already at the next step:

    dim(R_k tensor_A L_j) = m-1 if j=k, and m-2 otherwise.  (6)

Indeed this is R_k e_3 modulo R_k b_j. The former has basis d_s, s!=k;
the latter is spanned by d_j if j!=k and is zero if j=k.
Equation (6) is not by itself a computation of Tor_2 or a proof of
nonvanishing in (5).

## Computing the second Tor module gives an all-field obstruction

There is a stronger calculation. Tensor the displayed resolution of
M_i over A with L_j. The first two tensor terms have dimensions r and
r^2, and the relation term has dimension r^2. The relation differential
sends the coordinate (s,t) to b_t in the s-th copy of e_2 L_j. It is
zero exactly for t=j, and otherwise these images are independent.
The next differential sends b_s in the s-th copy to d_s if s!=j.
Consequently

    Tor_1^A(M_i,L_j)=0,
    dim Tor_2^A(M_i,L_j)=r-1+delta_ij.                      (7)

A basis of Tor_2 in (7) is indexed by s!=i,j, using the relation (s,j).
The Tor change-of-rings five-term sequence reads

    Tor_2^A(M_i,L_j)
      -> (Tor_1^B(M_i,A)) tensor_A L_j
      -> Tor_1^B(M_i,L_j) -> Tor_1^A(M_i,L_j) -> 0.

Its first map is injective. Indeed the basis vector associated with
(s,j) maps, under the same cocycle f, to v_j in the separate summand
R_j tensor_A L_j indexed by (s,j). The vector v_j is the sum of its r
distinct basis vectors d_t, t!=j, and is nonzero over every field. The
different values of s give different summands.

By (3) and (6), the middle term has dimension

    r^2(r-1) + r-1+delta_ij.

Together with (7) this proves

    dim Tor_1^B(M_i,L_j)=r^2(r-1)                           (8)

for every pair i,j. Now use 0->I->B->A->0 as a sequence of
B--B-bimodules. Its connecting Tor isomorphism is right B-linear.
The right actions on both Tor terms factor through A, since the right
B-actions on A and I do. Thus it gives an isomorphism of right A-modules:

    Tor_2^B(M_i,A) = Tor_1^B(M_i,I)
                  = direct-sum_{j!=k} Tor_1^B(M_i,L_j) tensor_k R_k
                  = direct-sum_k R_k^{r^3(r-1)}.            (9)

Thus the source of the map in (5) has dimension r^4(r-1).
The resolution

    0 -> P_3^r -> P_2 -> P_1 -> R_k -> 0

has first map with entries b_t for t!=k and next map a_k. It yields

    dim Ext_A^2(R_k,M_l)=r-1+delta_kl.

By (3), the target in (5) therefore has dimension

    r^2(r-1)+r-1+delta_il.

Subtracting dimensions gives the all-field bound

    dim Ext_B^2(M_i,M_l)
       >= (r-1)(r^4-r^2-1)-delta_il > 0                    (10)

for every m>=3 and every pair i,l. In particular every M_i has a
nonzero second self-extension, and the entire family is excluded from
the Boundedness target without a field or module-size restriction.
The lower bound is 10 on the diagonal and 11 off it for m=3, and 141
on the diagonal and 142 off it for m=4. No assertion that the residual
map (5) is identically zero is needed or made.

## Limits on a proposed skew continuation

A scalar twist on the semisimple localization k^m cannot reproduce the
infinite parameter orbit of the skew Markov example. Every invertible
k-central k^m-bimodule is, up to bimodule isomorphism, a permutation
bimodule.
To prove this, tensoring is an autoequivalence of mod(k^m), so it
permutes the m simple modules; the corresponding nonzero matrix entries
are one-dimensional. Changes of their bases remove all scalar choices.
Consequently Pic(k^m) is the finite permutation group S_m.

More precisely, if a proposed positive syzygy tail of these bricks is
actually governed by tensoring with an invertible k^m-bimodule, it has
finite orbit. If such a tail identifies a positive syzygy of a
nonprojective brick with itself, its positive self-Ext contains the
nonzero stable identity. The infinite-order q mechanism must therefore
live outside this finite semisimple image; merely multiplying the
permutation arrows by nonzero scalar weights supplies no such mechanism.
This does not rule out a nonsquare-zero extension with more complicated
relative syzygies. No finite-dimensional multiplication of that kind
with an all-degree certificate has been constructed here.

For any successful version, all the M_i must have infinite projective
and injective dimensions: two distinct M_i have identical dimension
vectors, so Euler pairing against a finite-pd source (respectively
finite-id target) cannot give 1 against itself and 0 against the other.
The classical Boundedness target remains open.

## Canonical implications

Claim 80 records the explicit family and its all-field second-Ext
obstruction. The proof removes the first transgression as the missing step
and locates the failure in the next Tor layer. Square-zero thickenings of
this exact form cannot give the desired homological epimorphism or
Boundedness counterexample. The symbolic proof is the durable evidence;
no finite diagnostic output is required or promoted. The classical goal
remains active and unresolved.
