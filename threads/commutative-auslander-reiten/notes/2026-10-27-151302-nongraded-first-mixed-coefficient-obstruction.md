# A nongraded obstruction for one free and one nonreflexive coefficient summand

Date: 2026-10-27 15:13:02 JST

Agent: /root/dg_realization; recorded by /root; root suggested extending the
argument to arbitrary numbers of free summands and testing syzygies.
Status: `proved/agent`, without independent audit or owner checking.
The stable End calculation used here is the preceding constructing proof
in [the free and nonreflexive coefficient note](2026-10-27-145619-free-and-nonreflexive-coefficient-summands.md); the coefficient resolution and its
ordinary End/Ext calculations retain their existing source provenance.

## Main statement

Let B and L=L_alpha be the recorded Jorgensen--Sega coefficient ring and
nonreflexive module, with alpha of infinite multiplicative order. Let R
be any finite free central commutative B-algebra. Every R action on a
module whose restriction to B is B direct_sum L satisfies

    Ext_R^1(N,N) is nonzero.                              (1)

The ring R need not have a grading or be a tensor product or a Frobenius
B-algebra. Thus projective curvature cannot make the first mixed
coefficient module rigid. The proof permits all cross maps, not merely
the monogenic action previously constructed.

There is also a useful restriction for N_B=B^p direct_sum L. On a local
R-component containing L, if the L-top has a nonzero image in N/m_R N,
then

    dim_k Ext_R^1(N,N)>=2.                                (2)

Consequently a rigid mixed action with one L must generate its entire
L-top from the free summands modulo m_B N. It must have p>=2 and

    2<=dim_k N/m_R N<=p.                                 (3)

This remaining case is not settled here.

## 1. A natural one-dimensional kernel

Use the coefficient presentation

    B=k[v,x,y,z]/(v^2,z^2,xy,vx+alpha*xz,vy+yz,
                 vx+y^2,vy-x^2),
    L=coker [[v,y],[alpha*x,z]].

Write p0=vx, q0=vy, r0=vz for the basis of soc B. The existing basis of L
is e1,e2 in its top and

    w1=x*e1,w2=z*e1,w3=v*e2,w4=x*e2,w5=y*e2,w6=z*e2

in its radical. Also v*e1=-alpha*w4 and y*e1=-w6; m_B kills every w_i.

The preceding calculation of Hom_B(L,B) gives its degree-one basis

    f=(v,y), h=(x,z),

and six arbitrary degree-two socle-valued maps. The degree-two maps
detect every nonzero top vector. On the radical, evaluation under f,h is

| vector | f value | h value |
|---|---|---|
| w1 | p0 | q0 |
| w2 | r0 | -alpha^(-1)*p0 |
| w3 | q0 | r0 |
| w4 | 0 | -alpha^(-1)*p0 |
| w5 | -p0 | -q0 |
| w6 | -q0 | 0 |

The kernel of this table is exactly k*(w1+w5). Thus, with kappa=w1+w5,

    K=ker(L to Hom_B(Hom_B(L,B),B))=k*kappa.              (4)

This is a natural kernel, so every B-endomorphism preserves it and every
map L to a free B-module kills it. On K, an endomorphism of L acts by its
scalar part, since the radical of End_B(L) kills rad L.

For N_B=B^p direct_sum L the evaluation kernel remains K. It is invariant
under every possible R action. If R is local, its residue field is k:
the scalar projection of the L block defines a unital k-algebra map
R to k. Therefore m_R kills K and

    K is contained in soc_R N and in m_B N.               (5)

The scalar projection is multiplicative even in the presence of free
summands. Its failure before projection is a map L to a free module
and back, and all such maps lie in rad End_B(L).

## 2. Coefficient tangent directions cannot ramify in such an action

Deleting the free B-summands gives the algebra map

    R to underline End_B(N)=underline End_B(L).

The preceding stable calculation gives

    underline End_B(L)=k direct_sum Jbar,
    Jbar^2=0, dim Jbar=8,

