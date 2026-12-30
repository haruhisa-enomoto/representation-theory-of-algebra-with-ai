# Averaging deletion orders on the universal cover

Date: 2026-09-10T08:51:27+09:00
Agent: Codex (GPT-6)

## Result and scope

Status: `proved/agent`; no independent review or formal verification of this
new argument has been performed.

The global step in the magnitude proof admits a finite positive averaging
formula which does not use residual finiteness, finite-index subgroups, or
intermediate finite covers. The argument also replaces the source/sink and
rejection construction of its uniform control package by elementary Hom and
radical calculations. The universal cover, standard-form transfer, and the
existing directed primitive-deletion theorem remain inputs.

Work over an algebraically closed field with finite-dimensional right modules.
For a basic representation-finite algebra A write

```text
sigma(A) = chi(mod A) - rank(A) = 2(N(A)-rank(A)) - a(A),
```

where N counts indecomposables and a counts Auslander--Reiten arrows with
multiplicity. Let A be connected and standard, let C -> A be its directed universal cover,
let G be the covering group, and let x lift a primitive vertex e. There is an
explicit finite subset T of Gx minus {x}, of size m, such that

```text
sigma(A) - sigma(A/AeA)
  = sum_{S subset T} w(S) Delta_x(C/(S)),                  (1)

w(S) = |S|! (m-|S|)! / (m+1)!
     = 1 / ((m+1) binomial(m,|S|)).
```

Here Delta_x is the finite local density change on deleting x, defined below.
Every weight is positive and their sum is one. Thus the directed deletion
theorem gives monotonicity, and equality forces Delta_x(C)=0 because the
empty-set weight is 1/(m+1). Its equality clause therefore still gives
thinness at any prescribed lift x.

The proof consists of an elementary locality lemma and a finite averaging
identity for equivariant functions. In particular, it does not put a
probability measure on infinitely many deletion choices or take a limit of
finite regions.

## 1. Locality from incoming Hom spaces

Let C be a locally bounded k-category. Assume that only finitely many
isomorphism classes of indecomposable finite-dimensional modules are nonzero
at any fixed object. This is the local representation-finiteness used here.
Write I for the set of indecomposable isomorphism classes. For any object set
S, the category mod(C/(S)) is the full subcategory of mod C consisting of
modules vanishing on S. Its indecomposables are exactly the surviving members
of I, and their Hom spaces are unchanged.

For Y in I define

```text
P(Y) = { Z in I : Hom_C(Z,Y) is nonzero }.
```

This set is finite: a nonzero map has a nonzero component at some object in
the finite support of Y, and local representation-finiteness applies at each
such object. Notice that Y belongs to P(Y).

Extend the following density by zero when Y does not survive:

```text
rho_S(Y) = 2 [Y is nonprojective in mod(C/(S))]
           - indeg_{C/(S)}(Y).                            (2)
```

**Locality lemma.** The value rho_S(Y) is determined by which members of
P(Y) survive, together with their fixed ambient module and map data.

For the indegree assertion, all possible sources Z of arrows into Y lie in
P(Y). The categorical radical spaces between surviving indecomposables are
unchanged by passage to the full subcategory. Moreover,

```text
rad_S^2(Z,Y) = sum_{W surviving} rad_C(W,Y) rad_C(Z,W).
```

Every nonzero summand uses W in P(Y). Hence the surviving members of P(Y)
determine rad_S(Z,Y)/rad_S^2(Z,Y), including its dimension, for every source
Z. Summing these dimensions gives the indegree. This argument allows radical
endomorphisms as well as maps between distinct indecomposables.

For projectivity, form a map b_Y to Y with one component for each element of
a k-basis of rad_C(Z,Y), for every surviving Z in P(Y). This is a finite
direct sum. If Y is projective, b_Y cannot be epic: a splitting would express
the identity of Y as an element of its radical. If Y is nonprojective, a
projective cover Q -> Y is nonsplit, and every component from an
indecomposable summand of Q is radical. The map therefore factors through
b_Y, so b_Y is epic. Consequently

```text
Y is nonprojective if and only if b_Y is epic.              (3)
```

Epimorphy is checked on the fixed vector spaces of Y. It is therefore also
determined by the stated finite data. This proves the lemma. No
almost-split sequence or rejection adjoint was used.

### A uniform package for one deletion

Fix x and put

```text
H_x = { Z in I : Z(x) is nonzero },
W_x = { Y in I : Hom_C(Z,Y) is nonzero for some Z in H_x },
V_x = union_{Y in W_x} P(Y).
```

The set H_x is finite. The same support argument, now applied to outgoing
Hom spaces, makes W_x finite, and hence V_x finite. All three sets contain
H_x. For any earlier deletion set S not containing x,

