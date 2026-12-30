# Injective second domains: actual Hom vanishing and the degree obstruction

Date: 2026-10-25T04:32:47+09:00
Agent: `/root/field_reductions`.
Coauthor construction: `/root` selected injective domains and supplied
the literal Ytilde embedding as a useful consequence; the general
second-domain return criterion is constructed by
`/root/graded_realization`. Status: `proved/agent` over Q, not
independently audited or owner-checked. No module census or computation
is used. All ranks below come from displayed maps.

## 1. Fixed first source and the injective domains

Keep the repaired ordinary algebra R with coefficient algebra T,
coefficient ideal J_c, and data

    d=dim T=318351,       dim fT=297,       dim hT=222,
    ker L_x=fT,       hf=0,       fh=h,
    left b=x, left c=f, left d=h,
    right b=0, right c=x, right d=y.

The diagonal x is zero at f; its other eigenvalues are distinct
and at least two. In particular 1-x is invertible. The encoded
algebra contains blocks of 74 primitive diagonal idempotents with
distinct nonzero x values. The exact hT rank is the constructing
input in
[ACTUAL-ANNIHILATORS-AND-INFLATED-COLUMNS.md](2026-10-25-034400-the-induced-projectives-have-explicit-annihilator-modules.md),
Section 3.

Keep the first epimorphism q:U=U_r->W_m with kernel K=B_b, for
any positive m. Change only the identity second domain to a nonzero
finite injective right R-module

    D in add(I0+I1+I2),       Ii=Hom_k(R e_i,k).

Set M=Hom_k(D,K), B_D=R semidirect M, and

    E_D=U(first)+D(second),       (u,v)theta=(theta(v),0),
    G_D=R+Z+S2+E_D,       H_D=Hom_(B_D)(G_D,-).

The full-evaluation localness theorem applies to the fixed
categorical-radical q and the identity second quotient. Thus E_D
is split local and gives one new basic summand. Its nonzero ideal
action distinguishes it from the inflated summands. The actual
basic Cartan formula is Claim 120's identity-second specialization.
We determine its defects from actual Hom spaces below.

## 2. The small coefficient-ideal images of the injectives

By duality, the annihilator of Ii J_c in R e_i is

    A_i={v in R e_i : J_c v=0}.

The left coefficient actions on the ordinary directed paths give

    A_0=J_c e0,
    A_1=J_c e1 + k b,
    A_2=J_c e2 + k ba'.                                 (1)

For example right multiplication of coefficient vectors by b is
zero, so b and ba' occur. The other column-one paths have right
multipliers 1; in column two the remaining multipliers are
1,x,y, which are independent. No other directed combination
annihilates J_c. The b and ba' terms in (1) are actual left
S0 summands: all left arrows and coefficient products kill them.

The ordinary directed column dimensions are 1,3,8. Consequently

    dim(I0 J_c)=1,       dim(I1 J_c)=2,
    dim(I2 J_c)=7.                                      (2)

The quotients Ii/(Ii J_c) are the dual coefficient columns,
with an extra right S0 for i=1,2. The coefficient column at i=0
has left components (T,T,I); those at i=1,2 have (T,T,T).
Their left maps are identity a,a', L_x along b, L_f along c,
and L_h along d. After duality their right a map is the identity,
their a' map is surjective (restriction T*->I* in the first
case), and their b,c maps are the corresponding dual maps.

## 3. A vanishing lemma for the dual coefficient columns

Let Y be an R-module annihilated by J_c. Assume that b acts as
zero on Y, that a:Y0->Y1 is injective, and that

    aa'-ac:Y0->Y2                                       (3)

is injective. Then

    Hom_R(Ii,Y)=0 for every i.                           (4)

To prove this, factor a map through Ii/(Ii J_c) and use (1).
The possible extra S0 summand has zero image because a is
injective on Y. For the dual coefficient-column part write its
vertex-zero map as g0:T*->Y0. Since the source a map is the
identity, its next component is g1=a g0. The b equation gives
g1 (L_x)*=0. Injectivity of a implies

    g0 (L_x)*=0.

