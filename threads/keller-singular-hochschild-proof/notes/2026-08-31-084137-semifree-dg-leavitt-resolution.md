# Semi-free realization of the corrected dg Leavitt resolution

Date: 2026-08-31T08:41:37+09:00
Agent: codex

## Scope and result

Continue with a split basic algebra `Lambda=E direct-sum J`, where `E=k^r`,
and let

```text
T=(T_E(J^vee),partial_+),       L=(L_E(J),partial)
```

be the cobar tensor dg algebra and the CKWW dg Leavitt algebra.  The preceding
note constructed a corrected two-term dg `L`-bimodule resolution `P_mu` and an
unchanged dg quasi-isomorphism

```text
pi:Bar_E(L) -> P_mu.
```

This note proves that `P_mu` is in fact semi-free relative to `E^e`, hence
dg-projective as an `L`-bimodule.  It also proves the existence of a reverse dg
section and a bar deformation retract.  The argument avoids convergence of
the formal perturbation series.

The new statements have status `proved/agent`.  The derived-localization input
from the CKWW appendix is `proved/literature` at the stated split-basic scope.

## 1. A semi-free bimodule resolution before localization

Put `V=J^vee`, in cohomological degree one.  The multiplication of `Lambda`
dualizes to the reduced comultiplication on `J^vee`; its cobar differential is
`partial_+:V->V tensor_E V`.  Because `J` is nilpotent, this coalgebra is
conilpotent.  Choose its finite coradical filtration

```text
0=F_0 V subset F_1 V subset ... subset F_N V=V
```

so that

```text
partial_+(F_n V) subset T_E(F_(n-1)V).
```

Let `Omega_E^1 T` be the graded bimodule of relative universal one-forms.
Since the underlying graded algebra of `T` is the tensor algebra on `V`,

```text
Omega_E^1 T = T tensor_E V tensor_E T.
```

Give it the unique internal differential for which the universal degree-zero
derivation

```text
d_univ:T -> Omega_E^1 T
```

is a chain map.  The standard exact sequence

```text
0 -> Omega_E^1 T -> T tensor_E T -> T -> 0              (1.1)
```

is then an exact sequence of dg bimodules.  Totalizing (1.1), with the first
term suspended once downward, gives a two-term dg `T`-bimodule resolution
`Q_T->T`.

The coradical filtration makes `Q_T` semi-free relative to `E^e`.  Start with
the degree-zero term `T tensor_E T`.  Attach the suspended generators
`s d_univ(f)` in increasing coradical filtration.  The differential of such a
generator consists of its horizontal boundary in the already attached
degree-zero term and universal one-forms of `partial_+(f)`, involving only
earlier filtration stages.  Since `E^e` is semisimple, the induced relative
cells are projective and this finite filtration makes `Q_T` dg-projective.

## 2. Derived localization and base change

CKWW identify `L` with the dg universal localization of `T` that inverts the
right `T`-module morphism

```text
V tensor_E T -> T,       f tensor z |-> fz.              (2.1)
```

Its strict inverse after localization is determined by the Casimir element:

```text
g(1)=sum_i f_i tensor m_i.                                (2.2)
```

The differential on the formally adjoined elements `m_i` is precisely
`partial_-`; equivalently, it is the unique differential making (2.1) and
(2.2) inverse dg maps.

More than ordinary universal localization is used here.  The CKWW appendix,
via Braun--Chuang--Lazarev derived localization, proves that extension of
scalars induces the Verdier localization

```text
per(T)/thick(E) ~= per(L).                                 (2.3)
```

Thus `T->L` is a derived localization and in particular a homological
epimorphism:

```text
L tensor_T^L L -> L                                       (2.4)
```

is a quasi-isomorphism.  One can also obtain (2.4) directly from the
idempotence of the localization functor in (2.3).

Base-change the semi-free resolution on both sides:

```text
Q_L=L tensor_T Q_T tensor_T L.                            (2.5)
```

The semi-free filtration of `Q_T` base-changes to a finite relative
semi-free filtration of `Q_L`.  Its augmentation computes the left side of
(2.4), so (2.4) proves that

```text
Q_L -> L                                                   (2.6)
```

is a dg-projective bimodule resolution.

