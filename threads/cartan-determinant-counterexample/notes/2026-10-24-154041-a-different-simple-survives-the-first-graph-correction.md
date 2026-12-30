# The graph correction absorbs one section but leaves a different survivor

Date: 2026-10-24T15:40:41+09:00
Agent: `/root/graded_realization`
Status: proved/agent over every field; not independently audited or
owner-checked. No computation or new source selection.

The simultaneous replacement is the actual source of
[`2026-10-24-152234-paired-projective-quotients-preserve-cartan-determinants.md`](2026-10-24-152234-paired-projective-quotients-preserve-cartan-determinants.md). The previous corrected
cover is constructed in
[`2026-10-24-152234-paired-quotient-approximation-maps.md`](2026-10-24-152234-paired-quotient-approximation-maps.md).
The full new graph defect and its two correction maps are the constructing
input of `/root/field_reductions` in
[`2026-10-24-154041-relation-graph-defects-hit-the-old-split-section.md`](2026-10-24-154041-relation-graph-defects-hit-the-old-split-section.md). This note identifies the
absorbed section, its replacement extension, and a different section
that survives those actual corrections.

## 1. Source modules and the graph map

Write Lambda for the original image-adjoined inward-source algebra,
Pi_W=Hom_B(Gplus,W), S=H_old(S2), and K=H_old(KX), where
KX=ker(E3⊕Z→X) is the literal pullback from
[`OLD-SIMPLE-KERNEL.md`](2026-10-24-145619-a-new-simple-recurrence-after-inward-buffer-and-image-adjunction.md).
Let s_U:S→K and p_U:K→S be its old-U split maps. The section
is represented by (xac,−ba'), and p_U extracts the sum of xac
and zd coefficients at old-projective components.

The source family for the simultaneous replacement is
Tbar=(nine retained Lambda-projectives)⊕D1⊕D2. Put
L2=im(Pi_(E3)→D2). Its known right approximation has source
Pi_(E3)⊕D2, with kernel

```text
K2plus=(K⊕Pi_(P2))/im(h_z,i2).                     (1)
```

Here h_z is the old-U z-row epsilon-squared map and p_U h_z=0.
The map into the cover has first component
[(k,p0)]↦u(k)−ell_z(p0), where u:K→Pi_(E3) is the source inclusion
and ell_z sends the old P2 generator to z a' in E3. In particular
ell_z has no V-component. The old retraction extends to p2plus
by p2plus[k,p0]=p_U(k).

Now use the specified B-monomorphism

```text
g*:P2→E3,       e2↦q0+xac,
Delta=coker(Pi_(P2) --H_old(g*)→Pi_(E3)).           (2)
```

Its lift to KX is h*=(q0+xac,−ba'). Write pi2:Pi_(P2)→S for
the simple quotient. There is the exact decomposition of source maps

```text
h*=h_q0+s_U pi2,
h_q0=r g2,                                        (3)
```

where g2:P2→E1 selects the buffered q2 summand and
r:E1→KX is the previously constructed (t^2,−delta1) map.
The first map in (3) therefore factors through Pi_(E1).

## 2. The intended section really is absorbed

Every Lambda-map f:K→S kills h_q0, because
Hom_Lambda(Pi_(E1),S)=0. Thus

```text
f h*=(f s_U) pi2.                                 (4)
```

The presentation (2) gives Ext^1_Lambda(Delta,S)=k, represented by
pi2: Hom(Pi_(E3),S)=0 and Hom(Pi_(P2),S)=k. Consequently no
retraction of the fixed section s_U can extend across the pullback
correction attached to h*. This excludes every retraction of that
section, not only the chosen p_U.

Pushing this correction out along p2plus gives the explicit nonsplit
module

```text
Qg=Pi_(E3)/g*(H_old(X)),
0→S→Qg→Delta→0.                                   (5)
```

Here H_old(X)=rad Pi_(P2), and g* restricts on it to the plain
buffer inclusion q0, because xac kills the radical. Its projective
presentation has kernel H_old(X), so Qg has infinite projective
dimension over the original Lambda. This statement concerns Qg over
Lambda, not its image under a new Hom functor.

The full defect calculation supplies two copies of Delta, with maps
h*=h_0 and h_1=h_t, where h_t is the vector yac=xad in the
old U and has zero Z coordinate. The actual corrected kernel is

```text
Knew=(K2plus⊕Pi_(E3)^2) /
       {(iota h_0(u)+iota h_1(v),g*(u),g*(v))},     (6)
```

with the consistent signs in its map to the cover. Pushing out by
p2plus has extension class (1,0), because p_U h_t=0. In particular
there is an exact sequence

```text
0→ker p2plus→Knew→Qg⊕Delta→0.                     (7)
```

This is the concrete module replacing the targeted split summand.
No splitting of (7) is asserted.

## 3. A different section in the constant V-layer

In the original B-module KX,

```text
ann_M KX=(P/T0)⊕P2^3⊕K1^3,
K1=rad P1,
```

where the three K1 copies are the coefficients 1,t,t^2 in the
V-part of E3. The directed path c spans an actual simple direct
summand cR≅S2 of K1. Define an R-map

```text
p_c,ann:ann_M KX→S2
```

by extracting the c coefficient in the constant V-layer, and by
zero on every other component. Its section sends the S2 generator
to c in that V-layer, with zero U and Z components. The section
is a B-map: c belongs to K1, kills the radical, and is annihilated
by the evaluation action.

This annihilator retraction defines a Lambda-map p_c:K→S. Here
is its required naturality. Every E_l→KX has induced scalar
intertwiner proportional to t^2; subtracting its canonical
r:E1→KX lift leaves an annihilator-valued map. The canonical lift
has V-output only in degree two, so the constant-layer projection
vanishes on it. The remainder composes to zero because
Hom_B(E_l,S2)=0. Maps from the added inflated Z also compose to
zero, since Hom_R(Z,S2)=0. At old projectives the map is the
displayed R-linear retraction. These are all precomposition cases
for the generator Gplus, proving Lambda-linearity.

Thus, with the new section s_c:S→K, we have p_c s_c=1. This
section is distinct from s_U and has zero old-U component.

## 4. Both actual graph defects have zero component in this layer

The map h_z in (1) has only an old-U coefficient-row component.
Hence p_c h_z=0, and

```text
p_c^+[(k,p0)]=p_c(k)
```

is a Lambda-retraction K2plus→S extending s_c. Both maps h_0
and h_1 in the full correction (6) have only old-U or buffer
components and no V-component. Therefore p_c^+ iota h_0=0 and
p_c^+ iota h_1=0. The formula

```text
p_new[(k,e0,e1)]=p_c^+(k)                          (8)
```

descends to an actual Lambda-map Knew→S. Its composite with the
unchanged inclusion S --s_c→K→K2plus→Knew is the identity.
Thus S is an actual direct summand of Knew, although the different
section s_U has been absorbed as proved in Section 2.

There is also a useful explanation independent of the number of
defect copies. A defect is represented after a projective lift by
an endomorphism of Pi_(E3) restricted along g*. Its V-output comes
only from a correction X→K1^3, whose image lies in coefficient rows
J. It cannot produce the directed path c in the constant V-layer.
The two explicit basis maps in (6) are the concrete instance used
in (8); no one-copy approximation is assumed.

## 5. The new ordinary endomorphism algebra is still singular

Put Mnew=Tbar⊕Delta and Jnew=Hom_Lambda(Mnew,-). The full
constructing approximation from GRAPH-DEFECTS gives the projective
prefix

```text
0→Jnew(Knew)→Jnew(Pi_(E3)⊕D2⊕Delta^2)
  →Jnew(D2)→Jnew(S)→0.                             (9)
```

The maps (8) and s_c make Jnew(S) an actual direct summand of
Jnew(Knew). It is the same nonzero two-vertex module as before:
Hom(Delta,S)=0, so its supported labels are Pi_(P2) and D2,
and the quotient Pi_(P2)→D2 acts by the identity from the D2
component to the Pi_(P2) component. Its cover Jnew(D2) is
indecomposable and not an isomorphism, since End(D2) has dimension
three whereas the D2 component of Jnew(S) is one-dimensional.
Thus Jnew(S) is nonprojective.

The split second-kernel recurrence in (9) proves

```text
pd_End(Mnew) Jnew(S)=infinity.
```

The targeted graph operation genuinely evades the previous
Ext-orthogonality hypothesis and absorbs the original old-U section.
Its exact corrected kernel nevertheless retains a different
constant-V section. This conclusion uses the full two-dimensional
defect correction and does not infer anything from a partial cover.