Since ker L_x=fT, this means g0 depends only on restriction of
a functional to fT. Equivalently g0 (L_f)*=g0. The source c
map is its a' map followed on the source by (L_f)*. Combining
the a' and c equations therefore gives

    (aa'-ac)g0=0.

Condition (3) forces g0=0, hence g1=0. The source a' map is
surjective, so the last component vanishes as well. This proves
(4), including the column with I rather than T at vertex two.

In particular (4) applies to Z and S2: their vertex-zero spaces
are zero, so the two injectivity conditions are vacuous. Thus

    Hom_R(Ii,Z)=Hom_R(Ii,S2)=0.                          (5)

## 4. Maps into old projectives have coefficient image and vanish

A nonzero directed vector in any P_j has coefficient-action
rank greater than seven. At vertices zero and one this follows
from multipliers 1 or alpha+beta x. At vertex two the possible
multiplier is a subcase of

    alpha+beta x+gamma f+delta h.                        (6)

If alpha,beta are not both zero, among the 74 distinct diagonal
positions of one large block at most one diagonal value vanishes.
The corresponding images of the remaining primitive idempotents
are independent, so the rank is at least 73. If alpha=beta=0
and gamma!=0, multiplication by (gamma f+delta h) contains fT
in its image, since its product with f is gamma f. Its rank
is therefore 297. In the last nonzero case it is a multiple
of h and has rank 222. Coefficient corrections to the directed
vector do not affect this action, since J_c^2=0.

For a map Ii->P_j, the image of any source vector under J_c
has dimension at most dim(Ii J_c)<=7 by (2). The preceding
rank bounds exclude every nonzero directed component of its
image. Thus the whole image lies in the coefficient row of P_j.
These rows have b=0, injective a, and (3) is right multiplication
by 1-x, restricted to T or I. It is injective because 1-x is a
unit. Section 3 now gives

    Hom_R(Ii,P_j)=0 for all i,j.                        (7)

This is an actual Hom vanishing, rather than a conclusion from
injectivity or projective-dimension heuristics.

## 5. The first source U has the same vanishing

We use the actual coefficient normal form of U from the opposite-
corner pushout. Write its projective heads as P0,C,D,Y1,...,Ym.
Its relations give, for coefficient parameters eta at vertices
one or two,

    D eta=C h eta+Y_m f eta+P0 r eta,
    C(1-f)T=0,
    Y_i z=Y_(i-1) f       (2<=i<=m).                    (8)

The coefficient part U J_c consequently has vertex spaces

    vertex0: T_(P0) + (fI)_C + sum_i I_(Y_i),
    vertex1: T_(P0) + (fT)_C + sum_i T_(Y_i),
    vertex2: [T_(P0)+(fT)_C+sum_i T_(Y_i)]
                  /span{Y_i z-Y_(i-1)f:2<=i<=m}.         (9)

The a map in (9) is inclusion. The map aa'-ac is right
multiplication by 1-x before the terminal quotient. It is
injective on vertex zero. Indeed every Y_i input in (9) has
augmentation zero, as does its product with 1-x. A nonzero
linear combination of the terminal relations has a nonzero
f-augmentation in one of the distinct blocks 1,...,m-1.
Hence no such combination is an image. After its coefficients
are zero, invertibility of 1-x kills all remaining parameters.

It remains to justify that a map Ii->U has coefficient image.
At vertex zero a noncoefficient vector has a P0 head, giving
coefficient-action rank d. At vertex one its directed part
is a combination of P0 a,P0 b, with rank at least 73 as above.
At vertex two write the directed part as a combination of the
four P0 terminal paths, C,D, and the Y heads. Acting by J21(t)
and using the independent vertex-one rows in (9) gives

    P0 row: (alpha+beta x+gamma f+delta h+lambda_D r)t,
    C row:  (lambda_C f+lambda_D h)t,
    Y_m row: (lambda_m+lambda_D f)t,
    Y_i row: lambda_i t       (i<m).                    (10)

If a Y_i coefficient with i<m is nonzero, the rank is at least
d. If lambda_m!=0, the Y_m row has rank at least d-297.
If lambda_m=0 but lambda_D!=0, that row has rank 297. If both
vanish but lambda_C!=0, the C row has rank 297. In the remaining
case a nonzero directed vector has the P0 multiplier (6), whose
rank is at least 73. Thus every noncoefficient vector again has
coefficient-action rank greater than seven.

Equation (2) excludes such vectors from the image of any Ii map.
Its image is therefore in (9), which satisfies all hypotheses
of Section 3. We conclude

    Hom_R(Ii,U)=0.                                      (11)

The argument works for every positive m and uses the actual
terminal relations, including their nonzero f-augmentations.

## 6. The exact additional targets and their lifts

The attached row A embeds in P1, X embeds in P2, and R0 embeds
in P0. Equation (7) therefore gives

    Hom_R(Ii,A)=Hom_R(Ii,X)=Hom_R(Ii,R0)=0.               (12)

There is also a supplied literal monomorphism Ytilde->U:
the kernel of psi_0:U->A is R0+Ytilde, with graph embedding

    (r,y)->class(P0 r-C f nu(r)+y).

This is Section 3 of the actual A-kernel construction
[A-APPROXIMATION-AND-DEGREE-OBSTRUCTION.md](2026-10-25-032359-the-identity-domain-construction-has-incompatible-projective-dimension-bounds.md).
Consequently (11) implies

    Hom_R(Ii,Ytilde)=0.                                 (13)

The same argument gives Hom_R(Ii,C_A)=0 from C_A subset U^(m+1),
although only the lifts in (11)--(13) are needed below. All these
vanishings extend to arbitrary finite direct sums D of the Ii.

In particular every D map into the targets of the actual full
R0, X, U and Ytilde presentations lifts: it is zero. These are
the precise additional source checks required by changing the
identity second domain. No general assertion that maps from an
injective lift through projective covers is used.

## 7. Actual defects and global-dimension conclusion

Equations (5) and (7) compute the outgoing defects exactly:

    Hom_R(D,R)=0,       h(D,Z)=h(D,S2)=0,
    beta(D)=gamma(D)=0.                                 (14)

Thus the actual basic six-object determinant is

    -[m+3-2d+beta(D)+(d-1)(1+gamma(D))]
        =-(m+2-d).                                     (15)

The choice m=d-1 gives -1. This numerical eligibility does not
settle the homology. For that, (11)--(13) satisfy exactly the
zero-A-map case of the independently assigned constructing
criterion
[EVALUATOR-LOOPS-AND-SECOND-DOMAIN-RETURNS.md](2026-10-25-043247-second-domain-maps-give-exact-evaluator-loops-and-kernel-returns.md),
Section 6 (not an independent audit of that note).

Here is the resulting map-level consequence. The old first-W
maps E_D^(m+1)->A remain a full minimal approximation, because
D->A is zero and all W maps/lifts are unchanged. Its sourcewise
kernel is H_D(C_A): independence of its first-W head classes
forces every evaluator map into the kernel to have zero scalar
operator. The radical correction blocks remain the old W->U
maps, since D->U is zero. All other retained sources are inflated.

The full U, X and R0 presentations remain full by (11)--(12).
The literal extension

    0->H_D(R0)+H_D(Ytilde)->H_D(C_A)->H_D(U)^m->0

is exact by the same actual projective lifts into U, and (13)
preserves the full short Ytilde cover with projective dimension
at most one. Under finite global dimension put a=pd H_D(A),
r=pd H_D(R0), and u=pd H_D(U). The unchanged full presentations
give r>=a+1>=2 and u>=r+2. The minimal A cover gives
pd H_D(C_A)=a-1, while the displayed extension implies

    u<=max(a-1,r+1,2)=r+1,

a contradiction. Hence every nonzero finite injective identity
second domain in the stated fixed-first-source construction has
infinite global dimension, for every positive m. This includes
all three indecomposable injective choices and all their finite
direct sums. It does not classify arbitrary identity domains.

## Provenance

Promoted by /root from the frozen constructing proof. Original SHA256: `2fc1a205004b7120202b110b806e596ac66c2e6f0ae2fd81794ec06569cf5c3b`. No independent mathematical audit was performed.
