# Simultaneous ordinary completion of the E/F preimage

Date: 2026-10-10T05:56:48+09:00
Agent: /root (recording; constructing provenance retained below)
Constructing agent: /root/cotilting_construction
Evidence: proved/agent; not independently audited or owner-checked.
This note develops the selforthogonal H0 of
[ordinary E-stage construction](2026-10-10-055648-ordinary-e-channel-repair-and-complete-seed-survivors.md).

## 1. Universal extensions of the whole generator

The ordinary module H0 is selforthogonal and generates
 a_C^(-1)(thick(E)). Put F4=F tensor j^4. For every indecomposable
summand X of H0 the only positive group into F4 is Ext1(X,F4). Its
dimension d_X is5 for the E3 summand,5E_l for YE_(l,w), and0 for P65.
The reverse derived Hom RHom(F4,X) is zero.

Use a basis of the actual Ext1 group to take the ordinary universal
extension

    0 -> F4^(d_X) -> X^F -> X -> 0,                        (1)

and set

    H_EF = F4 direct_sum all X^F.                          (2)

This is an actual finite collection of ordinary modules. The extension
classes are specified by the already fixed maps and full Ext1 spaces;
they can be formed by finite projective presentations and pushouts.
No placement of a nonordinary cone is needed.

The connecting map Hom(F4^(d_X),F4)->Ext1(X,F4) is an isomorphism.
Consequently all positive Ext(X^F,F4) vanish. Applying Hom(F4,-) to(1)
shows that the reverse positive groups vanish too. For two extensions,
apply Hom(X^F,-) to the sequence for Y^F and Hom(-,Y) to the sequence
for X^F. The just-proved vanishings and RHom(F4,Y)=0 give

    Ext^q(X^F,Y^F)=Ext^q(X,Y)=0  for q>0.

Thus H_EF is ordinary selforthogonal. This conclusion does not require
Hom(X,F4)=0: those degree-zero maps remain in the calculation.

Sequences(1) preserve the generated category after F4 is retained, so

    thick(H_EF)=a_C^(-1)(thick(E,F)).                      (3)

The right side is admissible because thick(E,F) is an exceptional block
and a_C has fully faithful adjoints. Therefore End(H_EF) and its
opposite have finite global dimension.

The ordinary generator has242 indecomposable summands and dimension

    141200 + (5+15*5*(3+2+1))*48 + 48 = 163088.

Minimality of the universal extension excludes an F4 direct summand
inside X^F: every map X^F->F4 vanishes on the universal kernel.
Taking the F4-trace quotient recovers the indecomposable X. This also
shows that the replaced summands remain indecomposable and distinct.

## 2. The remaining interaction with G is explicit

Let G4=G tensor j^4. Its outgoing derived Hom to H_EF is zero. The
known Ext2(F4,G4)=k^7 enters(1) in the other direction. The long exact
sequence gives

    Ext1(X^F,G4)=Ext1(X,G4),
    Ext2(X^F,G4)=k^(7 d_X),                               (4)

and no higher groups. The degree-one dimensions on the right are31
for E3,31E_l for YE_(l,w), and0 for P65. Retaining the extra summand
F4 itself retains Ext2(F4,G4)=k^7.

A universal extension against G4 kills degree1 but leaves every
nonzero group in degree2 in(4). Hence repeating the degree-one step
cannot complete the full B0-preimage. The ordinary disk cosyzygy also
cannot simply be applied to the whole H_EF: F4 is concentrated at
old vertex0 and its standard first differential is zero, so its
standard disk map is not monic. This is an exact obstruction to those
two proposed completion moves, not a nonexistence theorem for an
ordinary tilting generator of the full preimage.

## 3. A controlled ordinary mutation remains available

There is a useful finite replacement of F4 alone, keeping the other
summands X^F. Let L=direct_sum X^F. This contains the unchanged disk
D0(P1), and its projective-cover map D0(P1)->F4 is an epimorphism.
Take a minimal right add(L)-approximation p:L0->F4. It is necessarily
an epimorphism because it includes a factorization of that disk map.
Then

    0 -> N -> L0 -> F4 -> 0                                (5)

is an exact sequence of ordinary modules. Since H_EF is selforthogonal,
Ext1(F4,L)=0 makes the first map a left add(L)-approximation as well.
The usual long exact Hom sequences now show that N direct_sum L is
selforthogonal, and(5) proves equality of its thick category with(3).
Its end algebra again has finite global dimension.

This replacement is add(L)-split and thus preserves the ordinary end
algebra's derived category. Its usefulness is that the F boundary can
be shifted by an actual ordinary kernel while its coupled companions
remain present. The simple map D0(P1)->F4 alone is not a right
approximation: the YE objects have an additional map to F4 inherited
from W that does not factor through this disk. All such maps must be
included in p. No dimensions or complete mirror tests for(5) are
claimed until that finite approximation and its G-interaction are
specified.

The full B0-preimage question is still open after this construction.
There is now an ordinary selforthogonal generator of the entire E/F
preimage and a precise remaining two-degree G-coupling. Neither a
failure of the simple disk map nor nonselforthogonality of an unchanged
direct sum proves that no full ordinary completion exists.

## Canonical implications

There is an ordinary selforthogonal generator of the full E/F preimage,
with finite-global-dimension end algebra. The final G interaction has
two positive degrees. A simultaneous kernel replacement, using the
complete approximation rather than its disk component, remains an
actual route toward a full-preimage generator. No finite regular side
or GSC refutation is established by this intermediate construction.
