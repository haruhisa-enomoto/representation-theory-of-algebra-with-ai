# Noncommutative associated-monoid and K1 boundary

Date: 2026-07-24T05:25:25+09:00
Agent: codex

## Outcome

Keeping Saorin's full noncommutative associated word monoid does not orient
the Cartan determinant by a universal relative-`K1` argument.

There is a completely reduced admissible presentation of a
characteristic-zero finite-global-dimension algebra whose associated word
monoid contains a nonidentity element

```text
q with q^2=q^3.
```

Thus `a=q^2` is a nontrivial idempotent and

```text
u=1-2a
```

is a unit of order two in the integral noncommutative monoid ring.
Coefficient at the empty word sends `u` to `+1`, while total augmentation
sends it to `-1`.  Hence the kernel of the constant-coefficient map on
ordinary `K1` can carry negative total-augmentation sign even for an
associated word monoid occurring at finite global dimension.

The idempotent comes from a word supported on a monomial zero path.
Remembering an absorbing monoid zero restores the same unit `1-2[0]`;
contracting `[0]` to the additive ring zero destroys the total augmentation
needed to recover the ordinary Cartan matrix.  Vertex bookkeeping therefore
does not repair the universal argument.

This does not rule out a resolution-specific theorem about the particular
generalized Cartan/right-inverse class.  It proves that such a theorem would
need new homological support information and cannot be a statement about
all normalized relative `K1` classes.

## What the noncommutative theorem supplies

For an adequate grading by a monoid `Sigma`, Saorin's generalized Cartan
matrix is

```text
G_A in M_n(Z Sigma).
```

Finite global dimension gives a right inverse over the noncommutative monoid
ring.  After abelianizing `Sigma`, the matrix becomes invertible and its
ordinary commutative determinant is a unit.  The exact statement and its
resolution proof are at
`references/derived/text/saorin-monoid-gradings-cartan.txt`, lines
192--223.

Two gaps remain before a `K1` orientation:

1. a right-invertible square matrix over a noncommutative ring need not be
   invertible, so the theorem alone need not define an ordinary `K1` class;
2. even after invertibility is obtained, total augmentation only sends the
   class to the ordinary Cartan class.  It does not orient that image.

Saorin's positive orientation theorem passes to an aperiodic commutative
monoid and uses the corresponding unit theorem.  The next example shows
that neither noncommutativity nor retention of the full word monoid supplies
an analogous universal statement.

## A finite-global-dimension periodic associated word monoid

Saorin's Example 2.10(2), at lines 544--557 of the prepared derivative,
uses arrows `alpha_1,...,alpha_8`.  Its five nonmonomial associated-word
relations are

```text
45=21,       23=68,       78=54,
16=356,      16=147,                                  (1)
```

where digits denote the corresponding arrows.  The third relation and the
exponents in Saorin's separate abelianized idempotent were visually checked
against source page 12 because the text derivative garbles them.

### The omitted zero composition

The printed relation list for Example 2.10(2) omits

```text
alpha_3 alpha_5 alpha_2=0.                             (2)
```

With the source's identifications, this is the composite
`x_13 e_32 e_21`; its final projection to the simple quotient kills the
radical element `x`.  The analogous relation is printed explicitly in
Example 2.10(1).

Taking the displayed list literally over `Q` gives

```text
dimension 42,
Loewy length 7,
C_printed=
 [[2,2,2,1],
  [1,3,3,3],
  [1,3,4,4],
  [1,3,4,5]],
det C_printed=4.
```

It therefore cannot have finite global dimension as claimed in the prose.
Adjoining the forced monomial zero (2) gives

```text
dimension 41,
Loewy length 7,
C_corrected=
 [[1,2,2,1],
  [1,3,3,3],
  [1,3,4,4],
  [1,3,4,5]],
det C_corrected=1,
simple projective dimensions [3,2,2,1].                (3)
```

Thus the corrected presentation has global dimension three.  Its completely
reduced QPA basis retains all five nonmonomial relations (1), so the
additional monomial zero changes neither the associated word monoid nor
the argument below.

Equation (3) was verified with the repository's `qpa` Python binding,
package `qpa-rust` version `0.1.0`, over `Q`, using right modules in QPA's
convention and QPA's path order.  The displayed Cartan matrix is therefore
transposed relative to the thread's left-module convention; its determinant
and all projective dimensions are unchanged.  The QPA preflight and exact
command were

