Date: 2026-09-07T23:59:39+09:00
Agent: Codex
Status: proved/agent; universal occurrence of detecting corners remains open

# Critical corners detect whole positive weight lines

## 1. The detector does not require a primitive base character

Let k be algebraically closed of characteristic two and A0=kP the
categorical companion of a basic representation-finite algebra. Use the
integer weight dual L of P and its independent primitive residual
characters chi_Gamma. Suppose a full two-object corner has whole
generators e:b->x, l:x->b and radical generator r of A0(b,b), with

```text
e l!=0,       r e l!=0,       l e=0,
l r^s e!=0 for some s>=1.                            (1)
```

There is a unique residual component Gamma such that

```text
c_b=m chi_Gamma for a positive integer m.             (2)
```

On the entire positive weight line of chi_Gamma, set the active middle
parameters z_y=T^n_y when c_y=n_y chi_Gamma, and set all others to
zero. This family's marking is exactly lambda_Gamma=T, with every
other marking zero, in the established F2 normalization.

Consequently it suffices for the full normed-basis construction that
each residual positive weight line contain the base character of one
corner (1). Equality c_b=chi_Gamma is unnecessary for this criterion.
Neither occurrence on every residual line nor m=1 is asserted.

The local structural reduction is already proved without primitivity
in [the higher-insertion reduction](2026-09-07-231728-higher-insertion-reduction-and-independent-audit.md).
It makes (1) the ten-dimensional critical corner D0 with

```text
A0(b,b)=k[r]/(r^4),       A0(x,x)=k[w]/(w^2),
H(b,x)=span{e,r e},       H(x,b)=span{l,l r},
e l=r^2,       l e=0,       l r e=w,       c_x=3 c_b.   (3)
```

Here the nonzero products beyond identities, local powers, r e and
l r are e l=r^2, (r e)l=e(l r)=r^3, and
(l r)e=l(r e)=w. Every omitted product is zero. In particular
the weak endpoint actions e w and w l are zero.

## 2. The local Boolean deformation is not its ray linearization

Let D_theta have the table (3), changing just l e to theta w.
These are associative algebras with the same displayed vector-space
basis. Their ray categories agree with that of D0. Indeed all endpoint
bimodules and their chains are unchanged. The newly nonzero product
l e=theta w is killed in ray multiplication because l r e=w
already lies in the middle-radical product. This is the only altered
product; unit changes of the whole generators preserve the endpoint
chains. Thus

```text
ray(D_theta)=ray(D0),       k ray(D_theta)=D0.          (4)
```

We prove D1 is not isomorphic to D0 as an algebra, allowing arbitrary
isomorphisms. An isomorphism carries a complete primitive idempotent
system to another, which can be aligned by inner conjugation and
permutation. The two diagonal algebras have different dimensions,
four and two, so their vertices cannot be interchanged. The images
in D1 of the generators r,e,l of D0 must have the forms

```text
r'=a r+b r^2+c r^3,
e'=u e+v r e,
l'=s l+t l r,                 a u s!=0.               (5)
```

Nonzero leading coefficients follow from invertibility on the local
radical quotient and on the two whole-Hom quotients. Characteristic
two gives r'^2=a^2 r^2. The relation e'l'=r'^2 imposes

```text
u s=a^2,                  u t+v s=0.                 (6)
```

But D1 has l e=l r e=w, and (5) gives

```text
l'e'=(s u+s v+t u)w=s u w!=0,                        (7)
```

contradicting l'e'=0 in D0. This proves the asserted nonisomorphism.

For later use, every full corner of A0 is its own ray linearization.
A full corner retains each included endpoint ring and endpoint
bimodule; the middle-radical test for multiplying two included rays
also uses only their included middle object. Its ray category is
therefore the full subcategory of P, and its algebra is its
linearization. This assertion is invariant under a change of complete
primitive idempotent system by permutation and inner conjugation.

## 3. A nonempty marking on the whole line

