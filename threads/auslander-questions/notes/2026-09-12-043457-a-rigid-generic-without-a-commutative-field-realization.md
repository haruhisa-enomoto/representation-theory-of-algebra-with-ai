# A rigid generic without a commutative field realization

Date: 2026-09-12T04:34:57+09:00
Agent: /root
Status: proved/agent

The geometric-limit argument for AUS-036 needs an infinite-dimensional
indecomposable that is finite-dimensional over a commuting extension
field. The following example shows that even self-rigidity, finite
endolength, a polynomial identity for the endomorphism ring, and a
commutative residue endomorphism field do not supply this field action.

**Theorem.** Over any field k of characteristic zero there is a
20-dimensional elementary algebra A with three simples and global
dimension two, and a generic left A-module G, such that

```
Ext¹_A(G,G)=0,                     endolength(G)=6.
```

Its endomorphism ring is local, with central square-zero radical and
residue field k(x,y), and satisfies [[u,v],w]=0. Nevertheless, there is
no extension field K/k acting A-linearly on G for which dim_K G is
finite. The assertion for right modules follows by replacing A by A^op.

This is a counterexample to the proposed field-action implication.
It is not a counterexample to AUS-036: no infinite functorially finite
rigid category of finite modules is constructed.

## A first-order deformation of k(x,y)

Put F=k(x,y). On the k-vector space E=F⊕εF define multiplication by

```
(f+εg)(h+εj) = fh + ε(fj+gh+f_x h_y).                    (1)
```

Here subscripts are the usual partial derivatives on F, and ε²=0.
The Leibniz rule proves associativity: the extra coefficient in a
product of three elements is unchanged by parenthesization because
(fh)_x j_y + f_x h_y j = f_x(hj)_y + f h_x j_y.
The element 1 is a unit, k is central, and εF is central.

The ideal J=εF has square zero and E/J=F. Every element with
f≠0 is invertible, with inverse

```
(f+εg)⁻¹ = f⁻¹ + ε(−g/f² + f_x f_y/f³).
```

Thus E is local with radical J. Its regular left and right modules
have length two: J and E/J are simple, and an ideal not contained
in J contains a unit. Also

```
[f+εg,h+εj] = ε(f_x h_y−h_x f_y),                         (2)
```

so all commutators are central and E satisfies [[u,v],w]=0.

Let B⊆E be the subalgebra k[x,y]⊕εk[x,y]. It has presentation

```
B = k⟨x,y,z⟩ / (xy−yx−z, xz−zx, yz−zy, z²),             (3)
```

with z mapped to ε. Indeed the relations span B by the ordered
monomials y^i x^j z^e, e=0,1. Their images in (1) are the
linearly independent ordinary monomials y^i x^j ε^e, so there
are no further relations.

Write S for the elements of B with nonzero image in k[x,y]=B/(z).
They are regular in B and units in E. Every element r=f+εg of E
can be written as both a left and a right fraction with denominator
in S. To see this, choose a common polynomial denominator d for
f and g. With q=d³, formula (1) shows that both qr and rq are
in B: the derivative denominators are canceled by the factors
d² in q_x and q_y. Hence r=q⁻¹(qr)=(rq)q⁻¹.

These fraction expressions also prove the two Ore conditions:
express b s⁻¹ and s⁻¹ b in the other fraction form, and clear
denominators. Thus E is the Ore localization of B at S. In
particular, B-modules on which every s∈S acts invertibly are
exactly the restrictions of E-modules, and the restriction is
fully faithful.

## The generic and its self-extensions

As a left B-module, E has endomorphism ring E^op. This also
follows directly: an endomorphism commuting with x,y,z commutes
with all their polynomial expressions and with the inverses of S,
so commutes with the entire left E-action.

Moreover

```
Ext¹_B(E,E)=0.                                           (4)
```

For an extension 0→E→N→E→0 of B-modules, each s∈S acts
bijectively on the two end terms. Its action on N is then bijective
by the short exact diagram. The middle term therefore has an
E-module structure, and the sequence is E-linear by full faithfulness.
It splits because the left E-module E is free. This establishes (4)
without an assumption about higher derived localization.

## A finite-dimensional realization

Take the quiver with vertices 0,1,2 and four arrows in each layer,

```
a_u: 0→1,      b_u: 1→2,      u∈{1,x,y,z}.
```

Paths act by composition from right to left on left modules. Impose
the seven quadratic relations

```
b_u a_1 − b_1 a_u = 0                    (u=x,y,z),
b_x a_y − b_y a_x − b_z a_1 = 0,
b_x a_z − b_z a_x = 0,
b_y a_z − b_z a_y = 0,
b_z a_z = 0.                                             (5)
```

Let A be the resulting path algebra quotient. The relations are
linearly independent among the sixteen length-two paths. There
are no paths of length three, so dim_k A=3+8+16−7=20.
Writing P_i=Ae_i, the vertex simples have minimal resolutions

```
0→P_2^7→P_1^4→P_0→S_0→0,
0→P_2^4→P_1→S_1→0,                    S_2=P_2.
```

The first kernel is the seven-dimensional relation space supported
at vertex 2. This proves global dimension exactly two.

