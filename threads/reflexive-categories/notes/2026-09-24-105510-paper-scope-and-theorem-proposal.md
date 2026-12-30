# A paper on minimal representatives under reflexive equivalence

Date: 2026-09-24T10:55:10+09:00
Agent: /root
Status: paper-scope proposal; underlying deductions retain proved/agent status

## Recommendation and audience

The proposed subject is **least algebraic representatives of additive
reflexive categories, and the failure of leastness for orders in dimension
two**. A possible title is *Minimal representatives under reflexive
equivalence*. The intended reader knows finite-dimensional algebras, module
duality, Morita theory, and basic commutative algebra; the order sections
would introduce their additional terminology.

There is enough established material for a coherent paper proposal. The
strongest organizing question is: what algebraic information does the
additive category of reflexive modules determine, and when does it determine
a least algebraic realization? The recommended three principal results are
the finite-dimensional minimum theorem, the one-dimensional extension, and
the isolated two-dimensional counterexample. Short homological and Azumaya
theorems give complementary positive cases.

This report selects and states existing results. It supplies no new proof
and does not settle publication priority. Its recommendations are not an
adopted manuscript plan. The proofs linked below have evidence level
proved/agent, except for identified literature inputs; they have not thereby
become proved/owner-checked.

## Conventions and the question

Modules are right modules. For a two-sided Noetherian algebra A, ref A is
the category of finite modules M whose evaluation
M → Hom_{Aᵒᵖ}(Hom_A(M,A),A) is an isomorphism. The coefficient module is A,
even when A is finite over a central commutative ring R. Equivalences are
additive and k-linear or R-linear as appropriate.

Inside a fixed reflexive category E, a compatible algebra representative is
the image of proj B under an equivalence ref B ≃ E. A representative is
minimal if it contains no proper compatible representative, and least if
it is contained in every compatible representative. Leastness implies a
unique minimal Morita class. The converse need not hold. Morita rigidity,
meaning that every algebra in the reflexive class is Morita equivalent,
is stronger still. The equation ref A=proj A is a separate property.

The distinction between additive equivalence and equivalence with a chosen
ambient exact structure is essential, particularly for the order examples.

## Principal theorem A: the canonical finite-dimensional minimum

Let A be a basic finite-dimensional k-algebra, with primitive idempotents
e₁,...,eₙ and corresponding right and left simples Sᵢ and Lᵢ. Define

    K(A) = {i : Extʲ_A(Sᵢ,A) ≠ 0 or Extʲ_{Aᵒᵖ}(Lᵢ,A) ≠ 0
                for some j ∈ {0,1}},
    e_K = Σ_{i∈K(A)} eᵢ,       D_A = e_K A e_K.

Here Ext⁰ means Hom. The proposed theorem has four parts:

1. For a subset T of primitive labels and e_T=Σ_{i∈T}eᵢ, the natural
   restriction (−)e_T gives ref A ≃ ref(e_TAe_T) exactly when K(A)⊆T.
2. proj D_A is the least compatible finite-dimensional algebra
   representative of ref A. In particular, D_A is the unique minimal
   Morita class and has the least number of simple modules in that class.
3. For basic A and B, ref A≃_k ref B if and only if D_A≅_k D_B.
4. With D basic and minimal, all algebras in its class are, up to
   isomorphism, End_D(D⊕X), for X∈ref D, with repetitions of summands
   allowed.

No finite representation type, finite reflexive type, or Auslander condition
is assumed. The fourth part is a structural parametrization, not an effective
classification of reflexive modules or a duplicate-free list of algebras.

The finite simple test is an input to the global result. The substantial
step is showing that minima from different algebra realizations coincide:
put two representatives into a common endomorphism algebra, and apply the
corner test there. The canonical minimum should therefore receive the main
emphasis, rather than advertising the simple Ext criterion in isolation.

Evidence: [minimum and normal-form proof](2026-09-13-174422-minimal-reflexive-representative.md),
current claims 16–17. The stronger statement that this projective category
is least among all Hom-finite categorical representatives is available in
[the categorical extension](2026-09-23-211850-least-categorical-representatives-and-algebra-minima.md),
claim 81. That extension is optional for the proposed algebra-and-order paper;
it requires its own functor-category argument.

