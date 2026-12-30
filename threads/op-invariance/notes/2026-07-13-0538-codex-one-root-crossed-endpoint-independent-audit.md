Date: 2026-07-13 05:38 JST
Agent: codex
Type: proof

# Independent audit of the one-root crossed-endpoint gate

## Verdict

I independently audited
`2026-07-13-0528-codex-one-root-crossed-endpoint-gate.md`.  The one-root
bottom-simple theorem and the two endpoint/core equivalences pass.  No unary
hypothesis is needed.  The only expository detail worth making explicit is
that the dual argument uses essentiality of the injective envelope.  Also,
"at a crossed wall" means that at least one of the two incidences holds, not
that both must hold simultaneously.

Precisely, let `A` be basic and representation-finite over an algebraically
closed field, and suppose `P_a` is its unique noninjective indecomposable
projective.  The projective-injective indecomposables account for all but one
of the indecomposable injectives, so the remaining injective `I_b` is uniquely
determined and is nonprojective.  Then

```text
S_a in ind Fac(inj A)  iff  S_a divides top(I_b),
S_b in ind Sub(proj A) iff  S_b divides soc(P_a).       (1)
```

If both right-hand incidences in (1) fail, then

```text
f_Q^1(A)=1=f_S^1(A).                                   (2)
```

The Q assertion in (2) already follows from failure of the first incidence;
the S assertion already follows from failure of the second.

## 1. Endpoint/core equivalences

For the first equivalence, a simple module is a factor of a finite direct sum
of injectives exactly when one indecomposable injective has a nonzero map to
it.  Every injective other than `I_b` is projective-injective.  If such an
injective is `P_c`, then

```text
Hom_A(P_c,S_a) nonzero  implies  c=a,
```

because `top(P_c)=S_c`.  But `P_a` is not injective.  Hence `I_b` is the only
possible injective source, and a nonzero map `I_b -> S_a` is epimorphic and
factors through `top(I_b)`.  This proves the first equivalence in (1), in both
directions.

Dually, if `S_b` embeds in a direct sum of projectives, one component embeds
it in an indecomposable projective.  Any projective-injective target is some
`I_c`, and its simple socle forces `c=b`; that would make `I_b` projective.
Thus the only possible target is `P_a`, and an embedding exists exactly when
`S_b` occurs in `soc(P_a)`.  This proves the second equivalence.

The note's corner interpretation is also correctly sided.  The two conditions
say, respectively, that the `e_a A e_b` component meets the left socle of
`A e_b` and the right socle of `e_a A`.

## 2. Projective-cover argument and the unique Q singleton

Put

```text
K_Q=ind Fac(inj A),       X_Q=ind A-K_Q.
```

An indecomposable projective lies in `K_Q` exactly when it is injective: an
epimorphism from a sum of injectives onto a projective splits.  Therefore
`P_a` is the unique projective in `X_Q`.

For any `x in X_Q`, the projective cover of `x` contains `P_a`.  Otherwise
all its summands would be projective-injective and its cover would exhibit
`x` as a factor of a sum of injectives.  The projective cover induces an
isomorphism on tops, so `S_a` occurs in `top(x)` and

```text
x ->> S_a.                                             (3)
```

Assume `S_a` does not divide `top(I_b)`.  By (1), `S_a` belongs to `X_Q`.
In the contraction by the closed core `K_Q`, equation (3) gives

```text
S_a in cl_Q({x})                 for every x in X_Q.   (4)
```

I independently checked the anti-exchange input.  Quotient closure satisfies
the relative cancellation lemma: for closed `C` and indecomposable outsiders
`X,Y`, mutual membership in `Fac(C+Y)` and `Fac(C+X)` forces `X isomorphic Y`.
One composes the two epimorphisms; if no resulting `X -> X` component is a
unit, nilpotence of the radical of the local artinian ring `End_A(X)` iterates
the `X` components away and puts `X` in `C`, a contradiction.  Hence quotient
closure is a convex geometry, and contraction by `K_Q` retains anti-exchange
with empty closure of the empty set.

