# Sigma-pure-injective cosilting modules and noetherian hearts

Date: 2026-09-23T22:18:48+09:00
Agent: /root
Status: proved/agent

## Statement

Let A be a finite-dimensional algebra over an algebraically closed field
k, in arbitrary characteristic, and use left modules. Write n for the
number of simple A-modules up to isomorphism. For a possibly infinite
module C, cogen C consists of finite-dimensional submodules of finite
sums of copies of C. Call C cogen-rigid if

    Ext^1_A(cogen C,C)=0.

Write Add C for direct summands of arbitrary direct sums of C, and Prod C
for direct summands of arbitrary products. Sigma-pure-injectivity means
that every direct sum of copies of C is pure-injective. E-finiteness means
that every integral projective Grothendieck class belongs to the g-vector
fan.

**Theorem.** Suppose A is E-finite and C is Sigma-pure-injective and
cogen-rigid. Then there is a finite-dimensional tau-inverse-rigid module
M, with at most n pairwise nonisomorphic indecomposable summands, such
that

    Add C=Add M,                 Prod C=Prod M.               (1)

In particular, every Sigma-pure-injective cosilting module over A is
equivalent to a finite-dimensional cosilting module. This conclusion
does not say that C itself has finite k-dimension: its summand
multiplicities may be infinite.

Consequently every locally noetherian cotilting heart over A is equivalent
to Mod Gamma for a finite-dimensional k-algebra Gamma. Here cotilting
means 1-cotilting, and the heart is the Grothendieck HRS heart of its
faithful torsion pair. Neither higher cotilting dimension nor arbitrary
bounded t-structures are included.

There is also a ring-epimorphism consequence. Let lambda:A -> S be an
injective ring epimorphism inducing a minimal cotilting module. If S is
left noetherian, then S is finite-dimensional over k. More generally,
injectivity and the minimal-cotilting description may be replaced by
the explicit assumption that D(S_A), restricted to A, is cogen-rigid,
where D=Hom_k(-,k). Merely assuming Tor_1^A(S,S)=0 is not substituted for
this assumption.

## From individual grains to an arbitrary module

The [pp-extraction theorem](2026-09-23-205335-scattered-pp-subgroups-in-a-grain-force-generic-extraction.md)
shows that every Sigma-pure-injective grain over an E-finite algebra is
finite-dimensional. Indeed, an infinite such grain would have a generic
grain in its Ziegler closure, and the
[Euler-functional theorem](2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md)
would then produce a missing integral class.

A Sigma-pure-injective module decomposes as a direct sum of
indecomposable modules. Write

    C = direct-sum_(i in I) N_i.

Every N_i is Sigma-pure-injective. Since cogen N_i is contained in
cogen C and Ext in the second argument respects a direct-summand
decomposition, each N_i is cogen-rigid. Thus each N_i is a grain and
is finite-dimensional by the preceding paragraph.

Take any finite set of distinct isomorphism classes among these
summands, and let M_J be their direct sum. The same argument gives
Ext^1_A(cogen M_J,M_J)=0. The finite-dimensional Auslander--Smalø
criterion, applied dually, says that M_J is tau-inverse-rigid. Its
number of indecomposable summands is therefore at most n. Hence at
most n distinct isomorphism classes occur in the entire decomposition
of C. Let M be their direct sum; allow M=0 when C=0.

It follows directly that Add C=Add M. To obtain the product equality,
M is a summand of C, and C is a summand of a sum of copies of M. The
canonical embedding of a direct sum of copies of M into the corresponding
product is pure. That direct sum is pure-injective, since M is finite-
dimensional and therefore Sigma-pure-injective. The embedding splits,
so C belongs to Prod M. These two containments prove (1).

For a cosilting module C the cogen-rigidity hypothesis is automatic.
The equality of product classes means that M is a cosilting module
equivalent to C. Equivalently, the finite torsionfree class cogen C
equals cogen M and is functorially finite; the standard cosilting
correspondence gives its finite-dimensional representative.

Notice that the bound n uses simultaneous cogen-rigidity of the finite
sums M_J. It is not a bound on sets of ordinary Ext-orthogonal rigid
bricks.

## Locally noetherian cotilting hearts

Let C be a 1-cotilting module and H its Grothendieck heart, with the
convention that C is in degree zero. Its injective objects are Prod C,
and C is an injective cogenerator. Colpi--Mantese--Tonolo prove that H
is locally noetherian if and only if C is Sigma-pure-injective.

Suppose H is locally noetherian and A is E-finite. The theorem supplies
a finite-dimensional M with Prod C=Prod M. It is an equivalent cotilting
module, hence an injective cogenerator of H. Over the noetherian ring A,
the heart is locally coherent and

    h = fp H = H intersect D^b(mod A).

In particular M belongs to h, and h is Hom-finite over k.

Here is a direct finite-dimensional Morita argument. For X in h,
choose a k-basis of Hom_H(X,M). The resulting evaluation map embeds
X in a finite sum of copies of M, since M is a cogenerator. Its
cokernel is again in h, so X has an injective copresentation

    0 -> X -> M^a -> M^b

with a,b finite. Thus M is a projective generator of h^op. The usual
presentation argument identifies h^op with the category of finite
modules over End_H(M), with the appropriate module side. This algebra
is finite-dimensional because M belongs to D^b(mod A). After k-duality,
h is equivalent to mod Gamma for a finite-dimensional algebra Gamma.
Taking ind-completions gives H equivalent to Mod Gamma. In particular,
every object of h has finite length.