## Principal theorem B: one-dimensional bases

Let (R,m) be henselian Noetherian local of dimension one, and A a nonzero
module-finite algebra with central R-action. Assume that ref A_p is abelian
for every nonmaximal prime p. Equivalently, each nonzero A_p has dominant
dimension at least two; zero localizations are allowed.

Then, after choosing A basic, the same two-sided simple Hom/Ext¹ support
K(A) gives precisely the natural corners preserving ref. Its corner D_A
is the least representative among R-linear module-finite algebra
representatives. The normal form End_D(D⊕X) and independence of realization
hold in this setting as well.

This includes the accessible special case of a module-finite algebra over
a complete DVR with semisimple generic fiber, and hence classical DVR
orders. It also includes self-injective generic algebras. Neither freeness
of A nor regularity or reducedness of the one-dimensional base is required.

For exposition, first state the DVR/semisimple corollary, then explain the
more general hypothesis. The latter is stable under reflexive equivalence
of the generic algebras, which is precisely what the common-enlargement
argument needs. No necessity assertion for that hypothesis is established.

Evidence: [one-dimensional and homological positive classes](2026-09-24-103113-positive-minimum-classes-over-rings.md),
claim 88; [DVR foundation and counterexample](2026-09-23-225720-module-finite-dvr-algebras-and-minima.md),
claims 87–89. The general henselian theorem is among the newest deductions
and deserves an early complete proof check.

## Principal theorem C: failure for isolated surface orders

Take R=k[[x,y]], put F=xy(x+y), and consider the matrix orders

          [ R   R ]                 [ R       xR       xR ]
    A₂ =  [ FR  R ],        A₃ =    [ yR      R        yR ].
                                    [ (x+y)R (x+y)R    R  ]

They are free over R, have center R, and have generic fibers M₂(Frac R)
and M₃(Frac R). Nevertheless:

- ref A₂≃_R ref A₃;
- both are minimal compatible representatives;
- they are not Morita equivalent, having two and three simple modules;
- their common class has no least representative;
- both are singular at the closed point and nonsingular everywhere else.

Here isolated singularity means gl.dim A_p=dim R_p for every nonmaximal
p, together with singularity at the maximal ideal. At height one this is
heredity, not semisimplicity. For these two orders ref A is also exactly
the category of modules free over R. Their additive equivalence therefore
does not determine the projectives of their respective ambient exact
structures.

The construction deserves a place in the main text. Set
H_f=[[R,R],[fR,R]] and Γ=H_x⊗_R H_y⊗_R H_(x+y). Label its eight primitive
idempotents by {0,1}³. A subset gives a corner preserving ref precisely
when each of the three coordinates takes both values on it. The two
subsets

    {000,111},             {100,010,001}

are disjoint and inclusion-minimal with this property, and give A₂ and
A₃. Thus different height-one primes impose different choices of vertices;
their requirements need not have a least simultaneous solution. A cube
diagram of these subsets would explain the obstruction efficiently.

The same construction gives nonunique minima over complete regular local
bases in every dimension at least two, but its isolated-singularity
assertion is specifically two-dimensional. Matrix amplification makes the
two generic matrix sizes agree if that additional condition is desired.

Evidence: [height-one detection and free orders](2026-09-24-081502-free-orders-height-one-corners-and-minima.md)
and [isolated singularities](2026-09-24-083012-isolated-order-singularities-and-nonunique-minima.md),
claims 90–91.

## Supporting results to retain

**Reflexive enlargements and common enlargements.** If A is finite over a
central Noetherian base and M∈ref A with A∈add M, then
Hom_A(M,−):ref A≃ref End_A(M). Two equivalent reflexive categories admit
a common finite endomorphism-algebra enlargement. This is the mechanism
behind comparison of representatives and should be proved or carefully
derived from literature in the preliminary section.

