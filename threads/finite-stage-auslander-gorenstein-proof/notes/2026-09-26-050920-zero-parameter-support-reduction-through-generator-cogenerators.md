# A zero-parameter support reduction through generator-cogenerators

Date: 2026-09-26T05:09:20+09:00
Agent: codex
Status: proved/agent, using the audited universal equivalences in homological-implications:27
Scope: finite-dimensional algebras over each fixed field k

## Statement and the distinction between the two reductions

The [corner descent](2026-09-25-235535-corners-containing-both-finite-grade-supports.md)
preserves a given unequal-support obstruction after deleting every label
outside the two finite-grade supports. It leaves two apparent tasks:
force equality in the reduced unequal-support case, and settle the
generator problem for an algebra whose supports already agree.

For a universal proof, the first task can be restricted further and
already suffices. It is enough to prove support equality for the specific
endomorphism algebras constructed below, which have infinite dominant
dimension and whose two supports together contain every label. This is
an equivalent-strength reformulation, not a proof of the required equality.
It uses the established universal implication TC1_all,k => AG_all,k;
it is not a new proof of that implication.

Use finite LEFT modules throughout. For a basic algebra A satisfying the
full Auslander condition, fix primitive orthogonal idempotents and write

```text
T=D(eA) = the sum of its finite-pd indecomposable left injectives,
f       = the sum of the labels of its finite-id left projectives,
d       = pd_A T.
```

Here D=Hom_k(-,k). The union of two supports is the sum of the primitive
idempotents occurring in at least one of them. Dominant dimension is
infinite when every term of the minimal regular injective coresolution
is projective, with the usual value infinity for a self-injective algebra.

Let R be a basic finite-dimensional k-algebra such that

```text
Ext_R^i(DR,R)=0 for every i>0.                          (1)
```

Choose a basic additive generator N of add(R direct_sum DR), and put

```text
A_R = End_R(N)^op,
H   = Hom_R(N,-): R-mod -> A_R-mod.                    (2)
```

Endomorphisms in (2) use ordinary composition; the opposite makes H
left-valued. Choose N as one copy of each indecomposable type in the
union of the projective and injective R-modules. Let e and f be the
projections onto the projective and injective R-summands, respectively.
The common projective-injective types are common summands, not two copies.

Then A_R is basic and has the following properties:

1. It has infinite dominant dimension and satisfies the full Auslander
   condition, with d=0.
2. Its canonical supports are exactly e and f as just defined. In
   particular, e union f=1.
3. If R has s simple types and p projective-injective indecomposable
   types, then

   ```text
   s(A_R)=2s-p,
   |e|=|f|=s,  |e intersection f|=p,
   |e minus f|=|f minus e|=s-p.                         (3)
   ```

4. Both canonical corners are isomorphic to R:

   ```text
   e A_R e ~= R ~= f A_R f.                            (4)
   ```

5. One has

   ```text
   e=f  <=>  R is self-injective  <=>  A_R is self-injective.
                                                               (5)
   ```

No splitting or perfection hypothesis on k is needed.

## Full faithfulness and the projective-injective labels

Because N contains R as a direct summand, H is fully faithful on all
finite R-modules. Here is the elementary check, including the scope beyond
add(N). An A_R-linear map H(X)->H(Y) restricts on the R component to an
R-linear map u:X->Y. For h:N->X and n in N, precompose h with the map
R->N taking 1 to n. A_R-linearity then shows that the image of h takes
n to u(h(n)). Thus the original map is H(u). Conversely every H(u) is
A_R-linear. The functor H also preserves monomorphisms.

An indecomposable summand U of N labels the indecomposable projective
H(U) and the indecomposable injective D Hom_R(U,N) of A_R. Explicitly,
if a_U is its primitive idempotent, then

```text
A_R a_U ~= Hom_R(N,U),
D(a_U A_R) ~= D Hom_R(U,N).                            (6)
```

For every indecomposable projective P over R, let
nu_R P=D Hom_R(P,R), its corresponding indecomposable injective. The
usual projective tensor-Hom duality gives

```text
H(nu_R P) ~= D Hom_R(P,N).                             (7)
```

Since nu_R P belongs to add(N), the left side of (7) is projective over
A_R; the right side is injective by (6). In particular, a projective
label belonging to an injective R-summand is an injective A_R-module,
and its injective label belongs to a projective R-summand.

