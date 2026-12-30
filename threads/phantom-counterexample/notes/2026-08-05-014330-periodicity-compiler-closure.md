# Closure of the standard Periodicity-conjecture compilers

Date: 2026-08-05T01:43:30+09:00
Agent: codex

## Status and exact target

The Periodicity Conjecture asks whether a finite-dimensional algebra whose
simple modules are all periodic must itself be periodic as a bimodule.  Over
`C`, all simples are periodic exactly when the algebra is twisted periodic:

```text
Omega^n_{B^e}(B) ~= {}_1 B_phi.
```

It is genuinely periodic exactly when the associated class `[phi]` has
finite order in `Out(B)`.  See Chan--Darpö--Iyama--Marczinzik,
arXiv:2012.11927v4, `arxiv-source.tex` lines 587--604 and 650--673.  A
counterexample therefore needs an infinite-order outer twist; merely
producing a periodic stable category proves only the antecedent.

All standard ways currently available to compile the Krah/KLS phantom into
this setting fail.  This is a durable search closure, not a counterexample
and not campaign completion.

## 1. Pure finite-period folds

The generator--Gorenstein-projective lemma in P14 proves that every KLS
fold-endomorphism algebra in a nonselfinjective IG ambient algebra is itself
nonselfinjective.  Thus its periodic Gorenstein-projective objects do not put
all ordinary simples into the Periodicity antecedent.

There is also a stronger simple-specific obstruction which remains valid
independently of selfinjectivity.  For Mattoo's projected skyscraper `G_x`,

```text
dim Ext^*(G_x,G_x)=(1,14,92,139,60)
```

in degrees `0,...,4`.  In the period-two stable corner, if `J` is the
radical, then

```text
dim J=152,       J^3=0,
r=dim J^2<=60,  e=dim J/J^2>=92.
```

The residue-field Betti numbers obey

```text
b_(n+1) >= e b_n-r b_(n-1),                               (1)
```

and hence grow exponentially.  For periods three and four, the corresponding
radical-square-zero corners give Betti numbers `139^n` and `60^n`.

For every period `p>4`, put the degree-four space into Laurent degree minus
one.  The top-amplitude bar argument shows that all pure words survive, so

```text
dim Ext^{n(p-3)}(S_x,S_x) >= 60^n.                         (2)
```

Thus the marked simple is not periodic in any pure period `p>=2`.  For
`p<=4` the stable corner is also a nonsemisimple local algebra with socle
dimension greater than one, hence is not selfinjective.

The original 13-object exceptional complement fails in the opposite way.
Its minimal multipointed self-Ext algebra is the directed radical-square-zero
algebra

```text
C=K direct-sum V[2].
```

For every `p>=2`, the derived quotient is

```text
Q_p ~= C tensor C[z],       |z|=-p.                        (3)
```

The directed algebra `C` has finite global dimension (at most three), and
the Laurent-polynomial half in (3) has a length-one Koszul resolution.  Its
multipointed Koszul dual is therefore bounded.  Each new vertex simple has
eventually vanishing self-Ext and is not periodic.  Consequently every pure
finite-period version of the original KLS endomorphism construction misses
the all-simple-periodic antecedent.

The Ext dimensions used above are in Mattoo, arXiv:2510.26107v1,
`Arxiv-10.29.25-Submission.tex` lines 350--407; the degree-two vanishing
pattern that makes `C` radical-square-zero is at lines 149--158.

## 2. Standard selfinjective completions

The pure-shift ambient algebra `Gamma tensor I_p`, with `I_p` the
radical-square-zero cyclic Nakayama algebra, is IG but not selfinjective.
Restriction to `Gamma` would otherwise make `D Gamma` projective, impossible
for the nonsemisimple finite-global-dimension algebra `Gamma`.  The same
argument closes the skew dual-number realization
`Gamma direct-sum {}_1 Gamma_phi`.

Replacing the regular bimodule by the dual bimodule gives a selfinjective
trivial or repetitive extension, but inserts the Serre functor.  The theorem
of Chan--Darpö--Iyama--Marczinzik says

```text
T(E) is twisted periodic
  iff gldim(E)<infinity and E is twisted fractionally Calabi--Yau,          (4)
```

with the same antecedent for admissible repetitive-orbit algebras; see
arXiv:2012.11927v4, lines 830--849 and 1545--1563.  Hence none based on the
KLS algebra, an enlarged fold algebra, or `Gamma tensor I_p` has all simples
periodic, because the base has infinite global dimension.

Krah's finite-global-dimension algebra `Gamma` is not twisted fractionally
Calabi--Yau either.  A relation `nu^l=[m]phi^*`, evaluated on the tilting
bundle on `X=Bl_10(P^2)`, would force a nonzero power of `omega_X` to be
trivial; this contradicts `K_X^2=-1`.  The exceptional quotient `C` is also
not twisted fractionally Calabi--Yau.  Its Coxeter transformation satisfies

```text
char(Phi)=(x+1)^13,
(Phi+I)^3=0,       (Phi+I)^2!=0,                            (5)
```

and consequently has infinite order, whereas an algebra automorphism has
finite permutation action on the classes of simples.  Thus trivial and
standard repetitive completions of both natural finite-global-dimension
bases fail the antecedent in (4).

Tensoring a selfinjective completion with another nonsemisimple periodic
factor does not help: the tensor product of two minimal resolutions has at
least `n+1` nonzero summands in degree `n`, so a tensor product of
nonprojective simples has unbounded complexity and is not periodic.

## 3. The exact remaining monodromy problem

A KLS-derived Periodicity counterexample now requires a genuinely
nonstandard Frobenius or socle completion.  If a selfinjective algebra `B`
realized a period-`p` phantom stable category, the twist in

```text
Omega^p_{B^e}(B) ~= {}_1 B_phi
```

would act trivially on `stmod B`; hence `phi` must be stably inner.  To
refute the conjecture, its class must simultaneously have infinite order in
`Out(B)`, with no independent untwisted bimodule period.

This combination is possible in isolation.  For

```text
R=C[t]/(t^3),       phi(t)=t+t^2,
```

`phi` is stably inner and `phi^m(t)=t+m t^2`, so it has infinite outer order
in characteristic zero.  Ivanov--Volkov's criterion is at
arXiv:1212.2619v3, `arxiv-source.tex` lines 328--337.  But `R` itself is a
periodic symmetric Nakayama algebra, so this is not a counterexample.  It
only isolates the missing ingredient: KLS periodization controls the stable
action, while Periodicity requires control of the lift through

```text
Out(B) -> Aut(stmod B).
```

No present KLS construction controls that kernel.

## Canonical implications

- Close every pure finite-period fold of both the original exceptional
  complement and the projected skyscraper as a Periodicity candidate.
- Close tensor, skew-dual-number, trivial-extension, and standard repetitive
  completions as ways to put the KLS construction in the conjecture's
  antecedent.
- Replace the vague goal “find a selfinjective periodic realization” by the
  sharper monodromy requirement: an infinite-order stably inner syzygy twist
  with no untwisted period.
- Do not treat twisted periodicity, or periodicity of the stable suspension,
  as a counterexample without verifying infinite order in `Out(B)`.
