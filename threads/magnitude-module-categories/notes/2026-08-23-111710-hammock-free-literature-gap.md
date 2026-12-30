# Literature gap in the hammock-free refactor

Date: 2026-08-23T11:17:10+09:00
Agent: Codex (GPT-5.6)

## Status

Significant correction to the streamlined proof record.  No counterexample to
the magnitude theorem was found, and the earlier Ringel--Vossieck hammock
route remains available.  The later claim that the proof had eliminated all
hammock input is not currently justified.

## The concrete realization gap

The hammock-free note uses the following step for the primitive factor

```text
Q=(A-mod)/[(A/AeA)-mod]:

Iyama Section 3.4 + the projective Hom poset
    => Q is equivalent to the category of finite T-spaces,

X |-> (Hom_Q(P,X); Im(Hom_Q(P_t,X) -> Hom_Q(P,X))).
```

The cited theorem does not state this.  Iyama Section 3.4 defines
`mod_sp Lambda` and proves that the relevant strict tau-category conditions
are equivalent to the existence of an Artin algebra `Lambda` for which the
category is equivalent to `mod_sp Lambda`.  The exact local source is
`references/items/arxiv/math0307392v1/source/TAU4new.tex:707-736`; the
equivalence with `mod_sp Lambda` is item (3) at lines 710-720.  The source says
that these categories are closely related to posets and vector-space
categories, but it does not identify this particular `Lambda` with the
incidence algebra of the projective Hom poset, prove fullness or essential
surjectivity of the displayed functor, or state the concrete `T`-space
formula.

This is a load-bearing seam.  Essential surjectivity supplies the chain of
one-dimensional support spaces used to prove `|T| <= L`; fullness is used to
show that the represented spaces of indecomposable factor objects are Schur.
Thus the intrinsic factor inequality and its equality case do not follow from
the cited Iyama theorem alone.

## The Ringel--Vossieck repair

The missing concrete theorem is present in the literature that the refactor
was intended to avoid.  Ringel--Vossieck Section 10 first identifies

```text
Hom(P(E), A-mod) = A-mod / M_E,
```

where `M_E` consists of the modules with no `E` composition factor.  It then
constructs the simple-composition support hammock, defines the poset `S_E`
from its non-source projective vertices, and states

```text
Hom(P(E), A-mod) ~= L(S_E)
```

as categories.  See
`references/derived/text/ringel-vossieck-hammocks.txt:1250-1378`, especially
the concrete theorem at lines 1362-1378.  This is the source matching the
primitive quotient and the poset-space realization used in the short proof.

Accordingly, the smallest repair is not to restore the entire old hammock
proof.  It is to retain this one concrete Section 10 realization theorem while
continuing to avoid the Ringel--Vossieck length inequality, no-strong-hook
theorem, Scheuer side decomposition, and one-point-extension formula.  The
resulting proof is better described as **hammock-light**, not hammock-free.

A genuinely hammock-free alternative would require a new theorem upgrading
Iyama's abstract `mod_sp Lambda` realization to the displayed incidence-poset
functor, including its fullness and essential surjectivity.  That theorem has
not yet been supplied by the cited source.

## The Cartan support correction

The quadratic appendix creates a second, narrower source guard.  For an
Auslander--Reiten sequence `0 -> X -> Y -> Z -> 0`, Ringel--Vossieck do not
deduce the coordinate estimate from weak positivity and a Coxeter identity
for the original ambient algebra.  They first replace the algebra by its
restriction to `supp Y`, so that `Y` is sincere.  Weak positivity, projective
dimension one, the Coxeter relation, and the positive-root assertions are
then established for that support algebra.  See
`references/derived/text/ringel-vossieck-hammocks.txt:1410-1470`, especially
lines 1455-1469.

The manuscript may safely cite von Höhne's final coordinate estimate as a
literature result.  What must not be inserted as its proof is the stronger
unsupported assertion that the ambient Cartan form is weakly positive and
the ambient Coxeter identity applies globally.  A self-contained proof must
formalize or explain the sequence-dependent support restriction.

## Canonical implications

- Claim 21 remains `proved/agent` through the earlier proof route that uses
  the Ringel--Vossieck simple-hammock theorem; this audit does not establish a
  mathematical counterexample or invalidate that route.
- Claim 3 remains available, but its route description must no longer say
  that the concrete poset-space equivalence follows from Iyama Section 3.4
  alone or that it uses no hammock-to-poset theorem.
- The hammock-free short-proof note has an unresolved literature seam until
  the Section 10 theorem is restored or the stronger Iyama-to-incidence bridge
  is independently proved.
- The current live manuscript inherits this seam at its concrete
  poset-realization proposition and should not be treated as mathematically
  publication-ready until repaired and re-audited.
- The preferred minimal repair is hammock-light: cite and match the exact
  Ringel--Vossieck Section 10 equivalence, while retaining the new grading,
  Schur-complement, `Ext^1`, and covering arguments.

