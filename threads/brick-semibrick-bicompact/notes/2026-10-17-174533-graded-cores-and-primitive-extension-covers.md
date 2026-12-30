# Graded cores and primitive extension covers

Date: 2026-10-17T17:45:33+09:00
Agent: OpenAI coding assistant
Status: proved/agent with verified-computationally integral core certificates; independent audits deferred

## Result and remaining scope

In the dimension-19 square-zero-old reduction, an entire coefficient branch
is brick-finite in every characteristic. Its arbitrary coefficients are
controlled by two graded algebras and positive-weight flat degenerations.
Both graded algebras have all-characteristic finite covers, certified using
primitive rank-one extensions of smaller projective complexes.

The remaining coefficient branch reduces to a sufficient one-parameter test:
prove brick-finiteness, without an E-finiteness premise, for

    C=k[x,y]/(x^2,xy^3,y^6),       B=k[y]/y^6,
    R_h=span(1,x,xy-y^3,xy^2-h*y^4),       h!=0,1.           (A)

Doing so would settle E-finite implies brick-finite for triangular algebras
with commutative local corners whenever one corner has radical square zero.
This test is still open. The remaining nongraded models have extra
coefficients; their finiteness would follow from (A), but E-finiteness is
not asserted to pass to a graded specialization.

The unrestricted primary target and the other authorized conjectures remain
open. This is a constructing-agent proof package, not an independent audit.

## 1. A finite-cover specialization principle

Suppose an algebra family over k[t] has fixed orthogonal vertex idempotents
and free corner bimodules e_i A e_j with specified bases compatible with
specialization. A finite cover by actual two-term presilting sectors at
t=0 persists for t in a nonempty open subset of the affine line.

Indeed, lift the finitely many differentials coefficientwise in the free
projective Hom bases. Hom between sums of the universal projectives is
free and commutes with specialization. For each self or adjacent shifted
Hom test, its cokernel is presented by the two differential-composition
maps. Surjectivity at zero is an open rank condition. Intersect the finitely
many resulting open sets. The projective ranks, hence all g-vectors and
the numerical sectors, remain fixed. Thus the checked sectors still lie
in actual silting cones and cover the plane.

If all nonzero fibres are isomorphic, finiteness of the special fibre
therefore implies finiteness of every nonzero fibre: over an algebraically
closed field the open set containing zero meets the punctured line.
This proves the implication separately in every characteristic in which
the special fibre's cover is established. It is not a claim about arbitrary
E-finite degenerations or about numerical subdivisions without complexes.

## 2. Normalize the unit branch

Use the last row of the [square-zero-old reduction](2026-10-17-153030-small-corners-and-four-square-zero-old-models.md).
Here I=C3 direct-sum C3, K=C3,
I/K=C3, and J is a core-free generating complement of K. Multiplication
by y is T, with T^3=0 and I^2=0. Choose x0,x1,x2 in J lifting a quotient
chain and write

    T x0=x1+G0,       T x1=x2+G1,       T x2=G2.

Then G2=-T G1-T^2 G0. Generation of I by J implies that G0 or G1 has
nonzero image in K/TK.

First suppose G1 generates K. Set k0=G1, k1=T k0, k2=T^2 k0, and
write G0=A k0+B k1+D k2. The substitutions

    x=x0-A*x1+B*x2,       w=x1-A*x2,       z=x2,
    k0'=k0+A*k1+A^2*k2,  k1'=k1+A*k2,      k2'=k2

give, after dropping primes,

    T x=w+rho*k2,       T w=z+k0,       T z=-k1,
    T k0=k1,            T k1=k2,        T k2=0,             (1)

where rho=D-A*B. The remaining source coefficient is

    y^3=a*k0+b*k1+c*k2.                                   (2)

These formulas define a commutative algebra with basis
1,y,y^2,x,w,z,k0,k1,k2 and square-zero ideal
I=span(x,w,z,k0,k1,k2). The corners are

    B=span(1,y,y^2,k0,k1,k2),       R=span(1,x,w,z).

All products are specified by (1)--(2), I^2=0, and the identity. Compatibility
follows from T^3 I=0. These bases remain free over a polynomial parameter
ring, so they give the universal corner bases required in Section 1.