**Homological leastness.** If A is two-sided coherent and every finitely
presented torsionless right A-module is reflexive, proj A is least in its
ref_fp class. Here ref_fp also requires the dual to be finitely presented.
A sufficient hypothesis is Ext²_{Aᵒᵖ}(N,A)=0 for all finitely presented
left N; in particular id(_A A)≤1 suffices. The familiar two-sided
Noetherian, self-injective-dimension-at-most-one case is a useful corollary.
The proof transports finite presentations and uses closure under images to
identify categorical cokernels with module surjections. This is short
enough to keep, perhaps stating the Noetherian case first.

**Height-one detection.** For a finite R-reflexive algebra over a Noetherian
normal domain, a natural corner preserves intrinsic ref if and only if
it does so at every height-one prime. This is the indispensable local
tool for theorem C and belongs in its proof section.

**Azumaya rigidity.** If R is complete regular local, A is Azumaya, B is
an R-free order, and ref B≃_R ref A, then B is Morita equivalent to A.
This gives a positive result in every dimension. The freeness restriction
on the comparison algebra B is essential to the stated theorem.

Evidence: claims 1–2, 90, 92–93 and the proof notes linked above. Minimal
existence for semiperfect rings can be a short preliminary observation;
it must be kept distinct from the leastness assertions.

## A small set of examples with different jobs

| Example | Role and placement |
| --- | --- |
| D=k[ε]/(ε²), Γ=End_D(D⊕k) | Opening example: ref D=mod D≃ref Γ=proj Γ; the reflexive class has two Morita types, and D is least. |
| k[[t]][ε]/(ε²) over k[[t]] | Shows that theorem B covers a nonsemisimple self-injective generic algebra; also illustrates homological leastness. |
| The rank-17 DVR pair from claim 89 | Shows that arbitrary free DVR algebras need not have a unique minimum, even with hereditary generic fiber. State the result in the text; put its larger matrix witness and ring invariant in an appendix. |
| A₂ and A₃ above | Main negative example: minimality fails to be unique for isolated central surface orders. Include the cube explanation in the text. |
| An Azumaya algebra, including R itself | Positive comparison in all dimensions among free orders. |

The radical-square-zero line on three vertices is an optional additional
example of ref A=proj A and Morita rigidity. A long classification of
radical-square-zero or short local algebras would distract from the main
question. The two minima A₂ and A₃ have different numbers of simples;
they are not both numerically smallest representatives.

## Technical proof checks before drafting

Technicality alone is not a reason to suppress an argument on which the
main theorem depends. These are the checks with the highest return:

| Priority | What to check | Why it matters / proposed placement |
| --- | --- | --- |
| 1 | From both canonical centralizer isomorphisms to the natural reflexive corner equivalence; identify the actual evaluation map. | Establishes the exact meaning of every corner test; main text. |
| 1 | Common enlargement and the passage from a fixed algebra's passing corners to every algebra representative. | Establishes canonicity and the endomorphism normal form; main text. |
| 1 | The one-dimensional parameter proof when the parameter is a zero divisor, and generic dominant dimension under common enlargement. | Establishes the full scope of theorem B; main text, with a technical lemma if useful. |
| 1 | The eight-vertex order, its localized tests, basicness, inclusion-minimal subsets, and the two nonprojective free modules witnessing singularity. | Establishes all parts of theorem C; main text. |
| 2 | Reflexivity over R of both centralizer-map targets, and compatibility with localization. | Prevents confusing algebra duality with R-duality; main text. |
| 2 | Azumaya rigidity: determinant argument, étale splitting, and descent of a progenerator. | Freeness is used here; common enlargements of free orders need not themselves be free. |
| 2 | Closure under images and categorical cokernels in the homological leastness proof; finite presentation over coherent rings. | Main text for Noetherian rings, optional appendix for full coherent generality. |
| 2 | The DVR counterexample's invariant: lengths 4 and 5 of torsion in N/N², with N the nilradical. | Establishes non-Morita equivalence of its two basic minima; appendix. |
| Optional | The simple-functor support theorem proving leastness among all Hom-finite categorical representatives. | Needed only if the paper claims that stronger categorical scope. |