and the scalar map B/m_B^2 to this algebra is injective. If R is local,
its radical maps into Jbar, and hence m_R^2 acts as zero in this stable
endomorphism algebra. For b in m_B intersect m_R^2, faithfulness of the
stable scalar image therefore implies b in m_B^2. The reverse inclusion
is automatic. Consequently

    m_B intersect m_R^2=m_B^2,
    m_B/m_B^2 injects into m_R/m_R^2.                    (6)

This conclusion uses the single nonprojective indecomposable L. For
L^q with q>1 the semisimple stable End quotient becomes M_q(k), and
the image of m_R need not have square zero; (6) does not follow by this
argument.

Every k-linear tangent functional ell_B:m_B/m_B^2 to k therefore extends
to ell_R:m_R/m_R^2 to k. Extend ell_R to a k-derivation R to its residue
field by setting it zero on k. If chi:R to k is the residue map, then

    ell_R(ab)=chi(a)*ell_R(b)+ell_R(a)*chi(b).             (7)

## 3. Exact deformations supported on the natural kernel

Suppose that the image of the L-top in N/m_R N is nonzero. Choose a
linear map phi:N/m_R N to K whose restriction to that image is nonzero,
and also write phi for the resulting endomorphism N to K to N. Because
K is in soc_R N, this is R-linear. By (5), phi kills K, so phi^2=0.

For any extended tangent functional ell_R as in (7), define

    rho_t(a)=rho(a)+t*ell_R(a)*phi.                       (8)

This is an actual polynomial family of actions of the same R on the
fixed vector space. Indeed rho(a)*phi=phi*rho(a)=chi(a)*phi, so the
linear coefficient of the action equation is exactly (7), and its
quadratic coefficient vanishes because phi^2=0. Thus no projective
curvature term or higher lifting equation has been omitted.

Write the restriction of phi to the L-top as

    phi(e1)=c1*kappa, phi(e2)=c2*kappa,

with (c1,c2) nonzero. Restrict (8) to B. Its class in the L-to-L
summand of Ext_B^1(N,N) is represented on the two presentation relations
by

    ((c1*ell_B(v)+alpha*c2*ell_B(x))*kappa,
     (c1*ell_B(y)+c2*ell_B(z))*kappa).                   (9)

As ell_B ranges over the four coefficient tangent directions, the two
displayed coefficients range independently over k. The two resulting
cochains (kappa,0) and (0,kappa) are independent modulo boundaries.
Indeed the boundaries in this weight are spanned by

    (alpha*w1,w2), (w3,w5), (alpha*w4,w6).

The first component of (kappa,0) has a w5 coordinate unavailable in any
boundary, and the second component of (0,kappa) has an unavailable w1
coordinate. A linear combination can therefore be a boundary only if
both coefficients vanish.

Positive mixed Ext terms involving a free B-summand are zero, using
projectivity in the source and the recorded Ext_B^{>0}(L,B)=0 in the
target. Hence these are also independent classes in Ext_B^1(N,N).
Their R classes remain independent because restriction takes a split
R extension to a split B extension. This proves (2).

The free blocks are fully accounted for: phi may have values on their
tops, but the restrictions in (9) already detect two independent
classes. All other blocks in (8) satisfy the full R action equation
because phi is an R-map to the natural socle kernel.

## 4. Closing B direct_sum L by the cyclic alternative

Now let p=1 and suppose R is local. Put

    Q=N/m_B N=k direct_sum T, T=L/m_B L, dim T=2.

Every B-linear map L to B has image in m_B, and both diagonal scalar
characters of R on Q are its residue character. Consequently an element
a of m_R acts on Q only by a map from the free one-dimensional top to T.
Let U be the span of all its images. Then

    N/m_R N=Q/U,  U is a subspace of T.                  (10)

If U is proper in T, section 3 proves dim Ext_R^1(N,N)>=2. If U=T,
equation (10) makes N cyclic over R. It is not free over R: every free
R-module restricts to a free B-module, whereas B direct_sum L is not
free over B. Thus N=R/I for a nonzero proper ideal I.

