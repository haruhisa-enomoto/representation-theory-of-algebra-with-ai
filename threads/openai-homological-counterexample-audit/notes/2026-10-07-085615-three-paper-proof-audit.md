# Audit of OpenAI's homological counterexamples

Date: 2026-10-07T08:56:15+09:00
Agent: /root

## Verdict and scope

The three principal counterexample constructions in the September 23, 2026
manuscripts of OpenAI families 198 and 199 pass this independent agent proof
audit. The counterexamples establish the
statements in the [claim catalog](../CLAIMS.md). They are external literature
results with a recorded agent audit, not owner-checked results. This record
does not claim community acceptance, a publication refereeing decision, or
verification of the other papers in the OpenAI repository.

The source is `openai/math` commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`, retained without modification at
`openai-math`. The claim-only inspection earlier in this
session did not constitute this audit. The owner subsequently explicitly
authorized a correctness audit and a separate durable thread.

This note assumes finite-dimensional algebra, derived categories, and complete
projective resolutions. Modules are finite left modules unless explicitly
stated otherwise. Write D for vector-space duality, add(V) for summands of
finite sums of V, and k=F₂(q,H₁,H₂), with three algebraically independent
parameters. A field extension below means an extension of this k; it does
not mean an arbitrary characteristic-two field.

## Frozen sources and coverage

All source paths in the following table are relative to the frozen clone.
The paper directories include `-September-23-2026` in their names.

| Paper | Source read | Principal result |
|---|---|---|
| [An explicit counterexample to the Auslander–Reiten conjecture](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-explicit-counterexample-to-the-Auslander-Reiten-conjecture-September-23-2026) | `build/01-stable.tex` through `09-cochain.tex`, with introduction and statement | Nonprojective Gorenstein-projective Z over a finite k-algebra Λ, with all positive self and regular Ext zero; Λ/rad Λ=k⁸ and rad⁴ Λ≠0; scalar extension |
| [A counterexample to Tachikawa's second conjecture](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-counterexample-to-Tachikawas-second-conjecture-September-23-2026) | `build/sections/{algebra,homological,stable,bimodule,triangular,transfer,consequences}.tex`, with introduction | Symmetric finite k-algebra A with a nonprojective self-orthogonal finite module M; scalar extension and endomorphism consequences |
| [An algebra of infinite little finitistic dimension](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026) | `build/sections/01-introduction.tex` through `06-square-zero-and-conclusion.tex` | One finite complex algebra with unbounded finite projective dimensions; auxiliary left/right asymmetry |

The audit follows every load-bearing stage of these three constructions. It independently
checks the finite ARC certificate below and reviews the actual Lean statement
definitions. The auxiliary injective-generation assertion uses the cited
Rickard/Cummings results at their established scope; it is not a fresh audit
of all proofs in those papers. No explicit dimensions for the large final
algebras are inferred from dimensions of their smaller seed algebras.

## ARC: finite seed and complete-resolution construction

The ten-dimensional algebra C has corners
eCe=(e,x,y,z), eCf=(u,v), fCe=(t,j), fCf=(f,n), with products in
`03-algebra.tex`, equation `alg:C-products`. The listed products are
associative. The grading puts u,t in degree one, x,y,n in degree two,
v,j in degree three, and z in degree four. The positive-degree ideal is
the radical and `(ut)²=q(1+q)z≠0`.

Its trivial extension T=C⋉DC is symmetric, twenty-dimensional, and graded by
giving a dual basis vector degree five minus its original degree. The
f-simple s has the C-projective resolution beginning with Cf, followed by
copies of Ce, with differentials right multiplication by u and
`ℓ_i=x+q^i y`. Kernel/image calculations use the nonvanishing of `1+q^m`
for positive m. They yield Ext_C(s,s)=k in degree zero only and
Ext_C(s,C)=the right f-simple in degree two only.

The resulting derived triangle `s[2] -> T⊗_C R -> s -> s[3]` and adjunction
give Ext_T(s,s)=k[τ], |τ|=3. The tensor square E=T⊗T with X=s⊗s has
nonnegative cohomology P=k[τ₁,τ₂]. Symmetric duality identifies degree
`-3m-1` complete cohomology with D(P_m). The τ actions there are dual to
multiplication; crossing from degree -1 to degree 2 is zero.

The 179-entry normalized relative bar cochain p has weight -1 and is closed.
Its value on `q²[t|x|J]+[t|y|J]` is q³f, so its action on s is nonzero.
The explicitly given z_H verifies the twisted boundary identity needed for
the later lift. This is a separate, finite, fully checked input, not an
assumption justified by a few sampled words.

The two bimodule cones kill τ₁ and τ₂. Taking an actual finite side-projective
tail gives a bimodule C₀ with
`underline Hom_E(X,C₀X[a])=k` for a=0,3 and zero otherwise. The two exact
sequences and negative dual module action control the possible higher
attaching map; it is not enough merely to quote positive Koszul exactness.
The projection in degree three identifies the surviving class with degree
-1 of the original complete cohomology.

For the twist h_H scaling DC, the Casimir element, the displayed bar insertion
homotopy, and the p/z_H identity supply a map E_(h_H⊗h_H) -> C₀[3] with
nonzero evaluation. The normalization divides by H², a nonzero element of k.
The kernel of the sum of the two lifts, after a free bimodule surjection,
is a finite bimodule F projective on both sides. Thus the fiber has an actual
ordinary bimodule realization. In positive degree 3m the crucial map has
matrix

```text
[ H₁^(-m)   1 ]
[ H₂^(-m)   1 ].
```

Its determinant is nonzero for every m>0. The degree-zero map is onto, with
diagonal kernel. For the lower triangular algebra `Λ=[[E,0],[F,E]]`, the
complete column cone therefore has zero positive self-cohomology. The
short exact sequence expressing its endomorphism cohomology as a cokernel
and a kernel checks the degree-one endpoint as well. The Hom complexes use
full products; no finite-support replacement is made for bi-infinite maps.
Its cokernel Z is finite and Gorenstein-projective, and its X component
excludes projectivity. The quotient by the diagonal radicals is k⁸, and the
surviving seed quotient shows rad⁴ Λ≠0.

All extension-of-scalars claims use degreewise finite projective resolutions.
Nonprojectivity persists because a nonsplit finite projective presentation
represents a nonzero Ext¹ class, which remains nonzero under a faithfully
flat field extension. This is stronger than merely observing preservation
of the vanishing groups.
The extended radical is nilpotent with semisimple quotient K⁸, hence is
exactly the new Jacobson radical; its nonzero fourth power survives faithful
scalar extension. Finite projectivity of each complete-resolution term
also identifies its regular Hom complex after scalar extension, preserving
total acyclicity.

## Tachikawa II: the additional negative-degree argument

The Tachikawa paper has its own construction. Positive self-Ext vanishing
of an ARC module alone does not justify induction to a trivial extension.
The necessary extra assertion here is vanishing in all complete degrees
at most -2.

The same C satisfies pd_C DC≤2 and its right-hand counterpart. The explicit
two-step resolutions in `homological.tex` verify these bounds. Put
B=C⊗C and E=T⊗T. Then E has projective dimension at most four over B on
both sides, and id_B B≤4. The derived bimodule `I=E⊗^L_B E` has a finite
side-projective tail Y representing I[-1]. Its evaluation has complete
Hom from X supported exactly in degrees -3 and 0.

The needed twist lift follows from a nonfactorization, proved in
`bimodule.tex`. The character map `η:B->DB`, `η(a)=χ(a)χ`, cannot factor
through a perfect B-bimodule complex. The bound id_B B≤4 replaces such a
complex by one with terms in add(DB⊗B), for which the two required higher
Ext groups vanish. A derived factorization would then be an ordinary
factorization through one such term. Evaluating it at f⊗f is a trace:
the radical part is nilpotent and every relevant corner has even dimension
four. This gives zero in characteristic two, whereas η gives one.
Restriction from E-bimodules preserves perfectness because E has finite
projective dimension on both B sides. These checks are essential to the
nonfactorization argument.

Stable duality and the evaluation adjunction turn this nonzero map into a
twisted lift. The twist acts by H^(-m) in degree 3m and by H^(m+2) in
degree -3m-1. The extra exponent two comes from its action on the socle
element f*⊗f*. Omitting it would change the negative-degree conclusion.
With two algebraically independent twists, the comparison map is invertible
in positive degrees and in degrees at most -3; in degree -2 its domain is
zero and the map is injective, though not onto. This is exactly enough for
the triangular cone: its complete self-cohomology is supported in degrees
-1 and 0. Nonprojectivity follows from the nonprojectivity of X.

For the triangular algebra Λ and its module Z, set A=Λ⋉DΛ and
M=A⊗_Λ Z. Total acyclicity makes `DΛ⊗_Λ P` exact, by dualizing
Hom_Λ(P,Λ); flatness of A over Λ is not assumed. The induced resolution
and the negative-degree duality give

```text
Ext_A^a(M,M) = Ext_Λ^a(Z,Z) ⊕ Ext_Λ^a(Z,DΛ⊗_Λ Z),
Ext_Λ^a(Z,DΛ⊗_Λ Z) = D H^(-a-1) Hom_Λ(P,Z) = 0   (a>0).
```

The boundary a=1 uses degree -2, which was checked above. If M were
projective, tensoring with the quotient Λ of A would make Z projective.
Thus A is an ordinary finite symmetric algebra with the claimed
nonprojective self-orthogonal module. Scalar extension follows by the
same finite-resolution and nonsplit-class arguments as for ARC.

## Complex finitistic dimension: quantifiers and realization

The finite presentation of the auxiliary group has fifteen generators.
Weight-lattice centralizers and the surjectivity of the used pairs of
weights onto Z² propagate its finite relations to all integer arguments.
The commutator transfer identities identify the central involutions z_N,
and the automorphism α shifts their indices. Finite matrix quotients over
F₂[t]/(t^m-1) separate z₀,...,z_(m-1). Their complex group algebras give
finite modules Y_m whose central signs are positive until the m-th step
and then negative. Consequently the one fixed functor
`H(Y)=α-pullback(eY)` has H^(m-1)Y_m≠0 and H^mY_m=0.

The finitely presented algebra R, its automorphism and its idempotent e
are fixed before m varies. Homogenizing a quadratic presentation realizes
R by inverting two arrows of a directed three-vertex algebra B of global
dimension at most two. The proof uses a Verdier quotient of perfect
complexes, not an unproved stable-flatness assertion. The idempotent image
is first in its Karoubi completion; the odd double U⊕U[3] is represented
inside the original quotient by two cones.

The finite diagram lifts by clearing denominators backwards through the
three vertices. The relation errors have source vertex zero, so a common
denominator kills the finitely many errors. Chain representatives and
specified relation homotopies form an actual three-column bimodule complex
P. Its differential squares to zero because the relation term cancels the
composite of the two presentation maps. Source filtration verifies the
vertex quasi-isomorphisms. The two surviving cohomology modules of P⊗M(Y)
are copies of M(HY) in degrees 0 and -3; gl.dim B≤2 kills their Ext⁴
attachment. An objectwise splitting suffices for iteration.

A radical-square-zero line algebra records the finite degree interval of
P. The resulting ordinary bimodule X over a finite-global-dimension algebra
D has the property that two derived tensor iterations simulate P, with the
specified shift. Finally A=D⋉X is an ordinary finite-dimensional complex
algebra. Its field-bar resolution splits by the number of X occurrences:

```text
D⊗^L_A N ≅ direct_sum_(r≥0) (X⊗^L_D -)^r(N)[r].
```

The multibar proof accounts for nonflat X and for all degree offsets.
Extinction of the iterates implies finite pd_A N via the finite global
dimension of D and the minimal-resolution criterion. A surviving r-th
iterate is nonpositive, hence detects Tor in degree at least r. The fixed
algebra and the modules N_m therefore satisfy
`2m-2 ≤ pd_A N_m < infinity` for every m≥1. Varying the algebra with m
would not prove the conjecture false; the construction does not do so.

The auxiliary left/right example uses Cummings' construction on a basic
algebra Morita equivalent to A^op, then takes its opposite. The exact
source match was checked against Cummings, arXiv:2211.04394v1,
`source/content_files/construction.tex`, `fin_dim.tex` (the first two
propositions), and `IG.tex` (the two propositions): both left finitistic
dimensions are infinite and both right dimensions zero. For injective
generation the positive opposite-side assertion is Cummings' theorem;
failure on the infinite-dimensional side also follows contrapositively
from Rickard's injective-generation bound. These consequences are not
inferred from a false same-side or unqualified symmetry principle.

## Computational and formal evidence

The [finite certificate manifest](../../../results/openai-homological-counterexample-audit/verification.md)
is reproduced by
[`check_finite_identities.py`](../../../experiments/openai-homological-counterexample-audit/check_finite_identities.py).
QPA performs algebra multiplication. The full table, rather than a quiver
convention inferred from a drawing, is the input. It checks all 8,000
associativity triples of T, all 104,976 radical four-words (15,250
composable), all 12,960 boundary coefficient equations, and the 179
cochain entries' weights and corners. Addition of scalar coefficients is
coordinate addition in characteristic two.

The calculation uses the Conway degree-eight extension of F₂, with q its
degree-eight generator. Each equation is a polynomial in q of degree at
most five: multiplication coefficients have degree at most two and p
coefficients at most three. Thus evaluation is injective on the space of
possible residual polynomials. Passing these equations proves the stated
polynomial identities over F₂[q], not merely an instance over a finite
field. This reasoning does not transfer all-degree module vanishing to
finite fields; the transcendence assumptions remain in the proof.

The three solution targets compile with Lean 4.34.1 and Mathlib commit
`d13f23b723b8a846827a245b89c10fc7d3f11612`. The transitive `#print axioms`
output for `OAI.ArExplicit.Statement.main`, `OAI.Tachikawa.main_theorem`,
and `OAI.LittleFinitistic.Main.exists_counterexample` contains only
`propext`, `Classical.choice`, and `Quot.sound`. There is no `sorryAx`
or extra axiom in these theorem dependencies.