For a left B-module M, let ΦM have M at all three vertices, with
a_1=b_1=1 and a_u=b_u equal to the action of u for u=x,y,z.
Relations (5) become (3). The functor Φ is exact and fully faithful.
Its essential image consists precisely of the A-modules where a_1
and b_1 are invertible: use these two maps to identify the vertex
spaces, then the first three relations identify the remaining
arrows in the two layers.

This image is closed under extensions, by invertibility on the
end terms of each short exact diagram. Consequently Φ preserves
and reflects Ext¹ between B-modules, including infinite modules.
Put G=ΦE. Then

```
End_A(G)≅E^op,                Ext¹_A(G,G)=0.
```

The local endomorphism ring makes G indecomposable. As a module
over its endomorphism ring, its underlying vector space E⊕E⊕E
has length six, since each regular E-module has length two. It is
infinite-dimensional over k. Thus G is generic and has all the
endomorphism-ring properties stated in the theorem.

## No commuting field makes G finite-dimensional

Suppose K/k acts A-linearly on G. Its image is a commutative
subfield of End_A(G)≅E^op. Opposite multiplication makes no
difference on this subfield, so regard it as a subfield of E.
The map E→F is injective on K, because its kernel J is nilpotent.
Write L⊆F for the image of K.

If dim_K G were finite, each of its three E-components and then
the quotient F=E/J would be finite-dimensional over K and L,
respectively. Hence [F:L] would be finite. As k has characteristic
zero, L contains two elements f,h algebraically independent over k.
The extension F/k(f,h) is finite and separable, so df and dh are
linearly independent over F in Ω¹_(F/k). Therefore

```
f_x h_y−h_x f_y ≠ 0.
```

But lifts of f,h in K commute, contradicting (2). This proves
the asserted nonexistence of K. Notice that merely lifting the
commutative residue field E/J back into E would fail for the
same reason.

## A sufficient residue-division-ring condition

There is an elementary condition under which the desired field
action does exist. Let N be an indecomposable endofinite module
over a k-algebra, T=End(N), and D=T/rad T. Suppose D contains
k(t) and has finite left dimension d over this subfield. Choose
u∈T lifting t. Every nonzero polynomial p(u) is invertible,
because its residue p(t) is nonzero and T is local. This embeds
k(t) into T.

Every composition factor of N as a left T-module is D. The
lifted k(t)-action therefore gives

```
dim_(k(t)) N = d · length_T N < ∞.                        (6)
```

Thus, over the uncountable algebraically closed fields in
Claim 36, Def R contains no generic whose residue division ring
is finite-dimensional over an embedded k(t), for any countable
functorially finite R. In particular this excludes a centrally
finite residue division ring whose center is a finitely generated
field of transcendence degree one over k. The example above
shows that replacing this last degree by two is invalid, even
with a commutative residue division ring and a rigid generic.
For a countable contravariantly finite R, the same exclusion
already holds in lim R without covariant finiteness.

The standard local-endomorphism fact used for T is stated and
proved in Crawley-Boevey, *Tame algebras and generic modules*,
Proc. London Math. Soc. (3) 63 (1991), printed page 243,
theorem following Lemma 1.1. Its proof also gives pure-injectivity
of endofinite modules. This passage was checked against PDF page 3
of the catalogued Benson source using `tools/render_pdf_pages.py`.
The retained image is
`references/derived/pages/tame-algebras-and-generic-modules_p3.png`;
`tools/reference_metadata.py` refreshed the catalog after filing it.
The deformation, finite-dimensional realization, rigidity proof and
residue-field lifting argument here are agent proofs.

## Why rigidity of a possible generic is insufficient

Let R be rigid and covariantly finite in mod A, over any field.
For L∈lim R and a pure-injective P∈lim R, one has

```
Ext¹_A(L,P)=0.                                           (7)
```

Indeed Ext¹_A(R,P)=0 because Ext¹ from each finite R commutes
with filtered colimits. An extension 0→P→Y→L→0 pulls back
to a split extension along every map from a finite R-object.
Every map from any finite A-module into L factors through such
an object, so the extension is pure and splits by pure-injectivity.

Since Def R=lim R, every generic in this closure is consequently
self-rigid. The example proves that this necessary property does
not, even together with a polynomial identity and a commutative
residue division ring, complete the field-action step. It is not
proved that the example lies in Def R for any rigid approximation
category of finite modules.

## Canonical implications

Claim 36 acquires the sufficient residue-division-ring criterion
(6). Claim 44 records the explicit obstruction to replacing that
criterion by commutativity of the residue division ring, or by a
polynomial identity and rigidity. These statements do not weaken
the positive Krull–Gabriel theorem in Claim 43, whose tame
generic input provides a one-variable field action.

For general AUS-036, obtaining the required limit still needs
both existence and control of its field action, or another proof
of finiteness. The full goal remains unresolved. No numerical
computation, `data/` output, manuscript edit or independent proof
review forms part of this checkpoint.

### Subsequent closure exclusion

At 2026-09-12T04:55:50+09:00, the
[finite-length-coefficient argument](2026-09-12-045550-centrally-finite-generics-cannot-be-approximation-limits.md)
proves that this generic lies outside lim R for every countable
contravariantly finite R when k is uncountable and algebraically
closed. In particular it lies outside Def R for every functorially
finite rigid R in that scope. The proof uses the radical filtration
and finite generation of restricted Hom, and does not lift k(x,y)
to the endomorphism ring. This resolves the closure question left
open above, while preserving the counterexample to the field-action
implication.
