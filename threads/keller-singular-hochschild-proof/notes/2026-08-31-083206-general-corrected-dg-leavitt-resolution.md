# General corrected two-term dg Leavitt resolution

Date: 2026-08-31T08:32:06+09:00
Agent: codex

## Scope and result

Let `E=k^r`, let `M` be a finite-dimensional `E`-`E`-bimodule, and let

```text
mu:M tensor_E M -> M
```

be associative.  Write `(L,partial)=L_E(M,mu)` for the CKWW dg Leavitt
algebra, with `|M|=-1` and `|M^vee|=1`.  This note constructs the correction
to the Chen--Li--Wang two-term Leavitt bimodule resolution for arbitrary
`mu`.

The outcome has status `proved/agent`:

1. the corrected two-term dg bimodule `P_mu` is a resolution of `L`;
2. the original Chen--Li--Wang projection
   `pi:Bar_E(L)->P_mu` is an unchanged dg quasi-isomorphism; and
3. every positive-order formal perturbation correction to `pi` vanishes.

This does not prove that `P_mu` is dg-projective and does not construct a
reverse dg contraction.  It therefore advances but does not settle claim 4.

## 1. Notation

Choose a left dual basis `(m_i,f_i)` for `M`, so

```text
m=sum_i f_i(m)m_i,              c=sum_i f_i tensor m_i.
```

The Leavitt relations include

```text
m f=f(m),                       sum_i f_i m_i=1.
```

The CKWW differential is determined by

```text
partial(f)=partial_+(f),
partial(m)=partial_-(m)=sum_i f_i mu(m_i,m).
```

The dual-basis form of the definition of `partial_+` is

```text
partial_+(f)
  =sum_(i,j) f_i tensor f_j f(mu(m_j,m_i)),               (1.1)
```

with the evident `E`-placements.  Equivalently, (1.1) is the CKWW identity
obtained by applying `f` to

```text
sum_i partial_+(f_i) tensor m_i
  =sum_(i,j) f_i tensor f_j tensor mu(m_j,m_i).
```

Let

```text
P_1=L tensor_E sE tensor_E L,       P_0=L tensor_E E tensor_E L.
```

Write `u=1 tensor s1 tensor 1`, of degree `-1`, and
`v=1 tensor 1 tensor 1`, of degree zero.  Thus `eu=ue` for `e in E`.
The Chen--Li--Wang horizontal differential is

```text
d_h(u)=v-sum_i f_i v m_i.                                  (1.2)
```

The universal degree `-1` `E`-derivation is

```text
D(m)=-m u,                 D(f)=-u f,                 D(e)=0. (1.3)
```

## 2. The general connection

Define

```text
t=sum_i f_i u partial_-(m_i)
 =sum_(i,j) f_i u f_j mu(m_j,m_i),                         (2.1)
```

and give `P_1` the internal differential `nabla` determined by

```text
nabla(u)=t.                                                 (2.2)
```

Explicitly, for homogeneous `x,y in L`,

```text
nabla(xuy)
 =partial(x)uy+(-1)^|x| x t y+(-1)^(|x|-1)xu partial(y).
```

The internal differential on `P_0` is the ordinary induced one, with
`nabla(v)=0`.

The key identity is

```text
nabla D=-D partial.                                         (2.3)
```

It suffices to check the generators of `L`.  For `m in M`, dual-basis
reconstruction and the first Leavitt relation give

```text
m t
 =sum_i f_i(m)u partial(m_i)
 =u partial(m).
```

Since `partial(m)` is a sum of products `f_i n_i`, (1.3) gives

```text
D partial(m)=-u partial(m)+partial(m)u.
```

Therefore

```text
nabla D(m)=-partial(m)u+m t=-D partial(m).
```

For `f in M^vee`, insert `u` between the two factors of
`partial_+(f)` and denote the result by `ins_u(partial_+(f))`.  Equations
(1.1), (2.1), and the relation `m f=f(m)` give

```text
t f
 =sum_(i,j) f_i u f_j f(mu(m_j,m_i))
 =ins_u(partial_+(f)).
```

On the other hand, the derivation rule gives

```text
D partial(f)=-u partial(f)+ins_u(partial(f)).
```

Consequently

```text
nabla D(f)=-t f+u partial(f)=-D partial(f).
```

Identity (2.3) is trivial on `E`, and hence holds on all of `L`.

## 3. The unchanged bar projection

