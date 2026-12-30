Date: 2026-09-09T11:23:29+09:00
Agent: Codex
Status: proved/agent; independent proof audit passed

# The new extension directions over a socle quotient

Let A be a split basic finite-dimensional algebra over k,
J=rad A, and I=ku⊂J a one-dimensional two-sided ideal with JI=IJ=0
and u=euf for primitive idempotents e,f. Put B=A/I. Work with finite-dimensional
right modules. Let U,V be B-modules. Write top_e V=(V/VJ)e and
soc_f U={x∈Uf:xJ=0}. These are vector spaces with their natural
endpoint endomorphism actions.

There is a natural exact sequence of End_A(U)-End_A(V) bimodules

0→Ext_B¹(V,U)→Ext_A¹(V,U) --a_I→
  Hom_k(top_e V,soc_f U).

The last arrow is not asserted to be onto. It records multiplication by u
in a middle extension: if 0→U→M→V→0 represents ξ, choose a lift m∈M
of v∈V and set a_I(ξ)(v mod VJ)=m u. This belongs to U because VI=0,
is independent of the lift because UI=0, factors through top_e V because
JI=0, and belongs to soc_f U because IJ=0. Identifying I with k by its
specified generator u fixes the scalar normalization of this map.

An extension is in the kernel precisely when MI=0, in which case it is
a B-extension. Inflation of Yoneda extensions is injective, since every
A-map between B-modules is B-linear and equivalence of these extensions
uses the same middle maps. Baer sum and scalar multiplication add and scale
the displayed u-actions (as follows directly from their pullback/pushout
definitions). Pushout at U and pullback at V compose this map with the
socle and top endpoint actions. Thus this is the asserted bimodule map.

## Projective-cover description of the image

Choose a minimal A-projective cover P→V, with kernel K⊂PJ. Since VI=0,
PI⊂K; since K⊂PJ and JI=0, KI=0. The quotient P/PI is a B-projective
cover of V, with kernel K/PI. Also

PI≅top_e V⊗k I≅top_e V⊗k S_f

via the fixed primitive system and generator u. Therefore the previous
sequence can equivalently be read from restriction

Hom_A(K,U)→Hom_A(PI,U).

Maps P→U restrict to zero on PI because UI=0, and the kernel consists
exactly of maps K→U factoring through K/PI. Quotienting by restrictions
from Hom_A(P,U)=Hom_B(P/PI,U) recovers the claimed exact sequence.
Its last image consists precisely of maps PI→U extending to K→U.

This description is independent of projective-lift choices: two lifts of
an endomorphism of V differ by a map P→K⊂PJ, hence give the same map
on PI because JI=0. The induced map on PI is the action on top_e V.
The corresponding pushout extension has u-action given by restriction of
its defining map K→U (with the usual sign chosen consistently in pushout).

## A second-extension obstruction inside the quotient algebra

Since KI=0, the exact sequence 0→PI→K→K/PI→0 is a sequence of
B-modules. Its Hom long exact sequence, followed by dimension shifting
along 0→K/PI→P/PI→V→0, defines

∂_I:Hom_k(top_e V,soc_f U)≅Hom_B(PI,U)→Ext_B²(V,U).

Explicitly, ∂_I sends l:PI→U to the pushout by l of the B-two-extension

0→PI→K→P/PI→V→0.

The preceding restriction description gives im a_I=ker ∂_I. Thus the
displayed sequence extends to an exact sequence through the Hom term,

0→Ext_B¹(V,U)→Ext_A¹(V,U)→Hom_k(top_e V,soc_f U)
  --∂_I→Ext_B²(V,U).

No subsequent exactness at Ext_B² is asserted here. Projective lifts of
endomorphisms of V give maps of the two displayed B-exact sequences,
and their action on PI is the intrinsic top action already checked.
Naturality of connecting maps and dimension shifting therefore makes
∂_I a bimodule map with the natural Ext_B² endpoint actions. Pushout in
U is natural as well. If Ext_B²(V,U)=0, a_I is onto. In general ∂_I
specifies exactly which top-to-socle actions can occur in A-extensions.

