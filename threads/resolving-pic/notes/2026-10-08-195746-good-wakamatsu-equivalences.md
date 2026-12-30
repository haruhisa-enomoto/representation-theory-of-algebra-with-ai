# Resolving projective–injective counting and good Wakamatsu tilting

Date: 2026-10-08T19:57:46+09:00
Agent: /root

Status: the reductions below are proved/agent, using the identified literature
inputs. They have not been independently audited or owner-checked. The counting
conjecture remains open here. No mathematical novelty claim is made.

The owner authorized a separate thread and specifically requested natural
module-theoretic equivalences and implications. The working name is
**Resolving projective–injective counting conjecture**, abbreviated resolving
PIC. This is a name for the present investigation, not an attribution to the
literature. It is the resolving restriction of
[AUS-037](../../auslander-questions/status/AUS-037.md).

## Conventions and statement

A is an Artin algebra, mod A means finite left modules, and D is the standard
Artin duality. Subcategories are full, additive and summand-closed. All exact
structures are inherited. Write s(A) for the number of simple modules up to
isomorphism and |T|_A for the number of distinct indecomposable summands of T.
Multiplicity is ignored. Resolving means containing proj A and closed under
extensions and kernels of epimorphisms. The dual notion is coresolving.

Resolving PIC asserts that, for every contravariantly finite resolving X in
mod A, the number of its indecomposable relative injectives is s(A), which is
also the number of its indecomposable relative projectives. Indeed, for a
relative projective P, an ambient projective cover has kernel in X and splits
in X, so P is ambient projective.

The preceding [approximation note](../../homological-counterexample-structure/notes/2026-10-08-193856-resolving-approximations-and-injectives.md)
establishes that X is automatically functorially finite (Krause–Solberg),
and has a finite relative injective cogenerator T (proved/agent). Thus neither
functorial finiteness in place of contravariant finiteness nor explicitly
requiring this cogenerator changes the target.

A hereditary cotorsion pair (C,V) means
C = {M : Ext_A^1(M,V)=0} and V = {N : Ext_A^1(C,N)=0},
with C resolving and V coresolving. It is complete if every finite M admits
sequences 0 → V_M → C_M → M → 0 and
0 → M → V^M → C^M → 0 with the indicated terms in C,V.
The core is C ∩ V. All completeness assertions in this note concern mod A,
not A-Mod.

## The equivalence theorem

For each fixed A, the following assertions are equivalent:

1. Resolving PIC holds for A.
2. Every complete hereditary cotorsion pair in mod A has core add T with
   |T|_A = s(A).
3. Every good Wakamatsu tilting left A-module T satisfies |T|_A = s(A).

In (3), good has its established meaning from Wei and Chen–Wei. More
explicitly, put B = End_A(T)^op, so T is an A-B bimodule. It is Wakamatsu
tilting, and there are complete hereditary cotorsion pairs (C,V) in mod A
and (Y,Z) in mod B, with respective cores add T and add DT, such that

- Hom_A(T,-), with inverse T tensor_B -, gives V ≃ Y;
- DT tensor_A -, with inverse Hom_B(DT,-), gives C ≃ Z.

For a Wakamatsu tilting bimodule, the two homothety maps are isomorphisms
and its positive self-Ext groups vanish on both sides. The extra word good
requires the finite-module approximation structure above; it does not mean
finite projective dimension.

The essential additional bridge proved below is:

> A finite module T is good Wakamatsu tilting if and only if add T is the
> core of some complete hereditary cotorsion pair in mod A.

There is no asserted bijection between such modules and resolving categories:
different complete cotorsion pairs can have the same core.

## Bounded extension generation and transport

Let F_r(add M) denote modules filtered in at most r steps with factors in
add M. A contravariantly finite resolving subcategory C has the form
add F_r(add M) for some finite M and r. Choose M as the sum of minimal
right C-approximations of the simple modules, and choose r with rad(A)^r=0.
Auslander–Reiten's approximation horseshoe applied to the r semisimple layers
gives a right C-approximation whose domain has such a filtration. For an
object already in C that approximation splits, giving the claimed equality.
Conversely every such filtered object and its summands lie in C.

This is exactly the mechanism in Chen's proof of the Krause–Solberg
corollary, TeX lines 561–579. That source writes F_n in its last formula
although r was its radical-nilpotence bound and n its number of simples;
we use the bound r supplied by the argument, not that indexing slip.
Duality gives the same bounded extension generation for every covariantly
finite coresolving category V.

Now let F: V → Y be an exact equivalence onto a full, summand-closed,
extension-closed subcategory of mod B. If V = add F_r(add M), then
Y = add F_r(add F(M)). The forward inclusion follows by applying F to
the filtrations and splittings. For the reverse inclusion, extension closure
places each filtered object in Y; an exact quasi-inverse transports its
filtration back to V. Chen's finite-extension corollary, TeX lines 445–479,
shows that add F_r(add F(M)) is functorially finite in mod B.

