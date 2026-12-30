Date: 2026-07-13 05:28 JST
Agent: codex
Type: proof

# One-root faithful systems: the bottom-simple theorem and the crossed-endpoint gate

## 0. Outcome

Let `A` be a basic representation-finite algebra over an algebraically closed
field.  Write

```text
P_i=e_iA,                 I_i=D(Ae_i),
K_Q=ind Fac(inj A),       K_S=ind Sub(proj A).
```

Assume that all but one indecomposable projective are injective.  Write `P_a`
for the unique noninjective projective.  There is then a unique nonprojective
injective, denoted `I_b`.

This note isolates and proves the large generic part of the proposed `p=1`
FL1 theorem.  It does not require the relative faithful closures to be unary.

> **One-root bottom-simple theorem.**  If
>
> ```text
> S_a is not a quotient of I_b,
> S_b is not a submodule of P_a,                         (0.1)
> ```
>
> then each faithful relative geometry has exactly one closed singleton:
>
> ```text
> f_Q^1(A)=1=f_S^1(A).                                  (0.2)
> ```
>
> Hence FL1 holds.  On the Q side the unique addable outsider is `S_a`; on
> the S side it is `S_b`.

Equivalently, the only cases not settled by this theorem are the two crossed
endpoint incidences

```text
S_a divides top(I_b),       S_b divides soc(P_a).        (0.3)
```

Either incidence may be tested independently.  If the first one fails, then
`f_Q^1=1`; if the second one fails, then `f_S^1=1`.  Thus a one-root unary FL1
counterexample must enter at least one of the crossed endpoint walls (0.3).

This is a genuine reduction beyond abstract rooted-poset data.  A rooted chain
and a rooted bottom fork can have identical coefficients in every rank at least
two and different singleton coefficients.  The theorem identifies an actual
module-theoretic bottom object whenever the relevant crossed wall is absent.

The remaining wall is also the exact place where the tempting Iyama and
almost-self-injective classification arguments cease to be formal.  Neither
`p=1` nor unary faithful closure makes `(I_b,P_a)` an Iyama Nakayama pair, and
the published classification with one noninjective projective has additional
gendo-symmetric or `nu`-dominant-dimension hypotheses.  No general proof or
counterexample on the crossed wall is claimed here.

## 1. The endpoint incidences are exactly core membership

### Lemma 1.1

```text
S_a in K_Q    iff    S_a divides top(I_b),              (1.1)
S_b in K_S    iff    S_b divides soc(P_a).              (1.2)
```

### Proof

Since `S_a` is simple, membership in `Fac(inj A)` means that some
indecomposable injective admits a nonzero, hence epimorphic, map to `S_a`.
Every injective other than `I_b` is projective-injective.  If such an
injective is isomorphic to `P_c`, then a nonzero map

```text
P_c -> S_a
```

forces `c=a`, because an indecomposable projective has simple top `S_c`.
But `P_a` is not injective.  Thus the only possible injective source is
`I_b`, proving (1.1).  The converse is immediate from the top projection.

Dually, membership of the simple `S_b` in `Sub(proj A)` means that it embeds
in an indecomposable projective.  Every projective other than `P_a` is an
injective `I_c`, whose simple socle is `S_c`.  An embedding of `S_b` forces
`c=b`, which would make `I_b` projective.  Therefore the only possible
projective target is `P_a`, proving (1.2).  QED.

Notice that (1.1) and (1.2) are left-right dual statements, but they are not
formally equivalent on one fixed algebra.  In bimodule terms they detect the
left and right socles of the corner `e_a A e_b`, respectively.  No equality of
those two one-sided socle conditions is available for a general algebra.

## 2. Proof of the one-root bottom-simple theorem

Let

```text
X_Q=ind A-K_Q.
```

Projectives in `K_Q` are exactly the projective-injectives: an epimorphism
from a sum of injectives onto a projective splits.  Hence `P_a` lies in
`X_Q`, and it is the only projective outsider.

Take any `x in X_Q`.  Its projective cover must contain `P_a` as a summand.
Indeed, if every summand of the cover were projective-injective, then `x`
would be a quotient of a sum of injectives and hence would lie in `K_Q`.
Consequently `S_a` occurs in `top(x)`, so there is an epimorphism

```text
x ->> S_a.                                               (2.1)
```

Assume the first condition in (0.1).  Lemma 1.1 says `S_a in X_Q`.
Equation (2.1) then says, in the faithful relative closure,

```text
S_a in cl_Q({x})           for every x in X_Q.          (2.2)
```

The contraction of a convex geometry by its closed faithful core is again a
convex geometry, so anti-exchange holds at the empty relative closed set.  If
some distinct `y` belonged to `cl_Q({S_a})`, then (2.2), applied to `y`,
would give both

```text
y in cl_Q({S_a}),          S_a in cl_Q({y}),
```

contradicting anti-exchange.  Therefore

```text
cl_Q({S_a})={S_a}.                                     (2.3)
```

Thus `S_a` is addable, and (2.2) shows that no other outsider is addable:
every other singleton closure contains `S_a`.  Hence `f_Q^1=1`.

The dual argument uses injective envelopes.  Every S-outsider has an
injective envelope containing the unique nonprojective injective `I_b`, and
therefore contains `S_b` as a submodule.  If the second condition in (0.1)
holds, Lemma 1.1 places `S_b` outside `K_S`; anti-exchange makes it the unique
S-addable outsider.  Hence `f_S^1=1`, proving (0.2).  QED.

No unary-generation hypothesis entered the proof.  Under the unary hypothesis
of the present campaign, the result says more pictorially that the Q dependency
poset has unique top `P_a` and unique bottom `S_a`, while the S poset has unique
top `I_b` and unique bottom `S_b`.

