# A Grothendieck basis from syzygy tails in a wide subcategory

Date: 2026-10-21T02:31:54+09:00
Agent: /root
Constructing agent: `/root/tensor_goodness`; proof preserved without independent audit.

Status: proved/agent.
Not independently audited or owner-checked. No novelty claim.
Scope: arbitrary Artin algebras and finitely generated left modules.

This theorem subsumes the [composition-factor basis theorem](2026-10-21-021314-syzygy-composition-factors-and-exact-grothendieck-basis.md),
previously recorded in resolving-pic claim 26.
The rank theorem itself uses no approximation-finiteness hypothesis
and no Hom-pairing theorem. Its counting corollary uses existing claim 22.

## The wide-subcategory theorem

Let A be an Artin R-algebra, let S_1,...,S_p represent its simple modules,
and let P_a be the indecomposable projective cover of S_a. Let C be a
resolving subcategory of mod A with its inherited exact structure.

Suppose W is a full subcategory of C satisfying the following conditions.

1. W is wide: it is closed under kernels, cokernels, and extensions in
   mod A. Thus W is an abelian category with the inherited exact
   structure. We include closure under isomorphisms and finite sums;
   closure under direct summands also follows from the kernel and
   cokernel conditions.
2. The ambient projective cover of every W-object belongs to W.
3. For every M in C there is an integer n=n(M)>=0 such that Ω^n M
   belongs to W. Here syzygies use projective covers and Ω^0 M=M.

Let I be the set of indices a with P_a in W, let q=|I|, and put
Q=direct sum of the P_a for a in I. Then W has exactly q simple-object
isomorphism classes. Choose representatives E_1,...,E_q for them.
These are simple objects of W; they need not be simple A-modules.

The following p elements form a Z-basis of K_0(C):

```text
[E_1],...,[E_q], together with [P_b] for b outside I.       (1)
```

In particular K_0(C) is free of rank s(A).

### Projective resolutions within W

For X in W, its ambient projective cover P(X) is in W by assumption.
Its kernel ΩX is in W because W is closed under kernels. Repetition
gives an A-projective resolution of X with every term in add Q.

The object Q is therefore a projective generator of the abelian
category W. It is projective because it is A-projective; it generates
because every projective cover P(X) is a finite sum of its summands.
Set B=End_A(Q)^op. Then

```text
Hom_A(Q,-) : W -> mod B                                 (2)
```

is an exact equivalence. For completeness, the usual module
presentation proof works entirely inside W: maps between objects of
add Q correspond to maps between finite projective B-modules, their
ambient cokernels belong to W, and every W-object has such a
presentation. Applying Hom_A(Q,-) to a presentation is exact because
Q is A-projective. This proves fullness, faithfulness, and essential
surjectivity.

Since Q has q pairwise nonisomorphic indecomposable summands, B has q
simple-module isomorphism classes. Hence W has the asserted q simple
objects, and every W-object has a finite composition series in W.
All of those exact sequences are exact sequences in C.

The zero category W is allowed: then q=0, Q=0, and the discussion of
(2) is interpreted with zero groups.

### Generation

For M in C, choose n with Ω^n M in W. Its initial projective resolution
gives the exact Grothendieck identity

```text
[M] = sum_(j=0)^(n-1) (-1)^j [P_j]
      + (-1)^n [Ω^n M],                                 (3)
```

where the sum is empty if n=0. Every intermediate syzygy belongs to C
because C is resolving, so all relations used in (3) are valid in
K_0(C).

The last term is an integral combination of [E_1],...,[E_q], by its
composition series in W. Every P_a with a in I is also an object of W
and hence has the same property. Decomposing the P_j into
indecomposable projectives proves that (1) generates K_0(C).

### Euler functions detecting the outside projectives

Fix b outside I. For every X in W,

```text
Ext_A^j(X,S_b)=0 for all j>=0.                           (4)
```