Thus approximation finiteness transfers in this situation. We do not claim
that it transfers along arbitrary exact embeddings without bounded extension
generation and extension-closed essential image.

## From a complete cotorsion pair to a good module

Let (C,V) be complete hereditary. Completeness gives contravariant finiteness
of C and covariant finiteness of V. The earlier finite cogenerator argument
provides T with C ∩ V = add T, an Ext-injective cogenerator of C.
Mantese–Reiten Proposition 3.2 implies that T is Wakamatsu tilting and is
also an Ext-projective generator of V.

For completeness, the latter property also follows directly from the pair:
given V_0 in V, take 0 → V_1 → C_0 → V_0 → 0 from completeness.
Extension closure of V implies C_0 lies in C ∩ V. This is the required
epimorphism from add T with kernel still in V.

Set B = End_A(T)^op and Y = Hom_A(T,V). The Wakamatsu adjunction is an
exact equivalence V ≃ Y, with inverse T tensor_B -. Exactness on V uses
Ext_A^1(T,V)=0; exactness of the inverse follows from the proper
T-resolutions in V. Wei's resolving–coresolving lemma gives that Y is
resolving with Ext-injective cogenerator DT. His counter-equivalence
proposition gives a hereditary cotorsion pair

  (Y,Z) = (Hom_A(T,V), DT tensor_A C)

in mod B, with core add DT and the second equivalence C ≃ Z.
These statements are Wei's right-module results translated to left modules;
Chen–Wei's definition fixes the displayed tensor orientations.

The only remaining condition for goodness is completeness over B. The
previous bounded-generation argument applies to V ≃ Y and proves that Y
is functorially finite. In particular it is contravariantly finite, which
implies completeness of its hereditary cotorsion pair. Equivalently, Wei's
corollary labelled `c-gwt` now applies directly. T is good.

Conversely, the definition of good supplies a complete hereditary pair over A
with core add T. This proves the bridge.

Finally, Auslander–Reiten's correspondence sends a contravariantly finite
resolving C to (C,C^perp), a complete hereditary cotorsion pair, and the
left member of any such pair is contravariantly finite resolving. Its
relative injectives are precisely its core. This proves (1) ⇔ (2);
the bridge proves (2) ⇔ (3).

## One-sided bounds and endomorphism algebras

Universally over Artin algebras, or over finite-dimensional algebras over a
fixed field, the following are consequently equivalent:

- resolving PIC;
- |T|_A = s(A) for every good Wakamatsu tilting T;
- |T|_A ≤ s(A) for every such T;
- |T|_A ≥ s(A) for every such T;
- s(A) = s(End_A(T)^op) for every such T.

For the inequality statements, apply duality to the good bimodule _A T_B.
The bimodule _B DT_A is good, with the two cotorsion pairs exchanged.
Faithful balance gives End_B(DT)^op ≅ A. Therefore

  |T|_A = s(B),       |DT|_B = s(A).

The same universal upper bound applied over B becomes the lower bound over A,
and conversely. This step changes algebras: it does not assert equivalence
of the two inequalities for a single fixed A.

One may call the module statement the **good Wakamatsu tilting rank
conjecture**, again a working name. It restricts the usual summand-count
question to modules with complete finite-module approximation data.

## Consequence for stable equivalence

Now let A be finite-dimensional over a field k. Write Triv(A) = A ⋉ DA for
the trivial extension. Chen–Wei's theorem labelled `thm:Wak` gives, for
every good _A T_B, a k-linear triangle equivalence

  underline(mod Triv(A)) ≃ underline(mod Triv(B)).

Both trivial extensions are symmetric. They have respectively s(A) and s(B)
simple modules, because their square-zero dual ideals do not change the
semisimple quotient. None of those simples is projective: for each primitive
idempotent e, the nonzero submodule (DA)e of Triv(A)e lies in its radical,
so the indecomposable projective Triv(A)e is not simple. The same holds for B.

It follows that the stable-equivalence simple-count conjecture implies
resolving PIC over the same field. In the repository the algebraically
closed-field stable conjecture is owned by
[stable-simple-rank](../../stable-simple-rank/LEDGER.md). This is the
Auslander–Reiten conjecture concerning numbers of nonprojective simples,
not the homological self-extension conjecture.

More precisely, resolving PIC is equivalent to preservation of the number of
simples for the pairs of trivial extensions attached to good Wakamatsu
bimodules. It is not shown equivalent to the unrestricted stable-equivalence
conjecture. A counterexample here would give a counterexample to that
conjecture already among symmetric trivial extensions, via an actual
triangle equivalence.