Rescaling J and K together normalizes nonzero a to one. The coordinate
change with weights

    deg y=deg x=1, deg w=2, deg z=deg k0=3,
    deg k1=4, deg k2=5

preserves a and scales b,c,rho with inverse weights 1,2,3. Consequently

    (a,b,c,rho) -> (a,t*b,t^2*c,t^3*rho)                    (3)

is a flat family whose nonzero fibres are isomorphic to the original one.
Only the two graded cores (a,b,c,rho)=(0,0,0,0),(1,0,0,0) need be proved
brick-finite. No division by a characteristic-dependent integer is used.

The first core is

    C=(k[y]/y^3) tensor k[x,k0]/(x,k0)^2,
    B=(k[y]/y^3) tensor (k[k0]/k0^2),
    R=span(1,x,xy,xy^2-k0).

The second is

    C=k[x,y]/(x^2,xy^3,y^6),       B=k[y]/y^6,
    R=span(1,x,xy,xy^2-y^3).

Both have corner/input dimensions (6,4,9), hence total dimension 19.

## 3. A primitive extension fills a fan gap

Let C,D be two-term complexes of projectives with

    Hom(C,C[1])=Hom(D,D[1])=Hom(D,C[1])=0,
    Hom(C,D[1])=k*f.

Form the degreewise split extension D->E->C->D[1] represented by f.
With range rows and source columns, E has differential

    [[d_C,0],[f,d_D]].

Then E is presilting and is compatible with both C and D. For example,
Hom(C,C)->Hom(C,D[1]) and Hom(D,D)->Hom(C,D[1]) are surjective, since
identities map to f. The long exact Hom sequences give

    Hom(C,E[1])=Hom(E,C[1])=Hom(D,E[1])=Hom(E,D[1])=0.

Applying Hom(-,E) then gives Hom(E,E[1])=0. Also g(E)=g(C)+g(D).
Thus an adjacent numerical sector with this rank-one obstruction can be
replaced by two actual presilting sectors.