Indeed use the A-projective resolution of X with terms in add Q.
For a in I, Hom_A(P_a,S_b)=0, so every term of the resulting Hom
complex is zero, including the term computing Hom_A(X,S_b).

For an arbitrary M in C, dimension shifting from a syzygy in W shows
that Ext_A^j(M,S_b)=0 for all sufficiently large j. Define

```text
χ_b(M) = sum_(j>=0) (-1)^j length_R Ext_A^j(M,S_b).       (5)
```

This sum is finite for each M. The long exact Ext sequence proves
additivity on every short exact sequence in C: take a common bound
beyond the three objects' vanishing degrees and take the alternating
sum of lengths. Thus χ_b is a homomorphism K_0(C)->Z.

It vanishes on W by (4), while on indecomposable projectives it has
the values

```text
χ_b(P_a) = 0                         if a!=b,
χ_b(P_b) = length_R End_A(S_b) > 0.                       (6)
```

No splitness assumption is needed. The positive division-ring length
in (6) need not be one.

Apply all the functions χ_b to an integral relation among the
generators in (1). Equation (6) forces every coefficient on an outside
projective P_b to vanish.

### Detection of the relative-simple coefficients

The ambient functor Hom_A(Q,-):C->mod B is exact because Q is
A-projective. It induces a homomorphism

```text
K_0(C) -> G_0(B).
```

On W it is the equivalence (2), so the remaining proposed generators
[E_1],...,[E_q] map to the distinct simple classes of B. Those classes
are a Z-basis of G_0(B). Their coefficients in the remaining relation
are consequently zero. This proves independence and the theorem.

The argument does not infer that K_0(W)->G_0(A) is injective. It uses
the different exact functor to G_0(B), after Euler functions have
removed the outside-projective coefficients.

## Recovery of the previous composition-factor theorem

Suppose every composition factor of ΩM belongs to C for every M in C.
Let Σ be the set of simple A-modules in C, and take W to be the Serre
subcategory of modules whose composition factors lie in Σ.
Extension closure puts W inside C.

For S_a in Σ, the hypothesis puts ΩS_a in W. Thus P_a is in W.
The ambient projective cover of any W-object is a sum of these P_a,
so W is closed under projective covers. Also ΩM is in W for every
M in C. The theorem applies with n(M)=1.

Here the relative simples E_j are exactly the ambient simples in Σ,
and I is their index set. Thus (1) is precisely the basis of claim 26.
The new theorem permits both nonambient relative simples and arbitrary
objectwise lengths of the initial projective resolutions.

## Eventual semisimple syzygies

The following apparently weak condition is sufficient:

> For every object M of C, some syzygy Ω^n M is semisimple.

The quantifier concerns all objects of C, including their finite direct
sums, not merely its indecomposable objects.

We first show that, under this condition, every object has a syzygy
after which all subsequent syzygies remain semisimple.

Fix M in C and consider

```text
Z=M direct-sum ΩM direct-sum ... direct-sum Ω^p M.
```

This belongs to C. By the assumed condition, Ω^n Z is semisimple for
some n. Projective-cover syzygies commute with finite direct sums up
to isomorphism. Hence

```text
Ω^n M, Ω^(n+1) M, ..., Ω^(n+p) M
```

are all semisimple.

Call an ambient simple module S good if ΩS is semisimple. Make a
directed graph whose vertices are the p simple classes; from a good
vertex S draw an edge to each simple summand of ΩS. Multiplicities
do not matter for reachability. Bad vertices have no specified
outgoing edges.

Every simple occurring in Ω^(n+r) M for 0<=r<p is good, because its
syzygy is a summand of the semisimple Ω^(n+r+1) M. A bad vertex
reachable from the support of Ω^n M would have a shortest path of
length at most p-1, with no repeated vertices. It would therefore
occur in one of these first p semisimple syzygies, a contradiction.
There is no reachable bad vertex. Consequently all subsequent
syzygies of Ω^n M remain semisimple.