On the normalized relative bar resolution of the dg algebra `L`, define the
same graded map as in the square-zero case:

```text
pi_0(x tensor y)=x v y,
pi_1(x tensor s z tensor y)=xD(z)y,
pi_q=0                         for q>1.                    (3.1)
```

The Chen--Li--Wang proof that (3.1) intertwines the external bar
differential uses only the graded derivation property of `D` and the Leavitt
relations.  It is therefore unchanged.  The internal bar differential
preserves arity.  In arity one, its compatibility with (3.1) is precisely
(2.3); in arity zero it is the induced differential on `P_0`; and in higher
arity both composites with `pi` vanish.  Thus (3.1) intertwines the total bar
differential with

```text
d_P=nabla+d_h.                                               (3.2)
```

This argument also proves that (3.2) is a differential without a separate
sign expansion.  The map `pi` is surjective: it is the identity on `P_0`, and

```text
pi(-sum_i f_i tensor s m_i)
 =-sum_i f_iD(m_i)
 =sum_i f_i m_i u
 =u.
```

Since the bar differential squares to zero and `pi d_bar=d_P pi`,
surjectivity gives `d_P^2=0`.

## 4. Resolution and quasi-isomorphism

Choose an `E`-bimodule basis of `M` and regard its elements as the arrows of
a finite quiver `Q`.  CKWW identify the underlying graded algebra `L_E(M)`
with the Leavitt path algebra of the sink-free core `Q^circ`; the idempotents
and arrows removed by sink deletion vanish in `L_E(M)`.  Consequently the
underlying graded augmented sequence associated with (1.2) is exactly the
Chen--Li--Wang two-term projective bimodule resolution for `L(Q^circ)` and is
exact.

After desuspending `P_1`, the relation `d_P^2=0` says that the horizontal map
in this augmented sequence is a chain map for the internal differentials.
It is therefore a short exact sequence of complexes.  Its mapping cone is
the total dg bimodule (3.2), so the augmentation

```text
P_mu -> L
```

is a quasi-isomorphism.  The normalized relative bar augmentation is also a
quasi-isomorphism, and (3.1) commutes with both augmentations.  Two-out-of-three
now shows that

```text
pi:Bar_E(L) -> P_mu
```

is a dg quasi-isomorphism.

This argument proves resolution, not dg-projectivity.  The connection term
`t` contains the generator `u` itself, so graded projectivity of `P_1` does
not by itself exhibit a semi-free dg-module filtration.

## 5. Formal perturbation interpretation

Let `iota_0` and `h_0` be the untwisted Chen--Li--Wang inclusion and
homotopy.  The inclusion begins with

```text
iota_0(u)=-sum_i f_i tensor s m_i.
```

If `delta` denotes the internal bar differential, the already proved
internal compatibility of `pi` gives

```text
pi delta iota_0(u)=nabla pi iota_0(u)=nabla(u)=t.
```

Thus (2.1) is exactly the first transferred correction.  Moreover, `h_0` is
zero on arity zero and raises each positive bar arity by one.  The
perturbation `delta` preserves arity, while `pi` kills arity greater than one.
Hence

```text
pi delta h_0=0.                                              (5.1)
```

Every positive-order correction to the projection in either standard formal
homological-perturbation expansion contains the left factor in (5.1), so it
vanishes term by term.  The formal perturbed projection is exactly (3.1), and
the transferred small differential stops after (2.1).

The analogous inclusion and homotopy series need not stop: each occurrence
of `h_0` raises arity.  No local-nilpotence or completion comparison is proved
here.

## Source locators

- CKWW, arXiv:2109.11278v3, TeX lines 435--576: `partial_+`, `partial_-`,
  the comodule identity, and the dg Leavitt differential.
- CKWW, arXiv:2109.11278v3, TeX lines 641--700: finite sink deletion and
  `L_E(M)=L(Q^circ)`.
- Chen--Li--Wang, arXiv:2007.06895v3, TeX lines 779--807 and 1641--1791:
  the universal derivation, two-term resolution, bar projection, and
  untwisted deformation retract.

## Canonical implications

- The general dg resolution and forward projection required by the first
  campaign stratum are now constructed.
- Claim 4 remains `open`: dg-projectivity or a reverse contraction is still
  needed for the small Hochschild model, and canonicality of the twisted
  linear coefficient has not yet been proved.
- Future work must use the corrected connection (2.1); the uncorrected
  Chen--Li--Wang differential is invalid when `mu` is nonzero.
