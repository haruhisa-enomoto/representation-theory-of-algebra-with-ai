# The three-leaf initial factor detects both the second and the third old cuts

Date: 2026-11-19T19:07:36+09:00
Agent: /root/transport (cochain representative), /root (factorization through the three-leaf module)
Status: proved/agent; no independent audit or owner check.

For the [three-leaf replacement of the old initial projective](2026-11-19-190736-tenth-cyclic-classes-between-two-opposite-satellites.md) use the following simultaneous representatives. In the framed star, Ī⊂X has central line ke₁, leaves 1,2,3 and zero source and sink. For l=4,5,6 let ǎ_l:S_l→Ī[1] be the cocycle supported on the arrow α_l to the center, with value e₁. The source-crossing cocycle is b_l:X→S_l[1]. Their composites ǎ_l b_l lift the three source-side second self-classes y_l.

Write g:X_old→Z for the old map supplying the sink framing. Normalize w=g(e₂) on the old central V-line in Z and recall g(e₁)=0. Choose b∈Z_center lifting the fixed transverse vector used in c_l. At each old leaf u=1,2,3 rescale the basis of Z_u so that its arrow sends 1 to b+s_u w. The reverse extension defining Z has nonzero projection to its I quotient on all these leaves, so the normalization is available.

Define a degree-one normalized cochain e:Ī→X by the following entries.

* For each u=1,2,3, take α_u on the leaf basis to s_u e₂ in X_center.
* For a center-to-sink radical element φ∈D Z_center, set e(φ,e₁)=φ(b) in X_sink.
* For a u-to-sink radical element ψ∈D Z_u with u=1,2,3, set e(ψ,1)=ψ(1) in X_sink.

All remaining entries are zero. With the convention (de)(x,y;m)=x e(y,m)−e(xy,m)+e(x,ym), the only potentially nonzero coboundary is on (φ,α_u;1). Its value is φ(s_u w)−φ(b+s_u w)+φ(b)=0. Neither a source input nor an outgoing sink arrow is possible. Thus e is closed.

For l=4,5,6 the composite e ǎ_l has precisely the values e ǎ_l(φ,α_l;1)=φ(b). These are the defining cochains c_l:S_l→X[2]. Hence already on normalized cochains

    e ǎ_l=c_l,       e(ǎ_l b_l)=c_l b_l=d_l.

The three d_l form a basis of Ext³(X,X). In particular e represents a nonzero class. It spans Ext¹(Ī,X), as can also be seen from the two-dimensional Ext¹_D(I,X_old) mapping onto the one-dimensional Ext¹_D(I,Z) in the old-star/sink fiber, with no preceding Hom(I,Z). Thus if the satellite side of an initial Ī⊗DY leg is scalar, the three pure initial coordinates read all three old third marks into their respective first-residual rows. This is an injectivity assertion on this component of the ordinary-cut first comparison. Other multidegrees can share rows when additional mixed coordinates are enabled.