There are no other projective-injectives. Indeed, if H(U) is injective
over A_R, then U is injective over R: given an R-monomorphism X->Y,
apply H, extend any map H(X)->H(U) using injectivity, and lift the
extension back using full faithfulness. Thus the indecomposable
projective-injective A_R-modules have exactly the projective labels f
and, by (7), exactly the injective labels e. This label calculation
itself does not require (1).

## Infinite dominant dimension and the exact finite-grade supports

All positive self-Ext groups of R direct_sum DR vanish under (1).
The source R is projective, the target DR is injective, and (1) removes
the only remaining summand Ext_R^{>0}(DR,R). Hence

```text
Ext_R^{>0}(N,N)=0.                                     (8)
```

Apply H to an injective coresolution of N over R. Equation (8) makes
the resulting complex exact, beginning with H(N), the left regular
A_R-module. Every injective term belongs to add(DR), so (7) makes its
image projective-injective. Removing redundant injective summands
gives a minimal coresolution with projective-injective terms. Therefore

```text
domdim A_R=infinity.                                  (9)
```

In particular, A_R satisfies the full left Auslander condition and,
by its standard symmetry, the full right condition.

For any finite-dimensional algebra of infinite dominant dimension,
the finite-id projectives are exactly the projective-injectives.
A finite minimal injective coresolution of a projective has only
projective-injective terms. Split backward from its last projective
term to see that the original projective is injective. The converse
is immediate. Applying the same assertion on the opposite side,
using the left-right symmetry of dominant dimension and duality,
shows that the finite-pd injectives are exactly the projective-injectives.
These are also instances of the finite-core facts used in
[homological-implications:94 and 125](../../homological-implications/CLAIMS.md#94-finite-pd-modules-under-the-auslander-condition-and-injective-cuts).

Consequently (6)--(9) identify the canonical finite-pd injective
support with e and the canonical finite-id projective support with f,
and d=0. Every projective-injective type occurs already in the first
regular injective term: embed it as a summand of a finite sum of copies
of A_R, embed that sum in its injective envelope, and split the embedding
by injectivity. No finite-grade type is being inferred from cardinality
alone.

## Counts, corners, and self-injectivity

Because R is basic, the left modules R and DR each contain one copy
of every projective and every injective type, respectively. This
remains true over a nonsplitting field: the simple factors of
R/rad R are division algebras, with no matrix multiplicities.
Removing the p duplicate types gives (3). An endomorphism algebra of
a basic module is basic, so this also counts the simple types of A_R.

The summands selected by e and f are isomorphic to R and DR. Hence

```text
e A_R e ~= End_R(R)^op ~= R,
f A_R f ~= End_R(DR)^op ~= R,
```

which proves (4). The second equality uses the duality between
End_R(DR) and End_(Rop)(R_R); it does not assume R is self-injective.

Equality e=f says exactly that the projective and injective R-module
types agree. This is equivalent to R being self-injective. If R is
self-injective, N is isomorphic to R and A_R is isomorphic to R. In
the other direction, if A_R is self-injective, H(P) is injective for
every projective R-module P. The reflection argument following (7)
then makes P injective, so R is self-injective. This proves (5).

If R is not self-injective under (1), both supports of A_R are proper,
by (3). Its left regular injective dimension is infinite because
some projective label lies outside f. Its right regular injective
dimension is infinite because some left injective label lies outside e.
Thus it would be an actual full-Auslander-condition obstruction with
d=0 and e union f=1. No such R has been constructed here.

## The two ordinary quotients and the evaluation obstruction

The support quotients admit a description over R itself. Define the
two-sided trace ideals

```text
tau_L = sum im(u), u in Hom_R(_R DR,_R R),
tau_R = sum im(v), v in Hom_(Rop)(DR_R,R_R).
```

Then, without needing (1),

```text
A_R/A_R e A_R ~= R/tau_R,
A_R/A_R f A_R ~= R/tau_L.                             (10)
```

Indeed, modulo the e-ideal, the idempotent f becomes the identity,
because e union f=1. The quotient is therefore

```text
f A_R f / f A_R e A_R f
  ~= (End_R(DR) / maps through projective R-modules)^op.
```

The projective-factor ideal in End_R(DR)=R^op is tau_R, by the
[injective-cogenerator kernel calculation](../../homological-implications/notes/2026-09-09-211643-the-injective-cogenerator-and-its-stable-quotient.md),
sections 2--3. This proves the first equality of (10). For the second,
pass instead to e A_R e=End_R(R)^op. The ideal consists of maps R->R
through injectives. Their values at 1 are exactly the sums of images
of maps DR->R, namely tau_L. This proves the second equality, including
the side distinction.

The same kernel calculation identifies

```text
ker[DR -> Hom_(Rop)(Hom_R(DR,R),R)] = D(R/tau_R).       (11)
```

If this kernel were zero, DR would embed into a finite sum of copies
of R. Injectivity would split the embedding, making DR projective and
R self-injective. Conversely self-injectivity makes the kernel zero.
Thus using (11) to force the first quotient of (10) to vanish is
exactly the missing TC1 step.

Under (1), the earlier audit also identifies the stable endomorphism
ring of every syzygy of DR with (R/tau_R)^op. This persistence gives
no bound on their dimensions. Nor does an idempotent trace suffice
for a homological deletion: higher Tor would still need to vanish.
The radical-square-zero line examples in that audit have arbitrarily
long initial Ext vanishing and proper, idempotent, unequal trace
ideals whose sum is R. Consequently neither the support interpretation
nor those finite trace properties supply the required all-degree
argument.

## The universal equivalence and its dependency

For each fixed field k, the following four universal assertions are
equivalent:

1. AG_all,k: every finite-dimensional k-algebra satisfying the full
   Auslander condition is Iwanaga--Gorenstein.
2. Every basic finite-dimensional k-algebra of infinite dominant
   dimension whose canonical supports satisfy e union f=1 has e=f.
3. For every basic R satisfying (1), the supports of A_R in (2) agree.
4. TC1_all,k: every finite-dimensional k-algebra R with
   Ext_R^{>0}(DR,R)=0 is self-injective.

Assertion 1 implies 2: finite regular injective dimension together
with infinite dominant dimension gives a finite projective-injective
coresolution, whose backward splitting makes the algebra self-injective.
Both supports are then 1. The construction proves 2 implies 3, and
(5) proves 3 implies 4 for basic algebras. Reduction to a basic algebra
preserves the vanishing condition: a Morita equivalence carries the
regular projective and injective cogenerators to additive generators
of the corresponding classes, and vanishing is unchanged on replacing
either by an additive generator. It also preserves self-injectivity.

The implication 4 implies 1 is the previously audited universal
equivalence in
[homological-implications:27](../../homological-implications/CLAIMS.md#27-self-injective-transport-and-universal-nakayama-equivalences).
Its TC1 entry uses Marczinzik's three-fold endomorphism construction,
not the two-fold self-injective transfer alone. The
[September 18 source audit](../../homological-implications/notes/2026-09-18-184744-marczinzik-tachikawa-first-and-derived-equivalence-audit.md),
sections on universal consequences and the classical source boundary,
checks the implication over each fixed commutative artinian base,
hence over each fixed field used here. The present note adds the
explicit support identification to that established reduction.

Thus a universal proof of support equality for this particular family
would prove the campaign target. Equivalently, if AG_all,k fails,
there exists an obstruction of the form (2), with d=0 and unequal
supports covering all its labels. This last existence statement uses
the contrapositive of the universal implication. We have not given
an explicit construction of such an R from each supplied AG algebra.

At a fixed algebra with e=f, the unresolved generator problem remains.
The universal equivalence does not turn fixed-algebra support equality
into a proof of finite self-injective dimension. It changes which
universal class suffices for the campaign, not what equality proves
at an individual algebra.

## Canonical implications

Claim 4 retains the actual corner descent and adds the restricted
universal support-equality criterion. The ledger can focus this route
on the algebras (2), already at d=0. The missing assertion there is
still exactly that (1) forces the projective and injective R-types
to agree. No finite Ext window, module-counting argument, or equality
of the two corner algebras has proved this assertion.

The proof is agent evidence, not owner-checked. It is a consequence
of the established generator-cogenerator and universal implication
theory; no publication novelty is claimed. No computation or data
output was used, and the full campaign remains unresolved.