```text
rho_S(Y) - rho_{S union {x}}(Y) = 0  if Y is not in W_x.   (4)
```

Indeed, if toggling x changes the surviving members of P(Y), at least one
of those members belongs to H_x, which puts Y in W_x. Define

```text
Delta_x(C/(S)) = sum_{Y in W_x}
                    (rho_S(Y)-rho_{S union {x}}(Y)).      (5)
```

The locality lemma proves that this depends on S only through its
intersection with the union of the supports of V_x. This is a single fixed
package for all earlier deletions. It lies in the second two-sided
Hom-neighbourhood of H_x; relative source/sink terms need not be constructed.

When a finite convex full subcategory D of C contains those supports,
extension by zero also gives

```text
Delta_x(C/(S))
  = sigma(D/(S intersect D))
      - sigma(D/((S intersect D) union {x})).             (6)
```

To justify both sides of this localization, densities at the surviving
members of W_x agree because their entire incoming Hom packages lie in D.
Conversely, any density change inside D is joined by a nonzero incoming map
to a member of H_x. By full faithfulness it is already in W_x. Thus there
is no extra finite-side contribution. The statement requires a convex D;
it asserts nothing about extension by zero from arbitrary full subcategories.
Formula (6) is optional for the new average, since the established local
directed theorem applies directly to (5).

## 2. A finite averaging lemma

Let a group G act freely on sets I and O, with finitely many orbits on I
and exactly one orbit on O. Suppose that real-valued functions f_Y(S), for
Y in I and S subset O, satisfy the following conditions:

- f_Y depends only on S intersect K_Y for a finite subset K_Y of O;
- K_{gY}=gK_Y and f_{gY}(gS)=f_Y(S).

Choose x in O and representatives R for I/G. The set

```text
W = { Y in I : x belongs to K_Y }
```

is finite. In fact, if Z is an orbit representative, its relevant translates
are indexed by the finitely many g with g^{-1}x in K_Z. Set

```text
T = (union_{Y in W} K_Y) minus {x},       m=|T|,
D_x(S) = sum_{Y in W} (f_Y(S)-f_Y(S union {x})).
```

Then

```text
sum_{Y in R} (f_Y(empty)-f_Y(O))
  = sum_{S subset T} |S|!(m-|S|)!/(m+1)! D_x(S).         (7)
```

**Proof.** For a finite set K_Y and y in K_Y, let a(Y,y) be the expected
decrease in f_Y when y is added in a uniformly random ordering of K_Y.
Telescoping in each ordering gives

```text
f_Y(empty)-f_Y(O) = sum_{y in K_Y} a(Y,y).                (8)
```

Equivariance gives a(gY,gy)=a(Y,y). There is a bijection

```text
{(Y,y) : Y in R, y in K_Y}  <->  W,
(Y,gx) |-> g^{-1}Y.                                      (9)
```

Freeness on O determines g, and freeness on I ensures injectivity and the
inverse description. Hence summing (8) over R gives sum_{Z in W} a(Z,x).
All sums so far are finite.

Now choose a uniform ordering of the single finite set T union {x}. For
each Z in W, its restriction to K_Z is a uniform ordering of K_Z. Therefore
the expected sum of the changes at x is exactly sum_{Z in W} a(Z,x), and
the actual sum is D_x(S), where S is the set preceding x. The probability
of that particular predecessor set S is

```text
|S|!(m-|S|)!/(m+1)!.
```

This proves (7). Summing the weights by cardinality gives
(m+1) copies of 1/(m+1), so they sum to one. QED

This is a finite permutation argument. It uses neither amenability nor
residual finiteness of G. Freeness on both indexing sets is a genuine
hypothesis; a free action on the underlying vertices alone is not being
substituted for freeness on indecomposable modules.

### Small check of the weights and orbit reindexing

Take G=Z acting by translation on I=O=Z, with
f_i(S)=1 if neither i nor i+1 is in S, and zero otherwise. There is one
orbit representative, and its total decrease is one. At x=0 the affected
indices are -1 and 0, and T={-1,1}. The local changes for S empty, {-1},
{1}, and {-1,1} are respectively 2, 1, 1, and 0. Their weights are
1/3, 1/6, 1/6, and 1/3. The weighted sum is one, as required. In particular,
the initial local change by itself need not equal the orbitwise change.
This elementary example is a check, not evidence in place of the proof.

## 3. Application to the standard universal cover

Let A, C, G, e, and x be as in the opening statement, and set O=Gx. Use
I=ind(mod C) and f_Y(S)=rho_S(Y). Section 1 supplies equivariant finite
dependency sets