Let chi0 be the primitive lattice generator on the positive rational
line of c_b; write c_b=m chi0 with m>=1. This definition does not
assume that the line is residual. Every active character on it is
c_y=n_y chi0 with n_y a positive integer. Set z_y=T^n_y at all
these objects and zero elsewhere in the middle-parameter family.

This specialization is associative over k[T]. The
[independent-family proof](2026-09-07-192501-independent-middle-families-and-a-linear-marking-criterion.md),
Sections 2 and 4, establishes this for any positive weight line:
associativity relations couple only that line, their two surviving
monomials have equal total character, and the all-selected Boolean
set is allowed. No identification of the line as residual enters
that argument. The resulting family is free with its ray-labelled
basis and has grading A0. All fibres retain P and the normalized
graded module category C by the positive-deformation theorem.

Its full corner on b,x is D_(T^m). Indeed the only newly nonzero
product in (3) is l e=z_b w. Other positive insertions vanish by
the displayed table. At T=1 the full corner is D1.

The ambient fibre at T=1 cannot have empty marking. Otherwise the
fixed-C classification would identify it with A0. Its full corner
D1 would then be isomorphic to a full corner of A0, after aligning
primitive idempotents. Every such corner is its own ray
linearization, whereas (4) and (7) show that D1 is not. This
contradiction proves the marking is nonempty. It does not assume
that any preassigned component is marked.

## 4. Homogeneity identifies the residual component

The marking-polynomial theorem supplies homogeneous marking
functions of characters chi_Delta for all residual components Delta.
Give T character chi0 in the family of Section 3. A nonzero
specialized marking polynomial must have the form alpha T^d with

```text
chi_Delta=d chi0,       alpha!=0,       d>=1.          (8)
```

The constant term is zero because the fibre at zero is A0. Since
chi_Delta is primitive, (8) forces d=1. Independence of residual
characters permits at most one such Delta. Section 3 shows there
is at least one, hence a unique Gamma, and chi_Gamma=chi0.
This proves (2), and all the other marking functions vanish.

Now this is precisely the whole-line family on the residual line
of Gamma. Section 3 of the independent-family theorem constructs
its marking polynomial over F2. It is nonzero and linear, so its
coefficient is one:

```text
lambda_Gamma(T)=T.                                   (9)
```

If m>1, the local parameter T^m has zero first-order term. There
is no contradiction with (9): restriction to this corner can kill
the ambient first-order class. This proof neither forces m=1 nor
proves first-order restriction injectivity. Its point is to detect
the whole family without requiring local first-order detection.

## 5. Conditional construction and audit scope

If each residual line contains a corner (1), apply (9) separately
on those lines. The independent-family theorem combines the
specializations with separate parameters T_Gamma. The fibre with
T_Gamma=1 exactly at the marking of the original algebra has a
normed multiplicative ray basis; fixed-C classification transports
it to that algebra. The basis contains the primitive identities
and is adapted to every ordinary radical power. The original split
nonbasic enlargement uses rectangular matrix units with the original
block sizes. This is the same conditional completion as in the
earlier detector, under the weaker witness condition (2).

The fresh-context auditor `/root/audit_two_object_return` independently
checked this argument, including the arbitrary-isomorphism obstruction,
full-corner ray comparison, whole-line specialization before residual
identification, and homogeneity. The audit matched the family, marking,
and empty-marking inputs to the established notes; it did not repeat
their complete upstream proofs. The auditor expressly retained the
distinction between m>=1 and m=1 and made no universal occurrence
claim. This is a bounded correctness audit, not the full audit required
to finish the active goal.

No old standardness or multiplicative-basis theorem enters. The proof
uses the already constructed companion, the direct two-object table,
the explicit middle families, and the new fixed-C classification and
marking-polynomial results. No external literature input, manuscript
edit, or computation was added.

## Canonical implications

The detector in claim 29 now works anywhere on a residual positive
weight line. The hybrid route can seek critical corners with
c_b=m chi_Gamma, allowing higher multiples. Proving first-order
restriction injectivity remains a sufficient, stronger target; it
is not required by this nonlinear detector. Universal occurrence
of detecting corners, and the full characteristic-two normed-basis
theorem through this route, remain open.
