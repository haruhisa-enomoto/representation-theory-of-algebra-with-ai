# Dualizing exact categories and restricted homological conjectures

Research synthesis, 2026-10-08, with counting status updated 2026-12-27.
The [counting theorem](notes/2026-12-27-104752-resolving-projective-injective-counting-in-characteristic-zero.md) holds over every algebraically
closed field of characteristic zero at proved/agent level without
independent audit or owner check. The field-independent counting
question and dimension symmetry remain open. This is a possible paper
framework with no novelty claim.

Fix a field k. All exact categories E are skeletally small, Hom-finite,
k-linear and idempotent-complete, with an exact projective generator P.
An injective cogenerator I exists under the equivalent finiteness conditions
below. Counts |P| and |I| mean numbers of indecomposable summand types.

## The intrinsic finiteness condition

The exact Morita functor Hom_E(P,-) realizes E as a resolving subcategory
of mod End_E(P)^op. The following conditions are equivalent:

1. The underlying additive category E is a dualizing k-variety.
2. Its resolving Morita image is contravariantly finite.
3. That image is functorially finite.
4. There are G in E and r≥1 such that every object of E is a direct summand
   of an admissibly filtered object with at most r factors in add G.
5. E has enough injectives and weak kernels.

Condition 4 uses a generator inside E and conflations inside E. It is not
mere containment in an ambient bounded extension closure. The theorem shows
that contravariant finiteness is preserved by exact equivalences between
resolving subcategories, even in different module categories.

Condition 5 supplies both a finite injective cogenerator I and weak cokernels.
Thus the central questions can be formulated with P, enough injectives and
weak kernels, without assuming finiteness of the injective class. The proof
uses weak kernels to approximate second syzygies and relative injectives
to descend those approximations; see the
[enough-injectives criterion](notes/2026-10-08-211549-enough-injectives-and-weak-kernels.md).
If both finite exact generators P,I are already assumed, weak kernels alone
suffice, strengthening the earlier two-sided coherence criterion.
Coherence alone does not imply dualizingness, even for a Hom-finite abelian
category; finite-dimensional nilpotent k[t]-modules give a counterexample.
See the [coherence proof](notes/2026-10-08-210119-coherence-and-dualizingness.md).
Even with P retained, the
[ordinary Kronecker preprojective category](notes/2026-10-08-211003-coherent-progenerator-kronecker.md)
has actual kernels and cokernels but is not dualizing and has no nonzero
relative injectives. It is covariantly finite resolving, but not
contravariantly finite. Thus coherence plus P cannot supply the missing I.