For theorem B, the proof check should explicitly cover finite-length
reduction, finiteness and localization of Hom/Ext, both sides of duality,
the first two generic injectives being finite projective, and semiperfectness
over a henselian base. An arbitrary global equivalence should not simply be
declared to localize: use the common algebra and localized centralizer maps.

For theorem C, the closed-point witnesses are M₂=(xR,R) and M₃=(R,R,R).
One should check their module structures and failure to be a projective
row. This proves actual singularity without needing to compute the exact
global dimensions. There is no reason to make that additional computation
a prerequisite for the paper.

## Material for another treatment

The following subjects contain useful results but impose a substantial
additional framework or ask a different main question:

- Completion of arbitrary idempotent-complete additive categories, including
  the two finite-presentation conditions and comparison with Isbell duality.
- Recognition of categories having an algebra representative, especially
  finite injective support and locally finite versus finitely presented
  functors for infinite categories.
- Coherence under completion and its failure to be invariant under reflexive
  equivalence.
- The full classification of minimal representatives for complete normal
  domains, including rank-one modules and quotient-singularity examples.
- Automorphism orbits of compatible representatives. Distinct subsets of
  primitive labels do not automatically give distinct Morita classes.
- Higher torsionfree and other idempotent completion operations.

The first three would fit a categorical companion paper. Higher completions
deserve their own question and exposition. The normal-domain examples can
provide a brief remark distinguishing a least representative from a unique
minimal Morita class, if that distinction needs an illustration.

## Literature and contribution checks

The finite simple Hom/Ext¹ test has a classical double-centralizer source:
Cunningham–Rutter–Turnidge, Theorem 2.6 and its faithfulness criterion,
[Pacific J. Math. 41 (1972), 647–668](https://msp.org/pjm/1972/41-3/pjm-v41-n3-p07-s.pdf).
Reflexive-generator enlargement follows from the dualizing-summand framework
in [Ma–Sauter, arXiv:1901.07855v2](https://arxiv.org/abs/1901.07855v2).
Their exact translations are recorded in the
[literature audit](2026-09-13-192934-literature-for-the-degree-zero-one-criterion.md).
These should be attributed as inputs.

The generic criterion in theorem B uses the characterization of abelian
reflexive categories by dominant dimension in
[Hanihara, arXiv:2412.19625v2](https://arxiv.org/abs/2412.19625v2).
This version was revised on 19 September 2026 and flags a correction to
Theorem 5.1. Earlier uses of version 1 should be compared with version 2
where they enter the proposed manuscript; the abelian characterization
used in the one-dimensional proof was checked in version 2.

The definitions for theorem C and its closed-point singularity test use
[Auslander–Unger, LNM 1178 (1986)](https://doi.org/10.1007/BFb0075297),
as documented in the isolated-order note. Existing reflexive Morita theory
for normal domains and orders must be included in a focused priority
review. In particular, a theorem using R-dual reflexivity is not automatically
a theorem about the regular-algebra duality used here.

The candidate contributions to investigate for publication priority are the
global canonical-minimum classification, its one-dimensional extension,
and the explicit failure for isolated free orders. The current source check
has not established originality of those complete statements. Theorem C
appears especially useful for explaining the scope, but that is an editorial
judgment rather than a claim of novelty.

## Suggested order of exposition

1. The minimum question, definitions, and the dual-numbers example.
2. Reflexive enlargements, common enlargements, and centralizer maps.
3. The canonical finite-dimensional minimum and all its realizations.
4. One-dimensional bases and the generic hypothesis; the homological
   leastness proposition as a complementary mechanism.
5. Height-one detection, the cube construction, and isolated surface orders.
6. Azumaya rigidity and a short list of open questions.
7. An appendix for the larger DVR witness and any retained finiteness lemmas.

The main remaining tasks are focused proof review and attribution. A full
classification of higher-dimensional orders, or of all general rings with
least representatives, is not needed to make this paper coherent. Isolated
examples in dimensions at least three and weaker sufficient generic
hypotheses in dimension one are natural closing questions, without asserting
that the present generic condition is necessary.