## 3. Why the crossed wall is not already a rejection lemma

If both incidences in (0.3) hold, there are maps

```text
I_b ->> S_a,                S_b -> P_a.                 (3.1)
```

This resembles the endpoint data of a projective-injective insertion.  A legal
Drozd--Kirichenko rejection splice is much stronger: it supplies a specific
four-term exact sequence

```text
0 -> S_b -> I_b -> P_a -> S_a -> 0,                    (3.2)
```

equivalently the required middle image identifies
`I_b/soc(I_b)` with `rad(P_a)`, together with the associative insertion data.
The two one-sided incidences (3.1) do not construct the middle map, do not give
its kernel or cokernel, and need not imply (3.2).  Thus invoking rejection at
this point would add exactly the missing theorem.

Even when (3.2) is legal, the relative Heller equivalence proved in
`2026-07-11-2117-relative-heller-core-and-nakayama-obstruction.md` pairs
`Fac(P_a)` with `Sub(I_b)` only after quotienting maps through the inserted
projective-injective.  It pairs forced-core objects, not the two contracted
faithful closure systems.  The legal A3 collision in that note shows why it
does not automatically count optional leaves.

## 4. Exact limit of the Nakayama-pair route

For the ordinary Nakayama indexing, the projective `P_a` is paired with
`I_a`, not with the unique nonprojective injective `I_b` unless `a=b`.
This is precisely the crossed-index warning already proved in
`2026-07-11-2117-relative-heller-core-and-nakayama-obstruction.md`.

If `a=b`, the indices line up, but a second gap remains.  Iyama's support
`s^+(P_a)` records modules whose projective cover has `P_a` as a summand;
our outsider set deletes those among them which are nevertheless generated
by injectives.  By Lemma 1.1 these extra core points can occur exactly at the
crossed wall `S_a | top(I_a)`.  Dually the same issue occurs for
`s^-(I_a)`.  Thus the support bijection becomes directly compatible with the
outsider sets in the wall-free case, which Section 2 has already settled,
but does not remove the wall.

There is an equivalent stable-Auslander formulation.  Put

```text
B=Gamma/Gamma i Gamma,
p=e_(P_a),                 t=e_(tau I_b),
L_x=pBe_xB,                R_x=Be_xBt.
```

The desired stronger assertion would say that `L_t` is contained in every
nonzero coordinate ideal `L_x` (and dually for the columns), or at least that
the two coordinate families have the same number of minima.  An Iyama
Nakayama pair for the corresponding boundary endpoints would give a simple
socle at the end of the invertible ladder; see *tau-Categories II*,
Proposition 2.2 in
`references/derived/text/iyama-tau-categories-II.txt`, lines 499--553.
But the costable boundary is not known here to be an orderlike tau-category,
and the existence theorem used for orders has extra hypotheses (same text,
lines 760--806).  Declaring `(tau I_b,P_a)` a Nakayama pair is therefore the
missing boundary theorem, not a consequence of `p=1`.

This also explains why the D4 partial-spanning obstruction in
`threads/faithful-coefficient/notes/2026-07-11-1928-stable-socle-top-obstruction.md`
does not disappear formally: a coordinate ideal can meet the terminal socle
in a proper nonzero subspace without containing the whole terminal coordinate.
The one-root condition makes a simple-socle theorem plausible, but does not by
itself prove it.

## 5. Classification audit

The available classifications cannot be applied to every algebra in this
note.

1. Fang--Hu--Koenig define an almost self-injective algebra by the conjunction
   of `nu-domdim(A)>=1` and at most one noninjective projective
   (`references/items/arxiv/1607.03513v1/source/FHK-20160712.tex`, lines
   765--793).  The path algebra of `1->2` already has exactly one
   noninjective projective but `nu-domdim=0` (same source, lines 539--544).
   Thus `p=1` does not imply their hypothesis.
2. Aihara--Chan--Honma classify representation-finite **gendo-symmetric**
   algebras of the form `End_B(B+M)` with one added indecomposable.  Their
   theorem assumes a symmetric base and concludes only an almost
   `nu`-stable derived equivalence to `C/soc(P)` in general
   (`references/items/arxiv/2012.14994v1/source/gbt26.tex`, lines 214--234).
   The present `p=1` hypothesis does not imply gendo-symmetry, and faithful
   leaf counts are not known to be invariant under that derived equivalence.

Hence those papers provide useful models for the wall, especially genuine
socle quotients of representation-finite symmetric algebras, but not a
classification proof of FL1 in the stated scope.

## 6. Remaining sharply bounded problem

The unsolved one-root unary case is now:

> Assume at least one crossed endpoint incidence in (0.3).  Prove that the
> corresponding rooted faithful dependency poset still has one minimal
> element, or prove directly that the Q and S numbers of minima agree.

Two noncircular sufficient lemmas would finish it:

1. a representation-finite exclusion of the crossed incidence(s); or
2. a boundary Nakayama/simple-socle theorem making the terminal coordinate
   essential in the primitive row and column modules.

Neither follows from the presently checked Iyama statements.  Abstract rooted
poset coefficients cannot replace it because of the chain--bottom-fork
collision.

## Proposed ledger changes

None without owner instruction.  If recorded, add the one-root bottom-simple
theorem as `proved/agent`: FL1 holds, in fact both singleton coefficients are
one, whenever `S_a` is not in `top(I_b)` and `S_b` is not in `soc(P_a)`.
Record (1.1)--(1.2) as the exact crossed-endpoint gate and leave the crossed
one-root unary case open.
