# A three-dimensional probe excludes every diagonal first-syzygy map

Date: 2026-09-09T08:50:19+09:00
Agent: /root/boundedness_construction, with the N_2 probe and universal
strengthening proposed by /root
Status: proved/agent; independent analytical audit complete
Scope: every field and m>=5. All coefficients and all diagonal maps are
allowed; no prescribed frame embeddings or total-cokernel restriction is
used. Arbitrary maps between different colours are not covered.

Complementary to [odd-syzygy count bound](2026-09-09-084921-a-three-dimensional-probe-bounds-all-odd-syzygy-middles.md),
which permits all maps and gives a count bound for arbitrary positive
odd syzygies. The diagonal result here has NO multiplicity bound.

## 1. Exact statement

Put p=m-2>=3, q=p+1, D=p+q and

    B=k[x,y]/(xy,x^p-y^q), A=B^(tensor m), Y=B/(x-y).

Let U_i have B at factor i and Y in the other factors, E_i=rad U_i,
and M=P direct-sum direct-sum_i (Omega E_i)^(r_i), where P is any
finite projective module and the multiplicities r_i are arbitrary.
Let C_i have B/xB at factor i and B/yB elsewhere. Choose ARBITRARY
finite-module maps

    f_i:M->E_i

whose restriction to every Omega E_h summand is stably zero for h!=i.
There are no conditions on the components Omega E_i->E_i or P->E_i.

There is no common finite module L and collection of arrows B_i:M->L
such that, for every i,

    ker B_-i ~= C_i,
    coker B_-i ~= E_i,
    pi_i B_i=f_i,

where B_-i:M^(m-1)->L is the map omitting B_i and pi_i:L->E_i is
the chosen cokernel map. This remains true if the total map from M^m
has arbitrary cokernel. In particular it excludes every earlier
scalar, all-coordinate, pure-axis, and radical-coefficient diagonal
family in one statement.

## 2. The probe and elementary one-factor computations

Set

    N=B/(x-y^2) ~= k[y]/(y^3), with x=y^2.

The pair

    u=x-y^2, v=x^(p-1)+y^(q-2)

satisfies uv=0. The ideal vB has dimension3: it is spanned by
v, yv, and the common socle element x^p=y^q. The quotient B/uB
has dimension3. Hence ann(u)=vB and ann(v)=uB, and N has an exact
minimal rank-one resolution with alternating maps u,v.

Since N is the Frobenius quotient k[y]/(y^3), it is self-dual as a
B-module. Thus Ext_B^n(k,N) is one-dimensional in EVERY degree,
by duality from Ext_B^n(N,k) and the minimal rank-one resolution.

Let xi_x,xi_y be the two degree-one classes of k represented by
the length-two modules K_x,K_y on which only the indicated variable
acts nontrivially. The resolution of N applied to K_x has alternating
maps epsilon,0, so dim Ext^n(K_x,N)=1 in every degree. Applied to
K_y, both maps are zero, so dim Ext^n(K_y,N)=2 in every degree.
Here duality uses the self-duality of both length-two modules.

In a source extension 0->k->K->k->0 let r_n be the rank of the
connecting action on Ext^n(k,N), and put r_(-1)=0. Exactness says
dim Ext^n(K,N)=2-r_(n-1)-r_n. Therefore

    xi_x has rank1 in even degrees and0 in odd degrees;
    xi_y acts as zero in every degree.                  (1)

The class of 0->k->Y->k->0 is eta=xi_x+xi_y. Hence source pullback

    beta_n^Y:Ext_B^n(k,N)->Ext_B^n(Y,N)

has rank1 for even n and0 for odd n, including degree zero.

The minimal rank-one resolution of Y has maps

    u_Y=x-y, v_Y=x^(p-1)+y^(q-1).

On N these act as y^2-y and0. Thus Ext_B^n(Y,N) has dimension1
in every degree: the even groups are represented by the socle y^2,
and the odd groups by the top quotient N/yN.

Crucially, the ENTIRE Ext_B^1(Y,Y) action on Ext_B^*(Y,N) is zero.
It suffices to check the unit factor class alpha, since all other
classes are its module multiples. Its comparison maps alternate

    1, w=x^(p-2)-y^(q-2),

using (x-y)w=x^(p-1)+y^(q-1). In even degree the coefficient1
sends the socle representative to zero in the odd top quotient.
In odd degree w acts as zero on N. For p>=4, both its monomials
vanish in k[y]/(y^3). For p=3 it is exactly x-y^2, again zero.
Therefore

    Ext_B^1(Y,Y) Ext_B^n(Y,N)=0 for every n>=0.           (2)

No characteristic restriction occurs. At p=3 the partner v itself
acts as y^2 on N; the proof never assumes v acts as zero on N.

## 3. A target annihilating every self-extension direction of U_i

Fix a colour j and let

    T_j=N at factor j, B in all other factors.

The x,y actions on N have ranks1 and2. Applying the alternating
resolutions of B/xB and B/yB therefore gives zero positive Ext
into N. Since B is injective and tensor Kunneth applies,

    Ext_A^n(C_i,T_j)=0 for all i and n>0.                 (3)

We have dim Ext_A^n(k,T_j)=1 in every degree. For i=j, positive
Ext(U_j,T_j) vanishes; for i!=j,

    dim Ext_A^n(U_i,T_j)=c:=D*2^(m-2)

in every degree n>=0. Indeed factor i contributes Hom(B,B) of
dimension D, the m-2 other free-target factors contribute
Hom(Y,B) of dimension2, and factor j contributes Ext^n(Y,N) of
dimension1. By the one-factor comparison above, the source map

    beta_i,n:Ext_A^n(k,T_j)->Ext_A^n(U_i,T_j)