This proof uses local noetherianity to obtain Sigma-pure-injectivity;
it does not infer local noetherianity from local coherence or from
having finitely many simple objects.

## Noetherian targets of suitable ring epimorphisms

Consider a ring epimorphism lambda:A -> S, with S left noetherian, and
put C_0=D(S_A). Suppose C_0 is cogen-rigid over A. This explicit hypothesis
holds for the C_0 belonging to a minimal cotilting module induced by an
injective ring epimorphism, as in Angeleri Hügel--Herzog--Laking.

As a left S-module, C_0 is an injective cogenerator. Since S is left
noetherian, all direct sums of copies of C_0 are injective over S, so
C_0 is Sigma-pure-injective over S. Restriction to A preserves
Sigma-pure-injectivity: every pp formula with coefficients in A is also
one with coefficients in S, so the descending chain condition on pp
subgroups descends under restriction.

Apply the theorem to C_0. It is a direct sum of copies of finitely many
finite-dimensional indecomposable A-modules, whose sum M_0 is a direct
summand of C_0. Restriction along a ring epimorphism is fully faithful.
Consequently the summand idempotents, and all maps identifying the
summand types, are S-linear. Hence M_0 is an S-module and C_0 is a
direct sum of copies of its summands also as an S-module.

The module M_0 is faithful over S. An element of S annihilating M_0
annihilates all of C_0; an injective cogenerator is faithful. Therefore

    S -> End_k(M_0)

is an injective k-linear map, and S is finite-dimensional. A ring
epimorphism from a k-algebra carries its central scalar action to S,
as also follows from full faithfulness on the regular S-module.

The minimal-cotilting construction requires
Cogen D(S_A) contained in the Ext-perpendicular of D(S_A), a stronger
condition than the finite cogen-rigidity used here. The source explicitly
identifies arbitrary injective pseudoflat epimorphisms with these
cotilting epimorphisms only under extra hypotheses, such as weak global
dimension at most one. No such identification is used for general A.

## Exact source locators

- Raphael Bennett-Tennenhaus and William Crawley-Boevey,
  *Sigma-pure-injective modules for string algebras and linear relations*,
  [arXiv:1705.10145v1](https://arxiv.org/abs/1705.10145v1),
  `source/arxiv-source.tex`, lines 118--120 and 735--738, recall the
  general direct-sum decomposition theorem for Sigma-pure-injectives.
  The string-algebra classification is not used. Sigma-pure-injectivity
  and its pp-chain criterion are also recorded in Prest's Theorem 5.2,
  with the visually checked locator in the preceding pp-extraction note.
- Takahide Adachi, Osamu Iyama and Idun Reiten, *tau-tilting theory*,
  [arXiv:1210.1036v4](https://arxiv.org/abs/1210.1036v4),
  `source/TAUTILTING5.tex`, lines 457--480: the Ext/Fac criterion and
  the bound on the number of summands of a tau-rigid module. Both are
  used on the opposite side via finite-dimensional k-duality.
- Riccardo Colpi, Francesca Mantese and Alberto Tonolo,
  *On cotilting cotorsion and torsion pairs*,
  [arXiv:0806.4345v2](https://arxiv.org/abs/0806.4345v2),
  `source/arxiv-source.tex`, theorem labelled `thm:heart`, lines 370--393:
  local noetherianity of the heart is equivalent to Sigma-pure-injectivity
  of a 1-cotilting module. The published title is *Cotorsion pairs,
  torsion pairs, and Sigma-pure-injective cotilting modules*, JPAA 214
  (2010), 519--525, DOI 10.1016/j.jpaa.2009.06.003.
- Lidia Angeleri Hügel, Ivo Herzog and Rosanna Laking,
  *Simples in a cotilting heart*,
  [arXiv:2205.11883v2](https://arxiv.org/abs/2205.11883v2),
  `source/Simples_in_a_cotilting_heart_final.tex`, lines 392--410:
  equivalence by Prod classes, and C as injective cogenerator of the
  heart. Lines 709--715 give local coherence and the finite-presented
  heart. Lines 1230--1253 give the minimal-cotilting ring-epimorphism
  hypotheses; line 1334 gives the noetherian/Sigma-pure-injective
  equivalence for C_0. This source uses right modules; apply it to
  A^op -> S^op for the left-module statements here.

## Canonical implications

Claim 139 supplies the individual-grain input. The present theorem
extends it to arbitrary Sigma-pure-injective cogen-rigid modules and
to locally noetherian cotilting hearts. No compactness assumption on
the finite torsion class is required. Thus, in an E-finite residual
example, every cotilting heart outside the finite-dimensional module
case must fail local noetherianity, and every infinite target of a
minimal cotilting epimorphism must fail left noetherianity.

Conversely, constructing a Sigma-pure-injective cosilting module with
no finite-dimensional equivalent supplies an infinite Sigma-pure-injective
grain by the finite-summand bound above, and therefore a generic grain,
a missing integral weight, and an infinite semibrick. Under E-tameness,
Claim 139 further supplies a fixed-dimension infinite brick family.

This does not prove that every brick-infinite algebra has such a
cosilting module or such a locally noetherian heart. Completion of a
partial cotilting module has not been shown to preserve Sigma-pure-
injectivity, and no such preservation is assumed. These existence and
chain-condition issues remain the unresolved steps of the large-module
approach. None of the full campaign targets is resolved.
