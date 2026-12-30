# HIO regular objects: the no-fat-point route

Author: `/root/homological_candidates`, 2026-09-28.
Evidence: bounded source investigation and an authored exclusion of a proposed seed.
No conjecture resolution, independent audit, or owner checking is claimed.

## Existing target and allocation

Herschend–Iyama–Oppermann, *n-representation infinite algebras*,
arXiv:1205.1272v1, Conjecture 6.9, source lines 2470–2477, asserts that every
n-representation-infinite algebra has a nonzero n-regular module. The regular
category consists of finite modules X for which every integral power of
nu_n sends X to a module.

This is inventory entry 174 and was previously released as open in
`threads/paper-conjecture-resolutions/notes/2026-08-22-151204-hio-higher-regular-module-obstruction.md`.
The owning ledger repeats that release at lines 140–149. It is distinct from
the HIO no-sink/source assertion allocated to another constructing strand.
No matching settlement was found in the internal settled index. Root owns
the current forward-citation screen; this pass did not run another provider job.

Source correction: the previous obstruction note gives arXiv:2506.13136v1
the title *Higher regular modules*. Both the local source, line 76, and the
[official arXiv record](https://arxiv.org/abs/2506.13136v1) instead give
*Coxeter matrices and homological quadratic forms of n-hereditary algebras*,
by Diyanatnezhad–Nasr-Isfahani. Its lines 330–335 do retain HIO Conjecture 6.9.
Only v1 is listed on the official record. This is a bibliographic correction;
the conjecture locator in the earlier note is valid.

## Exact geometric requirement

HIO source lines 2385–2404 define dimension by local cohomology and identify
R with qgr_0(Pi), assuming graded coherence of the higher preprojective algebra
Pi. Equivalently, one needs an infinite-dimensional graded module of local
cohomological dimension at most one.

Consequently, ruling out point modules alone is insufficient. Ruling out
all bounded-Hilbert-function modules also needs a comparison identifying
these with the relevant local-cohomological dimension-one objects in the
chosen example. That comparison is not part of the definition of an arbitrary
n-representation-infinite algebra. The construction must also establish the
Beilinson/Fano equivalence, compatibility of the grading shift with nu_n,
and the required coherence. These are not automatic from a presentation
labelled AS-regular.

## The explicit no-point example does not work

Vancliff's primary author article,
[*An example of a quadratic AS-regular algebra without any point modules*](https://bpb-us-e1.wpmucdn.com/websites.uta.edu/dist/0/5123/files/2023/09/r-noptmods.pdf),
constructs a five-dimensional regular graded Clifford algebra over an
algebraically closed field of characteristic different from two. Its
construction on pages 2–4 has degree-one generators x_i and central
degree-two generators y_i, with

    x_i x_j + x_j x_i = sum_k (M_k)_{ij} y_k.

The specified quadratic system gives an empty point scheme. This is also
discussed in Rogalski's [survey, section 5.6](https://arxiv.org/html/2307.03174v2).
The absence of point modules does not exclude higher-multiplicity objects.

Here is an explicit authored obstruction to using this Clifford seed.
Work over C, and denote the Clifford algebra by A. Write Z=C[y_1,...,y_5]. The Clifford relations give the usual
free Z-basis x_1^{epsilon_1}...x_5^{epsilon_5}, epsilon_i in {0,1}; this is
the standard Clifford normal form (central coefficients resolve the
reordering overlaps). In particular Z embeds and the algebra is free of
rank 32 over Z. Set

    N = A/(y_2,y_3,y_4,y_5)A.

Then N is a nonzero free module over the central polynomial ring C[y_1]
with the same 32 homogeneous basis elements. Its Hilbert series is

    H_N(t) = (1+t)^5/(1-t^2) = (1+t)^4/(1-t).

Thus dim N_j=16 for every j>=4. In particular N is infinite-dimensional
and has bounded Hilbert function. It is a finitely generated graded module.

More directly, it meets the local-cohomological requirement as well.
The action of the central ideal (y_1,...,y_5) on N reduces to (y_1), and
the quotient by all y_i is finite-dimensional. Hence torsion for the
irrelevant ideal agrees with torsion for this central ideal. Its Cech
complex on N reduces to N -> N[y_1^{-1}]. It has H^0=0, nonzero H^1,
and no higher cohomology. Thus N has precisely local-cohomological
dimension one. Any proposed transfer from this algebra to the HIO setting
must therefore carry an actual nonzero point-like tail, rather than an
empty regular category.

This is an exclusion of a seed, not a counterexample or a general existence
theorem. No calculation is a dependency.

## Bounded search and exact remaining gap

Catalog lookup preceded external searches. Searches concerned supporting
mathematics for HIO6.9 only: AS-regular algebras without point modules,
without fat points, and existence of bounded-Hilbert-function modules.
Primary materials read were Vancliff's author PDF, Rogalski's survey
arXiv:2307.03174v2, the current record of arXiv:2506.13136, and the already
local HIO source. No new conjecture was selected from these supporting sources.

The bounded search located no AS-regular algebra proved to have neither
point modules nor higher-multiplicity bounded-Hilbert-function modules.
Statements saying that an algebra has 'no fat points' may exclude only
multiplicity greater than one and leave ordinary point modules intact;
they do not supply the required example. Generic Sklyanin statements about
finite-dimensional ungraded simple modules likewise do not exclude graded
point-module tails.

The remaining requirement is a concrete graded algebra with the appropriate
Beilinson n-representation-infinite model and a proof that its entire
local-cohomological dimension-one tail category vanishes. Neither a generic
dimension count for point schemes nor a finite multiplicity check would
establish this. There is no current candidate warranting a census or a
heavy computation.

No canonical file, catalog, original source, experiment, or data output was
changed; no QPA run, source-fetch helper, or citation-provider job was used.