has rank1 in even degrees and0 in odd degrees, when i!=j.

Every class in Ext_A^1(U_i,U_i) acts as zero on Ext_A^*(U_i,T_j)
for i!=j. Its unit generators come from the Y factors s!=i. The
factor j direction acts as zero by (2); every other direction maps
into a free/injective target B factor and therefore acts as zero.
Arbitrary module coefficients preserve this vanishing.

## 4. Every diagonal map kills the large source-LES image

The source inclusion u_i:E_i->U_i induces a surjection

    Ext_A^1(U_i,U_i)->Ext_A^1(E_i,U_i).                  (4)

For clarity, the next connecting map is followed by
Ext_A^2(k,U_i)->Ext_A^2(U_i,U_i), which is injective. This last
map tensors the one-dimensional socle inclusions
Ext_B^n(k,Y)->Ext_B^n(Y,Y) in each Y factor; the free factor
contributes only degree zero. This proves (4), independently of
the full normal-form statement in the preceding note.

Consequently, for ANY map f_i:Omega E_i->E_i, its composite u_i f_i
is stably the restriction of a class alpha_i in Ext^1(U_i,U_i).
By naturality, on the subspace

    A_i,n=im[Ext_A^n(U_i,T_j)->Ext_A^n(E_i,T_j)],

the f_i action is the restriction of the alpha_i action. Section3
shows it is ZERO for i!=j, in every degree. This is the key point:
coordinate corrections, radical coefficients, and arbitrary other
representatives of the diagonal class cannot alter this vanishing.

The source long exact sequence gives, for n>=1,

    0 -> A_i,n=coker beta_i,n -> H_i,n=Ext_A^n(E_i,T_j)
      -> K_i,n+1=ker beta_i,n+1 ->0.

For i!=j its dimensions are

    n even: dim A_i,n=c-1, dim K_i,n+1=1;
    n odd:  dim A_i,n=c,   dim K_i,n+1=0.

Thus dim H_i,n=c for all n>=1. Every component Omega E_i->E_i
kills the SAME subspace A_i,n. Their combined Ext map therefore
still has kernel containing A_i,n, independently of r_i. The other
colour components and projective summand induce zero positive Ext.
Consequently its rank
h_i(n)=rank Ext_A^n(f_i,T_j) satisfies

    h_i(n)<=1 if n is even,
    h_i(n)=0  if n is odd,                              (5)

for every i!=j. No square-zero assertion is required.

For colour j, positive Ext(U_j,T_j)=0 gives
dim H_j,n=dim Ext_A^(n+1)(k,T_j)=1. Therefore its adjacent-rank
defect is at least -1, simply because ranks are nonnegative:

    h_j(n-1)+h_j(n)-dim H_j,n >= -1.                    (6)

For every other colour, (5) gives the upper bound

    h_i(n-1)+h_i(n)-dim H_i,n <= 1-c < -1, n>=3.        (7)

Here c=D*2^(m-2)>2; at m=5 it is56.

## 5. The exact common-arrow identity makes this impossible

We recall the required identity so that this proof does not depend
on a scope interpretation of an earlier numerical obstruction.
Suppose the common arrows of Section1 existed. Put R_i=im B_-i.
From 0->C_i->M^(m-1)->R_i->0 and (3),

    Ext_A^n(R_i,T_j) ~= Ext_A^n(M^(m-1),T_j), n>=2.

The sequence 0->R_i->L->E_i->0 then computes dim H_i,n as the
sum of a cokernel dimension in degree n-1 and a kernel dimension
in degree n, for n>=3. Let D_n be the full Ext map

    Ext^n(L,T_j)->Ext^n(M,T_j)^m.

Deleting coordinate i decreases its rank by the dimension of
im D_n intersect coordinate i. That dimension equals h_i(n):
ker of the omitted Ext map is the image of Ext^n(E_i,T_j), and
the remaining coordinate B_i^* sends it to the image of f_i^*.

Subtracting the two cokernel/kernel formulas for any colours i,j
therefore gives the exact equality

    dim H_i,n-dim H_j,n
       =h_i(n-1)+h_i(n)-h_j(n-1)-h_j(n), n>=3.

Equivalently all adjacent-rank defects in (6)-(7) must agree.
Their disjoint bounds contradict this equality. This proves the
theorem for every choice of diagonal maps.

## 6. Consequences and exact remaining scope

The pure-axis family has genuine square-zero extension classes and
passes all tensor B/Y/Z tests for m>=6, as proved in the [square-zero partial-frame note](2026-09-09-084921-square-zero-colour-maps-and-an-unrepairable-partial-frame.md). Those statements remain true. The new three-dimensional
factor N detects the obstruction that these tests missed.

Every partial frame based on diagonal maps, including the revised
pure-axis beta embeddings, therefore has no repair that retains
the specified diagonal f_i and the required omitted kernels and
cokernels. The numerical success on the earlier targets does not
provide such a repair.

This does NOT exclude common middles with maps Omega E_h->E_i for
h!=i, different syzygy types, or other source/target pairings. It
does not settle Boundedness. No algebra computation or data output was used.

## Canonical implications

Claim 100 records this colour-diagonal exclusion for arbitrary
multiplicities alongside its all-map odd-syzygy count bound. Increasing
only the number of same-colour copies cannot produce the common diagram;
a construction using them must have nonzero stable cross-colour maps.
No full realization or classical resolution is asserted.