Surjectivity can fail even for Hom-separated simples. Take a loop t at
vertex 1, an arrow b:1→2, and relation t²=0; put I=k tb, U=S_2,
V=S_1. The target Hom_k(top_1 V,soc_2 U) is k. In every such extension
the source space has dimension one, so its square-zero t-action is zero.
Thus tb acts as zero and a_I is zero. This direct illustration was also
checked by the independent auditor and uses no representation-type assertion.

## The information retained by a finite quotient

Assume now that k is algebraically closed, B is representation-finite,
and U,V are nonzero indecomposable B-modules with Hom_A(U,V)=0. Their
endomorphism rings and indecomposability are unchanged by inflation.
By the [fixed-endpoint orbit theorem](2026-09-09-102525-fixed-endpoint-extension-orbits-and-nonuniseriality.md),
Ext_B¹(V,U) is uniserial as its endpoint bimodule: otherwise it would
give infinitely many indecomposable B-middle terms with these fixed
endpoints. The zero module is included as uniserial here.

Consequently, a detector for A with both endpoints annihilated by I must
have a_I nonzero. The quotient of its Ext space by the old, uniserial
Ext_B space embeds into Hom_k(top_e V,soc_f U), with actual endpoint
actions. In particular no detector of this kind exists if top_e V=0 or
soc_f U=0. This gives a finite list of possible endpoint pairs whenever B
is representation-finite; it does not prove that some pair in this list
works, or that a universal detector can always be chosen with both
endpoints annihilated by one common nonzero socle ideal.

If a_I(ξ)≠0, the associated middle term is not a B-module. If A is minimal
representation-infinite and Hom_A(U,V)=0, every nonzero ξ has indecomposable
middle term by the orbit theorem. Being outside mod B does not alone imply
faithfulness over A; other ideals may still annihilate the middle term.

## Neither the old part nor the new quotient needs to branch

The [audited nine-dimensional barbell](2026-09-09-094922-a-nine-dimensional-counterexample-to-whole-ext-detection.md) provides a direct illustration.
Use vertices 1,2,3, loops α at 1 and γ at 3, arrows β:1→2 and δ:3→2,
and relations α²=γ²=0. Take I=kγδ and B=A/I. The already established
pair has U=(R_2,R_2,0;β=id) and V=(0,0,R_2), with R_2=k[t]/t².
Both are annihilated by I and Hom(U,V)=0. Its entire extension space is

E=Hom_k(R_2,R_2),

where left α acts on the target by t and right γ precomposes by t.
The quotient relation γδ=0 means exactly that the bridge map g satisfies
g t=0. Hence

Ext_B¹(V,U)={g:g t=0}.

This is a two-dimensional subbimodule, uniserial for the left action and
annihilated by the right radical. The quotient E/Ext_B¹(V,U) is also
two-dimensional and uniserial for the left action, with right radical
zero. The activation map is determined by g(t), i.e. by the action of γδ
on a lift of the generator at vertex 3, and identifies that quotient with
Hom_k(top_3 V,soc_2 U)≅R_2 as a left module.

Nevertheless E itself is the regular module over k[α,γ]/(α²,γ²), with
two-dimensional first radical layer, so it is nonuniserial. Thus testing
only the old extension space and the new quotient separately misses the
detector. One must retain how the endpoint radicals connect these two
pieces. This example uses only the previously audited explicit barbell
pair and the relation γδ=0; no new representation-type classification is
needed. Its previously proved minimality is not needed for this calculation.

## Scope

The exact sequence is elementary extension theory and holds over split k in
every characteristic. The finite-quotient uniseriality consequence uses
algebraic closure and the fixed-endpoint orbit theorem. The universal
common-annihilator assertion remains open. No normalization, covering,
no-gap, Brauer--Thrall theorem, or computation is used.

## Canonical implications

This gives a finite-quotient description of the new extension directions
and their precise obstruction in Ext_B². The old Ext space is uniserial
under the stated finite-type and Hom hypotheses, but that fact and the
new quotient must be used together with their connecting radical actions.
It remains unproved that every algebra in the active goal has a detector
whose endpoints share such an annihilating ideal. The [independent audit](2026-09-09-112329-independent-audit-of-socle-quotient-extension-lifting.md)
checks the full sequence, actual endpoint actions, surjectivity limitation,
and the barbell comparison in every characteristic.
