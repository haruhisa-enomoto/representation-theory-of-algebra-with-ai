# Sections and the arrow-orbit charge obstruction

Date: 2026-08-21T14:08:38+09:00
Agent: Codex (GPT-5)

## Scope

This note audits the proposed port-forest route for a terminal
representation-finite algebra and gives a second exact decomposition of the
magnitude surplus.  Work is over an algebraically closed field, so AR-arrow
multiplicities are ordinary multiplicities.

## What finite-section theory actually gives

Bautista calls a subset `Sigma` of the AR quiver a section when

```text
M in Sigma  implies  tau M not in Sigma,
M -> X irreducible and M in Sigma  implies  X or tau X is in Sigma.
```

Here `tau=DTr`; this is Definition 1.1 of *Sections in Auslander--Reiten
Components II*, published page 158, checked against the source image.  For a
section without injectives, Proposition 1.3 gives exact Coxeter transport of
every additive function.

The weaker subsection result in Bautista's *Sections in Auslander--Reiten
Quivers*, Proposition 2.7 on published pages 89--93, has the form

```text
l(trD Sigma) = C_Sigma l(Sigma) + q,
```

where `q` is the dimension vector of a projective module for the tensor
algebra of the subsection.  Thus omitted AR middle summands give a
nonnegative, explicitly projective boundary error.  Proposition 2.8 rules out
a non-Dynkin finite subsection made entirely from periodic modules.

For a port component, lift if necessary to remove self-intersections and send

```text
L_X -> X,                     R_Y -> tau Y.
```

An internal port edge coming from `X->Y` becomes the translated AR arrow
`tau Y->X`.  This is a sectional interface; its omitted arrows are precisely
the projective/injective boundary phenomenon measured by Bautista's error.
It does **not** follow that the interface is Dynkin merely because the ambient
AR quiver is finite.  Bautista--Brenner, Theorem I and Proposition 5.2 with
Corollary 1, prove only that a non-Dynkin sectional subgraph must deform until
it meets projective and injective boundaries.  Their Section 9 constructs
representation-finite algebras realizing Euclidean sectional subgraphs.

Consequently the earlier proposed step "finite section, hence a tree" is
invalid.  Any proof of `h=0` for the port graph must use its stronger
two-sided port saturation together with the terminal absence of nonsimple
projective--injectives; ordinary sectionality is insufficient.

## Normalized port charges

Let `d_X` be the composition length of `X`.  For an AR arrow `a:X->Y`, define
the charge at each existing port by

```text
lambda_L(a) = d_Y/(d_X+d_(tau^- X))       if X is noninjective,
lambda_R(a) = d_X/(d_Y+d_(tau Y))         if Y is nonprojective.
```

Composition-length additivity at the source and target meshes says that the
charges incident with each port sum to one.  Since there are `E`
noninjective and `E` nonprojective ports,

```text
sum_a (lambda_L(a)+lambda_R(a)) = 2E.       (1)
```

Therefore, if `O` runs over the translation orbits of arrows and

```text
q(O)=sum_(a in O) (lambda_L(a)+lambda_R(a)),
```

then the magnitude surplus has the exact orbit decomposition

```text
S(A)=2E-|Gamma_1|=sum_O (q(O)-|O|).         (2)
```

If `rho(X->Y)=(tau Y->X)`, then
`lambda_R(a)=lambda_L(rho(a))` whenever both sides exist.  On a cyclic orbit
write its arrows as `a_j:X_j->X_(j-1)` and put `z_j=d_(X_j)`.  Formula (2)
restricts to

```text
q(O)=2 sum_j z_j/(z_(j-1)+z_(j+1)).         (3)
```

This makes precise why a proof by nonnegative charge on every arrow orbit is
not formal.  Positivity of the lengths alone does not imply the required
lower bound in (3).  For example, for

```text
(z_0,z_1,z_2,z_3,z_4)=(1000,1,1,2000,3000)
```

one has

```text
sum_j z_j/(z_(j-1)+z_(j+1))
 = 3000/3001 + 1/1001 + 1/2001 + 1
 < 5/2.
```

This five-tuple is not asserted to occur in an AR quiver.  It proves only
that an orbitwise argument must use the global strict-tau-category and
projective/injective boundary constraints, not just positive mesh lengths.
Negative charge defects already occur on finite arrow orbits in the existing
75-algebra QPA corpus.  For example, terminal `onepoint_bowtie_P1` has finite
orbit defects `-4/7` and `-4/15`; other finite orbits compensate them so that
the total surplus is zero.  Thus even realizable terminal length data do not
support orbitwise positivity.

## Revised proof discriminator

Cyclic arrow orbits lie wholly in the tau-periodic part.  Their total reserve
is controlled globally by the Dynkin tree class of the stable Riedtmann
component.  All transient--transient and stable--transient arrows lie in
finite arrow orbits.  The remaining target is therefore an attachment theorem:
the total negative charge defect of the finite arrow orbits is at most the
Dynkin reserve of the stable part plus the transient boundary reserve.  This
is the charge form of the existing exact port inequality `C>=b+h`.

## Source locators

- R. Bautista, *Sections in Auslander--Reiten Quivers*, especially published
  pages 84--95 and Propositions 2.7--2.8.  Targeted Benson derivative:
  `references/derived/text/bautista-sections-ar-quivers.txt`.
- R. Bautista, *Sections in Auslander--Reiten Components II*, especially
  Definition 1.1 and Proposition 1.3 on published pages 158--161.  Targeted
  Benson derivative and checked definition image:
  `references/derived/text/bautista-sections-ar-components-ii.ocr.txt` and
  `references/derived/pages/bautista-sections-ar-components-ii/sections-in-Auslander-Reiten-components-II_p2.png`.
- R. Bautista and S. Brenner, *Replication Numbers for Non-Dynkin Sectional
  Subgraphs in Finite Auslander--Reiten Quivers and Some Properties of Weyl
  Roots*, Theorem I, Proposition 5.2 and Corollary 1, and Section 9.2:
  `references/derived/text/bautista-brenner-replication-numbers.txt`.

## Canonical implications

- Claim 12 records the exact normalized arrow-orbit decomposition (2)--(3).
- The finite QPA evidence contains negative individual arrow-orbit defects;
  only a global compensation statement remains viable.
- The port-section opportunity must not invoke ordinary finite-section theory
  to conclude `h=0`; the missing input is two-sided saturation plus terminal
  boundary control.
- Orbitwise charge positivity is not an available formal lemma.  The viable
  cyclic route is the global stable-reserve versus finite-attachment bound.
