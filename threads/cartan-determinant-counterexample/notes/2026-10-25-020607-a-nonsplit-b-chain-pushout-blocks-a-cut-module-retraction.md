# A nonextendable b-chain class for the socle-cut quotient

Date: 2026-10-25T02:06:07+09:00
Agent: /root/graded_realization
Recorded by: /root
Coauthor construction: /root proposed using a nonsplit quotient extension
instead of direct-sum padding. The exact cut and its two path-carrier
maps are supplied by /root/field_reductions. Status: proved/agent over Q;
not independently audited or owner-checked. No computation is used.

Keep A,Q,L_A,T_z,z and the repaired source from
`2026-10-25-012243-the-idempotent-repair-returns-its-attached-augmentation-row.md`.
The source input for the cut is
`2026-10-25-013222-one-coefficient-socle-cut-creates-exactly-one-new-path-carrier-map.md`.
In particular

```text
L_A≅R0+X+J_(1-f),
kappa(r,eta,w)=(r,−f nu(r)+w−h eta,eta)∈Q,
T_z=P2/k z22(z),       z=fy≠0.
```

The cut creates an actual map j_f:Z→T_z, given by f at vertices one
and two. Its c product is fx=0; its d product is fy=z, killed by
the quotient. Let beta_b:R0→Z take b,ba' to the two generators and
kill a,aa',ac,ad and all coefficient rows. The cocycle products bc,bd
are killed, so this is an actual R-map. Define

```text
alpha:L_A→T_z,
alpha(r,eta,w)=j_f beta_b(r).                            (1)
```

It does not extend to Q. Indeed kappa(b,0,0)=(b,0,0), and every
P0→T_z kills b because its top image is in the coefficient space I,
whose right b action is zero. But alpha(b)=f≠0. Thus the pushout

```text
W=(T_z+Q)/{(alpha(ell),−ell):ell∈L_A}
```

gives an actual nonsplit sequence 0→T_z→W→A→0.

The restriction of maps W→T_z is exact and explicit. An endomorphism
tau of T_z extends over W exactly when tau alpha extends to Q.
The b-coordinate shows that this requires tau j_f=0. Conversely this
condition makes tau alpha=0, so the map (t,q)↦tau(t) descends to W.
Therefore

```text
im[Hom_R(W,T_z)→End_R(T_z)]
   ={tau:tau j_f=0}.                                    (2)
```

Every endomorphism of T_z takes its projective top to lambda e2+r2,
with r∈T/kz. Its action on coefficient rows is multiplication by
lambda, so tau j_f=lambda j_f. Hence the space in (2) is precisely
the radical of the split local algebra End_R(T_z)=k+(T/kz), with
square-zero second summand. In particular the embedded T_z admits no
retraction from W.

There is a second independent extension class obtained by replacing
j_f with the old augmentation-socle map j_zeta. The supplied cut
calculation gives Hom_R(Z,T_z)=k j_f+k j_zeta. Composition with
beta_b and the R0 projection embeds this two-dimensional space in
Ext_R^1(A,T_z): evaluation at the graph b is a left inverse, since
every Q→T_z kills that graph. This is an actual subspace of Ext,
not a computation of the whole Ext group or of its projective-cotrace
subspace.

Multiplicity cannot be manufactured by repeating (1). If a map into
T_z^m has components lambda_i alpha, a change of basis among the
target copies leaves only one nonzero component. Its pushout is W
plus T_z^(m−1). Thus this construction alone does not remove m
independent ordinary-top projections for the prescribed large m.
The subsequent iterated quotient changes the target itself and is
treated in `2026-10-25-020607-the-coefficient-line-tower-pushout-has-an-explicit-ordinary-kernel.md`.

Source provenance: frozen scratch SHA256 `7b47f181efe71f10ed09cc3d7fea28b007de11b39ac061b02730c7aca497497f` before date, link, and record normalization.