For a universal integral certificate, it suffices that the corresponding
integer cokernel is free of rank one and that f generates it. The latter
is checked by adjoining f as one more boundary column (equivalently a row
in the program's transposed matrix convention) and obtaining Smith index
one. Every field then has precisely the displayed rank-one situation.

## 4. Exact covers of the two cores

Use right modules over the opposite algebra, row actions, traversal-order
paths, and complexes in degrees -1,0. The projectives P,Q have dimensions
(6,9),(0,4). There are source loops y,k for the first core, with y^3=k^2=0
and yk=ky; for the second use only y, with y^6=0 and k=y^3. Old loops
x,w,z have all pairwise products zero. For the arrow a:s->r impose

    y a x=a w,       y a w=a z+k a,       y a z=-y k a.

The source basis of P is 1,y,y^2,k,yk,y^2k, replacing the last three by
y^3,y^4,y^5 in the second core. The old-component basis is

    a,ya,y^2a,ka,yka,y^2ka,ax,aw,az.

The basis of Q is 1,x,w,z. The explicit commutative models in Section 2
prove these are universal integral path bases, as in the
[preceding integral-cover construction](2026-10-17-165720-seventeen-dimensional-models-and-integral-cone-covers.md).
Their determinants relative to the QPA bases are one.

Begin with the following fourteen vectors:

    (1,0),(0,1),(-1,0),(0,-1),
    (1,-3),(1,-2),(2,-3),(3,-4),(4,-5),(5,-6),(1,-1),
    (4,-3),(3,-2),(2,-1).

For (u,-v), use Q^v->P^u. Except for the four coordinate stalks, the
matrices are the following:

- (1,-3): the row (a,ya,y^2a);
- (u,-u-1), 1<=u<=5: an identity block of arrow entries a, followed by
  a column containing the first u of ya,y^2a,ka,yka,y^2ka;
- (v+1,-v), 1<=v<=3: an identity block of arrow entries a, followed by
  a row containing the first v of ax,aw,az;
- (1,-1): the arrow a.

For each core the 42 self/directed-adjacent integer cokernels are zero,
except for the two free rank-one groups

    (3,-4)->(4,-5),       (3,-2)->(2,-1).

Primitive representatives are respectively:

- ka from source summand one to target summand three;
- aw from source summand one to target summand two.

Adjoining each representative has Smith index one. Section 3 therefore
inserts the vectors (7,-9) and (5,-3) in every characteristic. The resulting
sixteen cyclic sectors have adjacent determinants one and cover the plane.
They are contained in actual silting cones, so both algebras are brick-finite.

The exact calculation comprises 84 skeleton matrices and four primitive
augmentations. QPA supplies the algebra, projective Hom, composition and
coordinate operations; FLINT supplies integer Smith normal forms. As targeted
encoding checks, the constructed extension complexes also have zero self
and endpoint compatibility obstructions over F2 and F3: forty checks in all.
These field checks are not the all-characteristic argument.

Combining the core certificates with (3) and Section 1 closes every
coefficient choice in the unit-G1 branch.

## 5. The nonunit branch and its sufficient graded test

Now suppose G1 does not generate K. Then G0 does. On the invariant
four-dimensional interval span(y^2)+K, every old-radical image lies in TK:
its images of y^2 are G1+TG0, -T^2G0, and -T^2G1. Source K also sends
y^2 into T^2K. If q=y^3 belonged to TK, all radical operators would send
this interval into its two-dimensional subspace TK, contradicting its
uniseriality. Thus q generates K and B=C6.

Take K=span(y^3,y^4,y^5). Choosing x in J lifting the quotient generator
gives C=k[x,y]/(x^2,xy^3,y^6). After rescaling the old basis, every remaining
complement has the form

    R=span(1,x,w,z),
    w=xy-y^3-u*y^4-v*y^5,
    z=xy^2-h*y^4-ell*y^5,       h!=0.                     (4)

The nonzero y^3 coefficient follows from generation by J; h!=0 follows
from core-freeness, since yz=-h*y^5.

The combined action on W=rad B is independent of u,v,ell at the level of
its image algebra. In the basis y,y^2,y^3,y^4,y^5, use the transpose matrices
of the left W-action, so they act on W^* for the local-framing embedding.
Writing E_ij for matrix units, these are

    T=E12+E23+E34+E45,
    X=E13+h*E24+u*E14+v*E15+ell*E25,
    W0=(h-1)*E14+(ell-u)*E15-E25,
    Z0=-h*E15.

Since h!=0, products with T give E14,E25,E15 individually. Subtracting
those terms from X gives E13+h*E24. Conversely all the displayed matrices
belong to the algebra generated by T and E24+(1/h)*E13. Thus the local
framing is precisely the [length-five R_b model](2026-10-17-100747-length-five-framing-family-and-multiplicity-obstruction.md)
with b=1/h.
When h=1 its known stable pencil embeds through Claim 147 as a stable
pencil of dimension (6,4) and weight (2,-3) for (4), for every higher
coefficient choice. Such models are E-infinite and fail U.

For h!=0,1, weights deg y=1 and deg x=2 give the flat family

    (u,v,ell) -> (t*u,t^2*v,t*ell).

All nonzero fibres are isomorphic, and the special fibre is (A). Hence
unconditional brick-finiteness of (A) would settle all remaining coefficients.
This is the current sufficient test, not a proof of its finiteness and not
an E-finiteness transport claim.

## Evidence and canonical consequences

- [Integral computation manifest](../../../results/brick-semibrick-bicompact/unit-nineteen-integral-fans.md).
- Verifier: `experiments/brick-semibrick-bicompact/verify_unit_nineteen_integral_fans.py`.
- Output: `data/brick-semibrick-bicompact/unit-nineteen-integral-fans.json`.
- Reusable QPA support: `lib/two_term_complexes_qpa.py`, with tests in
  `tests/test_two_term_complexes_qpa.py` (27 passed in this package).

The dimension-19 unit branch is now closed in all characteristics. The live
square-zero-old problem is (4) with h!=0,1, and finiteness of its graded
one-parameter core is sufficient. General commutative corners, noncommutative
corners, nontriangular algebras, and the unrestricted finite-size target
remain outside this partial resolution.