```text
uv run python tools/research_preflight.py --profile qpa --json

uv run python \
  .research-scratch/cartan-determinant-proof/\
  noncommutative-monoid-k1/verify_saorin_qpa.py
```

The preflight imported the binding and passed its truncated-algebra smoke
computation.  The verifier reconstructs both presentations, computes their
completely reduced bases, dimensions, Loewy lengths, Cartan matrices, and
the four simple projective dimensions.

### Exact noncommutative periodicity

In the monoid presented by (1), put

```text
q=1212.
```

The following is an exact sequence of contextual rewrites:

```text
12121212
~12145212
~12145452
~12147852
~1216852
~12356852
~16856852
~147856852
~145456852
~145216852
~1452356852
~1212356852
~1216856852
~12147856852
~12145456852
~12121456852
~12121216852
~121212147852
~121212145452
~121212121452
~121212121212.                                         (4)
```

Every step is one use of a relation in (1), and (4) says

```text
q^2=q^3.
```

Multiplying this equality by powers of `q` gives

```text
a=q^2,       a^2=q^4=q^2=a.
```

The empty word is isolated because all relation sides are nonempty, so
`a` is not the identity.  In `Z Sigma`,

```text
u=1-2a,       u^2=1.                                  (5)
```

The same isolation makes coefficient at the empty word a ring map

```text
lambda:Z Sigma->Z,
```

and total coefficient sum is the augmentation ring map

```text
epsilon:Z Sigma->Z.
```

Equation (5) gives a genuine ordinary `K1` class with

```text
lambda_*[u]=+1,       epsilon_*[u]=-1.                 (6)
```

The rewrite certificate, the source's abelianized idempotent certificate,
the elementary idempotent-ring identities, and the Happel determinant test
are checked by

```text
uv run python \
  .research-scratch/cartan-determinant-proof/\
  noncommutative-monoid-k1/verify_models.py
```

### A matrix form of the same obstruction

For any integral unimodular matrix `C`, an idempotent `a` gives

```text
G=I+(C-I)a,
G^(-1)=I+(C^(-1)-I)a.                                 (7)
```

With

```text
C_-=[[2,3],
     [3,4]],

det C_-=-1,
```

equation (7) is a normalized two-sided-invertible matrix whose constant
coefficient is `I` and whose total augmentation is `C_-`.  This is a ring
and `K1` stress class, not the generalized Cartan matrix of the corrected
Saorin algebra.  Its purpose is to show that invertibility and normalization
alone cannot distinguish the sign.

## Why contracting zero paths does not repair augmentation

The word `q` contains the monomial zero subword `12`.  A path-sensitive
contraction therefore sends `a` to an absorbing zero.

If that zero remains a basis element in the ordinary monoid or category
ring, then

```text
[0]^2=[0],
1-2[0]
```

is again a normalized order-two unit of augmentation `-1`.

If one instead imposes `[0]=0` in the contracted ring, total augmentation
cannot descend because it formerly sent `[0]` to `1`.  The elementary
microtest is

```text
Z[x]/(x^2),       G=1+x,       G^(-1)=1-x.
```

Additively substituting `x=1` produces the ordinary Cartan entry `2`, but
this substitution is not multiplicative.  Thus contracted-ring
invertibility supplies no inverse, and no sign, for the ungraded Cartan
matrix.

Happel's two-simple algebra has only monomial defining relations, so its
associated abelianized monoid is free and its generalized determinant is
identically `1`.  It lies on Saorin's genuine positive edge and does not
test the obstruction above.

## Exact surviving target

The following stronger statement remains open:

> The particular generalized Cartan/right-inverse class produced by finite
> graded projective resolutions lies in a support-sensitive subgroup whose
> total augmentation has positive determinant.

Such a subgroup cannot be all of normalized relative `K1`, by (6).  It must
exclude classes supported on zero or noncomposable paths while retaining a
multiplicative map to the ungraded Cartan class.  Contracting those paths
destroys that map; retaining them restores the bad idempotent.  Any proof
must therefore use the actual resolution differential or another
distinguished feature of the generalized Cartan class.

## Canonical implications

- Claim 24 records the finite-global-dimension periodic associated monoid,
  the negative relative-`K1` unit, and the contracted-zero dichotomy.
- Universal noncommutative-monoid, ordinary relative-`K1`, and
  contracted-zero orientation arguments are removed from the live
  opportunity list.
- A resolution-specific support theorem remains live.