If a distinct `y` lay in `cl_Q({S_a})`, then (4) would also put `S_a` in
`cl_Q({y})`, contradicting anti-exchange.  Thus

```text
cl_Q({S_a})={S_a}.
```

Every other singleton closure contains the distinct point `S_a` by (4).
Consequently `S_a` is the unique closed relative singleton and hence the
unique member of the outer fringe of `K_Q`.

For completeness, the coefficient interpretation is exact.  A faithful
quotient-closed class contains every injective: for its finite faithful
additive generator `M`, the evaluation embedding `A -> M^r`, followed by
injective extension of maps `A -> I`, shows that every injective `I` is in
`Fac(M)`.  Conversely the injective cogenerator is faithful.  Thus `K_Q` is
the least faithful Q-closed class, and faithful classes of size `|K_Q|+1`
are exactly its closed relative singletons.  Therefore `f_Q^1=1` with the
definition used in the faithful-coefficient ledger.

## 3. Dual injective-envelope argument

Put `K_S=ind Sub(proj A)` and `X_S=ind A-K_S`.  If the injective envelope
`E(x)` of `x in X_S` had only projective-injective summands, then it would
embed `x` in a sum of projectives, contrary to `x in X_S`.  Hence `I_b` is a
summand of `E(x)`.

Here is the implicit essentiality step.  The simple socle `S_b` of that
`I_b` summand is a nonzero submodule of `E(x)`.  Since `x` is essential in
its injective envelope, `S_b cap x` is nonzero; simplicity gives

```text
S_b subset x.                                           (5)
```

If `S_b` does not divide `soc(P_a)`, equation (1) puts `S_b` in `X_S`.
Equation (5) and anti-exchange for the contracted submodule convex geometry
then show exactly as above that `{S_b}` is its unique closed singleton.
The dual faithful-normal-form argument identifies these relative singletons
with the coefficient `f_S^1`, so `f_S^1=1`.  This proves (2).

## 4. Literature and remaining-scope audit

The note does not overstate the Iyama or classification inputs.

- Iyama, *tau-Categories II: Nakayama Pairs and Rejective Subcategories*,
  Proposition 2.2 really gives a simple terminal socle only after a Nakayama
  pair is supplied (`references/derived/text/iyama-tau-categories-II.txt`,
  lines 539--553).  The existence argument used later assumes the additional
  orderlike/finite-length conditions (same file, lines 747--806).  None of
  those hypotheses is proved for the costable boundary in the one-root
  problem, so the source does not close the crossed wall.
- Fang--Hu--Koenig define an almost self-injective algebra using both
  `nu-domdim(A)>=1` and at most one noninjective projective
  (`references/items/arxiv/1607.03513v1/source/FHK-20160712.tex`, lines
  765--772).  Their `A_2` path-algebra example has `nu-domdim=0` despite the
  relevant one-projective defect (`ibid.`, lines 539--544).  Thus the bare
  one-root hypothesis cannot invoke their machinery.
- Aihara--Chan--Honma's main theorem starts with a symmetric algebra `B` and
  an indecomposable nonprojective `B`-module `M`, and concerns the
  gendo-symmetric algebra `End_B(B+M)`; its general output is an almost
  `nu`-stable derived equivalence to `C/soc(P)`
  (`references/items/arxiv/2012.14994v1/source/gbt26.tex`, lines 219--234;
  ambient field/module conventions at lines 241--245).  The one-root
  hypothesis alone supplies neither this presentation nor an invariance
  theorem for faithful singleton counts.

Accordingly, the theorem settles exactly the complement of the union of the
two crossed walls.  If one incidence holds and the other fails, it determines
only one of the two singleton coefficients; FL1 on that wall is still open.
No assertion about the general crossed case, legal rejection splices, or a
boundary Nakayama pair is smuggled into the proof.

## Proposed ledger changes

None without owner instruction.  If recorded, the one-root bottom-simple
theorem and endpoint/core equivalences may be marked
`proved/agent; independently verified: codex 2026-07-13`.  Leave every case
with at least one crossed endpoint incidence open.
