# Small-field specializations and first `tau_2` growth

Date: 2026-08-11T19:59:48+09:00
Agent: codex

## Purpose

The first checkpoint showed that the direct Section 2 generator-cogenerator
`R+DR` is not 2-cluster tilting.  The next construction copied the successful
Marczinzik--Owens recipe: start at `DR`, follow `tau_2=tau Omega=DTr Omega`,
and add the orbit summands.  This note records the exact first translate and
why the published 48-dimensional algebra is a poor orbit-completion seed.

## Valid small-characteristic specializations

The Section 2 presentation of Böhmler--Marczinzik has integral coefficients.
QPA tests of its coefficientwise reductions over

```text
GF(2), GF(3), GF(5), GF(7), GF(11)
```

gave, in every case, a 48-dimensional local algebra with two-dimensional
socle that is not self-injective, together with

```text
Ext_R^1(DR,R)=0.
```

This is a finite computation over exactly those five prime fields; no
all-characteristics statement is asserted.  It permits use of the source
engine's specialized binary backend without changing the conjecture or the
constructional mechanism.

For comparison, the direct `GF(2)` candidate has exactly the same Cartan
matrix as the earlier `GF(101)` candidate,

```text
[[48,48],[49,48]],
```

so its determinant remains `-48` and it still has infinite global dimension.

## Computing the first translate without constructing it

Put `N=Omega(DR)`, and take a minimal projective presentation

```text
P_1 -> P_0 -> N -> 0.
```

By definition, `Tr(N)` is the cokernel of the induced map
`Hom_R(P_0,R) -> Hom_R(P_1,R)`.  Its kernel is `Hom_R(N,R)`, so taking
dimensions gives

```text
dim DTr(N)
  = dim Hom_R(P_1,R) - dim Hom_R(P_0,R) + dim Hom_R(N,R).
```

The algebra is local of dimension 48.  If `beta_0(N)` and `beta_1(N)` are
the ranks of `P_0` and `P_1`, this becomes

```text
dim tau_2(DR)
  = 48(beta_1(N)-beta_0(N)) + dim Hom_R(N,R).
```

This identity is purely formal and avoids constructing the large transpose
module.

## Exact `GF(2)` result

QPA 0.1.0, using right modules and the exact arXiv:2608.09701v1
presentation, returned

```text
dim Omega(DR)       = 48,
dim Omega^2(DR)     = 384,
beta_0(Omega(DR))   = 9,
beta_1(Omega(DR))   = 126,
dim Hom(Omega(DR),R)= 47.
```

Therefore

```text
dim tau_2(DR) = 48(126-9)+47 = 5663.
```

In particular, `tau_2(DR)` is not isomorphic to the 48-dimensional regular
module.  This does not prove that a later `tau_2` iterate can never return to
`R`; it proves only the exact first-step dimension.  However, it shows that
the five-summand orbit computation from the six-dimensional
Marczinzik--Owens example does not transfer as a comparably small
construction.

Two attempts to construct the full first translate were stopped as bounded
pilots after producing no output in about twenty minutes; the direct
dimension formula supersedes those operational failures.  Their runtimes are
not mathematical evidence and do not exclude a later orbit return.

## Consequence for the hunt

The active route now moves one level earlier in the construction.  Instead of
forming a 5663-dimensional first orbit summand, screen smaller exact
paper-derived algebras for all of the following before attempting an orbit:

1. commutative, split local, and non-Gorenstein;
2. `Ext_R^1(DR,R)=0`;
3. modest first Betti growth for `Omega(DR)`; and
4. a unimodular Cartan matrix after the proposed orbit summands are added.

The first finite stratum is the three one-dimensional socle quotients of the
`GF(2)` Section 2 algebra.  This is an exact three-case family, not random
sampling.

## Reproduction

The durable command is

```text
uv run python experiments/boehmler-marczinzik-counterexample-campaign/probe_cluster_candidates.py section2-tau2 --prime 2 --output data/boehmler-marczinzik-counterexample-campaign/section2-tau2-first-dimension.json
```

The computation is deterministic, uses Python 3.12.11 and `qpa` 0.1.0, and
uses the source TeX SHA-256
`f392d335883016ee8ea07323a5ad867167f03fca82b3fc4454c313baf8e4ee3f`.

## Canonical implications

- The Section 2 integral presentation has valid dual-Ext-vanishing
  specializations over each of the five tested prime fields.
- Over `GF(2)`, the exact first `tau_2` translate of `DR` has dimension 5663.
- A smaller seed algebra, rather than full orbit completion of this
  48-dimensional example, is now the active construction route.