The 1,309 local source files in the union of their import closures were
also scanned after removing nested comments and strings. No proof placeholder,
axiom declaration, unsafe declaration, `implemented_by`, or `native_decide`
was found. This scan supplements compilation; it is not itself a kernel
check. The ARC challenge definitions are textually identical to the solution
definitions. The Tachikawa definitions are identical after whitespace
normalization. The FDC theorem and definition use Mathlib's actual projective
dimension, with the expected supremum over finitely generated finite-pd
modules, and have been compared manually with the challenge.

The formal verification covers ARC including its stated base change,
the Tachikawa existence result over k, and the complex little-FDC existence
result. It does not cover the Tachikawa field-extension/consequence section
or the separate finitistic-asymmetry target in this run. These have the
paper-proof evidence described above. Comparator and an independent kernel
implementation were not run. Expected challenge-file `sorry` placeholders
were not imported as solutions.

The [verification manifest](../../../results/openai-homological-counterexample-audit/verification.md)
records the exact commands, source/dependency pins, hashes, local outputs,
and reproduction script.

## Consequences and repository synchronization

The separate [consequence audit](2026-10-07-085615-consequences-and-repository-impact.md) derives the precise
Nakayama, tilting, counting, and catalog changes. These universal
refutations leave all correctly scoped implication theorems and positive
subclass theorems intact. They do not create a counterexample in every
characteristic or every algebra class.

The owner-directed finite-field Auslander–Gorenstein target remains a
distinct question: k is transcendental over F₂, and neither specialization
nor restriction of scalars to F₂ preserves the hypotheses needed here.
The complex FDC counterexample has no established implication to ARC over C.
Cartan determinant, ordinary Gorenstein symmetry, and the Extension
conjecture are not decided by this audit.