## 3. Identification with the corrected small resolution

The terms of (2.5) are

```text
(Q_L)_0=L tensor_E L,
(Q_L)_1=L tensor_E sV tensor_E L.
```

After localization, (2.1) is an isomorphism.  It therefore gives a graded
`L`-bimodule isomorphism from `(Q_L)_1` to

```text
P_1=L tensor_E sE tensor_E L.
```

Let `u=1 tensor s1 tensor 1` in `P_1`.  With the suspension convention used
in the two-term totalization, the isomorphism is fixed on generators by

```text
Theta(s d_univ(f))=-u f=D(f).                              (3.1)
```

It is invertible because (2.2) gives

```text
Theta^(-1)(u)=-sum_i s d_univ(f_i)m_i.                    (3.2)
```

On the degree-zero term, `Theta` is the canonical identification with
`P_0`.

The horizontal boundary of a suspended universal form is

```text
f v-v f.
```

The corrected small differential satisfies

```text
d_h(-u f)=f v-v f,
```

because

```text
d_h(u f)
 =(v-sum_i f_i v m_i)f
 =v f-f v.
```

For the internal differential, the defining property of universal forms and
(3.1) require

```text
nabla(-u f)=-D(partial_+(f)).                              (3.3)
```

The connection from the preceding note gives exactly (3.3):

```text
nabla(u f)
 =t f-u partial_+(f)
 =ins_u(partial_+(f))-u partial_+(f)
 =D(partial_+(f)).
```

Thus `Theta` is an isomorphism of dg bimodules

```text
Q_L ~= P_mu.                                               (3.4)
```

In particular, the connection

```text
t=sum_i f_i u partial_-(m_i)
```

is not an ad hoc perturbation: it is the differential transported from the
standard semi-free cobar bimodule resolution through derived localization.
Equations (2.6) and (3.4) prove that `P_mu` is a finite relative semi-free,
hence dg-projective, resolution of `L`.

## 4. Reverse section and deformation retract

The forward map

```text
pi:Bar_E(L) -> P_mu
```

is a surjective dg quasi-isomorphism by the preceding note.  Since `P_mu` is
relative semi-free and `E^e` is semisimple, it is cofibrant as an
`L^e`-module.  The lifting property produces a dg section

```text
iota_mu:P_mu -> Bar_E(L),       pi iota_mu=1.              (4.1)
```

The lift can be taken relative to the first semi-free stage, so on `P_0` it
is the canonical arity-zero inclusion.  Consequently
`iota_mu pi` restricts to the identity on bar arity zero.

Chen--Li--Wang's general deformation-retract lemma applies to any dg algebra:
given dg maps satisfying (4.1) and the arity-zero identity, their recursive
bar homotopy produces

```text
1-iota_mu pi=d_bar h_mu+h_mu d_bar.                        (4.2)
```

Thus a reverse dg contraction exists in the ordinary direct-sum normalized
bar resolution.  No completed bar object and no convergence claim are needed.
The proof is existential at the level of `iota_mu`; an explicit closed formula
for that section is unnecessary for dg-projectivity.

## Source locators

- CKWW, arXiv:2109.11278v3, TeX lines 1994--2050: the conilpotent coalgebra
  `E direct-sum J^vee` and its cobar algebra.
- CKWW, arXiv:2109.11278v3, TeX lines 2143--2225: inversion of
  `V tensor_E T->T`, the Casimir inverse, the dg Leavitt algebra, and the
  derived-localization equivalence.
- Braun--Chuang--Lazarev, arXiv:1505.01146v3, TeX lines 1066--1075:
  derived Cohn localizations are homological epimorphisms.
- Chen--Li--Wang, arXiv:2007.06895v3, TeX lines 1580--1643: the general dg
  bar deformation-retract lemma used after constructing the section.

## Canonical implications

- The second campaign stratum is complete: the corrected small dg Leavitt
  resolution is dg-projective and admits a reverse bar contraction.
- The convergence concern from the first-reader audit is bypassed, not
  assumed: the resolution is obtained by finite semi-free base change and
  the bar homotopy by the general dg retract lemma.
- Claim 4 remains `open` only at the canonical-action identification.  The
  resolution needed to make that comparison is now available.