For a commutative Artinian local ring, every such nonfree cyclic module
has nonzero first self-Ext. Applying Hom_R(-,R/I) to its presentation
gives

    Ext_R^1(R/I,R/I)=Hom_(R/I)(I/I^2,R/I).

The module I/I^2 is nonzero by Nakayama. A quotient of it is k, and a
copy of k embeds in the nonzero socle of R/I, so the displayed Hom group
is nonzero. This closes the remaining case and proves (1) for local R.

For a general finite free commutative B-algebra, decompose R by its
central local idempotents. Each nonzero factor is free over B, since it
is a projective summand over the local ring B. The unique component of
N containing the indecomposable B-summand L has coefficient form L or
B direct_sum L. In the first case its L-top survives and section 3
applies; in the second case the local argument just given applies.
The corresponding nonzero self-Ext is a direct summand of Ext_R^1(N,N).
This proves the stated nongraded result in full scope.

## 5. The remaining case with more free summands

For N_B=B^p direct_sum L, section 3 still applies if the L-top has a
nonzero image in the R-top. A rigid action must therefore send that
whole two-dimensional subspace into the radical of Q=N/m_B N. Its
R-top is then a quotient of the p-dimensional free top. It cannot have
dimension one, by the same cyclic nonfree argument. This proves (3).

There is no justified induction decreasing p. Let r=rank_B R and let
beta0 be the number of generators in a minimal R-free cover of N.
Restriction to B and comparison with a minimal B-free cover give

    (Omega_R N)_B
      =B^(r*beta0-p-2) direct_sum L_(alpha^2).            (11)

The free multiplicity need not decrease. More significantly, the
evaluation kernel used in (4) disappears on this first coefficient
syzygy. For L_a in the positive syzygy orbit, a degree-one dual basis
is f=(v,y), h_a=(x,(alpha/a)z). On the vectors w1,w5 their evaluations
are respectively

    (p0,q0), (-p0,-(alpha/a)*q0).

The remaining four columns have the independent coordinates displayed
in section 1, with the corresponding nonzero scale factors. Therefore
the evaluation map is injective on the radical when a is not alpha;
the top is still detected by the degree-two maps. In particular

    ker(L_(alpha^2) to L_(alpha^2)**)=0.                  (12)

Thus the proposed syzygy step loses the decisive natural socle kernel,
not merely its convenient basis. Equations (11)--(12) are a precise
boundary of this construction, not evidence that arbitrary p is closed.

The surviving nongraded candidates with q=1 must satisfy (3). Modules
with q>1 also escape the square-zero stable-image argument in section 2.
Those cases require new cross-block mechanisms or a different natural
defect; they are not consequences of the earlier Filt(L) obstruction.

## Evidence and scope

The symbolic stable End and dual-map calculations are in the preceding
constructing return
[the free and nonreflexive coefficient note](2026-10-27-145619-free-and-nonreflexive-coefficient-summands.md).
The existing canonical coefficient notes are

- `2026-10-27-135032-endomorphisms-and-self-extensions-of-the-nonreflexive-input.md`;
- `2026-10-27-135449-coefficient-filtrations-resist-all-finite-free-coupling.md`;
- `2026-10-27-135743-mixed-syzygy-extensions-and-obstructed-coefficient-lifts.md`.

Their algebra and resolution input comes from Jorgensen--Sega,
arXiv:math/0410257v2, local source
`references/items/arxiv/math-0410257v2/source/arxiv-source.tex`,
lines 297--320, 426--445, and 483--544. Those established inputs retain
their provenance without an independent recheck.

## Canonical implications

The first mixed coefficient class B direct_sum L is excluded over all finite free commutative extensions of B, without a grading or Frobenius hypothesis. Higher free multiplicity remains possible only under (3); higher nonfree multiplicity escapes the cotangent argument. No native calculation is used. This is not a counterexample or a universal ARC proof.
