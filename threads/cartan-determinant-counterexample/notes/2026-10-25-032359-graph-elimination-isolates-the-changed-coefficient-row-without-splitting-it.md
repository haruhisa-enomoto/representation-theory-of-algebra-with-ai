# Eliminating the two X coordinates while retaining the projective graphs

Date: 2026-10-25T03:23:59+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` specified the three eliminations in the
previous kernel presentation. The opposite-corner coefficient maps are
supplied by `/root/field_reductions`. Status: `proved/agent` over Q,
not independently audited or owner-checked. No computation is used.

This is an exact ordinary-module reduction of the current relative
R1 kernel. It retains every projective graph coordinate. It does not
infer a surviving R0 summand from coefficient-valued relations.

The identity-domain source is separately closed by the graded agent's
A-approximation argument. The construction below is retained as an
explicit kernel presentation and changed coefficient-row mechanism,
not as a claim that its global dimension remains unresolved.

## 1. The presentation and its four coordinate maps

Use the exact presentation from
`2026-10-25-032359-the-identity-domain-radical-has-an-explicit-coupled-kernel.md`.
Put n=2m+1, and write

```text
J=X+Jrest+S2^(m-1),       Jrest=J_(1-f),
P=P_extra=ker F
  ≅ P0^(n-1)+P2^(n(m+2)-3).
```

That note constructs an injective relation map

```text
iota:J^n -> R0+X_c+X_d+P,
iota(v)=(p(v),a(v),b(v),e(v)),
e(v)=v-sigma F(v),
N_R1=coker iota.                                        (1)
```

Here F and its section sigma are the literal projective maps of
the preceding note. In particular e is not an unspecified
correction chosen after eliminating coordinates.

The three relation submodules to be eliminated are distinct direct
summands of J^n:

```text
v_d(X):       the j-copy of j_X;
v_J(Jrest):   the j-copy of j_J;
v_c(X_f):     the X_f=fX part of j_X in the ell_m-copy.
```

The ordinary coefficient decomposition is

```text
X=X_f+Jrest,
X_f=(fI,fT,fT).                                         (2)
```

Set e_d=e v_d, e_J=e v_J and e_c=e v_c. Their full images in
(1), including P, are

```text
iota v_d(eta)=(-r eta,-h eta,eta,e_d eta),
iota v_J(a)=(0,a,0,e_J a),
iota v_c(eta)=(0,eta,0,e_c eta),       eta in X_f.         (3)
```

The first coordinate of the first line is the coefficient map
X->R0, not a directed P0-head map.

## 2. The simultaneous graph quotient

Define the following actual R-map:

```text
Pi:R0+X_c+X_d+P -> R0+P,

Pi(p,a,b,e) =
 (p+r b,
  e-e_d b-e_c[f(a+h b)]-e_J[(1-f)(a+h b)]).              (4)
```

The bracketed terms belong to X_f and Jrest respectively by (2).
All operations are R-linear: the coefficient left multiplications
commute with the right R-action on the coefficient-row modules.

The map (4) first quotients the graph of v_d by eliminating X_d.
The remaining X_c coordinate is a+h b. Its Jrest part is eliminated
by v_J, and its X_f part by v_c. Direct substitution in (3) shows
that all three graph submodules are killed.

Conversely, if (4) is zero, the original vector is the sum of

```text
iota v_d(b),
iota v_c(f(a+h b)),
iota v_J((1-f)(a+h b)).
```

Thus these graphs are exactly ker Pi, and Pi is onto. No direct
summand of R0 was used in making this quotient.

Choose the literal complementary relation source by deleting the
three summands in (3). Denote it by J_red. It has the actual form

```text
J_red ≅ X^(n-2)+Jrest^n+S2^(n(m-1)).                    (5)
```

The remaining Jrest in the ell_m X coordinate is included in (5).
The reduced relation map is

```text
iota_red=Pi iota|J_red=(rho,omega):J_red -> R0+P.          (6)
```

It is injective: a relation in its kernel would lie in the image
of the three deleted relation summands, contradicting the direct
source decomposition and injectivity of iota. Equations (4)--(6)
therefore give the exact smaller presentation

```text
0 -> J_red --(rho,omega)--> R0+P -> N_R1 -> 0.            (7)
```

In particular omega is the displayed formula in (4) applied to
the preceding note's e(v). It has not been discarded or replaced
by its projection to an isomorphism class.

## 3. The exact remaining R0 image

The first coordinate of (4) is p+r b. The source table in the
preceding presentation gives the following nonzero possibilities
on the remaining relations:

```text
d_m-copy j_X(eta):             -r eta;
d_i-copy j_k, k=i>=2:           r z=w;
d_i-copy j_k, k=i+1:           -r f=-r.
```

All other entries of rho vanish. These signs follow the fixed
j_k=Y_k z-Y_(k-1)f convention.

The d_m-copy alone reaches the whole image of X under left
multiplication by r. The additional terminal r,w vectors already
belong to its vertex-two space. Consequently

```text
image rho = rX = (rI,rT,rT) inside the coefficient row of R0.   (8)
```

The vertex-zero space in (8) is rI, not rT. This distinction is
essential for the quotient below.

The actual corner input
`2026-10-25-032359-the-opposite-corner-is-a-nonsplit-projective-coefficient-inclusion.md`
proves that r:fT->rT is injective, using the componentwise monic
map Q_f->P0 in the coefficient source. It also proves

```text
rX ≅ X_f,       rT/rI ≅ k_aug,
rX -> R0 has no R-linear retraction.                    (9)
```

These statements are used as supplied constructing inputs. In
particular coefficient projectivity of rT does not split (8)
inside R0.

## 4. A projective quotient and the residual extension

Although (8) need not split in R0, rho splits as a map from its
relation source. Use the X_f part of the d_m-copy in J_red. On
that summand rho=-r is an isomorphism to rX. Thus an actual
section is

```text
s:rX -> J_red,
s(r eta)=-j_X(eta) in the d_m-copy,       eta in X_f.     (10)
```

Let J_0=ker rho. Removing this one X_f source coordinate, and
correcting the other relations by the graph of s rho, gives

```text
J_0 ≅ X^(n-3)+Jrest^(n+1)+S2^(n(m-1)).                 (11)
```

This is valid also for m=1, when n=3 and the first exponent is
zero. For instance a terminal d_i relation with rho=r t is
corrected by adding the d_m relation j_X(t); their R0 images
cancel. The graph correction retains their full P coordinates.

Since iota_red is injective, omega|J_0 is injective. Define

```text
P_bar=P/omega(J_0).                                     (12)
```

This quotient has an actual ordinary projective presentation

```text
0 -> X^(n-3)+Jrest^(n+1)+S2^(n(m-1))
  -> P0^(n-1)+P2^(n(m+2)-3) -> P_bar -> 0.               (13)