The classical approximation and extension results are inputs, not claimed
as new. See [claim 8](CLAIMS.md#8-intrinsic-characterizations-of-resolving-approximation-finiteness)
and its proof notes for the Morita, dualizing and extension-generation steps.

## Two central questions

Under these equivalent conditions, consider:

| Working exact formulation | Equivalent module formulation, universally over finite-dimensional k-algebras |
| --- | --- |
| Counting: P and I have equal summand counts | Every good Wakamatsu tilting T has as many summand types as A has simple modules |
| Dimension symmetry: pd_E I is finite iff id_E P is finite | Every good Wakamatsu tilting module of finite projective dimension is tilting |

In the table, s(A) is the number of simple A-modules. “Good” is Wei's
condition; the thread identifies it with add T being the core of a complete
hereditary cotorsion pair in finite modules. It cannot be omitted or replaced
by completeness in all modules.

Counting is resolving PIC. The implications below concern general fields
unless a field is specified. Dimension symmetry implies
ordinary Gorenstein symmetry by taking E=mod A. If both relative dimensions
are finite, counting is unconditional; dimension symmetry therefore implies
counting when either dimension is finite. No implication between the two
full assertions has been proved here.

There are two further bridges, proved in the
[completion and dimension note](notes/2026-10-08-212724-counting-dimension-bridges.md):

- Counting for A forces a good A-module to be tilting whenever it admits
  a finite-dimensional tilting completion. The later
  [Frobenius reduction](notes/2026-10-08-220048-tilting-completions-and-frobenius-reduction.md)
  weakens the universal hypothesis to the common Frobenius assertion below.
  This assertion is equivalent to the pd≤1 dimension-symmetry case.
  For higher finite pd, existence of a completion is still missing; a finite
  cover of T^perp, in particular its covariant finiteness, suffices.
- Dimension symmetry implies counting for good modules over every algebra
  with either regular injective dimension finite, without assuming finite
  pd of the input module. Over Iwanaga–Gorenstein algebras it makes every
  good Wakamatsu module tilting. Use both members of the complete cotorsion
  pair to place the finite dimension on A or DA.

The general full-rank pretilting-to-tilting assertion is refuted by the
Chang–Tang example; a completion argument here must use goodness. That
example is not Wakamatsu tilting, so it does not refute the good restriction.

The unrestricted exact WTC/dimension-symmetry mechanism is already in
[Enomoto's 2023 paper](https://arxiv.org/abs/2301.13498v2). The present question
restricts it through the intrinsic finiteness condition and the good-module
dictionary. See [claim 9](CLAIMS.md#9-dualizing-dimension-symmetry-is-equivalent-to-good-wakamatsu-tilting).

## The unresolved direction from dimension symmetry to counting

Dimension symmetry gives counting whenever pd_E I or id_E P is finite.
For a good bimodule _A T_B with B=End_A(T)^op, it also gives counting if
any projective or injective dimension of T on either bimodule side is
finite, or if either regular injective dimension of A or B is finite.
These are consequences of the good-module dualities and the two exact
categories of its complete cotorsion pair.

Therefore the remaining counting case, under dimension symmetry, has all
these dimensions infinite. Dimension symmetry on the original category
alone then supplies no numerical equality; a universal implication would
need a further argument or a transfer to another category.

The classical tilting construction used in the Frobenius reduction does
not make that transfer. If
S is classical tilting in ^perp T, R=End_A(S)^op and U=Hom_A(S,T), then

```text
pd_R U ≤ pd_A T ≤ pd_R U + pd_A S,
|U|_R − s(R) = |T|_A − s(A).
```

Thus it preserves both finite versus infinite pd and the counting defect.
The [proof](notes/2026-10-08-221017-dimension-to-counting-boundary.md)
uses Ext comparison and finite S-resolutions. This is an obstruction to
that construction, not a proof that dimension symmetry fails to imply
counting. The full implication remains open in this investigation.

## Dimension symmetry as preservation of finite-pd subcategories

Assume d=pd_E I is finite and put E_fin={X in E : pd_E X<infinity}.
The [finite-pd subcategory theorem](notes/2026-10-08-214618-finite-projective-dimension-subcategories.md)
identifies the following equivalent conditions for this fixed E:

```text
id_E P is finite
  iff findim(E) is finite
  iff E_fin is dualizing
  iff E_fin has weak kernels
  iff E_fin is contravariantly finite inside E
  iff E_fin is functorially finite inside E
  iff E_fin=res_E I
  iff E_fin equals the finite-injective-dimension subcategory.
```

Here findim(E) is the supremum of the finite projective dimensions in E,
and res_E I is the closure of P and I under summands, extensions and
kernels of deflations. In the positive case,

```text
pd_E I = id_E P = findim(E) = gl.dim(E_fin) = d.
```

Thus there are several natural formulations of the same dimension-symmetry
conjecture: a restricted finitistic-dimension assertion, preservation of weak
kernels when passing to finite-pd objects, and generation of those objects
by the injective cogenerator. They should not be presented as independent
conjectures. The finitistic-dimension termination argument is already present
in Enomoto's 2023 lemma; the approximation direction uses the classical
Auslander–Reiten tilting correspondence.

For a complete hereditary cotorsion pair (C,V) with core add T and
pd_A T finite, the resolving-generation formulation reads

```text
C intersect P^{<infinity}(A) = res_A T.
```

Without assuming T tilting, the left side already equals
^perp T intersect P^{<infinity}(A), independently of the chosen complete
pair with core add T. This is proved by the pushout lemma in the
[Frobenius reduction](notes/2026-10-08-220048-tilting-completions-and-frobenius-reduction.md).
When T is tilting it is also the finite add T-coresolution category.
For E=mod A and
pd_A DA finite, the assertions above are equivalent to the corresponding
case of ordinary Gorenstein symmetry, including
P^{<infinity}(A)=res_A DA and approximation finiteness of P^{<infinity}(A).
The assumption pd_A DA<infinity must be retained in these equivalences.

A failure of symmetry has a concrete form. In any I-coresolution of P,
its nth cosyzygy K_n has

```text
n ≤ pd_E K_n ≤ n + max(d−1,0),  n≥1.
```

E_fin still has exactly the same projectives and injectives as E, but
fails weak kernels and approximation finiteness. Thus the unresolved
counting-to-dimension step can be stated concretely: can numerical balance
force this subcategory to retain weak kernels, or to be generated by I?
Already under the Frobenius assertion, a counterexample must have d≥2
and admit no classical tilting completion.

## Their common weaker question

Both central assertions imply:

> If Proj(E) and Inj(E) are comparable by inclusion, then they coincide.

This Frobenius assertion is universally equivalent to each of:

- Every good Wakamatsu tilting generator is projective.
- Every good Wakamatsu tilting projective module is a generator.
- Every good Wakamatsu module admitting a classical tilting completion
  is tilting.
- Every good Wakamatsu module of projective dimension at most one is tilting.

These are descriptions of one conjecture. The equivalences use opposite
exact categories and classical tilting endomorphism algebras, so they may
change the ambient algebra.

There is now a precise factorization:

```text
Dualizing dimension symmetry
  iff
Dualizing Frobenius assertion
  AND
Every finite-pd good Wakamatsu module admits a classical tilting completion.
```

For the new direction, choose a complete pair (C,V) with core add T and
a classical tilting completion S. The category C intersect S^perp is
dualizing with projectives add S and injectives add T. The inclusion
add T subseteq add S permits the Frobenius assertion to force equality.
The approximation step uses special C-approximations and cannot be replaced
by a general claim that intersections preserve approximation finiteness.

Thus, under counting, the remaining completion question is exactly the
missing dimension-symmetry assertion. Neither existence of completions nor
the full counting-to-dimension implication has been proved.

The implication map is:

```text
Stable invariance of the number of nonprojective simples
                         |
                         v
               Dualizing counting          Dualizing dimension symmetry
                         |                       |             |
                         +-----------+-----------+             v
                                     v                Gorenstein symmetry
                         Dualizing Frobenius assertion
                                     |
                                     v
                  Approximation-restricted ARC/Tachikawa
                  and the weak Gorenstein consequence
```

The stable-count input concerns stable equivalences, not the homological
Auslander–Reiten self-extension conjecture. Its route uses Chen–Wei's
triangle equivalences between symmetric trivial extensions. In the split case the
[exact functorial construction](notes/2026-12-12-065537-exact-approximation-functors-and-morita-type.md)
gives graded Morita type. A derived lift remains open.

The reverse implication from resolving PIC to the full classical stable-count
conjecture is not established. There is a precise restricted converse:
PIC is equivalent to s(A)=s(B) whenever a covariantly finite coresolving
subcategory of mod A is exact-equivalent to a contravariantly finite resolving
subcategory of mod B. By Wei's partial converse, this is also equivalent to
counting for triangle repetitive equivalences restricting to such subcategories.
The restriction is an additional hypothesis, not automatic from an arbitrary
stable or repetitive equivalence. See the
[converse-boundary proof](notes/2026-10-08-205240-stable-counting-converse-boundary.md).

More precisely, the Frobenius assertion implies:

- If Ext_A^{>0}(M,M⊕A)=0 and ^perp(A⊕M) is contravariantly
  finite, then M is projective. On self-injective algebras this gives the
  corresponding Tachikawa restriction.
- If ^perp A is contravariantly finite, then ^perp A=Gproj A; consequently
  the left Nunke assertion holds.

Here res M is the smallest resolving category containing M and ^perp uses
all positive Ext degrees. See [claim 10](CLAIMS.md#10-a-common-frobenius-consequence-has-two-equivalent-module-forms).

The res M branch no longer needs the Frobenius assertion: [claim 14](CLAIMS.md#14-generalized-arc-holds-for-approximation-finite-resolving-closures)
proves, for every Artin algebra, that contravariant finiteness of res M and
Ext_A^{>r}(M,M⊕A)=0 imply pd_A M≤r. This is an unconditional restricted
result, not a proof of PIC.

## Connections to classical questions

Additional classical connections are established in the
[related-conjectures note](notes/2026-10-08-222339-related-classical-conjectures.md).
The table distinguishes stronger inputs, equivalents, and consequences;
the restricted statements must retain goodness or approximation finiteness.

| Related question | Relation to this framework |
| --- | --- |
| Koenig–Liu: cardinalities of simple-minded systems | Its restriction to symmetric trivial extensions implies counting, over an algebraically closed field. |
| Cruz: quasi-generator conjecture, restricted to good Wakamatsu modules | Equivalent to dimension symmetry; its degree-zero case is the Frobenius assertion. |
| Silting completion for finite-pd good Wakamatsu modules | Together with the Frobenius assertion, equivalent to dimension symmetry. |
| Left/right existence of AR triangles in K^b(proj A) | Known equivalent of ordinary Gorenstein symmetry, hence a consequence of our dimension symmetry. |
| Tachikawa I with res(DA) contravariantly finite | Unconditional proved/agent consequence of claim 14. |
| Tachikawa I with ^perp A contravariantly finite | Consequence of the Frobenius assertion, hence of either counting or dimension symmetry. |

The quasi-generator equivalent is an agent deduction from our exact-category
dictionary. The silting connection uses an existing agent theorem without a
new independent audit. No converse from the stable or AR-triangle questions
to full dimension symmetry is established here.

## What the framework predicts about counterexamples

A nonprojective ARC witness M unconditionally forces res M to fail
contravariant finiteness by claim 14. More explicitly, with T=A⊕M,
res T=res M is the finite T-coresolution category and
id_(res T)(Omega^n M)=n for all n≥1. Over a field this category is not
dualizing and has no weak kernels. These are proved/agent consequences,
not new counterexample computations.

Failure of the same finiteness conditions for ^perp(A⊕M) remains conditional
on the Frobenius assertion. A hypothetical good nonprojective generator T
could have a larger complete-pair realization C: by claim 15, res T is its
finite-injective-dimension part, and every extension generator G of C must
have Ext_A^i(T,G) nonzero in arbitrarily high degrees. The available reverse
vanishing Ext_A^{>0}(G,T)=0 does not yet exclude this possibility.

Every finite module category mod A itself is dualizing and uniformly
extension-generated. Consequently adding dualizingness to the ambient exact
category does not repair unrestricted ARC, self-orthogonal boundedness or
finitistic dimension. For the ARC branch, the condition belongs on the
associated resolving category. The known symmetric and Gorenstein-projective
witnesses also rule out those two ambient restrictions as sufficient repairs.

## A possible paper's mathematical center

The coherent story is the intrinsic finiteness theorem, the exact/module
dictionary, and the resulting conjecture map. The paper should distinguish
two central questions and their common weaker question, rather than count
equivalent formulations as separate conjectures.

The current proofs use Auslander–Reiten approximation theory,
Gentle–Todorov/Sikko–Smalø extension finiteness as presented by
[Chen](https://arxiv.org/abs/0809.3387v2), exact Morita theory,
[Wei's good Wakamatsu theory](https://doi.org/10.1017/nmj.2019.35), and the
existing exact WTC lemma. Focused forward-citation searches have been made,
but the literature-priority assessment is incomplete. No assertion of a new
theorem or a new surviving major conjecture rests on these searches alone.

The most useful further mathematical steps are to resolve a nontrivial case
of the common Frobenius assertion, determine whether a known rank-defective
Wakamatsu module can be good, or relate full counting to dimension symmetry.
Any such result would strengthen the framework beyond a synthesis of
equivalences and implications. Detailed arguments and search scope are in
the [proof note](notes/2026-10-08-202914-intrinsic-generation-and-symmetry.md).