Let Σ_infinity consist of the ambient simple modules S in C for
which Ω^j S is semisimple for every j>=0. The preceding argument also
shows that every simple summand of Ω^n M belongs to Σ_infinity:
it lies in C by summand closure, and its future syzygies are summands
of the semisimple future syzygies of Ω^n M.

The set Σ_infinity is closed under taking simple summands of
syzygies. If S belongs to it, ΩS is a direct sum of objects of
Σ_infinity, and therefore the projective cover of S has all its
composition factors in Σ_infinity.

Take W to be the Serre subcategory generated by Σ_infinity.
Then W is wide, lies in C by extension closure, and is closed under
ambient projective covers. Every M in C has a semisimple syzygy
supported on Σ_infinity, hence has a syzygy in W. The wide-subcategory
theorem applies.

We have proved, for every Artin algebra A:

> If C is resolving and every object of C has some semisimple syzygy,
> then K_0(C) is free of rank s(A).

Its basis consists of the simples in Σ_infinity together with the
projective covers of ambient simples outside Σ_infinity.
The case Σ_infinity empty says that every C-object has finite
projective dimension and recovers the ordinary projective-resolution
basis.

The hypothesis automatically holds if a fixed power Ω^n sends all
objects of C to semisimple modules, but a uniform power is not an
assumption of this result.

## Counting consequence

If C is contravariantly finite, let add T be its class of relative
injectives. The already established Hom-pairing theorem gives

```text
rank K_0(C)=(s(A)+|T|)/2.
```

Under the wide-subcategory hypotheses, or under the eventual-semisimple
hypothesis just proved sufficient, the rank on the left is s(A).
Therefore |T|=s(A).

This is a full-Artin implication. It does not use an algebraically
closed field, unweighted dimension counts, geometric parameter
spaces, or approximation finiteness in all modules.

## Finite syzygy type and the remaining gap

Finite syzygy type alone is not the eventual-semisimple hypothesis.
For example, over A=k[x]/(x^3), let S=A/(x) and U=A/(x^2).
Their projective-cover sequences give

```text
ΩS=U,       ΩU=S.
```

Every indecomposable module has some semisimple syzygy, but
Ω^n(S direct-sum U) is isomorphic to S direct-sum U for every n and
is never semisimple. This is why the all-objects quantifier in the
corollary is necessary. The wide-subcategory theorem still applies
to C=mod A with W=mod A; the example only separates the two conditions.

More generally a finite list of eventual syzygy types does not itself
produce the W required by the theorem. Its additive closure need not
be extension closed or wide, and taking its wide closure may introduce
kernels or cokernels that do not belong to C. The resolving axioms
do not justify that enlargement.

Thus the remaining general constructive problem in this approach is
the existence, inside a given contravariantly finite resolving C, of
a wide subcategory closed under ambient projective covers and
containing an eventual syzygy of every C-object. No such existence
theorem is asserted here. We also do not replace W by a Frobenius
exact subcategory and assume that the same detectors work: the
abelian relative-simple basis and the projective resolutions in
add Q are load-bearing parts of this proof.

## Provenance and record scope

The proof and example were developed directly by the constructing
agent. The local resolving-pic catalog and relevant source catalog
were consulted before development; no prior copy of the theorem was
identified and no literature novelty claim is made. No new literature
claim or independent audit is part of this note.

The counting corollary uses existing canonical claim 22, whose proof
is at:

[Hom pairing and exact ranks](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).

No computational certificates or data outputs were produced.

## Canonical implications

Claim 26 is strengthened to the wide-subcategory theorem, retaining the
previous composition-factor and square-zero consequences as special cases.
The eventual-semisimple corollary requires the hypothesis for all objects,
including direct sums; no uniform syzygy bound is assumed. The general
existence of a suitable wide subcategory remains unproved.