```text
K_Y = O intersect (union_{Z in P(Y)} supp Z).             (10)
```

The set W in Section 2 is exactly W_x: membership of x in K_Y says that
some Z mapping nontrivially to Y is nonzero at x. Thus an explicit T in
(1) is

```text
T = (O intersect (union_{Z in V_x} supp Z)) minus {x}.    (11)
```

The standard covering results used in the existing proof give finitely
many G-orbits on I, one for each indecomposable A-module. The action on I
is free. One can also see the latter from the finite support of a module:
an element stabilizing it permutes a nonempty finite support, so some
power fixes a vertex; vertex freeness and torsion-freeness of the free
covering group make the element trivial.

Covering preserves incoming arrow multiplicities and projectivity, whence

```text
sum_{Y in R} rho_empty(Y) = sigma(A).                    (12)
```

The same endpoint assertion holds after deleting the full orbit O. In
detail, an A-module annihilated by e has a lift because every
indecomposable A-module lifts. Its component at e is the direct sum of the
components of the lift along O, so that lift vanishes on O. Conversely,
a module vanishing on O pushes down to an A/AeA-module. The restricted
covering therefore has the required dense pushdown on indecomposables;
the usual arrow and projectivity preservation gives

```text
sum_{Y in R} rho_O(Y) = sigma(A/AeA),                    (13)
```

with zero contribution from nonsurvivors. Connectedness of the quotient is
unnecessary. Applying (7) to (12)--(13) proves (1).

Each C/(S) in (1) is locally bounded and locally representation-finite.
Its module category is a full subcategory of the directed category mod C,
so it is still directed. The local directed-deletion theorem therefore
applies to every summand, giving

```text
sigma(A) >= sigma(A/AeA).                                (14)
```

If equality holds in (14), all the finitely many nonnegative terms of
(1) vanish. In particular,

```text
Delta_x(C)=0,
dim_k Y(x)=1 whenever Y(x) is nonzero.                    (15)
```

No limiting assertion at deletion probability zero is needed: the
undeleted context has the explicitly positive weight 1/(m+1).

## 4. Consequence for the complete proof

Magnitude and rank are additive over direct products, so first reduce to a
connected representation-finite algebra Lambda. Pass to its standard
form A, which has the same rank, surplus, and AR quiver. By induction on
rank, the smaller-rank algebra A/AeA has nonnegative surplus. Equation
(14) gives sigma(Lambda)=sigma(A)>=0. The quotient need not be standard;
induction applies through its own standard form.

If sigma(Lambda)=0, the same induction forces equality in (14) for every
primitive e. Equation (15) makes every indecomposable on the universal
cover multiplicity-free. The existing projective-radical pushdown argument
then gives biseriality of A, and the established AR beta criterion and
left/right comparison transfer special biseriality to Lambda. The existing
special-biserial converse is unchanged.

Thus the complete proof can use the following chain:

```text
AR count
 -> directed local deletion (existing theorem)
 -> finite averaging of deletion orders, (1)
 -> standard-form induction
 -> thinness and projective-radical descent for equality.
```

What has been removed from this chain is residual-finite separation, the
choice of a finite-index normal subgroup, intermediate finite quotient
algebras, and degree-scaling through those covers. The elementary locality
lemma also removes source/sink rejection machinery from the averaging
step. It does not remove that machinery from the directed deletion theorem.

This gives no primitive-deletion assertion for a nonstandard presentation
of Lambda itself, and it is not a cover-free proof. The intrinsic poset
argument, boundary compensation, and standardness used in directed
deletion remain the principal mathematical simplification targets.

## Evidence and canonical implications

The new locality and finite averaging lemmas are proved in this note.
The inputs retained from the established proof are:

- Local directed deletion and its equality clause: Claim 9 and
  [the direct local formulation](2026-08-26-104221-direct-count-and-local-directed-deletion.md).
- The standard universal cover and the two endpoint orbit identifications:
  [the previous covering proof](2026-08-22-145332-finite-deletion-control-covering-average.md),
  Sections 3--5 and its source locators. No new covering theorem is claimed.
- Standard-form induction and projective descent:
  [the complete proof](2026-08-26-112321-simplified-complete-proof.md),
  Sections 4--5, and
  [the direct beta comparison](2026-09-04-161547-gabriel-beta-comparison-proof.md).

Claim 20 can use (1) as an alternative exact covering reduction, and Claim
21 keeps its statement and `proved/agent` status with a smaller dependency
chain for its global step. The earlier finite-cover average remains valid.
The paper and Lean development still implement the earlier proof; this note
does not assert correspondence of the new argument with their sources.