We have not shown that these equivalences are of Morita type or that they
lift to derived equivalences. Chen–Wei explicitly distinguishes repetitive
equivalence from derived equivalence. Consequently results requiring Morita
type, such as the numerical Hochschild criteria in Liu–Zhou–Zimmermann,
cannot be applied without an additional argument.

## What the reduction asks of existing counterexamples

A Wakamatsu module with the wrong summand count refutes resolving PIC if
and only if it is good. To use such a module it suffices to find any complete
hereditary cotorsion pair with its additive closure as core. No finite
projective-dimension assumption is required.

Failure of contravariant finiteness for the canonical resolving category
associated to a Wakamatsu module does not by itself prove that the module
is not good: goodness is existential over cotorsion pairs with that core.
Nor does completeness in the category of all modules establish goodness
in this finite-module problem. Those are the outstanding hypotheses when
trying to import the known homological counterexamples.

This leaves a concrete alternative to the refuted unrestricted counting
statement: establish a summand upper bound for good modules, or exhibit
finite-module completeness for a rank-defective Wakamatsu module. The stable
equivalence consequence measures the strength of the latter construction.

## Source matches and discovery scope

- Auslander–Reiten, *Applications of contravariantly finite subcategories*,
  Adv. Math. 86 (1991), 111–152,
  DOI https://doi.org/10.1016/0001-8708(91)90037-8. The preceding approximation
  note records the source matches for Propositions 3.4, 3.7–3.8; the
  cotorsion/approximation correspondence is also explicitly recalled in
  Chen–Wei, TeX lines 399–403.
- Mantese–Reiten, *Wakamatsu tilting modules*, J. Algebra 278 (2004),
  532–552, DOI https://doi.org/10.1016/j.jalgebra.2004.03.023,
  Proposition 3.2, printed pp. 541–542. The local Benson PDF pp. 10–11
  were rendered and visually checked. Section 3 restricts to hereditary
  cotorsion theories before stating the proposition.
- Xiao-Wu Chen, *On extensions of covariantly finite subcategories*,
  https://arxiv.org/abs/0809.3387v2; local TeX
  `references/items/arxiv/0809.3387v2/source/arxiv-source.tex`,
  lines 445–479 and 561–579. The extension theorem is attributed there to
  Gentle–Todorov, with finite-extension corollaries credited to Sikko–Smalø.
  The bounded generation argument invokes Auslander–Reiten.
- Jiaqun Wei, *Repetitive equivalences and good Wakamatsu-tilting modules*,
  https://arxiv.org/abs/1601.01390v1; local TeX
  `references/items/arxiv/1601.01390v1/source/arxiv-source.tex`,
  lemma `res-cor` lines 849–874, proposition `cequ` lines 876–1041,
  corollary `c-gwt` lines 1051–1060. These are right-module statements;
  no direct line-for-line tensor formula is imported without reversing sides.
- Xiao-Wu Chen and Jiaqun Wei, *Wakamatsu's equivalence revisited*,
  https://arxiv.org/abs/1610.09649v1; local TeX
  `references/items/arxiv/1610.09649v1/source/arxiv-source.tex`,
  goodness definition lines 388–396, completeness criterion lines 399–403,
  theorem `thm:Wak` lines 419–425 and following remarks. This supplies the
  triangle-equivalence theorem; the earlier Wei preprint alone did not
  establish that compatibility.
- Liu–Zhou–Zimmermann, *Higman ideal, stable Hochschild homology and
  Auslander-Reiten conjecture*, Math. Z. 270 (2012), 759–781,
  DOI https://doi.org/10.1007/s00209-010-0825-z, printed p. 760,
  Introduction. The local Benson PDF p. 2 was visually checked for the
  unrestricted stable-equivalence conjecture statement. Its later results
  requiring Morita type are not used. Current-status evidence is retained
  in the owning stable-simple-rank thread, not duplicated here.

The earlier AUS-037 investigation ran a complete provider-pagination check
of the Auslander–Smalø source's forward citations (470 deduplicated discovery
records; title screening, not full reading of all papers). No settlement was
located there. This session's Chen–Wei arXiv forward-citation query completed
on both Semantic Scholar and OpenAlex but returned zero records; that is a
coverage limitation, not evidence of no subsequent work. Neither search
certifies novelty or an exhaustive present-day literature classification.

## Canonical implications

- Create the owner-authorized resolving-pic thread with the counting target
  still open and the module/cotorsion/stable reductions at proved/agent level.
- Transfer the canonical ownership of the two resolving-approximation
  prerequisites from homological-counterexample-structure to this thread;
  retain their historical evidence note unchanged.
- The general AUS-037 and general stable-equivalence counting conjectures
  remain in their existing owning threads. No full-resolution campaign or
  manuscript editing is initiated.
