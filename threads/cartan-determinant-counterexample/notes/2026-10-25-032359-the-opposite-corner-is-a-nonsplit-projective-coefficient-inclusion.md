# The opposite-corner right ideal and its row embedding

Date: 2026-10-25T03:23:59+09:00
Agent: /root/field_reductions
Recorded by: /root
The parent requested the actual coefficient module carried by the
surviving r-row relations. The original ordinary maps are the supplied
Gamma69 construction, with the opposite corner explicitly constructed
in the earlier note cited below. Status: `proved/agent` over Q, not
independently audited or owner-checked. No computation is used.

## 1. The original map is a monomorphism

Let R_old be the triangular-coefficient source and let

    Gamma=End_(R_old)(P0+P1+P2+J_e+Z+Q_f).

The object Q_f is the three-vertex chain with a,a' identities and
all other radical actions zero. Write f0=e22 in the old triangular
coefficient algebra, and f for the Gamma vertex corresponding to Q_f.
The actual opposite-corner map is

    r0:Q_f -> P0,
    chain basis at vertex j |-> z0j(f0),   j=0,1,2.        (1)

All three displayed vectors are nonzero. Thus (1) is injective at
each ordinary vertex, hence is a monomorphism of R_old-modules.
This is stronger than its previously used nonzero corner property.
The source and its arrow-linearity are constructed in
`2026-10-25-020607-two-distinct-cut-targets-have-the-required-path-map-and-projective-factorizations.md`.

Let h:P0->Q_f be the actual chain quotient. The source calculation
gives Hom(P0,Q_f)=k h, and the quotient kills the coefficient row,
so

    h r0=0,       r0 h!=0.                               (2)

In particular r0 is not a split monomorphism.

## 2. The right ideal rT is actually projective

Apply Hom_(R_old)(G_old,-) to (1). Postcomposition with a monomorphism
is injective, so left multiplication by r0 gives an injective map
of right Gamma-projectives

    f Gamma --r0-> e_P0 Gamma.

Pass to the specified lower one-point extension T0. The old right
projectives and these maps are unchanged, since their new right
column is zero. Finally apply the specified Morita amplification,
placing (1) in one chosen P0-copy i and the unique f copy. The same
map is now

    L_r:fT -> e_iT,       a |-> r a.                     (3)

It remains injective, either by the exact Morita equivalence or
entrywise by postcomposition with (1). Consequently

    rT=r(fT),       L_r:fT -> rT is an isomorphism,
    {a in fT:ra=0}=0,       Ann_right,T(r)=(1-f)T.        (4)

The full right annihilator statement follows from r=rf and the
injectivity on fT. Thus rT is an indecomposable projective right
T-module, with dimension s=dim fT=297 and End_T(rT)=k. Its minimal
projective presentation is simply the isomorphism in (4).

The epimorphism T->rT given by left multiplication has the explicit
split kernel (1-f)T. Its section sends ra to fa. This splitting
of an epimorphism is not a retraction of the inclusion rT subset T.

## 3. The embedded projective ideal has no complement

The small corner in the amplified algebra is still

    fT e_i=k h,       h r=0.                             (5)

If the monomorphism (3) split, its retraction e_iT->fT would be
given by left multiplication by an element of fT e_i. Equation
(5) rules out a retraction. Hence its actual cokernel C_i has
the minimal projective resolution

    0 -> fT --L_r-> e_iT -> C_i -> 0,
    pd_T C_i=1.                                         (6)

The map is radical because it joins distinct primitive vertices;
the cokernel cannot be projective, since that would split (3).

In fact

    (rT)^2=0.                                           (7)

For any a,b in T, the product r a r b uses only the corner
f a e_i between the two r factors, and this corner is k h by
(5). Thus every such product vanishes. Every right T-map T->rT
is left multiplication by its value at 1, which lies in rT;
by (7), it kills the embedded rT. In particular the inclusion
rT subset T has no right-T retraction either.

Equations (4) and (6)--(7) distinguish the useful projective lifting
property from the false direct-complement inference: rT is projective
as an abstract right module, but its displayed inclusion into the
regular coefficient row is nonsplit.

## 4. The actual relation image is rX, not the full r row

Let X=(I,T,T) be the ordinary radical of P2 in the current source.
Left multiplication by r gives the R-linear image

    rX=(rI,rT,rT).                                      (8)

Since r=rf and (3) is injective, its kernel on X is (1-f)X and

    rX is isomorphic to fX=(fI,fT,fT).                   (9)

The isomorphism is the literal map t->rt at each vertex. It respects
a,a' and the right x,y actions by associativity; the coefficient
ideal acts zero on both sides.

Although r belongs to the ambient augmentation ideal I, it does
not belong to rI: otherwise injectivity in (3) would put f in fI.
The quotient rT/rI is the augmentation simple. In particular

    dimvec(rX)=(s-1,s,s),
    0 -> rX -> J_(rT) -> S0 -> 0,                       (10)

where J_(rT)=(rT,rT,rT) is the full coefficient row. This sequence
is nonsplit because the a map of J_(rT) is injective, so
Hom_R(S0,J_(rT))=0. The terminal vectors r and w=ry are both
present in (8); its vertex-zero space contains rI, not all rT.

Neither inclusion into the coefficient row of R0=rad P0 splits.
Indeed maps between full coefficient rows are right T-module maps,
because a,a' identify the rows and x,y generate T. Thus every map
J1->J_(rT) is left multiplication by an element of rT and kills
the included r row by (7). Likewise every map J1->rX is left
multiplication by an element of rI and kills rX. Restricting a
putative retraction from R0 to its coefficient submodule J1 gives
one of these impossible retractions. Therefore

    rX subset R0 and J_(rT) subset R0
    have no R-linear retractions.                       (11)

This supplies the exact caution for the current kernel elimination:
the coefficient module is projective, but the surviving R-submodule
cannot be discarded by an ordinary direct-summand projection.

## 5. An optional explicit coefficient resolution of rI

Under (4), rI corresponds to fI=rad(fT). The augmentation simple
D=fT/fI has the actual length-four resolution supplied in
`2026-10-25-004405-an-actual-augmentation-simple-gives-the-required-finite-dimensional-coefficient-input.md`.
Let C_M denote the encoded projective corresponding to the old
retained object M. Transporting that resolution and truncating at
the radical gives

    0 -> (C_(J_e)+C_Z)^2
      -> C_P2^2+C_(J_e)+C_f
      -> C_P1^2
      -> C_P0+C_Z
      -> rI -> 0.                                      (12)

The last map is postcomposition by r0 with the actual radical cover
(h,j_Z):P0+Z->Q_f. In coefficient notation its entries are r h
and r j_Z. All earlier maps are the supplied actual coefficient
graph and projective-cover maps from that source resolution, followed
by the exact one-point/Morita transport; no matrix is substituted
for a resolution. Thus pd_T(rI)=3.

This optional coefficient resolution concerns the vertex-zero right
T-module in (8). It does not assert a finite R-resolution of rX or
Hom-exactness of a corresponding relative complex for the current
evaluator. Those remain separate homological obligations.

Source provenance: frozen scratch SHA256 `e74c61c65188d2b0bd2d5a339019f7158fb35fe71dd0881174c0a967b0821b42` before date, link, and current-status normalization.