```

It is an ordinary projective cover. Indeed all original relations
lie in rad(P_W^n). The projection 1-sigma F carries them into
rad P, and each of e_d,e_c,e_J has radical image for the same
reason. Formula (4) therefore gives omega(J_0) subset rad P.

Write bar omega for the map rX->P_bar induced by omega s. The
original quotient (7) now becomes the exact pushout presentation

```text
N_R1 ≅ (R0+P_bar)/{(j,bar omega(j)):j in rX}.              (14)
```

Because rX embeds in R0, (14) gives a short exact sequence

```text
0 -> P_bar -> N_R1 -> Q_r -> 0,
Q_r=R0/rX.                                              (15)
```

No projectivity of P_bar is asserted; (13) is its presentation,
not a claim that its kernel splits. Likewise (15) is not asserted
to split. Its splitting condition is precise: bar omega must
extend, with the appropriate sign, to an R-map R0->P_bar.

Applying the relative Hom functor to (13) or (15) is not asserted
right exact here. Such fullness would require new source maps.

## 5. The changed coefficient row has a nonsplit S0 extension

The quotient Q_r is explicit. Its coefficient spaces are

```text
vertex zero: T/rI,
vertices one and two: T/rT,
```

and it retains the directed part of R0. Let J_(rT) be the full
coefficient row (rT,rT,rT) inside R0. Then (8)--(9) give

```text
0 -> S0 -> Q_r -> R0/J_(rT) -> 0.                        (16)
```

The S0 is the vertex-zero line rT/rI. Its a image is zero in
T/rT, and b and all coefficient products vanish there, so it is
the stated ordinary simple submodule.

Sequence (16) is nonsplit. In fact Hom_R(Q_r,S0)=0. The directed
a vector of R0 survives in Q_r, and its products with the
coefficient position (1,0) span all of T/rI at vertex zero.
Every map to S0 must kill those radical products, so it vanishes
at vertex zero and hence everywhere. In particular no retraction
of the displayed S0 can exist.

Thus the elimination does not return the old R0 unchanged. It
produces the explicit altered coefficient quotient Q_r and the
coupled extension (15), with an additional nonsplit S0 extension
inside Q_r. This identifies exactly where the opposite-corner
attachment remains after the two X coordinates have been removed.

## 6. Scope and separate homological conclusion

The results of this note are (7), the exact image (8), the ordinary
projective presentation (13), and the pushout sequences (15)--(16).
They neither split R0 from N_R1 nor prove a relative resolution
of Q_r or P_bar.

The parent has received a separate completed proof by
`/root/graded_realization` using the full A approximation. That
proof closes the identity-domain source through a projective-
dimension contradiction, without reducing this R1 kernel further.
Accordingly this branch stops at the exact presentation above;
the changed coefficient quotient is construction evidence for a
closed source, not a new finite-global-dimension candidate.

## Subsequent closure

The same identity-domain algebra has infinite global dimension by
[the attached-row projective-dimension argument](2026-10-25-032359-the-identity-domain-construction-has-incompatible-projective-dimension-bounds.md).
That proof uses the actual full approximations and a nonsplit kernel
extension; it does not require a direct-summand return from the coupled
radical kernel. The present calculation remains its construction evidence.

Source provenance: frozen scratch SHA256 `790731cc7b06e803926449246f131d0d82e92b7255011ce619ce6b4c77e8fae6` before date, link, and current-status normalization.
